# ME1670 Spring 2027 Canvas Build

The master copy of every script, page source, alt text file and planning doc for the ME1670 Canvas course build. The Canvas course is output. This repo is the source of truth.

## Layout

| Folder | Contents |
|---|---|
| `src/` | Patch steps, page builders, figure scripts, page HTML, alt text, style guides and plans. Mirrors the Project's `claude/` folder exactly, so the relative paths inside the scripts still work. |
| `src/dd_figkit/` | Dos and Don'ts figure kit (see its README) |
| `src/tutorial_kit/` | Callout kit for tutorial screenshots: markers, entered-text pills, zoomed insets (see its README) |
| `src/mates_intro/` | Introduction to Mates page and its build step |
| `src/clickthrough/` | Click-through tutorial builds (converter, per-tutorial builds, Pages site map and publish script). Step s21 points the tutorial pages at the hosted players |
| `src/qs_assembly/` | QS Coilover: Assembly page master (`canvas_body.html`, built by `asm_page_bundle.py`). v3 step `patch_asm.py` is frozen. v4 changes go in through step s19 |
| `src/individual_project/` | Individual Project pages, assignments and rubrics (step s07) |
| `src/drawing_bp/` | Engineering Drawing Best Practices additions: page fragments, avoid/preferred figures on the style guide's `figlib.py` (step s18) |
| `src/drawings/` | drawkit and the process for tutorial drawings (ASME Y14.5, graded against the Comment Register) |
| `src/steps/s10_schedule_dates.py` | Class Schedule due cells, Booleans & Complex Forms due date, syllabus hand drawing dates, Grade Breakdown removal |
| `src/pro_adv/` | Pro-Adv pages built on the MySolidWorks CSWPA prep courses (step s11) |
| `grading/` | Drawing Comment Register and the report annotation workflow |
| `skills/` | Claude skills for course work, master copies. `me1670-click-through-tutorial` (click-through SolidWorks tutorial player: spec, template, build scripts, Piston Rod example) and `me1670-tutorial-drawing`. Zip a skill folder to install it |

Start with these docs in `src/`:

- `ME1670_v4_Plan.md` for the current decisions, which override the manifest
- `ME1670_Build_Manifest_DRAFT.md` for every module and item
- `ME1670_Canvas_IMSCC_Workflow.md` for the build order and package rules

## Not in the repo

These large or binary inputs stay in Dropbox under `ME1670 Spring 2027/`:

- figure PNGs and the `images/` folders
- the icon library (`swicons/`)
- course exports and built `.imscc` packages

Student work and student feedback never go in this repo.

## Build order (v4 on)

**Baseline:** `Canvas Exports/mj151-sandbox-20261118-export_v3live.imscc` in Dropbox. It's the live v3 course exported Dec 2, and its text snapshot is in `baseline/`.

The v1 to v3 steps (`patch_export`, `patch_mates`, `patch_layout`, `patch_icons`, `patch_asm`) are **frozen**. Their output is already in the baseline, so never edit them. Any new change to the course is a new numbered step in `src/steps/` (`s01_...`, `s02_...`). Steps run in number order on an unzipped copy of the baseline. `patch_mastery.py` runs after them.

**Build:** `sh src/build.sh <baseline .imscc> <figure dir> <out .imscc>`. The figure dir is `Canvas Build/build-figures/` in Dropbox. It holds every PNG a step needs (the two spline figures and the Individual Project figures). After regenerating a figure, copy it there.

When the baseline changes, because Marty edited Canvas and exported again:

1. Run `python3 src/snapshot.py <export dir> baseline` and commit, so the diff records his edits.
2. Drop any step whose change is now in the baseline.

## Rules

1. Every change to the course is a commit here. Edits made directly in Canvas are fine only if a fresh export follows, and that export becomes the new baseline (snapshot it, then commit).
2. One pipeline. A change that lives only in a retired script is a lost change.
3. Tag each package that gets built (`v3`, `v4`) and add a line to `CHANGELOG.md`.
4. No en or em dashes in student-facing text.
