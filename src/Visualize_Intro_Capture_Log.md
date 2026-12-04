# Visualize Intro reshoot, capture log (Nov 27, 2026)

Basic intro only. Decals and illuminated elements (backlit LCD consumer product) become a separate addendum later.

Frames: `Dropbox\ME1670 Spring 2027\visualize\` (Greenshot F8, 1920 x 1080). Final render: `visualize\Motor_Render_v2\Motor_Render_v2.png` (1350 x 1080, reframed so the gears clear the left edge). The first render (`Motor_Render\Motor_Render.png`) is superseded.
Model: `Dropbox\ME1670 Spring 2025\Lectures Spring 2025\Visualize Intro\motor.sldasm` (saved with new appearances; miter gear part also saved).

## Material plan (realistic)
- Reducer (64815K55): cast aluminum, assembly level, component. In Visualize swapped to library Cast Aluminum (SW cast aluminum bump is far too coarse in Visualize).
- Motor finned housing: dark powdercoat, assembly level, body.
- Connectors: cream low gloss plastic, assembly level, body (one drop per connector).
- Miter gears and shaft (7655K2): machined steel, inside the part file, body level (shaft at feature level to beat the old feature appearance). In Visualize swapped to Satin Finish Steel (SW machined steel read as bronze).
- Cream disk at the gear shaft end is intended (Marty): it shares the cream material with the connectors.
- End cap: Basic Black Plastic, swapped in Visualize. Red screws left alone (not visible from camera).
- Teaching point: appearance priority face > feature > body > part > component. A body-level drop can't override a feature-level appearance, which is why the end cap and screws were done in Visualize instead.

## Shot list (in order)
| # | Frame | Shows |
|---|---|---|
| 1 | 10_57_41 | Blocking colors, DisplayManager appearance list (crop tight, before state can't be reshot) |
| 2 | 10_58_39 | Drop popup on reducer, component-level button hovered |
| 3 | 11_01_46 | Open Part on the miter gear context toolbar |
| 4 | 11_39_05 | Part file, drop popup, Body |
| 5 | 11_39_40 | Part file, all steel |
| 6 | 11_40_17 | Assembly with realistic appearances, filling viewport |
| 7 | 11_42_25 | Import Settings, Part Grouping dropdown open |
| 8 | 11_42_36 | Part Grouping = Appearance, Monitor File grayed |
| 9 | 11_44_25 | Imported, Accurate mode, coarse cast aluminum (why swap) |
| 10 | 11_47_53 | Library, Local, Appearances folders |
| 11 | 11_48_53 | Project appearances after swaps |
| 12 | 11_49_24 | Environment High Contrast Ramp applied |
| 13 | 11_50_23 | Environment rotation 176 |
| 14 | 11_51_14 | Backplate Studio Soft Grey 12, Visible |
| 15 | 11_51_50 | Perspective slider left, 379 mm, flat technical |
| 16 | 11_52_27 | Perspective slider right, 27 mm, dramatic |
| 17 | 11_53_16 | Depth of field, Pick on gears, aperture |
| 18-21 | 11_53_32 to 11_54_43 | Render Wizard: type, size, quality, output |
| 22 | 11_55_24 | Output Viewer (crop the job list and viewer; it shows the first render, fine for the UI step) |
| 23 | Motor_Render_v2.png | Final render |

Unused: 10_56_33 (test), 10_58_39 dup, 11_01_22 (superseded by 11_40_17), 11_42_15 (dropdown mid-animation), 11_49_54 (rotation typed, didn't take), 12_55_32 (Claude panel covers the right side).

## Findings
- Visualize 2025 has no Maximum Resolution / Fill Window option in Options > 3D Viewport. Old step dropped.
- Camera aspect ratio defaults to 1280 x 1024, which leaves bars beside the viewport.
- Visualize recent SOLIDWORKS list was stale. Opened via File > Open with the SOLIDWORKS Documents filter.
- Typing in the environment Rotation field doesn't stick. Use the slider.
- Dragging a backplate onto the viewport only selects it. Double-click the thumbnail to make it active, and check Visible.
- Scroll wheel in Visualize dollies slowly. F frames the model.
- Moving the camera after a depth of field Pick throws the focus off. Re-pick after any camera move.
- Mid-drag frames can't be captured (F8 blocked while the mouse is down). Show drags with an arrow on the frame.
- The F8 permission lapses after idle breaks. Re-request before capturing.
