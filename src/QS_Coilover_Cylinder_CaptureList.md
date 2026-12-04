| # | File | State to capture | Callouts |
|---|---|---|---|
| 1 | cyl_s01_units | New part, unit menu open at bottom right of status bar, MMGS checked | 1 unit button, 2 MMGS |
| 2 | cyl_f1_01_boss | Boss-Extrude1 PropertyManager with preview (Marty d5274e0d, retake at 54) | 1 Blind, 2 165 |
| 3 | cyl_f1_02_status | Two panels joined: status bar with Diameter 54mm, then both end edges selected and status bar Distance 165mm | 1 first edge, 2 second edge, 3 status bar |
| 4 | cyl_f2_01_draft | Boss-Extrude2 PropertyManager: Blind 10, Merge result, draft 40 deg, Draft outward unchecked, preview (Marty 5315df7c) | 1 depth 10, 2 draft button, 3 40 deg, 4 Draft outward |
| 5 | cyl_f3_01_boss | Boss-Extrude3 PropertyManager: Blind 37, preview (Marty 9e9560fe) | 1 depth 37, 2 draft off |
| 6 | cyl_f4_01_face | Fillet PropertyManager, Face<1>, radius 18, yellow preview (Marty 675a6464) | 1 Face<1>, 2 radius 18, 3 check |
| 7 | cyl_f5_01_edges | Fillet PropertyManager, Edge<1> and Edge<2>, radius 4, preview (Marty 9ac13fb6) | 1 edge list, 2 first edge, 3 second edge, 4 radius 4 |
| 8 | cyl_f6_01_plane | Top Plane sketch, Normal To, shortcut bar (S) open at the pointer | 1 Top Plane, 2 shortcut bar |
| 9 | cyl_f6_02_lines | Centerline from the origin along the axis and a short horizontal line from the dome top | 1 origin click, 2 centerline end, 3 line start at dome top, 4 line end |
| 10 | cyl_f6_03_rect | Rough oversized rectangle hanging off the horizontal line, still blue | 1 first corner on the line, 2 second corner |
| 11 | cyl_f6_04_mirror | Mirror Entities PropertyManager with rectangle lines and centerline picked, preview of second rectangle | 1 entities box, 2 Mirror about, 3 centerline |
| 12 | cyl_f6_05_dims | Sketch with 60, 16, 37 dimensions (Marty 452342ba), purple pills where values are arbitrary | 1 60, 2 16, 3 37 |
| 13 | cyl_f6_06_defined | Fully defined black flats sketch, status bar Fully Defined | 1 status bar |
| 14 | cyl_f6_07_cut | Cut-Extrude1 PropertyManager, Through All - Both, preview (Marty 123adcd4) | 1 Through All - Both, 2 check |
| 15 | cyl_f7_01_fillet | Fillet PropertyManager, Edge<1> Edge<2>, radius 2, preview (Marty 1395ac13) | 1 edge list, 2 radius 2 |
| 16 | cyl_f8_01_sketch | Flat face sketch, circle and dome round edge selected, Add Relations with Concentric | 1 circle, 2 dome edge, 3 Concentric |
| 17 | cyl_f8_02_dim | Ø26 dimension placed outside, status bar Fully Defined, purple pill 26 | 1 circle, 2 placement |
| 18 | cyl_f8_03_cut | Cut-Extrude2 PropertyManager, Through All - Both, preview (Marty 847ad42e) | 1 end condition, 2 check |
| 19 | cyl_f9_01_sketch | Right Plane sketch, Ø27.2 circle concentric with eye bore, Fully Defined | 1 circle, 2 27.2 dimension |
| 20 | cyl_f9_02_cut | Cut-Extrude3 PropertyManager: From Offset 5.25, Blind 1.3, preview ring near one flat | 1 From Offset, 2 5.25, 3 Blind 1.3, 4 preview |
| 21 | cyl_f9_03_mirror | Mirror PropertyManager with flyout tree open, Right Plane and Cut-Extrude3 picked | 1 tree arrow, 2 Right Plane, 3 Cut-Extrude3 |
| 22 | cyl_f9_04_status_measure | Close view into the eye, two inner groove edges selected, status bar Distance 10.5mm (Marty 0f9b3e71 is a draft) | 1 first edge, 2 second edge, 3 status bar |
| 23 | cyl_f10_01_cut | Cut-Extrude4 PropertyManager, Blind 165, Ø15 sketch on end face (Marty 1fecc8f3) | 1 Ø15, 2 Blind 165 |
| 24 | cyl_f11_01_chamfer | Chamfer PropertyManager, Edge<1>, 2 mm, 45 deg, preview (Marty 411c6196) | 1 edge, 2 distance 2, 3 angle 45 |
| 25 | cyl_f12_01_thread | Thread PropertyManager: Edge<1>, Offset 10, Blind 165, Metric Die M48x3.0, pink preview (retake of Marty 52cae886) | 1 edge, 2 offset, 3 end condition, 4 type and size |
| 26 | cyl_mass_final | Mass Properties dialog after Thread1 | 1 mass, 2 volume, 3 center of mass |
| 27 | cyl_final_iso | Finished part, isometric, eye end visible | none |

## Capture notes
- Capture part: `Rebuild/claude/Cylinder-Tutorial.SLDPRT`, rebuilt from Marty's Cylinder.SLDPRT tree. Never overwrite his file.
- Greenshot F8, native 1920 x 1080 PNG into `Rebuild/claude`, 5 s between shots. Plain White background, triad off, Instant3D off, MMGS.
- Number captures `NN_name.png` so `rod_shots2.py` picks them up as `SRC[NN]`. Callout coordinates go in `cylinder_run.py` (same pattern as `rod_run2.py`).
- Confirmed by Marty: flats sketch on Top Plane, groove mid plane is Right Plane, Thread1 stays Metric Die M48x3.0 (only the OD and drawing note changed). Still read the exact relations in the flats sketch from his tree.
- Mass checks: read volume and mass after Boss-Extrude3, Fillet2, the grooves, and Thread1, then replace TBD in `cylinder_make_page.py`.

## New icons (36 px crops from native frames)
centerline, line, mirror_entities, mirror. Reuse from the Rod, Nut and Rod End sets: sketch, circle, rectangle, smart_dimension, extruded_boss, extruded_cut, fillet, chamfer, mass_properties, convert_entities, thread.

## Reused figures
None. The refresher on this page is a key table only; mouse and sketch-state figures live on the Preload Nut page.
