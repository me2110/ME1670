"""Mechanical mate cards: Screw (Dec 10, 2026, for the QS Coilover preload nut). Same layout as cards_a and cards_b.
Run: PYTHONPATH=../dd_figkit python3 cards_d.py [fig_screw]  ->  mates_screw.png"""
from mates_card import *
AX = "#2f6fd6"
O = lambda **k: k


def hexnut(r_flat, t, bore, y0=0):
    """Hex nut on the Y axis, flats r_flat from the axis, thickness t, round bore."""
    R = r_flat / math.cos(math.radians(30))
    n = cq.Workplane("XZ", origin=(0, y0, 0)).polygon(6, 2 * R).extrude(-t)
    return n.cut(cylY(bore, y0 - 1, y0 + t + 1))


def rod(r, y0, y1, rings=0):
    """Threaded rod: a cylinder with shallow grooves so it reads as a thread."""
    s = cylY(r, y0, y1)
    for k in range(rings):
        y = y0 + (k + 0.5) * (y1 - y0) / rings
        s = s.cut(cylY(r + 2, y - 0.6, y + 0.6).cut(cylY(r - 0.8, y - 1, y + 1)))
    return s


def helix_arrow(y0, y1, r, c=AX):
    """One and a bit turns of a helix around the Y axis with a head at the top: turn and advance together."""
    pts = [pt((r * math.cos(t), y0 + (y1 - y0) * t / (2.4 * math.pi), r * math.sin(t))) for t in np.linspace(0, 2.4 * math.pi, 90)]
    a('<path d="M' + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round"/>')
    arrow(*pts[-1], math.atan2(pts[-1][1] - pts[-3][1], pts[-1][0] - pts[-3][0]), c, 14, 6)


def scr_main(state, cx, cy, w, h):
    base = box(-30, 30, -8, 0, -30, 30)
    shaft = rod(7, 0, 56, rings=9)
    nut = hexnut(11, 9, 7.2)
    p0 = dict(rx=14, rz=-12, t=(30, 38, -10)); p1 = dict(t=(0, 22, 0)); p = p0 if state == "before" else p1
    m0, m1 = pose(nut, **p0), pose(nut, **p1)
    bore = cface(nut, (0, 4.5, 7.2))
    draw([(base.union(shaft), BASE), (pose(nut, **p), MOVE)], cx, cy, w, h, fit=[m0, m1, shaft],
         hl=[("face", cface(shaft, (7, 40, 0)), SEL_F, O(op=0.35, dash="6 4")), ("face", pose(bore, **p), SEL_M, O(op=0.55))])
    if state == "after":
        ln3((0, -10, 0), (0, 66, 0), AX, 2.2, "14 4 4 4")
        helix_arrow(14, 44, 17)


def scr_u1(cx, cy, w, h):
    head = cylY(10, -6, 0); b = rod(5, 0, 40, rings=7); n = hexnut(8.5, 7, 5.2)
    draw([(head.union(b), BASE), (pose(n, t=(0, 22, 0)), MOVE)], cx, cy, w, h)
    helix_arrow(18, 36, 13)


def scr_u2(cx, cy, w, h):
    frame = box(-8, 8, -6, 0, -46, 46)
    screw = cylZ(4, -40, 40).cut(cylZ(5, -1, 1)) if False else cylZ(4, -40, 40)
    cart = box(-12, 12, 0, 14, -8, 8).cut(cylZ(4.2, -10, 10, y=7))
    lead = pose(screw, t=(0, 7, 0))
    draw([(frame, BASE), (lead, PART3), (pose(cart, t=(0, 0, 10)), MOVE)], cx, cy, w, h)
    arrow3((0, 18, 2), (0, 18, 26), AX, 3, heads=1)


def scr_u3(cx, cy, w, h):
    body = rod(14, 0, 60, rings=10); nut = hexnut(19, 8, 14.2); seat = cylY(22, 30, 32)
    draw([(body, BASE), (pose(nut, t=(0, 20, 0)), MOVE)], cx, cy, w, h)
    helix_arrow(16, 34, 24)


def fig_screw():
    # Screw = Concentric (removes 4) plus a pitch link that ties the last slide to the last turn: one motion left
    card("mates_screw", "Screw", "a nut on a thread: turning it moves it along the axis",
         [True, False, True, True, False, True], lambda *a: scr_main("before", *a), lambda *a: scr_main("after", *a),
         [(scr_u1, ["A nut on a bolt.", "One turn moves it one pitch."]),
          (scr_u2, ["A lead screw that drives a carriage.", "Turning the screw slides the carriage."]),
          (scr_u3, ["A preload nut on a coilover body.", "3 mm per turn."])],
         labels=["Slide X", "Slide Y", "Slide Z", "Turn X", "Turn Y", "Turn Z"], count=5,
         status=["removed", "tied to Turn Y", "removed", "removed", "tied to Slide Y", "removed"],
         after_note="Slide Y and Turn Y are tied: one motion left")


if __name__ == "__main__":
    import sys
    for n in sys.argv[1:] or ["fig_screw"]: globals()[n]()
