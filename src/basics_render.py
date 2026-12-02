"""Rendering engine for the Basic Features intro strips: iso magazine shading, HLR orthographics, SVG helpers."""
import math, os
import numpy as np, cairosvg
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from shapely.geometry import Polygon
from shapely.ops import unary_union
import cadquery as cq
from OCP.HLRBRep import HLRBRep_Algo, HLRBRep_HLRToShape
from OCP.HLRAlgo import HLRAlgo_Projector
from OCP.gp import gp_Ax2, gp_Pnt, gp_Dir

# ---------------------------------------------------------------- palette (sampled from the magazine reference)
BG = "#F9F6E5"; INK = "#051E39"; DEEP = "#051E39"; GREY = "#44515f"; LGREY = "#7d8b9a"
BLUE = "#048A81"; CORAL_L = "#004C97"
TEAL = [(0.00, "#8F713D"), (0.25, "#B39051"), (0.45, "#DEBD88"), (0.86, "#F0DDB5"), (1.0, "#FAF0D6")]
CORAL = [(0.00, "#002A4D"), (0.25, "#003D69"), (0.45, "#004C97"), (0.86, "#6FA6DC"), (1.0, "#BBE6F2")]
FILL_TOP, FILL_FRONT, FILL_RIGHT = "#FAF3DE", "#F0DDB5", "#DEBD88"      # ortho fills echo the iso face tones
SHADOW = "#E4DBBF"
W_OUT, W_OBJ, W_HID, W_CEN = 4.0, 2.2, 1.8, 1.3
D_HID, D_CEN = "9 6", "22 5 5 5"
KS = math.sqrt(1.5)

def _hex(c): return np.array([int(c[i:i+2], 16) for i in (1, 3, 5)], float)
def ramp(stops, t, levels=14):
    t = min(1.0, max(0.0, t)); t = round(t * levels) / levels
    for (t0, c0), (t1, c1) in zip(stops, stops[1:]):
        if t <= t1:
            k = (t - t0) / (t1 - t0) if t1 > t0 else 0
            c = _hex(c0) * (1 - k) + _hex(c1) * k
            return "#%02x%02x%02x" % tuple(int(round(v)) for v in c)
    return stops[-1][1]

# ---------------------------------------------------------------- svg + text-to-path
S = []; CUR = [1338, 560]
def a(s): S.append(s)
def start(w, h):
    S.clear(); CUR[0], CUR[1] = w, h
    a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">')
    a(f'<rect width="{w}" height="{h}" fill="{BG}"/>')
def save(name):
    a("</svg>"); svg = "\n".join(S)
    open(name + ".svg", "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=name + ".png", output_width=CUR[0] * 2)
def f1(v): return f"{v:.1f}"
def path(pts, c, w, op=1.0, close=False, dash=None, fill="none", fop=1.0, cap="round", rule=None):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    tag = "polygon" if close else "polyline"
    d = f' stroke-dasharray="{dash}"' if dash else ""
    r = f' fill-rule="{rule}"' if rule else ""
    a(f'<{tag} points="{p}" fill="{fill}" fill-opacity="{fop}" stroke="{c}" stroke-width="{w}" stroke-opacity="{op}" '
      f'stroke-linecap="{"butt" if dash else cap}" stroke-linejoin="round"{d}{r}/>')
def seg(p, q, c, w, op=1.0, dash=None): path([p, q], c, w, op, dash=dash)
def dot(p, r, c, op=1.0): a(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{c}" fill-opacity="{op}"/>')
def arrowhead(x, y, ang, c, L=15, hw=5.5):
    bx, by = x - L * math.cos(ang), y - L * math.sin(ang); px, py = -math.sin(ang) * hw, math.cos(ang) * hw
    a(f'<polygon points="{x:.1f},{y:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" fill="{c}"/>')
_FD = os.path.expanduser("~/.fonts/roboto/"); _FC = {}
def _font(weight):
    key = {"bold": "Bold", "italic": "Italic"}.get(weight, "Regular")
    if key not in _FC:
        ft = TTFont(_FD + f"Roboto-{key}.ttf"); _FC[key] = (ft.getGlyphSet(), ft.getBestCmap(), ft["hmtx"], ft["head"].unitsPerEm)
    return _FC[key]
def tw(t, size, weight="normal"):
    gs, cmap, hmtx, upm = _font(weight)
    return sum(hmtx[cmap.get(ord(ch), "space")][0] for ch in t) * size / upm
def text(x, y, t, size=20, c=INK, anchor="middle", weight="normal", op=1.0, bg=None, rot=None):
    gs, cmap, hmtx, upm = _font(weight); wd = tw(t, size, weight)
    x0 = {"middle": x - wd / 2, "start": x, "end": x - wd}[anchor]
    if rot is not None: a(f'<g transform="rotate({rot} {x:.1f} {y:.1f})">')
    if bg: a(f'<rect x="{x0 - 4:.1f}" y="{y - size * 0.86:.1f}" width="{wd + 8:.1f}" height="{size * 1.2:.1f}" rx="3" fill="{bg}"/>')
    sc = size / upm; cx = x0; d = []
    for ch in t:
        g = cmap.get(ord(ch), "space"); pen = SVGPathPen(gs)
        gs[g].draw(TransformPen(pen, (sc, 0, 0, -sc, cx, y))); cm = pen.getCommands()
        if cm: d.append(cm)
        cx += hmtx[g][0] * sc
    if d: a(f'<path d="{" ".join(d)}" fill="{c}" fill-opacity="{op}"/>')
    if rot is not None: a("</g>")
def badge(p, n, r=13, c=INK):
    dot(p, r, c); text(p[0], p[1] + 6.5, str(n), 18, "#ffffff", weight="bold")

# ---------------------------------------------------------------- meshes
def tess(shape, accent=lambda f: False, tol=0.05, ang=0.12):
    """Per-face tessellation. Returns triangles (N,3,3), outward normals (N,3), accent flags (N,)."""
    T, Nn, A = [], [], []
    for f in shape.Faces():
        v, t = f.tessellate(tol, ang)
        if not t: continue
        V = np.array([[p.x, p.y, p.z] for p in v]); Tr = np.array(t)
        tri = V[Tr]
        n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); L = np.linalg.norm(n, axis=1); ok = L > 1e-9
        tri, n, L = tri[ok], n[ok], L[ok]
        n = n / L[:, None]
        c = tri[0].mean(0); fn = f.normalAt(cq.Vector(*c)); fn = np.array([fn.x, fn.y, fn.z])
        if np.dot(n[0], fn) < 0:                       # make winding consistent with the true outward face normal
            n = -n; tri = tri[:, [0, 2, 1]]
        T.append(tri); Nn.append(n); A.append(np.full(len(tri), bool(accent(f))))
    return np.concatenate(T), np.concatenate(Nn), np.concatenate(A)

# ---------------------------------------------------------------- iso mapper
C30 = math.cos(math.pi / 6)
def iso_uv(P):
    P = np.asarray(P, float); return np.stack([(P[..., 0] + P[..., 1]) * C30, (P[..., 0] - P[..., 1]) * 0.5 - P[..., 2]], -1)
ISO_D = np.array([1, -1, 1.0]) / math.sqrt(3); ISO_R = np.array([1, 1, 0]) / math.sqrt(2); ISO_U = np.array([-1, 1, 2.0]) / math.sqrt(6)
class Iso:
    """Isometric mapper fitted so that every 3D point in `pts` lands inside box (x, y, w, h)."""
    def __init__(self, pts, box, scale=None, anchor="center"):
        uv = iso_uv(np.asarray(pts).reshape(-1, 3)); lo, hi = uv.min(0), uv.max(0)
        bx, by, bw, bh = box
        self.s = scale or min(bw / max(hi[0] - lo[0], 1e-6), bh / max(hi[1] - lo[1], 1e-6))
        c = (lo + hi) / 2; self.o = np.array([bx + bw / 2, by + bh / 2]) - self.s * c
    def __call__(self, P):
        uv = iso_uv(P) * self.s + self.o
        return uv if uv.ndim > 1 else (float(uv[0]), float(uv[1]))
    def hlr_pt(self, hx, hy):
        return (self.o[0] + self.s * KS * hx, self.o[1] - self.s * KS * hy)
    def depth(self, P): return np.asarray(P) @ ISO_D

# ---------------------------------------------------------------- HLR
def _polylines(comp):
    out = []
    if comp is None or comp.IsNull(): return out
    for e in cq.Shape.cast(comp).Edges():
        n = 2 if e.geomType() == "LINE" else 56
        ad = e._geomAdaptor(); u0, u1 = ad.FirstParameter(), ad.LastParameter()
        pts = [ad.Value(u) for u in np.linspace(u0, u1, n)]
        out.append(np.array([[p.X(), p.Y()] for p in pts]))
    return out
def hlr(shape, D, R):
    ax = gp_Ax2(gp_Pnt(0, 0, 0), gp_Dir(*[float(v) for v in D]), gp_Dir(*[float(v) for v in R]))
    alg = HLRBRep_Algo(); alg.Add(shape.wrapped); alg.Projector(HLRAlgo_Projector(ax)); alg.Update(); alg.Hide()
    h = HLRBRep_HLRToShape(alg)
    return dict(v=_polylines(h.VCompound()), vt=_polylines(h.Rg1LineVCompound()), vo=_polylines(h.OutLineVCompound()),
                h=_polylines(h.HCompound()), ht=_polylines(h.Rg1LineHCompound()), ho=_polylines(h.OutLineHCompound()))

# ---------------------------------------------------------------- iso shaded body
LIGHT = np.array([0.25, -0.45, 0.85]); LIGHT /= np.linalg.norm(LIGHT)
def draw_shadow(tri, mp, zg, col=SHADOW, L=(-0.55, 0.30, 1.0)):
    """Cast shadow on the ground plane z=zg from direction L (light travels from above, toward -L...)."""
    L = np.array(L, float); P = tri.reshape(-1, 3)
    k = (P[:, 2] - zg) / L[2]; G = P - k[:, None] * L; G[:, 2] = zg
    xy = mp(G).reshape(-1, 3, 2)
    polys = [Polygon(t).buffer(0) for t in xy]
    U = unary_union([p for p in polys if p.area > 1e-6]).buffer(0.4).buffer(-0.4)
    for g in (U.geoms if hasattr(U, "geoms") else [U]):
        a(f'<path d="{_poly_d(g)}" fill="{col}" fill-rule="evenodd"/>')
def _poly_d(g):
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in g.exterior.coords) + "Z"
    for r in g.interiors: d += " M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in r.coords) + "Z"
    return d
def subdivide(tri, nrm, acc, maxe=3.5):
    """Split long triangles so the painter's depth sort stays correct next to small neighbors."""
    while True:
        e = np.stack([np.linalg.norm(tri[:, 1] - tri[:, 0], axis=1), np.linalg.norm(tri[:, 2] - tri[:, 1], axis=1), np.linalg.norm(tri[:, 0] - tri[:, 2], axis=1)], 1).max(1)
        big = e > maxe
        if not big.any(): return tri, nrm, acc
        t = tri[big]; a_, b_, c_ = t[:, 0], t[:, 1], t[:, 2]; ab, bc, ca = (a_ + b_) / 2, (b_ + c_) / 2, (c_ + a_) / 2
        new = np.concatenate([np.stack(x, 1) for x in ((a_, ab, ca), (ab, b_, bc), (ca, bc, c_), (ab, bc, ca))])
        tri = np.concatenate([tri[~big], new]); nrm = np.concatenate([nrm[~big], np.tile(nrm[big], (4, 1))]); acc = np.concatenate([acc[~big], np.tile(acc[big], 4)])
def draw_body(tri, nrm, acc, mp, op=1.0):
    tri, nrm, acc = subdivide(tri, nrm, acc)
    """Painter's algorithm: back-face cull, far to near, flat three-tone magazine shading."""
    keep = nrm @ ISO_D > 1e-6
    tri, nrm, acc = tri[keep], nrm[keep], acc[keep]
    order = np.argsort(tri.mean(1) @ ISO_D)
    for i in order:
        t = float(np.clip(nrm[i] @ LIGHT, 0, 1)); col = ramp(CORAL if acc[i] else TEAL, t)
        p = mp(tri[i]); pts = " ".join(f"{x:.2f},{y:.2f}" for x, y in p)
        a(f'<polygon points="{pts}" fill="{col}" stroke="{col}" stroke-width="0.7" stroke-linejoin="round" opacity="{op}"/>')
def draw_iso_edges(sh, mp, w=1.5, c=DEEP, op=0.9, tangents=False, hidden=False):
    L = hlr(sh, ISO_D, ISO_R)
    for k in ("v", "vo"):
        for pl in L[k]: path([mp.hlr_pt(x, y) for x, y in pl], c, w, op)
    if tangents:
        for pl in L["vt"]: path([mp.hlr_pt(x, y) for x, y in pl], c, 1.0, 0.45)
    if hidden:
        for k in ("h", "ho"):
            for pl in L[k]: path([mp.hlr_pt(x, y) for x, y in pl], c, 1.2, 0.5, dash="6 5")

# ---------------------------------------------------------------- orthographic, third angle, hand-drawing style
VIEWS = dict(front=((0, -1, 0), (1, 0, 0), (0, 0, 1)), top=((0, 0, 1), (1, 0, 0), (0, 1, 0)), right=((1, 0, 0), (0, 1, 0), (0, 0, 1)))
class Ortho:
    """Three third-angle views fitted in a box. mp[view](P3) -> screen; also keeps per-view bbox in screen px."""
    def __init__(self, bb, box, gap=34, label_h=26, reserve=(0, 0)):
        W, D, H = bb[1][0] - bb[0][0], bb[1][1] - bb[0][1], bb[1][2] - bb[0][2]
        bx, by, bw, bh = box; bw -= reserve[0]; bh -= reserve[1]
        self.s = s = min((bw - gap) / (W + D), (bh - gap - 2 * label_h) / (H + D))
        tw_, th_ = W * s + gap + D * s, H * s + gap + D * s + 2 * label_h
        x0 = bx + (bw - tw_) / 2 + reserve[0] * 0.0; y0 = by + (bh - th_) / 2 + label_h
        self.bb = bb; self.gap = gap
        self.fx, self.fy = x0, y0 + D * s + gap + H * s         # screen of front view (xmin, zmin)
        self.org = dict(front=(self.fx, self.fy), top=(self.fx, y0 + D * s), right=(self.fx + W * s + gap, self.fy))
        self.W, self.D, self.H = W, D, H
    def uv(self, view, P):
        P = np.asarray(P, float); mn = self.bb[0]
        if view == "front": u, v = P[..., 0] - mn[0], P[..., 2] - mn[2]
        elif view == "top": u, v = P[..., 0] - mn[0], P[..., 1] - mn[1]
        else: u, v = P[..., 1] - mn[1], P[..., 2] - mn[2]
        ox, oy = self.org[view]
        return np.stack([ox + u * self.s, oy - v * self.s], -1)
    def hlr_pt(self, view, hx, hy):
        D, R, U = VIEWS[view]; mn = self.bb[0]
        hx0 = np.dot(mn, R); hy0 = np.dot(mn, U); ox, oy = self.org[view]
        return (ox + (hx - hx0) * self.s, oy - (hy - hy0) * self.s)
    def rect(self, view):
        ox, oy = self.org[view]
        w = {"front": self.W, "top": self.W, "right": self.D}[view] * self.s; h = {"front": self.H, "top": self.D, "right": self.H}[view] * self.s
        return ox, oy - h, w, h

def silhouette(tri, view, mp, close=1.2):
    polys = []
    for t in tri:
        p = mp.uv(view, t)
        pg = Polygon(p)
        if pg.area > 1e-4: polys.append(pg.buffer(0))
    return unary_union(polys).buffer(close).buffer(-close)

def draw_ortho(shape, tri, mp, fills=None, hidden=True, tangents=True, centers=(), outline_w=W_OUT, close=1.2):
    fills = fills or dict(front=FILL_FRONT, top=FILL_TOP, right=FILL_RIGHT)
    for view in ("front", "top", "right"):
        D, R, U = VIEWS[view]; sil = silhouette(tri, view, mp, close)
        for g in (sil.geoms if hasattr(sil, "geoms") else [sil]):
            a(f'<path d="{_poly_d(g)}" fill="{fills[view]}" fill-rule="evenodd"/>')
        L = hlr(shape, D, R)
        if hidden:
            for k in ("h", "ho"):
                for pl in L[k]: path([mp.hlr_pt(view, x, y) for x, y in pl], INK, W_HID, 0.9, dash=D_HID)
        if tangents:
            for pl in L["vt"]: path([mp.hlr_pt(view, x, y) for x, y in pl], INK, 1.3, 0.55)
        for k in ("v", "vo"):
            for pl in L[k]: path([mp.hlr_pt(view, x, y) for x, y in pl], INK, W_OBJ)
        for g in (sil.geoms if hasattr(sil, "geoms") else [sil]):
            path(list(g.exterior.coords), INK, outline_w, close=True)
        for (c0, ax_dir, r) in centers: draw_center(mp, view, c0, ax_dir, r)
        lab = {"front": "FRONT", "top": "TOP", "right": "RIGHT"}[view]; x, y, w, h = mp.rect(view)
        text(x, (y + h + 22) if view != "top" else (y - 10), lab, 15, GREY, "start")

def draw_center(mp, view, c0, axis, r, ext=1.5):
    """Centerline along an axis (side views) or a center cross (end view)."""
    D, R, U = VIEWS[view]; axis = np.array(axis, float); c0 = np.array(c0, float)
    if abs(np.dot(axis, D)) > 0.99:
        p = mp.uv(view, c0); k = r * mp.s + 8
        seg((p[0] - k, p[1]), (p[0] + k, p[1]), INK, W_CEN, dash=D_CEN); seg((p[0], p[1] - k), (p[0], p[1] + k), INK, W_CEN, dash=D_CEN)
    else:
        span = {0: mp.W, 1: mp.D, 2: mp.H}[int(np.argmax(np.abs(axis)))]
        mn = mp.bb[0]; ax = int(np.argmax(np.abs(axis)))
        lo = np.array(c0); hi = np.array(c0); lo[ax] = mn[ax] - 7 / mp.s; hi[ax] = mp.bb[1][ax] + 7 / mp.s
        seg(tuple(mp.uv(view, lo)), tuple(mp.uv(view, hi)), INK, W_CEN, dash=D_CEN)

# ---------------------------------------------------------------- strip furniture
STRIP_W, STRIP_H, PW, HDR = 1338, 560, 446, 96
def strip_frame(name, tag, key):
    start(STRIP_W, STRIP_H)
    text(30, 48, name, 32, INK, "start", "bold")
    text(STRIP_W - 30, 38, tag, 15, GREY, "end", "bold")
    text(30, 80, key, 20, GREY, "start")
    for i in (1, 2): seg((PW * i, HDR + 10), (PW * i, STRIP_H - 14), "#d8cdaa", 1.5)
    for i, lab in enumerate(("Planes and sketches", "Orthographic views", "Isometric")): 
        badge((PW * i + 38, HDR + 24), i + 1, 13); text(PW * i + 60, HDR + 31, lab, 19, INK, "start", "bold")
def panel_box(i): return (PW * i + 26, HDR + 56, PW - 52, STRIP_H - HDR - 56 - 22)
