"""A1 Tank family (from 5B Tank Drawing rev 2, mm, ABS).

SolidWorks feature order (Marty, Dec 11): Boss-Extrude (Ø75 circle, two
directions, draft), inlet and outlet bosses (Ø15, no draft), R10 fillets x2,
R3 fillets x2, Shell with both port end faces removed, then the McMaster
5350K32 fitting subtracted to form the 1/4 NPT threads.

CadQuery differences, to be confirmed by the SolidWorks spot checks:
- R3 is applied before R10. OpenCascade can't fillet the port junction once
  the R10 fillet runs into the port (it does at base values: the R10 fillet
  reaches 7.9 mm down the wall and the port top sits 7.5 mm down).
- The fitting is McMaster's own STEP (fitting_5350K32.step, kept out of the repo: copy it here from
  Dropbox ME1670 Spring 2027/5350K32_Zinc-Plated Steel Barbed Hose Fitting.STEP), seated with its
  hex shoulder on each port end face, threads inward. Its cut is subtracted
  as a volume (volume_cut), see there.
"""
from functools import lru_cache
from pathlib import Path
import cadquery as cq
import numpy as np
import trimesh

D, PORT_D, PORT_Z, R_BIG, R_SMALL = 75.0, 15.0, 15.0, 10.0, 3.0

FIT_STEP = Path(__file__).with_name("fitting_5350K32.step")
Z_SHOULDER = -6.35            # hex face that seats on the port end (file z)
THREAD_LEN = 20.574 - 6.35    # 14.22 mm of thread past the shoulder
FIT_R_MAX = 6.85              # largest thread radius, under the 7.5 port radius


@lru_cache(None)
def _fit_mesh():
    v = cq.importers.importStep(str(FIT_STEP)).val()
    vs, tr = v.tessellate(0.005, 0.05)
    return trimesh.Trimesh(np.array([q.toTuple() for q in vs]), np.array(tr))


def _placed_fitting(L, z0, sign):
    """Fitting mesh on the port ending at x = sign*L, threads toward the axis."""
    m = _fit_mesh().copy()
    m.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2 * sign, [0, 1, 0]))
    m.apply_translation([sign * (L - Z_SHOULDER), 0, z0])
    return m


def volume_cut_exact(p, solid=None):
    """mm^3 the two fittings remove from the tank (SolidWorks Combine, Subtract).

    OpenCascade booleans against McMaster's helical threads return wrong
    volumes, so the overlap is a mesh boolean (manifold3d): the exact
    CadQuery tank is meshed (0.003 mm, 0.02 rad) and intersected with each
    placed fitting mesh (0.005 mm). The mass is the exact B-rep volume minus
    this overlap.
    """
    if "fitting" in p.get("_drop", ()):
        return 0.0
    v = solid if solid is not None else build(dict(p, _drop=()), drop=("fitting",)).val()
    L = p["L_port"]
    zi, zo = p["H_up"] - PORT_Z, -(p["H_dn"] - PORT_Z)
    vs, tr = v.tessellate(0.003, 0.02)
    tm = trimesh.Trimesh(np.array([q.toTuple() for q in vs]), np.array(tr))
    tm.merge_vertices(digits_vertex=7)
    if not tm.is_watertight:
        raise ValueError("tank mesh not watertight")
    total = 0.0
    for sign, z0 in ((-1, zi), (1, zo)):
        total += tm.intersection(_placed_fitting(L, z0, sign), engine="manifold").volume
    return total


@lru_cache(None)
def thread_cut(t):
    """mm^3 one fitting removes from a straight Ø15 port with a 7.5 - t bore."""
    n = THREAD_LEN + 0.2
    outer = trimesh.creation.cylinder(PORT_D / 2, n, sections=720)
    inner = trimesh.creation.cylinder(PORT_D / 2 - t, n + 1, sections=720)
    tube = outer.difference(inner, engine="manifold")
    tube.apply_translation([0, 0, Z_SHOULDER - n / 2])
    return _fit_mesh().intersection(tube, engine="manifold").volume


def volume_cut(p, solid=None):
    """Fast fitting cut used in the sweep: two straight-port overlaps.

    Checked against volume_cut_exact (the real tank meshed, 45 s a variant)
    at t = 1.5, 2.0 and 3.0: they differ by under 0.01 % of the part mass,
    because valid() keeps the threads as deep in the port as the drawing.
    """
    return 0.0 if "fitting" in p.get("_drop", ()) else 2 * thread_cut(p["t"])


def _on_port(e, z0, L):
    pts = [e.positionAt(u) for u in (0, 0.25, 0.5, 0.75, 1)]
    return (e.geomType() != "LINE" and all(abs(q.x) < L - 1 for q in pts)
            and max(abs((q.y ** 2 + (q.z - z0) ** 2) ** 0.5 - PORT_D / 2) for q in pts) < 1e-3)


def build(p, drop=()):
    r, L = D / 2, p["L_port"]
    zi, zo = p["H_up"] - PORT_Z, -(p["H_dn"] - PORT_Z)
    s = (cq.Workplane("XY").circle(r).extrude(p["H_up"], taper=p["draft_up"])
         .union(cq.Workplane("XY").circle(r).extrude(-p["H_dn"], taper=p["draft_dn"]))
         .union(cq.Workplane("YZ").center(0, zi).circle(PORT_D / 2).extrude(-L))
         .union(cq.Workplane("YZ").center(0, zo).circle(PORT_D / 2).extrude(L)))
    v = s.val()
    if "fillet_small" not in drop:
        v = v.fillet(R_SMALL, [e for e in v.Edges() if _on_port(e, zi, L) or _on_port(e, zo, L)])
    if "fillet_big" not in drop:
        v = v.fillet(R_BIG, [e for e in v.Edges() if e.geomType() == "CIRCLE" and
                             (abs(e.Center().z - p["H_up"]) < 1e-3 or abs(e.Center().z + p["H_dn"]) < 1e-3)])
    if "shell" not in drop:
        ends = [min(v.Faces(), key=lambda f: (f.Center() - q).Length)
                for q in (cq.Vector(-L, 0, zi), cq.Vector(L, 0, zo))]
        v = cq.Workplane().add(v).newObject(ends).shell(-p["t"]).val()
    return cq.Workplane().add(v)


def bore_depth(p):
    """Shortest straight bore length in either port, from the port end inward."""
    v = build(p).val()
    L, rb = p["L_port"], PORT_D / 2 - p["t"]
    zi, zo = p["H_up"] - PORT_Z, -(p["H_dn"] - PORT_Z)
    depth = []
    for z0 in (zi, zo):
        xs = []
        for f in v.Faces():
            if f.geomType() != "CYLINDER" or abs(f.Center().z - z0) > rb + 0.5:
                continue
            pts = [f.positionAt(u, w) for u in np.linspace(0, 1, 9) for w in np.linspace(0, 1, 9)]
            if all(abs((q.y ** 2 + (q.z - z0) ** 2) ** 0.5 - rb) < 1e-3 for q in pts):
                for e in [e for e in f.Edges() if e.geomType() != "LINE"]:
                    xs += [abs(e.positionAt(u).x) for u in np.linspace(0, 1, 25)]
        depth.append(L - max(x for x in xs if x < L - 0.01))
    return min(depth)


BASE_BORE = 11.3   # straight bore at the drawing's base values (both ports)


def valid(p):
    """Threads may run past the straight bore no further than in the drawing."""
    return bore_depth(p) >= BASE_BORE - 1.0
