# QS Coilover Cylinder: page plan (scaffolding level 2, second guided page)

Companion to QS_Coilover_Cylinder_SPEC.md (features), ME1670_SW_Tutorial_Style_Guide.md (look) and QS_Coilover_PreloadNut_PagePlan.md (tools taught before this page). First drafted 2026-11-21, reworked the same evening for the new series order, lightened and approved by Marty that night ("the cylinder is extensive currently and lightening it a bit will be helpful").

## Where it sits
Series order (Marty, Nov 21): Piston Rod, Preload Nut, Cylinder, Spring Seat, Rod End.
- Piston Rod: level 1, every click, concept explainers.
- Preload Nut: level 2, first guided page, full refresher card, first full treatment of Convert Entities, edge fillet, Extruded Cut with Through All, sketch on a model face, center rectangle, Circular Pattern and the Thread tool.
- Cylinder: level 2, lighter than the Nut. Full clicks only for what is still new. The Cylinder is the page where flats, eye bore, grooves, offset cut and Mirror get their full treatment, because the Rod End reuses them.
- Spring Seat: page already built.
- Rod End: level 3, terse.

## Tools already taught (running list)
- **Rod:** new part, sketch on a plane, circle, Smart Dimension, Modify box, Extruded Boss, Chamfer, Mass Properties, view keys (Ctrl+1 to Ctrl+8), mouse navigation, sketch states.
- **Nut:** Convert Entities, edge Fillet, Extruded Cut, Through All, sketch on a model face, center rectangle, Circular Pattern, multi-edge Chamfer, Thread tool (Metric Tap, looks only), status bar measuring, pro tips D, W and Ctrl+B.
- **Cylinder adds:** draft in an extrude, face fillet, centerline, line, corner rectangle, Mirror Entities, draw wonky, Through All - Both, Concentric, Offset start cut, Mirror feature, pro tips S, Esc and Enter.

## Decisions (approved Nov 21)
- Refresher is a key table only (views, F, W and D, Ctrl+Z) plus one line pointing back to the Nut for mouse navigation and sketch colors. No Rod figures on this page.
- Set Up keeps the units card (Marty asked to show the status bar unit switch). Material and save are one line of text.
- Feature 1: one extrude picture and one status bar card (diameter 54, then Ctrl click for 165). No status bar tip box.
- Feature 2: Convert Entities is text only. One draft card with full callouts and the Try it. No D or W tip boxes.
- Feature 4: no Fillet button card. The face pick card and its help box stay.
- Feature 6: centerline and line share one card (7 cards total). S and Esc tips stay. Ctrl+B tip removed, the step just says exit the sketch.
- Feature 12: one Thread picture. The "looks only" hint is two lines with a pointer to the Nut.
- Result: 27 screenshot cards (was 36). Four new icons: centerline, line, mirror_entities, mirror.

## Phases
Unchanged. Body (Boss-Extrude1 to 3), Shape the End (Fillet1, Fillet2), Eye (Cut-Extrude1, Fillet3, Cut-Extrude2, Cut-Extrude3 plus Mirror), Threaded End (Cut-Extrude4, Chamfer1, Thread1).

## Pro tip boxes on this page
S (first sketch on the eye), Esc (wonky sketch), Enter (Fillet2 right after Fillet1). Ctrl+8 appears in steps only.

## Explore nudges
Draft outward toggle (feature 2), Reverse Direction on the groove offset (feature 9).

## Checks
Volume and mass in 6061-T6 after Boss-Extrude3, after Fillet2, after the grooves, and final. Measurement checks: 165 and 10.5 by status bar.

## Open questions
- Does the Spring Seat page depend on anything the Cylinder teaches? It was built before the order was set.
