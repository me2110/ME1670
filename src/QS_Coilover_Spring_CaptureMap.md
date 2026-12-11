---
status: superseded Dec 11 2026 by the 08:35 to 08:56 click-through session, see src/clickthrough/capture_maps/Spring.md
---

# QS Coilover: Spring capture map (larger window)

Files are "2026-11-30 HH_MM_SS-Greenshot.png" in Rebuild/claude, 1920x1080 full-screen F8. The SolidWorks window occupies about x 198-1804, y 72-963 of the frame. Crop to that, wallpaper changes between shots.

| Time | Shot | Content |
|---|---|---|
| 14_27_24 | s01 | Right-click Alloy Steel in tree, Edit Material |
| 14_27_43 | s02 | Material dialog, Alloy Steel |
| 14_27_59 | t01 | Feature tree with Sweep1 expanded (Sketch3, Sketch1) |
| 14_28_14 | t02 | Right-click Sketch1, Configure Feature in the menu |
| 14_28_53 | t03 | Modify Configurations table: Compressed 160, Preloaded 260, Uncompressed "Default" 280 |
| 14_29_05 | t04 | Table name typed (Spring Lengths), Save table view button active with tooltip |
| 14_29_36 | t05 | ConfigurationManager, right-click Uncompressed, Properties in menu |
| 14_29_53 | t06 | Configuration Properties: name Uncompressed, description Default |
| 14_30_10 | t07 | ConfigurationManager, three configs |
| 14_30_32 | v1 | Compressed model |
| 14_30_55 | v3 | Uncompressed model |
| 14_36_15 | v2 | Preloaded model |
| 14_31_45 | f1_02 | Sketch1 path with 280 |
| 14_32_11 | f1_03 | Sketch3 circle, 8.50 and 32.00 |
| 14_32_37 | f1_04 | Dimension PropertyManager, Leaders tab, Arc Condition Min |
| 14_33_07 | f1_05 | Sweep1 PropertyManager (Follow Path, Specify Twist Value, Degrees, 3600) |
| 14_33_18 | f1_06 | Finished spring after Sweep cancel (full model, not sweep only) |
| 14_33_54 | f2_02 | Revolve1 PropertyManager (Line1, Blind, 140) |
| 14_34_30 | f2_01 | Sketch7 circle and axis, left end |
| 14_35_03 | f3_02 | Revolve2 PropertyManager |
| 14_35_45 | f3_01 | Sketch8 circle and axis, right end (zoomed tight) |

Notes
- The saved-table step was NOT executed. The name was typed, shot taken, then Cancel, so no table view was saved in Marty's file.
- Not captured: New Part / Front Plane / first line steps (f1_01), mass properties dialog, a sweep-only result.
- Old 14_10 to 14_19 captures are superseded.

## Click-through build (Dec 10, 2026)

Player source: `src/clickthrough/spring/` (steps, titles, explainer script). Plates are the 21 captures above, cropped to the
SolidWorks window (198, 72, 1805, 964), frame 1607 x 892. Level 3 (terse), 30 steps, 111 sub-steps.

Reshoot list. These steps are text-only cards today because no capture shows the action. One full-window shot each, at
the same window size and position, with the state just before the click:
- File > New, Part dialog
- Front Plane selected with the context toolbar showing Sketch (start of Sketch1)
- Line tool active, then Smart Dimension on the 280 line (empty sketch, before the line exists)
- Circle tool active above the origin (empty Sketch3)
- Circle center and origin selected with Vertical showing under Add Relations
- Features tab with Swept Boss/Base visible
- Convert Entities PropertyManager with the start edge picked
- Line flyout open with Centerline highlighted
- Features tab with Revolved Boss/Base visible
- Mass Properties dialog in each configuration, and Measure on the overall length
- The capture set is from Marty's finished part, so the tree already shows Sweep1, Revolve1 and Revolve2 on the sketch plates
