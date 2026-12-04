"""Shared 2-point perspective machinery for the ME1670 hand drawing figures.

Persp fits a true 2-point perspective camera (horizontal view direction) to a bounding box,
projects points, finds visible runs of 3D edges by ray casting against an implicit solid,
and classifies each visible run as a cutting edge (outline) or an object line.
SVG and outlined-text helpers come from boolean_figs (bf).
"""
import math
import numpy as np
import boolean_figs as bf


class Persp:
    def __init__(self, inside, bbox, yaw_deg=-44, dist=400.0, box_w=640.0, w_px=1200, h_px=860,
                 hor_y=55.0, bot_margin=95.0, eye=None, center=None, tmax=2000.0, vis_start=0.9):
        self.inside = inside
        self.tmax, self.vis_start = tmax, vis_start
        self.dvec = np.array([math.cos(math.radians(yaw_deg)), math.sin(math.radians(yaw_deg)), 0.0])
        self.up = np.array([0, 0, 1.0])
        r = np.cross(self.dvec, self.up); self.right = r / np.linalg.norm(r)
        (x0, x1), (y0, y1), (z0, z1) = bbox
        self.BB = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
        ctr = np.array(center if center is not None else ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))
        self.w_px, self.h_px = w_px, h_px

        def setup(e):
            C = ctr - dist * self.dvec + np.array([0, 0, e])
            cs = np.array([self._pr(C, p) for p in self.BB])
            F = box_w / (cs[:, 0].max() - cs[:, 0].min())
            return C, F, cs * F
        if eye is None:
            lo, hi = 1.0, 2000.0
            for _ in range(60):
                e = (lo + hi) / 2
                C, F, cs = setup(e)
                if hor_y + cs[:, 1].max() > h_px - bot_margin: hi = e
                else: lo = e
        else:
            e = eye
        self.C, self.F, cs = setup(e)
        self.CX = w_px / 2 - (cs[:, 0].min() + cs[:, 0].max()) / 2
        self.CY = hor_y
        if eye is not None:      # center vertically when the eye height is given
            self.CY = h_px / 2 - (cs[:, 1].min() + cs[:, 1].max()) / 2

    def _pr(self, C, P):
        v = np.asarray(P, float) - C; z = v @ self.dvec
        return np.array([(v @ self.right) / z, -(v @ self.up) / z])

    def P2(self, P):
        v = np.asarray(P, float) - self.C; z = v @ self.dvec
        return (self.F * (v @ self.right) / z + self.CX, -self.F * (v @ self.up) / z + self.CY)

    def vp(self, axis):
        a_ = np.asarray(axis, float)
        return (self.F * (a_ @ self.right) / (a_ @ self.dvec) + self.CX, self.CY)

    # ---------------- visibility ----------------
    def visible(self, P, step=0.35, start=None):
        start = self.vis_start if start is None else start
        P = np.atleast_2d(np.asarray(P, float)); out = np.ones(len(P), bool)
        for i, p in enumerate(P):
            v = self.C - p; dist = np.linalg.norm(v); u = v / dist
            ts = np.arange(start, dist, step)
            out[i] = not self.inside(p[None, :] + ts[:, None] * u[None, :]).any()
        return out

    def ray_depth(self, sx, sy, tmax=None, step=0.35):
        tmax = self.tmax if tmax is None else tmax
        d = self.dvec + ((sx - self.CX) / self.F) * self.right - ((sy - self.CY) / self.F) * self.up
        d = d / np.linalg.norm(d)
        ts = np.arange(step, tmax, step)
        hits = self.inside(self.C[None, :] + ts[:, None] * d[None, :])
        i = np.argmax(hits)
        return ts[i] if hits[i] else np.inf

    def classify(self, run3, run2, off=4.0, thresh=5.0, step=0.35):
        n = len(run3); out = np.zeros(n, bool)
        for k in range(n):
            i0, i1 = max(0, k - 1), min(n - 1, k + 1)
            q = np.array(run2[i1]) - np.array(run2[i0])
            if np.linalg.norm(q) < 1e-6: continue
            nrm = np.array([-q[1], q[0]]) / np.linalg.norm(q)
            p = np.array(run2[k]); t0 = np.linalg.norm(np.array(run3[k]) - self.C)
            for s_ in (1, -1):
                d1 = self.ray_depth(*(p + s_ * off * nrm), step=step); d2 = self.ray_depth(*(p + s_ * 2 * off * nrm), step=step)
                if not np.isfinite(d1): out[k] = True; break
                if np.isfinite(d2) and (d1 - t0) - (d2 - d1) > thresh: out[k] = True; break
        ends = [k for k in range(n) if min(np.hypot(*np.subtract(run2[k], run2[0])), np.hypot(*np.subtract(run2[k], run2[-1]))) < 18]
        inner = [k for k in range(n) if k not in ends]
        for k in ends:
            if inner: out[k] = out[min(inner, key=lambda j: abs(j - k))]
        w = 4; sm = out.copy()
        for k in range(n):
            s = out[max(0, k - w):k + w + 1]; sm[k] = s.sum() * 2 > len(s)
        return sm

    def build_lines(self, edges, step=0.35, vis_step=None, thresh=5.0, classify=True, min_px=30):
        runs = []
        for e in edges:
            e = [tuple(p) for p in e]
            vis = self.visible(e, step=vis_step or step); run = []
            for p, v in zip(e, vis):
                if v: run.append(p)
                else:
                    if len(run) > 1: runs.append(run)
                    run = []
            if len(run) > 1: runs.append(run)
        out = []
        for r3 in runs:
            r2 = [self.P2(p) for p in r3]
            if sum(np.hypot(*np.subtract(r2[i + 1], r2[i])) for i in range(len(r2) - 1)) < 3: continue
            if not classify:
                out.append((r2, "obj")); continue
            cls = self.classify(r3, r2, step=step, thresh=thresh)
            cls = self._min_runs(cls, r2, min_px)
            s0 = 0
            for k in range(1, len(r3) + 1):
                if k == len(r3) or cls[k] != cls[s0]:
                    piece = r2[s0:min(k + 1, len(r2))]
                    if len(piece) > 1: out.append((piece, "cut" if cls[s0] else "obj"))
                    s0 = k
        return out

    @staticmethod
    def _min_runs(cls, r2, min_px):
        """Flip runs shorter than min_px on screen to the class around them, shortest first."""
        cls = np.array(cls, bool)
        seglen = np.r_[0, np.hypot(*np.diff(np.array(r2), axis=0).T)]
        for _ in range(20):
            runs, s0 = [], 0
            for k in range(1, len(cls) + 1):
                if k == len(cls) or cls[k] != cls[s0]:
                    runs.append((s0, k)); s0 = k
            if len(runs) < 2: break
            lens = [seglen[a + 1:b].sum() + (seglen[b] if b < len(cls) else 0) for a, b in runs]
            i = int(np.argmin(lens))
            if lens[i] >= min_px: break
            a, b = runs[i]; cls[a:b] = ~cls[a]
        return cls

    # ---------------- construction helpers ----------------
    def cyl_tangents(self, center, r, axis):
        """Angles on a circle (axis 'x', 'y' or 'z') where the line of sight grazes the cylinder."""
        cx, cy, cz = center; ths = np.linspace(0, 2 * math.pi, 7201)
        if axis == "z": g = r + (cx - self.C[0]) * np.cos(ths) + (cy - self.C[1]) * np.sin(ths)
        elif axis == "y": g = r + (cx - self.C[0]) * np.cos(ths) + (cz - self.C[2]) * np.sin(ths)
        else: g = r + (cy - self.C[1]) * np.cos(ths) + (cz - self.C[2]) * np.sin(ths)
        return [float(ths[i]) for i in range(len(ths) - 1) if g[i] * g[i + 1] < 0]


def line3(p, q, n=80):
    return [tuple(np.array(p, float) + (np.array(q, float) - np.array(p, float)) * t) for t in np.linspace(0, 1, n)]


def circle3(center, r, axis, n=240, a0=0, a1=2 * math.pi):
    cx, cy, cz = center; out = []
    for t in np.linspace(a0, a1, n):
        c, s = r * math.cos(t), r * math.sin(t)
        out.append((cx + c, cy + s, cz) if axis == "z" else (cx + c, cy, cz + s) if axis == "y" else (cx, cy + c, cz + s))
    return out


def circle_pt(center, r, axis, t):
    return circle3(center, r, axis, 2, t, t)[0]


def box_edges(x0, x1, y0, y1, z0, z1, n=60):
    E = []
    for y in (y0, y1):
        for z in (z0, z1): E.append(line3((x0, y, z), (x1, y, z), n))
    for x in (x0, x1):
        for z in (z0, z1): E.append(line3((x, y0, z), (x, y1, z), n))
    for x in (x0, x1):
        for y in (y0, y1): E.append(line3((x, y, z0), (x, y, z1), n))
    return E
