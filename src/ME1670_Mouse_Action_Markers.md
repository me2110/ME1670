# Mouse action markers for tutorial figures (adopted Nov 28, 2026)

Part of `claude/ME1670_SW_Tutorial_Style_Guide.md` Section 7 (Figures and callouts). Where the two disagree on markers, this doc wins. Started on the Visualize page, where Marty liked the drag arrows and purple action labels and asked to bring them to the earlier figures.

## The rule
A red numbered badge still marks **where** and **in what order**. When a plain left click is not the action, add a marker that shows **how**.

| Action | Marker |
|---|---|
| Left click | Badge only (unchanged) |
| Drag an object (appearance, sketch point, rectangle corner, rollback bar, a mechanism) | Green curved arrow, dot at the press point, head at the release point, purple "Drag" pill |
| Slider | Green arrow along the track (two heads if either way works), "Slide" pill |
| Double-click | Purple "Double-click" pill beside the badge |
| Right-click | Purple "Right-click" pill near the item, with the menu shown in the same figure |
| Ctrl+click, Shift+click | Purple "Ctrl+click" / "Shift+click" pill on the second and later picks. The first pick stays a plain badge |
| Hover (tooltips, temporary axes, preview before click) | Purple "Hover" pill |
| Rotate or pan the view (middle-drag, Ctrl+middle-drag, arrow keys) | Orange curved arrow (#ff8c1a, the Rod mouse navigation figure orange), no start dot, "Wheel drag" pill |
| Keyboard shortcut in the step | No figure marker. The key goes in the step text in bold |
| Adding picks to a PropertyManager list (Fillet, Chamfer edges) | No marker. Plain clicks add to the list |

Colors: badge red #b3261e, drag green #03893d, view orange #ff8c1a, pill purple #6A3D9A (same as the value pills). Arrows have an even white outline (the arrowhead outline grows about the triangle's incenter). Pills sit near the action, never over the target. Draw order: arrows, boxes and rings, pills, badges.

## Engine
- `claude/tut_markers.py` holds the drawing code (a copy also lives in `claude/dd_figkit/`). `mark(src, dst, items, R)` overlays markers on a finished figure in its own pixel coordinates. Items: `('a', x1,y1,x2,y2, bend, heads)` drag arrow, `('v', ...)` view arrow, `('t', text, x, y)` pill, `('c', n, cx,cy,rad, dx,dy)` ring.
- Badge radius R: default follows the shot engines. Use `R=14` for the older Spring Seat and Rod End screenshots and `R=40` for the 2x vector figures (Dos and Don'ts), so pills read at the size of the figure labels.
- `claude/rod_shots2.py` (updated Nov 28) uses the same code, so any run file can add `('a', ...)`, `('v', ...)` and `('t', ...)` items, each with an optional panel index last. Old run files render the same as before.
- `claude/viz_shots.py` has its own copy (Visualize page). Move it onto `tut_markers.py` the next time that page is rebuilt.

## Done (Nov 28, 2026)

### Coilover pages
Run file `claude/coilover_markers_run.py`. Sources were the figures as uploaded (Rod from `rod_images_to_upload`, Cylinder f6_03 from `QS_Coilover_Cylinder_flats_retake`, the rest from each page's `images/` folder). File names are unchanged. Delivered as `QS Coilover/Coilover_Mouse_Markers.zip` (one folder per page).

| Page | Figure | Marker added | Suggested text or alt text change |
|---|---|---|---|
| Piston Rod | rod_s06_material_menu | Right-click pill | Alt: add "A Right-click label points to the menu." |
| Piston Rod | rod_f3_03_rotate | Orange view arrow, Wheel drag pill | Alt: add "An orange arrow labeled Wheel drag shows the view turning." |
| Piston Rod | rod_f3_04_second_edge | Ctrl+click pill by edge 1 | Alt: "1, the far end edge, Ctrl+clicked." |
| Preload Nut | nut_f5_01_sketch | Drag arrow from the quarter point out to the corner, Drag pill | Alt: add "A green arrow shows the drag from the center to a corner." |
| Cylinder | cyl_f1_02_status | Ctrl+click pill by ring 3 | None (alt already says Ctrl+clicked) |
| Cylinder | cyl_f6_03_rect | Drag arrow from corner 1 to corner 2, Drag pill | Alt: add "A green arrow shows the drag from 1 to 2." |
| Spring Seat | seat_s01_material_menu | Right-click pill | Alt: add "A Right-click label sits under the tree." |
| Spring Seat | seat_f7_03_midpoint | Ctrl+click pill by the origin | Alt: "2, the origin, Ctrl+clicked." |
| Spring Seat | seat_f6_01_fillet | Orange view arrow, Wheel drag pill | Step: "Turn the view (wheel drag or arrow keys) to look up into the recess." |
| Spring Seat | seat_f8_01_fillet | Orange view arrow, Wheel drag pill | Step: "Turn the view (wheel drag or arrow keys) to look up under the flange." |
| Rod End | rodend_s01_material_menu | Right-click pill | Alt: add "A Right-click label sits under the tree." |
| Rod End | rodend_f2_05_coincident | Ctrl+click pill by the silhouette edge | Alt: "neck silhouette edge (2, Ctrl+clicked)" |
| Rod End | rodend_f3_02_concentric | Ctrl+click pill by the round edge | Alt: "the flat's round edge (2, Ctrl+clicked)" |
| Rod End | rodend_f4_02_back_edge | Orange view arrow, Wheel drag pill | Step: "Rotate the view (wheel drag or arrow keys) and click the back neck-to-ball edge." |

Skipped on purpose: Nut chamfer and Rod End fillet edge lists (plain clicks add to the list), Cylinder f8_01 (the figure shows the result, not the Ctrl+click), Cylinder f9_04 (no badges, too small).

### Assembly Dos and Don'ts
Figures re-rendered with `claude/dd_figkit` (figs_asm.py functions unchanged), then `claude/dd_figkit/dd_markers_run.py`. Delivered in `QS Coilover/DosDonts_Mouse_Markers.zip` (AssemblyDosDonts folder), same file names.

| Figure | Marker added | Suggested alt text change |
|---|---|---|
| asm_hover_axes | Hover pill under each of the three cursors | Add "Each cursor is labeled Hover." |
| asm_motion_test | Drag arrow on the crank in the start panel, Drag pill | Add "A green arrow on the first crank shows it being dragged." |
| asm_extract_zip | Double-click pill on the avoid side, Right-click pill by the menu on the preferred side | Add "The avoid side is labeled Double-click, the preferred side Right-click." |

### New figures (Part Dos and Don'ts and the tutorials)
Script `claude/dd_figkit/figs_e.py`, markers `claude/dd_figkit/figs_e_markers.py`. Same zip, PartDosDonts folder. Not yet placed on any page.

| Figure | What it shows | Suggested placement | Alt text |
|---|---|---|---|
| pm_draw_wonky | Avoid: a sketch drawn to look right, where a nearly vertical side snapped Vertical, so the 80° angle the design needs makes it Over Defined. Preferred: 1, a quadrilateral drawn clearly wrong, all blue; 2, the same sketch pulled into shape by H and V relations and 60, 30 and 80° dimensions, Fully Defined. | Part page, new item near the sketch items (draw wonky on purpose). Also the Cylinder's "Draw wonky" hint box | Avoid, a rectangle-like sketch whose right side snapped Vertical automatically, with a red 80 degree angle dimension and the status Over Defined. Preferred, a lopsided blue four-sided sketch marked Under Defined, then the same sketch made black and Fully Defined by Horizontal and Vertical relations and dimensions of 60, 30 and 80 degrees. |
| pm_drag_blue | 1, an Under Defined rectangle with its right edge blue, a dashed copy stretched wider, and a green Drag arrow; 2, the same rectangle with a 40 width added, Fully Defined. Caption: slides means a location, stretches a size, turns an angle or a Horizontal; Ctrl+Z after the test drag. | Every "Drag a blue line or point" help box (Rod, Nut, Cylinder, Spring Seat, Rod End), and Part item on fully defining sketches | Two panels. 1, a rectangle on the origin with a height of 20, its right, top and bottom lines blue, a dashed copy stretched to the right, and a green arrow labeled Drag on the right edge, status Under Defined. 2, the same rectangle with a width of 40 added, all black, status Fully Defined. |
| pm_rollback_bar | Avoid: Fillet1 and Chamfer1 deleted and remade as Fillet2 and Chamfer2 so Cut-Extrude2 could go first. Preferred: the rollback bar dragged up under Cut-Extrude2 (green Drag arrow from its old place at the end), Fillet1 and Chamfer1 greyed, rolled back, not deleted. | Part item 25, Use the rollback bar | Avoid, a feature tree where Fillet2 and Chamfer2 are highlighted red, remade after Fillet1 and Chamfer1 were deleted to fit in Cut-Extrude2. Preferred, the same tree with the blue rollback bar dragged up just below the new Cut-Extrude2, a green arrow labeled Drag from the dashed end position, and Fillet1 and Chamfer1 greyed out below the bar. |

## Still to do
- Place the three new figures on their pages and add the alt text above to each page's alt text file.
- New pages use the markers from the start through `rod_shots2.py` items.
