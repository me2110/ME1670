---
status: plan and numbers ready Nov 30 2026, captures and figures not yet made
---

# QS Coilover: Spring (page plan and capture list)

Spec and decisions are in `claude/QS_Coilover_Spring_SPEC.md`. Layout follows `claude/ME1670_SW_Tutorial_Style_Guide.md` Section 3 (feature boxes).

## Level and terms
- Proposed level 3 (terse). Full clicks only for the tools new to the series: Sweep with Twist Along Path, Revolved Boss/Base with Convert Entities and an axis, the Minimum arc condition on a Smart Dimension, and Configure Feature. Everything else gets one line.
- Terms to use with visuals: path, profile, helix, pitch, active coils, flats (end coils), axis of revolution, configuration.

## Page order
1. Intro line. The spring is one sweep for the active coils, two short revolves for the flats that seat on the Spring Seat and Preload Nut, and three configurations.
2. Full drawing (Spring.PNG, latest).
3. The Build. Stacked stage figure, three phases: Coils (feature 1), Flats (features 2 and 3), Sizes (feature 4).
4. Set Up the Part (box).
5. Feature boxes 1 to 4 (below).
6. Final Check box, then Another Way table.

## Set Up the Part
1. File > New > Part, check MMGS.
2. Right-click Material > Edit Material, Alloy Steel, Apply, Close. Note under the step: the drawing says SAE 9254, library Alloy Steel is close enough for mass (7700 kg/m3). Set material before the configurations so every configuration shares it (material can be configuration specific).
3. Save as Spring.SLDPRT.

## Feature boxes (tree order of Marty's model, default feature names)
**1. Sweep the Coils** (+ Add). Feature line: Swept Boss/Base with Twist Along Path. A circle swept along a straight line while it twists makes a helix.
- 1.1 Front Plane, Sketch. Line from the origin along X (Horizontal). Smart Dimension 280 (purple value pill). Fully Defined. Exit Sketch (Sketch1).
- 1.2 Plane square to the path (Right Plane in Marty's part). Sketch. Circle, Vertical relation to the origin (center directly above it).
- 1.3 Smart Dimension on the circle, 8.5 (Ø8.50).
- 1.4 Smart Dimension from the origin to the circle, 32. In the dimension PropertyManager, Leaders tab, Arc Condition Minimum, so 32 runs to the nearest edge. That ties the coil ID (64) to the wire. Center ends up 36.25 from the axis. Fully Defined (Sketch3). Drawing crop: Ø64 and Ø8.5.
- 1.5 Swept Boss/Base. Profile: the circle. Path: the line. Orientation/twist type: Twist Along Path, Degrees, 3600 (10 turns, 10 active coils, pitch 28 at 280). Callout the twist box.
- Notes: Hint, 3600 must be exactly 10 turns so both flats line up (3200 gives a 40 degree offset). Help, Sweep fails or looks flat? Profile and path must be in different planes; check Twist type.
- Mass check: none (no known value yet, to read at capture).

**2. Revolve the Bottom Flat** (+ Add). Revolved Boss/Base, 140 degrees. The flat is non-active, it seats on the Spring Seat.
- 2.1 Plane containing the axis (Front Plane), Sketch.
- 2.2 Convert Entities, picking the profile circle at the start of the sweep (to verify at capture).
- 2.3 Centerline along the axis (axis of revolution).
- 2.4 Revolved Boss/Base, axis, Direction 1 angle 140. Drawing crop: the end view, 2X 140 degrees.
- Note: Preferred, circle converted rather than redrawn so it follows the sweep profile.

**3. Revolve the Top Flat** (+ Add). Same method at the far end, 140 degrees. One screenshot of the sketch and one of the Revolve PropertyManager. The circle must follow the path end so it moves with the length (to verify how Marty tied it, D1@Sketch8 = 0).

**4. Make the Configurations** (no add or cut pill, or "Sizes"). Configure Feature on the path line length (D1@Sketch1).
- 4.1 Configure Feature on the length dimension.
- 4.2 Three rows: Uncompressed 280, Preloaded 260, Compressed 160.
- 4.3 ConfigurationManager, double-click each configuration to see the spring change.
- Drawing crop: the length table with A and B.
- Note: only the path length changes. Twist stays 3600, so the pitch changes and the coil count does not.

## Final Check (values from SolidWorks through the MCP, Alloy Steel, Nov 30)
| Configuration | Path length (A) | Overall length (B) | Volume mm3 | Mass |
|---|---|---|---|---|
| Uncompressed | 280 | 288.5 | 139286.22 | 1072.50 g |
| Preloaded | 260 | 268.5 | 139286.12 | 1072.50 g |
| Compressed | 160 | 168.5 | 139286.72 | 1072.51 g |
Teaching point: mass barely changes between configurations, so the length check is the one that tells them apart (Measure, or bounding box). The quiz asks for mass and the overall length.

## Another Way (table)
- Helix and Spiral curve plus a normal sweep: exact pitch and revolutions inputs, but more inputs and the flats still need variable pitch.
- Flats as Sweeps along an arc path: works, but a Revolve is one sketch and one angle.
- Flats drawn from scratch instead of Convert Entities: works, but will not follow the sweep profile.

## Capture list (Greenshot F8, native 1920 x 1080)
s01 material menu, s02 material dialog, f1_01 Front Plane and Sketch, f1_02 line and 280 dimension, f1_03 profile circle, f1_04 Dimension PropertyManager Leaders tab Minimum, f1_05 Sweep PropertyManager, f1_06 sweep result, f2_01 Convert Entities sketch, f2_02 Revolve1 PropertyManager, f3_01 Sketch8, f3_02 Revolve2 PropertyManager, f4_01 Configure Feature, f4_02 ConfigurationManager with three configurations, final Mass Properties and the three configuration views.

## Figures to build in Python
Stage figures: path line and profile circle sketch, sweep result with helix, bottom flat (green 140 degree arc), top flat, three configurations side by side with pitch labels. Drawing crops with yellow highlights from Spring.PNG for Ø64 and Ø8.5, 2X 140 degrees, the length table, and the 10 active coils note.

## Findings from the Nov 30 session
- Marty's file had configurations Compressed, Default and Preloaded. "Default" is the 280 one and still needs renaming to Uncompressed.
- Material was not set. Set to Alloy Steel in all three configurations (it was configuration specific, Compressed and Default had density 1000 until set).
- Preloaded was left active, as Marty had it.
- The SolidWorks Options dialog does not render for computer use (owned by a separate process, sldprocmon.exe), so the Plain White background, triad and Instant3D settings could not be changed from here. The SolidWorks window is also about 1517 x 856, not the 1280 x 800 capture size.
- Sketch1 is on the Front Plane with the line along X. Sketch3 (profile) has its center at (0, 36.25, 0), 32 to the nearest edge. Sketch7 and Sketch8 sit in a plane containing the axis, each with a construction line along X.
