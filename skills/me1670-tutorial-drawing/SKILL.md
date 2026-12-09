---
name: "me1670-tutorial-drawing"
description: "Make or revise an ME1670 tutorial, quiz or lesson engineering drawing (multiview, ASME Y14.5) with the repo's drawkit, self-graded against the Drawing Comment Register."
---

# ME1670 tutorial drawings

Use for any engineering drawing made for an ME1670 tutorial, quiz or lesson page: a new part drawing, a cleanup of a messy existing sheet, or a revision after Marty's review. Students learn drawing practice from these sheets, so each one must pass the same Comment Register their own drawings are graded against.

The master copies live in the ME1670 repo (me2110/ME1670):
- `src/drawings/README.md`: the process, conventions and Marty's rulings. Read it first, every time. It wins over this file if they differ.
- `src/drawings/drawkit.py`: the Sheet class with lines, view mappers, dimension helpers, title block, isometric and export.
- `src/a1_vblock/vblock_drawing.py`: the approved reference example (V-Block, Dec 5, 2026).
- `grading/ME1670 Comment Register <latest>.md`: the grading register.

## Steps

1. **Geometry.**
   - From Marty's model if there is one.
   - Otherwise render the existing drawing at 400 dpi, measure it in pixels, and check every printed dimension against your measurement.
   - Put the geometry as constants at the top of a new script, `src/<lesson>/<part>_drawing.py`, importing drawkit.
2. **Views and lettering.** ANSI B at 1:1 by default, sized so the views fill the sheet. Third angle, only the views needed, and a shaded isometric with no dimensions on it.
   - Call `f = lettering(6.5)` before drawing. Tutorial sheets use 6.5 mm text, about double the 3.5 mm default, so views still read when cropped onto a Canvas page (Marty, Dec 5).
   - Multiply every dimension offset by `f`. Notes go at about 4.6 mm.
   - Choose the scale with this lettering in mind. If the views and dimensions no longer fit, drop the scale (the yoke went from 1.5:1 to 1:1) or go to a larger sheet.
   - Where a span is too short for the arrows and the text together, set the text beside the line with `side='right'` or `side='left'` on `vdim` and `to_centerline`.
3. **Dimensions.** Apply Marty's rulings:
   - Dimension what matters functionally. For a V-groove that means the included angle between the faces, the depth into the groove, and the opening.
   - Every feature gets a size and a location.
   - Centerlines show symmetry but are not locations. Tie each one to an edge with `to_centerline`, so the origin is located in all three directions.
   - No closed chains: drop the derivable value. Reference dimensions only for a full chain.
   - Count first (2X).
   - Dimensions go outside the part, shorter ones inside longer ones, related ones in line.
   - Extension lines may cross the part but not each other.
   - No line crosses text.
   - No dimensions to hidden lines or tangent points.
4. **Title block.**
   - The scale and the sheet size.
   - The general note, in the form the ANSI templates use, with labeled values (no slash): UNLESS OTHERWISE SPECIFIED: / DIMENSIONS ARE IN MILLIMETERS / TOLERANCES: / LINEAR ±0.1 / ANGULAR ±0.5°. drawkit's title_block writes it. Metric gets one linear value, because metric decimal places don't state a tolerance (Y14.5 5.3.1).
   - DRAWN: M. JACOBSON and the date.
   - The third-angle symbol.

   Notes cover Y14.5-2018, what the centerlines mark, and anything the views can't show. They don't repeat the units, which the title block already gives.
5. **Render and inspect.**
   - Run with `FONTCONFIG_FILE=~/fonts.conf`.
   - Read the full-sheet PNG, then crop and read each dimensioned view and the title block at full resolution.
   - Fix any text touching lines, crossing extension lines, or crowding.
   - Check that dimension text is at the 6.5 mm tutorial size and that no arrowhead is hidden under knocked-out text.
6. **Self-grade.**
   - Grade the sheet against the current Comment Register exactly as a student submission: first read, every core-tier check, every applicable comment with evidence, and notes for Marty.
   - Fix every applicable comment before showing Marty.
   - If the drawing exposes a register gap, propose an entry rather than working around it.
7. **Review.** Send Marty the PDF and say in a few lines what each dimension choice is for. Iterate until he approves.
8. **Deliver.**
   - Copy the PDF to Dropbox `ME1670 Spring 2027/Canvas Build/build-figures/`.
   - Commit the script on a branch and open a PR, per CLAUDE.md. Binaries stay out of the repo.
   - When Marty gives a new drawing ruling, add it to `src/drawings/README.md` in the same PR.

Style for anything student-facing: no en or em dashes, Roboto, plain and direct.