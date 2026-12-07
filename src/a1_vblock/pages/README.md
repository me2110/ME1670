# A1 V-Block series pages

Page builders for the V-Block series at the top of A1. Step `src/steps/s17_a1_vblock_series.py` puts them in the course.

| Folder | Canvas item | State |
|---|---|---|
| `vblock/` | A1 V-Block | built, locked Dec 6 |
| `yoke/` | A1 Yoke | built, locked Dec 6 |
| `thumbscrew/` | A1 Thumbscrew | draft body, unpublished, needs captures |
| `assembly/` | A1 V-Block Assembly | draft body, unpublished, needs captures |
| (quiz) | A1 V-Block Series: Modeling and Assembly | from `vblock/quiz.json`, `yoke/quiz.json`, and `VALUES` in s17 |
| `stackup/` | A1 Stack-Up: Yoke and V-Block | built |
| `configs/` | A1 Yoke Clearance Configurations | steps written, unpublished, needs captures |
| (quiz) | A1 V-Block Series: Final Check | `VALUES` in s17 |

## Rebuilding a page

Each of `vblock/` and `yoke/` runs in a working folder that also holds `images/` and `lib/` (Marty's pasted captures and the SW icon library). Those stay in Dropbox `A1/V-Block/`. The Greenshot captures are in `A1/V-Block/screenshots`.

```
python3 shots.py; python3 edit_figs.py   # V-Block only: edit_figs.py
python3 build.py                         # writes body.html, quiz.json, alt.txt
python3 wrap.py "<artifact title>" "<h1>" .   # standalone preview page
```

`stackup/`: `python3 figs.py; python3 figs2.py; python3 build.py`.

`kit.py` here is a shim for `src/tutorial_kit/kit.py`. Callout coordinates in `shots.py` are native 1920 x 1080 capture pixels.

After a rebuild, commit `body.html` and `quiz.json`, zip every PNG the bodies and quiz.json name into `a1_vblock_figures.zip` (folders `a1_vblock/vblock`, `a1_vblock/yoke`, `a1_vblock/stackup`) and put it in Dropbox `Canvas Build/build-figures/`. It is a zip because Windows Dropbox folds names that differ only in case.

## Quiz

The Modeling Checks moved off the pages into the quiz (Marty, Dec 6). In `build.py` the `QZ` list holds `('text', html)` and `('num', prompt, answer)` entries. s17 turns them into text items and Canvas numerical questions (answer plus or minus 0.1 g, 2 pt each). The answers stay out of the pages.

Answers so far: V-Block 20 × 20 side groove 1794.31 g; 90° V 15 deep with that groove 1935.50 g; Yoke at YokeThickness 100 1759.41 g, at 12 202.39 g. Thumbscrew, assembly and Clearance values: fill in `VALUES` in s17.
