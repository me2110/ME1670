# QS Preload Nut: page plan (level 2, first guided page). BUILT 2026-11-21, bore corrected to Ø51 2026-11-29

Companion to ME1670_SW_Tutorial_Style_Guide.md and QS_Coilover_Cylinder_PagePlan.md. Series order: Piston Rod, Preload Nut, Cylinder, Spring Seat, Rod End.

## Part (Marty's tree, now the page build order)
6061 Alloy (density 2700). Mates with the Cylinder thread.
Nov 29: the bore was Ø54 (the major diameter) by mistake. 51 is the M54x3 tap drill (major minus pitch), so the bore is now **Ø51**. Marty's `Rebuild/Preload Nut.SLDPRT` names the bore cut Cut-Extrude2 (Sketch4); the tutorial copy `Rebuild/claude/PreloadNut-Tutorial.SLDPRT` names it Cut-Extrude1 and was updated to 51 and saved. Both give 83.23 g.
| # | Feature | Spec |
|---|---|---|
| 1 | Boss-Extrude1 | Ø80 flange, Blind 8 |
| 2 | Cut-Extrude1 | Ø51 bore, Through All - Both |
| 3 | Boss-Extrude2 | Ø64 hub, Blind 8, Merge. Sketch has the Ø64 circle plus the converted Ø51 bore edge. Red hint box with nut_overlap_regions follows this step |
| 4 | Chamfer1 | 3 edges, 2 x 45 |
| 5 | Cut-Extrude2 | Center rectangle 6 x 10 on the top quarter point of the OD, Through All - Both |
| 6 | Fillet1 | R1, 4 slot edges |
| 7 | CirPattern1 | Seeds Fillet1 and Cut-Extrude2, hub face axis, equal spacing, 360, 6 instances. Try it: 8, then back to 6 |
| 8 | Fillet2 | R6, hub to flange edge |
| 9 | Thread1 | Metric Tap M48x3.0, Offset 10, Blind 30, config nothreads. Looks only. PropertyManager diameter now reads 51 |

## Measured checks (SolidWorks Mass Properties, Ø51 bore)
| After | Mass g | Volume mm3 |
|---|---|---|
| Chamfer1 | 86.97 | 32211.80 |
| CirPattern1 | 83.10 | 30777.67 |
| Fillet2 (R6) | 87.40 | 32370.76 |
| Final with Thread1 | 83.23 | 30826.36 |
Final center of mass Z = 6.28. (Old Ø54 values: 76.18, 72.31, 76.61, 72.20 g, Z 6.02.) The style guide's part record (Section 10) still lists the old values.

## Ø51 revision (done Nov 29, not yet built into the package)
- 18 corrected images, same names and sizes, in Dropbox `QS Coilover/Layout_Rebuild/nut/`. For the build, place them in `layout/nut/` next to `patch_layout.py`.
  - Drawing crops from the new drawing (Rebuild/Preload Nut.PNG): full, bore, hub, boss1, pattern, chamfer, r6, thread. Detail B crops (slot, r1) unchanged.
  - Re-shot in SolidWorks (windowed, Plain White, Greenshot 2026-11-29 22_07 to 22_14): f2_01 bore sketch, f3_02 hub sketch, f9_01 thread PM (Favorite group collapsed so the diameter field shows), four mass dialogs.
  - Stage figures: phase_body (Ø51 label and pill), phase_slots (Done "about 83 g"), oneshot sketch redrawn (25.5 and 27.5). Marty: vector figures are conceptual, no geometry redraw.
- `patch_layout.py` step 0 copies the images over the export's copies and runs `nut_bore51()` on the page text (bore sentence now explains the tap drill size, alt text, masses, volumes, Z). Each old string is asserted, and stale values fail the build.
- Scripts: `claude/nut_bore51_figs.py` (crops and figure patches), `claude/nut_reshoot_run.py` (callouts, uses rod_shots2 shot()).
- Not changed: nut_final_iso (bore difference not visible), the Canvas quiz for this part (check its mass answer: 83.23 g).

## Page structure
Intro and drawing, Quick Refresher (Rod figures rod_nav_mouse and rod_concept_states, reuse from Rod folder), Set Up, phase Body (steps 1 to 4, mass check), phase Slots and Thread (steps 5 to 9, mass checks), Final Check, Another Way. Pro tips: status bar measure, W search, Ctrl+B. Red box after step 3 covers one region per sketch, the concentric exception, and why overlapping regions break trees.

## Files
nut_run.py builds the original callout screenshots from native 1920x1080 Greenshot captures. Alt text in QS_Coilover_PreloadNut_alt_text.md (updated for Ø51).
