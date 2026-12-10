# ME1670 Spring 2027 v4 Plan (Dec 2, 2026)

Decisions from Marty on Dec 2 that change the manifest. Wherever this file and the Build Manifest disagree, this file wins until the manifest is updated.

## Decisions

1. **HD Perspective Trainer** goes into Rapid Hand Drawing as a File module item (the HTML app itself), after HD Perspective Construction: Cubes. No wrapper page, no iframe, no GitHub Pages needed for v4.
2. **Coilover submission.** There is one graded survey (full credit on submission). Students upload the whole coilover assembly made with Pack and Go. It also has:
   - a few demographic questions on prior CAD experience
   - a short reflection on the Kember critical reflection model
   The goal is to build the habit of reflection. Files are checked for authenticity, and the survey reminds students that SolidWorks files carry ownership information (File > Properties > Summary records Author and Last Saved By, tied to the GT login). This replaces Coilover 1 to 4 checkpoints and Submit All Files Here.
3. **Screener cutoffs.** Keep the live 50 and 80. Update the manifest tables (they still say 70 and 89) and any student-facing text to match. Screener item selection is Marty's later work.
4. **Fun Builds.** The module absorbs the two CSWA make-up assignments: Sculptural Form, and Mechanical Design with animation. These become the module's capstones, after Marble Machine and Aim a Cannon. Completing Fun Builds replaces a CSWA exam segment: 3% for segment 1, 2% for segment 2. The grade structure for this is still open (see below).
5. **A1 Creative Build is removed** (all Creative Build placeholders in A1).
6. **Mastery Paths are built into every release** (`patch_mastery.py` plus any Assign To and "Allow in mastery paths" settings the package can carry). The post-import checklist shrinks to what can't be packaged.
7. **Click-through tutorials are hosted on GitHub Pages (Dec 9).** All new click-through tutorials are served from one place, so a fix is made once and every section sees it. Canvas pages are an iframe to the hosted player plus an "Open the tutorial in its own tab" link. Players publish from `me2110/me1670-tutorials` on a semester branch, not main, so a live lesson never changes mid-assignment by accident. Once a semester the full-course IMSCC is saved out with the players copied in, as the archive and fallback. Details in the click-through spec, Section 15. Dec 10: all eight players use numbered steps with sub-steps and a one-step build plan (a sub-step per stage); Rod End reworked to three revolves and rectangle-plus-62° flats; reshoot status in `src/clickthrough/reshoot_list.md`.

## Out of sync in the v3 import (Dec 1 sandbox)

The v3 baseline export came from a sandbox that predates Build Notes items 25 to 27, which lived only in the retired `build.py` pipeline:

- Buy a Mouse and The Dunning-Kruger Effect are still in Course Introduction.
- HD: Cylinders is due 2/19 (should be 2/5).
- The Proposal and Concept Sketches split (item 27) needs checking.
- The Quick Start prerequisites on the SolidWorks modules (item 26) need checking.

## Resolved Dec 2

- **The coilover survey is QS Completion** (QSC, 2%, 10 pts, graded, not anonymous, 1 attempt). It holds the Pack and Go upload, the prior CAD experience questions, and the Kember reflection, with the token question first. It sits before the screener, which stays the last QS item and is due 1/29. Removed: Coilover 1 to 4 placeholder pages and checkpoints, and Submit All Files Here.
- **Certification stays one 5% group with no partial credit.** Fun Builds Completion (a graded survey, 5 pts, released when the Fun Builds module is complete) replaces OPTIONAL CSWA Make-Up A and B. The group holds CSWA Attestation, CSWP Attestation and Fun Builds Completion, with drop lowest 2, so the best one counts. The two old make-up assignments become the Fun Builds capstones: Sculptural Form, and Mechanical Design with animation. Item 4 above ("3% and 2%") is superseded.

## Open

- Sandbox test: does a graded survey with a file upload question still award full points on submission and satisfy "must submit"?
- Marty's Dec 2 message was cut off at "we are going to be rewriting all of the assignments for the".

## Build hygiene (proposed)

- Move scripts, page sources, alt text and the manifest into one private Git repo. Big binaries (figures, packages) stay in Dropbox or Git LFS.
- Turn the manifest into data (CSV or YAML), and add a verify step that fails the build on any mismatch in name, module, published state, requirement, group or due date.
- The repo is the source of truth and Canvas is output only. Never edit the sandbox and re-export it as a new baseline. Freeze one baseline export and express every change as a patch step.
- Tag each package (v4, v5) with a changelog entry.
