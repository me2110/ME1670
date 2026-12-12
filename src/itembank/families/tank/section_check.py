import sys, yaml, numpy as np, trimesh, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, "families/tank"); import tank_model as m
spec = yaml.safe_load(open("families/tank/family.yaml"))
B = {k: v["base"] for k, v in spec["variables"].items()}
plt.rcParams["font.family"] = "Roboto"
fig, axs = plt.subplots(1, 3, figsize=(15, 5.6), dpi=150)
for ax, (name, d) in zip(axs, [("Base: wall 2.0, ports 50", {}), ("Wall 1.5", dict(t=1.5)), ("Wall 3.0, ports 60, top 50", dict(t=3.0, L_port=60, H_up=50))]):
    p = dict(B, **d); L = p["L_port"]; zi, zo = p["H_up"] - 15, -(p["H_dn"] - 15)
    v = m.build(p, drop=("fitting",)).val()
    vs, tr = v.tessellate(0.02, 0.05)
    tank = trimesh.Trimesh(np.array([q.toTuple() for q in vs]), np.array(tr)); tank.merge_vertices(digits_vertex=7)
    for mesh, col, fill in [(tank, "#1E2329", "#c9d3de"), (m._placed_fitting(L, zi, -1), "#8a6d1d", "#e8c96a"), (m._placed_fitting(L, zo, 1), "#8a6d1d", "#e8c96a")]:
        sec = mesh.section(plane_origin=[0, 0, 0], plane_normal=[0, 1, 0])
        if sec is None: continue
        for path in sec.discrete:
            ax.fill(path[:, 0], path[:, 2], color=fill, alpha=0.75 if col != "#1E2329" else 1, lw=0)
            ax.plot(path[:, 0], path[:, 2], color=col, lw=0.6)
    g = (v.Volume() - m.volume_cut(p)) * 1.02e-3
    ax.set_title(f"{name}\n{g:.2f} g ABS", fontsize=12, color="#1E2329")
    ax.set_aspect("equal"); ax.axis("off")
fig.suptitle("Section on the port axes: tank (gray) and McMaster 5350K32 fittings (gold), threads overlapping the port wall", fontsize=12, color="#1E2329")
plt.tight_layout(); fig.savefig("/home/claude/tank_fitting_sections.png", facecolor="white")
