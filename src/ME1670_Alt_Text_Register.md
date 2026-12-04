# ME1670 Alt Text Register

Draft alt text for the Title II pass (see `claude/ME1670_Accessibility_Audit.md`). Review each line. Mark changes inline, then I apply the approved text in the next build. Quiz images describe what's visible without naming the answer.

Longer images (flowcharts, keyboard maps) get short alt text plus a text version placed right below the image in a collapsible "Text version" section.

## Batch 1: Course Introduction, Quick Start, Syllabus

### Accessing and Installing SolidWorks 2026

1. `image-261c074e-9d7d-4282-9e3a-0e75588f699f.png`  
   **Alt:** SolidWorks Installation Manager, Serial Number screen. Only the SOLIDWORKS box under 3D Design is checked, with a serial number entered (marked with a green check). Visualization, Simulation, CAM, Technical Communication, and Electrical Design are crossed out in red: leave those blank.  

2. `image-4637db5a-778c-48e6-a1a4-f6b61c44eb61.png`  
   **Alt:** SolidWorks Installation Manager, Product Selection screen. Checked: SOLIDWORKS, SOLIDWORKS Languages, SOLIDWORKS Composer, and SOLIDWORKS Visualize. Unchecked: eDrawings, File Utilities, Flow Simulation, Plastics, Electrical, CAM, and Manage Client.  
   **Note:** Marty is replacing both install screenshots with SolidWorks 2026 versions (Nov 17). Rewrite alt text for the new screenshots.  

### The Dunning-Kruger Effect

3. `2021-05-16 21_30_28-Window.png`  
   **Alt:** The Intro, Challenge, Reveal system, in three columns. Intro: define the tool, identify what it creates, orient to how it's used. Challenge: this is not a test, play and expect failure, don't be afraid to bail. Reveal: connect to other tools, see how an expert would apply it, non-obvious solution.  

### QS Customization & Shortcuts

4. `246h0jbye5981.png`  
   **Alt:** SolidWorks keyboard map of shortcuts used with Shift and with Ctrl+Shift. A text version follows the images.  
   **Note:** Long description: one text table covers both hot key images, inserted after the second image.  

5. `n6ywmgbye5981.png`  
   **Alt:** SolidWorks keyboard map of shortcuts with no modifier key and with Ctrl. A text version follows.  
   **Note:** Confirmed Nov 17: Z zooms out, Shift+Z zooms in. The text version is correct. The graphic itself still labels plain Z as Zoom In.  
   **Text version below the image:**

   > Text version of the SolidWorks hot key maps
   >
   > SolidWorks keyboard shortcuts
   >
   > | Keys | Command |
   > | --- | --- |
   > | No modifier | |
   > | --- | --- |
   > | F1 | SolidWorks Help |
   > | F3 | Toggle Quicksnaps toolbar |
   > | F5 | Toggle Filters toolbar |
   > | F6 | Toggle selected filters |
   > | F7 | Spell checker |
   > | F8 | Toggle display pane |
   > | F9 | Toggle FeatureManager |
   > | F10 | Toggle toolbars |
   > | F11 | Toggle fullscreen |
   > | Tab | Hide entity at mouse |
   > | W | Command search |
   > | E | Filter edges |
   > | R | Browse recent files |
   > | T | Select over geometry |
   > | I | File search |
   > | A | Command option toggle |
   > | S | Shortcut bar |
   > | D | Breadcrumbs to mouse |
   > | F | Fit to viewport |
   > | G | Magnifying glass |
   > | H | Help search |
   > | L | Sketch line |
   > | Z | Zoom out |
   > | X | Filter faces |
   > | C | Viewport FeatureManager tree |
   > | V | Filter vertices |
   > | M | Measure |
   > | Enter | Repeat last command |
   > | Spacebar | Orientation with dialog |
   > | Home / End | FeatureManager tree top / bottom |
   > | Ctrl | |
   > | Ctrl+F1 | Toggle task pane |
   > | Ctrl+1 to Ctrl+6 | Front, back, left, right, top, bottom views |
   > | Ctrl+7 | Isometric view |
   > | Ctrl+Tab | Toggle open documents |
   > | Ctrl+Q | Force rebuild model |
   > | Ctrl+B | Rebuild model |
   > | Ctrl+W | Close |
   > | Ctrl+R | Redraw |
   > | Ctrl+Z / Ctrl+Y | Undo / Redo |
   > | Ctrl+X / C / V | Cut / Copy / Paste |
   > | Ctrl+O / P / S / N | Open / Print / Save / New |
   > | Ctrl+A | Select all |
   > | Ctrl+Page Up / Page Down | Previous / next CommandManager tab |
   > | Ctrl+Spacebar | Orientation without dialog |
   > | Ctrl+arrow keys | Pan |
   > | Shift | |
   > | Shift+F3 | Toggle uppercase |
   > | Shift+Tab | Unhide entity at mouse |
   > | Shift+Z | Zoom in |
   > | Shift+C | Collapse FeatureManager tree |
   > | Shift+arrow keys | Rotate 90 degrees |
   > | Ctrl+Shift | |
   > | Ctrl+Shift+Tab | Show all hidden entities |
   > | Ctrl+Shift+Q | Force rebuild all configurations |
   > | Ctrl+Shift+B | Rebuild all configurations |
   > | Ctrl+Shift+S | Save as |
   > | Ctrl+Shift+Z | Previous view |
   > | Ctrl+Shift+C / V | Copy / paste appearance |

### QS Parametric CAD Process

6. `Parametric CAD Process Flowchart.png`  
   **Alt:** Parametric CAD Flowchart by Marty Jacobson, with the Systematic Sketch Simplification Strategy as a side panel. A text version follows.  
   **Text version below the image:**

   > Text version of the Parametric CAD Flowchart
   >
   > 1. Mentally remove all fillets, chamfers, holes, drafts, and shells.
   > 2. Identify parameters (variables given in the problem set, or design inputs from the customer).
   > 3. Identify the shape type that defines the most mass or the biggest feature in the form.
   > 4. Decide how to make it.
   >    * **Basics.** If it's symmetric around an axis, make a Revolve (requires 1 enclosed region plus 1 axis of revolution): find the axis of revolution and plane, then find key dimensions. If it's rectangular, extruded, or drafted (a pyramid), make an Extrude (requires 1 enclosed region): find the plane and origin, then find width, length, and height.
   >    * **Modifiers.** A rounded corner: apply a Fillet. An angled corner: apply a Chamfer. A consistent thin wall or tube: apply a Shell. Modifiers go straight to "Is it done?"
   >    * **Special purpose.** If it starts as one shape and smoothly transitions to another, make a Loft (requires 2 or more enclosed sketches): find start and end planes, then start and end continuities. If it's a convoluted tube or rail, make a Sweep (requires 1 enclosed profile and one open or closed rail): find the profile, then the rail.
   > 5. For Basics and Special purpose features, apply the Systematic Sketch Simplification Strategy to create fully defined, parametric sketches, then apply the feature using the sketches just created.
   > 6. Is it done? If yes, you're finished. If no, return to step 3 and repeat as many times as necessary.
   >
   > **The Systematic Sketch Simplification Strategy**
   >
   > 1. Locate just enough information to make a simple shape. For example, a rectangular item needs nothing more than length, width, and height. If a sketch will take more than a few clicks to make and fully define, simplify before starting the sketch.
   > 2. Select or create the correct plane. Use planes in this order: default planes (Front, Side, Top), planar faces of existing solids, then newly created construction planes (rare).
   > 3. Draw an approximate shape. Ignore chamfers, fillets, and offsets at first. Avoid overlapping regions if possible, saving that detail for a separate sketch. Just get the shapes enclosed.
   > 4. Apply basic geometric relationships in this order: horizontal/vertical, tangency, parallel/perpendicular, then everything else (but not dimensions yet).
   > 5. Relate one vertex to the origin in 2 directions, using either dimensions (two, one for each axis of the sketch coordinate system) or Coincident relationships.
   > 6. Move to the next closest vertex and fully define it, in one of these ways: related to adjacent geometry in a way that captures the design intent, using dimensions or geometric relations (best); related to adjacent geometry using relationships such as parallel, perpendicular, or midpoint (good); or related to the origin using static dimensions in two directions (not proper parametric technique, and likely to cause problems if you change anything later).
   > 7. Is it fully defined? If no, return to step 6. If yes, save changes and exit Edit Sketch mode. Repeat as necessary.

### QS Parametric Flow Chart + SW Feature Guide

7. `SW Feature Quick Guide.png`  
   **Alt:** SolidWorks Feature Quick Guide, a table comparing Extrude, Revolve, Fillet, Chamfer, Hole Wizard, Combine, Linear Pattern, Circular Pattern, Shell, Loft, and Sweep by prerequisites, start command, operation, effect, defining inputs, options, best practices, and troubleshooting.  
   **Note:** Marty is remediating SW Feature Guide.pdf (Nov 17). Link to the accessible PDF right below the image as the text version.  

### QS Identifying the Seven Basic Features

8. `SW Feature Quick Guide.png`  
   **Alt:** SolidWorks Feature Quick Guide, a table comparing Extrude, Revolve, Fillet, Chamfer, Hole Wizard, Combine, Linear Pattern, Circular Pattern, Shell, Loft, and Sweep by prerequisites, start command, operation, effect, defining inputs, options, best practices, and troubleshooting.  
   **Note:** Same image. Link to the remediated PDF below it here too.  

### QS Parametric Flow Chart + SW Feature Guide

9. `2021-01-14 09_34_07-Window.png`  
   **Alt:** SolidWorks mate type icons: Angle, Belt, Cam, Coincident, Concentric, Distance, Gear, Hinge, In Place, Limit Angle, Limit Distance, Linear/Linear Coupler, Lock, Lock to Sketch, Parallel, Path Mate, Perpendicular, Profile Center, Rack and Pinion, Screw, Slot, Symmetric, Tangent, Universal Joint, and Width.  

### QS Interpreting Drawings

10. `hole-1.png`  
   **Alt:** Hole callout on a flange drawing, pointing to one of a ring of counterbored holes on an R84.00 bolt circle. The callout reads: 14X diameter 9.00 THRU; counterbore diameter 15.00, depth 8.00; countersink diameter 17.30 by 90 degrees, near side; ANSI B18.3.1M SHCS M8 x 1.0.  

11. `9b08fa0b8e8f73421a040e77c5a85f25.gif`  
   **Alt:** Example drawing title block with fields for scale, applicable specs, material, part number, designer, next assembly, final application, drawing name, drawing number, revision, and check, engineer, and approval initials. A notes box reads: unless otherwise specified, dimensions in inches, tolerances .XX plus or minus .01, .XXX plus or minus .005, fractions plus or minus 1/64, angles plus or minus 1 degree; remove all burrs and sharp corners.  

12. `Video-5-Image-Bill-of-Materials-SW-Composer-Quick-Start-Guide-615x476.jpg`  
   **Alt:** Exploded view of a bench grinder with numbered balloons pointing to each part, above a bill of materials table listing each part's description, balloon ID, and quantity (for example, Base, ID 1, quantity 1; Hex Screw Grade C, ID 14, quantity 6).  

13. `detail.png`  
   **Alt:** Detail view example. A circle labeled A on a rectangular part's corner is shown enlarged beside it as Detail A at scale 2:1.  

14. `break.png`  
   **Alt:** Break view example. A long pin drawn with zigzag break lines through its middle so it fits on the sheet, with the overall 3.750 length dimension still shown across the break.  

15. `brkoutvw2.gif`  
   **Alt:** Broken-out section example. A valve body (A) with a closed outline drawn on it, and the same part (B) with the material inside that outline cut away to show the internal passage.  

16. `2021-01-10 16_25_04-aligned section view solidworks - Google Search - Brave.png`  
   **Alt:** Aligned section example. A gear assembly's front view with a cutting line labeled A-A that bends through the center, and Section A-A beside it showing the cut assembly with numbered balloons.  

17. `crop.png`  
   **Alt:** Crop view example. A part's front view next to Detail A at scale 2:5, where the detail is cropped to a circle around one end of the part.  

### QS Sketch Relationships Quiz

18. `q8.png`  
   **Alt:** Sketch of a rectangle dimensioned 3.00 wide by 2.00 tall. The top edge has Horizontal and Parallel relations, the bottom edge Parallel, and both sides Vertical. All lines are blue. The sketch origin sits below and to the left of the rectangle, not touching it.  
   **Note:** Interim: this quiz is being reworked (roadmap backlog). Quiz image. Describes what's visible without naming the answer. Please check.  

19. `2021-01-27 12_22_15-Window.png`  
   **Alt:** Sketch with red letter labels A through I. A large circle and a smaller concentric inner circle are centered on the origin, with a separate circle to the right. A: by the large circle, next to an icon of two nested circles. B: on the right-hand circle, next to an icon of an equals sign. D: at the upper right endpoint where a horizontal line meets a diagonal line, next to a small square icon with a slash. E: on the diagonal line from the origin to D, next to an icon of two parallel slanted lines. F: at the origin, next to an icon of a square with crossed lines. G: on the horizontal line at the top, next to an icon of a single horizontal bar. H: the vertical dimension of 0.13 at the left. I: where a dash-dot construction line touches the inner circle, next to an icon of a line touching a circle.  
   **Note:** Interim: this quiz is being reworked (roadmap backlog). Matching question. Labels are described by icon shape, not by relation name, so the answer isn't given away. Please check against the answer key.  

20. `11.png`  
   **Alt:** Sketch of a rectangle rotated about 35 degrees, with dimensions 3.00 and 2.00 on two adjacent sides. Perpendicular relation icons appear at three corners, Parallel icons on the two long sides, and the lower corner sits on the origin. All lines are blue.  
   **Note:** Interim: this quiz is being reworked (roadmap backlog). Quiz image. Please check that the visible relations match the question as you intend.  

21. `q7.png`  
   **Alt:** Sketch of a four-sided shape with a 3.00 dimension on the top edge and 2.00 on the left edge. The top edge has a Horizontal relation, the left edge a Vertical relation, and the lower left corner is on the origin. The right and bottom edges are blue and visibly slanted.  
   **Note:** Interim: this quiz is being reworked (roadmap backlog). Quiz image. Please check.  

### Syllabus

22. `Competence_Hierarchy_adapted_from_Noel_Burch_by_Igor_Kokcharov.svg.png`  
   **Alt:** Pyramid of the four stages of competence, from the base up: unconscious incompetence, conscious incompetence, conscious competence, and unconscious competence at the top.  

## Batch 2: Rapid Hand Drawing

### HD Creating Orthographic Drawings

1. `Plug.JPG`  
   **Alt:** Orthographic drawing of a plug in ABS plastic, dimensions in millimeters, with a red 3D render beside it. The top view shows concentric circles with diameters 15.00 and 27.50 and 1.5 mm by 45 degree chamfers. The front view shows a 3.00 thick flange on an 8.00 tall body of diameter 20.00, with another 1.5 mm chamfer at the bottom.  
   **Note:** This page is being retired (Build Notes item 7). Alt text included in case it stays live for a while.  

### HD: Orthographic & Isometric

2. `image-ca6b75a3-1cf5-4ed1-a102-4b80791d368d.png`  
   **Alt:** Perspective construction of a block with two arched openings, drawn over colored construction lines, with a hand pointing at the drawing.  
   **Note:** Header image. Part of the assignment rewrite (Build Notes item 5).  

### HD Perspective Construction: Cubes

3. `image-1ecee4f7-395a-4333-a950-e24d157f9fb7.png`  
   **Alt:** Two-point perspective rules diagram. A magenta horizon line runs across, with the length vanishing point at the left end and the width vanishing point at the right. Green vertical lines stay perpendicular to the horizon. Blue length lines converge to the left vanishing point, and orange width lines converge to the right.  

4. `image-48a216d4-8dee-402d-9cac-151772630a05.png`  
   **Alt:** Step 1: a horizontal magenta horizon line across the page, with faint labels where the two vanishing points will go.  

5. `image-8453701f-9dab-4c9f-bd90-927c46f606ed.png`  
   **Alt:** Step 2: the horizon line with vanishing points marked near each end, length on the left and width on the right.  

6. `image-ac479b70-ac2b-4972-a437-f651bdcbe83d.png`  
   **Alt:** Step 3: a green vertical line crossing below the horizon near the middle, marking the front edge of the cube.  

7. `image-7c472e4c-fb3f-49e3-bacc-86618c0da5d8.png`  
   **Alt:** Step 4: orange lines from the top and bottom of the front edge to the width vanishing point, forming a shaded wedge.  

8. `image-8ef44166-91d4-42e7-8c98-7f9ba890023c.png`  
   **Alt:** Step 5: blue lines from the top and bottom of the front edge to the length vanishing point, forming a second wedge. Together the wedges define a prism one unit tall and infinitely wide and long.  

9. `image-bee0f20d-b51c-4dba-9265-caf439925d0c.png`  
   **Alt:** Step 6: a second green vertical line on the orange (width) wedge, setting the cube's width by eye.  

10. `image-3e2e020c-811b-4627-8ad1-7c6121ec24d6.png`  
   **Alt:** Step 7: a blue line from the top of the new vertical back to the length vanishing point.  

11. `image-7b213224-dad9-4dbe-a3ec-ae3966b81d1c.png`  
   **Alt:** Step 8, first try: a vertical on the blue (length) side placed too close to the front edge, marked with a red X as too shallow.  

12. `image-3932e6b0-e2e4-4fc2-9c04-e532550b994a.png`  
   **Alt:** Step 8, second try: a vertical on the blue side placed far to the left, marked with a red X as too long.  

13. `image-c8a74dd9-2aff-4a9b-acc4-aad47743a56e.png`  
   **Alt:** Step 8, correct: the length vertical placed between the two failed tries, so the blue face looks about as deep as the orange face is wide.  

14. `image-e53ba460-572a-44f9-8bdb-ede267c3c8f4.png`  
   **Alt:** Step 9: the remaining top corners connected to the opposite vanishing points, closing the top face of the cube.  

15. `image-ee8b9e09-09c1-4951-bf03-ac0773ca00b8.png`  
   **Alt:** Step 10: the cube's edges traced in thin black object lines over the faded construction.  

16. `image-422eb93e-d5a6-4323-947e-2e880a40162e.png`  
   **Alt:** Step 11: the cube's outline traced in a thicker black line, with the inner edges left thinner.  

17. `image-86908d67-43d4-4694-bd1f-1d03676fb673.png`  
   **Alt:** Pitfall, incorrect proportions: a box whose length side is much too long for a cube, marked with a pink X.  

18. `image-a1fd2c86-9b84-4170-b770-a96d65167d8e.png`  
   **Alt:** Pitfall, incorrect proportions: a box whose length side is much too short, almost a thin slab, marked with a pink X.  

19. `image-a06944f6-f4f8-4ff0-8ffc-4116a7a8afc2.png`  
   **Alt:** Pitfall, diverging lines: a cube whose top back edge doesn't follow the construction lines, marked with a pink X.  

20. `image-e7cc46f4-1082-4dc3-8110-5e6a1651071e.png`  
   **Alt:** Pitfall, diverging lines: a cube's bottom edge extended to the left fails to meet the length vanishing point, marked with a pink X.  

21. `image-25263d4b-cc9c-4a8e-9d08-2c79ec34ba7e.png`  
   **Alt:** Pitfall, parallel lines: a cube whose width edges are drawn parallel, as in an isometric, instead of converging to the width vanishing point. Marked with a pink X.  

22. `image-eedbe2d0-50f9-47d7-a555-487aa328949d.png`  
   **Alt:** Pitfall, slanted verticals: a cube whose side edges lean inward instead of standing perpendicular to the horizon, marked with pink X's.  

23. `image-8f5e0dc0-9d6f-4de2-b179-501b5cc4f59d.png`  
   **Alt:** Pitfall, forced perspective: a cube drawn far below the horizon with vanishing points close together, so its bottom corner stretches into a steep point.  

24. `image-80b833b6-0093-4945-802e-a22cea08f480.png`  
   **Alt:** A sheet of paper drawn below a horizon line whose vanishing points sit well beyond the paper's edges, with a cube constructed on the paper.  

25. `image-76668199-ce5c-4c2a-8b6a-35eaac0c0361.png`  
   **Alt:** A blank sheet of paper, the starting point when the horizon and vanishing points are off the page.  

26. `image-0090d632-102e-46d5-ae33-01a720a8196d.png`  
   **Alt:** Practical step 1: one green vertical line in the middle of the paper, setting the cube's front edge and height.  

27. `image-df9494dc-2de1-4c12-857e-3348aec8b704.png`  
   **Alt:** Practical step 2: an orange line from the top of the vertical, rising gently to the right toward an imagined width vanishing point.  

28. `image-520f2a56-5339-4449-a0e2-4648bc51ca69.png`  
   **Alt:** Practical step 3: a second orange line from the bottom of the vertical, angled more steeply so the two lines would meet far off the page.  

29. `image-9c53e384-1d1d-4874-b185-1c6e05270f85.png`  
   **Alt:** Practical step 4: two blue lines from the top and bottom of the vertical going left toward an imagined length vanishing point.  

30. `image-c77e9a83-1024-474a-99fe-315ccde23aa9.png`  
   **Alt:** Practical step 5: two more green verticals, one on each side, setting the width and length. The blue side is shorter (more foreshortened) than the orange side.  

31. `image-83b27e81-fd34-43cb-8132-8ec9e7cc2999.png`  
   **Alt:** Practical step 6: blue and orange lines across the top closing the top face, each heading toward its own vanishing point so none are parallel.  

32. `image-d924f3e9-75f4-4a0e-8cf4-5086474e8f0f.png`  
   **Alt:** Practical step 7: the cube's edges traced in thin black object lines over the faded construction.  

33. `image-33abae90-3a59-44d4-bcc5-f9fd81e86949.png`  
   **Alt:** Practical step 8: the cube's outline traced in a thicker black line, with the inner edges left thinner.  

### HD: Cubes

34. `image-0d5d1987-c0b9-4487-a97d-cfb558b48163.png`  
   **Alt:** Example page: three cubes in two-point perspective sharing one horizon and both vanishing points, all visible on the page, with construction lines and darker outlines.  

35. `image-6d80b0c4-ad32-478d-9f89-3f85b39fa37e.png`  
   **Alt:** Example page: three cubes in mild perspective with light construction lines and darker outlines. The horizon and vanishing points are not drawn.  

36. `image-02e1d42a-13ef-4deb-beaa-d0ea66c01170.png`  
   **Alt:** The same three cubes zoomed out on a gray background, showing the blue horizon and vanishing points far beyond the edges of the paper.  

37. `image-9f2cbd6d-c400-4e5d-9624-4a7fc193b0db.png`  
   **Alt:** Example rectangular prism, one unit wide, three units long, and one unit tall, built by repeating the cube unit with diagonal construction lines, with a thick outline.  

### HD Perspective Construction: Cylinders

38. `image-1ecee4f7-395a-4333-a950-e24d157f9fb7.png`  
   **Alt:** Two-point perspective rules diagram. A magenta horizon line runs across, with the length vanishing point at the left end and the width vanishing point at the right. Green vertical lines stay perpendicular to the horizon. Blue length lines converge to the left vanishing point, and orange width lines converge to the right.  

39. `image-dcd1e538-76c9-434f-bf73-0dc803eb50f9.png`  
   **Alt:** A horizontal cylinder one unit in diameter sitting inside a one-unit cube drawn in two-point perspective. Each circular end is an ellipse fitted inside a square face of the cube.  

40. `image-e54dd22d-b6fa-4197-b23b-8a6902bb95ad.png`  
   **Alt:** A horizontal cylinder in a cube with its front ellipse labeled. The minor axis runs along the cylinder's axis toward the length vanishing point, and the major axis crosses it at 90 degrees.  

41. `image-567b7a54-f85c-46ee-a726-e528bd838495.png`  
   **Alt:** Left: an ellipse with its major and minor axes crossing at a right angle. Right: a pencil drawn as a cylinder, with an orange line through its lead showing that the minor axis of each end ellipse lines up with the pencil's axis.  

42. `image-5526eb3c-c28a-4cc8-92fb-2ff0f2720c2c.png`  
   **Alt:** Incorrect versus correct cylinders. Incorrect: ellipses with pointed corners where they meet the cylinder walls. Correct: ellipses that flow smoothly into the walls with no corners.  

43. `image-ad8fc237-6191-469e-9f7d-ff6d9f3d897c.png`  
   **Alt:** A cylinder's front ellipse in a square face, with red dots where the ellipse touches the middle of each edge of the square. Red dotted lines connect opposite dots, and they are not the same as the pink major and minor axes.  

44. `image-209484fa-4627-483c-811b-3d01e6722cc7.png`  
   **Alt:** Vertical cylinder step 1: a cube laid out in two-point perspective in light construction lines.  

45. `image-e354a789-d45f-47e2-a5e2-dd8149c6d8bd.png`  
   **Alt:** Vertical cylinder step 2: purple ellipses fitted into the top and bottom faces of the cube. The top ellipse is thin and the bottom one rounder.  

46. `image-4da88037-6710-437a-bc0e-519e9e955c35.png`  
   **Alt:** Vertical cylinder step 3: vertical purple lines connecting the outer edges of the two ellipses.  

47. `image-c025902b-e845-4980-aa3e-39167e8a8340.png`  
   **Alt:** Vertical cylinder: curved arrows at each place a wall meets an ellipse, labeled smooth tangency.  

48. `image-84f2b15d-f863-45ee-a73c-c00c577f9301.png`  
   **Alt:** Vertical cylinder inked with thin object lines, but the hidden back half of the bottom ellipse is left drawn and marked with a red X.  

49. `image-0152d618-992f-4ab7-9c7e-679f7eb3ac50.png`  
   **Alt:** Vertical cylinder inked correctly, with only the front half of the bottom ellipse drawn.  

50. `image-e3ced11a-3f67-4aab-aaad-f1d675ee42d0.png`  
   **Alt:** The vertical cylinder with its outline traced in a thicker black line.  

51. `image-72f718f5-7a3b-485b-8bb0-6fcba3a9e1cf.png`  
   **Alt:** Horizontal cylinder step 1: a long rectangular prism in two-point perspective, with a cube-sized section marked at each end.  

52. `image-d2802e9f-66ce-41b1-a745-e5d3b37e609e.png`  
   **Alt:** Horizontal cylinder step 2: dashed magenta lines crossing at the center of the prism's front face, connecting the midpoints of its edges.  

53. `image-6b78c9ce-ca64-4dae-8646-4c4bf1ccbb80.png`  
   **Alt:** Horizontal cylinder step 3: a dashed magenta line from the face's center back toward the length vanishing point, labeled minor axis.  

54. `image-33756bf3-e1e6-495a-8697-9a0742df1af0.png`  
   **Alt:** Horizontal cylinder step 4: a dashed magenta line through the face's center at 90 degrees to the minor axis, labeled major axis.  

55. `image-40c086b8-1e31-42e0-811e-6bf2ba1cfead.png`  
   **Alt:** Horizontal cylinder step 5: a magenta ellipse on the front face, passing through the midpoints of all four edges.  

56. `image-d3bcee3e-38f8-4aac-969e-09ec63b11a9a.png`  
   **Alt:** Horizontal cylinder step 6: a second ellipse on the far end, rounder than the front ellipse, with its major axis at the same angle.  

57. `image-5fb33143-ba0b-4053-ae0a-d76977b518c1.png`  
   **Alt:** Horizontal cylinder step 7: two magenta lines connecting the outer edges of the near and far ellipses, converging toward the vanishing point.  

58. `image-4b94aeae-17e6-45a7-8535-005d5caff760.png`  
   **Alt:** Correct horizontal cylinder: curved arrows where the side lines meet each ellipse, showing smooth tangency.  

59. `image-ce696612-ff6b-4668-aa79-1915112fb8fa.png`  
   **Alt:** Incorrect horizontal cylinder: the ellipses come to points where they meet the side lines, forming cat-eye shapes, marked with red X's.  

60. `image-611abc57-92cf-4b0e-89ec-e6e11cb150bf.png`  
   **Alt:** The horizontal cylinder inked with thin object lines, with the hidden part of the far ellipse left out.  

61. `image-29143aaa-5118-4253-a216-3064e197779d.png`  
   **Alt:** The horizontal cylinder with its outline traced in a thicker black line.  

### HD: Cylinders

62. `image-464bf854-93c9-4810-9e43-d2b9d8a09ea5.png`  
   **Alt:** Example page: three vertical cylinders in two-point perspective, tall, narrow, and short and wide, with light construction boxes and darker outlines. One is annotated smooth tangency.  

63. `image-176398e8-76a8-4565-8a7b-066b0d7b1121.png`  
   **Alt:** Example page: three horizontal cylinders in two-point perspective with light construction lines and darker outlines.  

### HD: Booleans & Complex Forms

64. `image-bb757742-fa7e-430f-8dc3-84dc14e34acd.png`  
   **Alt:** Example from a camera: a three-view orthographic sketch (top, front, and side views aligned on a light grid) beside a perspective drawing of the same compact camera with a round lens and viewfinder.  
   **Note:** The assignment text now centers on the block and mouse examples. You may want to replace the camera images with those figures.  

65. `image-2694c781-5ea5-49af-b920-c0664ac3c638.png`  
   **Alt:** Example three-view orthographic sketch of a compact camera: top view above, front view below it showing the lens and viewfinder, and right side view beside the front view, all aligned on light projection lines.  

66. `image-45d3055d-a084-4c54-bcb8-397740b96a38.png`  
   **Alt:** Example construction page: the camera built in light gray perspective lines from a rectangular box and three stacked cylinders for the lens.  

67. `image-7a876be9-8e1d-4dfe-bde4-133d9603c8ea.png`  
   **Alt:** Example traced overlay: a clean black line drawing of the camera in perspective, with medium object lines and a thicker outline, and no shading.  

## Batch 3: A1 Making Perfect Parts

### A1 Measurement Practice

1. `goggles.png`  
   **Alt:** Rendered model of swim-style goggles with a clear lens, gray frame with orange trim, and a black woven strap.  

2. `goggles2.png`  
   **Alt:** The goggles from behind, with the edges of the strap highlighted in green to show the edges to select for measurement.  
   **Note:** Quiz image. Describes what's visible without naming the answer. Please check against the answer key.  

3. `lens.png`  
   **Alt:** Side view of the goggles with the blue lens highlighted, showing the lens's thickness from front to back.  
   **Note:** Quiz image. Describes what's visible without naming the answer. Please check against the answer key.  

### A1 Fully Defining Patterns

4. `2021-01-11 16_58_22-SOLIDWORKS Education Edition - Instructional Use Only - [Sketch1 of CirclePatter.png`  
   **Alt:** Sketch of ten equal circles arranged in a ring, all blue (under defined), with a pattern count of 10 shown. The circle at the far left has a diameter of 2.00 and is centered on the origin, with label A at its center. Label B points to the center of the circle at the far right.  
   **Note:** Quiz image. Describes what's visible without naming the answer. Please check against the answer key.  

5. `2.png`  
   **Alt:** The same ring of ten circles, now fully defined, with their centers on a dash-dot construction circle and a horizontal centerline through the far left and far right circles. A horizontal dimension marked with a question mark spans from the outer edge of the far left circle to the outer edge of the far right circle.  
   **Note:** Quiz image. Describes what's visible without naming the answer. Please check against the answer key.  

### A1 Troubleshooting Sketches

6. `extra1-1.png`  
   **Alt:** Shaded sketch profile: a 2.00 wide bottom edge, a vertical right edge, and a 0.87 wide top edge, with the left side made of a short straight segment at 95 degrees to the top and an R1.88 arc down to the origin. A vertical line also runs up inside the shape from the bottom edge to the top edge, with a 3.00 dimension.  
   **Note:** Quiz image. Describes what's visible without naming the answer. Please check against the answer key.  

7. `extra2-1.png`  
   **Alt:** Shaded S-shaped sketch profile made of arcs: it rises from a vertical left edge (dimension A), curves up and over in a large arch, and comes back down to a vertical line at the right (dimension B). The arcs are blue (under defined).  
   **Note:** The linked file define1.SLDPRT holds the actual sketch.  

8. `extra3-1.png`  
   **Alt:** The S-shaped sketch fully defined with its perimeter selected in green, beside the SolidWorks Measure dialog listing Arc1 through Arc4 and Line1. The Total Length value is replaced by a question mark circled in red.  
   **Note:** Quiz image. Describes what's visible without naming the answer. Please check against the answer key.  

9. `extra4-1.png`  
   **Alt:** Sketch of a regular hexagon around a dash-dot construction circle with a diameter of 3.00, centered on the origin.  
   **Note:** Quiz image. Describes what's visible without naming the answer. Please check against the answer key.  

### A1 Extruded Solids (Ribbon, Tank)

10. `Tank1-2.png`  
   **Alt:** SolidWorks Extruded Forms Practice: Tank, dimensions in inches. Top, front, and right views, a section view D-D, and a blue 3D render of a rounded tank with a small round input on top and an outlet spout at the bottom. Full dimensions are in the linked Tank PDF.  
   **Note:** Used twice in this quiz. Dimensioned drawing: the alt points to Tank_accessible.pdf for the full dimensions.  

11. `15.png`  
   **Alt:** SolidWorks Quiz: Ribbon, dimensions in inches. Three orthographic views and two 3D views of a closed ribbon loop with a twist. Each view shows a 1.600 by 1.600 rounded square with R.500 inside corners and R.900 outside corners, 2.000 overall, and a .400 thick wall. A note under one 3D view says Think simple!  
   **Note:** Ribbon.PDF (the linked drawing) is not marked accessible.  

### A1 Revolved Solids (Hex Key, Screw Bit)

12. `2021-02-03 19_18_23-AllenKey.pdf - Adobe Acrobat Pro DC.png`  
   **Alt:** Allen Key Exercise, inches, stainless steel (ferritic). An L-shaped hex key with a 2.00 long leg and a 0.75 short leg, with a hex cross section 0.125 across flats. Detail A at scale 6 to 1 shows the normal hexagon with 60 degree angles. A 3D render shows the bent key.  
   **Note:** Dimensioned drawing. Full details in AllenKey-1_accessible.pdf.  

13. `ScrewBit2.png`  
   **Alt:** Screw Bit drawing, MMGS, stainless steel (ferritic), density 7800 kilograms per cubic meter. A hex bit 17.00 long, with a normal hexagon 6.00 across corners and 4.00 across flats, a 4.00 long tip with 2X R1.00, an R4.50 transition, and 45 degree chamfers of 0.50 and 1.00 at the ends. A 3D render is included.  
   **Note:** Dimensioned drawing. Please check the hexagon dimensions (6.00 and 4.00 TYP) against Screw_Bit_accessible.pdf.  

14. `ScrewBit3.png`  
   **Alt:** The same Screw Bit drawing with the 17.00 length crossed out and replaced by 37.00 in orange handwriting.  

### A1 Variables & Configurations

15. `a-1.png`  
   **Alt:** A lever part in SolidWorks with a slot's floor highlighted in blue. Two dimensions on the slot, 1.00 and 20.00, are each marked with a sigma symbol.  
   **Note:** Quiz image. Describes what's visible without naming the answer. Please check against the answer key.  

16. `d-2.png`  
   **Alt:** SolidWorks Modify Configurations table for configurations B, C, D, and Default. Columns show suppress states and values for Sketch2 lever diameter and lever length, LPattern1 number of slots, Fillet4, Boss-Extrude4 depth, and Fillet1. The question text lists the values to enter for configuration D.  

17. `e-1-1.png`  
   **Alt:** SolidWorks FeatureManager tree with Boss-Extrude3, Fillet3, Chamfer2, and Cut-Extrude3 selected, beside the part with the matching boss highlighted in blue.  

### A1 Equations: Don't Forget the Equals Sign or the Quotation Marks

18. `2021-05-14 21_59_25-Window.png`  
   **Alt:** Magenta CSWA practice part drawing: section views HH-HH, JJ-JJ, and KK-KK of a square base with two horizontal tubes meeting at a corner, an R15 fillet, a 6X R10 pocket, and a hole, with variable dimensions A, B, C, and D. A 3D view shows the part. Full dimensions are in the linked CSWA6 PDF.  
   **Note:** Dimensioned drawing. Full details in CSWA6_Challenge-1_accessible.pdf.  

19. `CSWA6-1.png`  
   **Alt:** The full CSWA6 drawing set: front and side views with tube diameters marked as variables, the three section views HH-HH, JJ-JJ, and KK-KK, and a 3D view. Full dimensions are in the linked CSWA6 PDF.  

### A1 Multi-Body Modeling (V-Block)

20. `Vblock-1.JPG`  
   **Alt:** Rendered V-block assembly: a blue block with V-shaped grooves, a gray U-shaped yoke clamped over it, and a red pin passing down through the yoke.  
   **Note:** Full dimensions in Vblock-1_accessible.pdf.  

21. `vblock.png`  
   **Alt:** Top view of the V-block with the gray yoke over it, showing the round hole through the top of the yoke.  

### A1 Assembly Practice

22. `image-6.png`  
   **Alt:** Chain assembly of yellow links joined by green pins, with X, Y, and Z axes at the first pin. Balloon 1 points to a pin, balloon 2 to a pin hole, and balloon 3 to a link. Angles A, B, and C are marked between neighboring links.  

23. `intro.png`  
   **Alt:** The same chain assembly of yellow links and green pins, with balloons 1 to 3, angles A, B, and C, and the X, Y, and Z axes at the first pin.  
   **Note:** This image looks identical to the one above it in the same quiz. You might keep just one.  

## Batch 4: A2 Putting It All Together

### A2 Daisy Cylinders

1. `Untitled Project.gif`  
   **Alt:** Animation of the Daisy Cylinders mechanism: five see-through cylinder capsules arranged in a star around a central crank, with blue pistons and one yellow piston sliding in and out as the crank turns.  
   **Note:** Animated GIF, about 30 seconds, loops forever. WCAG 2.2.2 needs a way to pause motion longer than 5 seconds. Options: replace it with a Kaltura video, or use a still frame that links to the animation.  

2. `Court Piston.png`  
   **Alt:** Blue rendered Court Piston: a ball end with two slots, joined by a bent flat arm to a round eye with a hole at the far end.  

3. `court.png`  
   **Alt:** Daisy Cylinders Exercise drawing of the Court Piston, IPS, 6061-T6 aluminum: top, front, and side views, section A-A, and a 3D view. Key dimensions include a 6.00 arm length, R0.50 eye with diameter 0.5000 THRU, diameter 2.50 ball, and diameter 0.75 x3 slots centered on the edge.  
   **Note:** Dimensioned drawing. Alt names the part and points to the linked accessible PDF for full dimensions. (Daisy_Cylinders_accessible.pdf)  

4. `Queen.png`  
   **Alt:** Yellow rendered Queen Piston: a ball end with a groove, joined by a bent flat arm to a five-sided plate with a center hole and short pins underneath.  

5. `queen.png`  
   **Alt:** Daisy Cylinders Exercise drawing of the Queen Piston, IPS, 6061-T6 aluminum: top, front, and side views, section A-A, and a 3D view. The pentagon plate has a diameter 0.50 THRU center hole, four diameter 0.50 pins at 72 degrees, and R0.50 corners. The arm and ball match the Court Piston geometry.  
   **Note:** Dimensioned drawing. Alt names the part and points to the linked accessible PDF for full dimensions. (Daisy_Cylinders_accessible.pdf)  

6. `Crank.png`  
   **Alt:** Dark gray rendered Crank: a tapered flat handle on top of a vertical round post that ends in a collar and a thin shaft.  

7. `crank.png`  
   **Alt:** Daisy Cylinders Exercise drawing of the Crank, IPS, 6061-T6 aluminum: front, side, and top views and a 3D view. A 9.25 long tapered handle, a diameter 1.50 post 4.00 tall, a 1.00 collar, a 2.00 long shaft, and R1.00 x4 corners on the handle.  
   **Note:** Dimensioned drawing. Alt names the part and points to the linked accessible PDF for full dimensions. (Daisy_Cylinders_accessible.pdf)  

8. `Cylinder.png`  
   **Alt:** See-through rendered Cylinder Capsule: a rounded cylinder with a flat chamfered end, a raised oval exhaust port on top, and a slot along the bottom.  

9. `capsule.png`  
   **Alt:** Daisy Cylinders Exercise drawing of the Cylinder Capsule, IPS, 6061-T6 aluminum: top, front, and side views, section A-A at 1 to 2, and a 3D view. Overall 8.00 long, diameter 3.00 outside and 2.50 inside, R1.25 rounded end, a 36 degree x2 pointed end, and a raised exhaust port 1.50 wide.  
   **Note:** Dimensioned drawing. Alt names the part and points to the linked accessible PDF for full dimensions. (Daisy_Cylinders_accessible.pdf)  

10. `assembly2.png`  
   **Alt:** Top view of the assembled Daisy Cylinders: five see-through capsules in a star, each holding a piston, all linked to the crank at the center, with the crank handle sticking out to one side.  

11. `assembly.png`  
   **Alt:** Side view of the assembled Daisy Cylinders, showing the pistons inside the capsules, the yellow Queen Piston on top of the stack at the center, and the crank shaft running down through the middle.  

12. `tangent.gif`  
   **Alt:** Short animation inside one capsule, flashing the round inner face of the capsule and the ball face of the piston that are mated together.  
   **Note:** Animated GIF, about 2 seconds, loops forever. Set it to play once, or a few times totaling under 5 seconds.  

13. `image-7dfcdaa5-697a-48eb-a046-a32194691024.png`  
   **Alt:** Side view of the Daisy Cylinders assembly with a blue vertical line through the center of the crank, showing the assembly plane and the crank plane mated together.  

14. `image-7b13f2c6-7f80-4018-b03b-f869d7b1a48f.png`  
   **Alt:** Top view of the Daisy Cylinders assembly with a blue vertical line through the crank's center, showing the same two coplanar planes from above.  

15. `image-77578b80-d6bd-45c7-afdf-3594f009c1c1.png`  
   **Alt:** Top view of the fully mated assembly. A curved arc marked with a question mark spans from one blue Court Piston arm to the orange Queen Piston arm.  
   **Note:** Quiz image. Describes what's visible without naming the answer. Please check against the answer key.  

16. `image-6d447eb3-c2eb-40ed-910f-91a5372565f2.png`  
   **Alt:** SolidWorks File menu open with Pack and Go highlighted.  

### A2 Lid and Cap Challenge

17. `CapChallenge4.png`  
   **Alt:** Rendered flip-top cap: a round base with a center hole in its top deck and a thumb notch in the side, and a lid attached by a thin living hinge, standing open.  

18. `image-7.png`  
   **Alt:** Lid and Cap Challenge, Part A, MMGS, polyethylene cross-linked, density 950 kilograms per cubic meter. Global variables A = 29.5, B = 1.5, C = 115 degrees. Top and front views with section D-D at 1.5 to 1, Detail E and Detail F at 3 to 1, and a 3D view. Dimensions include diameter A, wall thickness B, B times 2, hinge angle C, 11.00, 9.00, 6.00, diameter 4.00, and R3.00.  
   **Note:** Dimensioned drawing. Full details in Lid_and_Cap_Challenge_2021_accessible.pdf.  

19. `CapChallenge2.png`  
   **Alt:** Lid and Cap Challenge, Part B. Add the new feature shown, update global variables to A = 32, B = 2, C = 136 degrees, and find the mass. Views include section G-G and Detail H at 5 to 1, showing a small dispensing hole through the deck with R1.25, R0.75, 1.50, 1.00, and 4.00 dimensions.  

20. `CapChallenge3.png`  
   **Alt:** Lid and Cap Challenge, Part C. Add the new feature shown, update global variables to A = 28, B = 1, C = 78 degrees, and find the mass. Views include section I-I and Detail J at 5 to 1, showing a plug inside the lid with R2.50, 5.00, and diameter 1.50 dimensions.  

### A2 Refining a Mechanical Design

21. `slotbearingsuface.png`  
   **Alt:** Close-up of the QRMech frame's rectangular tube with its inner bottom face highlighted in blue, and the yellow slide sitting inside it.  

22. `Slot distance.png`  
   **Alt:** Close-up of the shoulder bolt in the vertical slot of part 1, with a dimension showing it set at 37 percent of the slot's length from the bottom. The red C-shaped handle and blue slotted link are nearby.  
   **Note:** Used twice in this quiz.  

23. `m5_1.png`  
   **Alt:** See-through view of the assembly showing a socket button head cap screw through the blue slotted link.  

24. `m5_2.png`  
   **Alt:** See-through view showing three socket button head cap screws holding the maroon bracket to the frame.  

25. `24q3.png`  
   **Alt:** The blue link (part 3) and the gray wobble arm (part 5) meeting at a pin, with an angle dimension of 165 degrees between them.  

26. `24q4.png`  
   **Alt:** Feedback image: the slotted link highlighted in green, with a measurement tag reading Dist 0.25 millimeters to the frame.  
   **Note:** Answer feedback image, used for both the correct and incorrect responses.  

27. `24q5.png`  
   **Alt:** Side view of the QRMech assembly with part 4 and part 5 set at 90 degrees to each other.  

28. `volume2-1.png`  
   **Alt:** Feedback image, side view: the blue link pressed against the frame, with small red regions marking where the parts interfere.  
   **Note:** Answer feedback image, used three times in this quiz.  

29. `volume.png`  
   **Alt:** Close-up of the assembly with one small red interference region highlighted near the screw.  
   **Note:** Quiz image. Describes what's visible without naming the answer. Please check against the answer key.  

30. `Bracket.png`  
   **Alt:** The red QRMech Bracket (part 6), an L-shaped bracket with a three-hole triangular foot. Dimension A (Height) runs up the full height and dimension B (Offset) up to the foot.  

31. `24q6.png`  
   **Alt:** The link and the wobble lever meeting at a pin, with a curved arrow and a question mark marking the angle between them.  
   **Note:** Quiz image. Describes what's visible without naming the answer. Please check against the answer key.  

### A2 Loft and Sweep: Phone

32. `Phone2-5-1.JPG`  
   **Alt:** Drawing of a telephone handset built from a loft, with a 3D view and top, front, and end views. Loft sketches 1, 2, and 3 are labeled along the handle. Dimensions include R0.100, R0.875 at each end, 3.00 from center to each end, 4.00, diameter 1.95 cups, and Dome Feature 0.200 inch x2.  
   **Note:** Dimensioned drawing. Full details in Phone-2-1_accessible.pdf.  

33. `Base-1.JPG`  
   **Alt:** Drawing of the phone base: a flared block 6.00 by 5.25 and 3.00 tall, with a cavity cut using the phone part, 0.1 inch chamfers, 1 inch fillets, and an extrude with a 45 degree draft angle. The origin is on the same plane as the handle's circle sketches. A brown 3D view is included.  
   **Note:** Dimensioned drawing. Full details in Base-1-1_accessible.pdf.  

34. `base2-1.png`  
   **Alt:** The same phone base drawing with fillets and chamfers removed for clarity: 6.00 by 5.25 by 3.00, a 45 degree draft, and the cavity created using the phone part.  
   **Note:** Full details in Base_NoFillet-1_accessible.pdf.  

35. `cswp8_3-1-1.png`  
   **Alt:** The phone on its base with a cord path drawn as a spline from the handset to a boss on the base's front. The spline handles are labeled with weights of 20 at the handset end and 10 at the base end.  

36. `cswp8_4-1.png`  
   **Alt:** Another angle of the same spline cord path, showing the handle weights of 20 at the handset and 10 at the base.  

### A2 Drawing Tools Quiz

37. `assembly.jpg`  
   **Alt:** Drawing of the QRMech linkage assembly with balloons 1 through 12. Some of the moving links are drawn a second time in dashed lines at a different position.  
   **Note:** Interim: this quiz is being reworked (roadmap backlog). Quiz image. Describes what's visible without naming the answer. Please check against the answer key.  

38. `view1.jpg`  
   **Alt:** Left: front view of a gear assembly with a cutting line labeled A at each end. Right: a 3D view of the same assembly with a wedge-shaped section cut away to show the internal parts, surrounded by about 28 numbered circular labels on leader lines.  
   **Note:** Interim: this quiz is being reworked (roadmap backlog). Quiz image. Describes what's visible without naming the answer. Please check against the answer key. Used in two questions.  

39. `view.png`  
   **Alt:** Left: an orange part in 3D with an irregular patch of its wall removed to show the inside. Right: a drawing view of the part where a region bounded by a jagged freehand line is cut open and hatched, showing internal geometry.  
   **Note:** Interim: this quiz is being reworked (roadmap backlog). Quiz image. Describes what's visible without naming the answer. Please check against the answer key.  

40. `h.png`  
   **Alt:** Section B-B at scale 1 to 5 of the QRMech linkage assembly. The frame's cut faces are filled solid orange, the links are blue and gray, and balloons label parts 4, 8, 9, 10, and 11 with quantities.  
   **Note:** Interim: this quiz is being reworked (roadmap backlog). Quiz image. Describes what's visible without naming the answer. Please check against the answer key.  

41. `ht.jpg`  
   **Alt:** A plate drawing with six holes tagged A1 to A4, B1, and B2, an X and Y origin at the lower left, and a table above it with columns Tag, X Loc, Y Loc, and Size. A1: 90.00, 12.50 millimeters. A2: 45.00, 12.50. A3: 90.00, 37.50. A4: 45.00, 37.50. All four A holes are diameter 4.200 millimeters THRU. B1: 15.00, 12.50. B2: 15.00, 37.50. Both B holes are diameter 4.800 millimeters THRU.  
   **Note:** Interim: this quiz is being reworked (roadmap backlog). Quiz image. Describes what's visible without naming the answer. Please check against the answer key.  

## Batch 5: Pro CSWP Prep

### Pro Direct Modeling

1. `p1.png`  
   **Alt:** Rendered steel bracket on an orange background: a flat base plate with a hole, rising into an angled arm with an open pocket, and a U-shaped clevis at one end.  

2. `StartingPoint.JPG`  
   **Alt:** Direct Modeling Exercise, Starting Point, MMGS to two decimals, AISI 1020 steel. Section A-A, top, front, and side views, and a 3D view of the bracket, with a 17.50 height and 10.00 dimension called out.  

3. `EndingPoint.JPG`  
   **Alt:** Direct Modeling Exercise, Ending Point, MMGS to two decimals, AISI 1020 steel. The same views with changes: a 3.00 degree slope added to the base, a 9.50 height, 16.00 replacing 10.00, and a note to remove the cavity and hole on one side of the part. A note at the bottom says to use Hide/Show Temporary Axes to reveal the axis of rotation.  

4. `p2.png`  
   **Alt:** The modified bracket rendered on a blue background, seen from the clevis end.  

5. `p3.png`  
   **Alt:** The modified bracket from above, showing the angled arm and the clevis with one hole.  

6. `p4.png`  
   **Alt:** The modified bracket from the opposite side, showing the clevis end and the solid face where the cavity was removed.  

### Pro That One Part

7. `onepart.png`  
   **Alt:** Rendered aluminum arm on a green background: a large round hub joined by an angled web to a small round boss.  

8. `Phase 1-1.JPG`  
   **Alt:** That One Part, Phase 1, MMGS to two decimals. Top, front, and side views and a 3D view. A diameter 60.00 hub with a diameter 45.00 bore, 125.00 center distance to a diameter 25.00 boss with a diameter 15.00 hole, a diameter 8.80 THRU M10x1.25 tapped hole, 50.00 height, a 139.40 degree bend, R20.00 4x, and 6.00 web thickness.  
   **Note:** Dimensioned drawing. Full details in CSWP4_That_Green_Part_All_Stages_accessible.pdf if it covers this part. Otherwise the drawing needs an accessible PDF.  

9. `Phase 2-1.JPG`  
   **Alt:** That One Part, Phase 2: the same part with 4.00 degree typical draft added and Section A-A at 1 to 1 showing the web cross-section. Other dimensions are unchanged from Phase 1.  

10. `Phase 3-1.JPG`  
   **Alt:** That One Part, Phase 3: a slot added in the web, centered on the fillet center, with R18.00 and R3.00 radii and 10.00, 18.00, 6.00, and 36.00 locating dimensions. Section A-A at 1 to 1 shows a 4.00 dimension.  

### Pro That Green Part

11. `ThatOtherPart.png`  
   **Alt:** Rendered green bracket: two triangular plates joined by webs, with a large hole at one corner, small holes at the others, and open pockets.  

12. `CSWP4_That_Green_Part_Stage 1.jpg`  
   **Alt:** That Green Part, Stage 1 drawing: front and side views, Section A-A at 2 to 1, and a 3D view. Dimensions include 30.00, 20.00, 12.50, 5.00, 3.00, 25.00, 42.00, 15.00, diameter 20.00 and 10.00 holes, diameter 5.00 and 10.00, R7.50, and 5.00 TYP.  
   **Note:** Dimensioned drawing. Full details in CSWP4_That_Green_Part_All_Stages_accessible.pdf.  

13. `CSWP4_That_Green_Part_Stage 2.jpg`  
   **Alt:** That Green Part, Stage 2 drawing: Section D-D at 2 to 1 shows a 60 degree angle, 2.50 wall widths, 10.00, and 4.00. Front and side views include 5.00 TYP, R2.00, and 25.00.  

14. `CSWP4_That_Green_Part_Stage 3.jpg`  
   **Alt:** That Green Part, Stage 3 drawing: Section A-A and Section C-C at 2 to 1, Detail B at 10 to 1 showing R0.50 fillets and 1.00 wall typical, and Detail D at 5 to 1 showing 1.00 and 2.00.  

15. `CSWP4_That_Green_Part_Stage 4.jpg`  
   **Alt:** That Green Part, Stage 4 (final) drawing: Section B-B at 2 to 1 with 8.00, 3.00, and 2.50, Detail C at 10 to 1 with R0.50 fillet typical, and a front view with 1.00 wall typical, 2.00, diameter 14.00 and 10.00, 10.00, and 42.00.  

16. `4_1.png`  
   **Alt:** The final green part rendered from the front, showing the two triangular plates, holes, and pockets.  

17. `4_2.png`  
   **Alt:** The final green part with edges highlighted in light blue around its pocket and hole outlines.  

18. `4_3.png`  
   **Alt:** Section view of the final green part, cut to show the thin-walled channel shape of the webs, with blue cut faces.  

### Pro 3D Sketching Practice

19. `image-8ab526d6-6419-4ccc-8628-b947de3058fe.png`  
   **Alt:** Shaded blue 3D solid: a flat-topped block with angled faces on all sides and a triangular notch cut into the front.  

20. `nq4hu933slk81.png`  
   **Alt:** Isometric drawing of the same solid with red dimensions: 70, 65, 55, 35, 25, 20, 10 (several), 5, and two 60 degree angles. Notes read Unit System MMGS, Material 1060 Alloy 2700 kilograms per cubic meter, Final Mass 264.83 grams followed by two question marks. A CADNurd watermark is across the drawing.  
   **Note:** Used with permission from CADNurd (confirmed by Marty, Nov 17). Its Final Mass note isn't what the quiz asks (total length of all edges), so it may confuse students.  

### Pro SW Wizard: Chains in Assembly

21. `chain1.png`  
   **Alt:** Rendered chain drive on a brushed metal stand: a roller chain wrapped around four sprockets, one of them on a blue pivoting tensioner arm.  

22. `sw_chain_1.png`  
   **Alt:** The stand on a yellow background with four sprockets and the blue tensioner arm, before the chain is added.  

23. `SW_Wizard_Chain.JPG`  
   **Alt:** Side view of the sprocket stand with balloons and a bill of materials: 1 Base, 2 Link, 3 6280K641 (quantity 2), 4 6280K661, 5 6280K691, 8 Pin (quantity 3), 9 Pin_Short.  

24. `SW_Wizard_Chain_2.JPG`  
   **Alt:** Front 3D view of the same sprocket stand with the same balloons and bill of materials.  
   **Note:** Used twice in this quiz.  

25. `sw_chain_3.png`  
   **Alt:** Close-up of one sprocket with a thin line traced around its teeth, showing the engagement diameter edge to select.  

26. `sw_chain_4.png`  
   **Alt:** The stand with a blue belt path wrapped around the three fixed sprockets, skipping the tensioner.  

27. `sw_chain_5.png`  
   **Alt:** Two single chain links, one dark and one outlined, floating above the stand near two sprockets on the belt path.  

28. `sw_chain_10.png`  
   **Alt:** SolidWorks FeatureManager tree listing sprocket, ChainLink, ChainLink2, and Pin components, with the cursor on the Assembly Visualization tab.  

29. `sw_chain_11.png`  
   **Alt:** Chain wrapped around all four sprockets, including the one on the blue tensioner arm, with the belt path highlighted in yellow.  

30. `sw_chain_12.png`  
   **Alt:** The stand rotated, showing the chain and the tensioner arm in sketch, with an R.50 and a 2.50 center-to-center dimension.  

31. `sw_chain_13.png`  
   **Alt:** The chain rerouted so it wraps the other way around the tensioner sprocket, forming a zigzag between the four sprockets.  

32. `sw_chain_14.png`  
   **Alt:** Close-up of the blue tensioner arm and its sprocket next to the vertical edge of the base.  
   **Note:** Quiz image. Describes what's visible without naming the answer. Please check against the answer key.  

### Pro SW Wizard: Weird Flex, But OK

33. `2020-05-09 19_03_51-Window.png`  
   **Alt:** (decorative, empty alt)   
   **Note:** Decorative (Marty, Nov 17): the joke drawing is marked decorative with empty alt text.  

34. `Endmill3-2.png`  
   **Alt:** Rendered four-flute end mill with spiral cutting edges and a plain round shank with a flat.  

35. `flex1.png`  
   **Alt:** A blue cylinder in SolidWorks, diameter 0.5000 and 4.0000 long.  

36. `flex2.png`  
   **Alt:** Sketch on the cylinder's end: a four-pointed pinwheel profile inside the circle, with 65 degree angles, .140, .060, .060, and .015 dimensions, an R.145 arc, and a pattern count of 4.  

37. `flex4.png`  
   **Alt:** The pinwheel sketch on the end face of a diameter 1.000 cylinder, fully defined.  

38. `flex5.png`  
   **Alt:** Preview of an extrude cut from the pinwheel sketch, with the end face shaded magenta and the cut region shown in yellow.  

39. `flex6.png`  
   **Alt:** Side sketch of the tip clearance: a .500 dimension, 45 degree and 71.5 degree angles, and .020.  

40. `flex7.png`  
   **Alt:** Preview of an extrude cut through the tip of the fluted cylinder, using the clearance sketch.  

41. `flex8.png`  
   **Alt:** The fluted end of the part with one angled face highlighted in blue.  
   **Note:** Quiz image. Describes what's visible without naming the answer. Please check against the answer key.  

42. `flex9.png`  
   **Alt:** The fluted part with one curved face at the end of a flute highlighted in blue.  

43. `flex10.png`  
   **Alt:** End view of the fluted part with a sketch on its face, made with Convert Entities to trace the region's perimeter.  

44. `flex11.png`  
   **Alt:** Wireframe of the fluted part with an R.250 arc sketched at the end of a flute, tangent to the centerline.  

45. `flex12.png`  
   **Alt:** Close-up of the R.250 arc meeting the flute at a tangent point.  

46. `flex13.png`  
   **Alt:** Swept cut preview along the R.250 path using the cat-eye profile, with labels Path (Sketch19) and Profile (Sketch18).  

47. `flex14.png`  
   **Alt:** Circular pattern preview of the cut features around the part's axis, with Direction 1 spacing 360 degrees and 4 instances.  

48. `flex15.png`  
   **Alt:** The patterned part showing four flutes and four swept runouts.  

49. `Endmill3-1.png`  
   **Alt:** The finished end mill with twisted flutes and a round shank with a flat.  

50. `flex17.png`  
   **Alt:** Side view of the end mill: a 1.000 section with a total twist of 175 degrees, a 1.250 section with a total twist of 145 degrees, and a 1.750 shank.  

51. `flex18.png`  
   **Alt:** The end mill in 3D with one cutting edge traced in blue across both twist regions, labeled 175 and 145 degrees.  
   **Note:** Quiz image. Describes what's visible without naming the answer. Please check against the answer key.  

## Batch 6: Speed Exercises, Individual Project, Team Project

### Speed Quiz Introduction

1. `Speed.png`  
   **Alt:** (decorative, empty alt)   
   **Note:** Decorative: a speedometer icon used as a header graphic.  

### Speed Challenge 1

2. `yolk.png`  
   **Alt:** SolidWorks Quiz: Yolk, inches. Top, front, and side views and a 3D view of an egg-shaped part with a hole through it: R1.500 bottom, R5.000 sides, diameter 1.500 THRU hole, diameter 1.500 top, 2.000 height to the hole center. Checkboxes: fully defined, no selected regions or extra geometry, matches drawing.  
   **Note:** Dimensioned drawing. Full details in the linked accessible PDF.  

3. `snorkle.png`  
   **Alt:** SolidWorks Quiz: Snorkle, inches. Views and a 3D view of an L-shaped tube ending in an oval mouthpiece: diameter 1.500 tube, 5.000 and 7.250 heights, 1.500 widths, a 2.000 by R.500 and R.750 oval base, 3.500 and .750 at the top, and the origin marked at the base. Checkboxes: fully defined, no selected regions or extra geometry, matches drawing.  
   **Note:** Dimensioned drawing. Full details in the linked accessible PDF.  

4. `potato.png`  
   **Alt:** Potato Chip, inches. A curved disk with a plus-shaped cutout: R12.00 curvature, 10.00 overall, 0.50 thick, 7.00 TYP arm length, R0.70 TYP and R1.00 TYP corners, and a 3D view. Checkboxes: fully defined, no selected regions or extra geometry, matches drawing.  
   **Note:** Dimensioned drawing. Full details in the linked accessible PDF.  

### Speed Challenge 2

5. `handle.png`  
   **Alt:** Otoscope Handle, inches. A cylindrical handle diameter 2.000 by 8.000, a R0.250 grip ring, a 45 degree chamfered neck, and a square head 1.000 by 2.000 with a diameter 1.125 side post, a diameter 0.300 hole, and 0.750, 0.500, and 0.200 dimensions. 3D view included.  
   **Note:** Dimensioned drawing. Full details in the linked accessible PDF.  

6. `otoscope.png`  
   **Alt:** Otoscope, inches. A flared, cone-shaped part: diameter 8.000 base, .400 thick flange with R.200 edge, R4.000 flare up to 3.151 tall, a diameter .400 top with a diameter .300 inner bore through the part. The origin is at the center bottom and the back of the part is flat. Checkboxes: fully defined, no selected regions or extra geometry, matches drawing.  
   **Note:** Dimensioned drawing. Full details in the linked accessible PDF.  

### Speed Challenge 3

7. `scissors.png`  
   **Alt:** Scissors, inches. Two crossing wire-form blades with round finger loops, hinged at the origin: .125 wire, R.50 loops, R.10 tips, 1.50 and 2.00 blade lengths, 30.00 degrees, diameter .05, .10 and .20 thicknesses, and a .22 hinge pin. 3D view included.  
   **Note:** Dimensioned drawing. Full details in the linked accessible PDF.  

8. `plunger.png`  
   **Alt:** Plunger, inches. A cross-shaped shaft 5.000 long with a cone tip and a round end: diameter 1.750 and 1.250 flanges, diameter .750, 20.00 degree cone, .200 TYP, 1.027, .100 TYP, and section A-A showing the cross ribs diameter .250 within 1.250. The origin is at the center back. Checkboxes: fully defined, no selected regions or extra geometry, matches drawing.  
   **Note:** No PDF is linked for the plunger in this quiz. Add an accessible PDF, or confirm the alt text is enough.  

### Speed Challenge 4

9. `base.png`  
   **Alt:** Speed Challenge 4, The Reciprocator, Baseplate, quantity 1. A 14.250 by 4.000 base with an upright plate: R.750 corners, diameter 1.000 pivot hole, a 4.500 slot with R.250 ends, 30.00 degree sides, R1.500 TYP and R1.000, 5.250, 6.000, 3.500, 9.026, 5.224, 3.781 dimensions. Note: centers of internal radiused corners result from nominal dimensions.  
   **Note:** Dimensioned drawing. Full details in the linked accessible PDF.  

10. `speed_crank.png`  
   **Alt:** Speed Challenge 4, The Reciprocator, Crankadillio, quantity 2. A diameter 8.000 wheel with four diameter 2.750 holes and a diameter 2.250 center hole, .250 thick recessed area, joined to a crank handle diameter 1.375 by 6.500 tall, with 2.250 TYP, 7.570, 2.500, 3.000, and .500 dimensions.  
   **Note:** Dimensioned drawing. Full details in the linked accessible PDF.  

11. `link.png`  
   **Alt:** Speed Challenge 4, The Reciprocator, Linkadillio, quantity 2. A tapered link 10.500 between a diameter .500 pin end with R.750 and a diameter 2.750 hub with diameter 2.250 bore, 3.41 degree taper, section A-A at 1 to 2 with .125, .250, .750, 1.125, 1.250, 1.750, and .500 dimensions.  
   **Note:** Dimensioned drawing. Full details in the linked accessible PDF.  

### Speed Challenge 5

12. `link-1.png`  
   **Alt:** Quadralink link: a dog-bone link 16.000 long with two diameter 6.000 rings and a 10.000 slot between them, 2.000 wide, edges that must be tangential, 0.500 thick, R9.000, a 0.200 pocket depth, and section B-B with .10 chamfers at 45 degrees typical.  
   **Note:** Dimensioned drawing. Full details in the linked accessible PDF.  

13. `sphere.png`  
   **Alt:** Quadralink sphere: a diameter 4.000 sphere with flats 4.200 apart, a 1.000 slot, diameter 1.000 and .500 holes, diameter 6.000, 4.000, and 3.000 bolt circle with eight diameter 0.200 holes centered on the flat at 45 degrees, and section A-A at 1 to 2. The outer surface is spherical.  
   **Note:** Dimensioned drawing. Full details in the linked accessible PDF.  

14. `rod.png`  
   **Alt:** Quadralink rod: a diameter 1.000 rod 24.250 long with a .250 thick rod end 3 inches tall, two diameter .500 TYP holes 2.000 apart, and R.500 ends, shown in detail at 1 to 1.  
   **Note:** Dimensioned drawing. Full details in the linked accessible PDF.  

15. `assemb.png`  
   **Alt:** Speed Challenge 5: Quadralink assembly of four spheres, four links, and two rods. Links alternate mated sides on either end to produce a working mechanism. Note: the three parts are used multiple times. Tip: Ctrl and right-click a part in the assembly to create copies.  

### Mechanical Contraption Project Introduction

16. `latch_mechanism.gif`  
   **Alt:** Animation of a 3D-printed latch: a teal arm on a gray base swings over and locks an orange slider in place.  

17. `image-655e22a4-52ab-4570-bbad-2ef32d053e5f.png`  
   **Alt:** 3D-printed Maltese (Geneva) mechanism on a gray base: a teal cross-shaped wheel driven step by step by an orange disk with a pin.  

18. `crank_mechanism.gif`  
   **Alt:** Crank mechanism example.  
   **Note:** Broken image: crank_mechanism.gif is missing from the export, so it shows as a broken image on the page. Re-upload it or remove the image.  

19. `mechanism_gif.gif`  
   **Alt:** Animation of a 3D-printed latch: fingers press an orange lever that catches a teal hook on a gray base.  

20. `giphy-1.gif`  
   **Alt:** Animation of a metal kinetic wave machine: a row of curved arms rises and falls in a wave as a crank turns.  

21. `image-4375697e-4fb9-45c1-89eb-9d49f8a0b0df.png`  
   **Alt:** A slim white 3D-printed pen with a flexing bistable mechanism near the top, lying on a sticky note that says hello.  

22. `image-33aca640-a0ba-4fcb-bcf6-18bc1cefea83.png`  
   **Alt:** A hand holding a gray 3D-printed counter with an orange number wheel showing 8.  

23. `image-b79036af-deeb-4d7e-8d2a-7e0944131c9d.png`  
   **Alt:** Five small light green 3D-printed cubes, each with a different working joint: a hinge, a screw, a slide, a roller, and a ball joint.  

24. `image-76dccf49-70a0-4fea-bd86-24bbbf2da4f6.png`  
   **Alt:** Blue 3D-printed constant-force compliant mechanism from BYU CMR: a rectangular frame with crossing curved flexures, held by a hand at the top.  

### Design Tool: Functions Tree

25. `NSoRC8.gif`  
   **Alt:** Animation of a slider crank: a turning red disk drives a connecting rod that pushes a yellow slider back and forth in a blue channel.  

26. `SliderCrank_2.png`  
   **Alt:** Functions tree for a slider crank, with the top function branching into crank, linkage, and slider columns. A text version follows.  
   **Text version below the image:**

   > Text version of the functions tree
   >
   > **Top function:** Convert constant rotary motion to cyclical linear motion.
   >
   > * **Crank:** Accept constant rotary motion input. Then: transfer rotational force to linkage. Radial bearing: minimize friction while rotating. Screw: fasten crank to linkage through bearing.
   > * **Linkage:** Produce intermittent motion. Then: connect crank to slider. Radial bearing: minimize friction while rotating. Screw: fasten link to slider through bearing.
   > * **Slider:** Provide oscillating linear motion. Then: accept cyclical linear force from linkage. Linear bearing: minimize friction while sliding. Housing: constrain linear bearing.

### Mechanical Contraption - Project Proposal and Concept Sketches

27. `9z1gki.gif`  
   **Alt:** Animation of a 3D-printed ratchet: fingers turn an orange gear on a gray base while a teal pawl clicks over its teeth.  

28. `Common Writing Structure - TS.png`  
   **Alt:** Basic Writing Expectations handout: reports are arguments with a main claim, reasons, and evidence. It shows the common writing structure (topic sentence, evidence, commentary, more evidence, commentary, takeaway) with a worked example from ME1670 content.  
   **Note:** Dense text handout. It needs an accessible text version (an HTML version on the page, or an accessible PDF).  

29. `TS.png`  
   **Alt:** Topic Sentences handout: common issues (hedging, vagueness, listing) marked with X's, contrasted with arguable claims, claims that need explanation, and claims that need justification, marked with check marks. Ends with a color-coded example paragraph labeled topic sentence, evidence, commentary, and takeaway.  
   **Note:** Dense text handout. Same need for a text version.  

### Step-By-Step Raytraced Renderings in SolidWorks Visualize

30. `image-335f8f59-a0b3-4bd6-8250-26fa4006aee2.png`  
   **Alt:** SolidWorks motor assembly with parts colored by placeholder material: green, red, blue, black, yellow, and cream high gloss plastics listed in the Appearances tab.  

31. `image-7cfd6587-48f6-4f95-9205-2db3a0509b78.png`  
   **Alt:** SolidWorks Visualize start screen with Recent SOLIDWORKS Documents circled and the Open button on Motor.SLDASM checked.  

32. `image-f4c3cbff-5f1f-4b3b-9f46-3c28a348ea36.png`  
   **Alt:** Visualize Import Settings: Part Grouping set to Appearance, with Monitor File unchecked and marked NO.  

33. `image-d0e7a5d6-849d-4ece-9546-c34a290223ca.png`  
   **Alt:** Visualize Options, 3D Viewport tab, with the Maximum Resolution dropdown open and Fill Window circled.  

34. `image-548b991a-94f1-4937-8e07-684273af6f89.png`  
   **Alt:** The Accurate render mode button, an orange concentric circle icon.  

35. `image-388d0ba4-58e3-4e47-81a8-0e7263970e0e.png`  
   **Alt:** Visualize toolbar with the Accurate render mode button circled, above a preview of the motor.  

36. `image-dfebe517-91be-4a55-a90d-7af0fad1b852.png`  
   **Alt:** Visualize Library panel with the Cloud tab circled and Appearances selected in the dropdown.  

37. `image-9945e047-535f-400f-8882-af8aae9616fa.png`  
   **Alt:** Dragging a green LED appearance from the cloud library onto the green placeholder part in the render window, shown with a green arrow.  

38. `image-548bb4a0-ff32-433a-badf-c1ef78c52cfe.png`  
   **Alt:** Project menu, Appearances, New Decal, Image, each checked in red.  

39. `image-5ff48d4b-80a6-4ac4-8c66-15f4031b4e36.png`  
   **Alt:** A danger warning label decal being positioned on the motor housing using the move widget.  

40. `image-e26792fa-19f5-4de4-95eb-a0f52f2c12f8.png`  
   **Alt:** Rendered motor housing with a red and white Danger, Arc Flash and Shock Hazard warning label applied.  

41. `image-b018df92-ae44-4d21-b736-16282f6376df.png`  
   **Alt:** Visualize Library panel with Cloud and Environments circled, showing environment thumbnails.  

42. `image-a1881753-74a3-4a2e-8003-361761e09257.png`  
   **Alt:** Environment settings with the Rotation slider marked by a red arrow.  

43. `image-e06c3e74-2423-4afb-8f73-f7cac8c5a8b8.png`  
   **Alt:** Backplates section with the 3 Point Faded backplate selected, Visible checked, and the browse button circled.  

44. `image-a0610787-f1d9-437c-800b-271df66f7ced.png`  
   **Alt:** Camera settings with the perspective slider marked by a red arrow, beside a render of the motor's red bevel gear.  

45. `image-3f3c5cd2-14c6-43c2-9ee4-59c3e5b4ffa3.png`  
   **Alt:** Render at 14 millimeter focal length: the red bevel gear close up with strong, dramatic perspective.  

46. `image-abfe3e08-5917-4908-89a4-709c6484e5b6.png`  
   **Alt:** Render at 140 millimeter focal length: the whole motor with flatter, technically crisp perspective.  

47. `image-fbf94775-253f-4117-957a-f7bbbb34fd43.png`  
   **Alt:** Depth of field settings: Enable Depth of Field checked, Pick tool used to set focus on the gear (green arrow), and the aperture value circled.  

48. `image-cad47177-cf7e-4662-8bb2-975031c34f39.png`  
   **Alt:** Result: the motor's back end with a glowing purple LED in focus and the rest blurred by shallow depth of field.  

### Dream Internship - Brand Expansion Pitch Deck

49. `image-0d98ea62-d82c-4952-9698-5f1df71a7e5f.png`  
   **Alt:** Example slide 1: Porsche Precision Eyewear. A Porsche wheel with a yellow brake caliper beside a smiling man wearing aviator sunglasses.  

50. `image-7f7ea559-6c81-4cb1-99e8-aa16dc194594.png`  
   **Alt:** Example slide 2: photos of young professionals in an office lounge and a man in a suit. Target market: young professionals. Market values: customizable, ethical and sustainable, durable, tech features. Aesthetic values: professional, unique, clean, high-tech, timeless.  

51. `image-721d1d24-582e-4c43-8022-cb35bb2d8942.png`  
   **Alt:** Example slide 3, Customer Requirements, over a photo of a Porsche GT3 RS. Must: offer optical clarity and UV protection, be durable, be comfortable for long wear, reflect Porsche's design language, cost less than $175. Should: include tech features, be produced ethically and sustainably, allow a high degree of customization.  

52. `image-dbcd2f93-44db-4a94-a91c-b518db6f34d1.png`  
   **Alt:** Example slide 4, concept inspiration collage: a chronograph watch, a classic Porsche interior with red leather seats, leather driving gloves, and two pairs of metal-framed sunglasses.  

### Individual Concept Sketches

53. `image-d586abb7-70f0-4853-b6c4-23ad935b938e.png`  
   **Alt:** Example concept sketches of three bottle designs with handwritten notes: rounded edges, a headlight-inspired dome cap, thin bars like a car chassis, a headlight circle, a curved shape like a wheel well, a flask-style cap, and a gullwing S shape.  

54. `image-ae94d98f-f499-4cbc-82f9-3ca6839655cc.png`  
   **Alt:** Example final concept sketch titled Nike Video Game Controller: left and right handheld controllers, annotated with silicone D-pad, silicone grip with halftone Nike swoosh engravings, triggers, a joystick, control buttons, and a trigger ring loop.  

### Team Project - Individual Part CAD & Engineering Drawings

55. `image-f2391e5d-ab79-4c00-a692-1654c99ddc7f.png`  
   **Alt:** Example: the threaded neck of a clear glass bottle with a red pour ring.  

56. `image-119872c3-c15f-44d3-8aa1-c005e75e1d16.png`  
   **Alt:** Example: black molded robot track links, with connector pins laid beside them.  

57. `image-e9465254-6c9d-4ff1-b183-44e3a3b252a1.png`  
   **Alt:** Example: a gray molded drone frame with four motor mounts on its arms and ribbed internal structure.  
