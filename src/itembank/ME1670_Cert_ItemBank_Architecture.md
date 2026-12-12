# ME1670 Certification-Style Item Banks: Architecture and Plan (DRAFT, Dec 10, 2026, rev 2)

**Rev 2 decisions (Marty, Dec 10 by voice).** Q1 is one multiple dropdowns question holding both the rough and the precise base mass. The base part is the same for every student. Randomization lives in at least two numeric follow-up questions, with answers computed for every variable permutation. Answers are crunched in CadQuery, with about five SolidWorks spot checks per family (the extremes included) that must agree within 0.1 %. Tolerance is ±0.5 %. Pilot family: the A1 Tank. Where rev 2 and the text below disagree, rev 2 wins.

**Rev 2 addition, per-variant drawings.** Q1 shows the lettered drawing. Each follow-up shows its own drawing with that variant's numbers plugged in, to cut cognitive load. drawkit renders one sheet per variant from the sweep. The view geometry stays at base proportions and only the dimension values change, so the "trust the numbers, not the picture" lesson holds. Because a formula question can't swap its image per value set, the follow-ups use **numeric banks with one question per variant** (each with its own drawing), and the quiz group picks 1. The formula question becomes the fallback, not the default.

**Drawing note (every exam sheet, Marty, Dec 10).** Views are drawn at the base geometry on every sheet, lettered or filled in. Each sheet carries a note, draft wording: "VIEWS ARE DRAWN AT THE BASE VALUES. PROPORTIONS CHANGE WITH THE VARIABLE VALUES. VALUES ARE SHOWN FOR CONVENIENCE. DO NOT SCALE THE DRAWING."

**Units mix.** The curriculum mixes inch and metric families on purpose. Each family keeps its own unit system for its dimensions (the Tank stays in inches). Mass is always reported in grams, inch families included (Marty, Dec 10). Inch sheets follow Register D19 (no leading zeros, decimals not fractions).

Graded CSWA and CSWP style modeling quizzes for ME1670 A1, A2, Pro and Pro-Adv, built from a reusable library of drawing families and served from Canvas so nothing is public.

## 1. Goals

- Simulate the certification exam: a drawing, a variable table, a material and unit system, and a mass (or center of mass) to report.
- Check base geometry first, then robustness. Q1 says "you're in the ballpark," Q2 says "your geometry is exact," and the variable questions say "your model is parametric and survives change."
- Give 100 students different numbers on the same drawing, so a neighbor's answer is no help.
- Train students to trust dimensions over appearance. The drawing shows one configuration, and the values they model can change its proportions.
- Make every item reproducible from a source file, so a new family takes hours, not days.

## 2. Where things live

| What | Where | Why |
|---|---|---|
| Family specs, drawing scripts, sweep scripts, QTI builder | Private repo me2110/ME1670, `src/itembank/` | Answers never go in the public tutorials repo |
| SolidWorks reference models | Dropbox `ME1670 Spring 2027/Item Bank/<family>/` | Binaries stay out of Git |
| Sweep results (values and masses) | `src/itembank/families/<family>/sweep.csv` in the private repo | Small text, versioned, auditable |
| Drawings and exam viewer | Canvas Course Files `Cert Item Bank/<family>/`, folder hidden from students | Served by Canvas, not public |
| Questions | Canvas question banks, imported in the course IMSCC | Classic Quizzes, so Mastery Paths keep working |

The exam viewer reuses the click-through player's iframe pattern (Course Files `index.html` plus `img/`, iframe in the question text), but it is a much smaller page: one drawing with pan and zoom, a variable letter key, and nothing that carries an answer. Hidden Course Files still serve inside the iframe for enrolled students. Sandbox test 1 in Section 10 confirms this for a quiz question.

## 3. Units of content

```
Family        one design and one reference model (e.g. "Clamp Block 03")
 └ Stage      near-net shape (Stage 1), then detail features (Stage 2), as on the CSWA
    └ Item    one question slot: rough MC, precise mass, changed-variable mass, COM, measure
       └ Variant   one set of variable values with its verified answer
```

- **Family.** A part or an assembly, its drawing(s) with letters in place of the key dimensions, a material, a unit system and a variable list with legal ranges.
- **Stage.** Stage 1 is the near-net shape (the base extrude or revolve and the major cuts). Stage 2 adds the details: shell, holes, slots, grooves, chamfers, fillets, draft. Each stage has its own drawing, as the CSWA does.
- **Item.** A question template tied to one stage.
- **Variant.** One row of the sweep. Every variant is rebuilt and measured in SolidWorks before it can be used.

## 4. Standard quiz pattern (one family)

| # | Item | Stage | Values | Canvas type | Purpose |
|---|---|---|---|---|---|
| 1 | Base mass, rough (1 to 2 sig figs) and precise (4 to 6 sig figs) as two dropdowns | 1 | Base, same for everyone | Multiple dropdowns | Ballpark, then exact base geometry |
| 2 | Mass after variable changes and added features | 1 or 2 | Randomized | Formula (var sets) or numeric bank | Parametric robustness |
| 3 | Mass after further changes and details | 2 | Randomized | Formula (var sets) or numeric bank | Robustness of the detailed model |

More follow-ups can be added per family. The precise dropdown's choices sit about 0.5 % apart so it still checks precision, and each wrong choice carries feedback naming the mistake it models.

Assembly families swap mass for center of mass (X, Y, Z in a given coordinate system, as separate questions or one per quiz) and add a measurement item (distance or angle between named entities), with mate distances and angles as the variables.

A quiz can hold one family, or two or three families back to back (for example a part family and an assembly family), each running its own pattern.

### Why the base is fixed and the follow-ups are random

Canvas Classic Quizzes draw each question group independently, so one student's draws can't be tied together across questions. Fixing the base for everyone keeps Q1 consistent with the model every follow-up starts from. The follow-ups each state their full value set, so each one stands alone, and neighbors almost never share them. Versions assigned by group were considered and dropped, since Canvas has no automatic random assignment (Mastery Paths would only spread students by score).

## 5. Variables and drawings

- Letters (A, B, C...) replace the key dimensions on the drawing. A variable table sits on the sheet for the base values, and each question states the full set of values it uses, CSWA style: "A = 64, B = 22, C = 35 (mm)."
- Variables map to SolidWorks global variables in the reference model. Students may use globals, equations or plain dimension edits. Only the result is graded.
- Each variable has a range and a step (round values, e.g. 40 to 80 by 2) and the family has **validity rules**: wall thickness stays at or above a minimum, holes stay inside their faces, no feature changes its topology (a slot never breaks through, a fillet never consumes a face).
- **The drawing is drawn at one configuration, never re-drawn per variant.** Ranges are deliberately wide enough that some variants look noticeably different from the picture. A standing line in every quiz intro: "The drawing shows one set of values. Your model should follow the numbers, even when it no longer looks like the picture."
- Drawings follow the me1670-tutorial-drawing skill (drawkit, ASME Y14.5, self-graded against the Comment Register), with two exam rules added: letter callouts render like dimension text, and the isometric shows the Stage 2 part at base values.

## 6. Answers, tolerance and distractors

**Measurement.** Every permutation is modeled in CadQuery (OpenCascade), which is far more precise than the ±0.5 % tolerance. The risk is modeling method, not arithmetic: draft (neutral plane and direction) and shell over drafted faces can differ from SolidWorks. So each family gets about five SolidWorks rebuilds through the SolidWorks MCP on Marty's open instance, including the extremes (thinnest shell, steepest draft, ports at their limits). They must match CadQuery within 0.1 %, or the CadQuery model is fixed before any answer is used. Density comes from the SolidWorks material exactly. A permutation is rejected if CadQuery fails, or if the face, edge or body count differs from base (a topology change the drawing doesn't show).

**Sensitivity audit (per stage).** Suppress each detail feature one at a time and record the mass change. The smallest change sets the tolerance:

- Tolerance must be under half the smallest feature delta, so a missing chamfer or a wrong hole size always fails.
- Default ±0.5 % of the answer, tightened if the audit requires it. A family whose smallest feature is lost in any sane tolerance gets the feature made bigger, or gets its own measurement item.
- Precise answers are stored to 2 decimals in grams (MMGS), matching what the CSWA asks for.

**Q1 distractors (rough MC).** Four or five choices at 1 to 2 significant figures. The correct one is the true mass rounded. Each distractor comes from a measured mistake, not a random offset:

- wrong material or default density
- one major cut missed, or one through-cut made blind
- a symmetric feature made one-sided (mid-plane vs one direction)
- inch vs millimeter on one value

Choices must stay distinct after rounding, with at least one rounding step between neighbors. Classic Quizzes support feedback per MC answer, so each distractor's feedback names the likely mistake (this lines up with the Quiz Feedback Register plan in the Canvas Roadmap).

**Numeric feedback.** Classic gives one wrong-answer block per numeric or formula question, so it carries the family's troubleshooting checklist (units, material, sketch fully defined, which features to recheck), most common mistakes first.

## 7. Canvas structure

```
Question bank   ME1670 IB | <Family> | Q1 rough           (1 MC item per form)
Question bank   ME1670 IB | <Family> | Q2 precise         (1 numeric item per form)
Question bank   ME1670 IB | <Family> | Q3 vary S1         (1 formula item, many var sets)
...
Quiz            <Track> Exam <n>
  Group  "Q1"  pick 1 from Q1 bank
  Group  "Q2"  pick 1 from Q2 bank
  ...
```

- **Formula questions** carry the variants as pre-computed var sets (the answer for each set comes from SolidWorks, not from a formula). Canvas shows each student one set. With 40 or more sets, two neighbors rarely match.
- Fallback if formula questions won't import that way: a numeric bank with one question per variant, and a group that picks 1. Same student experience, more items to manage.
- Each question's text holds the exam viewer iframe, then the values, material, units and what to report.
- Quiz settings for the exam feel: time limit, one question at a time with backtracking allowed (as the CSWA allows), one attempt for graded exams, unlimited for practice forms. Answers and correct choices hidden until the window closes.
- Practice and graded versions draw from **different families**, so practice never leaks exam answers.

## 8. Build pipeline (per family)

1. **Spec.** `family.yaml`: id, part or assembly, units, material and density, origin and coordinate system, variables (letter, meaning, base, range, step), validity rules, stage feature lists, items to generate. Marty approves the spec before modeling.
2. **Reference model.** Built with the SolidWorks MCP per `claude/SW_MCP_Modeling_Conventions.md` (no Fix, default feature names, global variables for every letter). Stage 1 and Stage 2 as configurations or as a rollback point.
3. **Drawings.** `<family>_drawing.py` with drawkit, one sheet per stage, letters in place of the variable dimensions, base-value table. Self-graded, then Marty reviews.
4. **Sweep.** `sweep.py` draws candidate value sets (spread across each range, round values only), filters them by the validity rules, rebuilds and measures each in SolidWorks, and writes `sweep.csv` with values, mass, COM, rebuild status and topology counts.
5. **Audit.** Sensitivity audit, tolerance choice, distractor generation, and a spot check: Marty or Claude rebuilds two random variants from scratch from the drawing alone.
6. **Package.** `build_itembank.py` writes the QTI banks and quizzes into the course export (`non_cc_assessments/`) plus the viewer and drawings into `web_resources/Cert Item Bank/<family>/`, as one more patch step in the course build (after `patch_mastery.py`). New families can also go in as a standalone test package for the sandbox.
7. **Review.** Marty steps through the viewer and the questions as a student in the sandbox before anything reaches a live course.

## 9. Skill

A new skill, **me1670-cert-item-bank**, holds this pipeline so future sessions build families the same way. It points to the drawing skill for sheets and to the SolidWorks MCP conventions for models. Scripts (`sweep.py`, `build_itembank.py`, the viewer template) get added to the skill and the repo once the first family proves them.

## 9a. Pilot: A1 Tank

Source drawing: Dropbox `ME1670 Fall 2026/Accessibility/Tank.pdf`. Stays in inches, mass in grams. Target 25 to 30 variants per follow-up question (a neighbor matches on one follow-up about 4 % of the time, on both about 1 in 600). Base: a dual-direction extrude with draft. Variables for the follow-ups: draft angle, shell thickness, and the input and output port heights and locations. That alone gives a few dozen valid permutations. Tank feature order (Marty, Dec 10): body, then the input and outlet bosses, then **Shell last**, removing the two port end-cap faces, so the inside always follows the outside and stays consistent across variants.

Status Dec 11: real geometry from Marty's 5B Tank Drawing rev 2 (mm, ABS, so the Tank family is metric after all). Base: Ø75 two-direction extrude, 40 up at 12° draft, 40 down at 7°, Ø15 ports 15 from top and bottom running 50 from the axis, R10 x2, R3 x2, 2.00 shell opened at both port ends, McMaster 5350K32 fitting subtracted for the 1/4 NPT threads. Marty's variables: wall 1.5 to 3.0, top draft 8 to 15°, port length 40 to 60, top height 30 to 50, bottom height 30 to 50. Base mass with the fitting cut: 44.67 g ABS (45.37 g before the cut, which removes 0.70 g). The fitting is McMaster's STEP, seated with its hex shoulder on each port end. OpenCascade booleans against its helical threads return wrong volumes, so the cut is a mesh boolean (manifold3d). The fast straight-port overlap used in the sweep matches the exact whole-tank mesh boolean within 0.01 % of part mass at walls 1.5, 2.0 and 3.0. Sweep: 28 + 28 variants in about 60 s. At the drawing's own base the threads already run about 3 mm past the straight bore into the R3 junction, so valid() allows no deeper than that, so ports start at 50. Feature audit: R10 4.7 %, fitting cut 1.6 %, R3 0.29 %. Decided Dec 11: keep the R3 fillets and use ±0.25 % for the Tank family (`tol` in family.yaml), so a missing R3 fails. Port length range is now 50 to 65. CadQuery applies R3 before R10, so SolidWorks spot checks must confirm.

**SolidWorks spot checks, Dec 11 (all pass).** Built in SolidWorks 2025 on mcj9560 in Marty's feature order (body, inlet, outlet, R10, R3, Shell), then driven to four extremes. Shelled volume before the fitting cut:

| Variant | Values (others at base) | SolidWorks mm³ | CadQuery mm³ | Difference |
|---|---|---|---|---|
| Base | wall 2.0, draft 12°, top 40, bottom 40, ports 50 | 44,480.25 | 44,484.69 | 0.010 % |
| V1 | wall 1.5, draft 15°, top 50 | 35,194.56 | 35,198.05 | 0.010 % |
| V2 | wall 3.0, draft 8°, top 30, ports 60 | 63,644.52 | 63,654.65 | 0.016 % |
| V3 | bottom 50, ports 65 | 50,534.38 | 50,538.35 | 0.008 % |
| V4 | wall 3.0, top 30, bottom 30, ports 57.5 | 56,466.38 | 56,474.50 | 0.014 % |

All are inside the 0.1 % target, so the R3-before-R10 order in CadQuery doesn't matter. CadQuery runs slightly high every time (by about 0.01 %), well under the ±0.25 % tolerance. The fitting cut itself was not rebuilt in SolidWorks (the mesh boolean was checked two ways instead); one manual Insert Part plus Combine Subtract on the base would close that.

Robustness note for the question feedback: in SolidWorks the R3 port fillet broke twice when the top height or the port height changed ("radius does not fit" and a missing-reference warning), and had to be reselected. Students who change D and E will hit the same thing, so the follow-up feedback should say to check the R3 fillet after a height change.

Next steps: write `family.yaml` with ranges and validity rules, build the CadQuery model, run the sweep, then the SolidWorks spot checks.

## 10. Sandbox tests before the first build

1. An iframe to a hidden Course Files viewer inside a Classic Quiz question, opened as Student View.
2. A formula question imported by QTI with fixed var sets and answers. Does Canvas keep the given answers, or recompute from the formula?
3. Formula question tolerance: does a percentage margin import, or only absolute?
4. Question groups pulling from banks in an imported quiz keep their pick counts and points.
5. Multiple dropdowns questions import with per-answer feedback intact.
6. Grade passback and Mastery Paths on a quiz built entirely from groups.

## 11. Open decisions for Marty

1. Decided: Q1 multiple dropdowns, fixed base, randomized numeric follow-ups, ±0.5 %.
4. Decided: material can be a variable, as an easy way to add variants. Use only SolidWorks library materials, with densities copied exactly from the library. Material only scales mass, so it adds variety but not a new geometry check. Pair it with at least one geometric change in each follow-up.
5. Decided: the A1 Tank is the pilot.
6. How many families per track for Spring 2027, and do practice and graded exams draw from separate libraries (recommended)?


## Tank drawings (Dec 11)

`src/itembank/families/tank/tank_drawing.py` draws the exam sheet on drawkit: ANSI C at 1.5:1, Section A-A on the port plane in the front view position (register L02), wall thickness A dimensioned once with a general note (no TYP, Marty Dec 11), the top view with the cutting plane, a shaded isometric, a values table, and notes. Letters (approved by Marty Dec 11): A wall thickness, B top draft, C port length from the axis, D top height, E bottom height. Every sheet is drawn at the base values; the lettered sheet's table shows the base values, and `--variants` writes one filled-in sheet per sweep.csv row with that row's values in the dimensions and the table. Wall thickness now steps by 0.1 (register D03: no two-place metric values), so the sweep was rerun.

Self-grade notes for Marty:
- D28 (overall width, length and height) is not met on purpose. An overall would be a sum of variables (2C, D + E) and would give students a shortcut past the parametric model. Proposed register exception: exam sheets with lettered variables skip D28.
- The 1/4 NPT threads are shown in simplified form (Y14.6) and called out by leader. At 1.5:1 the major-diameter line sits close to the outer wall line; a 3:1 detail view of one port would show it clearly if wanted.
- The fitting STEP (`fitting_5350K32.step`) stays out of the repo; it lives in Dropbox `ME1670 Spring 2027/5350K32_Zinc-Plated Steel Barbed Hose Fitting.STEP`. Copy it next to `tank_model.py` before running the sweep.

## Next families (Marty, Dec 11)

Hex Key, Screw Bit (both A1, revolve families), a new A2 Linear Rail family, and two more from A2 (Marty, Dec 11): the Bearing Chase ball cage, which already runs on global variables (ball diameter A, pitch diameter B, number of rings C, mass for three value sets) and so needs only the item bank wrapper, and Lid and Cap. Each gets the same pipeline: Marty's model or drawing, family.yaml, CadQuery model, sweep, SolidWorks spot checks, lettered and filled-in drawings.
