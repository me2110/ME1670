"""Builds the Introduction to Mates page: canvas_body.html, index.html (preview) and alt_text.md. Run in a folder holding the mates_*.png figures."""
import struct, html
ALT={
"mates_dof_six":"A blue block at the center of three colored axes. Straight double arrows along X, Y and Z show the three slides and curved arrows around each axis show the three turns. Six tiles on the right list Slide X, Slide Y, Slide Z, Turn X, Turn Y and Turn Z.",
"mates_dof_budget":"Four views of a block in the corner of a floor and two walls. With no mates the block floats, tilted, with 6 free motions. A Coincident mate to the floor leaves 3 (slide X, slide Z, turn Y). A Coincident mate to the side wall leaves 1 (slide Z). A third Coincident mate to the back wall leaves 0. Rows of six dots under each view show 0, 3, 5 and 6 degrees of freedom removed.",
"mates_summary":"A table of the nine standard mates. Each row has six dots, filled to show how many degrees of freedom the mate removes, plus a short note. Coincident 3, Parallel 2, Perpendicular 1, Tangent 2, Concentric 4, Lock 6, Distance 3, Angle 1, Width 3.",
"mates_coincident":"Coincident card. Before, a tilted block floats above a plate with the block's bottom face and the plate's top face selected. After, the block sits flat on the plate, still at its old position and turn. Six tiles show Slide Y, Turn X and Turn Z removed, so 3 of 6. Uses shown, face to face on a bracket and plate (removes 3), axis to axis on a bolt and hole (removes 4), and origin to origin on a block and plate (removes 3).",
"mates_parallel":"Parallel card. Before, a block tilts above a plate with the two top faces selected. After, the block is level at the same height and place. Turn X and Turn Z are removed, so 2 of 6. Uses shown, a lid held parallel to a base, a slider kept square to a guide rail, and two parallel shafts, each removing 2.",
"mates_perpendicular":"Perpendicular card. Before, a thin panel leans over a plate. After, the panel stands square to the plate at the same height and place. Only Turn Z is removed, so 1 of 6. Uses shown, a rib standing on a base (removes 1), a shaft standing up from a face (removes 2), and two arms at a right angle (removes 1).",
"mates_tangent":"Tangent card. Before, a cylinder floats above a plate with its axis pitched up. After, it rests on the plate with a line of contact. Slide Y and Turn X are removed, so 2 of 6. Uses shown, a wheel on a track (removes 2), a ball on a surface (removes 1), and two touching rollers (removes 2).",
"mates_concentric":"Concentric card. Before, a bolt floats beside and tilted from a hole in a block. After, the bolt is lined up on the hole's axis, a blue dash-dot line. Slide X, Slide Z, Turn X and Turn Z are removed, so 4 of 6. Slide Y and Turn Y stay free. Uses shown, a bolt in a hole, a shaft through a bearing, and a wheel on an axle, each removing 4.",
"mates_lock":"Lock card. Before, dragging a block that floats tilted over a plate moves only the block, and the plate stays. After the mate, dragging it moves the block and the plate together with nothing changing between them. All six tiles are removed, 6 of 6. Uses shown, a motor held to a bracket, a pressed or glued pin in a part, and two parts that only ride together, which is not the same as Fix.",
"mates_distance":"Distance card. Before, a tilted block floats high above a plate with the block's bottom face and the plate's top face selected. After, the block is level with a 12 gap. Slide Y, Turn X and Turn Z are removed, so 3 of 6. Uses shown, a 0.3 clearance gap, a part placed 25 from an edge, and two plates spaced 20 apart on standoffs, each removing 3.",
"mates_angle":"Angle card. Before, a flap hinged at the edge of a plate stands at 70 degrees. After, it is at 30 degrees. Only the tilt that changes the angle is removed, so 1 of 6. The slides, the swing about Y and the spin on the leaf stay free. Uses shown, a lid opened to a set angle, a bend between two links, and a tilted ramp, each removing 1.",
"mates_width":"Width card. Before, a tab sits off center and turned in a slot, with the tab's two faces and the slot's two walls selected. After, the tab is centered with equal gaps. Slide X, Turn Y and Turn Z are removed, so 3 of 6. Uses shown, a tab in a slot, a plate between two brackets, and a rod between two guide rails, each removing 3.",
"mates_screw":"Screw card. Before, a hex nut floats tilted beside a threaded rod standing on a plate, with the nut's bore and the rod's face selected. After, the nut is on the rod's axis, a blue dash-dot line, with a blue helix arrow showing that it turns and moves along the axis together. Slide X, Slide Z, Turn X and Turn Z are removed, and Slide Y and Turn Y are tied to each other, so 5 of 6 with one motion left. Uses shown, a nut on a bolt, a lead screw that drives a carriage, and a preload nut on a coilover body at 3 mm per turn.",
"mates_edge_tip":"Two views of a block on a plate. Avoid, the block is mated by its bottom edge to the plate's top face and tips up on that edge, with a red arrow showing it can still tip. Preferred, the block's bottom face is mated to the plate's top face and it sits flat.",
"mates_edge_chamfer":"Two panels, each with a bolt in a plate's hole before and after a chamfer is added to the hole. Avoid, the bolt is mated to the hole's top edge. After the chamfer the edge is gone, the bolt turns red and a Mate error note says the selected edge no longer exists. Preferred, the bolt is mated to the hole's face. After the chamfer the face is still there and the note says Mate holds.",
"mates_alignment":"A grid of four views of block B and plate A with black arrows showing which way each selected face points. Top row, B's bottom face to A's top face. Anti-Aligned puts B on top of A. Aligned flips B so it lands inside A, outlined in red. Bottom row, B's top face to A's top face. Anti-Aligned puts B upside down on top of A. Aligned plugs B flush into a pocket in A.",
}
def size(n):
    d=open(n+".png","rb").read(24); w,h=struct.unpack(">II",d[16:24]); return w,h
def img(n):
    w,h=size(n); H=round(900*h/w)
    return f'<p style="margin: 6px 0 18px 0;"><img src="images/{n}.png" alt="{html.escape(ALT[n],quote=True)}" width="900" height="{H}" style="max-width: 100%; height: auto; border: 1px solid #d0d0d0;" /></p>'
ASM=lambda t: f'<a href="$WIKI_REFERENCE$/pages/solidworks-assembly-dos-and-donts">{t}</a>'
def tip(t): return f'<div style="border-left: 6px solid #1f5fbf; padding: 8px 14px; background-color: #E8F0FB; margin-bottom: 18px;"><p style="margin: 0;"><strong>Pro tip.</strong> {t}</p></div>'
out=[]; p=lambda t: out.append(f"<p>{t}</p>"); h2=lambda t: out.append(f"<h2>{t}</h2>"); h3=lambda t: out.append(f"<h3>{t}</h3>")
out.append("<h1>Introduction to Mates</h1>")  # preview only, stripped from canvas_body
p("A mate tells SolidWorks how two parts relate. Each mate takes away some of the ways a part can move. Once you know what each one removes, you can predict what an assembly will do before you drag anything.")
h2("1. Degrees of freedom")
p("A part that is not mated or fixed can move in six ways. It can slide along X, Y and Z and turn around X, Y and Z. These are its <strong>degrees of freedom</strong>. In the FeatureManager tree, a (-) in front of a component name means it still has some left. A (f) means it is fixed.")
out.append(img("mates_dof_six"))
p("Mates remove only the motion that is still free. The second face mate below removes 2, not 3, because the first one already stopped the block from tipping. Three Coincident mates take the block to zero, which is called fully defined.")
out.append(img("mates_dof_budget"))
p("Your goal is a part with none left, or exactly the motion the mechanism needs. A hinge leaf should turn and do nothing else. A bolt in a hole can spin and that is usually fine.")
h2("2. The standard mates")
p("These nine cover most assemblies. Each card below shows the part before and after the mate, which motions are removed, and where you will use it. The mated part keeps every motion the mate does not remove, so in the After views it stays at its old position and turn.")
p("The axes in the cards are the assembly's X, Y and Z. A different orientation changes which axes are listed, but not how many motions are removed.")
out.append(img("mates_summary"))
cards=[("Coincident","mates_coincident","Makes two entities share the same place. Faces become the same plane, axes become the same line, and points become the same point. It is the mate you will use most.","Face to face removes 3. Axis to axis removes 4, because a line has fewer ways to move. Point to point removes only the 3 slides, so the part can still turn."),
("Parallel","mates_parallel","Keeps two faces or two axes pointing the same direction. It sets direction and nothing else, so it does not control the gap or the position.",None),
("Perpendicular","mates_perpendicular","Holds two entities at 90 degrees. It removes only one turn, so the part keeps its slides and its other turns.","Perpendicular is the same as an Angle mate set to 90 degrees."),
("Tangent","mates_tangent","Makes a curved face touch another face without crossing it. It closes the gap between them but leaves the part free to roll and slide.",None),
("Concentric","mates_concentric","Lines up the axes of two round faces. It leaves the part free to slide along the axis and spin around it, so you usually add a Coincident mate to stop the slide.",None),
("Lock","mates_lock","Freezes two parts where they are, in both position and orientation. Nothing moves between them, but the pair can still move together in the assembly.","Lock hides your design intent, so use a real mate when you can. Lock is also not the same as Fix, which holds a part in space."),
("Distance","mates_distance","Holds two faces apart by a value you choose. It forces the faces to be parallel, so it removes the same 3 as Coincident, with a gap you can edit any time.","Distance and Angle use the Flip Dimension and alignment toggles in section 3. If the part lands on the wrong side, flip before you change the value."),
("Angle","mates_angle","Holds two faces at an angle you choose. It removes only the tilt that would change the angle.","In the card, Slide X, Y and Z stay free, so the flap can slide anywhere. Add Coincident or Concentric mates to place it."),
("Width","mates_width","Centers a tab between the two walls of a slot. It is the same as a Coincident mate between the tab's center plane and the slot's center plane.","Width is under the Advanced mates in the Mate PropertyManager. It keeps clearance split evenly at any size. See the "+ASM("SolidWorks Assembly Dos and Don'ts")+" page.")]
for nm,fig,t1,t2 in cards:
    h3(nm); p(t1); out.append(img(fig))
    if t2: p(t2)
h3("Screw, a mechanical mate")
p("Screw works like a nut on a thread. It lines up the two axes the way Concentric does, then ties the last slide to the last turn, so turning the part moves it along the axis by the pitch you enter. One motion is left, a turn and a slide together.")
out.append(img("mates_screw"))
p("Screw is under the Mechanical mates in the Mate PropertyManager. Enter Distance/revolution, the thread pitch, such as 3 mm for an M54 x 3 thread. Concentric alone would let the nut slide straight off the thread.")
h2("3. Best practices")
h3("Select faces, not edges")
p("Faces give you more control and last longer. A face mate removes 3 in one step. An edge on a face removes only 2, so the part can still pivot on that edge. Edges are also tiny targets, and any feature that touches an edge can replace it.")
out.append(img("mates_edge_tip"))
out.append(img("mates_edge_chamfer"))
out.append(tip("If the face you need is hidden, right-click and choose Select Other, then pick it from the list. Don't settle for an edge because it is easier to click."))
h3("Planes, origins and axes before faces")
p("The best references are the ones that cannot be edited away. Use each part's own planes, origin and temporary axes first, then faces, then edges and vertices only when nothing else works. The "+ASM("SolidWorks Assembly Dos and Don'ts")+" page shows why.")
h3("Check which way the faces point")
p("Most mates have an Aligned and Anti-Aligned toggle. It decides whether the two selected faces point the same way or opposite ways. When a part flips, lands inside another part or ends up upside down, try the toggle before you add or delete mates.")
out.append(img("mates_alignment"))
h3("Use the simplest mate, and pair them")
p("Most joints are two or three simple mates. Look at what the mechanism needs to do, then remove exactly that much.")
rows=[("Bolt in a hole","Concentric, then Coincident (head to surface)","It can still spin"),("Hinge leaf on a pin","Concentric, then Coincident (knuckle ends)","It can still turn"),("Slider in a slot","Coincident (bottom), then Width","It can still slide along the slot"),("Block in a corner","Three Coincident mates","Fully defined")]
t='<table style="border-collapse: collapse; width: 100%; margin-bottom: 18px;"><tr>'+"".join(f'<th style="text-align: left; border: 1px solid #d0d0d0; padding: 6px 10px; background-color: #f3f5f7;">{h}</th>' for h in ("Joint","Mates","What is left"))+"</tr>"
for r in rows: t+="<tr>"+"".join(f'<td style="border: 1px solid #d0d0d0; padding: 6px 10px;">{c}</td>' for c in r)+"</tr>"
out.append(t+"</table>")
h3("Test by dragging")
p("After you add mates, drag each part. If it moves in a way the real part could not, a degree of freedom is left. If it will not move at all when it should, you have removed too many. A part should show (-) only when it is meant to move. Avoid duplicate mates that repeat each other, and fix errors as soon as they appear.")
p("Gear, Slot, Hinge, Rack Pinion, Universal Joint and the Limit mates are not covered here. They build on the same idea of removing motion, and you will meet them when a design calls for them.")
body="\n".join(out)
open("canvas_body.html","w").write(body.replace("<h1>Introduction to Mates</h1>\n",""))
open("index.html","w").write('<!DOCTYPE html><html><head><meta charset="utf-8"><title>Introduction to Mates</title><style>body{font-family:Roboto,Arial,sans-serif;max-width:940px;margin:24px auto;line-height:1.5;color:#1a1a1a}</style></head><body>'+body+"</body></html>")
open("alt_text.md","w").write("# Introduction to Mates, alt text\n\n"+"\n\n".join(f"**{k}.png**\n{v}" for k,v in ALT.items())+"\n")
print("ok",len(body))
