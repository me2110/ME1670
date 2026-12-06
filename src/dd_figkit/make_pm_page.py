"""Builds the SolidWorks Part Modeling Dos and Don'ts page (Canvas-safe HTML: tables and inline styles).
Nov 28, 2026: items are numbered automatically (the number passed to item() is ignored). Added item 5, Draw it wonky
on purpose (pm_draw_wonky), pm_drag_blue under item 4, pm_rollback_bar under the rollback bar item, and
nut_overlap_regions as a real image (copy it into images/ from the Preload Nut page). The three new figures come from
figs_e.py then figs_e_markers.py (use the PNGs in out/).
Dec 6, 2026: section 6, Variables and Configurations, with Link every use of a global variable (pm_global_link from
figs_vars.py). In the Canvas course it is added by src/steps/s15_pm_global_variables.py."""
import html
ALT={
"pm_dont_panic_rocket":"Two views of a rocket. Left, the whole part with nose cone, band, fins and nozzle. Right, only the plain cylinder of the body is solid, labeled Feature 1, Extruded Boss, with the other features faded behind it.",
"pm_strip_down_elbow":"Four panels stripping a flanged pipe elbow down. 1, the whole fitting. 2, bolt holes and bore shown in red as removed. 3, both flanges shown in red as removed. 4, a plain quarter torus with its end circle in blue and the axis, labeled one circle, one axis.",
"pm_origin_symmetry":"Avoid, a 60 by 30 plate with the origin at the bottom left corner and two diameter 8 holes located 10 and 50 from the left edge, in red. Preferred, the same plate with the origin at the center, midpoint and symmetric relations, and a single 40 dimension between the holes.",
"pm_feature_mirror":"Avoid, one sketch of a plate with an ear on each end, with 6 dimensions and 6 symmetric and equal relations. Preferred, an isometric solid plate with one ear modeled, the Right Plane shown as a translucent sheet, and the second ear in green labeled Mirror1.",
"pm_fully_define_origin":"Avoid, a 40 by 20 rectangle at an angle, still blue and Under Defined, with faded copies showing it can slide and rotate. Preferred, the same rectangle with one corner on the origin and a 25 degree angle dimension, black and Fully Defined.",
"pm_drag_blue":"Two panels. 1, a rectangle on the origin with a height of 20, its right, top and bottom lines blue, a dashed copy stretched to the right, and a green arrow labeled Drag on the right edge, status Under Defined. 2, the same rectangle with a width of 40 added, all black, status Fully Defined.",
"pm_draw_wonky":"Avoid, a rectangle-like sketch whose right side snapped Vertical automatically, with a red 80 degree angle dimension and the status Over Defined. Preferred, a lopsided blue four-sided sketch marked Under Defined, then the same sketch made black and Fully Defined by Horizontal and Vertical relations and dimensions of 60, 30 and 80 degrees.",
"pm_simple_human":"Avoid, one sketch of a bracket profile with a step, notch, chamfer and two holes, crowded with 13 dimensions. Preferred, four isometric stages: an extruded block in green, then the step, the notch and two holes each shown as red cut solids.",
"pm_spline_define":"Avoid, a profile whose curved edge is a spline traced through five free blue points, each circled in red, labeled 10 numbers to place, status Under Defined. Preferred, the same profile with a two-point spline whose ends sit on the ends of the two flat lines, Tangent relations at both ends, status Fully Defined.",
"pm_spline_handles":"Fully defining a spline with active handles. A three-point spline starts on the origin, rises to a point located 45 across and 25 up, and ends at a point 100 across and 10 up. Each handle is set in purple: the first at 20 degrees and 22 long, the middle one Horizontal with arms 16 and 20 long, the last at 25 degrees upward and 18 long, so the curve dips below the end point before rising into it. The handles point away from the curve, so each one is easy to see. Status Fully Defined. A legend says every point needs a location, and every handle you dragged needs a direction and a magnitude. A handle you never drag stays inactive and needs nothing.",
"pm_simple_kernel":"Avoid, a feature tree with every feature showing a red error, beside the big sketch after the notch is changed from 10 by 15 to 15 by 40, where its lines now cross the step. Preferred, a clean feature tree beside an isometric part where the same 15 by 40 notch is a separate red cut that rebuilds without errors.",
"pm_sketch_priority":"Four columns in order. 1, reference existing geometry: a circle converted from a bore edge, 0 new dimensions. 2, relations: a square with horizontal, vertical, equal and midpoint relations and one dimension of 20. 3, named parameters: a U channel whose three walls all show sigma 3 from a global variable Wall equal to 3. 4, static dimensions last: a corner cut dimensioned 12, used once.",
"pm_equal_vs_repeat":"Avoid, a plate with two holes each dimensioned diameter 10 in red. Preferred, one diameter 10 dimension and an Equal relation on the second hole.",
"nut_overlap_regions":"Two panels. Left, a sketch with two overlapping circles forms three regions and the Contour Select tool offers each one, so it is unclear which becomes the solid. Right, two concentric circles form one ring region, which is unambiguous.",
"pm_overlap_combos":"A square and a circle overlap to form three regions, A, B and C. Seven thumbnails show every region combination SolidWorks could extrude: A, B, C, then A plus B (the whole square), B plus C (the whole circle), A plus C (two separate bodies), and all three.",
"pm_one_region":"Three panels. Avoid, a square and a circle that overlap into three regions, with A and B shaded and picked in a Selected Contours box as Sketch1-Region 1 and Sketch1-Region 2, labeled picked by number. Acceptable, the same shape trimmed to one closed outline with the overlap kept as dashed construction, and nothing to pick in Selected Contours. Preferred, the square and the circle split into separate features, Boss-Extrude1 from Sketch1, the square, and Boss-Extrude2 from Sketch2, the circle, which overshoots into the block.",
"pm_smart_dimension":"Avoid, the Circle PropertyManager with radius 10 typed into the Parameters box, beside a blue circle with no dimension, Under Defined. Preferred, a black circle with a diameter 20 Smart Dimension, Fully Defined.",
"pm_dimension_function":"Two valid options for a 60 by 30 plate with two holes, each shown as modeled and after widening to 80. Option A locates each hole 10 from its own edge, so the spacing grows to 60. Option B dimensions the 40 spacing directly, so it stays 40.",
"pm_dim_meaning":"Avoid, a 60 by 40 plate with a diameter 10 hole located by a 25 diagonal and a 37 degree angle from the corner, in red. Preferred, the same hole located 20 from the left edge and 15 from the bottom.",
"pm_global_link":"Avoid, a Modify box holding the plain number 20, typed to match YokeThickness. After YokeThickness changes from 20 to 25, the ring dimension shows sigma 25 but the tab still reads 20 in red and stops short of the ring, circled. Preferred, the Modify box holds equals, YokeThickness in quotes, with the equals sign and the quoted name called out. After the change both the ring and the tab show sigma 25 and finish flush, with the sigma on the dimension called out.",
"pm_link_values":"Avoid, a U channel with three wall dimensions typed separately, one changed to 4 and circled in red. Preferred, all three walls show sigma 3, driven by the global variable Wall equal to 3.",
"pm_overshoot_boss":"Avoid, a block sketched on the Front Plane so its bottom edge just touches the top of a cylinder, circled in red, labeled 2 bodies. Preferred, the block sketch runs down to the cylinder's axis with the overlap shaded blue, labeled 1 body, filleted where they join.",
"pm_overshoot_cut":"Avoid, a red cut tool drawn exactly to a block's corner. After widening the block from 60 to 70, a 10 mm chunk is left standing, circled in red. Preferred, a cut tool located 20 from the right edge that runs past the part, which still clears the corner after widening.",
"pm_edit_original":"Avoid, a block with a diameter 12 hole and a green ring added by Boss-Extrude2 from two concentric circles, diameter 12 and 8.1, to shrink it. Preferred, the hole itself edited in Cut-Extrude1, with the Modify box showing diameter equals 8 plus 0.1.",
"pm_flex_test":"A plate shown at 30, 60 and 120 wide. Avoid, a hole located 30 from the left edge runs off the 30 wide plate and sits off center on the 120 wide plate. Preferred, a hole on the midpoint stays centered at every width.",
"pm_modifier_reference":"Avoid, a hole made concentric with the Fillet1 edge. When Fillet1 changes from R10 to R4 the hole jumps toward the corner. Preferred, the hole located 10 from the top and right edges stays put when the fillet changes.",
"pm_revolve_diameters":"Avoid, a stepped revolve profile dimensioned 15 and 10 from the centerline in red. Preferred, the same profile dimensioned diameter 30 and diameter 20 across the centerline to a dashed mirror image.",
"pm_dfm_clearance":"Section views of a diameter 8 pin through a bracket wall. Avoid, the hole is also diameter 8 with zero gap, the contact lines in red. Preferred, the hole is diameter 8.6, 8 plus 2 times 0.3, with the gap drawn 5 times larger so it shows.",
"pm_one_sketch_per_feature":"Avoid, a feature tree where Sketch1 appears under both Boss-Extrude1 and Cut-Extrude1, beside one sketch holding the rectangle and the circle. Preferred, Boss-Extrude1 uses Sketch1, a rectangle, and Cut-Extrude1 uses Sketch2, a circle on the face.",
"pm_rollback_bar":"Avoid, a feature tree where Fillet2 and Chamfer2 are highlighted red, remade after Fillet1 and Chamfer1 were deleted to fit in Cut-Extrude2. Preferred, the same tree with the blue rollback bar dragged up just below the new Cut-Extrude2, a green arrow labeled Drag from the dashed end position, and Fillet1 and Chamfer1 greyed out below the bar.",
}
W={}
from PIL import Image
for k in ALT: W[k]=Image.open(f"images/{k}.png").size
def img(k):
    w,h=W[k]; dw=min(900,w); dh=round(h*dw/w)
    return (f'<p style="margin: 6px 0 18px 0;"><img src="images/{k}.png" alt="{html.escape(ALT[k],quote=True)}" width="{dw}" height="{dh}" '
            f'style="max-width: 100%; height: auto; border: 1px solid #d0d0d0;" /></p>')
def insert(name):
    return f'<p><span style="background-color: #f1c40f;"><strong>INSERT {name}</strong></span></p>'
def hint(title,body):
    return (f'<div style="border-left: 6px solid #b3261e; padding: 8px 14px; background-color: #FBEAE8; margin-bottom: 18px;">'
            f'<p style="margin: 0;"><strong style="color: #b3261e;">{title}</strong> {body}</p></div>')
def tip(title,body):
    return (f'<div style="border-left: 6px solid #1f5fbf; padding: 8px 14px; background-color: #E8F0FB; margin-bottom: 18px;">'
            f'<p style="margin: 0;"><strong>{title}</strong> {body}</p></div>')
out=[]; _n=[0]
def h2(t): out.append(f'<h2>{t}</h2>')
def item(n,title,body,figs=(),extra=""):
    _n[0]+=1
    out.append(f'<h3>{_n[0]}. {title}</h3>')
    out.append(f'<p>{body}</p>')
    for f in figs: out.append(img(f) if f in ALT else insert(f))
    if extra: out.append(extra)

out.append('<p>A parametric model is a set of decisions about what should change and what should stay put. Every sketch, relation and dimension you add answers one question: <strong>when this part changes, what should move?</strong> That is design intent. These practices build on the <strong>Parametric CAD Flowchart</strong> and the <strong>Systematic Sketch Simplification Strategy</strong>. Follow them and your models rebuild cleanly, change easily, and make sense to the next person who opens them.</p>')
out.append(insert("Parametric CAD Process Flowchart.png"))

h2("1. Plan Before You Click")
item(1,"Step one. Don't panic!","Find the simple prism or cylinder at the core of the part and model that first. Mentally strip off fillets, chamfers, holes, threads, drafts and shells to find it.",["pm_dont_panic_rocket","pm_strip_down_elbow"])
item(2,"Dimension what matters, starting with the origin","Place the origin and the first dimensions on the features that define the part's function. A symmetric part gets its origin in the middle. A part that bolts to a face gets its origin on that face.",["pm_origin_symmetry"])
item(3,"Build symmetry and repetition in with features","Use Mid Plane extrudes, feature mirrors about the default planes, and patterns with spacing tied to a dimension. Mirroring the solid beats mirroring the sketch, because the sketch stays simple and one original drives every copy.",["pm_feature_mirror"])

h2("2. Sketches")
item(4,"Fully define every sketch, related to the origin","All black, with no (-) in front of the sketch name in the tree. A sketch can be fully defined internally and still float. Never use Fix relations or arbitrary dimensions just to turn it black. Not sure what's missing? Drag a blue line or point and watch how it moves, then press Ctrl+Z.",["pm_fully_define_origin","pm_drag_blue"])
item(0,"Draw it wonky on purpose","Sketch shapes that are clearly wrong, then let relations and dimensions pull them into shape. A sketch drawn to look right picks up automatic relations you never chose, and they fight the dimensions you add later. SolidWorks is not a drawing program. The sketch only has to be topologically right.",["pm_draw_wonky"])
item(5,"Keep sketches stupid simple","Squares, rectangles, circles and slots, not compound shapes. If a sketch takes more than a few dimensions to fully define, split it into more features. Splines get as few points as possible, tied to existing geometry. This rule is for you and for SolidWorks. A small sketch is easy to read, and when something breaks, the error lands in one obvious place.",["pm_simple_human","pm_simple_kernel","pm_spline_define","pm_spline_handles"])
item(6,"Define sketches in priority order","Reach for the top of this list first. Every step down adds numbers you will have to keep track of later.",["pm_sketch_priority","pm_equal_vs_repeat"])
item(7,"One enclosed region per sketch, and nothing extra","No overlapping regions. Concentric circles forming one ring are the exception. Trim overlaps or set the extra lines to construction. Every entity either encloses the region or is reference geometry.",["nut_overlap_regions","pm_overlap_combos","pm_one_region"])
item(8,"Only use Smart Dimensions","Never type sizes into the parameter boxes in the PropertyManager on the left. Those set the size once and drive nothing.",["pm_smart_dimension"])
item(9,"Pick planes in order","Default planes first (Front, Top, Right), then flat faces of the model, then new reference planes only when you need one.")
item(10,"Fix errors where they start","Yellow or red in a sketch or the tree means something conflicts. Find the cause instead of deleting things until the color goes away, and never build new features on top of an error.")

h2("3. Dimensions and Model Data")
item(11,"Dimension the way the part works","Locate features from the faces and features they work with. Either choice below is correct for some part. Pick the one that matches what the hole is for.",["pm_dimension_function"])
item(12,"Don't dimension just to turn it black","Every dimension should answer the question \"if I change this number, what should happen?\"",["pm_dim_meaning"])
item(13,"Enter shared values once, then reference them","Wall thickness, envelope size, clearances, a pin and its hole. Use global variables, linked values or relations. Change it once and it changes everywhere.",["pm_link_values"])
item(14,"Diameters for round things","Dimension revolve profiles to the centerline as diameters, so the values match the drawing and the caliper.",["pm_revolve_diameters"])
item(15,"Build manufacturing into the model","Clearances and features required by the process and material are part of the model data, not something to fix later. For our printers, see the 3D Printing Design Rules: 0.3 mm around moving parts and 0.1 mm for press fits.",["pm_dfm_clearance"])

h2("4. Features")
item(16,"Overshoot, don't just touch","Bosses that join extend well into the existing solid. Cuts extend past the part, with Through All for through holes. Choose end conditions that carry intent (Up To Surface, Through All, Mid Plane) over a blind depth that happens to match today.",["pm_overshoot_boss","pm_overshoot_cut"])
item(17,"Simple features first","Extrude, revolve, fillet, chamfer and combine, unless the shape truly needs a loft, sweep or surfaces. Use Hole Wizard for standard drilled and tapped holes.")
item(18,"One sketch per feature","Don't share a sketch to drive several features.",["pm_one_sketch_per_feature"])
item(19,"Modifiers last, and never referenced","Fillets and chamfers are features near the end of the tree, not part of sketches. Don't sketch on or dimension to their edges, which change or disappear when the fillet does.",["pm_modifier_reference"])
item(20,"Edit the original, don't patch it","If a hole needs more clearance, change the hole's own dimension (8 + 0.1) instead of adding a feature to fix it. The final tree tells one coherent story with no abandoned or suppressed attempts.",["pm_edit_original"])
item(21,"One solid body","No surface or extra bodies. Keep Merge result checked, including on lofts and sweeps.")
item(22,"Flex test your model","Double and halve each key parameter and confirm it rebuilds the way you intended. A model can rebuild with no errors and still be wrong.",["pm_flex_test"])

h2("5. A Clean, Readable Tree")
item(23,"Keep the default feature names","A well-built tree reads clearly as Boss-Extrude1, Cut-Extrude1, Fillet1. If a feature needs explaining, add a description and turn on <strong>Show Feature Descriptions</strong> so it appears next to the name. Folders are fine for grouping.")
item(24,"No unused sketches","Delete leftovers. Hide (don't delete) layout or reference sketches that drive other features.")
item(25,"Use the rollback bar","Drag it up to edit or insert features in the right place, then drag it back to the end. Don't delete and redo.",["pm_rollback_bar"])
item(26,"Assign the material and check mass","A wrong mass is the fastest way to catch a missing or wrong feature.")

h2("6. Variables and Configurations")
item(27,"Link every use of a global variable","Global variables hold the values a part is built around, such as a thickness, a clearance or a hole size. To use one, type <strong>=</strong> in the Modify box and pick the variable, so the box reads <strong>=\"YokeThickness\"</strong>. Then look for the <strong>&Sigma;</strong> in front of the dimension in the graphics area. No &Sigma; means no link.",["pm_global_link"],
     hint("A variable is only as reliable as its links.","Every dimension that carries the variable's design intent must be linked to it: an equals sign, the name in quotes, and a visible &Sigma; on the dimension. A dimension typed to the same number fails to update, and nothing warns you."))

body="\n".join(out)
open("canvas_body.html","w").write(body)
page=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>SolidWorks Part Modeling Dos and Don'ts</title>
<style>body{{font-family: "Lato", "Helvetica Neue", Helvetica, Arial, sans-serif; color:#2d3b45; max-width: 960px; margin: 24px auto; padding: 0 20px; line-height:1.5; font-size:16px}}
h1{{font-size:28px}} h2{{font-size:24px; border-bottom:1px solid #c7cdd1; padding-bottom:4px; margin-top:36px}} h3{{font-size:18px; margin:22px 0 4px}}</style></head>
<body><h1>SolidWorks Part Modeling Dos and Don'ts</h1>
{body}
</body></html>'''
open("index.html","w").write(page)
with open("alt_text.md","w") as f:
    f.write("# SolidWorks Part Modeling Dos and Don'ts, alt text\n\n| Image | Alt text |\n|---|---|\n")
    for k,v in ALT.items(): f.write(f"| {k} | {v} |\n")
assert "—" not in page and "–" not in page
print("ok", len(ALT), _n[0], "items")
