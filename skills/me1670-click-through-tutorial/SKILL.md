---
name: me1670-click-through-tutorial
description: Build, revise or review an ME1670 SolidWorks click-through tutorial (the default format for all SolidWorks tutorials): full-window screenshots, one action per sub-step grouped into numbered steps, cursor overlay, magnifier for small targets, Canvas iframe package.
---

# ME1670 click-through tutorials

Every ME1670 SolidWorks tutorial (QS Coilover parts and assembly, A1 and A2 lessons, later series) is delivered as a click-through player. Each step shows the whole SolidWorks window at a fixed size, a white cursor glides to one target, and small targets get a magnifier inset. Explainer figures come up in sequence, and the All steps view is the static fallback. The Piston Rod is the reference build.

`references/spec.md` holds the rules. Read it fully before writing steps, every time. It wins over this file.

The master copy of this skill lives in the ME1670 repo (me2110/ME1670) at `skills/me1670-click-through-tutorial/`. If the repo copy differs from this one, the repo wins. The claude.ai Project copies (`claude/ME1670_ClickThrough_Tutorial_Spec.md`, `claude/clickthrough/`) are a read-only snapshot from Dec 9, 2026.

## Files

- `assets/player_template.html`: the player. Don't fork it per tutorial. Fix it here and rebuild.
- `scripts/tutkit.py`: step helpers `ex`, `act`, `panel`, `I` (icon), `OK`, `box`, `ring`.
- `scripts/build_player.py`: builds `index.html` and `img/` from a step file and fails on rule breaks.
- `scripts/align_plates.py`: aligns region captures to one frame and crops off the taskbar.
- `scripts/retemplate.py`: moves built players onto the current template (keeps their data), for template-only fixes.
- `scripts/check_player.py`: steps through at 1100 px and 390 px, reports errors and magnifier steps, takes screenshots.
- `scripts/build_imscc.py`: Canvas package with one unpublished page that iframes the player.
- `examples/piston_rod_steps.py`: the full reference step list (87 steps).

## Steps

1. **Gather.**
   - Read the spec.
   - Read the part's live Canvas page text (the v4 import is the reference) and its page plan or step list doc in the Project.
   - Find the series level (spec Section 3) and the running list of tools already taught.
   - Every screenshot lives under Dropbox `ME1670 Spring 2027` (Marty's `C:\Users\Marty Jacobson\Dropbox\ME1670 Spring 2027\`). Raw captures for a series are usually in `<Series>/Rebuild/claude`. Look there before asking for captures.
   - A pasted screenshot: search Dropbox for its filename and record that path. If none exists, save it to `Rebuild/claude` as `YYYY-MM-DD HH_MM_SS-pasted.png`.
   - Keep `src/clickthrough/capture_maps/<Part>.md` current (plate, steps, source path) in the same commit as any plate change (spec Section 12).
2. **Captures.**
   - Match every action step to a raw full-window capture showing the state just before the action.
   - Crop all plates to one frame (1920 × 1040 for full-screen Greenshot) with `align_plates.py`.
   - List the steps with no capture and ask Marty for them (spec Section 12 says how to shoot them).
   - Never put marks into plates.
3. **Explainers.** Build plan (one step, one stage per sub-step), feature Result/Drawing figures, concept figures and the drawing, following spec Section 11 and the Style Guide. Reuse existing figures wherever they exist, and cut drawing crops from the vector PDF.
4. **Steps.**
   - Write `<part>_steps.py` with tutkit in the order of spec Section 4, one action per step.
   - Targets are in plate pixels. Measure them on the raw image: crop and view the region to confirm the box.
   - Icons go on every tool and control named.
   - Place the pills for type, right-click, Ctrl and wheel steps clear of the cursor and the target.
   - Group the actions into numbered steps of one logical action each (start a sketch, add a dimension, apply a feature), about 25 to 40 per tutorial. The actions become numbered sub-steps. Write a titles file naming every step as an action (spec Section 4, Steps and sub-steps) and pass it with `--titles`.
   - **Propose cards.** On the first draft, list which existing figures to add as notes: Dos and Don'ts (part and assembly), mate cards on each mate's first use, and Engineering Drawing Best Practices figures for drawing tutorials (spec Section 10, Card proposal). Send the list with the first review and add what Marty approves.
5. **Build and check.**
   - Run `build_player.py`, then `check_player.py` with the screenshots you need.
   - Look at the screenshots, including every step with a magnifier at 390 px.
   - Fix overlaps, then work through the spec Section 16 checklist.
6. **Review.**
   - Publish the output folder as an artifact. Use a new artifact for a new trial, and patch the same artifact for revisions.
   - Answer Marty's artifact comments in their threads.
   - Make each change in the step file or the template, never in the built HTML.
7. **Deliver.**
   - The player ships in the full course IMSCC build (spec Section 15). Add or update its build step so a rebuild carries it.
   - Use `build_imscc.py` only for a single-page sandbox test.
   - Save the step file, capture map and any new figures to the Project.
8. **Record.**
   - When Marty gives a new ruling, add it to `references/spec.md` in the repo, on a branch with a PR, per the repo's CLAUDE.md.
   - Template and script fixes go in the repo copy too. Then offer Marty an updated skill package.
   - A template fix goes to every published player: run `retemplate.py` on each player in the `me2110/me1670-tutorials` checkout, test, and open a PR there.
   - Step files and page sources for each tutorial go in `src/`. Screen plates and figures stay in Dropbox, because PNGs are kept out of the repo.

## Style

Student-facing text follows spec Section 2: one imperative line, bold targets, correct terms, no en or em dashes, Roboto Flex. Replies to Marty are short and concrete.
