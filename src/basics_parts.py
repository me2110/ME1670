"""Seven basic-feature example parts, modeled with the real CAD features (CadQuery).
World: X right, Y into the page (depth), Z up. Front plane = XZ (y=0), Top plane = XY (z=0), Right plane = YZ (x=0).
Each builder returns a dict with the solid, accent-face test, centerlines, and anything the panels need."""
import math
import cadquery as cq

def XZ(): return cq.Workplane("XZ")      # local x -> X, local y -> Z, normal -Y (so extrude(-L) goes +Y)

# ---------------------------------------------------------------- 1. Extrude (2020 channel, stylized)
L_EXT = 40.0
def slot_cut_profiles():
    """T-slot cut outlines on the front plane, as local (x, z) polygons: one per side. Neck 6 wide, head 10.4 wide."""
    neck_w, neck_d, head_w, head_d = 6.0, 2.0, 10.4, 3.4
    prof = []
    for ang in (0, 90, 180, 270):
        pts = [(-neck_w/2, 10.5), (-neck_w/2, 10 - neck_d), (-head_w/2, 10 - neck_d), (-head_w/2, 10 - neck_d - head_d),
               (head_w/2, 10 - neck_d - head_d), (head_w/2, 10 - neck_d), (neck_w/2, 10 - neck_d), (neck_w/2, 10.5)]
        a = math.radians(ang); c, s = math.cos(a), math.sin(a)
        prof.append([(x*c - z*s, x*s + z*c) for x, z in pts])
    return prof
def extrude_part():
    boss = XZ().rect(20, 20).extrude(-L_EXT)
    cutter = None
    for p in slot_cut_profiles():
        t = XZ().polyline(p).close().extrude(-L_EXT)
        cutter = t if cutter is None else cutter.union(t)
    body = boss.cut(cutter)
    for ang in (45, -45):                                       # diagonal webs tie the corners to the core
        web = XZ().rect(2.4, 40).extrude(-L_EXT).rotate((0, 0, 0), (0, 1, 0), ang)
        body = body.union(web.intersect(boss))
    body = body.cut(XZ().circle(2.1).extrude(-L_EXT))            # center tap bore
    return dict(solid=body.val(), boss=boss.val(), cutter=cutter.val(), accent=lambda f: False,
                axes=[((0, 0, 0), (0, 1, 0), 2.1)], bore_r=2.1)

# ---------------------------------------------------------------- 2. Revolve (male quick-connect plug, stylized)
def fitting_profile():
    """Half-section wall profile in (x along axis, r radial). Closed, never touches r<2.5, so it never crosses the axis."""
    return [(0, 2.5), (0, 4.0), (1.2, 5.2), (12, 5.2), (12, 8.0), (17, 8.0), (17, 6.5), (28, 6.5), (28, 5.6),
            (33, 5.6), (33, 4.4), (36, 4.4), (36, 5.6), (40, 5.6), (41.5, 4.6), (41.5, 2.5)]
def revolve_part():
    prof = fitting_profile()
    body = XZ().polyline(prof).close().revolve(360, (0, 0, 0), (1, 0, 0))
    return dict(solid=body.val(), profile=prof, accent=lambda f: False, axes=[((0, 0, 0), (1, 0, 0), 8.0)])

# ---------------------------------------------------------------- 3/4. I-beam (fillet, chamfer)
BW, BH, TF, TW, L_BEAM = 40.0, 50.0, 6.0, 4.0, 40.0
def ibeam_profile():
    w, h, tf, tw = BW/2, BH/2, TF, TW/2
    return [(-w, h), (w, h), (w, h - tf), (tw, h - tf), (tw, -h + tf), (w, -h + tf), (w, -h), (-w, -h), (-w, -h + tf),
            (-tw, -h + tf), (-tw, h - tf), (-w, h - tf)]
def _beam():
    return XZ().polyline(ibeam_profile()).close().extrude(-L_BEAM)
R_FIL, C_CHA = 4.0, 3.0
def _edge_sel(pts):
    """Edges parallel to Y at the given (x, z) corners."""
    def f(e):
        c = e.Center(); d = e.endPoint() - e.startPoint()
        if abs(d.x) > 1e-6 or abs(d.z) > 1e-6: return False
        return any(abs(c.x - x) < 1e-3 and abs(c.z - z) < 1e-3 for x, z in pts)
    return f
ROOT_PTS = [(sx*TW/2, sz*(BH/2 - TF)) for sx in (1, -1) for sz in (1, -1)]
TIP_PTS = [(sx*BW/2, sz*BH/2) for sx in (1, -1) for sz in (1, -1)]
def fillet_part():
    base = _beam(); sel = _edge_sel(ROOT_PTS)
    edges = [e for e in base.val().Edges() if sel(e)]
    res = base.newObject(edges).fillet(R_FIL)
    # accent = the cylindrical fillet faces
    def acc(f): return f.geomType() == "CYLINDER"
    return dict(solid=res.val(), base=base.val(), sel_edges=edges, accent=acc, r=R_FIL, pts=ROOT_PTS)
def chamfer_part():
    base = _beam(); sel = _edge_sel(TIP_PTS)
    edges = [e for e in base.val().Edges() if sel(e)]
    res = base.newObject(edges).chamfer(C_CHA)
    def acc(f):
        if f.geomType() != "PLANE": return False
        n = f.normalAt(); return abs(n.y) < 1e-6 and abs(abs(n.x) - abs(n.z)) < 1e-6 and abs(n.x) > 0.5
    return dict(solid=res.val(), base=base.val(), sel_edges=edges, accent=acc, c=C_CHA, pts=TIP_PTS)

# ---------------------------------------------------------------- 5. Shell
SX, SY, SZ, SWALL = 44.0, 32.0, 24.0, 3.0
def shell_part():
    base = cq.Workplane("XY").box(SX, SY, SZ, centered=(False, False, False))
    res = base.faces(">Z").shell(-SWALL)
    top = [f for f in base.val().Faces() if f.normalAt().z > 0.99][0]
    return dict(solid=res.val(), base=base.val(), sel_face=top, accent=lambda f: False)

# ---------------------------------------------------------------- 6. Loft (90s handset)
LOFT = dict(ear=(-42.0, 0.0, 26.0, 12.0, 18.0), mid=(0.0, 0.0, 0.0, 7.0, 8.0), mouth=(42.0, 0.0, 26.0, 11.0, 16.0))   # (x, y, z, a, b)
def _sec(key, flip=False):
    x, y, z, a, b = LOFT[key]
    if key == "mid": pl = cq.Plane(origin=(x, y, z), xDir=(0, 1, 0), normal=(1, 0, 0))
    else: pl = cq.Plane(origin=(x, y, z), xDir=(0, 1, 0), normal=(0, 0, 1 if not flip else -1))
    return pl, a, b
def loft_part():
    wires = []
    for key in ("ear", "mid", "mouth"):
        pl, a, b = _sec(key)
        # ellipse with local x along world Y (width), local y the other in-plane axis
        w = cq.Workplane(pl).ellipse(b, a).val()
        wires.append(w)
    solid = cq.Solid.makeLoft(wires, False)
    return dict(solid=solid, accent=lambda f: False, wires=wires)

# ---------------------------------------------------------------- 7. Sweep (coil spring)
SP_R, SP_WIRE, SP_PITCH, SP_H = 12.0, 2.2, 9.0, 36.0
def sweep_part():
    helix = cq.Wire.makeHelix(SP_PITCH, SP_H, SP_R)
    solid = cq.Workplane("XZ").center(SP_R, 0).circle(SP_WIRE).sweep(cq.Workplane(obj=helix), isFrenet=True)
    return dict(solid=solid.val(), helix=helix, accent=lambda f: False, axes=[((0, 0, 0), (0, 0, 1), SP_R + SP_WIRE)])

PARTS = dict(extrude=extrude_part, revolve=revolve_part, fillet=fillet_part, chamfer=chamfer_part, shell=shell_part,
             loft=loft_part, sweep=sweep_part)

if __name__ == "__main__":
    for k, fn in PARTS.items():
        p = fn(); s = p["solid"]
        bb = s.BoundingBox()
        print(k, "valid", s.isValid(), "vol %.1f" % s.Volume(), "bb x[%.1f,%.1f] y[%.1f,%.1f] z[%.1f,%.1f]" % (bb.xmin, bb.xmax, bb.ymin, bb.ymax, bb.zmin, bb.zmax))
