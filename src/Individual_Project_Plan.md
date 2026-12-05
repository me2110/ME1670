# Individual Project Revision Plan (Spring 2027)

Started Dec 2, 2026. The goal is to scaffold students up to the level that grading expects, as set by `grading/ME1670 Report Annotation Workflow.md` and `grading/ME1670 Comment Register 2.12.md`, and to make every page more straightforward to follow.

## Page pattern

Every milestone page follows the same pattern:

1. **Purpose**, in two sentences.
2. **What to submit**, as a checklist.
3. **Steps**.
4. **How it's graded**, with criteria that match the grading docs.
5. **Common mistakes**, taken from the register and the annotation cross-checks.

Shared standards each live on one page and are linked from the milestone pages, never copied into them:

- **Writing Standards**: the writing hints, merged with the Technical Report Glossary.
- **Engineering Drawing Best Practices**: the five fundamentals and the full checklist.

## Milestones

| # | Milestone | Due | Weight | Feeds |
|---|---|---|---|---|
| 0 | Project Introduction: requirements table, timeline, and how each milestone becomes a report section | | | |
| 1 | Proposal: mechanism, function tree (functions, not parts), 5 SLS rules with number, unit, rationale and source | 2/5 | 2.5% | Report §1 and §2 |
| 2 | Concept Sketches | 2/19 | 2.5% | Report §1 |
| 3 | CAD and Embodiment: Pack and Go, STLs, and a one-page embodiment table (part names, function mapping, key clearances with intent, BOM with McMaster numbers) | 2/26 | 10% | Report §3 |
| 4a | **Engineering Drawings (Peer Review)**: part sheets only. Submit a draft, then review one classmate's parts as the vendor, using a checklist built from the register's core tier | draft 3/19, review 3/23 | **2%** | |
| 4b | **Engineering Drawing Package (Final)**: revised part sheets, plus an **assembly sheet** and an **exploded view** with balloons and a BOM, plus a short "what changed after review" note | 3/26 | **3%** | Report §6 |
| 5 | Report, with a Table 1 template and the cross-checks as a self-check | 4/16 | 10% | |

Decided Dec 4 (Marty):

- The peer review covers part sheets only, and it is worth 2%.
- The final package requires the assembly drawing and the exploded view, and it is worth 3%.
- Together they replace the old 5% Engineering Drawing Package.
- The fit coupon and other additions are out of scope for now.

## Resolved Dec 4 (Marty)

- Peer review: named reviewers, one classmate, within a section. Assigned by hand in Canvas after the 3/19 draft deadline (automatic assignment does not keep reviews inside a section).
- The 2% splits into 1% for submitting the draft and 1% for giving the review. One Canvas assignment holds both, with a two-row rubric.
- The drawing pages now speak to an individual. The team project drawing assignment is revised separately, next.

## Decided Dec 4, later (Marty)

- The proposal is written as report Sections 1 to 3 under the report's own headings: 1. Introduction (now including tools), 2. Function Tree, 3. Manufacturing Rules.
- Function Tree is its own report section. In the v3 course it sat inside Design Embodiment, so the proposal and the report did not line up. Report rubric: Introduction 1, Function Tree 1, Manufacturing Rules 2, Design Embodiment 2 (was 3), 3D Prints 2, Conclusions 2. The annotation workflow is updated to match.
- No dates in page text or rubrics. Canvas owns due dates.
- 4a rubric (Dec 4, later): no timeliness criteria. Draft 0.5, then the review graded on feedback quality: actionable 0.5, thorough 0.5, trustworthy 0.5 (each finding cites the course guidance it rests on). Supersedes the 1% draft, 1% review split.
- The proposal's "Name the parts now" step becomes "Establish functional terminology", with a terminology table (term, what it does, made by) at the end of the Introduction. In the report it becomes a labeled exploded view in the Introduction (part names). Design Embodiment adds an exploded view labeled with functions (the Function Tree mapped onto the parts).
- The Self-Review Checklist moves from Engineering Drawing Best Practices to the 4b page. Best Practices keeps the vendor, reading order and Five Fundamentals sections on top of its detailed practices.
- Color coding is required (Dec 4): each printed part gets one color, hardware gray. Colors are the student's choice; Start Here suggests a muted palette (steel blue, clay, sage, plum, sand) so assemblies do not look loud. It carries through the terminology table, function tree nodes, sketch labels, CAD appearances, both report exploded views and every report figure. Part sheets stay black lines for the vendor; the exploded view sheet may be shaded.
- Figures (`individual_project/figs.py`), one slider crank example throughout: milestone map, color-coded function tree, two exploded views (names and functions), acceptable range number lines, print or design flow chart, drawing package order. All page examples now use the same slider crank.
- The CAD embodiment table's clearance table becomes "Critical Dimensions and Clearances" (part and feature, reference, nominal, acceptable range, intent). In the report it becomes Table 1, "Critical Dimensions and Fits", adding actual, deviation and Pass or Fail. Pass and Fail judge the print against what the printer should hold (±0.1 mm per printed feature), not the design, so students can say whether a functional issue came from the print or the design.

## Built (Dec 4, branch `claude/individual-project`)

- Page sources in `src/individual_project/pages/`, assignments and rubrics in `src/individual_project/spec.py`, applied by `src/steps/s07_individual_project.py`. See `src/individual_project/README.md`.
- Assignment names: Individual Project 1: Proposal, 2: Concept Sketches, 3: CAD and Embodiment, 4a: Engineering Drawings (Peer Review), 4b: Engineering Drawing Package (Final), 5: Report.
- Rubric weights inside each milestone are proposals for review (see spec.py).

## Open

- Rubric point splits within each milestone.
- When printed parts come back to students (Start Here says "when your parts come back").
- Out of scope for now: the fit coupon and the other unpublished planning pages in the module.
