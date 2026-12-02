# QS Coilover Part 2: Cylinder (build spec)

Status (2026-11-21 night): BUILT. 25 native Greenshot captures (Rebuild/claude, 21_17_42 to 22_30_24), page published at https://claude.ai/artifact/1CtkeyWh9nipJ5rnVxxTqr ("QS Coilover: Cylinder"), Canvas zip at Dropbox QS Coilover/QS_Coilover_Cylinder_canvas.zip. Not yet in Canvas (needs upload and the image id swap). Level 2 page per ME1670_SW_Tutorial_Style_Guide.md. Plan: QS_Coilover_Cylinder_PagePlan.md.

## Part records (Marty's part, read from Cylinder-Tutorial.SLDPRT, material 6061 Alloy)
| Stage | Volume mm³ | Mass g |
|---|---|---|
| After Boss-Extrude3 | 434661.47 | 1173.59 |
| After Fillet2 | 428276.15 | 1156.35 |
| After the grooves (Mirror1) | 404753.82 | 1092.84 |
| Final (with Thread1) | 351390.61 | 948.75 |
Surface area 59502.56 mm², center of mass (0, -0.01, 74.99). CadQuery model matched the first three stages to within 1 mm³.

## Findings at capture
- Material in Marty's tree is **6061 Alloy**, not 6061-T6 (same density). Page says 6061 Alloy; drawing note says 6061-T6.
- Groove cut is **From Offset 6.55, Blind 1.3 back toward the middle** (groove spans 5.25 to 6.55), not Offset 5.25 outward like the Rod End. Page text, help box and alt text follow the part.
- Flats sketch: centerline from origin, line from dome top, mirrored rectangles, 60 / 16 / 37, fully defined.
- Eye circle relations: Concentric0 (to the dome edge) and Diameter2.
- Status bar groove check uses Marty's own screenshot (0f9b3e71-image.png, 255 x 402).
- Five PropertyManager frames had a stale Depth tooltip; removed in post with `sw_tutorial_detip.py` (panel patched from a clean same-layout frame, background filled by column, silhouette refit). Graphics crop for Cut-Extrude3 starts right of the patched area.
- `computer_open_application` on a running SolidWorks tries to start a second copy and fails with "desktop application resources exceeded". Marty's screen was left with that error box open.

## Scripts (project, run from one folder)
`cylinder_model.py`, `cylinder_render.py`, `cylinder_fig_stages.py`, `cylinder_dwg_crops.py`, `cylinder_run.py` (callouts, needs gs/all/NN_*.png and rod_shots2.py), `sw_tutorial_detip.py`, `cylinder_make_page.py`.

## Feature summary
Ø54 × 165 (Front Plane) → Convert + Blind 10, draft 40 → Convert + Blind 37 → Fillet1 R18 on end face → Fillet2 2X R4 → Cut-Extrude1 flats (Top Plane, Through All - Both) → Fillet3 (tree name Fillet5) 2X R2 → Cut-Extrude2 Ø26 Through All - Both → Cut-Extrude3 Ø27.2 Offset 6.55 Blind 1.3 + Mirror1 about Right Plane → Cut-Extrude4 Ø15 Blind 165 → Chamfer1 2 × 45° → Thread1 Metric Die M48x3.0, Offset 10, Blind 165.

## Drawing (final, 8f81ba6c-image.png)
Notes: mm, 6061-T6, break edges 0.2-0.5, M54x3-6g to mate with preload nut M54x3-6H, grooves per DIN 472. Front view 165 / 10 / 37, 2X R4, 19, SR18, 40°, Ø26 THRU, 2 × 45°, (157), (212). Section A-A, Detail B 2:1. Tolerances deferred.
