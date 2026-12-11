# Changelog

## v3 baseline (Dec 2, 2026)

The repo starts here. Every Project doc is imported as it stood on Dec 2. `src/` mirrors the Project's `claude/` folder.

The v3 package (Dec 1) was built from these scripts: `patch_export`, `patch_mates`, `patch_layout`, `patch_icons` and `patch_asm`.

`patch_mastery.py` and `ME1670_v4_Plan.md` are included, but they are not in any package yet.

Known drift in v3 is listed in `ME1670_v4_Plan.md`. Build Notes items 25 to 27 were never carried into the patch pipeline.

## v4 (in progress)

- Part Modeling Dos and Don'ts: new figures on fully defining a spline: `pm_spline_define` under Keep sketches stupid simple, followed by `pm_spline_handles` (every point located, every dragged handle given a direction and a magnitude). Script `dd_figkit/figs_spline.py`, added to the page by `patch_export.py`. Both PNGs are made at build time into the `dd/` input folder, like the other new Dos and Don'ts figures.

## v4 (in progress)

- Part Modeling Dos and Don'ts: new section 6, Variables and Configurations, with item 28, Link every use of a global variable: a warning that a dimension typed to match a variable never updates, and the `pm_global_link` figure (=, the name in quotes, Σ on the dimension). Script `dd_figkit/figs_vars.py`, added by step `s15_pm_global_variables.py`.
- A1 V-Block series at the top of A1 (step `s17_a1_vblock_series.py`): V-Block and Yoke pages (locked Dec 6), Thumbscrew and V-Block Assembly pages as unpublished drafts, A1 V-Block Series: Modeling and Assembly quiz (the Modeling Checks moved off the pages; reuses the Multi-Body Modeling (V-Block) quiz), the Stack-Up page, Yoke Clearance Configurations (unpublished draft) and A1 V-Block Series: Final Check (reuses Measurement Practice). The Multi-Body Modeling and Measurement Practice solution pages are deleted. Page builders in `src/a1_vblock/pages/`, figures in `a1_vblock_figures.zip`. New `q_numeric` in `cclib.py`.
- Engineering Drawing Best Practices: new Hole Patterns item after Hole Callouts (ASME Y14.5). Rectangular patterns use one centerline per row and column crossing on the hole centers, located once and then hole to hole. Bolt circles use a centerline circle with radial centerlines, one diameter and EQSP. SolidWorks Linear and Circular Center Mark settings. Figures `rectangular_hole_pattern` and `bolt_circle_pattern` from `drawing_bp/figs_hole_patterns.py`, added by step `s18_drawing_hole_patterns.py`.
- Part Modeling Dos and Don'ts, One enclosed region per sketch: new avoid, acceptable and preferred figure `pm_one_region` (picked regions, one trimmed outline, separate features) under the seven-combos figure, so the item shows that picking regions from overlapping shapes is wrong, not just possible. Script `dd_figkit/figs_regions.py`, added by step `s16_pm_one_region.py`.
- Baseline moved to the live v3 export (`_v3live`), snapshot in `baseline/`.
- Text snapshots and inventories (`snapshot.py`, `inventory.py`).
- `steps/s01_pm_splines.py`: two spline figures on Part Dos and Don'ts. This was moved out of the frozen `patch_export.py`, where another chat first added it.
- `steps/s02` to `s06`, plus `s90`, `build.sh` and `verify.py`. The full list is in each step's docstring.
- **v4 built Dec 2** (`Canvas Exports/ME1670_Spring2027_build_v4.imscc`, 374 MB). Verify passed: every XML file parses, every link and file resolves, every image has alt text, and no new dashes. The inventory is in `builds/v4_inventory.csv`.
- s90 found that the completion surveys and certificate claims had no Mastery Paths override, so every student would have seen, and been zeroed on, other tracks' surveys. That is fixed in the build.

## v4 (in progress), Dec 7

- `steps/s19_qs_assembly_v4.py`: QS Coilover: Assembly gets Step 12, Pack and Go (save, File > Pack and Go, check Total 7, Save as zip file, check the zip, upload it in QS Completion), with red warnings that an assembly file holds only links to its parts and that a zip made in File Explorer leaves parts behind. Step headers read "of 12". The step 2 hint becomes "When applying mates, select faces, planes or axes, never edges" with the avoid/preferred figure `asm_edge_face` in place of the a04_edge screenshot. Step 6.3 is reshot (a05_axes2) with zoomed insets on the Cylinder and nut axes. The page's Assembly Dos and Don'ts link, empty in v3, now resolves. Page master: `qs_assembly/canvas_body.html` from `asm_page_bundle.py`. Test build Dec 7: verify passed.
- `steps/s20_asm_dd_faces.py`: SolidWorks Assembly Dos and Don'ts gets item 6, Select faces, planes or axes, never edges, with the `asm_edge_face` figure (`dd_figkit/figs_edge.py`). Items 6 to 19 become 7 to 20. Test build Dec 7: verify passed.

## v4 (in progress), Dec 9

- `steps/s21_clickthrough_pages.py`: the new SolidWorks tutorials become click-through players hosted on GitHub Pages (me2110/me1670-tutorials, branch spring-2027): A1 V-Block, QS Coilover 1: Piston Rod, QS Coilover 3: Cylinder Body, QS Coilover: Spring Seat, Rod End and Assembly. Each page keeps its title and module item, and its body becomes an iframe to the hosted player plus an "Open the tutorial in its own tab" link. One click per step on full-window screenshots, a magnifier on small targets, and notes (hints, Dos and Don'ts figures, checks) as cards. Preload Nut keeps its v4 page until its captures are redone. Player sources in `clickthrough/`, player template and spec in `skills/me1670-click-through-tutorial`. Hosting is v4 plan decision 7.
- `rectangular_hole_pattern.png` and `bolt_circle_pattern.png` (s18) were missing from `build-figures/`. Both were regenerated from `drawing_bp/figs_hole_patterns.py` and added on Dec 7.

## v7 (next build), Dec 11

- `steps/s23_qs_spring_page.py` (merged in PR #39): **QS Coilover: Spring** joins the Quick Start after the Rod End and before the Assembly, with a view requirement. The page is an iframe to the hosted player at `qs-coilover/spring/` (37 steps, 153 sub-steps, rebuilt from Marty's Dec 11 captures) plus an "Open the tutorial in its own tab" link. `s21` skips it because its site.json entry carries `canvas: s23`.
- Click-through players: the "Now open SolidWorks and follow along" note is dropped from every tutorial (spec and `build_player.py`). The hosted players lose it as each one is rebuilt and pushed to `me2110/me1670-tutorials` `spring-2027`; Canvas shows whatever is live there, so no package step is needed.
- Test build Dec 11 from main at 575ddde against `mj151-sandbox-20261118-export_v3live.imscc` with `Canvas Build/build-figures/`: verify passed (172 XML files, 267 documents, 910 images), 397 MB. Quick Start order: Piston Rod, Preload Nut, Cylinder Body, Spring Seat, Rod End, Spring, Assembly, QS Completion. Not imported.
- Still open for the semester archive: spec Section 15 says the full-course package copies the current players into `web_resources/`. No step does that yet, so the package depends on the Pages site.

## v5 (Dec 4, 2026)

Package: `Canvas Exports/ME1670_Spring2027_build_v5.imscc` (394 MB, sha256 f63626487ca59c68...), built from main at cba798f against `mj151-sandbox-20261118-export_v3live.imscc`. Figure dir: `Canvas Build/build-figures/` (13 PNGs: the two spline figures, taken unchanged from the v4 package, and the 11 Individual Project figures). Verify passed. Not yet imported.

- `steps/s07_individual_project.py`, extended after the first entry below: Function Tree as its own report section, Critical Dimensions and Fits with Pass or Fail for the print, required part color coding, eleven figures (CadQuery isometrics included), Concept Sketches example (student work used with permission, images in Dropbox only), and on Design Tool: Functions Tree the color-coded tree, a poor tree and a common joints and degrees of freedom figure.

- `steps/s07_individual_project.py`: Individual Project revised to scaffold students up to the report annotation workflow and the drawing comment register. Six milestones, one page pattern, rubrics generated from `individual_project/spec.py`: 1 Proposal 2.5, 2 Concept Sketches 2.5 (split out, 2/19), 3 CAD and Embodiment 10, 4a Engineering Drawings (Peer Review) 2 (draft 3/19, named review in section 3/23), 4b Engineering Drawing Package (Final) 3 (assembly sheet, exploded view with balloons and BOM, change note), 5 Report 10. Start Here replaces the introduction page, Writing Standards replaces the glossary, Engineering Drawing Best Practices gains the five fundamentals and the full checklist. Syllabus rows updated. Test build Dec 4 against the v3live baseline: verify passed.
- `steps/s10_schedule_dates.py`: HD: Booleans & Complex Forms moves from 3/5 to 2/12 so students practice Boolean construction before Concept Sketches (2/19). The Class Schedule's Friday due cells now match Canvas, with the Canvas assignment titles: Cubes and Cylinders 2/5 with the Proposal, Booleans 2/12, Concept Sketches 2/19, the 4a draft 3/19, the 4a peer review Tue 3/23 and 4b Final 3/26, and the team part CAD and drawings 4/23. The Quick Start pacing section comes off the page (the Your Track pages keep their own). Lectures, labs and the Gantt chart are unchanged; the Gantt gets rebuilt later. The syllabus grade table's hand drawing dates are corrected. Grade Breakdown is deleted, since the syllabus grade table covers it. Test build Dec 4: verify passed.
- `steps/s11_pro_adv.py`: Pro-Adv: CSWP Advanced Prep is built on the MySolidWorks CSWPA prep courses. It requires four sample exam sets (Drawing Tools, Sheet Metal, Weldments, Surfacing), each with a short page and a 0 pt quiz for the final files and one reflection question. Mold Tools and CSWE move to an optional Going Further page. The CSWP Your Track pacing follows the new order (3/19 to 4/9). Individual Project 4a links the CSWPA-Drawing Tools course next to A2 Drawing Tools. Test build Dec 4: verify passed.
- `steps/s12_hd_ortho_iso.py`: HD: Orthographic & Isometric is two drawings (house isometric, bracket orthographic) instead of four underlay and overlay pages. The rubric is one proficiency criterion per drawing, 1.5 pts each, covering construction, layout and line weights. New bracket template PDF (in Dropbox `Canvas Build/build-figures/`, copied in by the step). The assignment links the Perspective Trainer's Cutting edges mode, and the lesson page drops its two "Trace the overlay" steps. Test build Dec 4: verify passed.
- `steps/s13_hd_trainer_links.py`: the ME1670 Perspective Trainer is referenced across Rapid Hand Drawing at the step each mode helps with. Cubes lesson and assignment: Build a figure and Proportion drill. Cylinders lesson and assignment: Ellipse drill. Booleans lesson (cutting edges step) and the Booleans part of HD: Booleans & Complex Forms: Cutting edges. The module item for the trainer now opens the hosted app in a new tab instead of the uploaded copy, which stays in Files. Test build Dec 4: verify passed.
- `steps/s14_a1_remove_unwatched.py`: seven A1 video pages that students don't watch are deleted (Applying Materials, Using Measure & Mass Properties; Sketching Essentials: Using Smart Dimensions; Good Sketch Habits; Sketch Ninja Techniques; Using Extrude Boss/Extrude Cut; Using Modifiers: Fillet, Chamfer, Shell, and Offset; Quick Tip: Convert Entities and Offset), with their View requirements. Links to them in the A1 Extruded Solids and Revolved Solids descriptions and the Fully Defining Patterns feedback keep their text and lose the link. Test build Dec 4: verify passed.
