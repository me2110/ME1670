# Individual Project (Spring 2027)

Source for the Individual Project module, applied by `steps/s07_individual_project.py`. Plan and decisions: `../Individual_Project_Plan.md`.

| File | What it is |
|---|---|
| `pages/00_start_here.html` | Individual Project: Start Here (was Mechanical Contraption Project Introduction) |
| `pages/01` to `05` | The six milestone assignment pages, one pattern: purpose, what to submit, steps, how it's graded, common mistakes |
| `pages/90_writing_standards.html` | Writing Standards (was Technical Report Glossary) |
| `pages/93_functions_tree_examples.html`, `94_functions_tree_top.html` | Design Tool: Functions Tree: the color-coded tree replaces the old tree image and text version, and a good and poor section goes before "Going forward". |
| `pages/91_best_practices_top.html` | Added to the top of Engineering Drawing Best Practices. The page's detailed practices stay as they are in Canvas. The Self-Review Checklist lives on the 4b page. |
| `spec.py` | Assignment titles, points, due dates, file types, peer review settings, rubrics, module order |
| `render.py` | Fills the placeholders below |
| `figs.py` | The page figures, one slider crank example throughout, part colors in `PART_COLORS`. `python3 figs.py <dir>` writes SVG and 2x PNG. PNGs go to Dropbox `Canvas Build/individual-project/` and the build's figure dir, never the repo. |
| Example sketches | `example_concept_generation.png` and `example_final_concept.png` are cropped from a past student report, used with permission, with no name or caption. They live only in Dropbox and the build's figure dir. Alt text is in `figs.EXTERNAL`. |
| `figs_cq.py`, `crender.py` | CadQuery isometric exploded views of the slider crank (PNG only), rendered with the coilover figures' renderer, copied from `asm_figs_cadquery_bundle.py`. Needs `cadquery` and `numba`. |
| `figs_joints.py` | `joints_and_dof.png`: eight common joints as CadQuery isometrics with purple DOF arrows (revolute, prismatic, cylindrical, screw, spherical, gear pair, cam and follower, fixed). PNG only. |
| `preview.py` | `python3 preview.py out.html <figure dir>` builds one review page of every page |

## Placeholders in the page files

- `{{page:Title}}`, `{{assign:Title}}`, `{{file:path under web_resources}}`: links, resolved at build time.
- `{{block:name}}`: HTML carried over from the current Canvas item (hero GIF, Inspiration list, drawing tutorial embed, past report examples). Past report links name students, so they are never copied into this repo.
- `{{fig:name}}`: a figure from `figs.py` with its alt text, copied into the package by s07 from the build's figure dir.
- `{{rubric}}`, `{{points}}`: the "How it's graded" table and points, from `spec.py`. Change criteria in `spec.py`, never in a page.

## Rules

- Student-facing text: no en or em dashes, few colons and semicolons.
- Color code: each printed part keeps one color of the student's choosing (Start Here suggests a muted palette), hardware gray, in the function tree, terminology table, CAD and every figure. Color never replaces a name.
- No dates in page text or rubrics. Canvas owns due dates (set in `spec.py` for the build), so a date changed by hand in Canvas never leaves a page out of sync.
- Shared standards live on Writing Standards and Engineering Drawing Best Practices. Milestone pages link to them and never copy them.
- Common mistakes come from `grading/ME1670 Comment Register 2.12.md` and the cross-checks in `grading/ME1670 Report Annotation Workflow.md`. Grading criteria match those docs.
