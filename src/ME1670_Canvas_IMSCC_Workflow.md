# ME1670 Canvas IMSCC Workflow (locked Nov 23, 2026; assignments, quizzes and modules allowed Nov 23; pages import confirmed with v2; Spring 2027 full build steps added Nov 29; icon step approved Nov 29; Introduction to Mates step added Dec 1; QS Coilover Assembly step and v3 build Dec 1)

How new course pages get into Canvas. Script: `claude/build_imscc.py`.

## Spring 2027 full course build (Nov 29)

Marty is doing a full Canvas upload of the Spring 2027 course from one package built off his course export. Build it in this order, on one unzipped export folder, and import the last output:

1. `claude/patch_export.py <export dir> <tmp.imscc>`: mouse-marker figures, Dos and Don'ts items, coilover alt and step text, drag figure in the help boxes, Visualize page. Inputs next to it: `marked/`, `dd/`, `viz/`.
1b. `claude/mates_intro/patch_mates.py <same export dir> <out.imscc> [--no-zip]` (Dec 1): adds the Introduction to Mates page (unpublished), its 15 `mates_` figures (Files folder **Intro to Mates**) and manifest entries, puts the page in the module right before SolidWorks Assembly Dos and Don'ts (found by title in `module_meta.xml`, positions renumbered), and adds a "New to mates?" line at the top of the Assembly page. Links between the two pages are `$WIKI_REFERENCE$` links. Inputs next to it: `mates_intro/canvas_body.html` and `mates_intro/images/` (PNGs are in the Dropbox build folder `Canvas Build/sw-intro-mates/images/`, written there Dec 1). It stops with an error if the Assembly page or its module item is missing, and refuses to run twice. Must run before step 3 so the icon step covers the new page.
2. `claude/patch_layout.py <same export dir> <out.imscc>`: the five QS Coilover tutorials into the feature-box layout (`claude/ME1670_SW_Tutorial_Style_Guide.md` Section 3), Result pictures and badges into each QS Coilover folder, the corrected Cylinder Done mass (`cyl_phase_thread.png`), and the draw wonky figure under the Cylinder hint. Inputs next to it: `sw_tutorial_layout.py`, Roboto Bold in `~/.fonts/roboto`, and `layout/cyl_phase_thread.png` (copy in Dropbox `QS Coilover/Layout_Rebuild/`). It refuses to run twice on the same folder.
3. `claude/patch_icons.py <same export dir> <out.imscc> [page.html ...] [--no-zip]`: SolidWorks toolbar icons from the icon library (`claude/SW_Icon_Library_Index.md`) next to every tool name. Default pages: the QS Coilover pages, both Dos and Don'ts pages, Good Sketch Habits, Engineering Drawing Best Practices, and any page that already shows an `icon_*.png`. Swaps the old 26 px icon crops for library icons by alt text, adds icons to step text, feature lines, notes and Another Way tables (once per tool per paragraph, never in headings, the navy bar or alt text), copies the used icons into Files folder **SW Icons**, adds them to the manifest, checks links, and writes `icon_report.txt` beside the output listing every swap and insertion. `--no-zip` patches the folder and skips the package, for when more steps follow. Inputs next to it: `sw_icon_map.py` and `swicons/`, both in **ME1670_SW_Icon_Library.zip in Dropbox `QS Coilover/Layout_Rebuild/`**. Use the project's `patch_icons.py` and `sw_icon_map.py` (newer than the zip: they have the relation and mate passes), and add the light-theme mate icons from `QS Coilover/Rebuild/claude/mate_icons/swi_mates__*.png` to `swicons/`. It refuses to run twice on the same folder. Read the report before importing.
   - **Trial on a copy of v2 (Nov 29), approved by Marty for the next build:** 11 pages, 104 old icons swapped, 120 added, 37 icon files, 0 unresolved links. Every insertion checked in a render; false matches fixed in the map (Axis of Revolution, Mate Alignment, Isometric View).
   - **Introduction to Mates page (Dec 1):** the mate and relation passes run on every wiki page, so the new page gets mate icons too. `ASSEMBLY_PAGE` in `sw_icon_map.py` now also matches `mates`, so capitalized mate names there get mate icons, never relation icons (the first v3 run put 3 relation icons on that page; fixed).
4. `claude/qs_assembly/patch_asm.py <same export dir> <out.imscc>` (Dec 1): adds QS Coilover: Assembly (unpublished) right after QS Coilover: Rod End, its `qsasm_` images (Files folder **QS Coilover/Assembly**) and any library icons not already in **SW Icons**. **Runs last**, after step 3, because the page already carries its icons. Input next to it: the build folder `Canvas Build/qs-coilover-assembly/`. Notes in `claude/qs_assembly/README.md`.

5. `claude/patch_mastery.py <same export dir> <out.imscc> [--no-zip]` (Dec 1, for v4): fixes the Mastery Paths rules in `external_content/conditional_release.json`, which the export carries (only the QS Screener rule was there). The screener's 50 to 80% band releases A2 Completion (Accelerated) and Pro Completion (Accelerated) instead of the CSWA and CSWP versions, and CSWA Attestation and CSWP Attestation each get a rule: 100% releases Certificate Credit: First Module and Second Module. Finds everything by title. Any order, so it can run on v3 as is. Tested on the v3 folder. After import, check that the released surveys show Mastery Paths in Assign To (the export brings pages in that way, but quizzes and surveys came through with no override).

Any later change to a coilover page goes into these scripts (or a new step after them), so a rebuild of the package always carries it.

| Date | File | Contents |
|---|---|---|
| Nov 28, 2026 | ME1670_Spring2027_build.imscc | Export + patch_export.py |
| Nov 29, 2026 | ME1670_Spring2027_build_v2.imscc | + patch_layout.py (62 new files, 0 unresolved links). In Dropbox QS Coilover. |
| Dec 1, 2026 | ME1670_Spring2027_build_v3.imscc | v2 + patch_mates.py (16 new files) + patch_icons.py (81 old icons swapped, 121 added on 11 pages, relation and mate icons on 14 more pages, 65 icon files) + patch_asm.py (90 new files). 0 unresolved links in the whole package, manifest and module_meta parse. 374 MB, in Dropbox `ME1670 Spring 2027/` with `icon_report_v3.txt`. Not imported yet. |

## When to use IMSCC

- **New content only (first upload) into an existing course.** Pages, assignments, quizzes and whole new modules. The import brings in the items with their images already linked, so there's no folder listing and no image ID swap.
- **Never for updates to an existing course.** Re-importing a page creates a duplicate page and duplicate files (Marty confirmed Nov 23). The full Spring 2027 build above is the exception, because it goes into a fresh course.

## Updating a page that's already in Canvas

- **Text changes:** start from the live page HTML in Canvas (so existing image links stay), edit it, and Marty pastes it into the HTML editor.
- **Changed images:** give each a new name (e.g. `asm_chain_v2.png`), upload it to the page's Files folder, and swap only those links in the HTML before pasting (`claude/canvas_swap.py`).
- Pages with `$WIKI_REFERENCE$` links (Introduction to Mates, the Assembly Dos and Don'ts pointer to it, and QS Coilover: Assembly's link to Assembly Dos and Don'ts) only work through an import. For a hand paste, replace them with the live page links first.
- Canvas address: gatech.instructure.com.

## Package rules

- Canvas Course Export layout, not plain Common Cartridge. A plain cartridge of HTML imports as Files, not Pages.
- Contents for a pages-only package:
  - `wiki_content/<slug>.html` for each page, with `workflow_state` set to **unpublished** and `editing_roles` teachers.
  - `web_resources/<Folder>/images/*.png` for the images. Page image links use `$IMS-CC-FILEBASE$/<Folder>/images/<name>.png` (spaces as %20).
  - `course_settings/canvas_export.txt`, a marker file only, which **must also be listed in the manifest** as a resource of type `associatedcontent/imscc_xmlv1p1/learning-application-resource` with `href="course_settings/canvas_export.txt"`. Without that entry, Canvas imports the pages as HTML files.
  - `imsmanifest.xml` listing those resources, with an empty organization (so no modules are created).
- **May include (Marty, Nov 23):** assignments, quizzes and new modules (`module_meta.xml`). Everything comes in unpublished. Test a new item type in a sandbox course first.
- **Never include** `course_settings.xml`, the syllabus, grading schemes, late policies, or Mastery Paths rules in a package for an existing course.
- **Assignment groups:** don't ship one. Flag which group each new assignment belongs in.
- **Modules:** a package only adds new modules.
- Image names must be unique across all pages in one package (use prefixes like `pm_`, `asm_`, `mates_`, `qsasm_`; library icons use `swi_`).
- Before delivering, check: the manifest parses, every `$IMS-CC-FILEBASE$` link resolves to a file in the package, and there are no en or em dashes.

## Import steps (for Marty)

1. Settings, Import Course Content.
2. Content type: **Canvas Course Export Package** (not Common Cartridge 1.x).
3. **Select specific content** for a partial package; check the expected types appear. If only Files shows up, cancel.
4. Check the images show, move assignments into their groups, then publish.
5. The first time a package includes a new item type, test it in a sandbox course first.

## Packages made

| Date | File | Contents | Files folder |
|---|---|---|---|
| Nov 23, 2026 | ME1670_DosDonts_pages.imscc (v1) | Failed: pages came in as files (marker not in manifest). Cleaned up. | |
| Nov 23, 2026 | ME1670_DosDonts_pages_v2.imscc | SolidWorks Part Modeling Dos and Don'ts, SolidWorks Assembly Dos and Don'ts (44 images). **Imported cleanly.** | ME1670 Dos and Donts/images |
| Nov 29, 2026 | ME1670_Spring2027_build_v2.imscc | Full Spring 2027 course build (see top). | all |
| Dec 1, 2026 | ME1670_Spring2027_build_v3.imscc | Full Spring 2027 course build: v2 + Introduction to Mates + library icons + QS Coilover: Assembly. | all |
