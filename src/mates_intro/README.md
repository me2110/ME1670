# Introduction to Mates page (master copy and build notes)

Page for module 1 Course Introduction, placed right before SolidWorks Assembly Dos and Don'ts. Owner chat: the "Introduction to Mates" chat in this project. Image prefix `mates_` (15 figures). Status: in build step `patch_mates.py`, not yet in a package.

Master files in this folder: `canvas_body.html` (Canvas body without the h1, since the page title is the heading), `alt_text.md`, `mates_make_page.py` (builds both), figure scripts `mates_kit.py`, `mates_card.py`, `cards_a.py`, `cards_b.py`, `figs_c.py`, and `patch_mates.py`. The renderer is `dd_figkit/render.py`. PNGs live in the Dropbox build folder `Canvas Build/sw-intro-mates/images/`, because PNGs cannot be stored in the project.

## Build
1. Put `mates_intro/canvas_body.html` and `mates_intro/images/` next to `patch_mates.py`.
2. Run `python3 patch_mates.py <export dir> <out.imscc> --no-zip` on the same unzipped export folder, after `patch_export.py` and before `patch_icons.py`.
3. It adds the page (unpublished) and 15 images under Files folder Intro to Mates, lists them in the manifest, inserts the module item right before SolidWorks Assembly Dos and Don'ts (finds it by title in `module_meta.xml`) and renumbers that module, and adds a "New to mates?" line at the top of the Assembly page. It stops with an error if the Assembly page or its module item is not found.
4. `patch_icons.py` then adds mate and relation icons to the page like any wiki page. Read `icon_report.txt` for it.

Tested on a mock export only. Run it on the real export and read the printed counts (16 new files, 0 unresolved links).

## Links
The page links to the Assembly page twice and the Assembly page links back, all as `$WIKI_REFERENCE$/pages/<slug>` links, which Canvas fixes on import. These links do not work when the HTML is pasted into an existing course by hand.

## Open
DOF counts not yet checked in SolidWorks (Width least sure). Mechanical mates (Gear, Slot, Hinge and so on) are not covered.
