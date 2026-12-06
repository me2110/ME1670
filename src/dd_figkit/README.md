# Dos and Don'ts figure kit (locked Nov 28, 2026; mouse markers and three new figures added Nov 28)

Everything used to make the figures and Canvas pages for **SolidWorks Part Modeling Dos and Don'ts** and **SolidWorks Assembly Dos and Don'ts**. Use it for any future avoid/preferred SolidWorks teaching figure. The files are stored in `claude/dd_figkit/` with their real names, so they run as-is once copied into one folder.

## Setup (fresh workspace)

1. Copy every file from `claude/dd_figkit/` into one working folder.
2. Run `sh setup_fonts.sh`. It installs `cadquery cairosvg pillow fonttools`, builds static Roboto (Regular, Bold, Italic, BoldItalic only) into `~/.fonts/roboto`, and installs `fonts.conf` as `~/fonts.conf`. If text renders semi-bold, the system variable Roboto is being picked up and fonts.conf isn't in effect.
3. Every script sets `FONTCONFIG_FILE=~/fonts.conf` itself.

## Build order (a full rebuild for Canvas)

```
python3 figs_a.py; python3 figs_b.py; python3 figs_c.py; python3 figs_d.py   # part figures (figs_d last)
python3 figs_asm.py                                                           # assembly figures
python3 dd_markers_run.py        # Hover, Drag, Double-click, Right-click on asm_hover_axes, asm_motion_test, asm_extract_zip -> out/
python3 figs_e.py                # pm_draw_wonky, pm_drag_blue, pm_rollback_bar
python3 figs_spline.py           # pm_spline_define, pm_spline_handles (no markers)
python3 figs_vars.py             # pm_global_link (no markers)
python3 figs_regions.py          # pm_one_region (no markers)
python3 figs_e_markers.py        # Drag arrows on pm_drag_blue and pm_rollback_bar -> out/
```

Then fill each page folder's `images/`: copy every `pm_*.png` / `asm_*.png`, then copy `out/*.png` over them (the marked versions win). The Part page also needs `nut_overlap_regions.png` from the Preload Nut page. Run `make_pm_page.py` and `make_asm_page.py` in their page folders, then package with `claude/build_imscc.py`. The marker scripts never touch the unmarked originals, so they can be rerun safely.

The Part page still has one placeholder, `INSERT Parametric CAD Process Flowchart.png`, for the flowchart image that lives in Canvas. Add that image to `images/` and swap the insert for `img()` before a new-course import, or it shows as a yellow box.

## Files

| File | What it is |
|---|---|
| `me1670_figlib.py` | The drawing-figure library from `claude/ME1670_figure_style_guide.md`, extended: `start(h, div=False)` for single-panel figures, `poly(..., op=)`, `hdim_s()` for short dimensions. |
| `sklib.py` | SolidWorks sketch look on top of figlib: blue under-defined and black fully-defined lines (`sl`, `spoly`, `scirc`), construction lines (`cline`), sketch origin (`origin`), relation tiles (`rel`: H, V, EQ, PERP, PAR, COIN, MID, SYM, CONC, TAN, COL, FIX), status pill (`status`), global-variable tag (`gtag`), FeatureManager tree mock (`tree`, icons part, asm, sketch, boss, cut, fillet, mirror, pattern, move, hole, plane, origin, folder, mate, matefolder; flags err and warn). |
| `render.py` | 3D renderer (copy of `claude/sw_tutorial_render.py` plus `setview()`, `fit()` and `bbox2d()`). Lambert-shaded cadquery solids, HLR edges, translucent ghosts for cut tools (red) and additions (green). |
| `figs_a.py`, `figs_b.py` | First-round 2D part figures. Some functions are superseded by `figs_d.py` (noted at the top of each file). Run figs_d last. |
| `figs_c.py` | Rocket and elbow 3D figures (Step one, don't panic; strip the part down). |
| `figs_d.py` | Current part-page figures, mixing 2D sketch panels and 3D solids on one canvas through `FigL`. Also holds `hatch2()`, `box()`, `mm()`, `pill()`, `show()`. |
| `figs_e.py` | Nov 28 part figures: draw wonky on purpose, drag the blue line, rollback bar. Also `angdim()` for angle dimensions and a small rollback-bar tree. |
| `figs_spline.py` | Dec 2: fully defining a spline (traced points vs. two points on existing geometry, tangent at both ends). Also the active-handle figure (every point located, every dragged handle given an angle and a length). Both on item 6, Keep sketches stupid simple. Also `bez()`, `through()` and `handle()` for spline drawing. |
| `figs_vars.py` | Dec 6: Variables and Configurations section. `pm_global_link`, a value typed to match a global variable vs. one linked with =, the name in quotes and the Σ on the dimension. Also used under step 1.7 of the A1 Yoke tutorial. |
| `figs_regions.py` | Dec 6: `pm_one_region`, avoid, acceptable and preferred for item 8, One enclosed region per sketch: regions picked by number from an overlapping square and circle, one trimmed outline with the overlap as construction, and the shapes split into separate features. Also used in the A1 V-Block tutorial at the trim step. |
| `figs_asm.py` | All assembly-page figures (imports figs_d). |
| `tut_markers.py` | Mouse action markers (green drag arrows, orange view arrows, purple action pills). Rules in `claude/ME1670_Mouse_Action_Markers.md`. Use `R=40` on these 2x figures. |
| `dd_markers_run.py`, `figs_e_markers.py` | Marker passes. Coordinates are 2x PNG pixels (SVG units times 2). Output goes to `out/`. |
| `sheet.py` | `python3 sheet.py out.png name1 name2 ...` stacks PNGs into a half-size contact sheet for review. |
| `make_pm_page.py`, `make_asm_page.py` | Page builders. Run in a folder holding `images/`. Each writes `index.html` (artifact preview), `canvas_body.html` (Canvas-safe body) and `alt_text.md`. Alt text lives in the `ALT` dict at the top. Part items are numbered automatically in order. |
| `fonts.conf`, `setup_fonts.sh` | Font setup above. |

Packaging for Canvas uses `claude/build_imscc.py` and the rules in `claude/ME1670_Canvas_IMSCC_Workflow.md`.

## Running single figures

```
python3 figs_d.py                      # all part figures in figs_d
python3 figs_d.py fig_overshoot_boss   # one figure
python3 figs_asm.py fig_asm_chain
python3 sheet.py review.png pm_overshoot_boss asm_chain
```

Each figure saves `name.svg` and `name.png` (2x) in the working folder.

## Figure conventions (from Marty's reviews, Nov 22 to 28)

**Layout and look**
- Avoid/preferred figures use figlib's `header()`: 1340 wide, divider at 660, red X AVOID left, green check PREFERRED right, two-line captions. Captions talk about what happens to the model or the next person, not rules.
- When both choices are valid (for example locating holes from edges vs. from each other), use neutral "Option A / Option B" headers with no red.
- Single-idea or sequence figures use `start(h, div=False)` with `title()` and numbered columns (flex test, motion test, Pack and Go, drag the blue line).
- 2D sketches: blue means under defined, black means fully defined. Show the status pill when definition is the point.
- 3D: `show()` for solids. Cut tools are red ghosts (opacity about 0.25 to 0.3), additions are green ghosts. Draw parts that touch or overlap as **one compound** (`cq.Compound.makeCompound`) so hidden surfaces occlude correctly. Drawing them one after another puts the last part on top.
- Parts affected by a failure are tinted red (for example the bolt, washer and nut lost with a broken mate).
- Origins: blue for the assembly, orange for a part, purple for a second part. Show both when the figure is about placement.
- Temporary axes are blue dash-dot lines.
- Gaps and clearances too small to see are exaggerated, with the grey italic note "Gaps drawn much larger than scale."
- Any drag, hover, right-click or double-click in a figure gets a mouse action marker (`tut_markers.py`).

**Geometry checks before delivering**
- No accidental interference. For example, hinge knuckles sit side by side on the pin, never overlapping.
- When a figure is about a sketch overlapping or merging with a solid, show the sketch in the isometric view (fade the solids to about 45% opacity and draw the sketch on its plane).
- Show each part's own planes as separate entities, even when they're mated to lie in the same place. Don't draw a plane that isn't part of the point.
- Use real course numbers: the SLS rules (0.3 mm for moving parts, 0.1 mm for press fits), module 2 spur gears, M-series hardware.

**Review loop**
- Render, look at every PNG (contact sheet), fix collisions, then deliver. Expect two or three passes.
- Labels never sit on top of geometry or other text. Use `bg="white"` behind labels that cross lines.
- No en or em dashes in any student-facing text. Use "−" (minus sign) only for negative numbers.

## Content decisions locked into the pages

- Part page (27 items since Nov 28): keep default feature names (use descriptions with Show Feature Descriptions); feature mirrors over sketch mirrors; only Smart Dimensions; one region per sketch; draw wonky on purpose (item 5); overshoot bosses and cuts; edit the original feature, never patch it (no Move Face); the crank "impossible to assemble" example lives on the assembly page.
- Assembly page (19 tips): base part held by plane mates, no Fix; mate to planes first, then temporary axes (robust to common changes, not to remaking the feature); plane-mated chain with a 30° jog; Width mates for centered clearances, with the clearance vs. tolerance pro tip; gears mated by pitch diameter; Pattern Driven Component Pattern and Copy with Mates; in-context references move with the assembly (keep referenced parts fully defined, add a moving copy); Pack and Go then zip, extract zips before opening, virtual parts as the alternative. Smart Fasteners and Toolbox are not covered.
