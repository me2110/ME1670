# ME1670 Click-Through Tutorial Spec (default for all SolidWorks tutorials, locked Dec 9, 2026)

Every SolidWorks tutorial is now delivered as a click-through player. A real SolidWorks screenshot fills a fixed stage. A white cursor glides to one target per step, and explainer figures come up in sequence. Students page through with Next or by clicking the picture, at their own pace. Reference build: the Piston Rod (87 steps).

This spec merges the content rules of `claude/ME1670_SW_Tutorial_Style_Guide.md` (voice, scaffolding, icons, markers, notes, capture, figures) with the player rules learned on the Piston Rod. The feature-box page layout (Style Guide Section 3) is superseded for new tutorials. The player's **All steps** view replaces it as the static version. Where this spec and an older note disagree, this spec wins.

## 1. Why it works

- **One action per step.** Students see exactly one click, key or look at a time, so a long tutorial never feels like a wall of pictures.
- **Stable context.** Every action step shows the whole SolidWorks window at the same size and position. Nothing zooms, pans or crops between steps, so students keep their bearings on any screen.
- **Small targets get a magnifier**, not a camera zoom. Students never rely on relative position to find a 30 px icon.
- **Pacing is on demand.** Next, Back, Replay, click the picture, or arrow keys. The player remembers where each student stopped.

## 2. Voice and text

- One short imperative line per step, saying exactly what to do: "Click **Part**." "Type **208**, then Tab."
- Add one sentence of why only for design intent.
- Use correct engineering terms (flats, flange, bore, chamfer). The figures show what they mean.
- Bold the thing to click or the value to type. The tool icon goes right before the tool name (Section 9).
- Be explicit. Every action a student makes is its own step, including opening a tab, expanding the tree, turning filters on and off, inserting each part and saving. Never assume a setting is already on.
- "Another way" notes go in one table at the end, never inside the steps.
- No en or em dashes. Few colons and semicolons. Sentence case.
- Badge numbers in the text match the badge on the figure (drawing callouts included).

## 3. Scaffolding

Series order and fading support follow Style Guide Section 2 (Rod full support, Nut and Cylinder guided, Rod End terse, Assembly guided). In the player that means:

- **Level 1:** every click is a step, with concept explainers where they first matter.
- **Level 2:** first appearances get full clicks. Repeated tools get one step on the PropertyManager plate, with the values in key pills.
- **Level 3:** short steps and fewer notes. Mass checks stay.
- **Icons never fade.**

## 4. Step order

1. **Build plan** (section "Build plan"). One step titled "The build plan", one stage per sub-step: one row of the stage overview figure and one line of text each, ending on Done (Marty, Dec 10). `src/clickthrough/plan_split.py` cuts the rows out of the stacked figure at its grey rules. The sub-steps carry no card text: each row already shows its number, add or cut sign, feature name and description, so the header shows only "The build plan" (Marty, Dec 10). The same holds for any figure that labels itself; the stage alt text still describes it in full. No note after it: the plan is its own step, ahead of Set up the part, so it needs no "this is not the instructions" warning (Marty, Dec 9).
2. **Read the drawing.** The full drawing as an explainer, then one look step per callout (notes, views, centerlines, break lines, each governing dimension, finish), numbered 1, 2, 3 on the drawing. Then the projection figure and the line types figure where the series first needs them. Keep the callouts together in this section.
3. **Set up the part.** No "Now open SolidWorks and follow along" note on the first step (removed from all tutorials, Marty, Dec 11). The builder drops it from older sources. New, Part, OK, window tour (look steps), units, save, material.
4. **Interface check** (first tutorial in a series). If the first tab says Basic Modeling Tools, turn Simplified Interface off: press **W**, type **simplified**, click **Simplified Interface**, confirm the full tabs are back.
5. **One section per feature**, named "Feature n of N: <title>".
   - It starts with the feature explainer: a RESULT picture and a DRAWING crop side by side, with a tag after the title. Green **+ Add**, red **− Cut**, gray **± Fillet**, gray **Looks only** (Thread) or gray **Mate**.
   - Concept explainers come where first needed (planes and origin, sketch states, extrude options, chamfer options).
   - Then the actions.
   - A mass or measurement check closes the feature as a look step with a check note.
6. **Move around the part** (first tutorial). Mouse and view explainers, then a "Try this / You should see" table step.
7. **Final check.** Mass Properties look steps, then the finished part explainers.
8. **Another way.** One table step: Feature, Option, Trade-off.

### Steps and sub-steps (Marty, Dec 10)

A numbered step is one logical action: start a sketch, add a dimension, apply a feature, set the material. Its clicks are numbered sub-steps under it. A tutorial lands near 25 to 40 steps, not 100 to 150.

- **Counting.** The card reads "Step 7 of 31: Sketch the 60 x 60 square" with the sub-step count (3/10) at its right. The red badges on the screenshot are the sub-step numbers of the current step, so badge 2 is always the second line of that step.
- **Moving.** Next, a click on the stage and the arrow keys go one sub-step. Shift+arrow goes to the start of the next or previous step. No autoplay.
- **Grouping.** `scripts/grouping.py` groups the sub-steps when the build runs. A step closes after a green check, Esc, Enter, OK, Close or Save, a relation pick or a measurement check. A new one opens at a feature or sketch tool, at a new section, and around picture steps (feature intros, drawings). A remark after the closing click stays with its step. A run of more than 7 splits where the screenshot changes.
- **Titles.** Every step gets a title written as an action ("Dimension the rectangle width 40", "Mirror about the Top Plane"), not a tool name. Titles live in a titles file passed with `--titles`: rows of [opening words of a sub-step, title, nth match]. A titled row also opens a step there. A row with "+" as its title keeps that sub-step with the step before it. Feature intro pages keep their own heading as the title.
- **All steps view.** A heading per step, its screenshots and its numbered sub-steps under it.

## 5. The stage and stable window

- **Every action step is a full SolidWorks window, uncropped.** One frame size for the whole tutorial. Full-screen Greenshot captures are cropped to 1920 × 1040 (taskbar removed). Region captures are aligned with `align_plates.py` and cropped to one frame.
- Never mix frame sizes in one tutorial. The builder warns with the step numbers. Recapture those steps at the main frame.
- **The camera is always fitted.** No zoom or pan per step. Explainer figures fit the same stage.
- **Stage height:** `max(200px, min((100vw − 14px) × 0.5417, 100vh − 190px))`, which fits a 1920 × 1040 frame. An explainer may set `aspect` (for example `'1880/1640'` for a tall build plan) to give it a taller stage.
- Screen plates are the raw captures with no baked marks. All marks are drawn live by the player.

## 6. Magnifier

When a target would be hard to read on the student's screen, an inset shows it enlarged next to the real spot. A red outline marks the target in the inset, and the cursor shows in it for clicks. A dashed red leader runs from the inset to the target.

- **When:** the target's longer side is under 48 px on screen, or its short side is under 9 px and its long side under 400 px of frame (thin menu rows). The rule is on screen pixels, so phones get it more often (Piston Rod: 20 steps at 1100 px wide, 52 at 390 px).
- **Size:** inset width min(300 px, 58 % of the stage), height 0.6 × width. Magnification up to 2.2 × native, so it never upsamples into blur.
- **Placement:** beside the target, on the side with more room. If that spot would cover a key pill, the step card or the target, it takes the free spot nearest the target, even over the FeatureManager or PropertyManager when nothing is happening there (Marty, Dec 10).
- **Never** on wheel steps or explainer look steps (`nocur`).
- Authors don't place insets. Draw an accurate target box and the player decides.

## 7. Step schema

Write steps with `scripts/tutkit.py`: `ex(...)`, `act(...)`, `panel(...)`. Coordinates are pixels of the step's image.

| Field | Used on | Meaning |
|---|---|---|
| `sec` | all | Section name, shown above the card and used to group All steps |
| `f` | ex, act | Image name in `img/` without `.png` |
| `kind` | all | `ex` explainer, `act` action on a screen plate, `html` table |
| `html` | all | Step text (HTML, icons inline) |
| `act` | act | `click`, `rclick`, `ctrl`, `type`, `wheel`, `look` |
| `t` | act | Target, `{'box': [x0, y0, x1, y1]}` or `{'ring': [cx, cy, r]}` |
| `n` | act | Badge number. Use for numbered sequences on one plate and for drawing callouts |
| `p` | act | Click point (default: target center) |
| `key` | type, rclick, ctrl, wheel | Purple pill text: "Type 208, Tab", "Right-click", "Ctrl+click", "Wheel drag" |
| `kp` | with key | Pill position. Place it clear of the cursor and the target. Default for wheel and drag steps: beside the arc, on its outer side, so the pill names the drag and not the click target |
| `arc` | wheel | `[x0, y0, x1, y1, bend]`, quadratic arc (control point = mid + normal × bend × length) |
| `nocur` | look | No cursor (drawing callouts) |
| `aspect` | ex | Stage aspect for a tall explainer, `'w/h'` |
| `info`, `hint`, `pro`, `tryit`, `tip`, `check` | any | Notes under the step text (Section 10) |
| `head`, `table` | html | Column heads and rows of a table step |

Consecutive steps on the same plate show earlier badges as gray ghosts, so a numbered sequence builds up.

## 8. Actions and markers

| Action | `act` | What the player draws |
|---|---|---|
| Left click | `click` | Cursor glides, press ripple, red badge |
| Look at something | `look` | Red outline box or ring plus badge. Cursor parks unless `nocur` |
| Right-click | `rclick` | Cursor, ripple, purple "Right-click" pill. Show the menu on the next plate |
| Move the cursor without clicking | `hover` | Cursor glides to the spot and stops, no ripple. Use it when the highlight on hover is the lesson (orange edge, midpoint decoration) and put the click on the next sub-step (Marty, Dec 10) |
| Ctrl or Shift click | `ctrl` | Purple "Ctrl+click" pill on the second and later picks. The first pick is a plain click |
| Type a value or key | `type` | Purple pill with the keys or value ("Type 15, Enter", "W, type simplified") |
| Rotate or pan the view | `wheel` | Orange arc (#ff8c1a) with a 150° head, "Wheel drag" pill, cursor follows the arc |
| Drag a sketch entity | `tip` with a drag demo | Animated `svg.dragdemo` inside `<details class="tipd" open><summary>Show me</summary>…</details>` (Rod Feature 1) |
| Adding picks to a list | `click` | Plain clicks, no marker |

- **Colors:** badge red #b3261e, view orange #ff8c1a, pill purple #6A3D9A, drag green #03893d.
- **Cursor:** white arrow with a black outline, 39 px.
- **Badge:** 24 px, red with a white border.
- **Explainer figures** keep their baked-in marks. Their markers follow `claude/ME1670_Mouse_Action_Markers.md`.

## 9. Icons (required)

- **Source:** library icons only (`claude/SW_Icon_Library_Index.md`, `swi_<toolbar>__<tool>.png`, relations `swi_relations__*`, mates `swi_mates__*`). Never cut from captures or redrawn. Missing icon: add it to the library first. The builder fails on a missing icon.
- **Placement:** in step text with `I('features__chamfer')`, right before the tool name, after any badge number. Native 20 px, `alt=""`. Use the tool name as alt only when the icon stands alone. Once per tool per step.
- **Coverage:**
  - Every tool and control named in a step: New, Save, OK (green check), Normal To, Zoom to Fit, standard views, Mass Properties, Edit Material and the filters.
  - Mate icons only in mate sentences. Relation icons only for sketch relations.
- **Skip an icon that misleads.** Delete's red X reads as "avoid".
- The player copies used icons into its own `img/` folder, so it stays self-contained.

## 10. Notes

Notes pop up as their own step, right after the step they belong to (Marty, Dec 9). The player turns each step's notes into a card that rises over the screenshot. The card takes only the room it needs, sits in the lower third by default and grows upward only when a figure needs more space, up to the full stage. Figures show in full, up to 950 px wide in the card (Marty, Dec 9, 25% up from 760), and shrink only to fit the stage height. The screenshot stays in place behind it, so the step text area never grows and nothing moves up and down. The step counter counts the note step. The All steps view keeps the notes inline under their step. Authors still attach notes to the step with the fields below. When a step has several notes they show in this order: info, Hint, Pro tip, Try it, the check, then In case it didn't work, so the fix always follows the check it answers. A note that opens with its own label in bold uses that label once on the card.

| Field | Label | Colors | Use |
|---|---|---|---|
| `info` | none | #1F6FD6 on #EAF2FC | Orientation: plan vs instructions, "Now open SolidWorks", what a dialog is for |
| `check` | none | #03893d on #eef7f1 | Mass or measurement check, with material and units |
| `tip` | In case it didn't work | #DDBD1D on #FDF6D8 | What must be selected, E/X/V filters, known wrong values, settings that hide things |
| `hint` | Hint | #b3261e on #FBEAE8 | A short idea that changes how students work ("Draw wonky") |
| `pro` | Pro tip | #1f5fbf on #E8F0FB | One shortcut, introduced once in the series (Style Guide Section 8 list) |
| `tryit` | Try it | #1f5fbf on #E8F0FB | Level 2 and up, at most one per feature, ending with how to get back on the path |

A Dos and Don'ts figure that explains a step goes in that step's note as `<img class="tipfig">` with its alt text.

A step that names a command ("Features tab > Extruded Boss/Base") is a click on that button, never a text-only step, even when the best plate has the PropertyManager already open or another tab showing (then click the tab). Show the click on the closest plate rather than skip it (Marty, Dec 10).

### Card proposal on the first draft (Marty, Dec 10)

Every first draft comes with a short card proposal for Marty, before the review artifact is published. Go through the steps and, for each idea the tutorial uses, check the existing figures:

- **SolidWorks Part Modeling Dos and Don'ts** (items 1 to 26, `src/SW_Part_Modeling_Dos_Donts_DRAFT.md`, figures in Canvas `ME1670 Dos and Donts/images/pm_*`).
- **SolidWorks Assembly Dos and Don'ts** (`src/SW_Assembly_Dos_Donts_DRAFT.md`, figures `asm_*`).
- **Mate cards** (`src/mates_intro`, one per mate, `mates_<name>.png`). Every mate gets its card on its first use in the series, as a Pro tip "New mate: <Name>" with the mate icon, on that mate's green check.
- **Engineering Drawing Best Practices** figures (`src/drawing_bp/figlib.py` and the Canvas page) for drawing tutorials, on the step where the student places that view, dimension or note.
- Concept figures already on the series pages (dd_figkit, the page bundles).

List each proposal as step, card, note type and one line on why, and say which items you left out and why (too early for this level, not used in the part). Add what Marty approves as a Pro tip or Hint with a Show the figure block (`<details class="tipd">`), using the alt text from the live Canvas page. Say which item it is ("This is item 17 in SolidWorks Part Modeling Dos and Don'ts"). Keep it to the ideas the step actually uses, and no more than one card per step. When an idea has no figure yet, say so in the proposal instead of drawing one.

## 11. Explainer figures

- **Build plan:** the stacked stage overview (Style Guide Section 4), Python vector, at 2x, one stage per row so it splits into sub-steps (Section 4). A plan that changes with the model is redrawn from its script (Rod End: `src/rodend_fig_plan.py`, one panel per stage).
- **Feature explainers:** a RESULT picture and a DRAWING crop with the governing dimensions highlighted (Style Guide Sections 4 and 5), composed side by side into one figure per feature at the series' shape (Yoke 2152 x 746). Cut the drawing from the drawkit PDF rendered at 600 dpi, not from a small PNG export, so callouts stay sharp (Yoke Feature 9, `feat9_hires.py`).
- **Concept figures:** planes and origin, sketch states (Under Defined blue, Fully Defined black, red = two dimensions conflict), extrude options, mouse navigation, standard views and chamfer options. Reuse from the earlier pages and the dd_figkit.
- **Drawing:** the full tutorial drawing PNG with no title block, 6.5 mm tutorial lettering (me1670-tutorial-drawing skill). Callout boxes are in its pixel coordinates.
- Roboto, the house colors, PNG at 2x. Alt text describes what is shown, in the figure's `FIGALT` entry.

## 12. Capture

All Style Guide Section 6 rules hold. These are added for the player:

- **Frame.** Capture the whole SolidWorks window every time, at one window size and position for the whole tutorial. Plain White background, triad off, Instant3D off, large tooltips off, MMGS. Greenshot F8 full screen (native 1920 × 1080, cropped to 1920 × 1040), or capture region at one fixed region and align with `align_plates.py`.
- **Content.**
  - Each plate shows the state just before the action: the menu open, the field active, the cursor on the target.
  - The model should fill the graphics area (Zoom to Area or Zoom to Fit before the shot).
  - Show the pick the student must make, not a finished result, unless the step is a look.
- **Storage.** Raw captures go to Dropbox `ME1670 Spring 2027/<Series>/Rebuild/claude`, named `YYYY-MM-DD HH_MM_SS-Greenshot.png`. Look there first. Every screenshot Marty takes lives somewhere under Dropbox `ME1670 Spring 2027` (his `C:\Users\Marty Jacobson\Dropbox\ME1670 Spring 2027\`). A screenshot pasted into chat or a comment is a raw capture too: search Dropbox for its filename (Greenshot already saved it) and record that path. Only when no file exists, save the original, unedited, next to the part's other captures the same session, named `YYYY-MM-DD HH_MM_SS-pasted.png`. Every tutorial keeps a capture map in the repo, `src/clickthrough/capture_maps/<Part>.md`: each plate, the steps that use it, and its source file's path under `ME1670 Spring 2027/`. A plate change and its map row go in the same commit. A build reads raws from Dropbox paths, never from a session work folder, so a rebuild years later finds every source. A full-screen paste is cropped above the taskbar and scaled to the tutorial's main frame, so the stage does not jump. A reshoot at a different window size is cropped from the top left to the main frame's aspect (Yoke 1688 x 1035 for 1562 x 958, Rod End 1662 x 1040 for 1266 x 792), never stretched. Captures go in that part's own screenshots folder (the A1 parts in `A1/V-Block/screenshots`).
- **Never** computer-use screenshots and never resampled pixels. Marty opens SolidWorks and the part. Claude never launches SolidWorks.
- **Stale tooltips:** park the mouse, wait 2 s, check before F8. `claude/sw_tutorial_detip.py` removes one in post.

## 13. Player behavior

- **Step text card** (Marty, Dec 9). On every screenshot step the directions sit in a white card on the stage, the same card as the notes (rounded, shadow, 15 px text, a gray "Step n of N: title" label with the sub-step count at the right) with a white stripe instead of a colored one. It slides up near the action, clear of the target, the cursor, the pill and the arc, and prefers the graphics area over the ribbon and the FeatureManager or PropertyManager. The magnifier steers around it. Pictures, drawings, the build plan and table steps keep their text above the stage. Under 640 px wide the text stays above the screenshot.

- **Card:**
  - Section name above the card.
  - Step counter n/N (steps, not sub-steps) and the sub-step text on top. Notes come up as their own step (Section 10).
  - Progress bar, then the stage. The bar is split into the numbered steps by white ticks.
  - Back, Replay, a hint line, Full screen and Next at the bottom.
- **Advance:** Next, clicking the stage, Right arrow: one sub-step. Back with Left. Shift+Right and Shift+Left jump a whole step. R replays.
- **Progress bar jump** (Marty, Dec 11): click, tap or drag the progress bar and the player goes to the first sub-step of the numbered step under the pointer, and plays it. Hovering grows the bar, shades that step's segment and shows "Step n of N: title" above it, clear of the pointer. The hit zone is taller than the bar (taller still on touch screens). The bar is a `role="slider"` over the numbered steps: when focused, Right/Up and Page Up go to the next step, Left/Down and Page Down to the start of this step or the one before, Home and End to the first and last. The hint line names it. Replay is hidden under `prefers-reduced-motion`, where steps show their end state with no animation.
- **Full screen** (Marty, Dec 10): a Full screen button (and the F key) puts the step player alone on the screen, Esc or the button again brings it back. The button shows only where the browser allows it, so it is hidden on iPhone Safari, where the "Open the tutorial in its own tab" link does the job. Inside Canvas the iframe must carry `allowfullscreen="allowfullscreen"`, which Canvas keeps.
- **Resume:** localStorage stores the step under the key `<key>:<path>`. A returning student sees "Picked up at step n. Start over". The stored step is ignored if the step count changed. Reads and writes are in try/catch.
- **All steps view:** a toggle beside the section name. Every step grouped by section, figures with numbered marks, numbered lists using the badge numbers, notes and tables. It is the static fallback and the print view.
- **Accessibility:**
  - The stage is `role="img"` with the figure's alt text, or the table heads for table steps.
  - An `aria-live` region announces each step.
  - Keyboard works throughout, the progress bar included. No `alert`, `confirm` or `prompt`.
- **Phones:** same layout with a smaller stage. The magnifier covers small targets. Buttons stay full size. Badges and pills keep their size as the screenshot shrinks, so the player nudges each key pill clear of every badge and keeps pills above the magnifier (Marty, Dec 10).
- **Look:** Teaching App style tokens (paper #F4F5F7, ink #1E2329, Roboto Flex), flat, one dark primary button (Next).

## 14. Build

Kit: the `me1670-click-through-tutorial` skill. Its master copy is in the ME1670 repo at `skills/me1670-click-through-tutorial/`, and the Project docs `claude/clickthrough/` hold a Dec 9 snapshot.

1. Write `<part>_steps.py` with tutkit. Start from `examples/piston_rod_steps.py`.
2. Put screen plates and explainers in one image folder, named as the steps call them. Screen plates are `scr_<HHMMSS>.png`.
3. Write the step titles file (Section 4, Steps and sub-steps). Run `build_player.py --steps … --img … --icons … --out … --title … --key … --titles …`. It prints the step and sub-step counts. The key must be unique per tutorial: `me1670-<series>-<part>`.
4. Run `check_player.py out_dir [steps to screenshot]`.
5. A player-only fix (template, not steps or plates) reaches the published players with `retemplate.py <player dir> ...` run on the Pages checkout. It reads each built page's own title, key, figures and steps and writes them into the current template, the same page a full rebuild gives. Steps or plates changed: rebuild.
6. Publish the folder as an artifact for Marty's review: `index.html` plus `img/`, with a new artifact per trial so the approved one stays intact. Answer artifact comments in their threads.

**Build checks** (the builder fails on these):
- A missing image or icon.
- A target or point outside its image.
- An action without a key pill where one is required.
- A wheel step without an arc.
- A table step without head or table.
- An en or em dash.
- Mixed screen frame sizes give a warning with the step numbers.

## 15. Canvas delivery

- **Hosting: GitHub Pages (Marty, Dec 9).** Every new click-through is served from GitHub Pages and updated in that one place.
  - **Two repos.** Source (steps, converter, build scripts, template) stays in the course repo, binary-free. The built players (`index.html` plus `img/`) go to a separate public Pages repo, `me2110/me1670-tutorials`, because Pages needs the screenshots and the course repo keeps binaries out.
  - **Stable URL per lesson**, for example `.../<series>/<part>/`. Never rename or move a published path. Canvas links to it.
  - **Publish from the semester branch** (`spring-2027`). Work and review happen on main, and a fix goes live only when it is merged into the semester branch.
  - **Canvas page:** an iframe to the hosted `index.html` (100 % wide, 900 px high, with `allowfullscreen="allowfullscreen"` so the Full screen button works) plus an "Open the tutorial in its own tab" link.
  - **The Pages repo holds course content only.** No student work, names or feedback, because the site is public.
- **Once a semester: full course IMSCC.** The course build step copies the current players into `web_resources/` with their pages, so the saved package is the archive and still works if the hosted site is ever unavailable (`claude/ME1670_Canvas_IMSCC_Workflow.md`). The player then lives in Course Files under `<Series> Click Through/<Part>/`. Scripts run from Course Files in the iframe (confirmed Dec 9).
- **Single test page:** `build_imscc.py` makes a Canvas Course Export package with one unpublished page and its files, for a sandbox trial. Import as Canvas Course Export Package.
- **Logged for the rare one-off fix (Dec 9):**
  - Replacing `index.html` or an image in Canvas Files gives it a new file id and breaks the page link.
  - If a one-off fix is ever needed, delete the page and its Files folder and re-import.
  - Linking the iframe by path, `/courses/<id>/file_contents/course%20files/<Folder%20Path>/index.html`, may survive a file replace. It is untested.
- **Before importing:** open the page in the package and step through it once.

## 16. Review checklist

- Steps match the live v4 page text and the part's feature tree. Every click is a step.
- **One action per card, and the card shows it** (Marty, Dec 9). A card names one click, one typed value or one key, and that is the target the cursor goes to. Never "Radius 1. Green check" on a Radius target: Radius 1 is a type step on the field, Green check is its own click on the PropertyManager OK. Never "Click A, then B" with only A shown: split it, and find B in the same screenshot. A step whose action can't be seen (a menu that isn't in any capture, File > New) is a plain step with no cursor, worded as one action. `build_player.py` warns on cards that look compound; clear every warning or justify it.
- Badge numbers from the old figures name fields, not the next sentence: check each target against the screenshot (a Depth box is not "Green check").
- Every screen plate has the same frame. No mixed sizes, no crops.
- No badge or pill covers its target, and every key pill is clear of the cursor.
- Step through at 1100 px and 390 px. Read every magnifier: target outlined, text legible, nothing covered.
- Badge numbers in the text match the figures. Drawing callouts match the drawing numbers.
- Icons on every tool and control named, from the library.
- Notes are attached to the right step and use the right type.
- Mass checks match the final Mass Properties, and the build plan Done mass matches.
- All steps view renders. Reduced motion works. Resume works. There are no page errors.
- Alt text on every figure. No en or em dashes.

## 17. Reference build: Piston Rod (Dec 9, 2026)

- 87 steps.
  - 26 full-window screen plates from the Nov 21 Greenshot session (`scr_HHMMSS`).
  - 3 full-screen captures for the Simplified Interface steps (Dec 9).
  - 16 explainers.
- Every screen plate, the Simplified Interface steps included, is a full-screen capture cropped to 1920 × 1040.
- Trial artifact (uncropped, the approved paradigm): https://claude.ai/artifact/Ktu7an1cVYiYfuAYmmL3Ke. The earlier cropped version: slug 7861e2b6-05ea-4a15-bb91-17924e40a6c6.
- Part facts: Ø15 × 208, two 1 × 45° chamfers, AISI 4130 normalized at 870C, 36711.60 mm³, 288.19 g.
