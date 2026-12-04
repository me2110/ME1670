# QS Coilover Part 1: Piston Rod (build spec and capture list)

Status (2026-11-21): complete. Page built with vector figures, drawing crops, and 29 real SolidWorks 2025 screenshots with callouts. Screenshots were captured by zooming on the SolidWorks window (native resolution, saved as JPEG, upscaled 2x for callouts), so Greenshot was not used. Pipeline matches ME1670_SW_Tutorial_Style_Guide.md.

## Part
- File: PistonRod.SLDPRT (name is my choice, rename if preferred)
- Ø15 x 208 rod, 1 x 45 deg chamfer on both end edges, 4130 steel (library entry AISI 4130 Steel, normalized at 870C, density 7850 kg/m3, confirmed in SolidWorks 2025)
- Mates with: threads onto the Rod End (thread not modeled), slides through the Ø15 bore of the Cylinder

## Drawing notes (final, Marty approved wording with my split of material and finish)
1. DIMENSIONS IN MM
2. MATERIAL: 4130 STEEL
3. GROUND FINISH ON DIAMETER, Ra 0.4 µm
4. ROD THREADS ONTO THE ROD END. THREAD NOT SHOWN.
5. REMOVE ALL BURRS AND SHARP EDGES.
Views: end view (circle, Ø15 callout), side view with break, 208 dimension with break symbol, 2X 1 X 45° chamfer callout, 0.4 surface finish symbol, centerlines, isometric. Tutorial covers the model only, not making the drawing.

## Build order and decisions
- Page order: intro, drawing, stage overview, Read the Drawing, Set Up the Part, 1 Sketch, 2 Extrude, Move Around the Part, 3 Chamfer, Final Check, Another Way.
- Very first tutorial in the series, so every click is explicit (open SolidWorks, New, Part, units, save, window tour, plane pick, checking the *Front view label).
- Vector concept figures added: planes and origin, sketch states (blue/black/red), extrude concept (Blind, Reverse Direction), mouse navigation, standard views mapped to drawing views (Ctrl+1 Front is the circle, Ctrl+4 Right is the long view), chamfer pick (edge vs face), chamfer options (Angle Distance vs Distance Distance), line types, projection ties between the two views, annotated drawing with 10 numbered callouts.
- Material is in Set Up (same as Spring Seat). The stage overview ends with a "Done" panel, not a material step.
- Chamfer is one feature with both edges (Ctrl+click after rotating the part), matching the 2X callout. This also practices rotating the view.
- Mass check: the tutorial gives VOLUME as the check value, since it does not depend on material. Volume after extrude 36756.63 mm³, after chamfer 36711.60 mm³. Mass confirmed in SolidWorks: 288.54 g after the extrude, 288.19 g after the chamfer, surface area 10097.39 mm², center of mass (0, 0, 104).
- Extrude along +Z from the Front Plane, so the isometric rod points toward the viewer.

## Findings from the live capture
- SolidWorks turns the view to face the plane when a sketch starts, so the tutorial says to check for *Front. Ctrl+8 on a view already facing the plane flips to *Back with mirrored text, so the page tells students to press it at most once.
- New part opens in MMGS already. The origin is hidden until a sketch starts, so the window tour does not point at it.
- The Material library holds two 4130 entries (annealed at 865C, normalized at 870C). The page names the normalized one.
- The chamfer dialog defaults to Angle Distance with Distance 10 and Angle 45. Students type 1 and Tab.
- Saved as PistonRod.SLDPRT in the QS Coilover Rebuild Dropbox folder next to Rod.SLDPRT (Marty's own).

## Open items
- Raw captures are JPEG zoom grabs at 1456 px wide. Recapture at 1920 wide with Greenshot if sharper figures are wanted.
- Spot check the drawing symbol crops once more against the final Rod.PNG.

## Capture list (all captured 2026-11-21, SolidWorks 2025 Student Edition, MMGS)
| # | File | State to capture | Callouts |
|---|---|---|---|
| 1 | rod_s01_new_button | SolidWorks open, no document | New button |
| 2 | rod_s02_new_dialog | New SOLIDWORKS Document dialog | 1 Part, 2 OK |
| 3 | rod_s03_window_tour | Empty part, full window | 1 CommandManager, 2 FeatureManager, 3 graphics area and origin, 4 Heads-up View toolbar, 5 status bar |
| 4 | rod_s04_units | Unit selector menu open, MMGS | MMGS |
| 5 | rod_s05_save | Save As dialog, name PistonRod | 1 name, 2 Save |
| 6 | rod_s06_material_menu | Material right-clicked | Edit Material |
| 7 | rod_s07_material_dialog | Material dialog, 4130 typed, entry picked | 1 search, 2 entry, 3 Apply, 4 Close |
| 8 | rod_f1_01_front_plane | Front Plane selected, pop-up toolbar | 1 Front Plane, 2 Sketch |
| 9 | rod_f1_02_normal_to | Plane facing viewer, label *Front | 1 view label, 2 plane |
| 10 | rod_f1_03_circle_tool | Sketch tab | Circle |
| 11 | rod_f1_04_circle | Circle being drawn | 1 origin click, 2 second click |
| 12 | rod_f1_05_under | Full window, blue circle | status bar Under Defined |
| 13 | rod_f1_06_dim | Smart Dimension on circle | 1 circle, 2 placement, purple pill Ø15 |
| 14 | rod_f1_07_modify | Modify box | 1 value 15, 2 check |
| 15 | rod_f1_08_defined | Full window | status bar Fully Defined |
| 16 | rod_f2_01_boss_button | Features tab | Extruded Boss/Base |
| 17 | rod_f2_02_boss | PropertyManager, preview | 1 Blind, 2 depth 208, 3 check |
| 18 | rod_f2_03_result | Isometric, Boss-Extrude1 in tree | none |
| 19 | rod_mass_button | Evaluate tab | Mass Properties |
| 20 | rod_mass_extrude | Mass Properties dialog | volume 36756.63 |
| 21 | rod_f3_01_chamfer_menu | Fillet drop-down open | 1 arrow, 2 Chamfer |
| 22 | rod_f3_02_first_edge | Chamfer PropertyManager, first end edge picked | 1 Angle Distance, 2 edge, 3 distance 1, 4 angle 45 |
| 23 | rod_f3_03_rotate | Rod rotated, far end facing | none |
| 24 | rod_f3_04_second_edge | Two edges listed, preview both ends | 1 far edge, 2 check |
| 25 | rod_f3_05_result | Chamfer1 in tree | none |
| 26 | rod_mass_chamfer | Mass Properties dialog | volume 36711.60 |
| 27 | rod_mass_final | Mass Properties dialog | mass, volume, center of mass |
| 28 | rod_final_iso | Finished rod, isometric | none |
| 29 | rod_final_end | Close view of one chamfered end | none |

## Files
Scripts: rod_lib.py (renderer and SVG helpers), rod_stages.py, rod_concepts.py, rod_dwg.py, rod_shots.py (callouts on raw captures), rod_make_page.py. Raw captures live in raw/, figures in fig/ (all in PistonRod_build.zip, delivered to Marty). Run with FONTCONFIG_FILE=fonts.conf and static Roboto Regular and Bold in ~/.fonts/roboto, cairosvg and Pillow installed (no CadQuery needed). Page: QS_Coilover_PistonRod.html, alt text: QS_Coilover_PistonRod_alt_text.md.
