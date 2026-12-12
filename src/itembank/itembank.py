"""ME1670 certification-style item bank harness.

A family module supplies build(p, drop=()) -> cadquery solid, in the family's
length unit. This harness samples variants, measures mass, audits feature
sensitivity and writes the answer table.

    python3 itembank.py families/tank/family.yaml
"""
import csv, importlib.util, itertools, math, random, sys
from pathlib import Path
import yaml

CM3_PER = {"in": 16.387064, "mm": 0.001}          # unit^3 -> cm^3
TOL = 0.005                                        # default ±0.5 %, family.yaml "tol" overrides


def load(spec_path):
    spec = yaml.safe_load(Path(spec_path).read_text())
    mod_path = Path(spec_path).with_name(spec["model"])
    m = importlib.util.spec_from_file_location("family_model", mod_path)
    model = importlib.util.module_from_spec(m)
    m.loader.exec_module(model)
    return spec, model


def grid(v):
    lo, hi, st = v["range"] + [v["step"]]
    n = int(round((hi - lo) / st))
    return [round(lo + i * st, 6) for i in range(n + 1)]


def measure(model, p, unit, density, drop=()):
    """Mass in grams and topology counts, or None if the build fails."""
    try:
        s = model.build(p, drop=drop)
        v = s.val() if hasattr(s, "val") else s
        if not v.isValid():
            return None
        vol = v.Volume()
        if hasattr(model, "volume_cut"):
            vol -= model.volume_cut(dict(p, _drop=drop), v)
        return dict(mass=vol * CM3_PER[unit] * density,
                    faces=len(v.Faces()), edges=len(v.Edges()),
                    solids=len(v.Solids()))
    except Exception:
        return None


def base_params(spec):
    return {k: v["base"] for k, v in spec["variables"].items()}


def sample_item(spec, model, item, rng, base_topo):
    """Distinct valid variants for one follow-up item."""
    names = item["vary"]
    pool = list(itertools.product(*(grid(spec["variables"][n]) for n in names)))
    mats = item.get("materials", [spec["material"]])
    rng.shuffle(pool)
    out, seen = [], set()
    for combo in pool:
        mat = rng.choice(mats)
        key = combo + (mat,)
        if key in seen:
            continue
        seen.add(key)
        p = base_params(spec)
        p.update(dict(zip(names, combo)))
        if not model.valid(p):
            continue
        r = measure(model, p, spec["unit"], spec["materials"][mat])
        if r is None or (r["faces"], r["edges"], r["solids"]) != base_topo:
            continue
        out.append(dict(p, material=mat, **r))
        if len(out) >= item.get("count", 28):
            break
    return out


def audit(spec, model):
    """Mass lost when each detail feature is left out, at base values."""
    p, unit = base_params(spec), spec["unit"]
    dens = spec["materials"][spec["material"]]
    full = measure(model, p, unit, dens)["mass"]
    rows = []
    for f in spec.get("details", []):
        r = measure(model, p, unit, dens, drop=(f,))
        d = None if r is None else abs(full - r["mass"]) / full
        rows.append((f, d))
    return full, rows


def sig(x, n):
    return round(x, -int(math.floor(math.log10(abs(x)))) + (n - 1))


def precise_choices(m, k=5, step=0.006):
    """Precise dropdown: k choices about 0.6 % apart, true mass at a seeded position."""
    pos = random.Random(int(m * 100)).randrange(k)
    return [float(round(m * (1 + (i - pos) * step), 2)) for i in range(k)]


def main(spec_path):
    spec, model = load(spec_path)
    global TOL
    TOL = spec.get("tol", TOL)
    rng = random.Random(spec.get("seed", 1670))
    p0, unit = base_params(spec), spec["unit"]
    b = measure(model, p0, unit, spec["materials"][spec["material"]])
    assert b, "base model fails to build"
    topo = (b["faces"], b["edges"], b["solids"])
    full, rows = audit(spec, model)
    print(f"base mass {full:.2f} g  topology {topo}  tolerance ±{TOL*100:g} %")
    worst = min([d for _, d in rows if d], default=None)
    for f, d in rows:
        print(f"  without {f:<20} {'fails' if d is None else f'{d*100:.2f} %'}")
    if worst is not None and worst < 2 * TOL:
        print(f"WARNING: smallest feature changes mass {worst*100:.2f} %, under 2x tolerance")
    print("Q1 rough", sig(full, 2), " precise choices", precise_choices(full))
    out = Path(spec_path).with_name("sweep.csv")
    with out.open("w", newline="") as fh:
        w = None
        for item in spec["items"]:
            vs = sample_item(spec, model, item, rng, topo)
            print(f"{item['id']}: {len(vs)} variants")
            for i, v in enumerate(vs, 1):
                row = dict(item=item["id"], variant=i, **v)
                row["mass"] = round(row["mass"], 2)
                if w is None:
                    w = csv.DictWriter(fh, fieldnames=list(row))
                    w.writeheader()
                w.writerow(row)
    print("wrote", out)


if __name__ == "__main__":
    main(sys.argv[1])
