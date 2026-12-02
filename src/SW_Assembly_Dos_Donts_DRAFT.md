# SolidWorks Assembly Dos and Don'ts (DRAFT v8, matches the published page)

Built page: claude/SW_Assembly_Dos_Donts_canvas.html, script claude/asm_make_page.py, figures claude/asm_figs.py.

1. **Anchor the base part to the assembly planes.** Mate the first component's Front, Top and Right planes to the assembly's planes, or its origin to the assembly origin. That fully defines it with no Fix needed, and you can move it later by editing a mate.
   Figures: asm_anchor

2. **Mate to planes first.** Use each part's Front, Top and Right planes, its origin and temporary axes whenever you can. They are built into every part and can't be broken by feature changes. Faces and edges can disappear when a feature is edited or remade. This is why the best practice is to put the origin where the function is. A shaft built on its origin lines up with a bore by mating two planes.
   Figures: asm_plane_mates

3. **Plane mates in practice.** The CSWA chain is the classic example: three copies of one link, mated plane to plane. A to B, then B to A. Link 2's Top plane goes on Link 1's Front plane, then Link 3's Front plane goes on Link 2's Top plane, which turns each link 90° from the last. An Angle mate between Right planes bends the chain (30° down, then 30° back up), and a reference point at each end of the link locates the next one. Nothing references a curved face, so the chain survives any change to the link.
   Figures: asm_chain

4. **Temporary axes for round features.** Every cylindrical face has a temporary axis (View, Hide/Show, Temporary Axes). Mating axis to axis with Coincident lines up a shaft and a hole like Concentric does, and it is robust to common changes such as changing the shaft size or adding a step or key to the shaft. Remaking the feature itself can still break it. An axis can change direction after an edit, which may turn a part around, but the mate usually won't break. Flip it back with Mate Alignment.
   Figures: asm_temp_axes

5. **Fully define everything except the motion you want.** No component should show (-) unless it is meant to move. A moving part keeps exactly the degrees of freedom the mechanism needs, and no more.
   Figures: asm_dof

6. **Mate to something stable, not in a long chain.** Mate components to the base part, the assembly planes or a key subassembly. In a chain where each part mates only to the one before it, one broken mate drags everything after it. A bolted joint is a common trap: mate the bolt, washer and nut to the base plate's hole and faces, not to each other.
   Figures: asm_mate_chain

7. **Use the simplest mate that does the job.** Coincident, Concentric, Parallel, Distance and Angle cover most assemblies. Use advanced and mechanical mates (Limit, Gear, Slot) only when the design calls for them.

8. **Know the four ways a mate can land.** Most mates have two toggles in the PropertyManager, Flip Dimension and Mate Alignment (Aligned or Anti-Aligned). Together they give four possible results for the same value. When a part snaps into the wrong orientation, try these before adding or deleting mates.
   Figures: asm_mate_flip

9. **Mate gears by pitch diameter.** Gears mesh at their pitch circles, not at their outside diameter. Space the axes at half the sum of the pitch diameters, and set the Gear mate ratio from pitch diameters or tooth counts. SolidWorks fills in the ratio from the faces you click, so clicking the outside faces gives a ratio that is slightly off. A construction circle at the pitch diameter in each gear part gives you the right edge to pick.
   Figures: asm_gear_pitch

10. **Use Width mates to keep clearances centered.** Models usually start at nominal size, tab and slot both 10. When you open the slot for printing clearance, a Coincident mate to one wall keeps the tab against that wall and puts all the clearance on the other side. A Width mate between the tab's two faces and the slot's two faces keeps the tab centered, so the clearance splits evenly and stays that way at any size.
   Figures: asm_width_mate

11. **No redundant or conflicting mates.** Each mate removes degrees of freedom once. Duplicates make the assembly over defined and fragile. Fix mate errors as soon as they appear, and never suppress a mate to hide a conflict.
   Figures: asm_redundant

12. **Use subassemblies for things that move or ship together.** The coilover is a subassembly inside the suspension. Make it Flexible when its internal motion needs to work in the top-level assembly.
   Figures: asm_subassemblies

13. **Pattern and mirror components instead of mating each copy.** Mate one component, then pattern it from the part's own feature pattern. When the hole count changes, the components follow.
   Figures: asm_pattern_components

14. **Copy with Mates for repeated subassemblies.** When copies don't follow a feature pattern in a part, mate one, then use Copy with Mates (Insert, Copy with Mates). SolidWorks walks through each mate of the original and asks only for the new references, so every copy is fully defined the same way. It works on whole subassemblies, such as a motor with its wire and retainer plate.
   Figures: asm_copy_with_mates

15. **Build parts on their own first.** Model parts bottom-up by default. Only reference other parts (in-context, top-down) when a dimension truly depends on a mating part, and do it on purpose.
   Figures: asm_in_context_move,asm_in_context

16. **Test it before you trust it.** Drag moving parts through their full range, then run Interference Detection. An assembly that only looks right in one position isn't done.
   Figures: asm_motion_test

17. **Make sure it can actually go together.** Everything works in SolidWorks. Mates let parts pass through each other, so an assembly can look perfect and still be impossible to build. Plan the assembly order while you model, and split a part when nothing else works.
   Figures: pm_impossible_assembly

18. **Pack and Go, then zip it.** An assembly file only points to its parts. If a part lives somewhere else, like a McMaster download still sitting in your Downloads folder, it goes missing the moment the assembly opens on another computer. Use File, Pack and Go to copy the assembly and every file it references into one folder, then zip that folder (Pack and Go can also save straight to a zip) before you email it, upload it or move it.
   Figures: asm_pack_and_go

19. **Extract zipped assemblies before you open them.** Windows lets you double-click into a zip and open a file, but SolidWorks only gets a temporary copy of that one file. It can't find the other parts, and anything you save is lost. Right-click the zip, choose Extract All, then open the assembly from the extracted folder.
   Figures: asm_extract_zip
