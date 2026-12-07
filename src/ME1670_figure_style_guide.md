# ME1670 Figure Style Guide

Instructions for generating more avoid/preferred drafting figures for the ME1670 Individual Drawing Creation page, so new figures match the existing 35.

## 1. What these figures are for

Each figure teaches one drafting practice from the assignment page by showing the same part twice: once done poorly, once done well. Students are first-year engineers writing drawings for a vendor (Georgia Tech's in-house 3D printing service, "our printers"). The figure should let a student see the difference in about five seconds, then read one short caption that says why it matters to the reader of the drawing.

The practices come from the ME1670 Drawing Comment Register and the assignment page. Before drawing, read the matching register entry and page text and make sure the figure agrees with both. Do not teach anything the page does not say.

## 2. Fastest path

1. Use `me1670_figlib.py` (full source in Section 12). Do not restyle or re-implement it.
2. Copy the worked example in Section 13 and change the geometry.
3. Render, look at the PNG, fix collisions, repeat until clean (Section 10).
4. Add alt text to `figure_placement_and_alt_text.md` and an INSERT tag to the page HTML (Section 11).

## 3. Format

| Property | Value |
|---|---|
| Layout | Two panels side by side. AVOID on the left, PREFERRED on the right. |
| Canvas | 1340 px wide. Height 530 to 670 px, whatever the content needs. |
| Divider | Vertical line at x = 660, color #cfcfcf, 1.5 px, from y = 30 to height minus 30. |
| Background | White. |
| Output | SVG source plus PNG rendered at 2x (2680 px wide) with cairosvg. |
| File name | lowercase_snake_case naming the practice, for example `slot_dimensioning.png`. |

Each panel has three zones, top to bottom:

1. **Header** (baseline y = 60). A red X and bold "AVOID", or a green check and bold "PREFERRED", followed by a short grey subtitle. The subtitle starts 14 px after the bold label, measured from the font, so `header()` places it for you.
2. **Drawing.** The part with its views and annotations.
3. **Caption.** Two centered lines, 19 px, starting about 70 px below the lowest drawing element.

Use `header(avoid_subtitle, preferred_subtitle)` and `caps(x_center, y, [line1, line2])`. Center captions on 330 (left) and 1000 (right) unless the drawing is clearly off-center and the caption is short.

## 4. Color

| Use | Hex |
|---|---|
| Ink: part outlines, dimensions, text | #1a1a1a |
| Part fill and cut faces | #f3f5f7 |
| Holes, slots, pockets (voids) | white |
| Avoid red | #b3261e |
| Preferred green (matches the page's green) | #03893d |
| Grey: subtitles, view labels, notes | #555 |
| Projection guide lines | #9aa0a6 |

**Red means "this is the problem."** In an AVOID panel, draw only the offending dimensions, callouts, or labels in red, or mark the exact spot with a red ring (`redring`). Everything correct in the AVOID panel stays ink. If the whole layout is the problem (scattered dimensions, wrong view placement), use no red on the dimensions and let the caption carry it.

**Green is rare.** The PREFERRED panel is drawn entirely in ink. Use green on a single dimension only when the figure is about that one dimension existing (see `function_center_distance`).

Never rely on color alone. The caption and alt text must say what is wrong.

## 5. Type

Font is Roboto everywhere (Regular, Bold, and Italic). Sizes are fixed:

| Element | Size | Weight |
|---|---|---|
| AVOID / PREFERRED | 26 | bold |
| Header subtitle | 20 | normal, grey |
| Dimension values and callouts | 24 | normal |
| Section label ("SECTION A-A") | 20 | normal |
| Caption | 19 | normal |
| Gear data or other drawing notes | 16 | normal, first line bold |
| "Other dimensions omitted." | 16 | italic, grey |
| View labels (FRONT, TOP) | 15 | grey |

Header subtitles are lowercase fragments with no period. Keep the left one under about 40 characters and the right one under about 33, or it will run off the panel.

## 6. Line weights and line types

| Line | Width | Dash |
|---|---|---|
| Part outline (visible edge) | 3.2 | solid |
| Hole, slot, pocket outline | 2.6 | solid |
| Dimension, extension, leader | 1.2 | solid |
| Hidden line | 1.6 | "9 5" |
| Centerline, center mark | 1.0 | "18 5 5 5" |
| Cutting plane line | 2.8 | "26 7 7 7 7 7" |
| Hatch | 0.9 | solid, 45 degrees, 10 px spacing |
| Projection guide | 1.0 | "5 4" |

Arrowheads are filled triangles, 15 long and 9 wide. Cutting plane arrows are 20 long and 13 wide.

## 7. Drafting conventions the figures follow

These match ASME Y14.5 and the course rules. The PREFERRED panel must follow all of them, because students will copy it.

- **Dimensions.** Value sits in a gap in the dimension line (white box behind the text). All text reads horizontally. Extension lines start 6 px off the feature and run 9 px past the dimension line.
- **Spacing.** First dimension line 55 px from the part, second 105 px. Smaller dimensions closest to the part, overalls outside.
- **Short dimensions.** If the value will not fit between the arrows (under about 60 px), put the arrows outside and the value beside them (`hdim_s`, or `vdim(..., small=True)`).
- **Leaders.** Straight line from a 16 px horizontal shoulder to the feature, arrow touching the feature. Leaders to circles point at the center (`circ_tip`). Text starts 22 px from the elbow.
- **Holes.** Every hole gets a center mark. Locate holes to the center mark, never the edge.
- **Callouts.** "4X Ø3.4 THRU", count first, capital X. Depth and counterbore symbols are drawn shapes, not font glyphs: pass the tokens `"DP"` and `"CB"` to `leader` or `rich`.
- **Metric values.** No trailing zeros, leading zero under 1. Reference dimensions in parentheses.
- **Third angle.** Top above front, right side to the right. A section goes on the side opposite its cutting plane arrows, labeled directly below.
- **No purpose labels on views.** Callouts define a feature's size. They don't say what it is for ("FOR M3 NUT"). Purpose and fits are explained once, in a notes block, and assembly is shown on the assembly drawing.
- **Notes blocks.** Numbered, capitals, 15 px. Notes name the feature and what it fits with a clearance value, and don't restate sizes the callouts give or the units.
- **Outside the part.** Dimension text and notes stay outside the outline in the PREFERRED panel. Extension lines and leaders may cross the part.

The AVOID panel breaks only the one practice the figure is about. Everything else in it stays correct, so the student is not distracted by a second error.

## 8. Designing the part

- **Same part in both panels.** Same geometry, same position within the panel, same values wherever possible. Only the practice changes.
- **Simple.** A plate with one to three features, or a two-view block. If the part needs explaining, it is too complex.
- **To scale.** Pick a px-per-mm scale (4 to 7 works) and draw the geometry from the dimension values. State the scale in a code comment. The one exception so far is a 0.5 chamfer drawn oversized so it is visible.
- **Clean values.** Whole millimeters such as 15, 20, 40, 60. Reuse numbers from the assignment page examples where one exists (gear 2664N395, the 6 wide slot with 20 travel, Ø3.4 clearance holes).
- **Realistic errors.** The AVOID panel should show what students actually do in SolidWorks, not an invented mistake.
- **Partial drawings.** If the figure leaves out dimensions a real drawing would need, add the grey italic note "Other dimensions omitted." under the part with `note(x, y)`. Otherwise include overalls and locations so the PREFERRED panel is a complete, correct drawing.
- **Typical part size.** 270 to 385 px wide. Leave about 130 px on each side inside the panel for dimensions and leader text.

## 9. Captions and voice

Two lines per panel, about 55 characters each, plain sentences.

- **AVOID caption:** what the reader of the drawing has to do or guess because of the mistake. Example: "Two leaders read as two different holes. The reader has to work out that Ø3.4 and Ø6 are one feature."
- **PREFERRED caption:** what the reader now gets, and the reason for the rule. Example: "One width, one length, and 2X R with no value, since the radius is always half the width."

Voice rules, which match the rest of the course materials:

- Write about the reader or the vendor, not about rules or grading. Never mention points, rubrics, reviewers, or checking.
- Say "our printers," never "your printers."
- No em dashes, no arrows, no emojis. Avoid semicolons and extra colons.
- Direct and concrete. Use the actual numbers from the figure.

## 10. Check before delivering

Render the PNG and look at it. Do not deliver a figure you have not viewed. Check each of these:

- Nothing is clipped at the canvas edges, and nothing crosses the center divider. Leader text on the right side of the left panel is the usual offender.
- Header subtitles do not touch the bold label or run off the right edge.
- Captions do not collide with the lowest dimension, callout, or "Other dimensions omitted." note. Add canvas height if they do.
- No leader passes exactly through a part corner, and no leader crosses an extension line in the PREFERRED panel. A 45 degree leader from a hole that is equally inset from two edges will hit the corner, so use a different angle.
- No dimension text overlaps another dimension, arrowhead, or centerline.
- Normal text is regular weight, not semi-bold (see font setup in Section 13).
- The PREFERRED panel follows every convention in Section 7.
- The arithmetic in the figure and caption is right (overalls equal their chains, gear diameters match module times teeth).
- The two panels differ only in the practice being taught.

Expect two or three render passes per figure. Stacking several PNGs into one contact sheet is a quick way to review a batch.

## 11. Deliverables for each new figure

1. `name.svg` and `name.png` (2x).
2. An entry in `figure_placement_and_alt_text.md` under the page section it belongs to. Alt text describes both panels in two or three sentences, naming the values shown, and spells out symbols ("diameter 3.4", "depth 3").
3. A placement tag in the page HTML at the end of the bullet or paragraph it illustrates, in this form until the image is uploaded to Canvas:

```html
<br /><span style="background-color: #f1c40f;"><strong>INSERT name.png</strong></span>
```

## 12. Existing figures

Do not duplicate these. Match them.

| File | Practice |
|---|---|
| fillet_tangent_vs_edge | Dimension to the part's edges, not fillet tangent lines |
| function_center_distance | Dimension what the function depends on |
| chain_with_reference_overall | Chain with its overall as a reference |
| scattered_vs_grouped | Group dimensions so the drawing tells a story |
| internal_features_in_section | Do not dimension to hidden lines, use a section |
| locate_from_centers | Locate features from marked centers |
| third_angle_view_placement | Third-angle view arrangement |
| projected_view_scale | Projected views at the parent's scale |
| use_the_sheet_space | Choose a scale that fills the sheet |
| section_view_placement | Section goes opposite the cutting plane arrows |
| radius_vs_diameter | Radius for arcs of 180 degrees or less |
| repeated_features_nx | NX notation for identical features |
| hole_depth_in_callout | Blind hole depth in the hole callout |
| counterbore_one_callout | Counterbore as one callout |
| hex_pocket_across_flats | Hex pockets by distance across flats |
| clean_metric_values | No trailing zeros, leading zero, design-intent values |
| slot_dimensioning | Slot width, one length, 2X R |
| gear_reference_dimensions | Gear data note, reference diameters |
| aligned_features_one_centerline | One centerline and one dimension for features that line up |
| complex_shape_starting_point | Build dimensions out from a clear starting point |
| annotations_outside_part | Dimension text and notes outside the outline |
| dimension_text_readable | Detail view for a crowded area |
| dimension_hierarchy_no_crossing | Stack smallest to largest so nothing crosses |
| tangent_lines_edge_view | Do not dimension to tangent lines on an edge view |
| chain_and_overall_same_view | Chain and its overall on the same view |
| group_analogous_features | Related dimensions side by side |
| chained_dimensions_one_line | Chained dimensions on one common line |
| size_and_location | Every feature needs a size and a location |
| notes_describe_finished_part | Notes describe the part, not the modeling steps |
| show_how_parts_fasten | Show what a clearance hole fastens into |
| one_dimension_per_feature | Dimension each feature once, on one view |
| revolved_features_diameters | Diameters, not distances from the centerline |
| spherical_diameter | SØ and SR for spheres |
| tolerance_where_it_matters | Tolerance only on controlled dimensions |
| notes_explain_fits | Notes block that says what each feature fits |
| rectangular_hole_pattern | Centerlines tie a rectangular hole pattern, spacing given directly |
| bolt_circle_pattern | Bolt circle as a centerline circle, one diameter, EQSP |

Candidates not yet drawn: dimensions on the isometric view, chamfer callouts, how clearance absorbs stacked tolerances, hatched view with no cutting plane, diameter symbol on a slot width.

## 13. Library reference

Requires Python with `cairosvg` and `pillow`, and the Roboto font. Pillow measures text from the font files so white boxes, header spacing, and drawn symbols line up.

**Font setup.** Copy exactly four files into `~/.fonts/roboto/` and run `fc-cache -f`: Roboto-Regular, Roboto-Bold, Roboto-Italic, Roboto-BoldItalic. Do not install the rest of the family. With Medium, Light, Black, or Thin present, the renderer picks a heavier weight for normal text and every figure comes out semi-bold. The four files ship in the `fonts/` folder of the figure zip, and they can also be pulled with `pip download font-roboto --no-deps`. If normal text looks bold in a render, this is the cause.

The PNGs have the font baked in. The SVGs reference Roboto by name, so they only display correctly on a machine that has it installed.

| Function | Use |
|---|---|
| `start(h)` / `save(name)` | Open a canvas of height h, then write name.svg and name.png |
| `header(a, p)` | AVOID and PREFERRED headers with subtitles |
| `caps(xc, y, [l1, l2])` | Two-line caption centered on xc |
| `part(x, y, w, h, r=0)` | Filled rectangular part, optional corner radius |
| `poly(points, fill)` | Any filled outline (stepped blocks, hexagons, gears) |
| `hole(cx, cy, r)` | White hole with center mark |
| `cmark`, `chain` | Center mark, centerline |
| `hdim(x1, x2, yd, yf1, yf2, label)` | Horizontal dimension at height yd. yf1 and yf2 are the y where each extension line leaves its feature |
| `vdim(y1, y2, xd, xf1, xf2, label, small=False)` | Vertical dimension at xd |
| `hdim_s` | Short horizontal dimension, arrows outside |
| `leader(tx, ty, ex, ey, lines, side=1)` | Leader from elbow (ex, ey) to tip (tx, ty). `lines` is a list of token lists |
| `circ_tip(cx, cy, r, ex, ey)` | Point on a circle facing the elbow, for leader tips |
| `rich` | Text with drawn `"CB"` and `"DP"` symbols |
| `hatch(points)` | Section-lined cut face |
| `redring(x, y)` | Red ring marking a problem spot |
| `note(x, y)` | "Other dimensions omitted." |
| `vlabel(xc, y, text)` | Small view label |

Every drawing function takes an optional color `c`. Pass `c=RED` for the offending items in the AVOID panel.

### me1670_figlib.py

```python
"""ME1670 figure library. Avoid/preferred drafting figures as SVG, rendered to PNG at 2x.
See ME1670_figure_style_guide.md. Requires: pip install cairosvg pillow, and the Roboto font (Regular, Bold, Italic, BoldItalic) in ~/.fonts/roboto."""
import math
from PIL import ImageFont
import cairosvg
import os
FONT_DIR=os.path.expanduser("~/.fonts/roboto/")   # install ONLY Regular, Bold, Italic, BoldItalic here
FP=FONT_DIR+"Roboto-Regular.ttf"; FPB=FONT_DIR+"Roboto-Bold.ttf"
_fc={}
def tw(t,size,bold=False):
    k=(size,bold)
    if k not in _fc: _fc[k]=ImageFont.truetype(FPB if bold else FP,size)
    return _fc[k].getlength(t)
W=1340; DIV=660
INK="#1a1a1a"; RED="#b3261e"; GRN="#03893d"; GREY="#555"; FILL="#f3f5f7"
FONT='font-family="Roboto, Arial, Helvetica, sans-serif"'
S=[]; H=600; _id=[0]
def a(s): S.append(s)
def start(h):
    global H; H=h; S.clear()
    a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
    a(f'<rect width="{W}" height="{H}" fill="white"/>')
    line(DIV,30,DIV,H-30,"#cfcfcf",1.5)
def save(name):
    a('</svg>'); open(name+".svg","w").write("\n".join(S))
    cairosvg.svg2png(url=name+".svg",write_to=name+".png",scale=2)
def line(x1,y1,x2,y2,c=INK,w=1.6,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"{d}/>')
def arrow(x,y,ang,c=INK,L=15,hw=4.5):
    bx,by=x-L*math.cos(ang),y-L*math.sin(ang)
    px,py=-math.sin(ang)*hw,math.cos(ang)*hw
    a(f'<polygon points="{x:.1f},{y:.1f} {bx+px:.1f},{by+py:.1f} {bx-px:.1f},{by-py:.1f}" fill="{c}"/>')
def text(x,y,t,size=22,c=INK,anchor="middle",weight="normal",bg=None,style=""):
    if bg:
        w=tw(t,size,weight=="bold")+10
        x0={"middle":x-w/2,"start":x-5,"end":x-w+5}[anchor]
        a(f'<rect x="{x0:.1f}" y="{y-size*0.85:.1f}" width="{w:.1f}" height="{size*1.15:.1f}" fill="{bg}"/>')
    st=f' font-style="{style}"' if style else ''
    a(f'<text x="{x:.1f}" y="{y:.1f}" {FONT} font-size="{size}" fill="{c}" text-anchor="{anchor}" font-weight="{weight}"{st}>{t}</text>')
# rich text with drawn ASME symbols: tokens are strings, or "CB" (counterbore), "DP" (depth)
def rich_w(tokens,size):
    w=0
    for t in tokens:
        w+= size*0.95 if t in ("CB","DP") else tw(t,size)
    return w
def rich(x,y,tokens,size=24,c=INK,anchor="start"):
    w=rich_w(tokens,size)
    cx={"start":x,"middle":x-w/2,"end":x-w}[anchor]
    for t in tokens:
        if t=="CB":
            sw=size*0.62; h=size*0.6; x0=cx+size*0.08
            a(f'<path d="M{x0:.1f},{y-h:.1f} L{x0:.1f},{y:.1f} L{x0+sw:.1f},{y:.1f} L{x0+sw:.1f},{y-h:.1f}" fill="none" stroke="{c}" stroke-width="2"/>')
            cx+=size*0.95
        elif t=="DP":
            sw=size*0.5; h=size*0.72; x0=cx+size*0.14; xm=x0+sw/2
            line(x0,y-h,x0+sw,y-h,c,2); line(xm,y-h,xm,y-6,c,2); arrow(xm,y+1,math.pi/2,c,L=10,hw=4.5)
            cx+=size*0.95
        else:
            text(cx,y,t,size,c,anchor="start"); cx+=tw(t,size)
def ext_v(x,yf,yd,c=INK):
    if yd<yf: line(x,yf-6,x,yd-9,c,1.2)
    else: line(x,yf+6,x,yd+9,c,1.2)
def ext_h(y,xf,xd,c=INK):
    if xd<xf: line(xf-6,y,xd-9,y,c,1.2)
    else: line(xf+6,y,xd+9,y,c,1.2)
def hdim(x1,x2,yd,yf1,yf2,label,c=INK,bg="white",weight="normal"):
    ext_v(x1,yf1,yd,c); ext_v(x2,yf2,yd,c)
    line(x1,yd,x2,yd,c,1.2); arrow(x1,yd,math.pi,c); arrow(x2,yd,0,c)
    text((x1+x2)/2,yd+8,label,24,c,bg=bg,weight=weight)
def vdim(y1,y2,xd,xf1,xf2,label,c=INK,bg="white",small=False,weight="normal"):
    ext_h(y1,xf1,xd,c); ext_h(y2,xf2,xd,c)
    if small:
        line(xd,y1-26,xd,y2+26,c,1.2); arrow(xd,y1,math.pi/2,c); arrow(xd,y2,-math.pi/2,c)
        text(xd+12,(y1+y2)/2+8,label,24,c,anchor="start",weight=weight)
    else:
        line(xd,y1,xd,y2,c,1.2); arrow(xd,y1,-math.pi/2,c); arrow(xd,y2,math.pi/2,c)
        text(xd,(y1+y2)/2+8,label,24,c,bg=bg,weight=weight)
def part(x,y,w,h,r=0,fill=FILL):
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" ry="{r}" fill="{fill}" stroke="{INK}" stroke-width="3.2"/>')
def cmark(cx,cy,r,e=10):
    for dx,dy in ((1,0),(0,1)):
        line(cx-5*dx,cy-5*dy,cx+5*dx,cy+5*dy,INK,1)
        for s in (1,-1):
            line(cx+s*9*dx,cy+s*9*dy,cx+s*(r+e)*dx,cy+s*(r+e)*dy,INK,1)
def hole(cx,cy,r,mark=True,w=2.6):
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="white" stroke="{INK}" stroke-width="{w}"/>')
    if mark: cmark(cx,cy,r)
def chain(x1,y1,x2,y2):
    line(x1,y1,x2,y2,INK,1,"18 5 5 5")
def circ_tip(cx,cy,r,ex,ey):
    d=math.hypot(ex-cx,ey-cy); return cx+r*(ex-cx)/d, cy+r*(ey-cy)/d
def leader(tx,ty,ex,ey,lines,side=1,c=INK,size=24):
    line(tx,ty,ex,ey,c,1.2); arrow(tx,ty,math.atan2(ty-ey,tx-ex),c)
    line(ex,ey,ex+side*16,ey,c,1.2)
    for i,toks in enumerate(lines):
        rich(ex+side*22,ey+8+i*size*1.35,toks,size,c,anchor="start" if side>0 else "end")
def redring(x,y,r=9):
    a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="none" stroke="{RED}" stroke-width="2.5"/>')
def header(asub,psub):
    line(52,38,76,62,RED,5); line(76,38,52,62,RED,5)
    text(92,60,"AVOID",26,RED,anchor="start",weight="bold")
    text(92+tw("AVOID",26,True)+14,60,asub,20,GREY,anchor="start")
    a(f'<polyline points="{DIV+52},50 {DIV+62},62 {DIV+82},36" fill="none" stroke="{GRN}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    text(DIV+96,60,"PREFERRED",26,GRN,anchor="start",weight="bold")
    text(DIV+96+tw("PREFERRED",26,True)+14,60,psub,20,GREY,anchor="start")
def caps(xc,y,lines):
    for i,l in enumerate(lines): text(xc,y+i*26,l,19)
def note(x,y,t="Other dimensions omitted."):
    text(x,y,t,16,GREY,anchor="start",style="italic")
def hatch(points,spacing=10):
    _id[0]+=1; cid=f"h{_id[0]}"
    pts=" ".join(f"{px:.1f},{py:.1f}" for px,py in points)
    a(f'<polygon points="{pts}" fill="{FILL}" stroke="none"/>')
    a(f'<clipPath id="{cid}"><polygon points="{pts}"/></clipPath><g clip-path="url(#{cid})">')
    xs=[p[0] for p in points]; ys=[p[1] for p in points]
    x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys); hgt=y1-y0
    t=x0-hgt
    while t<x1:
        line(t,y1,t+hgt,y0,INK,0.9); t+=spacing
    a('</g>')
    a(f'<polygon points="{pts}" fill="none" stroke="{INK}" stroke-width="3.2" stroke-linejoin="miter"/>')

def poly(pts,fill=FILL,w=3.2,dash=None,c=INK):
    p=" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)
    d=f' stroke-dasharray="{dash}"' if dash else ''
    a(f'<polygon points="{p}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linejoin="miter"{d}/>')
def hdim_s(x1,x2,yd,yf1,yf2,label,c=INK):
    """Horizontal dimension too short to hold its text: arrows outside, value to the right."""
    ext_v(x1,yf1,yd,c); ext_v(x2,yf2,yd,c)
    line(x1-26,yd,x2+26,yd,c,1.2); arrow(x1,yd,0,c); arrow(x2,yd,math.pi,c)
    text(x2+32,yd+8,label,24,c,anchor="start")
def vlabel(xc,y,t,c=GREY):
    """Small view label under a view (FRONT, TOP, RIGHT SIDE)."""
    text(xc,y,t,15,c)
```

## 14. Worked example

This reproduces `fillet_tangent_vs_edge`. Note the pattern: one loop draws the shared part in both panels, and an if/else adds what differs.

```python
from me1670_figlib import *

def fig_fillet():
    start(600)                                   # canvas height; width is fixed at 1340
    header("dimensioned to the fillet tangent lines","dimensioned to the part's edges")
    pw,ph,r=360,240,48                           # 60 x 40 plate, R8 corners, at 6 px per mm
    y=190
    for side,x in (("a",130),("p",DIV+140)):     # same part drawn in both panels
        part(x,y,pw,ph,r)
        if side=="a":
            hdim(x+r,x+pw-r,y-70,y,y,"44"); vdim(y+r,y+ph-r,x-70,x,x,"24")
            for px,py in ((x+r,y),(x+pw-r,y),(x,y+r),(x,y+ph-r)): redring(px,py,8)
            caps(x+pw/2,505,["How wide is this part? The reader has to work out","44 + 8 + 8 = 60, and no dimension says 60."])
        else:
            hdim(x,x+pw,y-70,y,y,"60"); vdim(y,y+ph,x-70,x,x,"40")
            caps(x+pw/2,505,["The overall size reads directly, the way the vendor","will measure it. The radius is called out separately."])
        k=r*0.7071; tx,ty=x+pw-r+k,y+r-k
        leader(tx,ty,tx+52,ty-52,[["4X R8"]])
    save("example_fillet")

fig_fillet()
```
