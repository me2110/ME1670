# Working in this repo

- This repo is the master copy for the ME1670 Spring 2027 Canvas build. Commit every change here. Project docs on claude.ai are a read-only reference from Dec 2, 2026 on.
- Read `src/ME1670_v4_Plan.md` first. It overrides the Build Manifest where they differ.
- Every course change must reach the package through a new numbered step in `src/steps/` (see the README build order). The v1 to v3 scripts (`patch_export`, `patch_mates`, `patch_layout`, `patch_icons`, `patch_asm`, `build.py`) are frozen. Their output is already in the baseline, so an edit to them never reaches the package.
- Page builders and figure scripts (for example `dd_figkit/`) stay the master copy for their pages. After changing one, add or update the step that puts the result into the baseline.
- Engineering drawings for tutorials and quizzes follow `src/drawings/README.md` and are built on `src/drawings/drawkit.py`: geometry, dimensioning rules, a self-grade against the current Comment Register, then Marty's review.
- Keep binaries out (see `.gitignore`). Figures, the icon library, exports and packages live in Dropbox `ME1670 Spring 2027/`.
- Never commit student work, names or feedback.
- Student-facing text: no en or em dashes, Roboto figures, course style guides in `src/`.
- Commit messages say what changed in the course, not just the file.
- Hosted pages are on `https://me1670.martinjacobson.com/` (`site.json` base, Pages repo `me2110/me1670-tutorials`, branch `spring-2027`). The Stack-Up Lab and Perspective Trainer are edited directly in that repo at `stackup-lab/` and `perspective-trainer/`. Never link `me2110.github.io` for ME1670 pages.
