# Changelog

## v3 baseline (Dec 2, 2026)

The repo starts here. Every Project doc is imported as it stood on Dec 2. `src/` mirrors the Project's `claude/` folder.

The v3 package (Dec 1) was built from these scripts: `patch_export`, `patch_mates`, `patch_layout`, `patch_icons` and `patch_asm`.

`patch_mastery.py` and `ME1670_v4_Plan.md` are included, but they are not in any package yet.

Known drift in v3 is listed in `ME1670_v4_Plan.md`. Build Notes items 25 to 27 were never carried into the patch pipeline.

## v4 (in progress)

- Part Modeling Dos and Don'ts: new figures on fully defining a spline: `pm_spline_define` under Keep sketches stupid simple, followed by `pm_spline_handles` (every point located, every dragged handle given a direction and a magnitude). Script `dd_figkit/figs_spline.py`, added to the page by `patch_export.py`. Both PNGs are made at build time into the `dd/` input folder, like the other new Dos and Don'ts figures.
