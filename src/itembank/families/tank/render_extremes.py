import sys, numpy as np, yaml, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import cadquery as cq
sys.path.insert(0, "families/tank"); import tank_model as m
from itembank import measure
spec = yaml.safe_load(open("families/tank/family.yaml"))
B = {k: v["base"] for k, v in spec["variables"].items()}
cases = [("Base", {}),
 ("Wall 1.5", dict(t=1.5)), ("Wall 3.0", dict(t=3.0)),
 ("Top draft 8°", dict(draft_up=8)), ("Top draft 15°", dict(draft_up=15)),
 ("Ports 40 long", dict(L_port=40)), ("Ports 60 long", dict(L_port=60)),
 ("Top 30, bottom 30", dict(H_up=30, H_dn=30)), ("Top 50, bottom 50", dict(H_up=50, H_dn=50)),
 ("All min", dict(t=1.5, draft_up=8, L_port=40, H_up=30, H_dn=30)),
 ("All max", dict(t=3.0, draft_up=15, L_port=60, H_up=50, H_dn=50)),
 ("Top 50, draft 15, bottom 30", dict(H_up=50, draft_up=15, H_dn=30))]
plt.rcParams["font.family"] = "Roboto" if any("Roboto" in f.name for f in matplotlib.font_manager.fontManager.ttflist) else "DejaVu Sans"
fig = plt.figure(figsize=(15, 9.6), dpi=150)
L = np.array([0.4, -0.6, 0.7]); L /= np.linalg.norm(L)
for i, (name, d) in enumerate(cases):
    p = dict(B, **d)
    r = measure(m, p, "mm", spec["materials"]["abs"])
    ax = fig.add_subplot(3, 4, i + 1, projection="3d"); ax.axis("off")
    if r is None:
        ax.set_title(f"{name}\nFAILS TO BUILD", fontsize=11, color="#b3261e"); print("FAIL", name); continue
    g = r["mass"]; v = m.build(p).val()
    if (r["faces"], r["edges"]) != (34, 76): name += f"\nTOPOLOGY CHANGES ({r['faces']} faces)"; print("TOPO", name)
    cut = v.cut(cq.Solid.makeBox(400, 400, 400, cq.Vector(-200, -400, -200)))   # remove the -Y half, facing the camera
    vs, tr = cut.tessellate(0.15, 0.2)
    P = np.array([(q.x, q.y, q.z) for q in vs]); T = np.array(tr)
    tri = P[T]
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    sec = np.abs(tri[:, :, 1]).max(axis=1) < 1e-4          # cut faces
    sh = 0.35 + 0.65 * np.clip(n @ L, 0, 1)
    col = np.where(sec[:, None], np.array([[0.86, 0.36, 0.30]]) * (0.7 + 0.3 * sh[:, None]),
                   np.array([[0.62, 0.70, 0.80]]) * sh[:, None])
    ax.add_collection3d(Poly3DCollection(tri, facecolors=col, edgecolors=col, linewidths=0.4))
    ax.set_xlim(-42, 42); ax.set_ylim(-42, 42); ax.set_zlim(-38, 38)
    ax.set_box_aspect((1, 1, 0.89)); ax.view_init(elev=18, azim=-60)
    ax.set_title(f"{name}\n{g:.1f} g ABS", fontsize=11, color="#1E2329")
fig.suptitle("A1 Tank: base and extreme variants, near half removed to show the 2 mm shell (fitting cut not yet modeled)", fontsize=13, color="#1E2329")
plt.subplots_adjust(left=0, right=1, top=0.92, bottom=0, wspace=-0.1, hspace=0.1)
fig.savefig("/home/claude/tank_extremes_v2.png", facecolor="white")
