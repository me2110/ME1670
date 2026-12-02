# ME1670 Spring 2027 Accessibility Audit (ADA Title II, WCAG 2.1 AA)

**Update, final build Nov 17:** every static issue below is fixed in the package. A re-audit of all 183 live items finds no remaining issues. What's left is Marty's action items at the end (linked documents, Ally and the Canvas checker after import, and the Daisy Cylinders video).

Audit of the Spring 2027 build package, Nov 17, 2026. Static checks on every page, assignment, quiz description, quiz question, and the syllabus that is published or placed in a module (185 items). Canvas's Accessibility Checker and Ally should still be run after import, since some checks (color contrast inside images, reading order, video captions, document tagging) can't be done from the package.

## Deadline

The DOJ extended the Title II compliance date to April 26, 2027. Georgia Tech asks instructors to work toward accessible materials for Fall 2026 and Spring 2027 courses. Spring 2027 is still in session on that date, so this course needs to conform by then.

## Summary

| Issue | WCAG | Count | Items | Who fixes |
|---|---|---|---|---|
| Image alt text is a filename or "image.png" | 1.1.1 | 234 | 43 | Drafted (Alt Text Register), Marty reviews |
| Image alt text is empty on a meaningful image | 1.1.1 | 35 | 10 | Drafted (Alt Text Register), Marty reviews |
| Heading levels skip (body starts at h3 or h4) | 1.3.1 | 29 | 29 | Claude, in the build |
| Raw URL used as link text | 2.4.4 | 41 | 6 | Claude, in the build |
| Data table with no header row | 1.3.1 | 3 | 3 | Claude, in the build |
| Embedded video with no iframe title | 4.1.2 | 1 | 1 | Claude, in the build |
| Text contrast below 4.5:1 (blue text on gray cells, Class Schedule) | 1.4.3 | 2 | 1 | Claude, in the build |
| Animated GIFs that loop forever | 2.2.2 | 7 | 5 | 6 fixed (Claude, Nov 17); Daisy animation to Kaltura (Marty) |
| Kaltura videos need accurate captions | 1.2.2 | 74 videos, about 228 embeds | many | Done (already captioned, Marty Nov 17) |
| Linked documents to check | various | see below | | Marty, with Ally |

260 unique images need new alt text. The 20 new hand drawing figures already have alt text.

## Images (alt text)

### Filename or placeholder alt text

| Item | Type | Status | Images |
|---|---|---|---|
| Dream Internship - Brand Expansion Pitch Deck | assignment | Published | 4 |
| HD: Booleans & Complex Forms | assignment | Unpublished | 4 |
| HD: Cubes | assignment | Published | 4 |
| HD: Cylinders | assignment | Published | 2 |
| HD: Orthographic & Isometric | assignment | Published | 1 |
| Individual Concept Sketches | assignment | Published | 2 |
| Mechanical Contraption - Project Proposal and Concept Sketches | assignment | Published | 3 |
| Team Project - Individual Part CAD & Engineering Drawings | assignment | Published | 3 |
| Accessing and Installing SolidWorks 2026 | page | Published | 2 |
| Design Tool: Functions Tree | page | Published | 2 |
| HD Creating Orthographic Drawings | page | Published | 1 |
| HD Perspective Construction: Cubes | page | Published | 31 |
| HD Perspective Construction: Cylinders | page | Published | 24 |
| Mechanical Contraption Project Introduction | page | Published | 9 |
| QS Customization & Shortcuts | page | Published | 2 |
| QS Identifying the Seven Basic Features | page | Published | 1 |
| QS Interpreting Drawings | page | Published | 8 |
| QS Parametric CAD Process | page | Published | 1 |
| QS Parametric Flow Chart + SW Feature Guide | page | Published | 2 |
| Step-By-Step Raytraced Renderings in SolidWorks Visualize | page | Published | 19 |
| The Dunning-Kruger Effect | page | Published | 1 |
| A1 Assembly Practice | quiz | Published | 2 |
| A1 Equations: Don't Forget the Equals Sign or the Quotation Marks | quiz | Published | 2 |
| A1 Extruded Solids (Ribbon, Tank) | quiz | Published | 3 |
| A1 Fully Defining Patterns | quiz | Published | 2 |
| A1 Measurement Practice | quiz | Published | 3 |
| A1 Multi-Body Modeling (V-Block) | quiz | Published | 2 |
| A1 Revolved Solids (Hex Key, Screw Bit) | quiz | Published | 3 |
| A2 Daisy Cylinders | quiz | Published | 6 |
| A2 Drawing Tools Quiz | quiz | Published | 1 |
| A2 Lid and Cap Challenge | quiz | Published | 4 |
| A2 Loft and Sweep: Phone | quiz | Published | 5 |
| A2 Refining a Mechanical Design | quiz | Published | 15 |
| Pro 3D Sketching Practice | quiz | Published | 2 |
| Pro Direct Modeling | quiz | Published | 6 |
| Pro SW Wizard: Chains in Assembly | quiz | Published | 13 |
| Pro SW Wizard: Weird Flex, But OK | quiz | Published | 19 |
| Pro That Green Part | quiz | Published | 8 |
| Pro That One Part | quiz | Published | 4 |
| QS Sketch Relationships Quiz | quiz | Published | 5 |
| Speed Challenge 4 | quiz | Published | 1 |
| Speed Challenge 5 | quiz | Published | 1 |
| Syllabus | syllabus | Published | 1 |

### Empty alt text on meaningful images

| Item | Type | Status | Images |
|---|---|---|---|
| Speed Quiz Introduction | page | Published | 1 |
| A1 Troubleshooting Sketches | quiz | Published | 4 |
| A1 Variables & Configurations | quiz | Published | 3 |
| A2 Daisy Cylinders | quiz | Published | 10 |
| A2 Drawing Tools Quiz | quiz | Published | 5 |
| Speed Challenge 1 | quiz | Published | 3 |
| Speed Challenge 2 | quiz | Published | 2 |
| Speed Challenge 3 | quiz | Published | 2 |
| Speed Challenge 4 | quiz | Published | 2 |
| Speed Challenge 5 | quiz | Published | 3 |

### Approach

- **Instructional images and screenshots:** short alt text describing what the image shows and why it's there.
- **Decorative images (memes, animated gifs used for tone):** marked decorative (empty alt, role="presentation").
- **Dimensioned drawings in modeling challenges:** the drawing *is* the problem, so alt text can't carry every dimension. Plan: alt text names the part and view, and points to the accessible PDF of the drawing where one exists. Open question for GT Digital Access: whether these count as essential visual content, with an accommodation path through ODS.

## Structure and links (fixed in the build)

### Heading skips

| Item | Type | Status | Skips |
|---|---|---|---|
| 3D Printing Project - CAD Submission | assignment | Published | 1 |
| 3D Printing Project - Engineering Drawing Package | assignment | Unpublished | 1 |
| 3D Printing Project - Report | assignment | Published | 1 |
| Brand DNA Analysis & Embodiment | assignment | Published | 1 |
| Dream Internship - Brand Expansion Pitch Deck | assignment | Published | 1 |
| HD: Orthographic & Isometric | assignment | Published | 1 |
| Individual Concept Sketches | assignment | Published | 1 |
| Mechanical Contraption - Project Proposal and Concept Sketches | assignment | Published | 1 |
| Team Project - Individual Part CAD & Engineering Drawings | assignment | Published | 1 |
| Team Project - Presentation & Final Design Documentation | assignment | Published | 1 |
| A1 Applying Materials, Using Measure & Mass Properties | page | Published | 1 |
| A1 Extruded Solids Solution | page | Published | 1 |
| A1 Good Sketch Habits | page | Published | 1 |
| A1 Sketch Ninja Techniques | page | Published | 1 |
| A1 Sketching Essentials: Using Smart Dimensions | page | Published | 1 |
| A1 Using Modifiers: Fillet, Chamfer, Shell, and Offset | page | Published | 1 |
| A1 Using Revolved Boss/Revolved Cut | page | Published | 1 |
| Accessing and Installing SolidWorks 2026 | page | Published | 1 |
| Engineering Drawing Best Practices | page | Published | 1 |
| HD Creating Orthographic Drawings | page | Published | 1 |
| QS Identifying the Seven Basic Features | page | Published | 1 |
| QS Interpreting Drawings | page | Published | 1 |
| QS Navigating in Space and Time | page | Published | 1 |
| QS Parametric Flow Chart + SW Feature Guide | page | Published | 1 |
| QS Selecting and Working With Sketch Relationships | page | Published | 1 |
| Step-By-Step Raytraced Renderings in SolidWorks Visualize | page | Published | 1 |
| Team Project Schedule | page | Unpublished | 1 |
| The Dunning-Kruger Effect | page | Published | 1 |
| A2 Lid and Cap Challenge | quiz | Published | 1 |

Fix: shift headings so each body starts at h2, keeping the relative structure.

### Raw URLs as link text

| Item | Type | Status | Links |
|---|---|---|---|
| OPTIONAL CSWA Make-Up Assignment: Sculptural Form Option B | assignment | Published | 18 |
| Team Project - Individual Part CAD & Engineering Drawings | assignment | Published | 3 |
| Accessing and Installing SolidWorks 2026 | page | Published | 3 |
| Mechanical Contraption Project Introduction | page | Published | 2 |
| QS Parametric Flow Chart + SW Feature Guide | page | Published | 2 |
| A2 Drawing Tools Quiz | quiz | Published | 13 |

Fix: replace each URL with descriptive link text (for example "SolidWorks Help: Auxiliary views").

### Other

- Tables with no header row: Speed Quiz Introduction, Team Project Schedule (unpublished), Technical Report Glossary (unpublished). Fix: mark the first row as headers, or mark layout tables as presentation.
- Video with no iframe title: A2 Drawing Tools Quiz (YouTube embed). Fix: add a title.
- Contrast: blue text (#236fa1) on gray schedule cells (#ced4d9) is 3.64:1. Fix: use a darker blue in gray cells.
- To verify after import: Brand DNA Analysis & Embodiment and Individual Concept Sketches have white text styling that may sit on a colored background. Run the Canvas checker on those two.

## Animated GIFs (found Nov 17)

WCAG 2.2.2 requires a way to pause any motion that starts automatically and runs longer than 5 seconds. A GIF that loops forever counts. Seven live GIFs loop forever. Six are fixed by editing the GIF's loop count and frame timing directly (no re-encoding, so no quality loss). The fixed files are staged for the next build.

| GIF | Length | Where | Fix |
|---|---|---|---|
| Untitled Project.gif (Daisy Cylinders animation) | 30 s | A2 Daisy Cylinders | Marty: replacing with a Kaltura video |
| NSoRC8.gif | 5.9 s | Design Tool: Functions Tree | Done: speeded up to 4.5 s, plays once |
| tangent.gif | 2.1 s | A2 Daisy Cylinders | Done: plays twice, 4.2 s max, then stops on the last frame |
| mechanism_gif.gif | 2.0 s | Mechanical Contraption Project Introduction | Done: plays twice, 4.0 s max, then stops on the last frame |
| latch_mechanism.gif | 3.0 s | Mechanical Contraption Project Introduction | Done: plays once, 3.0 s, then stops on the last frame |
| giphy-1.gif | 1.8 s | Mechanical Contraption Project Introduction | Done: plays twice, 3.6 s max, then stops on the last frame |
| 9z1gki.gif | 2.5 s | Proposal and Concept Sketches assignment | Done: plays twice, 5.0 s max, then stops on the last frame |

## Video captions

Done. All Kaltura videos are already captioned (Marty, Nov 17).

## Linked documents

### PDFs already remediated (name ends in _accessible)

29 files. Spot-check a few with Ally, no other action expected.

### PDFs not marked accessible

- 2021-02-03 19_18_23-AllenKey.pdf
- 3D Printing Project Report ME 1670 Jason McCabe.pdf
- AllenKey-1.pdf
- Common Sketch Relations in SolidWorks.pdf
- Dream Internship - Pitch Deck.pdf
- EngineeringDrawings_Shah.pdf
- Jmiddlebrooks.pdf
- ME1670 Fasteners.pdf
- ME1670 Mechanical Contraption Report (Ryker Pigott).pdf
- Parametric CAD Process Flowchart.pdf
- Ribbon.PDF
- SW Feature Guide.pdf
- Top-Down vs Bottom-Up.pdf

Student report examples (McCabe, Middlebrooks, Pigott) are student-made PDFs. Remediate them or replace them with accessible versions. Also confirm the students' permission to share their work is on file.

### Office files

- 11 - Drafting Standards Review.pptx
- 4a- Personal Project - Gears Intro.pptx
- 4b- 3d Printing Design Rules.pptx
- ME1670 TEAM MEETING MINUTES TEMPLATE.docx
- Orthographic_views_accessible.pptx

Orthographic_views_accessible.pptx is removed in the next build, replaced by the HD Orthographic & Isometric Views page (Build Notes item 6). The QS Sketch Relationships Quiz, HD Creating Orthographic Drawings, and the Roll Call assignment are also removed (Nov 17), so their rows above drop out of the next audit.

### Native CAD files and zips

32 SolidWorks part, assembly, and zip files. These are working files opened in SolidWorks, not web content. Confirm with GT Digital Access whether they fall under an exception.

## Marty's action items

- [ ] Remediate SW Feature Guide.pdf so it can serve as the text version of the SW Feature Quick Guide image (QS Parametric Flow Chart + SW Feature Guide, QS Identifying the Seven Basic Features).
- [ ] Replace both SolidWorks install screenshots on Accessing and Installing SolidWorks 2026 with 2026 versions. Claude rewrites their alt text.
- [ ] Optional: fix the hot key map graphic, which labels plain Z as Zoom In (Z zooms out, Shift+Z zooms in). The text version is already correct.
- [ ] Check quiz image alt text against answer keys as each register batch comes in.
- [ ] Check the linked documents listed above with Ally.
- [ ] Replace the Daisy Cylinders animated GIF with a Kaltura video.
- [ ] Optional: re-upload crank_mechanism.gif on Mechanical Contraption Project Introduction after import, set to stop within 5 seconds. The broken image is removed in the next build (Nov 17).
- [ ] Replace the two writing handouts on Proposal and Concept Sketches (Basic Writing Expectations, Topic Sentences) with accessible versions, an HTML version on the page or an accessible PDF. They are removed from the next build until then (Nov 17).
- [ ] Add an accessible PDF for the That One Part drawings and the Speed Challenge 3 plunger, or confirm the alt text is enough.
- [ ] Run Ally and the Canvas Accessibility Checker after import.

## Sources

- [GT Digital Access: Instructors](https://digitalaccess.gatech.edu/roles/instructors)
- [GT Digital Access: FAQs](https://digitalaccess.gatech.edu/faqs)
- [GT CTL: Title II Web Accessibility & Canvas](https://blog.ctl.gatech.edu/2025/09/12/title-ii-web-accessibility-canvas-what-the-new-guidelines-mean-for-you)
