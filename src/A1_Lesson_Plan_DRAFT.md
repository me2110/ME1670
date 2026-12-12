# A1: Making Perfect Parts (CSWA), lesson plan (draft)

Drafted Nov 23, 2026 with Marty. Every lesson follows the fading scaffolding used in the QS coilover series (see `claude/ME1670_SW_Tutorial_Style_Guide.md`): full step by step first, then guided, then drawing only, with a guided refresh only where a concept is new. Each lesson is one page plus one quiz with a mass check. Marty premakes each model before its page is built.

## Lessons (current sequence, Dec 4)

| # | Quiz | Scaffolding | Teaches |
|---|---|---|---|
| 1 | V-Block | Full step by step, inside the quiz | Decompose the drawing into primitives, fully defined sketches and relations, Trim Entities, end conditions, Extrude Cut. Measure after every feature, total length of selected edges, mass with an assigned material |
| 2 | Yoke | Guided | Fillets, the threaded hole, first configurations (Nominal and As Built print clearance). Surface area, maximum thickness |
| 3 | Thumbscrew | Guided, lighter | Ellipse thumb grip, chamfer, cosmetic thread. Mass with a custom density |
| 4 | V-Block Assembly | Guided | First mates (coincident, concentric, width), Interference Detection, switching the yoke to As Built. Longest overall dimension, assembly mass, center of mass about a custom coordinate system |
| 5 | Gear Train | Terse, plus a walkthrough page | Spur gears downloaded from McMaster-Carr and then modified, gear mate, slot mate, a downloaded NEMA 17 mounted through the slots, all built into a starting point assembly Marty provides. Hole Wizard (Dec 4): the motor and bearing mounting holes in the plate, since the Pillow Block and 18.6a/b that taught it are gone. Moved up to follow the V-Block Assembly (Dec 4), so it lands before the 2/26 CAD submission it supports. The U-joint is dropped (Dec 4) |
| 6 | Hex Key and Screw Bit | Drawing only, solution video | Revolve, polygon, chamfer, a "change this dimension and re-measure" question |
| 7 | Tank | Drawing only | Draft and Shell |
| 8 | COE2030 Hammer (added Dec 11, pacing week 6) | Drawing only for the parts, light guidance for the two-part assembly | See "COE2030 Hammer" below |

## A1 pacing (Dec 6, Marty: settled for A1)

| Week | Work | New ideas |
|---|---|---|
| 4 | V-Block series, all of it: V-Block, Yoke, Thumbscrew, V-Block Assembly, quiz A1 V-Block Series: Modeling and Assembly, Stack-Up page, Yoke Clearance Configurations, quiz A1 V-Block Series: Final Check. The two quizzes stay separate. The modeling is quick and the stack-up is a walkthrough, so it is one week's work. | Decomposing a part, relations, global variables, first mates, tolerance and clearance, configurations |
| 5 | Water Bottle walkthrough (new): a bottle with SPI neck finish threads. Marty premakes the model with a named SPI finish (for example 28-400), so the thread pitch and the T, E and H dimensions come from the standard. | Revolve, Shell, swept thread on a helix, Cavity. Cavity (Marty, Dec 7) fills the bottle with water: a water body larger than the bottle's interior is cut by the bottle with the Cavity feature, leaving the water shaped to the inside. Its volume or mass gives the fill capacity. Catalog lid (Marty, Dec 11): a premade 28-400 cap downloaded from a supplier catalog (McMaster-Carr or similar) is inserted and mated to the neck, so students practice finding, downloading and mating a catalog part, then check for interference and report the bottle and cap assembly mass. |
| 6 | COE2030 Hammer (Dec 11), then the Gear Train | Hammer: revolve with a cosmetic thread, prismatic head with pockets and a circular chamfer, two-part assembly. Gear Train: McMaster downloads, gear and slot mates, Hole Wizard |
| 7 | Hex Key and Screw Bit (CAD and Embodiment week) | Revolve, polygon, chamfer, re-measure |
| 8 | Tank, plus a CSWA practice assembly: Scissor Jack (new, Marty builds it). Then the A1 survey. | Draft and Shell unaided, CSWA-style assembly measurement |

Open:
- Tank repeats Shell after the bottle; it stays as drawing-only practice (Draft plus Shell unaided).

Global Variables (Practice Problem 16.6) is dropped (Marty, Dec 7): the Yoke teaches global variables, so it is redundant.

This supersedes the Dec 5 pacing below.

Planning (Dec 5): the V-Block, Yoke and Thumbscrew are all quick and count as one exercise for pacing, though each keeps its own quiz. Proposed CSWA pacing: week 4 V-Block, Yoke and Thumbscrew; week 5 V-Block Assembly; week 6 Gear Train; week 7 Hex Key and Screw Bit (CAD and Embodiment week); week 8 Tank, then the A1 survey.

V-Block series structure (Dec 6, Marty): the V-Block, Yoke, Thumbscrew and Assembly pages, then one quiz, A1 V-Block Series: Modeling and Assembly, which holds the modeling checks (moved off the pages). Then the Stack-Up page, the Yoke Clearance Configurations page (a Clearance configuration of the yoke holds the stack-up nominals 60.2, 15.8 foot width, 11.8, 36.3; the V-block stays as drawn) and a final quiz, A1 V-Block Series: Final Check. Built by step s17; Thumbscrew, Assembly and Configurations pages are unpublished until captured, and their quiz values come from Marty.

New V-Block drawing (Dec 5): `src/a1_vblock/vblock_drawing.py` draws the block by itself to ASME Y14.5 (ANSI B, 1:1, third angle), with centerlines in all three directions marking the origin at the center of the part. Output VBlock_Multiview.pdf lives in Dropbox `Canvas Build/build-figures/`. It replaces the block views on the crowded CSWA sample sheet (Vblock-1_accessible.pdf), which still serves the yoke and adjuster until Marty's redesigned drawings arrive.

Changes Dec 4:
- The V-Block and Adjuster series replaces lessons 1 and 2, Multi-Body Modeling (V-Block) and Measurement Practice (see below).
- The Bearing Chase replaces the Pillow Block, which takes its Hole Wizard, Mirror, retaining ring groove and McMaster bearing out of A1.
- The Shaft Collar is removed.
- The Gear Train loses the U-joint, and with it the zipped flexible subassembly step.
- The NEMA 17 Stepper moves to A2 as its first exercise.
- The Chain Assembly and the Bearing Chase move to the start of A2 (Dec 4, second pass), so Accelerated students, who skip A1, get them too.
- The Global Variables quiz closes the A1 modeling, ahead of the Stepper and Bearing Chase that open A2. (Dropped Dec 7.)
- The Gear Train moves up to follow the V-Block Assembly and picks up Hole Wizard. SolidWorks Practice Problem 18.6a/b is dropped for now (Fall 2027 backlog), so Mirror has no A1 home.
- Width mate is first taught on the V-Block Assembly.
- The Bearing Chase answers the open circular pattern question for A1.

## COE2030 Hammer (added Dec 11)

Marty's addition: students build the COE2030 hammer from the actual COE2030 drawings, so ME1670 modeling connects to a real part made in another GT course.

- **Handle:** revolve plus a **cosmetic thread**, the way threads are usually shown for production (Marty, Dec 11). It repeats the Thumbscrew's cosmetic thread on a real part. The mass check excludes the thread, and the quiz tells students to model the thread's major diameter.
- **Head:** a prismatic body with pockets and a circular chamfer. The circular chamfer is a good place for a revolved cut on a prismatic part ("no one right way," as on the Rod End).
- **Assembly:** the handle threaded into the head (concentric plus coincident to the shoulder). Assembly mass and center of mass make a CSWA-style check after the V-Block Assembly taught the first mates.
- **Week:** pacing week 6 (2/19), before the Gear Train (confirmed by Marty, Dec 11). Week 6 has one light graded item (Concept Sketches, 2.5%).
- **Needs:** the COE2030 drawings and Marty's model. Check the drawing units (likely inch, which also feeds the inch and metric mix). A candidate for a certification item bank family later.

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

## Global Variables exercise (Dec 4, dropped Dec 7)

Dropped: the Yoke teaches global variables (YokeThickness linked with = and the Σ indicator), so this is redundant. Kept here for reference only.

Based on SolidWorks Practice Problem 16.6 (Global Variables, Link Values, and Equations), with permission. Students open 16.6_START.sldprt, create three global variables that group the fillets (Fillet Set 1 = 4 mm, Set 2 = 7 mm, Set 3 = 11 mm), link each fillet's radius to its set, then update the sets to 3, 6 and 14 mm. One quiz with the walkthrough inside it:
- The practice sheet prints the updated volume (1331331 mm³), so students use it as a self-check, not a graded answer.
- The graded checks are values the sheet doesn't give: the volume at the original radii and after a second update Marty picks.
- Upload the part.
Placement: late A1, before the A2 Stepper and Bearing Chase that apply global variables. It replaces the Equations (CSWA6) question in Open questions, item 1.

## Proposed CSWA gap fixes (Nov 24, not yet decided)

Checked against the official CSWA skill list. Each is a small addition to an existing lesson.
- Offset and Convert Entities: on the Tank (offset the outline for a rim, convert an edge).
- Circular pattern: the Bearing Chase, start of A2 (Dec 4).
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
- Angle and parallel mates: the Chain Assembly, start of A2 (Dec 4).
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
6. Hole Wizard and Mirror: settled Dec 4. Hole Wizard goes in the Gear Train. 18.6a/b is dropped for now (Fall 2027 backlog). Mirror is still uncovered: add a mirrored feature to one of Marty's models (the yoke's legs, or the gear train starting assembly's plate), or leave it out.
7. Zipped files and flexible subassemblies: dropped for now (Dec 4), since the U-joint is gone.
