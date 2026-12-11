# Click-through tutorial builds

Converts each new SolidWorks tutorial page (feature-box format, from the v4 baseline) into a click-through player with the skill `skills/me1670-click-through-tutorial`. The players are hosted on GitHub Pages from `me2110/me1670-tutorials`, branch `spring-2027` (v4 plan, decision 7). Step `s21_clickthrough_pages.py` points each Canvas page at its hosted player.

| File | Role |
|---|---|
| `site.json` | Canvas page, stable Pages path, player key and build for each tutorial |
| `fb_convert.py` | Feature-box page to steps: badge numbers become targets, notes by border color |
| `plates.py` | Crops windowed captures to the SolidWorks window by matching the logo |
| `vb_build.py`, `asm_build.py`, `ss_build.py`, `cyl_build.py`, `w_build.py re.json` | Per-tutorial builds. Review fixes from Marty's comments are at the end of each (Rod End: `re_fix.py`) |
| `*_match.py`, `*_match.json` | Matches each v4 figure to its raw capture |
| `vb_extra/mirror_figs.py` | V-Block mirror intro figures, on `src/a1_vblock/pages/vblock/stages.py` |
| `vb_extra/vb_f2_symdrag.svg` | Symmetric drag animation (V-Block Try it) |
| `fit_pasted.py` | Fits a full-screen pasted screenshot to the main frame |
| `publish_site.py` | Copies the built players into a checkout of the Pages repo and writes the landing page (cards from `site.json`: `series`, `name`, `blurb`, `thumb` crop of a player figure, plus `tools`). `--index-only <checkout>` rebuilds just the landing page and `thumbs/` |

Binaries are not here. Raw captures are in Dropbox (`QS Coilover/Rebuild/claude`, `A1/V-Block/screenshots`). The scripts were written in a work folder (`/home/claude/ct`) and still name it and the Dropbox upload paths; set those at the top of each script before a rebuild.

Rebuild one player: run its build, then
`python3 skills/me1670-click-through-tutorial/scripts/build_player.py --steps <dir>/steps.json --img <dir>/img --icons icons --out <out> --title "<title>" --key <key>` and `check_player.py <out>`.
Publish: `publish_site.py <work dir> <Pages checkout>`, commit on `spring-2027`, push.
Template-only fix (no step or plate change): `python3 skills/me1670-click-through-tutorial/scripts/retemplate.py <Pages checkout>/a1/*/ <Pages checkout>/qs-coilover/*/` swaps every published player onto the current template in place.

## One action per card (Dec 9)

Each card names one action, and the plate shows that action. A step that bundled several actions is split: the actions the plate does not show become text-only steps, and a standalone "Green check" points at the PropertyManager OK (`gcheck.py` finds it). The rewrites for each tutorial live in `<name>_fix1.py` (Rod End: `re_fix.py`), exec'd at the end of its build. `fixkit.py` holds the helpers. `bp.py <out>` rebuilds one player from `site.json`. `reshoot_list.md` lists the captures still needed.

## Capture maps (Dec 11)

`capture_maps/<Part>.md` lists every plate in a player, the steps that use it and its source file under Dropbox `ME1670 Spring 2027/`. Change a plate and its map row in the same commit. New build blocks read raws from `RAWD` (Dropbox), not from a work folder. Maps so far: Preload Nut.

## Landing page (Dec 11)

The site is served at `me1670.martinjacobson.com` (CNAME file in the Pages repo; the old `me2110.github.io/me1670-tutorials/` addresses redirect). Its index is one card per tutorial, grouped by series in `site.json` order, with a picture of the finished part cut from the player's own build plan figure and the step count read from the player, then the practice tools (Seven Basic Features, Stack-Up Lab, Perspective Trainer). Change a card in `site.json` and run `publish_site.py --index-only <Pages checkout>`.

The Stack-Up Lab and Perspective Trainer keep their source in their own repos (`me2110/ME1670-stackup-lab`, `me2110/ME1670-perspective-trainer`) and are served from copies in the Pages repo at `stackup-lab/` and `perspective-trainer/`. After a change to either tool, clone or pull it beside the Pages checkout and run `publish_site.py --index-only <Pages checkout>`, which copies its `index.html` in. Their old `me2110.github.io` and `me2110.martinjacobson.com` addresses forward to the copies.
