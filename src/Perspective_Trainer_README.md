# Perspective Trainer (ME1670)

A single-file web app for practicing 2-point perspective. The code is `claude/Perspective_Trainer_index.html`. Its look and feel follow `claude/ME1670_Teaching_App_Style_Guide.md`.

## Tabs

- **Build a figure.** Students construct a figure from a given front edge.
  - Figures: a cube, three rectangular prisms (3x1x1, 1x2x1, 1x1x2), and vertical or horizontal cylinders.
  - Each line colors itself by where it points: blue to the length VP, orange to the width VP, green for vertical, red for neither.
  - Ellipses: drag a center dot, swing the minor axis handle, and slide the degree. The ellipse sizes itself to the face the student built.
  - **Check my work** scores Rules 35%, Construction 45% and Proportion 20%. It then overlays the correct construction and shows feedback on the drawing.
- **Proportion drill.** Students drag the two verticals until the box reads as a cube. Letting go shows the module they drew (for example 1.30 L x 0.90 W x 1.00 H) and the true cube.
- **Ellipse drill.** Each round is a random vertical or horizontal cylinder, with the VPs off the page. Students set the axis and degree of the front ellipse, then the back one, and each is scored against the true projected circle.
- **Cutting edges** (added Dec 1, cylinders added Dec 2). Each round is a random solid made of boxes added together and cut away, with the VPs off the page.
  - About 30% of solids also get a cylindrical cut, through-all along a random axis. Most are through-holes; the rest are rounded notches along an outside edge.
  - Every visible edge starts thin. Students click lines to make them bold, then press **Check my work**.
  - A line is a cutting edge where you see past the object: right beyond it is the background or a surface clearly farther back. This is the same test `hd3d.py` uses for the hand drawing figures.
  - On a hole rim, the arc that hides part of the inner wall is a cutting edge and the arc where the visible wall meets the face is an object line. Curves split where the weight changes.
  - Lines are split where other lines meet them, since the weight can change there.
  - Scoring is by line length. Feedback separates the outline from cutting edges inside the outline and counts object lines made bold. Missed cutting edges show red and over-bold lines show amber.
  - Shade faces (S) tints the faces to help read the form.

## Modes

- **Ruled:** the VPs are on the page and lines snap to them.
- **By eye:** the VPs are off the page and lines are graded on their angle.

## Linking a specific setup

The URL carries the setup:

- `?fig=cube&mode=ruled&seed=1234` for one exact build problem. Figure keys: cube, prismL, prismW, prismH, cylV, cylL, cylW.
- `?tab=drill&mode=eye` opens the proportion drill.
- `?tab=ellipse` opens the ellipse drill.
- `?tab=cut` opens the cutting edges drill.

The **Copy link to this setup** button produces the link for the current build problem. Setup links only work when the app is hosted at a fixed address; from a Canvas file the address changes, so students pick the setup in the panel instead.

## In Canvas (decided Nov 28)

The app goes into Canvas as a flat HTML file, not a hosted site.

- **Page:** "HD Perspective Trainer" in Module 3, right after "HD Perspective Construction: Cubes". It gives a short intro and an "Open the Perspective Trainer" button that opens the file in a new tab.
- **Build folder:** `Dropbox/ME1670 Spring 2027/Canvas Build/hd-perspective-trainer/` holds `canvas_body.html`, `images/pt_perspective_trainer.html` (a copy of the app) and `alt_text.md`. The page has no images.
- **Build note:** the page links the app with `href="images/..."`, and `build_imscc.py` only rewrites `src` links, so the final build has to handle this link too.
- **Check after import:** open the page as a student and make sure the app runs from the button. Canvas runs scripts in uploaded HTML files when they open in a new tab, but a school can turn that off. If it's blocked, students can download the file and open it in their browser, or the app can go on GitHub Pages instead.
- **If the app changes,** copy the new version into the build folder as `images/pt_perspective_trainer.html` before the final build. As of Dec 2 the build folder copy is out of date (3 tabs, no cutting edges).

Scores are practice only and are not stored. Students can download a PNG from the Build tab that shows their name, the setup and the score.

## Notes for future edits

- **No `confirm()`, `alert()` or `prompt()`.** Canvas iframes block them. Use the Undo toast instead.
- **Grading tolerances are at the top of the script** in `TOL`, with the proportion band in `PROP_FULL` and `PROP_ZERO`. The cutting edge depth threshold is in `ceClassify` (0.22 of a unit).
- **Cutting edges geometry is exact CSG.** `ceInside` tests a point against add boxes, cut boxes and cut cylinders, and `ceRay` casts sight lines against all of them. Edges are found by testing candidate lines and circles with a four-quadrant probe (`ceIsEdge`). Cylinders that run tangent to a box face are rejected (`ceTangent`) because they leave a knife-edge sliver with no crease to draw. Each seed rerolls internally, so every seed gives a unique solid.
- **Phone layout:** below 640 px the four tabs form a 2x2 grid.
- **Ellipses accept two right answers.** The grader takes either the drafting convention (center at the diagonal crossing, minor axis on the cylinder axis) or the true projected ellipse.
- **Font:** Roboto Flex from Google Fonts, falling back to the system font.
