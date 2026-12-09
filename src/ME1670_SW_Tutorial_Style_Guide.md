# ME1670 SolidWorks Tutorial Style Guide (locked Nov 21, 2026; capture-session rules Nov 21 night; **feature-box layout locked Nov 29, 2026** for all tutorials, existing and future; **tool icons from the icon library, Nov 29; relation and mate icons Nov 30; icons required on every tutorial, Dec 1; blown-up detail insets for small targets, Dec 1; click-through player is the default delivery, Dec 9**)

**Dec 9, 2026: every SolidWorks tutorial is now delivered as a click-through player.** The rules are in `skills/me1670-click-through-tutorial/references/spec.md` at the repo root, with the player template and build scripts in the same skill folder. The player supersedes Section 3 (Page layout) and the static figure rules in Section 7 (crops, baked badges and insets) for new tutorials: plates are full uncropped SolidWorks windows, marks are drawn live, and a magnifier replaces the blown-up insets. Everything else in this guide (voice, scaffolding, icons, notes, stage diagrams, drawing crops, capture setup, part records) still applies and is merged into the spec. The feature-box pages already in Canvas stay as they are until each part is rebuilt as a player.

The standard for every Quick Start coilover tutorial and later SolidWorks lessons, parts and assemblies. Section 3 (Page layout) was replaced on Nov 29 after Marty reviewed the layout mockup ("So much better") and asked to lock it in and rebuild every tutorial to match. The mouse action markers in `claude/ME1670_Mouse_Action_Markers.md` are part of Section 7. Icons from the icon library are required on every tutorial (Section 7, Icons). When this guide and an older note disagree, this guide wins, except that the click-through spec wins over this guide.

## 1. Purpose and voice

Students mostly want to get the part done. The teaching is in following the parametric process (Parametric CAD Flowchart) and seeing the feature options, so the page is a visual map of the build with as little text as possible.

- **Use correct engineering terms.** Flats, flange, neck, bore, fillet, retaining ring groove. The stage diagrams show what each term means, so the text doesn't explain them.
- **One imperative line per step.** Add one sentence of why only for design intent (for example, a chamfer made coincident with the silhouette so it follows a diameter change, or a clearance cut drawn oversize so it survives geometry changes).
- **Be explicit.** Most students are in SolidWorks for the first time (lesson 3 or 4).
- **Show the tool, don't just name it.** Every tool, mate type and control named in the steps carries its library icon (Section 7, Icons), so students can match the text to the screen.
- **"Another way" notes** go in one short table at the end of the page, never inside the steps.
- No en or em dashes. Few colons and semicolons.

## 2. Series order and fading scaffolding

The coilover tutorials are one sequence, and support fades as students progress. Each page teaches a tool in full only the first time it appears in the series.

| Order | Part | Level | What the page does |
|---|---|---|---|
| 1 | Piston Rod | 1, full support | Every click explicit, including opening SolidWorks, New Part, units, save, window tour. Concept explainer figures (planes and origin, sketch states, extrude, mouse navigation, standard views, chamfer pick). |
| 2 | Preload Nut | 2, guided (first guided page) | Full numbered clicks for the first appearance of Convert Entities, edge fillet, Extruded Cut with Through All, sketch on a model face, center rectangle, Circular Pattern and the Thread tool. Repeated tools get one PropertyManager picture. Opens with the full refresher card. Pro tips: status bar, D, W, Ctrl+B. |
| 3 | Cylinder | 2, guided, lighter | Tools from the Rod and Nut get one picture or a line of text. Full clicks only for draft, face fillet, the wonky multi-entity sketch, Mirror Entities, Concentric, Offset start cut, Mirror feature and Through All - Both. Short refresher (key table only). Pro tips: S, Esc, Enter. |
| 4 | Spring Seat | built | Level not yet set. |
| 5 | Rod End | 3, terse | Short instructions, few extras. |
| 6 | Assembly | guided, one part at a time | Parts inserted one by one and colored as they come in. Mates on faces, planes and axes, never edges. Reuses figures from the Assembly Dos and Don'ts page where they explain a step. |

Rules that follow from this:
- **Keep a running list of tools already taught** in each part's page plan. Check it before deciding click detail.
- **Refresher card.** The first guided page (Preload Nut) carries the full card: the Rod's mouse navigation figure, a key strip, and the sketch color reminder. Later level 2 pages use only a key table plus one line pointing back to the Nut.
- **Light touch for taught tools.** At most one picture of the PropertyManager, or a text step with the tool icon.
- **Icons never fade.** Scaffolding fades, icons don't. A level 3 line still gets the tool icon.
- **"Try it" nudges** (level 2 and up). One per feature at most, always ending with how to get back on the path.
- **Level 3 pages** drop help boxes for tools already taught and keep mass and measurement checks.

## 3. Page layout (locked Nov 29, 2026; superseded for new tutorials by the click-through player, Dec 9)

Canvas strips most CSS, so everything is tables and inline styles. Headings are h2. Every image gets alt text. The shared helpers are in `claude/sw_tutorial_layout.py` (`Box`, `band`, `badge`, `pill`, `make_badges`, `picture_from_stage`, `slice_phase`, `convert`).

### Page order
1. One short intro paragraph about the part only. No "how to read this page" paragraph.
2. The full drawing. Level 2 pages add the Quick Refresher here.
3. **The Build** (h2): the whole build as Boolean steps, all in one place at the top. On phase pages this is every phase figure stacked in order (Marty, Nov 28: splitting them through the page added cognitive load). On single-figure pages it is the stage overview. Don't repeat these figures further down.
4. **Set Up the Part** as a box (below), steps numbered 1, 2, 3.
5. **Phase bands** between groups of features: a slim light band (#e8edf3, 6 px navy left border) with the phase name and its feature numbers ("Eye · Features 6 to 9"), then the phase's one-line intro as plain text. No figure.
6. **Feature boxes**, one per feature (below).
7. **Final Check** as a box, then the **Another Way** table.

### Feature box
One bordered table (1 px #c9d2dc) per feature. Everything for that feature lives inside it.
- **Header bar.** Navy #003057, white text. A small line on top (#c9d6e6, 12 px): "Phase · Feature n of N". Then the title at 22 px bold, "6. Cut the Flats", and a pill after it: green "+ Add", red "− Cut", gray "± Fillet" (fillets that add and remove), gray "Looks only" (Thread) or gray "Mate" (assembly steps). No tool icons in the bar.
- **Result / Drawing pair** on #f5f7fa. RESULT: the picture-only crop of that feature's stage diagram (no number or title, those are in the bar), shown at half its 2x size. DRAWING: the drawing crop with the governing dimensions highlighted. Side by side; a drawing crop wider than 600 px goes on its own row under the Result. Small gray caps captions, RESULT and DRAWING.
- **Feature line** under the pair: tool icon (mate icon on assembly pages), the feature type in bold, one sentence of why.
- **Step rows.** Left column 44 px with the step label in navy bold ("6.1", "6.2"; plain "1", "2" in Set Up and Final Check). Right column: the screenshot on top at native width, then the instructions under it, one short paragraph per click. Every action is a row, including text-only steps (tool icon in place of a screenshot). Never put the picture beside the text and never switch between layouts by image width.
- **Every action in the text.** Each click a student makes is written out, including inserting each part (Insert Components, Browse, pick the file, Open, click to place), opening a tab, expanding the tree, turning filters on and off, and saving. Never assume a part is already in the assembly or a setting is already on (Dec 1).
- **Matching badges.** When the screenshot has numbered callouts, each instruction starts with the same red badge (`badge_N.png`, 44 px PNG shown at 22 px, made by `make_badges`). The page builder checks the PNG for badge red before adding them. The icon goes after the badge, right before the tool name.
- **Notes attach to their step.** Pro tip, Try it, hint, help and mass or measurement checks sit indented under the step they belong to, as a narrow strip with the colored left border (Section 8). Never full-width between boxes.

### Stage pictures for the Result panel
Picture-only crops come from the existing stage art with `picture_from_stage` (stacked rows: drop the left 24.5 %; grid panels: drop the top 20 %; then trim) or `slice_phase` for a stacked phase figure. The +/− sign is read from the label colors. Save as `<prefix>_pic_N.png`. For new parts, export the picture-only image straight from the stage script as well as the labeled row.

### Converting an existing page
`claude/build_all.py` rebuilds a page from the live Canvas Course Export (the `.imscc` Marty exports): it reads `wiki_content/<page>.html` and the images in `web_resources/QS Coilover/<Folder>/`, runs `convert()`, and writes two bodies: `body.html` (relative, for the review artifact) and `canvas_body.html`, where every image already in Canvas keeps its file id (from `data-api-endpoint`) and only new files stay `images/...`. Changed images get a `_v2` name.

## 4. Stage diagrams (Python vector)

The build as Boolean steps, from first sketch to finished solid.

### Stacked explainer (Rod style)
Stacked full-width rows: big step number, green "+" or red "−", bold feature term, one or two gray lines, picture on the right, a zoomed inset circle where a small feature needs it, and a final "Done" row with a material pill and the final mass. More than five steps: group into named phases (Cylinder: Body, Shape the End, Eye, Threaded End; Preload Nut: Body, Slots and Thread), one stacked figure per phase, all shown together under The Build. A phase may use its own view when the work moves to the other end of the part. Check the Done row's mass against the part's final Mass Properties (the Cylinder's first Done row said 1013 g; fixed to 949 g on Nov 29).

### Look
- **Solid.** Light gray Lambert shading. Visible edges in ink #1a1a1a at 1.3 px, outline at 2.0 px.
- **Cuts.** Translucent red tool body (opacity 0.28) with red edges.
- **Sketch panel.** Profile in blue at 3 px, construction dashed light blue, axis as a centerline.
- **Labels.** Bold step number, red "−" or green "+", bold title with the correct term, one-line gray subtitle.
- **Size.** Stacked rows 940 × 200 per row, PNG at 2x plus SVG. Grid panels 446 × 440 or 446 × 360.
- **Fonts.** Roboto Regular and Bold only, with `fonts.conf` rejecting the system variable Roboto.

### Rules from Marty's reviews (Nov 21)
- Never cut the solid open.
- Dashed half section (#1f5fbf, 2.2 px, dash 7 4, fill opacity 0.16) for inside shape, on the half-plane square to the viewer.
- The section shows the result of the step: red tool on the part before the cut, section after the cut.
- Fillets are a green arc (#03893d, 4.5 px) in the section, not a green solid.
- Turn one-sided features toward the viewer, about 30° short of straight on.

### Geometry source
Preferred: STEP exports from Marty's part at each rollback stage. Fallback: CadQuery from the drawing, checked against Mass Properties at each stage. Build fillets on parts of revolution into the revolved profile analytically. Scripts: `claude/sw_tutorial_render.py`, `claude/cylinder_render.py`, `claude/cylinder_model.py`, `claude/cylinder_fig_stages.py`, `claude/springseat_*`, `claude/rodend_*`, `claude/sw_tutorial_fonts.conf`.

## 5. Drawing crops

From Marty's tutorial drawing PNG (no title block). Crop the view that defines the feature and highlight its governing dimensions with yellow marker (#f1c40f, multiply blend). Scale the drawing to 2200 wide and find dimension boxes with tesseract (`--psm 11 tsv`), then check every crop by eye. Rerun when the drawing changes. Examples: `claude/springseat_dwg_crops.py`, `claude/cylinder_dwg_crops.py`.

## 6. Capture setup

- **Marty's parts.** He premakes and backs up each part. Rebuild in a `<Part>-Tutorial.SLDPRT` copy following his tree exactly; never overwrite his file. If a feature is redone, rename it back to match his tree.
- **Editing an upstream sketch breaks downstream references.** Redrawing sketch entities gives new face and edge ids, so later features can lose theirs (Nov 22: Fillet5 lost an edge and the eye sketch lost its face after the flats sketch was redrawn). Fix What's Wrong right away, then recheck the final mass.
- **Feature names on the page** follow build order.
- **SolidWorks.** Window away from screen edges, Plain White background, triad off, Instant3D off, large tooltips off, MMGS. Zoom to Area for close-ups.
- **Show it the way students see it.** In assemblies, a newly inserted part sits beside the others, not on top of them, and the view is turned so both faces of a mate are visible (Dec 1).
- **Greenshot (the only capture tool).** F8 full screen, native 1920 × 1080 PNG into `Rebuild/claude`. Toasts off. 5 s between presses.
- **Never launch SolidWorks with computer use** (Marty, Nov 21). Marty opens SolidWorks and the part first. Request SOLIDWORKS 2025, Greenshot (with `systemKeyCombos`) and File Explorer (click-only, for the taskbar button). If the desktop shell is frontmost, click the SolidWorks taskbar button; never `computer_open_application`. Keep each step in one batch. Re-request grants after a long pause.
- **Stale tooltips.** Hover an empty part of the panel, park the mouse in the top right of the graphics area, wait 2 s, zoom-check before F8. `claude/sw_tutorial_detip.py` removes one in post.
- **Construction geometry.** Reference lines in a sketch (like the Cylinder's line from the dome top) are set For construction in the capture and in the step text.
- **Never use computer-use screenshots on the page.** PNG only, native pixels, never resampled.
- **Prep before capture.** The page builder can draw "screenshot pending" placeholders and write the capture list.

## 7. Figures and callouts

Engine: `claude/rod_shots2.py` (native crops with supersampled callouts and the mouse action markers). Per-part definitions in a run file like `claude/cylinder_run.py`.

- **Crop tight** to the action. Several regions in one figure with `shot(name, src, panels, items)`; stack thin status strips under the graphics crop.
- **1:1 pixel scale, always.** The page sets `width` to the PNG's native width and lets `max-width: 100%` shrink it.
- **Callouts antialiased** (drawn at 4x, LANCZOS down). Badge radius 1.6 % of figure width, clamped 11 to 26 px. Red #b3261e, white outline, white Roboto Bold number.
- **Anchors** chosen so a badge never covers its target or another badge. On a small target (a toolbar button, the green check, a context toolbar icon) push the badge clear of it with a short red leader line, or use a blown-up detail inset (below).
- **Mouse action markers** for anything but a plain left click (drag, slide, double-click, right-click, Ctrl or Shift click, hover, view rotate): see `claude/ME1670_Mouse_Action_Markers.md`.
- **Content rules.** Click by click the first time a tool appears; heads-up tree arrow gets its own callout; each Smart Dimension gets select and placement clicks, placed outside the part; purple value pills (#6A3D9A) for values to type; real Modify box capture; Under Defined once early, Fully Defined at the end of every sketch; Draw wonky hint at the first multi-entity sketch; the page follows Marty's part.
- **Figures from the Dos and Don'ts pages (Dec 1).** When a step applies a Dos and Don'ts rule (origin on the assembly origin, plane mates, temporary axes, degrees of freedom, redundant mates, Flip Mate Alignment), put that page's figure in the note under the step, at 900 px, with the same alt text. Rebuild it from `claude/dd_figkit` so it matches.

### Blown-up detail insets (Dec 1)

Students often follow tutorials on small laptop screens, where a 20 px icon or a thin highlighted face shrinks to a few pixels. Marty liked the blown-up detail view and asked to lock it in.

- **When.** Use an inset whenever the thing to click is small in the crop: a pop-up or context toolbar icon (appearance target, Hide), a thin highlighted face or rim, a small tree arrow, or any spot where a ring and badge would cover the target.
- **How it looks.** A thin red rectangle outlines the area in the main figure. A red leader line runs from the rectangle's edge to the inset. The inset is the same native capture cropped around the target and enlarged 2.5 to 3 times, with a white then red border, placed over empty graphics area so it hides nothing the student needs. The red ring and numbered badge go in the inset, with the badge pushed clear of the ring on a short leader. The main figure gets no second ring.
- **Source pixels.** Always crop the inset from the native capture, never from the downscaled figure.
- **Alt text** says a zoomed inset shows the target and names what is circled.
- **Engine.** `kit.shot` item `('z', n, tx, ty, ring_r, half_w, half_h, out_x, out_y, mag, dx, dy)` with native target coordinates, in the Assembly builder (`claude/asm_page_bundle.py`). Rings also take a far-badge option `('c', n, cx, cy, r, dx, dy, far)` that sets the badge off on a leader line.
- **Check.** Look at every badge at the size a laptop shows it. If a badge sits on the button or face it points to, move it or switch to an inset.

### Icons (required on every tutorial)

Every SolidWorks tutorial, part or assembly, uses icons from the SolidWorks icon library wherever a tool, mate type, relation or control is named in the text. Students match the icon to the button on screen, so a missing icon is a defect, not a style choice.

- **Source: the library only.** `claude/SW_Icon_Library_Index.md` lists every icon. Toolbar icons come from `SWX2016-Symbolwörterbuch.xlsx` (805 icons, `swi_<toolbar>__<tool>.png`). Relation icons (`swi_relations__<name>.png`) were cut from Marty's relations chart. Mate icons (`swi_mates__<name>.png`) were cut from Marty's light-theme Mate PropertyManager screenshots by `claude/sw_icons_mates.py`. The library zip is `Layout_Rebuild/ME1670_SW_Icon_Library.zip`, the mate icons are also in `Rebuild/claude/mate_icons/`, and in Canvas they all live in Files folder **SW Icons**. Never ship icons cut from capture screenshots (dark theme, pressed buttons) or redrawn by hand. If an icon is missing from the library, flag it and add it to the library first.
- **Size and placement.** Native size (20 px), `vertical-align: middle; margin-right: 4px`, right before the name it belongs to, after any step badge. Once per tool per paragraph or list item. alt="" when the name follows the icon; the tool name as alt when the icon stands alone. Never in headings, the navy bar, figures or alt text.
- **Tool icons.** Every tool name with a library icon: step text, feature lines, notes, Another Way. Includes file commands (New, Save), Insert Components, Mate, Move Component, Section View, Zoom to Area, Edit Appearance and so on.
- **Controls named in steps.** The green check (`swi_standard__ok.png`) on every "green check" line, the selection filters named in a step (`swi_selection_filter__filter_faces.png`, `..._filter_sketch_segments.png`, `..._clear_all_filters.png`), Temporary Axes (`swi_view__view_temporary_axes.png`) and Hide (`swi_assembly__hide_show_components.png`).
- **Mate icons (Nov 30).** On assembly pages, the mate type in each mate step ("Concentric.", "Tangent.", "Screw."), in the feature line under the Result, and in the Final Check mate count. Aligned and Anti-Aligned where the step picks an alignment. Mate icons and relation icons never share a sentence: a sentence about mates gets mates.
- **Relation icons (Nov 30).** The 14 sketch relations (Horizontal, Vertical, Coincident, Midpoint, Perpendicular, Parallel, Tangent, Equal, Collinear, Concentric, Coradial, Fixed, Intersection, Symmetric) go anywhere in the course where the word means the SolidWorks relation: an exact bold name ("add **Concentric**"), "the coincident icon", a sentence about relations or relationships (lowercase lists included, with tangency, parallelism and symmetry), or a capitalized name mid-sentence on a SolidWorks page. Never in sentences about mates or on assembly pages by capitalization (mates are not sketch relations), and never on hand-drawing pages by capitalization ("vertical lines" in perspective is geometry, not a relation).
- **Skip an icon that misleads.** If the library icon would read as something else on the page, leave it out. Example: Delete is a red X, which reads as "avoid" next to the red Avoid marks, so step text that says delete gets no icon.
- **How to place them.** Pages converted from Canvas: add new names to `claude/sw_icon_map.py` (SAFE for specific names matched anywhere, BOLD for short words matched only in bold or after a menu arrow, MATES and RELATIONS for those sets) and let `claude/patch_icons.py` place them, then read `icon_report.txt`. New pages built from a script: write `{{<library name without swi_ and .png>}}` tokens in the step text (for example `{{mates__screw}}Screw.`) and replace them in one pass before writing `body.html`, failing the build if a token is left or a file is missing. The QS Coilover Assembly builder (`claude/asm_page_bundle.py`) does this.

## 8. Notes (inside feature boxes)

All notes are a strip under their step: 5 px left border, light background, 6 × 12 px padding.
- **Mass check** (#03893d on #eef7f1). Material and units, using the material name in Marty's tree. A Mass Properties crop can sit under the text.
- **Measurement check** (same green). Status bar or Measure crop.
- **"In case it didn't work"** (#DDBD1D on #FDF6D8). What must be selected, the E/X/V filter keys and how to turn filters back off, the relations it offers, known wrong masses, and interface settings that hide things (Simplified Interface hides the Appearances tab).
- **Hint** (#b3261e on #FBEAE8). A short idea that changes how students work, such as "Draw wonky" or "For looks only".
- **Pro tip** (#1f5fbf on #E8F0FB). One shortcut, two lines at most, introduced once in the series: status bar (Nut), D (Nut), W (Nut), S (Cylinder), Esc (Cylinder), Ctrl+B (Nut), Enter (Cylinder), optional Ctrl+8.
- **Try it** uses the Pro tip blue with the label "Try it".

## 9. Deliverables per part

- Published review artifact (`body.html` with relative images).
- Canvas: for a page already in Canvas, `canvas_body.html` plus a zip of only the new or `_v2` images, one folder per Canvas folder. Marty uploads them, sends that folder's `/api/v1/folders/<id>/files?per_page=100` JSON, and `claude/canvas_swap.py` links the new files and checks that every link resolves. Marty pastes the result into the page's HTML editor. Never re-import a page that is already in Canvas (`claude/ME1670_Canvas_IMSCC_Workflow.md`). New pages go in by IMSCC. Icons point to the **SW Icons** folder, not the page's own folder.
- Canvas address: **gatech.instructure.com** (canvas.gatech.edu is the Digital Learning news site). Course 593354.
- Project docs: page HTML, alt text, spec, page plan, capture list, scripts.
- **Final check.** Render the page and look at every box, zoom into one badge, no figure scaled up, no stale tooltips, no `images/` links or scripts left in the Canvas HTML, no en or em dashes, Done-row mass matches the final mass. No badge covers its own target, and every small target has a blown-up inset. Every click is in the text, with no skipped insert, tab, tree or filter step. Icons: every tool, mate, relation and control named in the steps has its library icon, none in headings or the navy bar, none cut from captures, and read `icon_report.txt` for wrong matches.

## 10. Part records

**Upper spring seat:** 107.55 g in 6061 Alloy (volume 39833.86 mm³). Checks 186.93 g after the hole, 8.5 mm undercut, 115.26 g after R10; a wrong R6 edge gives 100.01 g. Canvas folder QS Coilover/SpringSeat (id 7303861). Review page (Nov 29 layout) https://claude.ai/artifact/KXEiJHquyPkEtuQ4ZnnMWf.

**Rod end:** 59.90 g in 6061 Alloy (volume 22184.36 mm³). Grooves 5.25 to 6.55 mm off center around a 10.5 mm joint. Canvas folder QS Coilover/RodEnd. Review page (Nov 29 layout) https://claude.ai/artifact/86Qew1h4zHbiTPHd8aqYqH. Last part in the series (level 3).

**Piston rod:** Ø15 × 208, two 1 × 45° chamfers, AISI 4130 normalized at 870C, 36711.60 mm³, 288.19 g. Canvas folder QS Coilover/Rod (id 7303923). Three marker figures (`rod_s06_material_menu`, `rod_f3_03_rotate`, `rod_f3_04_second_edge`) were not yet in Canvas on Nov 28 and go up as `_v2`. Review page (Nov 29 layout) https://claude.ai/artifact/QvbN69xepQZ65jTZ365PHT. Click-through player (Dec 9, the reference build): https://claude.ai/artifact/Ktu7an1cVYiYfuAYmmL3Ke, steps in `skills/me1670-click-through-tutorial/examples/piston_rod_steps.py`.

**Preload nut:** 72.20 g in 6061 Alloy (26741.56 mm³, Z 6.02). Checks 76.18 g after Chamfer1, 72.31 g after the pattern, 76.61 g after R6. Thread modeled as Metric Tap M48x3 (looks only; drawing M54×3 - 6H). Canvas folder QS Coilover/Preload Nut. Review page (Nov 29 layout) https://claude.ai/artifact/RKV3wv5gaFC6e5uZYZBE9S.

**Cylinder:** 948.75 g in 6061 Alloy (351390.61 mm³, Z 74.99). Checks 1173.59 g after Boss-Extrude3, 1156.35 g after Fillet2, 1092.84 g after the grooves, 10.5 groove gap by status bar. Grooves From Offset 6.55, Blind 1.3 back toward the middle, then Mirror about Right Plane. Thread Metric Die M48x3.0 (looks only; drawing M54×3 - 6g). Capture part `Rebuild/claude/Cylinder-Tutorial.SLDPRT`. Canvas folder QS Coilover/Cylinder (id 7304487). `cyl_phase_thread_v2.png` carries the corrected Done mass. Review page https://claude.ai/artifact/1CtkeyWh9nipJ5rnVxxTqr.

**Assembly:** 6 parts, 2454.7 g. Eleven mates: 4 Concentric, 3 Coincident, 1 Screw (3 mm per revolution, outer faces of nut and Cylinder), 1 Distance (150, sets overall length across spring configurations), 2 Tangent. Spring Seat Concentric picks the seat's round outer rim and the Rod. Capture assembly `Rebuild/QS Coilover Assembly-Tutorial.SLDASM`. Builder and scripts `claude/asm_page_bundle.py`, alt text `claude/QS_Coilover_Assembly_alt.txt`. Review page https://claude.ai/artifact/HfVCUf9Yt2aJF5B1miQurj.
