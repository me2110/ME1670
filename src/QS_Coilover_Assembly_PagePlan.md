---
status: plan agreed Nov 30 2026, captures and page build next
---

# QS Coilover: Assembly (page plan and capture list)

Follows `claude/ME1670_SW_Tutorial_Style_Guide.md` (feature-box layout). Mate icons come from the icon library (`claude/sw_icons_mates.py`). Relation icons are not used on this page, mates are not sketch relations.

## Decisions (Marty, Nov 30)
- Cylinder is placed first with the green check, so it sits on the assembly origin and is Fixed. Accepted as practical. The Another Way table shows mating the origin and planes instead (Dos and Don'ts item 1).
- Concentric on the nut is only for positioning. It is deleted after the Screw mate is added.
- Distance mate 150 runs from the front of the cylinder (next to the thread lead chamfer) to the flat back face of the nut.
- The rod rotates but cannot slide. One short mention, no special callout.
- No Plain White step in the student instructions. Plain White is capture prep only (viewport heads-up display, Apply Scene).
- Materials step comes after the parts are dragged in. Cylinder uses blue anodized aluminum and the Spring Seat uses chrome steel tinted charcoal. Both are appearances, not materials. The Preload Nut is red, a modification of the default blue anodized appearance saved in the part. Everything else stays default.
- The color step shows the appearance change once with a green drag arrow (same style as the Visualize tutorials), then a Try it note asks students to recolor their own parts before moving on.
- Balloon numbers: 1 Cylinder, 2 Rod, 3 Rod End, 4 Spring Seat, 5 Preload Nut, 6 Spring.
- BOM material for the Spring is SAE 9254 (matches the spring drawing note).
- Marty's assembly drawing is the full drawing at the top. Cropped image with BOM table below it: `QS_Coilover_Assembly_BOM.png`.

## Files and capture setup
- Build in a copy, `QS Coilover Assembly-Tutorial.SLDASM`, saved in Rebuild so the parts resolve. Never overwrite Marty's `QS Coilover Assembly.SLDASM`.
- Save Spring.SLDPRT first. It has unsaved config rename, material and scene changes. Preloaded is the active configuration.
- Parts in use: Cylinder, Rod, RodEnd, Spring Seat, Preload Nut, Spring (all `Rebuild/*.SLDPRT`).
- Plain White, triad off, Instant3D off, MMGS. Greenshot F8 into `Rebuild/claude`. File Explorer on screen for step 2.
- Marty opens SolidWorks. Never launch it with computer use. The SolidWorks MCP is for read-only checks only (components, mates, positions, mass). It is not used to build.
- Reference build (Marty's assembly) has 12 mates. Concentric 4, Coincident 4, Tangent 2, Screw 1 (3 mm per revolution), Distance 1 (150 mm). The tutorial build should end with Concentric 3 after the nut Concentric is deleted, 11 mates in all. Check this against Marty's tree before the page is final.

## Page order
1. Intro, two or three sentences on assemblies, with a link to the Assembly Dos and Don'ts page.
2. The full drawing with BOM.
3. The Build (h2). One figure, exploded view to assembled, in the five groups below. Needs an exploded view from Marty or a stage figure. Open.
4. Phase bands and feature boxes 1 to 14.
5. Final Check box.
6. Another Way table.

Result panel is the assembly after that step. The Drawing panel becomes "pick these", the faces, planes or axes highlighted. Pill on each box is gray "Mate" (gray "Place" for boxes 1 to 3).

## Boxes

### Phase: Place · Steps 1 to 3
1. **Place the Cylinder.** File > New > Assembly. In Begin Assembly, Browse to Cylinder, Open, then click the green check instead of clicking in empty space. Callout on the Fixed (f) tag in the tree.
2. **Drag in the rest.** Drag Rod, RodEnd, Spring Seat, Preload Nut and Spring from File Explorer into the open space. One line comparing it to dumping the box out before building. Mouse marker for the drag.
3. **Apply appearances.** Select a part, Appearances, pick the color. Worked example is the Preload Nut, blue anodized to red, with the green drag arrow. Cylinder blue anodized, Spring Seat chrome steel tinted charcoal. Try it, recolor your own parts before moving on, and how to get back on the path.

### Phase: Rod group · Steps 4 to 7
Hint on every mate box. Select faces, planes or axes, never edges. Edges break when a fillet or chamfer changes. Figure showing an edge pick circled in red.
4. **Rod to Cylinder.** Concentric. Rod cylindrical face to the cylinder bore face.
5. **Rod End to Rod.** Concentric, rod end bore face to rod cylindrical face. Coincident, flat bottom of the rod end bore to the end of the rod.
6. **Stop the twist.** Coincident between the Right Plane of the Rod End and the Right Plane of the Cylinder, picked from the fly-out FeatureManager tree. Show that dragging the rod end no longer twists it.
7. **Spring Seat to Rod End.** Concentric, then Coincident between the two mating faces.

### Phase: Preload nut · Steps 8 to 12
8. **Orient the nut.** Flat side faces away from the rod end (toward the eye end). Concentric to the cylinder. Mate alignment toggle (Aligned or Anti-Aligned) shown if it flips. Note this Concentric is temporary.
9. **Clear the threads.** View > Display > Section View (or Section View on the heads-up toolbar), zoom in, drag the nut so the threads do not intersect.
10. **Screw mate.** Mechanical mate, Screw, Distance/revolution 3 mm, same faces as the Concentric. Then delete the nut Concentric. Hint, why: Screw already includes concentric.
11. **Feed the nut.** Drag or rotate the nut and watch it travel along the cylinder. Stop near 150 mm, toward the eye end.
12. **Lock the distance.** Distance mate 150 mm, cylinder front face next to the thread lead chamfer to the nut flat back face. Measure check.

### Phase: Spring · Steps 13 to 14
13. **Spring to the rod axis.** View > Hide/Show > Temporary Axes. Expand the Spring in the tree, select Sketch1 (the sweep path, the same sketch the configurations drive). Coincident to the Rod temporary axis.
14. **Flats to the seats.** Two Tangent mates. Spring end flat (the 140 degree section) to the small flat on the Spring Seat, then the other end flat to the small flat on the Preload Nut.

### Final Check
15. Click the Spring, change configuration (Compressed 160, Preloaded 260, Uncompressed 280). The whole assembly length changes. Measure overall length for each. Then Interference Detection. Mates folder check. No mass check needed beyond reading Mass Properties for the assembly if Marty wants one.

## Tools taught earlier in the series (do not re-teach in full)
Section pictures, plane selection, tree fly-out are new here. Concentric as a sketch relation is taught in the Cylinder page, mates are new on this page, so the first appearance of each mate type gets full clicks (Concentric, Coincident, Screw, Tangent, Distance).

## Another Way table
- Anchor the base part with mates to the assembly origin and planes instead of Fix.
- Mate the Spring Seat to the Cylinder rather than chaining it through the Rod End (Dos and Don'ts, mate chain).
- Use a Coincident between the rod and cylinder axes instead of Concentric.

## Open
- Exploded view for The Build (Marty or stage figure).
- Mate counts check against Marty's tree.
- Alt text for every figure, then the page build and review artifact.
