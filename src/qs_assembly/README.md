# QS Coilover: Assembly (locked Dec 1, 2026)

Page for module 2 Quick Start, placed right after QS Coilover: Rod End. Unpublished on import. Image prefix `qsasm_` (74 page images plus 19 library icons). Status: in build folder, build step written, not yet in a package.

## Master copy
- Builder and figure scripts: `claude/asm_page_bundle.py` (layout.py, kit.py, shots.py, build.py, compose2.py, ddk/figs_asm.py, ddk/hover_mark.py, make_build.py). Captures in `QS Coilover/Rebuild/claude` (Greenshot 1920 x 1080), plus Marty's two step 5 screenshots (Dec 1).
- Build folder: Dropbox `ME1670 Spring 2027/Canvas Build/qs-coilover-assembly/` with `canvas_body.html` (relative `images/` links), `images/` (96 files), `alt_text.md` and `patch_asm.py`. Written by `make_build.py` after `build.py`.
- Alt text: `claude/QS_Coilover_Assembly_alt.txt`. Review page: https://claude.ai/artifact/HfVCUf9Yt2aJF5B1miQurj.
- Follows `claude/ME1670_SW_Tutorial_Style_Guide.md`, including library icons and blown-up detail insets.

## Build step
Run **last**, after `patch_icons.py`, on the same unzipped export folder:

    python3 patch_asm.py <export dir> <out.imscc>

with `qs-coilover-assembly/` (the build folder) next to the script. It must run after `patch_icons.py` because the page already carries its icons, and the icon step would add a second set.

What it does:
1. Copies the `qsasm_` images to Files folder **QS Coilover/Assembly** and the `swi_` icons to **SW Icons** (an icon already there is reused), and lists new files in the manifest.
2. Writes the page `qs-coilover-assembly` (unpublished) with FILEBASE links, and turns the Dos and Don'ts link into a `$WIKI_REFERENCE$` link to SolidWorks Assembly Dos and Don'ts (found by title).
3. Adds the module item right after the QS Coilover Rod End item and renumbers that module.
4. Checks links, alt text, dashes and leftover relative links, then zips. Refuses to run twice.

Tested on a mock export (95 new files, 0 unresolved links, positions renumbered). On the real export, read the printed counts. It stops if the Rod End item or the Dos and Don'ts page is missing.

## Open
- Item mapping in module 2 is still Marty's call (manifest Nov 28 note on items 10 to 20). The script places the page after Rod End. Move it in Canvas if needed.
- The QS module requires sequential order, so set the page's requirement (view) after import if it should gate the screener.
- Optional: a "New to mates?" pointer to Introduction to Mates at the top of the page.
