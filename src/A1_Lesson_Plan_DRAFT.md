# A1: Making Perfect Parts (CSWA), lesson plan (draft)

Drafted Nov 23, 2026 with Marty. Every lesson follows the fading scaffolding used in the QS coilover series (see `claude/ME1670_SW_Tutorial_Style_Guide.md`): full step by step first, then guided, then drawing only, with a guided refresh only where a concept is new. Each lesson is one page plus one quiz with a mass check. Marty premakes each model before its page is built.

## Lessons (current sequence, Dec 4)

| # | Quiz | Scaffolding | Teaches |
|---|---|---|---|
| 1 | V-Block | Full step by step, inside the quiz | Decompose the drawing into primitives, fully defined sketches and relations, Trim Entities, end conditions, Extrude Cut. Measure after every feature, total length of selected edges, mass with an assigned material |
| 2 | Yoke | Guided | Fillets, the threaded hole, first configurations (Nominal and As Built print clearance). Surface area, maximum thickness |
| 3 | Thumbscrew | Guided, lighter | Ellipse thumb grip, chamfer, cosmetic thread. Mass with a custom density |
| 4 | V-Block Assembly | Guided | First mates (coincident, concentric, width), Interference Detection, switching the yoke to As Built. Longest overall dimension, assembly mass, center of mass about a custom coordinate system |
| 5 | Hex Key and Screw Bit | Drawing only, solution video | Revolve, polygon, chamfer, a "change this dimension and re-measure" question |
| 6 | Chain Assembly (moved from A2, Dec 4) | Walkthrough | A change of pace mid-module: links and pins with angle and parallel mates, changing a key value in the assembly and re-measuring |
| 7 | Tank | Drawing only | Draft and Shell |
| 8 | Global Variables (Practice Problem 16.6) | Guided, inside the quiz | Global variables, linking dimensions to them, updating and re-measuring |
| 9 | Bearing Chase (Dec 4, replaces the Pillow Block) | Drawing only, solution video (Marty has both; the drawing needs a cleanup pass) | A ball cage driven by three global variables: ball diameter A, pitch diameter B, number of rings C. Circular pattern with the instance count tied to C. Mass for three sets of values (Parts A, B and C). Chrome stainless steel, 7800 kg/m³. Buildable in four features |
| 10 | Gear Train | Terse, plus a walkthrough page | Spur gears downloaded from McMaster-Carr and then modified, gear mate, slot mate, a downloaded NEMA 17 mounted through the slots, all built into a starting point assembly Marty provides. The U-joint is dropped (Dec 4) |

Changes Dec 4:
- The V-Block and Adjuster series replaces lessons 1 and 2, Multi-Body Modeling (V-Block) and Measurement Practice (see below).
- The Bearing Chase replaces the Pillow Block, which takes its Hole Wizard, Mirror, retaining ring groove and McMaster bearing out of A1.
- The Shaft Collar is removed.
- The Gear Train loses the U-joint, and with it the zipped flexible subassembly step.
- The NEMA 17 Stepper moves to A2 as its first exercise.
- The Chain Assembly moves from A2 into the middle of A1, right after the Hex Key and Screw Bit, as a change of pace between part quizzes.
- The Global Variables quiz goes right before the Bearing Chase, so students meet global variables guided and then apply them on a drawing-only part.
- Width mate is first taught on the V-Block Assembly.
- The Bearing Chase answers the open circular pattern question for A1.

## V-Block and Adjuster series (Dec 4, replaces lessons 1 and 2)

Marty redesigns the V-block and adjuster (his own dimensions, not the CSWA sample) and models every part and the assembly. Claude writes the walkthroughs and quizzes around his files. The series replaces A1 Multi-Body Modeling (V-Block), A1 Measurement Practice and its solution, and the extrude warm-up (already removed earlier). The parts are separate files joined in an assembly, not one multi-body part, so Combine and Merge Result leave lesson 2.

Each part is its own quiz, and the walkthrough lives inside the quiz: text-only items carry the steps and figures, and numeric checkpoints sit after key features, as in the QS coilover checkpoints. Each quiz ends with a file upload for the Honor Code check. Unlimited attempts.

| Quiz | Scaffolding | Modeling | Measurement (from Measurement Practice) |
|---|---|---|---|
| V-Block | Full step by step, illustrated | Decompose the drawing into primitives, origin where the drawing puts it, fully defined sketches and relations, Trim Entities for the V profile, end conditions, Extrude Cut | Why to measure after every feature; Measure a distance to confirm the model matches the drawing; total length of several selected edges; mass with an assigned material |
| Yoke | Guided | Arch and legs, fillets, the threaded hole for the thumbscrew. Configurations: Nominal and As Built (print clearance) | Surface area; maximum thickness with Measure's maximum distance option |
| Thumbscrew | Guided, lighter | Revolve or extrude the shank, Ellipse for the thumb grip, chamfer, cosmetic thread | Mass with a custom density (the printed material, for example PLA), reported to stated significant figures |
| Assembly | Guided | Fixed V-block, mates (coincident, concentric, width), thumbscrew position, Interference Detection, swap the yoke to its As Built configuration | Longest overall dimension (maximum distance across parts); assembly mass; center of mass about a custom coordinate system |

What Marty's models need so the measurement questions work:
- V-Block: a chain of edges worth totaling (the V-groove or a slot).
- Yoke: a wall whose thickness varies, so minimum and maximum thickness differ.
- Thumbscrew: the ellipse grip and a cosmetic thread.
- Assembly: a custom coordinate system, and the yoke's two configurations.
- Every part: material and units stated on the drawing.

Answers come from Marty's files: Claude reads them with mass properties once the files arrive.

## Global Variables exercise (Dec 4)

Based on SolidWorks Practice Problem 16.6 (Global Variables, Link Values, and Equations), with permission. Students open 16.6_START.sldprt, create three global variables that group the fillets (Fillet Set 1 = 4 mm, Set 2 = 7 mm, Set 3 = 11 mm), link each fillet's radius to its set, then update the sets to 3, 6 and 14 mm. One quiz with the walkthrough inside it:
- The practice sheet prints the updated volume (1331331 mm³), so students use it as a self-check, not a graded answer.
- The graded checks are values the sheet doesn't give: the volume at the original radii and after a second update Marty picks.
- Upload the part.
Placement: right before the Bearing Chase, which applies global variables on a drawing-only part. It replaces the Equations (CSWA6) question in Open questions, item 1.

## Proposed CSWA gap fixes (Nov 24, not yet decided)

Checked against the official CSWA skill list. Each is a small addition to an existing lesson.
- Offset and Convert Entities: on the Tank (offset the outline for a rim, convert an edge).
- Circular pattern in A1: settled Dec 4, the Bearing Chase.
- Linear feature pattern: was the pillow block's mounting holes. The Pillow Block is gone (Dec 4), so this needs a new home.
- Reference geometry: an axis and a plane on a lesson that needs them (the Pillow Block that had the planes is gone, Dec 4).
- Fill pattern stays out (Marty's call, Nov 23), though it is on the CSWA list.

## Moved to A2

- Chain assembly (the old A1 Assembly Practice: links and pins with angles A, B, and C). Gets a walkthrough page, first in A2. It's the place for angle and parallel mates and for changing a key parameter in an assembly.
- Retractable tape measure: draft, sweep, lip and groove, and configurations for extended and retracted with the tape held at the correct length. The A2 capstone.

## Dropped from the current A1

- Pages: Applying Materials and Measure (QS covers it), Sketching Essentials, Good Sketch Habits, Sketch Ninja Techniques, Using Extrude, Using Modifiers, Convert Entities tip, Using Revolve, Reference Images tip, Reading Multiples tip, Construction Geometry, Working with Variables, Hole Wizard Basics, Sensors tip, Dumb vs Parametric Dimensions, Boolean Operations, Multi-Body Thinking.
- Quizzes: Platonic Solids (already gone), Measurement Practice, Fully Defining Patterns, Troubleshooting Sketches, Variables and Configurations, Equations, and their solution pages. Assembly Practice moves to A2 (above).
- The Ribbon (replaced by the Shaft Collar and Pillow Block; the ribbon stays in HD Complex Forms as the Think Simple example).
- Existing quizzes reworked: V-Block (lessons 1 and 2), Revolved Solids (lesson 3), Extruded Solids becomes Tank only (lesson 5), Gears from McMaster-Carr (lesson 7). New quizzes: Shaft Collar, Pillow Block, Stepper. Creative Builds 1, 2, and 4 are dropped, and so is the single Creative Build planned Nov 23 (Marty, Nov 24: no room).

## CSWA coverage

- Trim (lesson 1) and Ellipse (lesson 2) must be in A1 (Marty, Nov 23). Both are first taught on guided pages, per the fading rule that new tools get guided treatment.
- Angle and parallel mates: the Chain Assembly, mid A1 (Dec 4).
- Linear Sketch Pattern: the stepper's 2 by 2 bolt pattern, now in A2 (Dec 4).
- Configurations: first on the yoke (Nominal, As Built), then the stepper at the start of A2 (Dec 4).
- Fill pattern: not covered, on purpose (Marty, Nov 23: hardly essential).
- Sweep and loft: A2 (tape measure, phone).

## Open questions

Creative build dropped Nov 24 (no room in the schedule). Order changed Nov 24: Pillow Block and Gear Train move up to pacing week 6, ahead of the Stepper.

1. Equations quiz (CSWA6 part with variables A to D): keep as optional drawing-only practice after the Stepper, or cut? Proposed Nov 23: replace it with a 3/4" ball valve (Marty's idea, from a GrabCAD model used for inspiration only; Marty models his own). Parts from the drawing (body, ball, stem, handle, end cap), with a nominal size global variable driving bore, ball, and end sizes, plus a "switch to 1/2 inch and re-measure" question in place of CSWA6's A to D. Optional quick assembly with Open and Closed configs (an angle mate on the handle). Limit mates stay in the A2 drill.
2. Fully Defining Patterns and Troubleshooting Sketches: cut, or fold a short "find what's under defined" check into lesson 1?
3. Gear train scope: reuse the stepper, pillow blocks, and collars as proposed, or keep it a standalone gear plate? (Settled Nov 24: McMaster gears modified, plus the U-joint walkthrough; the gear train now comes before the stepper and uses a downloaded motor.)
4. U-joint walkthrough placement: settled Nov 24. The gear train moves to pacing week 6, so the walkthrough lands before the 2/26 CAD submission. It could still be linked from the Individual Project module.
5. Gear Train support: settled Dec 4. Marty makes a starting point assembly that students build the gear train into.
6. Hole Wizard and Mirror: Marty's answer Dec 4 is SolidWorks Practice Problem 18.6a and 18.6b (a lever arm with mirrored features and Hole Wizard holes). It goes in A2 unless it fits A1 pacing week 8, which is open now that the Stepper moved. Not yet placed.
7. Zipped files and flexible subassemblies: dropped for now (Dec 4), since the U-joint is gone.
