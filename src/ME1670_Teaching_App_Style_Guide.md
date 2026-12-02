# ME1670 Teaching Apps: Style Guide

A loose guide for small interactive teaching tools (trainers, drills, demos) so they share one look and feel. The Perspective Trainer is the reference build. When in doubt, copy what it does.

## Principles

1. **The drawing is the hero.** The interface is graphite on paper gray. The subject's own colors (construction lines, parts, data) are the only color on screen.
2. **Flat and quiet.** No gradients and no decorative shadows. Use hairline dividers instead of boxes inside boxes. Use one dark primary button per view.
3. **Feedback lives where the work is.** Show scores and hints on the drawing, right after the action. The side panel holds the full detail for anyone who wants it.
4. **Direct manipulation.** Students drag things, they don't type numbers in. Each control is a white circular handle sitting on a construction line or a slider track.
5. **Forgiving.** No confirmation pop-ups. Act immediately and offer Undo.

## Color

### Interface

| Token | Hex | Use |
|---|---|---|
| paper | `#F4F5F7` | App background |
| sheet | `#FFFFFF` | Drawing surface, top bar, inputs |
| fill | `#EEF0F3` | Hover and active states, segmented control track, meter tracks, the area around the drawing |
| rule | `#E3E6EA` | Hairline borders and dividers |
| ink | `#1E2329` | Text, primary button, switches |
| ink2 | `#5E6773` | Secondary text, idle buttons |
| ink3 | `#9AA2AD` | Hints, captions, shortcut letters |

### Feedback

| Token | Hex | Use |
|---|---|---|
| good | `#1F9D55` | 90% and up |
| mid | `#C98A00` | 60 to 89% |
| bad | `#D33A2C` | Below 60% |

Use the same three thresholds everywhere: scores, meters, badges and message dots.

### Subject colors (graphics course convention)

| Meaning | Hex |
|---|---|
| Horizon | `#D0218F` |
| Length direction, left VP | `#1F6FD6` |
| Width direction, right VP | `#EF8A00` |
| Vertical / height | `#1A9E3A` |
| Ellipses, curves, interactive geometry | `#7B3FBF` |
| Construction (not graded) | `#9AA0A8` |
| Wrong / doesn't follow a rule | `#D62828` |
| Answer overlay | `#111111` dashed (`7 5`) |

Other apps keep these meanings: blue, orange and green always stand for the three principal directions. Purple marks what the student is currently controlling.

## Type

**Typeface:** Roboto Flex for everything. Use Roboto Flex rather than plain Roboto, because it has a width axis that gives the condensed score numerals (`font-stretch: 72%`):

```html
<link href="https://fonts.googleapis.com/css2?family=Roboto+Flex:opsz,wdth,wght@8..144,25..151,300..800&display=swap" rel="stylesheet">
```

Always include a system font fallback: `system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif`.

**Scale**

| Role | Size / weight | Notes |
|---|---|---|
| App name | 16 / 650 | Top bar only |
| Section heading | 15 / 650 | Sentence case |
| Body, buttons, list items | 14 to 15 / 400 to 550 | |
| Field labels, captions | 12.5 to 13 / 400 | ink2 or ink3 |
| Big score | 60 / 700, condensed (`font-stretch: 72%`) | Tabular numerals |
| Overlay score | 38 / 700, condensed | |
| Stat numbers | 24 / 700, condensed | |
| In-drawing labels | 12 to 18 | Bold only for values the student needs to read |

**Rules:** sentence case everywhere. No all-caps labels. Use `font-variant-numeric: tabular-nums` on anything that changes while you watch.

## Layout

```
┌ top bar: mark + app name ─────────────── segmented tabs ┐
├──────────────────────────────────────────┬──────────────┤
│ ┌ tool strip ──────────────── [Primary] ┐ │ Setup        │
│ │                                       │ │ ──────────── │
│ │          drawing (3:2)                │ │ Results      │
│ │   [feedback panel, top or bottom]     │ │ ──────────── │
│ ├ hint line ────────────────────────────┤ │ How to       │
│ └───────────────────────────────────────┘ │              │
└──────────────────────────────────────────┴──────────────┘
```

- **Top bar:** white with a hairline bottom border. The small logo is drawn from the subject itself. Tabs go in a segmented control on the right.
- **Stage:** one white sheet with a 14 px radius and a hairline border. It holds the tool strip on top, the drawing in the middle and the one-line hint at the bottom.
- **Inspector:** about 336 px wide. Sections are separated by hairlines, not cards. Order: setup, then results, then instructions.
- **Spacing:** 20 px page gutter and 24 px between the stage and the inspector. Inside controls use 4 to 12 px.
- **Radii:** 8 px for controls, 12 px for floating panels and toasts, 14 px for the stage. Pills only for switches.
- **Drawing coordinates:** a fixed 1200 × 800 viewBox, scaled to fit. Strokes use `vector-effect: non-scaling-stroke`.

## Components

- **Segmented tabs:** fill-colored track; the active tab is white with a 1 px soft shadow.
- **Tool buttons:**
  - 34 px tall, transparent when idle, filled on hover or when active.
  - An 18 px line icon plus a label, with the shortcut letter in ink3.
  - On phones they show the icon only.
- **Buttons:**
  - **Primary:** ink background with white text. One per view, at the right end of the tool strip.
  - **Quiet:** hairline border. Used in the inspector.
- **Switch:** a 30 × 18 track that turns ink when on. Use it for modes like Snap, not checkboxes.
- **Selects and inputs:** 36 px tall, hairline border, 8 px radius, a custom chevron.
- **Score block:** the condensed big number colored by score, then thin 5 px meters for each part of the score.
- **Message list:** an 8 px dot colored good, mid or bad, followed by one sentence. Put the worst issues first, at most 12.
- **Feedback overlay:**
  - A white panel pinned to whichever edge of the drawing is farther from the figure.
  - Contents: the score, a one-line summary, the top 3 hints with a percentage each, and a link to all the notes.
  - It collapses to a small score tab.
  - On phones it sits under the drawing instead of on top of it.
- **Toast:** ink background, bottom center, one sentence plus Undo. It disappears after 8 seconds.

## Interaction patterns

- **Handles:**
  - A white circle, radius 12, with a 1.8 px purple stroke.
  - It sits at the end of a dashed construction line, far enough out that a fingertip doesn't cover the figure.
  - The cursor shows a grab hand over handles.
- **Sliders:** a track with a thin icon on one end and a full icon on the other (for example, a flat ellipse to a circle). The live value sits under the knob. No surrounding box.
- **Live color as feedback:** geometry takes its color from where it actually points, so a mistake shows the wrong color before the student is graded.
- **Reveal after commit:** students commit (Set, Check, or letting go of a drag), then the answer appears as black dashes over their work. Never show the answer while they are still working.
- **Snapping:** snap to endpoints, intersections and vanishing points. Show a ring for a point snap and a diamond for an on-line snap. It can be switched off.
- **Keyboard:**
  - Single letters for tools.
  - Enter to commit and Esc to cancel.
  - Arrow keys to fine-tune, with Shift for bigger steps.
  - Ctrl or Cmd+Z to undo.
- **No `confirm()`, `alert()` or `prompt()`.** Browsers block them inside Canvas iframes. Use the toast instead.
- **Setups are linkable:** the URL carries the tab, figure, mode and seed, so an instructor can assign one exact problem.

## Writing

- Plain verbs and sentence case: "Check my work", "Next round", "Set ellipse".
- Feedback names the thing, the size of the error and the fix: "Length reads 1.30 units (target 1), too long. Move the left vertical toward the front edge."
- Use numbers with units or degrees, not adjectives.
- No em dashes and no exclamation points. Praise is short: "Well judged."
- The hint line always says what the next click or drag does.

## Responsive

- **Below 1000 px:** the inspector moves under the stage, and the tabs stretch full width.
- **Below 640 px:** tools show icons only and the primary button goes full width. The feedback panel moves under the drawing, and shortcut letters are hidden.
- Respect `prefers-reduced-motion`. The only motion is short state transitions (switches, the details chevron).

## Avoid

- Cards inside cards, drop shadows on everything, gradient washes
- All-caps eyebrow labels, middle-dot separators, arrows appended to buttons
- A second accent color for the interface
- Modal dialogs, especially inside Canvas
- Answers visible before the student commits

## Starter CSS tokens

```css
:root{
  --paper:#F4F5F7; --sheet:#FFFFFF; --fill:#EEF0F3; --rule:#E3E6EA;
  --ink:#1E2329; --ink2:#5E6773; --ink3:#9AA2AD;
  --good:#1F9D55; --mid:#C98A00; --bad:#D33A2C;
  --hz:#D0218F; --len:#1F6FD6; --wid:#EF8A00; --vert:#1A9E3A; --curve:#7B3FBF; --cons:#9AA0A8;
  --font:"Roboto Flex", system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif;
}
.big-number{font-weight:700;font-stretch:72%;font-variant-numeric:tabular-nums}
```
