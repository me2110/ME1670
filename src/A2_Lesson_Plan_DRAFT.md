# A2: Putting It All Together (CSWA), lesson plan (draft)

Drafted Nov 23, 2026 with Marty. Same fading scaffolding as A1 (`claude/A1_Lesson_Plan_DRAFT.md`): a tool gets guided treatment the first time students meet it, then drops to terse or drawing only. Each lesson is one page plus one quiz with a mass check. Marty premakes each model.

## Lessons

| # | Lesson | Scaffolding | Teaches |
|---|---|---|---|
| 1 | NEMA 17 Stepper Motor, configured to NEMA 23 and 34 (moved from the A1 capstone, Dec 4; first exercise of A2) | Guided for configurations driven by global variables; terse for the modeling | First configuration family driven by variables. Global variables drive face size, bolt pattern, pilot, shaft, and body length; the Modify Configurations table switches sizes. Linear Sketch Pattern: the four face mounting holes as a 2 by 2 sketch pattern, with the spacing tied to the bolt spacing variable. Optional last step: swap the downloaded motor in the A1 gear train for their own configured NEMA 17 with Replace Components. |
| 2 | Chain Assembly (back in A2, Dec 4) | Walkthrough | Links and pins with angle and parallel mates, changing a key value in the assembly and re-measuring |
| 3 | Bearing Chase (Dec 4, from A1; replaced the A1 Pillow Block) | Drawing only, solution video (Marty has both; the drawing needs a cleanup pass) | A ball cage driven by three global variables: ball diameter A, pitch diameter B, number of rings C. Circular pattern with the instance count tied to C. Mass for three sets of values (Parts A, B and C). Chrome stainless steel, 7800 kg/m³. Buildable in four features |
| 4 | Ball Bearing with Cage (new, Nov 24) | Guided for what's new | Inner and outer races revolved with their ball grooves, a ball, and a cage (retainer) with ball pockets. Circular pattern (first time, as a feature on the cage pockets) and a circular component pattern for the balls in the assembly. Mates: concentric races, balls seated in the grooves. Mass check on the assembly. The cage is the student's A1 Bearing Chase (Dec 4). |
| 5 | Daisy Cylinders | Drawing only (kept) | Warm-up on A1 skills. Marty is adding more detail to the drawing (Nov 23), to be specified. |
| 6 | Lid and Cap | Drawing only (kept) | Warm-up on A1 skills |
| 7 | Phone | Full step by step (new page; the quiz is kept) | Splines, 3D sketch, Loft, Sweep, Cavity |
| 8 | CSWA Assembly Practice (new, Nov 24) | Exam format, no instructions | One practice quiz with two or three CSWA style assembly problems. Students download provided parts, mate them, set a given angle or distance, and report the assembly's center of mass about a given coordinate system (numeric answers with tolerance, baseline CSWA checklist feedback). Original problems, not copies of the published CSWA samples. Candidate subjects (to be picked): a toggle clamp linkage set to a given angle, a slider crank at a given crank angle, a small vise or pulley bracket with a distance mate. |
| 9 | Drawings | To be planned | Drawing Tools page and a reworked Drawing Tools Quiz (backlog) |

Scope (Marty, Nov 24): A2 deliberately blurs CSWA and CSWP topics so the proficiency level is right, so it stays largely as planned. Streamlining effort goes to due date stacking instead.

Order history (Nov 23 and 24, partly superseded Dec 4 when the chain, drill and tape measure left A2): the Phone moved ahead of the drill so the housing can use splines and lofts. The ball bearing goes right after the chain, before Daisy Cylinders (Marty, Nov 24). CSWA Assembly Practice sits after the drill, once all the CSWA mates have been taught, and before the capstone (Nov 24). The brake rotor proposal moved to CSWP Prep (Marty, Nov 23).

Changes Dec 4: the NEMA 17 Stepper opens A2, followed by the Chain Assembly and the Bearing Chase, which every A2 student needs (Accelerated students skip A1) and which the Ball Bearing builds on. The Drill Housing and the Retractable Tape Measure are dropped for now and sit in the Fall 2027 backlog (Canvas Roadmap). With them go A2's limit mates, exploded view, motion study and the extended and retracted configurations, and lesson 7 (Drawings) needs a new subject, since the tape measure was the planned one.

## Open questions

1. (Fall 2027 backlog) Drill housing sourced internals: which vendors (McMaster for motor and fasteners; a chuck and battery may need other sources) and how much of the interior to model.
2. The old lesson pages (Modifying Part History, Advanced Measuring, Assembly Basics, Assembly In Place, Automatic Assembly Features, Exploded Views, Power Transmission, Parametric Belts, Essential Assembly Tools, Splines and 3D Sketching, Loft and Sweep, Drawing Tools, Additional Drawing Features): drop them like A1, keeping only what a lesson needs? Editing part history now gets a first pass in A1 (the yoke clearance revision); feature reordering may still need a home.
3. Drawings: what should the Drawings lesson be built around, now that the tape measure is in the backlog (Dec 4)?
4. Circular pattern: first taught on the A2 ball bearing (Nov 24). If it should come earlier for CSWA, the A1 gear train is the natural spot.
5. CSWA Assembly Practice: which two or three subjects, and two or three problems? Each needs Marty's premade parts and a known center of mass answer.
6. Ball Bearing with Cage: settled Dec 4. Students reuse their A1 Bearing Chase as the cage and build the rest of the bearing (races, balls, mates, circular component pattern of the balls).
