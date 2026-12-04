# SolidWorks Part Modeling Dos and Don'ts (DRAFT v3)

Replaces the Good Design Practices for Solid Modeling page. Built on the Parametric CAD Flowchart and the Systematic Sketch Simplification Strategy. Each item has a figure idea for a do/don't vector pair.

The thread through the whole page is **design intent**. Every choice answers one question. When this part changes, what should move and what should stay put?

## 1. Plan before you click

1. **Step one. Don't panic!** Find the simple prism or cylinder at the core of the part and model that first. Mentally strip off fillets, chamfers, holes, threads, drafts and shells to find it.
   Figure A. A rocket with fins, nose cone and nozzle, fading down to a plain cylinder labeled "Feature 1."
   Figure B. A plumbing elbow with flanges, threads and bolt holes peeling away in layers to leave a simple quarter torus.
2. **Dimension what matters, starting with the origin.** Place the origin and first dimensions on the features that define the part's function. A symmetric part gets its origin in the middle. A part that bolts to a face gets its origin on that face.
   Figure. Symmetric bracket with the origin at a corner (every feature needs a half-width offset) vs. origin at the center (symmetry does the work).
3. **Build symmetry and repetition in with features.** Mid Plane extrudes, feature mirrors about the default planes, and patterns with spacing tied to a dimension. Feature mirrors beat sketch mirrors because the sketch stays simple and one original drives every copy.
   Figure. A sketch-mirrored profile (twice the entities and relations) vs. half the profile extruded and mirrored as a feature.

## 2. Sketches

4. **Fully define every sketch, related to the origin.** All black, no (-) in the tree. A sketch can be fully defined internally and still float. Never use Fix relations or arbitrary dimensions just to turn it black.
   Figure. A rectangle at an angle with all its internal dimensions, still blue, with faded ghost copies showing it can slide and rotate.
5. **Keep sketches stupid simple.** Squares, rectangles, circles and slots, not compound shapes. If it takes more than a few dimensions to fully define, split it into more features. Splines get as few points as possible, tied to existing geometry.
   Figure A (for humans). One monster sketch with 15 dimensions vs. the same part as three sketches with 3 or 4 each.
   Figure B (for the CAD kernel). One relation breaks in a complex sketch and red and yellow flags cascade through it and every downstream feature, with no sign of which relation started it. The simple-sketch version flags exactly one sketch with one obvious problem.
6. **Define sketches in priority order.**
   1. Reference existing geometry (Convert Entities, linked or global parameters).
   2. Add meaningful relations (horizontal/vertical, tangent, parallel, equal, symmetric).
   3. Add named parameters for values that will be reused (a bearing clearance, a wall thickness).
   4. Last, add static dimensions for values used only in this feature.
   Figure. Four-step strip of the same sketch, with the dimension count dropping because references and relations did the work. Inset: two matching 20 mm dimensions on a slot vs. one dimension plus Equal.
7. **One enclosed region per sketch, and nothing extra.** No overlapping regions (concentric circles forming one ring are the exception). Trim overlaps or set them to construction. Every entity either encloses the region or is reference geometry.
   Figure A. Keep the existing nut_overlap_regions.png.
   Figure B. A square and a circle overlapping, making three regions, with all 7 possible combinations shown as small shaded thumbnails. "One sketch, seven possible solids. Which one did you mean?"
8. **Only use Smart Dimensions.** Never type sizes into the parameter boxes in the PropertyManager on the left. Those set the size once and drive nothing.
   Figure. A circle sized to 20 in the PropertyManager box (no dimension, still blue) vs. a Ø20 Smart Dimension (black, editable).
9. **Pick planes in order.** Default planes, then flat faces of the model, then new reference planes only when needed.
10. **Fix errors where they start.** Yellow or red in a sketch or the tree means something conflicts. Find the cause instead of deleting things until it goes away, and never build new features on top of a flag.

## 3. Dimensions and model data

11. **Dimension the way the part works.** Locate a hole from the face that locates the mating part, not from the nearest edge. Baseline from that datum instead of chaining.
    Figure. Plate with holes dimensioned from a random edge vs. from the functional datum. The plate grows and only one version keeps the holes where they belong.
12. **Don't dimension just to turn it black.** Every dimension should answer "if I change this number, what should happen?"
    Figure. Two fully defined sketches, same shape. Change one value in each and show the results side by side.
13. **Enter shared values once, then reference them.** Wall thickness, envelope size, clearances, a pin and its hole. Use global variables, linked values or relations. Change it once, it changes everywhere.
    Figure. Pin and hole with a linked value chain icon, both updating together.
14. **Diameters for round things.** Dimension revolve profiles to the centerline as diameters so the values match the drawing.
15. **Build manufacturing into the model.** Clearances and features required by the process and material are part of the model data (links to the 3D Printing Design Rules).

## 4. Features

16. **Overshoot, don't just touch.** Bosses that join extend well into the existing solid. Cuts extend past the part, with Through All for through holes. Choose end conditions that carry intent (Up To Surface, Through All, Mid Plane) over a blind depth that happens to match today.
    Figure A. Boss stopping exactly at a curved face leaves a sliver gap after a change vs. boss running into the solid.
    Figure B. Cut ending on the edge leaves a thin skin after the part grows vs. oversize cut that still clears.
17. **Simple features first.** Extrude, revolve, fillet, chamfer and combine unless the shape truly needs a loft, sweep or surfaces. Use Hole Wizard for standard holes.
18. **One sketch per feature.** Don't share a sketch to drive several features.
19. **Modifiers last, and never referenced.** Fillets and chamfers are features near the end of the tree, not part of sketches. Don't sketch on or dimension to their edges, which come and go.
20. **Edit the original, don't patch it.** If a hole needs more clearance, change the hole's own dimension (A + 0.1 mm), not a Move Face or offset on top. The final tree tells one coherent story with no abandoned or suppressed attempts.
    Figure. Tree with Hole then Move Face "fix" vs. one Hole with an edited dimension.
21. **One solid body.** No surface or extra bodies. Keep Merge result checked, including on lofts and sweeps.
22. **Flex test your model.** Double and halve each key parameter and confirm it rebuilds the way you intended.
    Figure. Good and bad models each flexed at 50%, 100% and 200%. The bad one breaks or distorts.

## 5. A clean, readable tree

23. **Keep the default feature names.** If a feature needs explaining, add a description and turn on Show Feature Descriptions so it appears next to the name. Folders are fine for grouping.
24. **No unused sketches.** Delete leftovers. Hide (don't delete) layout or reference sketches that drive other features.
25. **Use the rollback bar** to edit or insert features. Don't delete and redo.
26. **Assign the material and check mass.** A wrong mass is the fastest way to catch a missing or wrong feature.
