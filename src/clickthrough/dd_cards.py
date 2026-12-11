"""Dos and Don'ts and mate cards dropped into click-through notes (Dec 10, 2026).
card(IMG, name) copies the figure into the player's img folder and returns the Show the figure block for a note.
Figures: /home/claude/ct/dd_cards (resized to 1600 wide from the Canvas Dos and Don'ts images, and the Screw mate card).
Alt text is the live Canvas page alt text."""
import shutil, html
DIR = '/home/claude/ct/dd_cards'
ALT = {
 "pm_fully_define_origin": "Avoid, a 40 by 20 rectangle at an angle, still blue and Under Defined, with faded copies showing it can slide and rotate. Preferred, the same rectangle with one corner on the origin and a 25 degree angle dimension, black and Fully Defined.",
 "pm_one_sketch_per_feature": "Avoid, a feature tree where Sketch1 appears under both Boss-Extrude1 and Cut-Extrude1, beside one sketch holding the rectangle and the circle. Preferred, Boss-Extrude1 uses Sketch1, a rectangle, and Cut-Extrude1 uses Sketch2, a circle on the face.",
 "pm_overshoot_boss": "Avoid, a block sketched on the Front Plane so its bottom edge just touches the top of a cylinder, circled in red, labeled 2 bodies. Preferred, the block sketch runs down to the cylinder's axis with the overlap shaded blue, labeled 1 body, filleted where they join.",
 "pm_modifier_reference": "Avoid, a hole made concentric with the Fillet1 edge. When Fillet1 changes from R10 to R4 the hole jumps toward the corner. Preferred, the hole located 10 from the top and right edges stays put when the fillet changes.",
 "pm_flex_test": "A plate shown at 30, 60 and 120 wide. Avoid, a hole located 30 from the left edge runs off the 30 wide plate and sits off center on the 120 wide plate. Preferred, a hole on the midpoint stays centered at every width.",
 "pm_sketch_priority": "Four columns in order. 1, reference existing geometry: a circle converted from a bore edge, 0 new dimensions. 2, relations: a square with horizontal, vertical, equal and midpoint relations and one dimension of 20. 3, named parameters: a U channel whose three walls all show sigma 3 from a global variable Wall equal to 3. 4, static dimensions last: a corner cut dimensioned 12, used once.",
 "asm_motion_test": "A slider-crank shown at 180, 90 and 0 degrees. The first two positions look fine. At 0 degrees the slider overlaps the stop block, shaded red and labeled 1 interference found.",
 "asm_mate_chain": "Section views of a bolted joint, a bolt through a mating plate and a base plate with a washer and nut below, beside a mate diagram. Avoid, each part is mated to the one before it, so when the mating plate's mate breaks the bolt, washer and nut all turn red. Preferred, every part is mated to the base plate, so the same broken mate shades only the mating plate red.",
 "qsasm_mates_screw": "Screw card. Before, a hex nut floats tilted beside a threaded rod standing on a plate, with the nut's bore and the rod's face selected. After, the nut is on the rod's axis, a blue dash-dot line, with a blue helix arrow showing that it turns and moves along the axis together. Slide X, Slide Z, Turn X and Turn Z are removed, and Slide Y and Turn Y are tied to each other, so 5 of 6 with one motion left. Uses shown, a nut on a bolt, a lead screw that drives a carriage, and a preload nut on a coilover body at 3 mm per turn."
}
def card(IMG, n, open_=False):
    shutil.copy(f'{DIR}/{n}.png', f'{IMG}/{n}.png')
    return (f'<details class="tipd"{" open" if open_ else ""}><summary>Show the figure</summary>'
            f'<img class="tipfig" src="img/{n}.png" alt="{html.escape(ALT[n], quote=True)}"></details>')
