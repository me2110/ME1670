# ME1670 Spring 2027 Build Manifest (draft for review)

The blueprint for the .imscc build. Every module and item in final order, plus (since Nov 28) where each page's master copy lives. All ✱ decisions resolved Nov 16.

**Key**

- Type: Page, Quiz (Classic), Survey (graded survey), Assign (assignment), File, Link
- Status: P published, U unpublished
- Req (module requirement): view, submit, score (score at least, set to full credit for now), none
- Group: RHD Rapid Hand Drawing, QSC Quick Start Completion, M1 First Module Completion, M2 Second Module Completion, CERT Certification, PRAC Skill Building Practice (0%), IND Individual Project, TEAM Team Project
- Due: a Canvas due date (Friday 11:59pm unless noted). "pace" means no Canvas due date, with a suggested date on the Class Schedule page (Quick Start) or the Your Track pages (everything after the screener)
- All completion items are worth 10 points, except Certification group items at 5. Group weights do the weighting.

---

## Build process and page sources (added Nov 28, 2026)

The Spring 2027 course is built fresh: one import package into a **new course shell** when it's time to publish. Several chats build pages, so these rules keep them from overwriting each other.

### Rules
1. **Owner column (relaxed Dec 1).** The Owner column records which chat built a page, for finding its history. It is not required. A new page can say "none", and any chat may edit a page, as long as the master copy in the build folder is updated.
2. **The old Canvas course is frozen for content** from the baseline export on. Edits made there after the export don't reach the new course unless they're redone in the build folder.
3. **Build folder:** `Dropbox/ME1670 Spring 2027/Canvas Build/<folder>/` with `canvas_body.html` (relative `images/` links, Canvas-safe), `images/` and `alt_text.md`. That's the input `claude/build_imscc.py` takes.
4. **Image names are unique across the whole course.** Every page keeps its own prefix (column below). Shared images (tool icons, the flowchart) are copied into each page that uses them under that page's prefix, or listed once under Shared.
5. **When a page is final,** write the folder, update Last change and set Status to "in build folder".
6. **One final build** in one session collects every folder, checks that every image link resolves, names are unique, every image has alt text, and there are no en or em dashes, then makes one package per `claude/ME1670_Canvas_IMSCC_Workflow.md`.
7. Figure scripts stay the master copy for figures. Mouse action markers are a build step (`claude/ME1670_Mouse_Action_Markers.md`), so rebuild figures with the run files, which apply them.

**Baseline export:** received Nov 28 (`mj151-sandbox-20261118-export.imscc`, the current sandbox course with the coilover, Dos and Don'ts and Seven Basic Features pages, reordered modules and Mastery Paths on). Mastery Paths rules came through in the v3 import (Marty, Dec 1). The export carries them in `external_content/conditional_release.json`, but only the screener rule existed (see Mastery path setup).

**How the package is built (Nov 28):** patch the export rather than assemble from parts, so quizzes, assignments, rubrics, modules and settings come along unchanged. `claude/patch_export.py` takes the unzipped export plus the marked figures, the new Dos and Don'ts figures and the Visualize build, and writes the package. First build: `QS Coilover/ME1670_Spring2027_build.imscc` (Nov 28). For a later build, rerun it on a fresh export, adding any new page edits to the script. Import into a **new course shell** (course settings stay in the package for that). Items whose titles say "delete" or "move to a1" in the export were left as they are.

**New pages (Dec 1):** a page that is not in the export is added by its own step script run on the same unzipped export folder. First one: `claude/mates_intro/patch_mates.py` adds Introduction to Mates before Assembly Dos and Don'ts (order and notes in `claude/ME1670_Canvas_IMSCC_Workflow.md`). Second: `claude/qs_assembly/patch_asm.py` adds QS Coilover: Assembly after QS Coilover: Rod End. It runs last, after `patch_icons.py`, because the page already carries its library icons (notes in `claude/qs_assembly/README.md`).

### Page sources

Owner chats: **Visualize** = the chat that built the Visualize page and the mouse markers (Nov 26 to 28). **Modeling tutorial** = "SolidWorks modeling tutorial" (Nov 20 to 21). **Preload Nut** = "QS Preload Nut" (Nov 21 to 22). **Perspective app** = "2-point perspective drawing app". **Mates** = the "Introduction to Mates" chat (Nov 30 to Dec 1). **?** = not confirmed.

| Page | Module | Build folder | Prefix | Master copy | Owner | Last change | Status |
|---|---|---|---|---|---|---|---|
| QS Coilover: Piston Rod | 2 QS | qs-coilover-piston-rod | rod_ | Live Canvas page (baseline export). Figures: `rod_run2.py` + `coilover_markers_run.py` | Visualize | Nov 28 | In build package (markers, alt and step text, drag figure in help box) |
| QS Coilover: Preload Nut | 2 QS | qs-coilover-preload-nut | nut_ | Live Canvas page (newer than Dropbox `PreloadNut_page`). Figures: `nut_run.py` + markers | Visualize | Nov 28 | In build package (markers and text edits) |
| QS Coilover: Cylinder | 2 QS | qs-coilover-cylinder | cyl_ | Live Canvas page (`QS_Coilover_Cylinder_canvas.html` in Dropbox matches it). Builder `cylinder_make_page.py`, figures `cylinder_run.py` + markers | Visualize | Nov 28 | In build package (markers and text edits) |
| QS Coilover: Spring Seat | 2 QS | qs-coilover-spring-seat | seat_ | Live Canvas page. Builder `springseat_make_page.py`, figures `springseat_build_figs.py` + markers | Visualize | Nov 28 | In build package (markers and text edits) |
| QS Coilover: Rod End | 2 QS | qs-coilover-rod-end | rodend_ | Live Canvas page. Builder `sw_tutorial_make_page2.py`, figures `sw_tutorial_build_figs2.py` + markers | Visualize | Nov 28 | In build package (markers and text edits) |
| QS Coilover: Assembly | 2 QS, right after QS Coilover: Rod End | qs-coilover-assembly | qsasm_ (icons keep swi_, into SW Icons) | `claude/asm_page_bundle.py` (builder, figure scripts, `make_build.py`), alt text `claude/QS_Coilover_Assembly_alt.txt`, notes `claude/qs_assembly/README.md`. PNGs in the Dropbox build folder | none (QS Coilover Assembly chat) | Dec 1 (locked: 74 figures, 19 icons, blown-up insets) | In build folder. Add with `claude/qs_assembly/patch_asm.py`, run last, after `patch_icons.py` |
| SolidWorks Part Modeling Dos and Don'ts | 1 Course Introduction | sw-part-modeling-dos-donts | pm_ | `dd_figkit/make_pm_page.py` + kit figures (README build order) | Visualize | Nov 28 (27 items, 3 new figures) | In build package; builder updated to match |
| Introduction to Mates | 1 Course Introduction, right before SolidWorks Assembly Dos and Don'ts | sw-intro-mates | mates_ | `claude/mates_intro/` (`canvas_body.html`, `alt_text.md`, `mates_make_page.py`, figure scripts, `patch_mates.py`, README). PNGs in the Dropbox build folder | Mates | Dec 1 (15 figures, build step tested on a mock export) | Build step written, not yet in a package. Add with `patch_mates.py` |
| SolidWorks Assembly Dos and Don'ts | 1 Course Introduction | sw-assembly-dos-donts | asm_ | `dd_figkit/make_asm_page.py` + kit figures | Visualize | Nov 28 (3 marked figures) | In build package; builder updated to match. `patch_mates.py` adds a "New to mates?" line at the top |
| Step-By-Step Raytraced Renderings in SolidWorks Visualize | 15 Team Project | sw-visualize-intro | viz_ | `viz_make_page.py` (`Visualize_Intro_canvas.html`, relative links), zip in Dropbox `visualize` | Visualize | Nov 27 | In build package (replaces the old Visualize page) |
| QS Identifying the Seven Basic Features (Basic Features Intro) | 2 QS | qs-basic-features | basics_ | `basics_*.py`, `Basic_Features_Intro_alt_text.md`, `BasicFeatures_Intro_canvas.zip` in Dropbox QS Coilover | ? | Nov 21 | ? |
| HD Orthographic & Isometric Views | 3 HD | hd-ortho-iso | ? | `HD_Orthographic_Isometric.html`, `ortho_figs.py` | ? | Nov 18 | ? |
| HD: Orthographic & Isometric (assignment) | 3 HD | hd-assign-ortho-iso | ? | `HD_Assignment_Ortho_Iso.html` | ? | Nov 18 | ? |
| HD Perspective Construction: Booleans | 3 HD | hd-booleans | ? | `HD_Perspective_Booleans.html`, `boolean_figs.py`, `boolean_pitfalls.py` | ? | Nov 18 | ? |
| HD Perspective Construction: Complex Forms | 3 HD | hd-complex-forms | ? | `HD_Perspective_Complex_Forms.html`, `hd3d.py`, `camera_figs.py`, `wine_figs.py` | ? | Nov 18 | ? |
| HD: Booleans & Complex Forms (assignment) | 3 HD | hd-assign-booleans-complex | ? | `HD_Assignment_Booleans_Complex.html` | ? | Nov 18 | ? |
| HD Perspective Trainer (page that links the app, uploaded to Canvas as a flat HTML file) | 3 HD, after item 3 (HD Perspective Construction: Cubes) | hd-perspective-trainer | pt_ | App: `Perspective_Trainer_index.html`, copied as `images/pt_perspective_trainer.html`; notes in `Perspective_Trainer_README.md`. Page text: `canvas_body.html` in the build folder. The page links the app with `href="images/..."`, so the final build has to copy that file and rewrite `href` links too (`build_imscc.py` only handles `src`) | Perspective app | Nov 28 (build folder written: page, app file, alt_text.md; no images) | In build folder; not yet in the Nov 28 package (add with `patch_export.py`) |
| Every other page and quiz | all | n/a | n/a | Baseline export, carried over unchanged | none | Nov 28 | In build package as exported |

Not edited by the build: the syllabus and course settings come from the export as they are (right for a new course shell). Mastery Paths rules come along in the export (confirmed in the v3 import, Dec 1). A1 and A2 lesson plans are drafts, not pages yet.

---

## Grade groups (in Gradebook order)

| Position | Group | Weight | Rule |
|---|---|---|---|
| 1 | Rapid Hand Drawing | 8% | none |
| 2 | Quick Start Completion | 2% | none |
| 3 | First Module Completion | 10% | drop lowest 1 |
| 4 | Second Module Completion | 15% | drop lowest 1 |
| 5 | Certification | 5% | drop lowest 3 |
| 6 | Individual Project | 30% | unchanged |
| 7 | Team Project | 30% | unchanged |
| 8 | Skill Building Practice | 0% | none |

Prefixes (decided Nov 16): QS Quick Start, HD Rapid Hand Drawing, A1 and A2 (CSWA, Associate), Pro (CSWP Prep), Pro-Adv (CSWP Advanced Prep).

Removed groups: CAD Skill Building, Skill Building Modules, CSWP Ungraded, Assignments (empty), Tokens (Nov 18).

Late policies (Nov 18, set in the package): missing submissions get 0, and late submissions lose 1.4% per day (9.8% per week, matching "up to 10% per week"). Marty clears the late deduction in the Grade Detail tray when a token is claimed.

---

## 1. Course Introduction

| # | Item | Type | Status | Req | Group | Due |
|---|---|---|---|---|---|---|
| 1 | Review Syllabus | Link | P | none | | |
| 2 | How SolidWorks Credit Works | Page | P | none | | |
| 3 | Course Supplies | Page | P | none | | |
| 4 | Accessing and Installing SolidWorks 2026 | Page | P | none | | |
| 5 | Grade Breakdown | Page | P | none | | |
| 6 | Class Schedule | Page | P | none | | |
| 7 | Course Feedback: Midterm (anonymous) | Survey (ungraded) | P | none | | open 2/22 to 3/5 |

**Dos and Don'ts pages (Dec 1):** the export already holds SolidWorks Part Modeling Dos and Don'ts and SolidWorks Assembly Dos and Don'ts in this module, and their positions come from the export, so they are not numbered above. **Introduction to Mates** goes immediately before SolidWorks Assembly Dos and Don'ts, placed by `patch_mates.py`.

Removed: Class Schedule Copy, Implement auto-grading, Plagiarism and Verification Note (Nov 18, covered in the syllabus), Buy a Mouse and The Dunning-Kruger Effect (Nov 18, fewer pages to read; the mouse is in the syllabus supplies list). Moved: Technical Report Glossary to Individual Project.

## 2. SolidWorks Quick Start: Coilover Build

No prerequisite. Completion: all requirements. **Students must move through requirements in sequential order** (decided Nov 16), so the screener and QS Completion unlock only after everything above them. Completing Quick Start (submitting the screener) unlocks A1, A2, Pro, Pro-Adv, Certification, and Speed Exercises (Nov 18). Course Introduction, Rapid Hand Drawing, and both projects stay open from day one. Quick Start Checkpoint is merged in here.

**Nov 28 note:** the coilover build was made as five part pages in series order Piston Rod, Preload Nut, Cylinder, Spring Seat, Rod End (`claude/ME1670_SW_Tutorial_Style_Guide.md` Section 2), not the four pages planned in items 10 to 20 below. Marty to decide how the five pages, their checkpoints and the assembly page map onto items 10 to 20 before the build. **Dec 1:** the assembly page, QS Coilover: Assembly, is locked and goes in right after the Rod End page (`patch_asm.py`), unpublished. Set its requirement after import if it should gate the screener.

| # | Item | Type | Status | Req | Group | Due |
|---|---|---|---|---|---|---|
| | **Setup and orientation** (text header) | | | | | |
| 1 | QS Customization & Shortcuts (Hot Key Maps merged in) | Page | P | view | | |
| 2 | QS Navigating in Space and Time | Page | P | view | | |
| 3 | QS Quick Tip: Instant3D Is Bad | Page | P | none | | |
| | **Parametric philosophy** | | | | | |
| 4 | QS Parametric CAD Process | Page | P | view | | |
| 5 | QS Parametric Flow Chart + SW Feature Guide | Page | P | view | | |
| 6 | QS Identifying the Seven Basic Features | Page | P | view | | |
| 7 | QS Interpreting Drawings | Page | P | view | | |
| 8 | QS Selecting and Working With Sketch Relationships | Page | P | view | | |
| 9 | QS Parametric CAD in 1962 (optional) | Page | U | none | | |
| | **Coilover build** | | | | | |
| 10 | QS Coilover 1: Cylinder Body | Page | U | view | | |
| 11 | QS Coilover 1 Checkpoint | Quiz | U | score | PRAC | pace |
| 12 | QS Coilover 2: Piston and Rod | Page | U | view | | |
| 13 | QS Coilover 2 Checkpoint | Quiz | U | score | PRAC | pace |
| 14 | QS Coilover 3: Seals, Spring, and Hardware | Page | U | view | | |
| 15 | QS Coilover 3 Checkpoint | Quiz | U | score | PRAC | pace |
| 16 | QS Assembly Mates | Page | P | view | | |
| 17 | QS Bottom-Up, Top-Down, and Contexts | Page | P | view | | |
| 18 | QS Coilover 4: Suspension Assembly | Page | U | view | | |
| 19 | QS Coilover 4 Checkpoint | Quiz | U | score | PRAC | pace |
| 20 | QS Coilover: Submit All Files Here | Quiz | U | submit | PRAC | pace (1/27) |
| | **Checkpoint** | | | | | |
| 21 | QS Screener | Quiz | U | submit | PRAC | 1/29 |
| 22 | QS Your Track: CSWA | Page | P | none | | released by screener, below 70% |
| 23 | QS Your Track: CSWA Accelerated | Page | P | none | | released by screener, 70 to 89% |
| 24 | QS Your Track: CSWP | Page | P | none | | released by screener, 90% and up |
| 25 | QS Completion | Survey | P | none | QSC | 1/29 |

Coilover checkpoints have no uploads, so "score at least" works. All coilover files go in item 20. In sequential order, a "score at least" item locks everything after it until the score is met, including later solution pages; Quick Start has no solution pages after its checkpoints, so this only affects pacing. Screener: 90 minutes, 1 attempt, no uploads, auto-graded, unpublished until the questions are written.

Applying materials, Measure, and mass properties will be built into the coilover tutorial as scaffolded steps (Marty), since students skip the intro videos. The old Phase 1 pages stay in Phase 1 for now and may be retired once the coilover covers them.

## 3. Rapid Hand Drawing

No prerequisite. Runs alongside the SolidWorks modules.

| # | Item | Type | Status | Req | Group | Pts | Due |
|---|---|---|---|---|---|---|---|
| 1 | HD Orthographic & Isometric Views | Page | P | none | | | |
| 2 | HD: Orthographic & Isometric | Assign | P | none | RHD | 1 | 1/22 |
| 3 | HD Perspective Construction: Cubes | Page | P | none | | | |
| 4 | HD: Cubes | Assign | P | none | RHD | 2 | 2/5 |
| 5 | HD: Cubes Solution | Page | P | none | | | |
| 6 | HD Perspective Construction: Cylinders | Page | P | none | | | |
| 7 | HD: Cylinders | Assign | P | none | RHD | 2 | 2/5 (same date as Cubes, Nov 24) |
| 8 | HD: Cylinders Solution | Page | P | none | | | |
| 9 | HD Perspective Construction: Booleans | Page | U | none | | | |
| 10 | HD Perspective Construction: Complex Forms | Page | U | none | | | |
| 11 | HD: Booleans & Complex Forms | Assign | U | none | RHD | 5 | 3/5 |
| 12 | HD: Booleans & Complex Forms Solution | Page | U | none | | | |

Item 1 replaces the HD Orthographic Views deck and the HD Creating Orthographic Drawings page (Nov 17). Item 2's rubric moves to the three-level scale.

Naming (decided Nov 16): lessons "HD Perspective Construction: …", assignments "HD: …", solution videos "HD: … Solution".

Rubrics: the Perspective Drawing rubric is split across items 4, 7, and 11. Item 11 adds Complex Forms criteria (multiview with cutting planes, section views, construction, overlay).

## 4. A1: Making Perfect Parts (CSWA)

Prerequisite: SolidWorks Quick Start complete (Nov 18). Completion: all requirements.

| # | Item | Type | Status | Req | Group | Due |
|---|---|---|---|---|---|---|
| 1 | A1 Applying Materials, Using Measure & Mass Properties | Page | P | view | | |
| 2 | A1 Measurement Practice | Quiz | P | score | PRAC | pace |
| 3 | A1 Measurement Practice Solution | Page | P | none | | |
| 4 | A1 Sketching Essentials: Using Smart Dimensions | Page | P | view | | |
| 5 | A1 Good Sketch Habits | Page | P | view | | |
| 6 | A1 Fully Defining Patterns | Quiz | P | score | PRAC | pace |
| 7 | A1 Fully Defining Patterns Solution | Page | P | none | | |
| 8 | A1 Sketch Ninja Techniques | Page | P | view | | |
| 9 | A1 Troubleshooting Sketches | Quiz | P | score | PRAC | pace |
| 10 | A1 Troubleshooting Sketches Solution | Page | P | none | | |
| 11 | A1 Using Extrude Boss/Extrude Cut | Page | P | view | | |
| 12 | A1 Using Modifiers: Fillet, Chamfer, Shell, and Offset | Page | P | view | | |
| 13 | A1 Quick Tip: Convert Entities and Offset | Page | P | none | | |
| 14 | A1 Creative Build 1: Free Build | Quiz | U | submit | PRAC | pace |
| 15 | A1 Extruded Solids (Ribbon, Tank) | Quiz | P | submit | PRAC | pace |
| 16 | A1 Extruded Solids Solution | Page | P | none | | |
| 17 | A1 Using Revolved Boss/Revolved Cut | Page | P | view | | |
| 18 | A1 Revolved Solids (Hex Key, Screw Bit) | Quiz | P | submit | PRAC | pace |
| 19 | A1 Revolved Solids Solution | Page | P | none | | |
| 20 | A1 Quick Tip: Reference Images in Sketches | Page | P | none | | |
| 21 | A1 Creative Build 2: Model From Views or Images | Quiz | U | submit | PRAC | pace |
| 22 | A1 Quick Tip: Reading Multiples on Drawings (10x and TYP) | Page | P | none | | |
| 23 | A1 Construction Geometry | Page | P | view | | |
| 24 | A1 Working with Variables | Page | P | view | | |
| 25 | A1 Variables & Configurations | Quiz | P | score | PRAC | pace |
| 26 | A1 Variables & Configurations Solution | Page | P | none | | |
| 27 | A1 Creative Build 4: Configurable Product Family (optional) | Quiz | U | none | PRAC | pace |
| 28 | A1 Hole Wizard Basics | Page | P | view | | |
| 29 | A1 Equations: Don't Forget the Equals Sign or the Quotation Marks | Quiz | P | submit | PRAC | pace |
| 30 | A1 Equations Solution | Page | P | none | | |
| 31 | A1 Quick Tip: Sensors | Page | P | none | | |
| 32 | A1 Dumb vs Parametric Dimensions | Page | P | view | | |
| 33 | A1 Gears from McMaster-Carr | Quiz | U | submit | PRAC | pace |
| 34 | A1 Boolean Operations for Complex Geometry | Page | P | view | | |
| 35 | A1 Multi-Body Thinking | Page | P | view | | |
| 36 | A1 Multi-Body Modeling (V-Block) | Quiz | P | submit | PRAC | pace |
| 37 | A1 Multi-Body Modeling Solution | Page | P | none | | |
| 38 | A1 Assembly Practice | Quiz | P | submit | PRAC | pace |
| 39 | A1 Assembly Practice Solution | Page | P | none | | |

Moved out: Customization, Navigating, Hot Key Maps, Instant3D (to Quick Start); perspective pages and assignment (to Rapid Hand Drawing).
Removed: the two note pages, Extrudes Warm-Up and its solution, Platonic Solids quiz and its solution, and the Quick Tips module. QuickTip: Applying Materials merges into A1 Applying Materials; duplicate QuickTip copies are deleted.

## 5. A1 Wrap-Up (CSWA track)

Prerequisite: A1 module complete. Named by track because students on other tracks may see this module as an empty header.

| # | Item | Type | Status | Req | Group | Due |
|---|---|---|---|---|---|---|
| 1 | A1 Completion (CSWA) | Survey | P | none | M1 | 3/5, released by screener below 70% |

## 6. A2: Putting It All Together (CSWA)

Prerequisite: SolidWorks Quick Start complete (Nov 18). Completion: all requirements.

| # | Item | Type | Status | Req | Group | Due |
|---|---|---|---|---|---|---|
| 1 | A2 Daisy Cylinders | Quiz | P | submit | PRAC | pace |
| 2 | A2 Daisy Cylinders Solution | Page | P | none | | |
| 3 | A2 Lid and Cap Challenge | Quiz | P | submit | PRAC | pace |
| 4 | A2 Lid and Cap Solution | Page | P | none | | |
| 5 | A2 Modifying Part History & Feature Reordering | Page | P | view | | |
| 6 | A2 Advanced Measuring, Custom Material and Mass Properties | Page | P | view | | |
| 7 | A2 Assembly Basics | Page | P | view | | |
| 8 | A2 Assembly In Place | Page | P | view | | |
| 9 | A2 Automatic Assembly Features | Page | P | view | | |
| 10 | A2 Exploded Views | Page | P | view | | |
| 11 | A2 Power Transmission in Assembly | Page | P | view | | |
| 12 | A2 Introduction to Parametric Belts (optional) | Page | P | none | | |
| 13 | A2 Essential Assembly Tools | Page | P | view | | |
| 14 | A2 Refining a Mechanical Design | Quiz | P | score | PRAC | pace |
| 15 | A2 Refining a Mechanical Design Solution | Page | P | none | | |
| 16 | A2 Splines and 3D Sketching | Page | P | view | | |
| 17 | A2 Loft and Sweep | Page | P | view | | |
| 18 | A2 Loft and Sweep: Phone | Quiz | P | submit | PRAC | pace |
| 19 | A2 Loft and Sweep: Phone Solution | Page | P | none | | |
| 20 | A2 Creative Build 3: Injection Molded Part | Quiz | U | submit | PRAC | pace |
| 21 | A2 Drawing Tools | Page | P | view | | |
| 22 | A2 Additional Drawing Features | Page | P | view | | |
| 23 | A2 Drawing Tools Quiz | Quiz | P | score | PRAC | pace |

## 7. A2 Wrap-Up (CSWA and Accelerated tracks)

Prerequisite: A2 module complete.

| # | Item | Type | Status | Req | Group | Due |
|---|---|---|---|---|---|---|
| 1 | A2 Completion (CSWA) | Survey | P | none | M2 | 4/9, released by screener below 70% |
| 2 | A2 Completion (Accelerated) | Survey | P | none | M1 | 3/5, released by screener 70 to 89% |

## 8. Pro: CSWP Prep

Prerequisite: SolidWorks Quick Start complete (Nov 18). Completion: all requirements.

| # | Item | Type | Status | Req | Group | Due |
|---|---|---|---|---|---|---|
| | **Header: CSWP Segment 1: Parametric Part Modeling** | Header | | | | |
| 1 | Pro That One Part | Quiz | P | submit | PRAC | pace |
| 2 | Pro That One Part Solution | Page | P | none | | |
| 3 | Pro Pattern Features | Page | P | view | | |
| 4 | Pro Splines and 3D Sketching (duplicate of the A2 page) | Page | P | view | | |
| 5 | Pro 3D Sketching Practice | Quiz | P | score | PRAC | pace |
| 6 | Pro 3D Sketching Practice Solution (to be created) | Page | U | none | | |
| 7 | Pro Scale, Multi-Part Files, and Files from Multiple Parts | Page | P | view | | |
| 8 | Pro SW Wizard: Weird Flex, But OK | Quiz | P | score | PRAC | pace |
| | **Header: CSWP Segment 2: Direct Modeling and Design Changes** | Header | | | | |
| 9 | Pro Direct Modeling: Move and Delete Face | Page | P | view | | |
| 10 | Pro Direct Modeling | Quiz | P | submit | PRAC | pace |
| 11 | Pro Direct Modeling Solution | Page | P | none | | |
| 12 | Pro That Green Part | Quiz | P | submit | PRAC | pace |
| 13 | Pro That Green Part Solution | Page | P | none | | |
| | **Header: CSWP Segment 3: Assemblies** | Header | | | | |
| 14 | Pro Quick Tip: Replacing Parts in Assemblies | Page | P | none | | |
| 15 | Pro Assembly Layout Sketches and Blocks | Page | P | view | | |
| 16 | Pro Top-Down Complex Assemblies | Page | P | view | | |
| 17 | Pro SW Wizard: Chains in Assembly | Quiz | P | submit | PRAC | pace |

Organized by CSWP exam segment (decided Nov 17): Segment 1 is parametric part modeling (That One Part), Segment 2 is direct modeling (Direct Modeling, That Green Part), Segment 3 is assemblies. Marty plans more assembly exercises for Segment 3.
Item 4 is a duplicate of A2 Splines and 3D Sketching, so CSWP-track students have it before 3D Sketching Practice. Transitional duplication is fine until the instructional content is revised.
Item 6 stays unpublished until Marty creates the solution.
Removed: duplicate splines page, Cavity/Core quiz and its solution.

## 9. Pro Wrap-Up (Accelerated and CSWP tracks)

Prerequisite: Pro module complete.

| # | Item | Type | Status | Req | Group | Due |
|---|---|---|---|---|---|---|
| 1 | Pro Completion (CSWP) | Survey | P | none | M1 | 3/5, released by screener 90% and up |
| 2 | Pro Completion (Accelerated) | Survey | P | none | M2 | 4/9, released by screener 70 to 89% |

## 10. Pro-Adv: CSWP Advanced Prep

Prerequisite: SolidWorks Quick Start complete (Nov 18). Completion: all requirements. Everything unpublished until content exists.

| # | Item | Type | Status | Req | Group | Due |
|---|---|---|---|---|---|---|
| 1 | Pro-Adv Sheet Metal | Page | U | view | | |
| 2 | Pro-Adv Sheet Metal Practice | Quiz | U | submit | PRAC | pace |
| 3 | Pro-Adv Weldments | Page | U | view | | |
| 4 | Pro-Adv Weldments Practice | Quiz | U | submit | PRAC | pace |
| 5 | Pro-Adv Surfacing | Page | U | view | | |
| 6 | Pro-Adv Surfacing Practice | Quiz | U | submit | PRAC | pace |
| 7 | Pro-Adv Mold Tools | Page | U | view | | |
| 8 | Pro-Adv Mold Tools Practice | Quiz | U | submit | PRAC | pace |

## 11. Pro-Adv Wrap-Up (CSWP track)

Prerequisite: Pro-Adv module complete.

| # | Item | Type | Status | Req | Group | Due |
|---|---|---|---|---|---|---|
| 1 | Pro-Adv Completion (CSWP) | Survey | P | none | M2 | 4/9, released by screener 90% and up |

## 12. Certification

Prerequisite: SolidWorks Quick Start complete (Nov 18). No sequential order.

| # | Item | Type | Status | Req | Group | Pts | Due |
|---|---|---|---|---|---|---|---|
| 1 | How to Take the CSWA and CSWP | Page | P | none | | | |
| 2 | CSWA Certificate Upload | Quiz (upload only) | P | none | PRAC | 0 | 4/27 |
| 3 | CSWA Attestation | Quiz | P | none | CERT | 5 | 4/27 |
| 4 | CSWP Certificate Upload | Quiz (upload only) | P | none | PRAC | 0 | 4/27 |
| 5 | CSWP Attestation | Quiz | P | none | CERT | 5 | 4/27 |
| 6 | Certificate Credit: First Module | Survey | P | none | M1 | 10 | 4/27, released by either attestation |
| 7 | Certificate Credit: Second Module | Survey | P | none | M2 | 10 | 4/27, released by either attestation |
| 8 | OPTIONAL CSWA Make-Up Assignment: Mechanical Option A | Assign | P | none | CERT | 5 | 4/27 |
| 9 | OPTIONAL CSWA Make-Up Assignment: Sculptural Form Option B | Assign | P | none | CERT | 5 | 4/27 |

Item 1 restores the exam instructions and tips from the old CSWA/CSWP Exam assignment, updated for the new modules (Nov 18). Attestations: unlimited attempts, keep highest. All Certification group items are 5 pts (decided Nov 16), matching the 5% weight, so students don't read the make-ups as extra credit. Make-ups replace a CSWA attempt only, not a CSWP attempt, and earn only the Certification credit, never module credit. Removed: CSWA/CSWP Exam assignment.

## 13. Speed Exercises (Optional Practice)

Prerequisite: SolidWorks Quick Start complete (Nov 18). Otherwise unchanged. Speed Quiz Introduction, Speed Challenges 1 to 5 (graded surveys, PRAC, no due dates).

## 14. Individual 3D Printing Project

Untouched except: Technical Report Glossary added (U), and due dates set for Spring 2027: Proposal 2/5 and Concept Sketches 2/19 (split into two assignments Nov 24; 2.5% each, totaling the old 5%, since the proposal is the first real writing assignment), CAD Submission 2/26, Engineering Drawing Package 3/26, Report 4/16. Note pages stay as they are.

## 15. Team Project

Untouched except Spring 2027 due dates: Pitch Deck 2/12, Brand DNA Analysis & Embodiment 3/19, Individual Concept Sketches 3/19, Individual Part CAD & Engineering Drawings 4/23, Presentation & Final Design Documentation during the final exam period (Section A Wed 5/5, Section C Thu 5/6). Team Charter keeps its current settings. Meeting Minutes has no Canvas due date (set by section with the Final Presentation after the sections merge) and is due during the final exam period per the Registrar's final exam matrix (decided Nov 17).

Flexibility Tokens module removed (Nov 18). Tokens are claimed in an assignment's comment box, or in the completion survey's first question for SolidWorks modules.

---

## Mastery path setup (after import)

**Dec 1, read from the v3 package** (`external_content/conditional_release.json`, carried over from the export). Marty is fine with the 50 and 80 cutoffs.

| Screener score | Releases now | Planned (below) |
|---|---|---|
| 80% and up | QS Your Track: CSWP, Pro Completion (CSWP), Pro-Adv Completion (CSWP) | matches |
| 50 to 80% | QS Your Track: CSWA Accelerated, **A2 Completion (CSWA)**, **Pro Completion (CSWP)** | A2 Completion (Accelerated) and Pro Completion (Accelerated) instead. Those two surveys exist in the package (M1 due 3/5 and M2 due 4/9) but no rule releases them, so Accelerated students get the CSWA and CSWP surveys with the other groups and dates |
| below 50% | QS Your Track: CSWA, A1 Completion (CSWA), A2 Completion (CSWA) | matches |

The export holds only the screener rule. **CSWA Attestation and CSWP Attestation have no Mastery Paths**, so Certificate Credit: First Module and Second Module are never released. **Fixed for v4** by `claude/patch_mastery.py` (Dec 1): the 50 to 80% band now releases the two Accelerated surveys, and each attestation releases both Certificate Credit surveys at 100%. Tested on the v3 folder.

| Trigger | Range | Releases |
|---|---|---|
| QS Screener | below 70% | QS Your Track: CSWA, A1 Completion (CSWA), A2 Completion (CSWA) |
| | 70 to 89% | QS Your Track: CSWA Accelerated, A2 Completion (Accelerated), Pro Completion (Accelerated) |
| | 90% and up | QS Your Track: CSWP, Pro Completion (CSWP), Pro-Adv Completion (CSWP) |
| CSWA Attestation | 100% | Certificate Credit: First Module, Certificate Credit: Second Module |
| CSWP Attestation | 100% | Certificate Credit: First Module, Certificate Credit: Second Module |

Every completion survey has two questions: the token question (No token / Token 1 / Token 2) and "I've completed every challenge in this module." Completion surveys are not anonymous. Course feedback moves to one anonymous ungraded midterm survey (the institute's external end-of-course evaluation covers the end of term).

## Decisions (resolved Nov 16)

1. Applying Materials and Measurement Practice stay in Phase 1. Marty will build these skills into the coilover tutorial as scaffolded steps, and the old pages may be retired after that.
2. Hand drawing naming: "HD Perspective Construction: …" lessons, "HD: …" assignments, "HD: … Solution" solution videos.
3. CSWP Prep gets a duplicate of the Splines and 3D Sketching page before 3D Sketching Practice. Some duplication is fine during the transition.
4. The Pro 3D Sketching Practice Solution stays unpublished until Marty creates it.
