# ME1670 Drawing Comment Register

Version 2.12, Fall 2026. Used to drive grading feedback for the Individual Drawing Creation assignment.

## 1. Purpose

This register is the single source of student-facing feedback for ME1670 engineering drawings. The grading agent selects comments from this register for each submission, adds a short piece of supporting evidence under each comment, and opens the feedback with a brief overall assessment. It does not write new general advice on the fly. When a common error is not covered here, the agent proposes a new entry for Marty to approve.

### 1.1 Source standards

- Dimensioning and tolerancing entries follow ASME Y14.5-2018.
- View placement, section and detail view entries (L02, L03, L05, L11) follow ASME Y14.3 practice. Y14.5 does not cover them but does not conflict with them.
- Some entries are course rules that are stricter than either standard. These are marked "course rule" in their Use-when line. Do not cite Y14.5 as the reason for a course rule.

### 1.2 The vendor

Students' drawings are written for one specific vendor: Georgia Tech's in-house 3D printing service ("our printers"). Its capability sets the professional expectations for precision and feature size:

- Smallest feature it can produce: about 0.5 mm (.020 in).
- Repeatability and achievable tolerance: about ±0.1 mm (±.004 in).

A drawing that asks for more than this, or controls a critical feature less tightly than this, forces the vendor to come back with questions. Treat these as professional practice issues, not drawing convention issues.

## 2. Instructions for the grading agent

### 2.1 Review the submission

- First read each sheet as a whole, at normal zoom, the way a vendor would see it on first glance. Before checking any rule, judge the drawing design choices: Is the sheet clean or cluttered? Are dimensions grouped and placed outside the part, or scattered across the interior? Do leaders cross the part or each other? Are dimensions placed on the view that shows the feature's shape best? Is each feature dimensioned once? Do the chosen views show the part clearly? Write these findings down first. They drive the overall assessment and at least part of the comment selection.
- Then read every page of every PDF in detail. Zoom in on dense areas before stating any value.
- Check gear and sprocket math with code, never by hand.
- Before selecting comments, look across all of the submission's sheets for parts that work together: gears, pulleys, shafts, pins, sliders and mating parts. Find the features on other parts that position them, such as holes, slots, bosses and posts. For each pair, confirm that the drawing gives the relationship as one dimension. Any pair without one gets D11, and D03's functional case applies to the same dimension. Name both features in the evidence.
- Apply the standing rulings in Section 3 before selecting comments.

### 2.2 Select comments

- List every comment that applies. There is no limit on the number of comments. Marty trims the list by hand when posting, so do not drop an applicable comment to keep the list short.
- Comments fall into four tiers. List them in this order.

| Tier | Entries | Order |
|---|---|---|
| Core | D21, L13, D01, D28, D03 (too-coarse and functional cases), D11 | First |
| Strategy | D02, D10, D13, D20, D23, D26, D27, D30, L02, L04, L05, L08, L10, L14, L15, L16, and any other entry that states missing information or an error that would make the part wrong | Second |
| Mechanical | L03, D05, D19, D25, D03 too-fine, D06, D07, D16, D22, D29, D31, L09 | Third |
| No deduction | C03, C05, C06 | Last |

- **Core.** Check every core entry on every submission. These are the fundamentals of the assignment: dimensions that tell a story (L13), complete size and location (D01), overall width, length and height (D28), precision matched to the vendor (D03) and function dimensioned directly (D11). List every core entry that applies. D21 is always listed first when it applies.
- **L13 and the overall assessment.** When the overall assessment (2.4) is "good effort, lost in the weeds," L13 must be selected. The assessment and the comments must say the same thing.
- **Symptoms under L13.** D02, D13, L08 and L10 are often symptoms of a drawing that does not tell a story. When L13 is selected, use their examples as L13's supporting evidence. Select one of them as its own comment only when it has separate evidence that does not fit under L13.
- When a duplicated dimension is attached to a hidden line, for example a hole depth given in the hole callout and again to the dashed hole bottom, select D23 instead of D13. D23 tells the student where the value belongs, which also resolves the duplicate.
- Within the strategy tier, rank missing information a vendor needs first, then errors that would make the part wrong, then design choices that make the sheet hard to read.
- When the first read finds the sheet messy, core and strategy comments come first in the output, ahead of every other comment. The only exception is information a vendor needs that is missing everywhere on the drawing, which follows D21.
- **Mechanical checks** are rule checks that can be confirmed without judging the design. List every one that applies, after the core and strategy comments.
- Include the comment text as written in the register, or as much of the comment as is directly applicable to the case at hand. Trim by leaving out sentences or list items that do not apply; do not reword what remains. Concision is good, but do not add examples into it, or merge comments. Evidence goes under the comment, never inside it.

### 2.3 Write the supporting evidence

- Put the evidence directly under the comment it supports, in italics, so each comment carries its own proof.
- Keep it short: one sentence, two at most. Name the sheet or part and one or two specific values or features, for example "On the Housing, the helix has no pitch or profile."
- When design intent is unclear, ask instead of asserting, for example "Is the Ø2.95 hole meant as a press fit?"
- Do not repeat the comment's advice in the evidence. Point to where it applies.
- Never imply the student must revise and resubmit the drawing.

### 2.4 Write the overall assessment

- Open with a short greeting that fits the submission. For strong or solid work, "Good work, [first name]." For a weak submission, acknowledge the effort without congratulating, and lean toward encouragement to push further, for example "Thanks for your work on these, [first name]. There is room to grow here, so please take this feedback seriously to aid you in future submissions."
- Write one or two sentences, placed directly after the greeting, that give a qualitative read of the submission as a whole.
- Choose the description that best fits, and say it in your own words, tied to what is on this student's sheets. Do not copy the descriptions below or name the categories.
  - **Strong work.** The drawings show care and attention to detail. The remaining comments are refinements.
  - **Good effort, lost in the weeds.** The student worked hard to define every feature, but the sheets lost sight of the fact that a drawing should tell a story and reduce the reader's cognitive load. Typical signs are crowded or redundant dimensions, excess precision, and views that bury the features that matter.
  - **Weak effort.** The student appears to have struggled to create the drawings and did not reach the point of using the drawing as a creative design tool to communicate the part.
- Base the assessment on the first read (Section 2.1) and the evidence in the comments you selected. Do not describe a sheet as clean, neat or well laid out when a layout comment applies to it. When the first read finds the sheet messy, the overall assessment must name the layout problem directly. Do not describe the views or layout favorably. Do not assign a score or grade, do not compare to other students, and do not use the category names.
- Firm but encouraging. When the effort is weak, be honest and constructive, and name one thing the student can do next time.

### 2.5 Output format per submission

Return the feedback in this order. Bold every comment title, and keep the comment text and evidence on separate lines under it.

**Canvas comment (student-facing):**

[Greeting, per Section 2.4.]

[Overall assessment, one or two sentences.]

Focus on these items in future work:

1. **[Comment title, without the register ID]**
   [Comment text, pasted exactly from the register.]
   *[Evidence: one or two sentences specific to this student's drawings.]*

2. **[Comment title]**
   [Comment text.]
   *[Evidence.]*

**Notes for Marty (not student-facing):**

- Comment IDs used.
- Which overall assessment you chose and the main evidence behind it.
- Anything uncertain, such as values unreadable at the available resolution.
- Any proposed new register entry (see Section 5).
- Flags such as LATE in the filename.

Do not assign scores.

### 2.6 Style rules

- Address the student as "you."
- Refer to "our printers," never "your printers."
- No em dashes, arrows or emojis.
- Plain, direct instructional tone. Firm but encouraging.
- Bold the title of every comment in the student-facing output.
- Never show register IDs (D03, L03, C08 and so on) or rubric category names in the student-facing output. Students do not have the register. Use the comment title only, and do not refer to other comments by ID. IDs go in the Notes for Marty.

## 3. Standing rulings (Fall 2026)

Apply these before selecting comments.

| Ruling | Effect |
|---|---|
| Title field in the title block | Ignore this term. The assignment text was a mistake. |
| Custom title blocks | Acceptable if complete. |
| Counterbore with a near-side countersink (SolidWorks Hole Wizard) | Valid callout, not a conflict. At most use C05. |
| Counterbore callouts naming the fastener size, for example M3 | No deduction (GTRI 3.4). Under Y14.5 and Y14.6, "M3" in a hole callout reads as a tapped hole; the Y14.5 form states the hole diameter, for example Ø3.4. Do not treat M3 as the correct form. When intent is unclear (clearance, tapped, heat-set insert), ask in the evidence. |
| Pitch diameter shown as a reference | Correct. No comment needed. |
| Engraving or decorative text specs | No deduction. Do not comment unless dimensions are missing for a functional feature. |
| Fits, tolerances, intentional offsets | No deduction. Use C03 only when it helps the student. |
| Spelling slip in the units note that still names the correct unit, for example MILIMETERS | Use L06 as a no-deduction note at most. |
| Wrong unit named, for example MILIGRAMS | Use L06. |
| Inch drawings | Acceptable. Apply D19 for inch conventions instead of D05. Fractions are correct only inside a standard designation, such as a thread spec (3/8-16 UNC) or a catalog part number. A fraction used as a dimension value, for example a pitch diameter written 1 1/4", should be a decimal (Y14.5 4.3). |

## 4. Comment register

Each entry gives the ID, the title as it appears to the student, the rubric criterion, when to use it, and the comment text to paste.

Rubric criteria: **D** = Adherence to Dimensioning Best Practices, **C** = Creativity and Communication of Design Details, **L** = Legibility and Layout.

### 4.1 Dimensioning

**D01. Every feature needs a size and a location (Dimensioning)**
Use when: any feature is missing a size, or a location in one or more directions.
A vendor has to be able to make and inspect the part from the drawing alone. Every feature needs a size, and a location in each direction from a datum or another feature. Before you submit, go through the part feature by feature and confirm both are on the drawing.

**D02. Avoid double dimensions (Dimensioning)**
Use when: a value can be calculated from other dimensions on the sheet, for example a chain of dimensions that also has a dimension for its total. Do not use when the calculated value is an overall width, length or height; D28 requires those, and they may be shown as reference dimensions in parentheses.
Dimension each feature only one way. When a dimension can be calculated from other dimensions, giving both creates a conflict once the part is made slightly off, and the inspector cannot tell which value controls. Keep the dimensions that matter for function, and remove the one that can be calculated, or show it in parentheses as a reference. Overall sizes are the exception: keep them, in parentheses if they can be calculated from other dimensions.

**D03. Precision should match the vendor (Dimensioning)**
Use when: the decimal places on a value don't match what the vendor (Section 1.2) can make or what the feature needs.
- Too fine (state it): metric values to two or more places (0.01 mm), or inch values to four places (.0001). In inches, the extra places also state a tolerance tighter than our printers can hold. In metric, they do not state a tolerance (Y14.5 5.3.1); the value is simply finer than our printers can make, and it usually means a modeled number was never rounded to a design value.
- Too coarse (ask it): a controlled feature whose drawing does not tell the vendor it must be held to about ±0.1 mm (±.004 in). In inches, this is a two-place value, since inch decimal places carry precision. In metric, decimal places do not carry precision (D05, Y14.5), so ask only when the feature has no tolerance and no general tolerance block covers it. Do not ask for added decimal places or trailing zeros on metric values. Controlled features include sizes such as bores, pin holes, press or clearance fits and mating slots, and also locations that set function, such as the hole spacing on a base plate that fixes gear center distance and mesh.
- Fine as written: three-place inch values on controlled features; metric controlled features carrying a tolerance or covered by a general tolerance block; and coarser values on non-critical features.
General tolerance blocks are not required this semester. Do not deduct for a missing block; the metric too-coarse question is a prompt about how the requirement is communicated.
For the too-coarse case, write the evidence as a question about intent, for example "How closely does the 40 spacing between these shaft holes need to be held for the gears to mesh?" Do not tell the student the design will not work, and do not suggest an alternative design such as an adjustable slot. Students are allowed to try approaches that may not work, and the build will show them. The question only points at what the drawing communicates.
This is professional practice for this vendor, not a Y14.5 rule, so do not cite Y14.5. The too-fine case counts as a mechanical check under Section 2.2. The too-coarse case on a functional location or fit is in the core tier.
These drawings go to a specific vendor, our in-house 3D printing service, which holds about ±0.1 mm (±.004 in). Decide which features have to be controlled, including locations as well as sizes, and say how tightly each one is held. In inches, the number of decimal places states the tolerance, so match it to the feature's job: give controlled features three places (.492) and use coarser values everywhere else. A value written too fine asks for more than our printers can do, and a controlled feature written too coarsely tells the vendor it does not matter much. In millimeters, the number of decimal places does not state a tolerance, so 40 and 40.00 mean the same thing. Round dimensions to values our printers can hold, and state how tightly a controlled feature has to be held with a tolerance on the dimension (40 ±0.1) or a general tolerance block. Either way, when the drawing does not say, the vendor has to stop and ask what you meant.

**D04. Leftover modeling values (Dimensioning)**
Use when: odd values look like they came from sketching or unit conversion rather than design intent, for example 17.52, 12.70, 14.29.
Values like these usually come from sketching in the model rather than from a design decision. Every number on a drawing tells the reader something about what matters, so round to clean values you chose on purpose. If you find yourself asking "why not 18?", the answer is usually that 18 works fine.

**D05. Trailing zeros in metric drawings (Dimensioning)**
Use when: metric nominal values carry trailing zeros, for example 70.00, 120.00°, R18.50. Metric drawings only. For inch drawings, use D19. Do not use for the plus and minus values of a tolerance, which keep their zeros (Y14.5 5.3.1).
In millimeter drawings, leave off trailing zeros: write 70, not 70.00, and 18.5, not 18.50. In millimeters, extra zeros do not say how tightly to hold a feature, so they add clutter without adding information. Leave them off nominal values, and use a tolerance on the dimension for the features that have to be controlled.

**D06. Diameter symbols (Dimensioning)**
Use when: a diameter is dimensioned without Ø.
Put the Ø symbol in front of every diameter. Without it, a reader can take a diameter as a linear length, especially in a section or side view. SolidWorks adds the symbol automatically when you dimension a circular edge, so a missing symbol usually means the dimension was attached to the wrong geometry.

**D07. Spherical features (Dimensioning)**
Use when: a sphere or ball feature is dimensioned with Ø or R instead of SØ or SR.
Dimension spheres with SØ or SR rather than Ø or R. The S tells the reader the feature is a ball, not a cylinder or a fillet, which changes how it is made and inspected.

**D08. Repeated features (Dimensioning)**
Use when: identical features are dimensioned individually, or the count notation is in the wrong order, for example "R2 x 8".
For identical features, dimension one and give the count first, for example 4X Ø3.4 or 8X R2. This keeps the sheet uncluttered and tells the reader at a glance how many of the feature to make.

**D09. Slot dimensioning (Dimensioning)**
Use when: a rounded-end slot has a numeric end radius, is missing its width, or gives both overall length and center-to-center length.
Define a rounded-end slot by its width and either its overall length or the center-to-center distance of its end arcs, not both. Mark the ends 2X R with no value, since the radius is always half the width. Locate the slot to its centerline or to the center of one end arc, whichever matches how the slot works.

**D10. Locate features from their centers (Dimensioning)**
Use when: holes, bosses or pins are located from their edges instead of their centers.
Locate holes, pins and bosses to their centers, not their edges. Centers are how these features are made and inspected, and dimensioning to an edge forces the reader to do arithmetic with the diameter.

**D11. Dimension what the function depends on (Dimensioning)**
Use when: a functional relationship, such as the center distance between gears, shafts or pins, is missing or only implied through a chain of other dimensions. When a missing location is between two features that work together, select D11 for that relationship. D01 covers any remaining missing sizes and locations.
When two features have to work together, such as a pair of shafts that set a gear center distance, dimension the relationship directly. The drawing should make the critical value obvious, not leave it out or leave it to be calculated from other dimensions, where errors stack up.
Evidence names the two features and their purpose, for example "the Ø3.17 hole and the slot that carry the gear shafts."

**D12. Complete chamfer callouts (Dimensioning)**
Use when: a chamfer gives only an angle or only one size. Do not use when the chamfer is defined by two linear sizes; that form is correct per Y14.5 4.5.16.
A chamfer callout needs either a size and an angle, for example 1 X 45°, or two sizes measured along the two surfaces. An angle alone does not tell the vendor how much material to remove.

**D13. One callout per feature (Dimensioning)**
Use when: the same feature is called out twice, for example a hole callout plus a separate note describing the same hole.
Give each feature a single callout. When the same hole or feature is described twice, the reader has to compare them for differences and wonder which one controls.

**D14. Show internal features in a section view (Dimensioning)**
Use when: pocket depths, floor thicknesses or other internal geometry are missing or defined only by notes.
Internal features such as pocket depths, floor thicknesses and bores need dimensions just like external ones. A section view is the clearest place to show them, because the reader can see the geometry being described. Use notes only for information that cannot be drawn.

**D15. Keep units consistent (Dimensioning)**
Use when: values in a different unit system appear without a unit label, for example millimeter gear data on an inch drawing.
Use one unit system per drawing, the one stated in the title block. If a value has to appear in another unit, put the unit after it, for example 20 mm on an inch drawing or 1.25 IN on a metric drawing. An unlabeled value is read in the title block units, which can make it wrong by a factor of 25.

**D16. No dimensions on the isometric view (Dimensioning)**
Use when: dimensions are placed on a pictorial view.
Keep dimensions off the isometric view. Pictorial views distort lengths and angles, so values placed there are hard to read and hard to inspect against. The isometric is there to help the reader understand the shape, and the orthographic views carry the dimensions.

**D17. Dangling references (Dimensioning)**
Use when: SolidWorks shows dimensions or annotations as dangling (mustard-yellow) on the sheet.
Some dimensions on the sheet have lost the geometry they were attached to, which SolidWorks shows in a mustard-yellow color. A dangling dimension may no longer describe the part. Reattach or delete these before you publish the drawing.

**D18. Hex pockets and nut traps (Dimensioning)**
Use when: a hex pocket or nut trap is dimensioned by side length, by corner-to-corner size, or by repeated 60° angles, or its rotation is not clear. A hex with a flat drawn parallel or perpendicular to a nearby edge needs no rotation dimension, since a 90° or 0° angle is implied (Y14.5 4.1(j)). Only flag rotation when the hex sits at some other angle and that angle is not given.
Dimension a hex pocket by its distance across flats and its depth. Across flats is how nuts are sized and how a vendor checks the pocket, and the 60° corners are already implied by a regular hexagon, so side lengths and angle callouts add clutter without defining anything new. If the flats are not drawn square to a nearby edge or feature, also give the rotation angle, since it sets where the corners sit against nearby walls, which controls the thinnest wall and how the nut is held.

**D19. Inch drawing conventions (Dimensioning)**
Use when: an inch drawing shows leading zeros (0.25) or fractions used as dimension values. For decimal places that are too fine or too coarse, use D03 instead.
On inch drawings, write decimals without a leading zero (.25, not 0.25), and use decimals instead of fractions except where the fraction is part of a standard designation such as a 3/8-16 UNC thread. A fraction is read as a coarse tolerance, so it cannot communicate how tightly a feature needs to be held. Following these conventions tells the vendor the drawing was written in inches on purpose rather than converted.

**D20. Call out a counterbore as one feature (Dimensioning)**
Use when: a counterbored, countersunk or stepped hole is described by separate callouts for the hole and the counterbore or countersink, on the same view or on different views. Do not use when a single callout covers the whole hole (see the standing ruling on Hole Wizard countersinks).
Call out a counterbored hole with one callout that gives the hole diameter, the counterbore diameter and the counterbore depth, for example 4X Ø3.4 ⌴ Ø6 ↧ 3. When the hole and counterbore are split across separate leaders, the two diameters read as two unrelated holes, and the vendor has to work out that they are one feature. The best way to get this in SolidWorks is to make the hole with the Hole Wizard and label it with the Hole Callout tool, which builds the callout automatically. You can also type the counterbore (⌴), countersink (⌵) and depth (↧) symbols yourself from the symbol options in the SolidWorks dimension or note text box.

**D21. Don't dimension to tangent points (Dimensioning)**
Use when: course rule. Any dimension (a size, location, height, length or radius offset) is measured to a tangent point, where a fillet, round or arc blends into a straight edge or another arc. Do not use when the dimension goes to a virtual sharp, to the center of an arc or hole, or to the outermost extent of the part.
Dimension to features that exist on the finished part: an edge, a face, the center of a hole or arc, or the virtual sharp where the straight faces would meet if the round were not there. A SolidWorks drawing shows a tangent line, but on the physical part the blend is smooth and there is nothing to measure to. A dimension that ends at a tangent point cannot be checked, and the size or location it describes has to be calculated from the radius. Measure to the edge or virtual sharp instead, and call out the radius separately.

**D22. Dimension arcs of 180° or less with a radius (Dimensioning)**
Use when: a partial arc of 180° or less is dimensioned with a diameter, for example 3X Ø14 on arcs that each span well under a half circle. Do not use for full circles or arcs larger than 180°.
Use a radius for any arc of 180° or less, and save the diameter for full circles and arcs larger than a half circle. A radius tells the reader the feature is a partial round and locates its center, while a diameter on a short arc makes the reader imagine the full circle. In SolidWorks, dimension the arc itself and change the dimension to a radius if it comes in as a diameter.

**D23. Do not dimension to hidden lines (Dimensioning)**
Use when: course rule. A size, depth or location is dimensioned to a hidden line. For example, a blind hole depth is measured to the dashed hole bottom when it belongs in the hole callout, or an internal pocket or step is dimensioned in a view where it shows only as hidden lines. Do not use when the dimension goes to a visible edge and hidden lines only appear nearby. When the same value also appears in a callout, use D23 instead of D13 (see 2.2).
Dimension features where they show as visible lines, not hidden lines. A hidden line is hard to read and hard to measure from, and a reader can't easily tell which dashed edge the dimension is attached to. For a hole, put the depth in the hole callout, for example Ø4.2 ↧ 5. For other internal features, add a section view so the feature appears as an object line, and dimension it there.

**D25. Leading zero on metric values under 1 (Dimensioning)**
Use when: a millimeter value less than 1 is written without a leading zero, for example .5 x 45° or R.25, in a dimension or a note (Y14.5 4.3.1(a)). Metric drawings only. For inch drawings, use D19, where the leading zero is left off.
On millimeter drawings, write values less than 1 with a leading zero: 0.5, not .5. A bare decimal point is easy to miss at print size, so .5 can be read as 5. Check every chamfer, radius and clearance value under 1, including those typed into notes.

**D26. Put the hole depth in the hole callout (Dimensioning)**
Use when: course rule. A blind hole's depth is given as a separate dimension on a section or other view and not in the hole callout. Do not use when the callout already carries the depth. When the depth is attached to a hidden line, use D23.
Put a blind hole's depth in its hole callout, for example Ø4.2 ↧ 9. The callout then gives the diameter and depth as one feature, so the vendor reads one note instead of matching a leader on one view to a dimension on another. Keep the section view to show the hole, and drop the separate depth dimension.

**D27. Mark the centers you dimension from (Dimensioning)**
Use when: a dimension, radius or angle is measured from or to the center of a hole or arc, and that center has no center mark, or a hole has no center mark. The arc case follows Y14.5 4.5.2.1. The hole case is a course rule. Do not use when the arc's location is controlled by tangent surfaces or other dimensioned features and its center is not dimensioned (Y14.5 4.5.2, Figure 4-22). D01 still applies when a feature has no location at all.
When a dimension goes to the center of a hole or an arc, mark that center with a center mark and end the dimension on it. A dimension that ends at an empty point forces the reader to guess where the measurement starts. In SolidWorks, the Center Mark tool on the Annotation tab adds the mark, and you can dimension to it.

**D28. Give the overall width, length and height (Dimensioning)**
Use when: course rule. The sheet does not give the part's overall size in all three directions. An overall may be a regular dimension or a reference dimension in parentheses. Do not use when the overall size is already shown, including as the outside diameter and length of a cylindrical part, or when the thickness is given in a note or view that shows it.
Every part needs its overall width, length and height on the drawing, measured to the part's outer edges. The vendor uses these first to check the part fits the printer, quote the job and inspect the finished part. When an overall can be calculated from other dimensions, show it in parentheses as a reference so it does not compete with the dimensions that define the features.

**D29. Diameter symbol only on round features (Dimensioning)**
Use when: a Ø is placed on the width of a slot or rectangular feature.
Use Ø only for circular features. On a slot or a rectangular end, a Ø makes the width read as a round cross section. Dimension the width as a plain linear value, and mark slot ends 2X R with no value.

**D30. Reference gear teeth through the gear data note (Dimensioning)**
Use when: course rule. Tooth depth, tooth angle or other tooth-profile values are dimensioned on a referenced catalog gear.
Do not dimension the teeth of a gear taken from a catalog. The tooth profile comes from the module or pitch, pressure angle and tooth count in the gear data note, so extra tooth dimensions add clutter and can conflict with it. Dimension the bore, hub, face width and overall size, and show the outside diameter as a reference.

**D31. Same tolerance on every dimension (Dimensioning)**
Use when: course rule. Every dimension on a sheet carries the same tolerance text, for example ±0.30 on every value.
Put a tolerance that applies to the whole sheet in one note instead of repeating it on every dimension. Add a tolerance to an individual dimension only where that feature has to be held tighter or looser than the rest. This keeps the sheet readable and shows the vendor which features really matter.

### 4.2 Gears and sprockets

**G01. Gear data describes the part as drawn (Creativity and Communication)**
Use when: the GEAR DATA note does not match the drawn part, for example catalog values of a part that was scaled, a pitch diameter that does not match module and tooth count, or the wrong gear type named.
The gear data note is how a vendor knows what tooth form to cut, so it has to describe the part on the drawing. Check that the module or pitch, number of teeth and pitch diameter all agree with each other and with the drawn geometry. If you scaled a catalog part, list the scaled values, not the original ones.

**G02. Sprocket data (Creativity and Communication)**
Use when: a roller chain sprocket is labeled as a gear, or chain pitch is listed as pitch diameter.
Sprockets are defined differently from gears. Title the note SPROCKET DATA, and list the chain standard or size, the chain pitch, the number of teeth, and the pitch diameter as a reference. Chain pitch is the spacing of the chain rollers, not a diameter on the sprocket.

**G03. Gear outside diameter as a reference (Dimensioning)**
Use when: the outside diameter of a gear is shown as a regular dimension. Do not use for pitch diameter, which is not a physical edge of the part (see the pitch diameter ruling in Section 3).
On a gear, the outside diameter comes from the tooth geometry in the gear data. Show it in parentheses as a reference dimension. As a regular dimension, it gives the vendor a second definition of the same edge to hold.

**G04. Gears that mesh (Creativity and Communication)**
Use when: gears drawn as a set cannot run together, for example different modules or a ring with the wrong tooth count.
Gears only run together if they share the same module or diametral pitch and pressure angle. In a planetary set, the ring also needs as many teeth as the sun plus two planets. Check your set against these rules before printing, since a mismatch cannot be fixed at assembly.

### 4.3 Creativity and Communication

**C01. The drawing must stand on its own (Creativity and Communication)**
Use when: the drawing refers the reader to the 3D model, or a key feature is left undefined.
In this course, the drawing has to define the part completely without the 3D model. Some industries use a controlled model to define complex surfaces, but then the drawing says exactly which model and revision controls. Define complex features with the values a machinist would need, such as pitch, turns and profile for a helix.

**C02. Matching parts should match (Creativity and Communication)**
Use when: mirrored or paired parts use slightly different values for what appears to be the same feature.
Mirrored or matching parts should share the same values unless there is a functional reason to differ. Small differences, such as 6.36 on one part and 6.38 on its mirror, make the reader wonder whether the difference is intentional. If it is intentional, a note saying why helps.

**C03. State fits and clearances (Creativity and Communication, no deduction)**
Use when: the student shows real planned clearances or press fits through small numeric differences. Credit the intent in the supporting evidence.
Your mating features show planned clearances, which is good design thinking. In industry practice, a fit is communicated with a note or a tolerance, for example "0.3 CLEARANCE TO PIN" or a stated press fit, rather than through a small difference in nominal values. For printed parts, clearances of about 0.1 to 0.3 mm are a reasonable starting point.

**C04. Show how parts are held together (Creativity and Communication)**
Use when: clearance or counterbored holes have no apparent mating thread, nut, pin or insert.
A clearance hole needs something to fasten into. Show or note the mating thread, nut, pin or insert, so the reader understands how the assembly holds together.

**C05. Callouts should show only what matters (Creativity and Communication, no deduction)**
Use when: Hole Wizard options add detail below what our printers can make, such as a tiny near-side countersink on a counterbore.
SolidWorks Hole Wizard callouts can include options, such as a small near-side countersink, that add detail without adding value on a printed part. Turn off options that do not apply, so the callout shows only what the vendor needs to make.

**C06. Threads in printed parts (Creativity and Communication, no deduction)**
Use when: a fine thread is tapped directly into a printed part.
Small threads tapped directly into printed plastic tend to strip. In industry practice, a heat-set insert or a nut trap is the usual solution, and the drawing calls out the insert or the trap geometry.

**C07. Describe the part, not the modeling steps (Creativity and Communication)**
Use when: notes describe how the model was built, for example "made with linear pattern around circle."
Notes on a drawing describe the finished part, not how it was modeled. A vendor does not need to know you used a circular pattern. They need to know there are 37X equally spaced teeth, and their size.

**C08. Features the printer can make (Creativity and Communication)**
Use when: a wall, floor, rib, pin, slot or other feature works out smaller than about 0.5 mm (.020 in), the vendor's minimum feature size (Section 1.2).
Check thin walls, floors and small features against what our printers can produce, which is about 0.5 mm (.020 in) at the smallest. A feature below that will print poorly or not at all, and the vendor will have to come back to you before printing. Work out the thinnest section from your dimensions before you finalize the design.

### 4.4 Legibility and Layout

**L01. Standard scales (retired in 1.14)**
Do not use. Nonstandard sheet and view scales are not commented on. Scale mismatches between a parent view and its projected or section views are still covered by L03. The ID is kept and not reused.

**L02. Section view placement (Legibility and Layout)**
Use when: a section view sits on the side the arrows point toward, or is placed somewhere that doesn't match third-angle projection.
Place a section view where the matching projected view would go in third-angle projection. That puts it on the tail side of the cutting-plane arrows, so the reader looks in the direction the arrows point. Placed anywhere else, the section shows the part from a different direction than the rest of the sheet, and the reader has to rebuild the orientation in their head.

**L03. Projected views at the parent scale (Legibility and Layout)**
Use when: a projected view is at a different scale from its parent view, or a section view is at a different scale and the different scale is not needed to show its features clearly. Do not use when a section view is at a larger scale because its features need it to be read clearly and the view is labeled with its scale.
Projected views must match the scale of the view they come from, so the reader can compare sizes across views. If you need a different scale, make it a detail view and label its scale. Section views are preferred at the same scale too, because it reduces cognitive load, but a different scale is acceptable when it is necessary to show the features clearly. Label the scale on the section view.

**L04. Show only the views you need (Legibility and Layout)**
Use when: a sheet includes redundant views that add no information.
Use only as many views as it takes to define the part. A simple cylindrical pin needs two views, and extra views make the reader look for information that is not there.

**L05. Third-angle view placement (Legibility and Layout)**
Use when: orthographic views are not placed in third-angle projection.
Arrange the views in third-angle projection: the top view above the front view, and the right view to the right of the front view. Readers expect this arrangement and use it to understand the part without reading labels.

**L06. Units note (Legibility and Layout)**
Use when: the units note names the wrong unit (deduct) or misspells the correct one (no deduction).
The units note is the first thing a vendor reads, because every dimension depends on it. Check that it names the correct unit and is spelled correctly, for example UNLESS OTHERWISE SPECIFIED, ALL DIMENSIONS ARE IN MILLIMETERS.

**L07. Complete title block (Legibility and Layout)**
Use when: a sheet is missing a title block or required title block fields.
Every sheet needs a complete title block, with your name, the course, the date, the scale, the units and the sheet number. The title block is how a drawing is tracked, identified and checked in a real shop.

**L08. Keep dimension text readable (Legibility and Layout)**
Use when: dimension text overlaps other text, arrows or extension lines.
Space your dimensions so every number stands clear of other text, arrows and lines. A value that overlaps something else can be misread, and a misread value gets made into a wrong part. Move the text, stagger the dimension lines, or add a detail view where an area is crowded.

**L09. Hide center of mass markers (Legibility and Layout)**
Use when: the black and white quadrant symbol appears on a view.
The black and white quadrant symbol marks the center of mass, and it can be mistaken for a hole or a feature. Turn it off before you publish the drawing, since it does not help the vendor make the part. In SolidWorks, it is under the View menu, then Hide/Show, then Center of Mass.

**L10. Keep annotations outside the part (Legibility and Layout)**
Use when: dimension text, notes or other annotations sit inside the outline of the part. Course rule: stricter than Y14.5 4.4.8, which allows dimensions inside the outline when that is clearer or a leader would be excessively long. Do not flag text inside the outline when moving it out would need a very long leader, and do not cite Y14.5 for this comment. In section views, also use when dimension lines or leaders run through hatched areas where they could be placed outside the cut face.
Place dimension text and notes outside the outline of the part. Leaders, arrows and single-character labels such as X or Y, used to tell similar features or overlapping patterns apart, are fine inside it, except across section lining. Text inside the outline crowds the geometry and can be mistaken for part features, so move it outside and connect it with a leader, or use a detail view where space is tight.

**L11. Hatched cut faces mean a section view (Legibility and Layout)**
Use when: a view shows hatched cut faces but is not labeled as a section view, or has no cutting plane line on its parent view. Do not use for a detail view enlarged from a section view (its hatching comes from the parent section) or for a broken-out section (it is bounded by a break line, not a cutting plane).
A view with hatched cut faces is a section view, so it needs a cutting plane line with arrows on the view it is cut from, and a matching section label. Without them, the reader cannot tell where the cut was taken or which way they are looking. Place the section in third-angle projection based on the view you are cutting, and use a detail view only to enlarge an area.

**L13. Group dimensions so the drawing tells a story (Legibility and Layout)**
Use when: dimensions are scattered across views or around the part instead of grouped by feature and placed on the view that shows each feature best, including leaders that cross the part to reach distant features. Course rule.
Dimension each feature on the view that shows its shape best, keep the dimensions for one feature or pattern together, and arrange them outside the part in an order that leads the reader through the geometry. For complex shapes, pick a clear starting point, such as an edge, centerline or pivot hole, and build the dimensions out from it so the reader can follow the shape the way it was designed. Dimensions placed wherever they happen to fit force the reader to hunt for them. A part whose features are easy to find is easier to make and inspect correctly.

**L14. Use the sheet space (Legibility and Layout)**
Use when: course rule. Views are drawn small on a sheet with large empty areas, while dimensions, leaders or text are crowded or run across the part.
Choose a view scale that fills the sheet. When a part sits small in a large empty area, dimensions and leaders end up crowded against the geometry, and small features are hard to read. A larger scale gives each dimension room outside the part. Keep projected views at the scale of the view they come from, and where you can, section views too.

**L15. One part per sheet (Legibility and Layout)**
Use when: course rule. A sheet shows several parts or an assembly in place of individual part drawings.
Give each part its own sheet. A vendor orders and makes one part at a time, so a combined view leaves each part without its own complete set of dimensions. Draw and dimension each part separately, and use an isometric only to show the shape.

**L16. Include the isometric view (Legibility and Layout)**
Use when: course rule. A part sheet has no isometric or other pictorial view.
Include one isometric view on every part sheet. It shows the reader the overall shape and how the features relate before they read the orthographic views, which makes the dimensions easier to interpret. Add it with the Model View tool and keep dimensions off it.

## 5. Adding new comments

When the same issue shows up on a submission and is not covered by an existing entry, the agent proposes a new entry in the notes for Marty, using this format:

> Proposed new entry
> ID: [next free ID in the section]
> Title: [short title] ([rubric criterion])
> Use when: [trigger]
> Comment: [2 to 3 sentences, in the register style]

Write new comments in the same style as the register:

- Say what to do, then why it matters to a vendor or reader, then how to fix it.
- Keep them general so they apply to any student's work. Specific values go in the supporting evidence, not in the register.
- Two to three sentences.
- Check the proposal against ASME Y14.5-2018. If it is stricter than the standard, mark it "course rule" in the Use-when line.

Marty approves, edits or rejects each proposal. Only approved entries are added to the register, with the next free ID. Never renumber existing entries.

## 6. Change log

| Version | Date | Change |
|---|---|---|
| 1 | Fall 2026 | Initial register, built from the first graded submissions and the existing pattern checklist. |
| 1.1 | Fall 2026 | L02 revised to tie section view placement to third-angle projection. |
| 1.2 | Fall 2026 | Added L08 (keep dimension text readable) and L09 (hide center of mass markers). |
| 1.3 | Fall 2026 | Added L10 (keep annotations outside the part). |
| 1.4 | Fall 2026 | Added L11 (hatched cut faces mean a section view). |
| 1.5 | Fall 2026 | Output format changed to comment plus short supporting evidence under each comment. Added an overall assessment after the greeting (Section 2.4). Comment titles are bold in the student-facing output. Style rules renumbered to 2.6. Two references to "tailored sentences" (C03 use-when, Section 5) changed to "supporting evidence". |
| 1.6 | Fall 2026 | Added D18 (hex pockets and nut traps, including rotation) and L12 (hatch every section view). |
| 1.7 | Fall 2026 | Added D19 (inch drawing conventions) and an inch-drawing standing ruling. D03 and L01 generalized to cover inch drawings; D05 limited to metric. L12 (hatch every section view) removed, since SolidWorks hatches sections automatically. |
| 1.8 | Fall 2026 | Reconciled with ASME Y14.5-2018. Added Section 1.1 (source standards, course-rule marking). D15 example changed from (20 mm) to 20 mm, since parentheses mean reference. D12 accepts two linear sizes. D18 asks for rotation only when not implied 0° or 90°. L10 marked as a course rule with a long-leader exception. Inch ruling narrowed: fractions only inside standard designations. M3 ruling notes Ø3.4 as the Y14.5 form. D03 thresholds made consistent with D19 (extra place allowed on mating features in both unit systems). D19 reframed as industry practice tied to a general tolerance block. L06 example uses the Y14.5 note wording. L11 exempts detail views of sections and broken-out sections. Section 5 adds a Y14.5 check for new entries. |
| 1.9 | Fall 2026 | Added Section 1.2 (the vendor: in-house 3D printing service, 0.5 mm / .020 in minimum feature, ±0.1 mm / ±.004 in repeatability). D03 rewritten as a professional practice comment covering precision that is too fine (metric .xx, inch .xxxx) and too coarse (inch .xx on controlled features). D19 limited to leading zeros and fractions, with precision moved to D03. C08 broadened to all small features with the 0.5 mm threshold. |
| 1.10 | Fall 2026 | D03: too-coarse case now covers whole-mm metric values as well as two-place inch values, and includes functional locations (for example hole spacing that sets gear mesh). Too-coarse evidence is written as a question about intent, with no judgment of whether the design will work and no suggested alternative. |
| 1.11 | Fall 2026 | D03: metric too-coarse case now asks only when a controlled feature has no tolerance and no general tolerance block covers it, and no longer asks for one-place metric values (resolves conflict with D05 and Y14.5). Comment text points metric students to a tolerance or general tolerance block; blocks not required this semester. Greeting now fits the submission: weak work gets an effort-acknowledging, encouraging opener instead of "Good work." L01 adds 1:2 to standard metric scales. |
| 1.12 | Fall 2026 | Weak-submission greeting example revised. Register IDs suppressed in student-facing output (Sections 2.5 and 2.6); IDs appear only in Notes for Marty. |
| 1.13 | Fall 2026 | Added a whole-sheet first read of drawing design choices before rule checks (2.1). Selection (2.2) now protects fundamentals: at least one design-choice comment when any apply, two when the sheet is messy; mechanical checks (L01, L03, D05, D19, D03 too-fine) limited to two slots combined. D03 no longer always included. Overall assessment must reflect the first read and cannot call a sheet clean when a layout comment applies. |
| 1.14 | Fall 2026 | L01 (standard scales) retired; nonstandard scales are no longer commented on. L03 (projected and section views at the parent scale) kept. Mechanical checks in 2.2 now L03, D05, D19 and D03 too-fine. 2.2 comment-text rule relaxed: include the full comment or only the parts that apply, trimmed by whole sentences or list items without rewording. |
| 1.15 | Fall 2026 | Added L13 (group dimensions so the drawing tells a story) and added it to the 2.2 layout and dimensioning-strategy list. 2.2: on a messy sheet, layout and dimensioning-strategy comments come first, except vendor information missing from the whole drawing. 2.4: on a messy sheet, the overall assessment must name the layout problem and not describe the views or layout favorably. L10 extended to leaders and dimension lines across section lining. |
| 1.16 | Fall 2026 | Added D20 (call out a counterbore as one feature), with Hole Wizard plus Hole Callout as the preferred method and manual ⌴, ⌵ and ↧ entry as the alternative. D20 added to the 2.2 layout and dimensioning-strategy list alongside D13. |
| 1.17 | Fall 2026 | Selection limit raised from 7 to 10 comments (2.2); Marty trims by hand. Added D21 (dimension to the part's edges, not to fillet tangent lines) as a course rule. D21 is a priority comment: always selected when it applies, listed first, and ranked ahead of missing information in the 2.2 priority order. |
| 1.18 | Fall 2026 | Reconciled decimal-place language between D03 and D05. Metric decimal places do not state a tolerance (Y14.5 5.3.1), so D05 no longer says extra zeros signal accuracy, and the D03 vendor paragraph now says decimal places state tolerance in inches only. D03 too-fine metric is reframed as a value finer than the printers can make, not a precision claim. D05 excludes tolerance values. |
| 1.19 | Fall 2026 | Added D22 (dimension arcs of 180° or less with a radius). Version header corrected to match the file version. |
| 1.20 | Fall 2026 | Added D23 (do not dimension to hidden lines) as a course rule: hole depths go in the hole callout, and other internal features get a section view. D23 added to the 2.2 layout and dimensioning-strategy list. 2.2: when a duplicated dimension is attached to a hidden line, select D23 instead of D13. |
| 2.0 | Fall 2026 | Selection restructured into tiers (2.2). Core tier (D21, L13, D01, D03, D11) is checked on every submission and always selected when it applies. L13 is required when the overall assessment is "lost in the weeds." D02, D13, L08 and L10 fold into L13 as evidence unless they have separate examples. Mechanical pool expanded to L03, D05, D19, D03 too-fine, D06, D07, D16, D22 and L09, still capped at two. Selection limit lowered from 10 to 7. No entries retired. |
| 2.1 | Fall 2026 | D11 now covers a functional relationship that is missing outright, not only one implied through a chain; a missing location between two working features goes to D11 instead of D01. D11 comment text adjusted to fit the missing case, and evidence must name both features and their purpose. Section 2.1 adds a functional-pair check across all sheets before comment selection, applying D11 and D03's functional case to any pair without a direct dimension. |
| 2.2 | Fall 2026 | Added D25 (leading zero on metric values under 1), a Y14.5 4.3.1(a) rule, and added it to the mechanical pool in 2.2. D24 is intentionally unused: the proposed THRU entry was not approved because Y14.5 4.5.10 asks for THRU only when it is not clear that a hole goes through. |
| 2.3 | Fall 2026 | Added D26 (put the hole depth in the hole callout) and L14 (use the sheet space), both course rules, and added both to the strategy tier in 2.2. D26 defers to D23 when the depth is attached to a hidden line. L14 concerns unused sheet space and does not reverse the decision to stop commenting on nonstandard scales. D24 remains unused. |
| 2.4 | Fall 2026 | L03 split by view type. Projected views must match the parent view's scale (otherwise make a detail view). Section views are preferred at the parent scale because it reduces cognitive load, but a different scale is acceptable when needed to show features clearly and the scale is labeled. L03 Use-when no longer applies to a labeled, necessary section scale. L14's closing sentence aligned with L03. |
| 2.5 | Fall 2026 | Added D27 (mark the centers you dimension from). The arc case follows Y14.5 4.5.2.1; the hole center mark is a course rule. D27 does not apply when an arc's center is not dimensioned and tangent surfaces control its location (Y14.5 4.5.2). D27 added to the strategy tier in 2.2. |
| 2.6 | Fall 2026 | Added D28 (give the overall width, length and height), a course rule. Overalls may be regular or parenthesized reference dimensions. D28 added to the core tier in 2.2. D02 no longer applies to overall sizes and now says to keep them, in parentheses when they can be calculated. |
| 2.7 | Fall 2026 | Section 2.2 now lists every applicable comment. The 3 to 7 limit, the slot counts (mechanical 2 at most, strategy fill to 7) and the "only if room remains" rule for no-deduction comments are removed. The Slots column is now an Order column (core, strategy, mechanical, no deduction), and Marty trims the list when posting. G03 narrowed to gear outside diameter, to avoid confusion with the pitch circle diameter. |
| 2.8 | Fall 2026 | Added D29 (diameter symbol only on round features), D30 (reference gear teeth through the gear data note, course rule) and L15 (one part per sheet, course rule). D29 added to the mechanical tier in 2.2; D30 and L15 added to the strategy tier. |
| 2.9 | Fall 2026 | Expanded L13 to ask for a clear starting point when dimensioning complex shapes. |
| 2.10 | Fall 2026 | Added D31 (same tolerance on every dimension), a course rule, and added it to the mechanical tier in 2.2. |
| 2.11 | Fall 2026 | Added L16 (include the isometric view), a course rule, and added it to the strategy tier in 2.2. |
| 2.12 | Fall 2026 | Rewrote D21 (now "don't dimension to tangent points"). It covers any dimension measured to a tangent point, not only overall sizes, heights and locations, and no longer skips when the overall size is also given. Exceptions are the virtual sharp, an arc or hole center, and the outermost extent. |
