# A1: Making Perfect Parts (CSWA), lesson plan (draft)

Drafted Nov 23, 2026 with Marty. Every lesson follows the fading scaffolding used in the QS coilover series (see `claude/ME1670_SW_Tutorial_Style_Guide.md`): full step by step first, then guided, then drawing only, with a guided refresh only where a concept is new. Each lesson is one page plus one quiz with a mass check. Marty premakes each model before its page is built.

## Lessons

| # | Lesson | Scaffolding | Teaches |
|---|---|---|---|
| 1 | V-Block: Decompose, Then Build | Full step by step, illustrated | Reading the drawing into primitives before modeling, simple fully defined sketches, sketch relations, Trim Entities (the V-groove profile drawn as overlapping lines and trimmed back), end conditions (Up To Surface, Offset From Surface), mass properties about a custom coordinate system |
| 2 | Yoke and Adjustable Screw: Multi-Body Parts | Guided, lighter | The yoke and the screw as separate bodies in the V-block part (Merge Result off), then Combine (Subtract) to cut the screw's threads out of the yoke. Mass of one body vs the whole part. Ellipse: the screw's oval thumb grip (approved Nov 23, needs to be in Marty's model). Final revision (Nov 23): add clearance between the screw and the yoke's threads so the pair prints and turns. Students go back into the part history to make the change and watch the Combine rebuild, which is the module's first design revision and its first link to the course's 3D printing design rules. Configurations (Nov 23): the clearance lives in its own configuration, so the part keeps a Nominal config (no clearance) and an As Built config (printing clearance). Stretch: LMC and MMC configs (least and most material condition), which introduces tolerance limits and sets up TolAnalyst later. This is the first configuration lesson. |
| 3 | Hex Key and Screw Bit | Drawing only, solution video | Revolve, polygon, chamfer, a "change this dimension and re-measure" question |
| 4 | Shaft Collar | Drawing only, quick | A small real part: split slot and a clamp screw hole across the split |
| 5 | Tank | Drawing only | Draft and Shell |
| 6 | Pillow Block | Drawing only for the part, guided for the assembly | Part: base extrude, bearing boss from another plane, counterbored mounting holes with Hole Wizard, Mirror, the bore and a groove for an internal retaining ring. Assembly: download a ball bearing and its snap ring from McMaster-Carr, mount them in the pillow block with standard mates, add a shaft and the lesson 4 shaft collar. Width mate (Nov 23): first taught here, for example centering the bearing in the housing or the pillow block on its base. The A2 drill reuses it. |
| 7 | Gear Train | Terse, plus a walkthrough page | Spur gears downloaded from McMaster-Carr and then modified, gear mate, slot mate. Universal joint (Nov 24): Marty premodels a U-joint that students add to the assembly, which gives more practice mating planes at angles. It arrives as a zipped subassembly, because many students struggle with zipped files on the exam: download, extract before opening, insert the subassembly, and make it flexible so the joint articulates. Essential prep for the individual project. This part is a walkthrough page, not a submission. Moved ahead of the stepper (Nov 24) so the U-joint walkthrough lands before the individual project's 2/26 CAD submission. The shaft runs in the lesson 6 pillow blocks and collars. The motor that mounts through the slots (slot mate sets the center distance) is now a downloaded NEMA 17 model, since students haven't built their own yet. |
| 8 | NEMA 17 Stepper Motor, configured to NEMA 23 and 34 (A1 capstone, Nov 24) | Guided for global variables and equations; lighter on configurations (first taught on the yoke); terse for the modeling | First configuration family driven by variables. Global variables drive face size, bolt pattern, pilot, shaft, and body length; the Modify Configurations table switches sizes. Linear Sketch Pattern: the four face mounting holes as a 2 by 2 sketch pattern, with the spacing tied to the bolt spacing variable so each configuration updates it, and fully defining the pattern (spacing dimensioned, instance counts set). Optional last step: swap the downloaded motor in the gear train for their own configured NEMA 17 with Replace Components. |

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
Placement: just before the NEMA 17 Stepper, which builds its configuration family on global variables. It replaces the Equations (CSWA6) question in Open questions, item 1.

## Proposed CSWA gap fixes (Nov 24, not yet decided)

Checked against the official CSWA skill list. Each is a small addition to an existing lesson.
- Offset and Convert Entities: on the Tank (offset the outline for a rim, convert an edge).
- Circular pattern in A1: the screw bit in lesson 3 (a Phillips tip is four cuts in a circular pattern). Today it first appears on the A2 bearing.
- Linear feature pattern: the pillow block's mounting holes (A1 only has the linear sketch pattern).
- Reference geometry: an axis on a lesson that needs one (planes are already on the pillow block).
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
- Angle and parallel mates: the chain walkthrough in A2.
- Linear Sketch Pattern: lesson 8, the stepper's 2 by 2 bolt pattern (Nov 23).
- Configurations: first on the yoke (Nominal, As Built, and LMC and MMC), then the stepper (Nov 23).
- Fill pattern: not covered, on purpose (Marty, Nov 23: hardly essential).
- Sweep and loft: A2 (tape measure, phone).

## Open questions

Creative build dropped Nov 24 (no room in the schedule). Order changed Nov 24: Pillow Block and Gear Train move up to pacing week 6, ahead of the Stepper.

1. Equations quiz (CSWA6 part with variables A to D): keep as optional drawing-only practice after the Stepper, or cut? Proposed Nov 23: replace it with a 3/4" ball valve (Marty's idea, from a GrabCAD model used for inspiration only; Marty models his own). Parts from the drawing (body, ball, stem, handle, end cap), with a nominal size global variable driving bore, ball, and end sizes, plus a "switch to 1/2 inch and re-measure" question in place of CSWA6's A to D. Optional quick assembly with Open and Closed configs (an angle mate on the handle). Limit mates stay in the A2 drill.
2. Fully Defining Patterns and Troubleshooting Sketches: cut, or fold a short "find what's under defined" check into lesson 1?
3. Gear train scope: reuse the stepper, pillow blocks, and collars as proposed, or keep it a standalone gear plate? (Settled Nov 24: McMaster gears modified, plus the U-joint walkthrough; the gear train now comes before the stepper and uses a downloaded motor.)
4. U-joint walkthrough placement: settled Nov 24. The gear train moves to pacing week 6, so the walkthrough lands before the 2/26 CAD submission. It could still be linked from the Individual Project module.
