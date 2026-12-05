# A2: Putting It All Together (CSWA), lesson plan (draft)

Drafted Nov 23, 2026 with Marty. Same fading scaffolding as A1 (`claude/A1_Lesson_Plan_DRAFT.md`): a tool gets guided treatment the first time students meet it, then drops to terse or drawing only. Each lesson is one page plus one quiz with a mass check. Marty premakes each model.

## Lessons

| # | Lesson | Scaffolding | Teaches |
|---|---|---|---|
| 0 | NEMA 17 Stepper Motor, configured to NEMA 23 and 34 (moved from the A1 capstone, Dec 4; first exercise of A2) | Guided for configurations driven by global variables; terse for the modeling | First configuration family driven by variables. Global variables drive face size, bolt pattern, pilot, shaft, and body length; the Modify Configurations table switches sizes. Linear Sketch Pattern: the four face mounting holes as a 2 by 2 sketch pattern, with the spacing tied to the bolt spacing variable. Optional last step: swap the downloaded motor in the A1 gear train for their own configured NEMA 17 with Replace Components. |
| 1 | Chain Assembly | Walkthrough (moved from A1, first in A2 per Marty, Nov 23) | Angle and parallel mates, changing a key value in an assembly and re-measuring |
| 2 | Ball Bearing with Cage (new, Nov 24) | Guided for what's new | Inner and outer races revolved with their ball grooves, a ball, and a cage (retainer) with ball pockets. Circular pattern (first time, as a feature on the cage pockets) and a circular component pattern for the balls in the assembly. Mates: concentric races, balls seated in the grooves. Mass check on the assembly. Ties back to the McMaster bearing in the A1 pillow block. |
| 3 | Daisy Cylinders | Drawing only (kept) | Warm-up on A1 skills. Marty is adding more detail to the drawing (Nov 23), to be specified. |
| 4 | Lid and Cap | Drawing only (kept) | Warm-up on A1 skills |
| 5 | Phone | Full step by step (new page; the quiz is kept) | Splines, 3D sketch, Loft, Sweep, Cavity |
| 6 | Drill Housing (new, Nov 23) | Guided for what's new, terse for the rest | An injection moldable housing that bridges CSWA and CSWP part modeling, kept moderate (Marty: "not going to go crazy on it"): shell, draft, ribs, screw bosses, lip and groove between the two halves, and grip curves using the Phone's tools. Then an assembly around sourced internals (motor, gearbox, chuck, battery, fasteners) with limit mates (new), width mates (second time, first taught on the A1 pillow block), an exploded view, and a motion study. Interference detection (Nov 24): check the closed housing against the internals, find a planted interference, and fix it; collision detection while dragging the trigger or chuck. Replaces Creative Build 3: Injection Molded Part, and covers what Refining a Mechanical Design taught (cut, Nov 23). |
| 7 | CSWA Assembly Practice (new, Nov 24) | Exam format, no instructions | One practice quiz with two or three CSWA style assembly problems. Students download provided parts, mate them, set a given angle or distance, and report the assembly's center of mass about a given coordinate system (numeric answers with tolerance, baseline CSWA checklist feedback). Original problems, not copies of the published CSWA samples. Candidate subjects (to be picked): a toggle clamp linkage set to a given angle, a slider crank at a given crank angle, a small vise or pulley bracket with a distance mate. |
| 8 | Retractable Tape Measure (A2 capstone) | Terse for draft, sweep, and lip and groove (all taught earlier), guided for the configurations | Configurations for extended and retracted with the tape held at the correct length |
| 9 | Drawings | To be planned | Drawing Tools page and a reworked Drawing Tools Quiz (backlog) |

Scope (Marty, Nov 24): A2 deliberately blurs CSWA and CSWP topics so the proficiency level is right, so it stays largely as planned. Streamlining effort goes to due date stacking instead.

Order (Nov 23): the Phone moved ahead of the drill so the housing can use splines and lofts. The ball bearing goes right after the chain, before Daisy Cylinders (Marty, Nov 24). CSWA Assembly Practice sits after the drill, once all the CSWA mates have been taught, and before the capstone (Nov 24). The brake rotor proposal moved to CSWP Prep (Marty, Nov 23).

## Open questions

1. Drill housing sourced internals: which vendors (McMaster for motor and fasteners; a chuck and battery may need other sources) and how much of the interior to model.
2. The old lesson pages (Modifying Part History, Advanced Measuring, Assembly Basics, Assembly In Place, Automatic Assembly Features, Exploded Views, Power Transmission, Parametric Belts, Essential Assembly Tools, Splines and 3D Sketching, Loft and Sweep, Drawing Tools, Additional Drawing Features): drop them like A1, keeping only what a lesson needs? Editing part history now gets a first pass in A1 (the yoke clearance revision); feature reordering may still need a home.
3. Drawings: what should lesson 9 be built around? The tape measure would make a natural drawing subject.
4. Circular pattern: first taught on the A2 ball bearing (Nov 24). If it should come earlier for CSWA, the A1 gear train is the natural spot.
5. CSWA Assembly Practice: which two or three subjects, and two or three problems? Each needs Marty's premade parts and a known center of mass answer.
6. Ball Bearing with Cage overlaps the A1 Bearing Chase (Dec 4): students now build the cage, with a circular pattern, in A1. Reuse their Bearing Chase as the cage here (races, balls, mates, circular component pattern), or drop this lesson? Its tie back to the A1 pillow block bearing is gone.
