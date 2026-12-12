# Tutorial drawings: process and conventions

Locked in Dec 5, 2026 from the V-Block drawing (`src/a1_vblock/vblock_drawing.py`, approved by Marty). Every drawing made for a tutorial, quiz or lesson page follows this process and is built on `drawkit.py`. Students learn drawing practice from these sheets, so each one has to pass the same register their own drawings are graded against.

## Process

1. **Get the geometry.**
   - From Marty's model when there is one: read its features, dimensions, faces and edges, and mass properties. Work in the SolidWorks window he already has open and switch to the part there. Never start a new SolidWorks instance to open a file (Marty, Dec 5).
   - Otherwise from the existing drawing: render it at 400 dpi, measure in pixels, and check every printed dimension against the measurement before trusting any of it.
   - Record the geometry as constants at the top of the drawing script, in part coordinates with the part origin where the model has it.
2. **Write the script** in the lesson's folder (`src/<lesson>/<part>_drawing.py`), importing `drawkit`. The script is the master copy of the drawing.
3. **Choose the dimensions** by the rules below. Write down in the script's docstring why each functional dimension was chosen.
4. **Render and inspect.** Run with `FONTCONFIG_FILE=~/fonts.conf`. Look at the full sheet, then crop the dense areas (each dimensioned view, the title block) at full resolution. Check for text touching a line, extension lines crossing each other, and anything touching the border or title block.
5. **Grade it** against the current Comment Register (`grading/ME1670 Comment Register *.md`), exactly as a student submission: first read, every core check, every applicable comment with evidence, notes for Marty. Fix every applicable comment. If the drawing exposes a gap in the register, propose an entry instead of working around it.
6. **Marty reviews** the PDF, and the drawing is iterated until he approves it.
7. **Deliver.** The PDF goes to Dropbox `ME1670 Spring 2027/Canvas Build/build-figures/`, and the script and any plan changes go on a branch with a PR. Binaries stay out of the repo. A build step puts the PDF into the course when the lesson is built.

## Conventions

**Standards.** ASME Y14.5-2018 for dimensioning, Y14.3 for views, Y14.2 for lines and lettering. Course rules from the Comment Register apply on top.

**Sheet and views.**
- ANSI B landscape at 1:1 is the default. Choose the sheet and scale so the views fill it (register L14). Larger parts go to a larger sheet before a smaller scale.
- Third-angle projection: top view above the front, right view to the right. Use only the views needed to define the part.
- One part per sheet.
- A shaded isometric (course steel blue, `drawkit.iso`) for orientation, with no dimensions on it.

**Lines and lettering** (all in `drawkit`):
- Lines: visible 0.6, everything else 0.3. Centerline dash 14 2 3 2, hidden 3 1.5.
- Extension lines start 1.5 from the part and run 3 past the dimension line.
- Arrowheads are filled, 3 long and 1 wide.
- Lettering is Roboto, unidirectional. Tutorial, quiz and lesson sheets use 6.5 mm (`lettering(6.5)` at the top of the script), about double the 3.5 mm default, so the text still reads when a view is cropped onto a Canvas page (Marty, Dec 5). Arrowheads and dimension offsets scale with it: multiply offsets by the factor `lettering` returns. Notes use about 4.6 mm. Choose the scale with this lettering in mind; the yoke went from 1.5:1 to 1:1 to make room.
- Where a span is too short for the arrows and the text together, set the text beside the dimension line (`side='right'` or `'left'` on `vdim` and `to_centerline`).
- Metric values have no trailing zeros, and values under 1 get a leading zero.

**Dimensioning rules** (Marty's rulings, Dec 5, 2026):
- **Dimension what matters functionally.**
  - For a V-groove that means the included angle between the faces, the depth down into the groove, and the opening. A flank angle to the face, or the web between grooves, says the same thing less usefully.
  - A value that follows from the functional ones is left off.
- **Every feature gets a size and a location.**
  - Centerlines show symmetry, but they are not locations.
  - Tie each centerline to an edge with a dimension (`Sheet.to_centerline`). When the centerlines mark the part origin, that locates the origin in all three directions.
  - A symmetric feature is then located by its size, centered on a located centerline.
- **No closed chains.** If a value can be added up from other dimensions, one of them comes off. For example, 4X 10 with a 40 opening and a 60 overall closes the chain, so the 4X 10 was dropped. Reference dimensions are only for a closed chain, so a dimension that isn't part of a full chain is a regular dimension, never in parentheses.
- **Count notation goes first,** as in 2X 40, for features that repeat, including mirrored ones.
- **No TYP** (Marty, Dec 11). Y14.5 no longer uses it. Give a count (4X) for repeated features, or a general note for a value that holds everywhere (for example a wall thickness), dimensioned once.
- **Placement.**
  - Dimensions go outside the part, on the view that shows the feature's shape.
  - Shorter dimensions sit inside longer ones, and related dimensions sit in line (the slot location 24 in line with its 2X 12).
  - Extension lines may cross the part but not each other, where that can be avoided.
  - No line ever crosses dimension text. A centerline gets a break where text sits on it.
- **Never dimension to a hidden line** (register D23) or to a tangent point (D21).
- **Thread callouts carry the tolerance class,** for example M10 X 1.25 - 6H THRU, with any countersink or counterbore in the same callout (Marty, Dec 5).

**Title block.**
- Title, course and module, scale, size and sheet.
- General note, in the form the ANSI templates use, with labeled values (not a slash):
  UNLESS OTHERWISE SPECIFIED: / DIMENSIONS ARE IN MILLIMETERS / TOLERANCES: / LINEAR ±0.1 / ANGULAR ±0.5°.
  One linear value is right for metric, because metric decimal places don't state a tolerance (Y14.5 5.3.1). ±0.1 matches our printers and the Individual Project's acceptable range. Since the units are in the title block, the NOTES don't repeat them (Marty, Dec 5).
- DRAWN: M. JACOBSON and the date (Marty is responsible for course drawings).
- Third-angle symbol.

**Notes.**
1. Interpret per ASME Y14.5-2018.
2. What the centerlines mark (symmetry, origin).
3. Anything the views cannot show, such as a feature running the full length.

Notes describe the finished part, never the modeling steps.

## drawkit at a glance

| Call | Use |
|---|---|
| `lettering(h)` | Set the lettering height for the sheet (6.5 for tutorials); returns the factor for dimension offsets |
| `Sheet('B')` | New sheet, ANSI A, B or C |
| `Sheet.front / top / right(cx, cy)` | Third-angle view mappers from part to sheet coordinates |
| `outline, visible, hidden, centerline` | Geometry and lines |
| `hdim, vdim` | Linear dimensions. `ext=(False, True)` shares an extension line another dimension already draws; `text_at` moves text out of a narrow gap; `side` sets vdim text beside the line |
| `hdim_small` | A gap too small for text: arrows point in from outside, text after the right arrow |
| `to_centerline` | Locate a centerline from an edge; the centerline carries on as the extension line |
| `angle` | Angle arc with arrows on both lines, text knocked out |
| `notes, title_block, iso, save` | Sheet furniture and SVG, PDF and PNG export |
