# Working in this repo

- This repo is the master copy for the ME1670 Spring 2027 Canvas build. Commit every change here. Project docs on claude.ai are a read-only reference from Dec 2, 2026 on.
- Read `src/ME1670_v4_Plan.md` first. It overrides the Build Manifest where they differ.
- Every course change must reach the package through a patch step in `src/`, run in the order the README gives. Never change a retired script (`build.py`, `post_build.py`) and assume it reaches the package.
- Keep binaries out (see `.gitignore`). Figures, the icon library, exports and packages live in Dropbox `ME1670 Spring 2027/`.
- Never commit student work, names or feedback.
- Student-facing text: no en or em dashes, Roboto figures, course style guides in `src/`.
- Commit messages say what changed in the course, not just the file.
