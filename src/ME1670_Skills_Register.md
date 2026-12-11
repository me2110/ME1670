# ME1670 Skills and Tools Register

Inventory of every SolidWorks skill and tool taught in the new click-through tutorials. Built Dec 10, 2026 from the live players on `me2110/me1670-tutorials`, branch `spring-2027` (commit 4105ec8), read step by step.

The CSWA and CSWP columns are left blank on purpose. They get filled in during the certification comparison.

## Scope

| Code | Tutorial | Module | Steps | Click actions |
|---|---|---|---|---|
| PR | QS Coilover 1: Piston Rod | Quick Start | 21 | 69 |
| PN | QS Coilover 2: Preload Nut | Quick Start | 27 | 66 |
| CY | QS Coilover 3: Cylinder Body | Quick Start | 38 | 77 |
| SS | QS Coilover: Spring Seat | Quick Start | 28 | 93 |
| RE | QS Coilover: Rod End | Quick Start | 38 | 115 |
| SP | QS Coilover: Spring | Quick Start | 30 | 111 sub-steps |
| AS | QS Coilover: Assembly | Quick Start | 41 | 85 |
| VB | A1 V-Block | A1 (CSWA) | 31 | 104 |
| YK | A1 Yoke | A1 (CSWA) | 43 | 120 |

Codes are listed in student order. "First taught" means the first tutorial a student meets in that order.

Concept pages (read, not practiced): **7BF** Identifying the Seven Basic Features, **MI** Introduction to Mates, **SU** A1 Stack-Up: Yoke and V-Block.

Drafted but not live, so not counted below: A1 Thumbscrew, A1 V-Block Assembly, A1 Yoke Clearance Configurations.

SP was added Dec 10 after it was found dropped from the build. Its player is in review and reaches Canvas through step s23.

## Depth codes

- **F** Full. Taught click by click with screenshots.
- **R** Reinforced. Used again, often in condensed form.
- **N** Note only. Appears in a tip, Try it, Another way table, or concept page. Not practiced.

---

## A. Interface and environment

| ID | Skill or tool | First taught | Also used | Notes | CSWA | CSWP |
|---|---|---|---|---|---|---|
| A01 | New part (File > New, Part, OK) | PR (F) | PN, RE, SS, VB, YK | | | |
| A02 | New assembly | AS (F) | | | | |
| A03 | Unit system in status bar, set MMGS | PR (F) | all | VB sets it as a deliberate step | | |
| A04 | UI anatomy: CommandManager, FeatureManager tree, graphics area, Heads-up View toolbar, status bar | PR (F) | | | | |
| A05 | Turn off Simplified Interface | PR (F) | AS (N) | | | |
| A06 | Search Commands (W) | PR (F) | PN, CY | Used to find Convert Entities and Thread | | |
| A07 | Shortcut Bar with search (S) | CY (F) | YK | Opens Equations and Point in YK | | |
| A08 | System Options > Sketch: on screen numeric input, dimension only when value entered | VB (F) | RE (N) | Also Options > General > Input dimension value | | |
| A09 | Context toolbar (Sketch, Make Vertical, Show/Hide, configuration list) | PR (F) | YK, AS | | | |
| A10 | Fly-out FeatureManager tree in the graphics area | CY (F) | RE, VB, YK, AS | Picks planes and features inside a PropertyManager | | |
| A11 | Enter repeats last command | CY (F) | | | | |
| A12 | Esc drops a sketch tool (cancels in a PropertyManager) | CY (N) | all | | | |
| A13 | Ctrl+B Rebuild to exit and keep a sketch | PN (N) | | | | |
| A14 | Ctrl+Z undo | VB (N) | | | | |
| A15 | Mouse gestures (right-drag wheel) | VB (N) | | | | |
| A16 | Task Pane: Appearances, Scenes and Decals | AS (F) | | | | |
| A17 | Rollback bar to troubleshoot a bad mass | CY (N) | RE, SS | | | |
| A18 | ConfigurationManager tab | SP (F) | | | | |

## B. Files

| ID | Skill or tool | First taught | Also used | Notes | CSWA | CSWP |
|---|---|---|---|---|---|---|
| B01 | Save part (Ctrl+S), naming | PR (F) | all | | | |
| B02 | Save assembly | AS (F) | | | | |
| B03 | Assembly file references (SLDASM links to SLDPRT) | AS (F) | | Concept, tied to Pack and Go | | |
| B04 | Pack and Go: zip, flatten, file count, extract and reopen test | AS (F) | | | | |

## C. View and navigation

| ID | Skill or tool | First taught | Also used | Notes | CSWA | CSWP |
|---|---|---|---|---|---|---|
| C01 | Rotate (wheel drag), pan (Ctrl+wheel drag), zoom (wheel) | PR (F) | RE, SS, AS | Arrow keys rotate (RE, SS) | | |
| C02 | Zoom to fit (F) | PR (F) | | | | |
| C03 | Standard views: Ctrl+1, Ctrl+4, Ctrl+6, Ctrl+7, Ctrl+8 Normal To | PR (F) | PN, CY, RE, SS | | | |
| C04 | Section View: plane, offset, drag arrow | AS (F) | | | | |
| C05 | Temporary Axes on and off | AS (F) | | | | |
| C06 | Show and hide a sketch from the tree | AS (F) | | | | |
| C07 | Tab to hide a component, Shift+Tab to show | AS (N) | | | | |

## D. Selection

| ID | Skill or tool | First taught | Also used | Notes | CSWA | CSWP |
|---|---|---|---|---|---|---|
| D01 | Ctrl+click multiselect | PR (F) | VB, YK, RE, SS, CY | | | |
| D02 | Edge vs face picks (Edge<1> vs Face<1>) | PR (F) | CY, RE, SS | | | |
| D03 | Edge filter (E) | PR (N) | CY, RE, SS | | | |
| D04 | Face filter (X), Selection Filter toolbar (F5), Sketch Segments filter, Clear All Filters | AS (F) | | | | |
| D05 | Hover until the target turns orange | PN (F) | YK, AS | | | |
| D06 | Select Other | AS (N) | | | | |

## E. Sketch entities and setup

| ID | Skill or tool | First taught | Also used | Notes | CSWA | CSWP |
|---|---|---|---|---|---|---|
| E01 | Sketch on a default plane | PR (F) | all | | | |
| E02 | Sketch on a model face | PN (F) | CY, SS, RE, YK | | | |
| E03 | Circle | PR (F) | all | | | |
| E04 | Corner Rectangle | CY (F) | SS, RE, VB, YK | | | |
| E05 | Center Rectangle | PN (F) | VB, YK | | | |
| E06 | Line | CY (F) | RE, VB | | | |
| E07 | Centerline | CY (F) | VB, YK, SP | | | |
| E08 | Point | YK (F) | | Locates the Hole Wizard hole | | |
| E09 | For construction checkbox | CY (F) | | | | |
| E10 | On screen numeric entry while drawing, Tab between fields | RE (F) | VB, YK | | | |
| E11 | Math in value boxes (31/2) | RE (F) | | | | |

## F. Sketch tools

| ID | Skill or tool | First taught | Also used | Notes | CSWA | CSWP |
|---|---|---|---|---|---|---|
| F01 | Convert Entities | PN (F) | CY, SP | | | |
| F02 | Mirror Entities about a centerline | CY (F) | | | | |
| F03 | Offset Entities (distance, Reverse) | SS (F) | | | | |
| F04 | Trim Entities, Trim to closest, keep trimmed as construction | RE (F) | VB | | | |
| F05 | Drag geometry to snap onto an edge or corner | RE (F) | VB, YK | | | |
| F06 | Edit Sketch of an existing feature | YK (N) | | | | |

## G. Sketch relations

| ID | Skill or tool | First taught | Also used | Notes | CSWA | CSWP |
|---|---|---|---|---|---|---|
| G01 | Inferred relations while drawing (coincident to origin, quadrant, midpoint, horizontal, vertical) | PR (F) | all | | | |
| G02 | Coincident (added on purpose) | YK (N) | | Fix tip for a missed origin | | |
| G03 | Midpoint | SS (F) | VB, YK | | | |
| G04 | Vertical (Make Vertical) | VB (F) | YK, SP | SP adds it point to origin | | |
| G05 | Equal (added by Center Rectangle) | VB (F) | YK | | | |
| G06 | Symmetric | VB (F) | | | | |
| G07 | Concentric | CY (F) | RE | | | |
| G08 | Tangent (line to arc) | YK (F) | | | | |
| G09 | Existing Relations box to check a sketch | CY (F) | YK | | | |

## H. Dimensioning

| ID | Skill or tool | First taught | Also used | Notes | CSWA | CSWP |
|---|---|---|---|---|---|---|
| H01 | Smart Dimension, linear and diameter | PR (F) | all | | | |
| H02 | Modify box, green check or Enter | PR (F) | all | | | |
| H03 | Placement convention: outside the part, smaller closer | PR (F) | SS | | | |
| H04 | Dimension from sketch to model edge or origin | RE (F) | VB, YK | | | |
| H05 | Angle between two lines | RE (F) | VB | | | |
| H06 | Show a diameter as a radius (Leaders > Radius) | YK (F) | | | | |
| H07 | Dimension the way the drawing gives it | VB (F) | YK | | | |
| H08 | Oversized clearance dimensions (overshoot) | RE (F) | SS, VB | | | |
| H09 | Arc Condition Min on a dimension to a circle (Leaders tab) | SP (F) | | Ties the coil ID to the wire | | |

## I. Sketch state and design intent

| ID | Skill or tool | First taught | Also used | Notes | CSWA | CSWP |
|---|---|---|---|---|---|---|
| I01 | Sketch colors: blue, black, red | PR (F) | all | | | |
| I02 | Under Defined and Fully Defined in status bar, (-) in tree | PR (F) | all | | | |
| I03 | Drag geometry to find what is still free | PR (N) | RE, VB | | | |
| I04 | Draw wonky on purpose to avoid accidental relations | CY (F) | VB, YK | | | |
| I05 | One closed region per sketch (concentric exception) | PN (F) | RE, VB | | | |
| I06 | Relations first, then dimensions | VB (F) | | | | |
| I07 | Draw off to the side, then relate into place | VB (F) | YK | | | |

## J. Part features

| ID | Skill or tool | First taught | Also used | Notes | CSWA | CSWP |
|---|---|---|---|---|---|---|
| J01 | Extruded Boss/Base | PR (F) | all parts | | | |
| J02 | Extruded Cut | PN (F) | CY, SS, RE, VB, YK | | | |
| J03 | Extrude with Draft (angle, Draft outward) | CY (F) | | | | |
| J04 | Revolved Boss/Base, axis of revolution | RE (F) | SP | SP revolves a partial angle (140°) about a centerline | | |
| J05 | Fillet by edges, multiple edges | PN (F) | CY, SS, RE, YK | Inside corners add material | | |
| J06 | Fillet by face (all edges of a face) | CY (F) | | | | |
| J07 | Chamfer, Angle Distance, Flip direction | PR (F) | PN, CY, SS | Distance Distance in Another way | | |
| J08 | Hole Wizard Counterbore with custom sizing, Positions tab | SS (F) | | | | |
| J09 | Hole Wizard Straight Tap, cosmetic thread, thread callout, near side countersink | YK (F) | | Located on a sketch point | | |
| J10 | Thread feature (Metric Tap, Metric Die, offset, blind) | PN (F) | CY | Cosmetic Thread in Another way | | |
| J11 | Mirror feature about a plane | CY (F) | RE, VB, YK | | | |
| J12 | Circular Pattern (face as axis, equal spacing, instances) | PN (F) | | Linear Pattern in Another way only | | |
| J13 | Swept Boss/Base: profile, path, Follow Path, Specify Twist Value | SP (F) | | Helix by twisting a profile along a straight path | | |

## K. End conditions and feature options

| ID | Skill or tool | First taught | Also used | Notes | CSWA | CSWP |
|---|---|---|---|---|---|---|
| K01 | Blind, Reverse Direction | PR (F) | all | | | |
| K02 | Through All, Direction 2 | PN (F) | | | | |
| K03 | Through All - Both | PN (F) | CY, SS, RE, VB, YK | | | |
| K04 | Mid Plane | VB (F) | YK | Another way in PR | | |
| K05 | From: Offset start | CY (F) | RE | | | |
| K06 | Flip side to cut | SS (F) | CY (N) | | | |
| K07 | Merge result | PN (F) | | | | |

## L. Variables and configurations

| ID | Skill or tool | First taught | Also used | Notes | CSWA | CSWP |
|---|---|---|---|---|---|---|
| L01 | Global variable in Equations, naming rules | YK (F) | | | | |
| L02 | Link a feature depth to a global variable (=, quotes, Σ) | YK (F) | | | | |
| L03 | Flex test: change the variable, rebuild, restore | YK (F) | | | | |
| L04 | Switch configurations (part and assembly) | SP (F) | AS | | | |
| L05 | Configure Feature table: add configurations, set a dimension per row, name and save the table view | SP (F) | | | | |
| L06 | Rename a configuration (Properties) | SP (F) | | | | |

## M. Materials and evaluation

| ID | Skill or tool | First taught | Also used | Notes | CSWA | CSWP |
|---|---|---|---|---|---|---|
| M01 | Edit Material (search, Apply) | PR (F) | all parts | 4130, 6061, AISI 1020, AISI 304 | | |
| M02 | Mass Properties: mass, volume, surface area, center of mass | PR (F) | all parts | | | |
| M03 | Mass checkpoints after key features | PN (F) | CY, RE, SS | | | |
| M04 | Quick check from the status bar (diameter, distance) | PN (F) | CY | | | |
| M05 | Measure tool, Normal Distance | SS (F) | RE | | | |
| M06 | Appearances applied at part level | AS (F) | | | | |

## N. Assembly

| ID | Skill or tool | First taught | Also used | Notes | CSWA | CSWP |
|---|---|---|---|---|---|---|
| N01 | Begin Assembly, first part on origin with green check, fixed (f) | AS (F) | | | | |
| N02 | Insert Components | AS (F) | | | | |
| N03 | Mate PropertyManager, Mate Selections | AS (F) | | | | |
| N04 | Concentric mate | AS (F) | | | | |
| N05 | Coincident mate (faces, planes, axes) | AS (F) | | | | |
| N06 | Plane to plane mates using the fly-out tree | AS (F) | | | | |
| N07 | Mate to a temporary axis | AS (F) | | | | |
| N08 | Mate to a sketch line inside a part | AS (F) | | | | |
| N09 | Distance mate, Flip Dimension | AS (F) | | | | |
| N10 | Tangent mate, Aligned and Anti-Aligned | AS (F) | | | | |
| N11 | Screw mate (Mechanical tab, distance per revolution) | AS (F) | | | | |
| N12 | Flip Mate Alignment | AS (F) | | | | |
| N13 | Delete a redundant mate, avoid over defined | AS (F) | | | | |
| N14 | Drag to test remaining freedom | AS (F) | | | | |
| N15 | Mates folder check (count by type) | AS (F) | | | | |
| N16 | Parallel, Perpendicular, Angle, Width, Lock mates | MI (N) | | Concept only | | |
| N17 | Degrees of freedom | MI (N) | AS | | | |

## O. Reading drawings and planning the build

| ID | Skill or tool | First taught | Also used | Notes | CSWA | CSWP |
|---|---|---|---|---|---|---|
| O01 | Read a multiview drawing: views, centerlines, break lines, Ø, 2X, notes | PR (F) | all | | | |
| O02 | Chamfer and surface finish callouts | PR (F) | | | | |
| O03 | Thread callouts (M54×3 - 6g / 6H) | PN (F) | CY | | | |
| O04 | Tapped hole callout with countersink | YK (F) | | | | |
| O05 | Geometric decomposition: build plan as add and cut stages | PR (F) | all | VB "find the body" | | |
| O06 | Derived dimensions not on the drawing ((80 − 48) ÷ 2) | YK (F) | | | | |

## P. Modeling practices referenced

Items from the Dos and Don'ts pages, practiced inside the tutorials.

| ID | Practice | First taught | Also used | Source | CSWA | CSWP |
|---|---|---|---|---|---|---|
| P01 | Find the body first | VB | | Part item 1 | | |
| P02 | Dimension what matters, starting at the origin | VB | | Part item 2 | | |
| P03 | Symmetry with features, mirror features not sketches | VB | YK | Part item 3 | | |
| P04 | Fully define every sketch from the origin | PR | all | Part item 4 | | |
| P05 | Keep sketches simple, draw wonky | VB | YK | Part item 5 | | |
| P06 | Define sketches in priority order | VB | | Part item 7 | | |
| P07 | Only Smart Dimensions, no PropertyManager size boxes | VB | | Part item 9 | | |
| P08 | Overshoot, don't just touch | VB | YK | Part item 17 | | |
| P09 | One sketch per feature | RE | | Part item 19 | | |
| P10 | Fillets late, nothing located from them | RE | YK | Part item 20 | | |
| P11 | Flex test | YK | | Part item 23 | | |
| P12 | Mate faces, planes or axes, never edges | AS | | Assembly | | |
| P13 | Planes first for mates | AS | | Assembly | | |
| P14 | Mate to something stable | AS | | Assembly item 6 | | |
| P15 | Test configurations before you trust an assembly | AS | | Assembly item 16 | | |

## Q. Concept pages only

| ID | Topic | Page | Notes | CSWA | CSWP |
|---|---|---|---|---|---|
| Q01 | Recognize Shell | 7BF | Not practiced yet | | |
| Q02 | Recognize Loft | 7BF | Not practiced yet | | |
| Q03 | Recognize Sweep | 7BF | Practiced in SP (J13) | | |
| Q04 | Tolerance, clearance, implied datums | SU | | | |
| Q05 | Worst case MMC and LMC stack-up | SU | | | |
| Q06 | Revising nominals to fix a fit | SU | Model change lands in the Clearance Configurations draft | | |

---

## Maintenance

- Add a row when a new tutorial teaches a new tool. Add its code to Also used when it reuses one.
- Move a row from N to F when a tutorial practices it click by click.
- Rebuild from the players with the `S0` step arrays in each `index.html` on the Pages branch.
