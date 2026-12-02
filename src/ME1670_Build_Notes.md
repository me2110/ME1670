# ME1670 Spring 2027 Build Notes

**Final build Nov 18, 2026, 4:10 PM** (rebuilt for the token change, then again for the HD figures and baseline quiz feedback) from the Fall 2026 export, following the Build Manifest. It includes every item under "Changes for next build" below (items 1 to 24). All 148 manifest items were checked against the package for name, module, published state, requirement, grade group, and due date, with zero mismatches. Every manifest file reference resolves, and every XML file parses. A static accessibility re-audit of all live items finds no remaining issues (alt text, headings, link text, table headers, iframe titles, contrast). The first build was Nov 16.

## Importing

1. In the new Spring 2027 site, go to Settings > Import Course Content > Canvas Course Export Package.
2. Upload `ME1670_Spring2027.imscc` and choose All content.
3. Skip date adjustment. The Spring 2027 dates are already set.

The course title in the package is "ME1670 Spring 2027".

## What's in the package

- **Modules.** There are 15, in manifest order.
  - Quick Start uses sequential order and has text headers.
  - Each Wrap-Up module has the content module as its prerequisite, plus two text headers. The second header tells students on other tracks the module stays empty for them.
- **Grade groups.** There are 8, in Gradebook order, with the weights and drop rules from the manifest.
  - DFM Project is renamed Individual Project.
  - Removed groups: CAD Skill Building, CSWP Ungraded, and Assignments. Skill Building Modules became Skill Building Practice.
  - Items are positioned within each group in module order.
- **Integrity uploads.** These are now 0 pts in 13 surviving quizzes. The others were already 0.
- **Graded conversions.** Measurement Practice is now a graded quiz in the 0% group. The Sketch Relationships Quiz is removed (item 14).
- **Completion surveys.** There are 7 completion surveys and 2 certificate credit surveys.
  - Each is a 10 pt graded survey, not anonymous, with 1 attempt.
  - Each has the token question and the "completed every challenge" question.
- **Certification.**
  - The CSWA and CSWP Certificate Upload quizzes are 0 pts, in the Practice group.
  - The CSWA and CSWP Attestations are 5 pts in the Certification group, with unlimited attempts, keep highest.
  - Make-Up A and B are 5 pts, with Make-Up A's original rubric.
- **Midterm survey.** It's anonymous and ungraded, opens 2/22, closes 3/5 at 11:59 PM, and allows 1 attempt.
- **Your Track pages.** There are 3, with pacing tables. Each challenge name links to its quiz.
- **Placeholders, all unpublished.**
  - Coilover 1 to 4 pages and checkpoints
  - Submit All Files Here
  - Screener (90 minutes, 1 attempt, due 1/29)
  - Creative Builds 1 to 4 and Gears from McMaster-Carr
  - Pro-Adv pages and practice quizzes
  - HD: Booleans & Complex Forms Solution
- **Rapid Hand Drawing.**
  - The Perspective Drawing assignment is split into HD: Cubes, HD: Cylinders, and HD: Booleans & Complex Forms, each with its own rubric. The new Complex Forms criteria are in the third rubric.
  - The solution videos page is split into Cubes and Cylinders pages.
  - New page HD Orthographic & Isometric Views (13 figures) replaces the deck and the old Creating Orthographic Drawings page. The ortho/iso assignment is rewritten with a three-level rubric.
  - The Booleans and Complex Forms lesson pages have their figures (the mouse now has a scroll wheel step). All lesson SVGs are in a hidden `hand_drawing_figures` folder, with alt text.
  - The five HD lesson pages use h2 headings.
- **Merges.**
  - Hot Key Maps is merged into QS Customization & Shortcuts.
  - QuickTip: Applying Materials is merged into A1 Applying Materials.
  - Pro Splines and 3D Sketching is a duplicate of the A2 page.
- **Team Meeting Minutes.** Complete/Incomplete with a pass/fail feedback rubric, at least 5 meetings, no Canvas due date (final exam period).
- **Pages updated.**
  - Syllabus (from the Spring 2027 draft) and Grade Breakdown.
  - Class Schedule: the drop note is removed, HD and module due dates and finals are added, and there's a new Quick Start pacing table.
- **Removed.**
  - Everything on the manifest's removal lists, and the three old completion grade assignments.
  - CSWA/CSWP Exam, the old feedback surveys, and the 15 Fall 2026 announcements.
  - Two junk pages ("canvas image test" and "delete").
  - Nov 17: Roll Call, the Sketch Relationships Quiz, the two 3D Sketching drafts, the writing handouts, the broken crank GIF, and six unused rubrics.

## Calls I made during the build

All reviewed by Marty Nov 17. Items 1, 3, 4, 6, 7, and 8 stand. Item 2 is reversed by next-build item 2. Item 5 is changed and item 9 is reversed by next-build item 17.

1. **Hand drawing points are 3/6/6/15.** That's the same 1:2:2:5 ratio, so the 8% weight works out the same. I chose these numbers so the rubrics come out in clean values:
   - The ortho/iso rubric is 3 (rewritten on the three-level scale, next-build item 4).
   - The new rubrics come to 6, 6, and 15.
2. **Make-Up A and B are now 10 pts**, to match the attestations. Make-Up A's rubric is doubled.
3. **Placeholder quizzes with "score at least" each hold one placeholder 10 pt numeric question.** This covers the coilover checkpoints, with the screener getting the same placeholder so it can auto-grade. When you write the real questions, update each requirement's minimum score to the new point total.
4. **All practice quizzes now allow unlimited attempts.** This matches the Your Track wording. Pro 3D Sketching Practice was set to 1 attempt before.
5. **Team Project Meeting Minutes have no Canvas due date (changed Nov 17).** They're due with the Final Presentation, so the date is set by section after the sections merge. Everywhere the schedule or a doc mentions them (syllabus, Grade Breakdown, Class Schedule, the assignment), they're due during the final exam period per the Registrar's final exam matrix.
6. **The Final Presentation has no due date**, since the two sections present on different days. Set section due dates after import if you want them.
7. **Quick Start pacing dates on the Class Schedule are my suggestions:**
   - Setup and philosophy by Fri 1/15
   - Coilover 1 and 2 by Fri 1/22
   - Coilover 3, 4, and file submission by Wed 1/27
   - Screener and QS Completion by Fri 1/29
8. **Complex Forms assignment wording.** I asked for "enough cross-sections to define the form (the mouse example uses four)" rather than a fixed minimum. Superseded by item 22, which uses a wine glass example.
9. **Two unpublished 3D Sketching draft pages are kept.** These are "3D Sketching" and "EDIT: 3d Sketching Exercise". They aren't in any module.

## After import

1. **Review Syllabus link.** It still points to the Fall course syllabus URL. Edit the module item to point to the new course's syllabus.
2. **Class Schedule Gantt image.** It's the Fall image. Replace or remove it.
3. **Your Track pages.** Check "Allow in mastery paths" on all three first, or they won't appear in the path picker.
4. **Mastery paths.** Set them up on QS Screener (below 70 / 70 to 89 / 90 and up) and on both attestations (100%), per the manifest table. Then confirm the released items show "Mastery Paths" in Assign To.
5. **Check the late policies.** Gradebook > Settings > Late Policies should show "Automatically apply grade for missing submissions" at 0% and a late deduction of 1.4% per day. Both come in with the package. If either didn't carry over, set it there. When a student claims a token, clear the Late status in the Grade Detail tray to remove the deduction.
5a. **Reconnect TurnItIn.** Roll Call isn't used. Attendance is taken on paper sign-in sheets.
6. **Student View checks:**
   - Screener scores at low, middle, and high, plus a certificate submission.
   - Finish the published Quick Start items and confirm QS Completion unlocks, with the unpublished placeholders not blocking it.
   - Pro-Adv: every requirement is on an unpublished placeholder, so its Wrap-Up may unlock right away until content is published.
7. **Review dates.** Then publish placeholders as you author them, and update minimum scores where the points change.
8. **Page URLs.** Imported pages keep their old URL slugs (for example `2-point-perspective-booleans`). Internal links use page IDs, so nothing breaks.
9. **Final Presentation and Meeting Minutes due dates.** After the official Canvas sections are merged, set each section's due date on both to the start of its final exam period.
10. **Fold sketch relationships into the QS Screener.** The QS Sketch Relationships Quiz is gone. Write its concepts into the screener questions when the screener is authored.
11. **Replace the writing handouts.** The two Dr. Fennell handouts (Basic Writing Expectations and Topic Sentences) are removed from Proposal and Concept Sketches. Add accessible replacements (an HTML version on the page or an accessible PDF).
12. **Crank mechanism animation.** The broken crank_mechanism.gif is removed from Mechanical Contraption Project Introduction (the Printables link stays). Re-upload it next to the link if you want it, and make it stop within 5 seconds (WCAG 2.2.2) like the other fixed GIFs.
13. **Update the orthographic bracket template (Marty, Illustrator, Nov 18).** The bracket template linked from HD: Orthographic & Isometric (`Multiview_-_Bracket_Orthographic_accessible.pdf`) needs updating. The current file is the accessible version from the Title II pass, so the new export needs tags too. Send the PDF over and it goes through the same accessibility fix and into the next build, or replace the file in Canvas under the same name so the link keeps working.

## Changes for next build

All applied in the final build. Pipeline: `build.py`, `post_build.py`, `a11y_fix.py`, `quiz_feedback.py`, `verify.py`, then zip with imsmanifest.xml first. Title II fixes run as `a11y_fix.py` after the build: 288 alt texts and 2 decorative images from the register, 4 text versions, 27 heading fixes, link text for every raw URL, 3 tables, 2 iframe titles, the schedule contrast fix, and the 6 fixed GIFs.

1. **Make-up wording (Nov 16).** The make-ups replace a CSWA attempt only, not a CSWP attempt, and earn only the 5% Certification credit, never module credit. The grade setup already works this way. Only the wording changes. Replace "If you don't pass, the untimed Make-Up Challenge earns the Certification credit instead." with:
   > If you don't pass the CSWA, the untimed CSWA Make-Up Challenge earns the Certification credit (5%) instead. It replaces a CSWA attempt only, not a CSWP attempt, and it doesn't earn SolidWorks module credit.

   Apply it in the Spring 2027 syllabus draft (Certification paragraph) and the How SolidWorks Credit Works page.
2. **Make-up points back to 5 (Nov 16).** Return OPTIONAL CSWA Make-Up Assignment: Mechanical Option A and Sculptural Form Option B to 5 pts, and restore Make-Up A's original 5 pt rubric (drop the ×2 scaling). The Certification group keeps only the best item, so this changes no grades. It avoids students reading 10 pts as extra credit. Update the build notes' "Calls I made" item 2 to match.
3. **Attestations to 5 pts (Nov 16).** Set CSWA Attestation and CSWP Attestation to 5 pts (the single "I confirm" question at 5), so every Certification item is 5 pts and matches the 5% weight. The mastery path triggers stay at 100%, so the releases don't change. Update the manifest's Certification table (all items 5 pts) to match.
4. **Hand Orthographic Drawings rubric rewrite (Nov 17, applied in the build script).** Standard three-level scale (Proficient / Approaching / Developing, Approaching at 60%), 3 pts total, same rubric identifier so the assignment keeps it.

   | Criterion | Pts | Proficient | Approaching | Developing (0) |
   |---|---|---|---|---|
   | Isometric house underlay (1 pg) | 0.5 | Built on the isometric axes from a light bounding box; each volume blocked in; sloped edges located by their ends; arch fitted in an isometric square; parallel edges stay parallel; sizes match the views; object lines and darker outline over light construction | 0.3: axes drift, edges converge, a size doesn't match, an ellipse freehand or tilted, or weights not distinct | Not on isometric axes, freehand without construction, or missing |
   | Isometric house overlay (1 pg) | 1.0 | Clean trace, object lines and darker outline only, no construction, hidden lines, shading, or smudging | 0.6: stray lines, weights not distinct, or minor smudging | Messy, shaded, not traced, or missing |
   | Bracket orthographic underlay (1 pg) | 0.5 | Third-angle layout; views boxed from overall sizes and aligned with projection lines; depth consistent between top and right side; circles drawn in the view down their axis; hidden features shown | 0.3: a view misaligned, depth flipped or drifting, a feature not projected, or hidden features missing | Wrong projection or arrangement, views not aligned, or missing |
   | Bracket orthographic overlay (1 pg) | 1.0 | Clean trace with darker outline, object lines, dashed hidden lines, and centerlines on every hole and cylinder; no construction or smudging | 0.6: missing hidden lines or centerlines, weights not distinct, or stray lines | Messy, line types wrong or missing, not traced, or missing |

5. **HD: Orthographic & Isometric assignment rewrite (Nov 17, applied in the build script).** Rewritten from `claude/HD_Assignment_Ortho_Iso.html`. Same four deliverables and templates, with each underlay and overlay spelled out to match the lesson and the rubric. Links to the new lesson page. The old perspective banner image is dropped.
6. **New page: HD Orthographic & Isometric Views (Nov 17, applied in the build script).** Built from `claude/HD_Orthographic_Isometric.html` with 13 generated figures (`ortho_*` and `iso_*`, source `claude/ortho_figs.py`) and alt text. One guide block drawn both ways: third-angle multiview from an isometric, then the isometric from the multiview. Replaces the HD Orthographic Views .pptx, which is removed from the module and the course files.
7. **Remove HD Creating Orthographic Drawings (Nov 17, applied in the build script).** Deleted. The HD: Booleans & Complex Forms link in the Boolean orthographic step now points to the new page from item 6. Its three embedded Kaltura videos (cubes, vertical cylinders, horizontal cylinders) go with it (confirmed Nov 17). The ortho/iso page, figures, assignment, and rubric are approved as drafted (Nov 17).
8. **Prune unused rubrics (Nov 17).** The rubric list includes 7 rubrics that no assignment uses. Remove six: Dorm Room Object, Fun Part (1), Complex Forms, Complex Forms (1), Drawing Review Activity, Basic Shapes. The old Team Meeting Minutes rubric is replaced by item 11. The old Perspective Drawing and completion grade rubrics were already removed in the first build.
9. **Title II accessibility pass (Nov 17, alt text approved).** See `claude/ME1670_Accessibility_Audit.md`. In the build: fix heading levels (29 items), replace raw URL link text (41 links), add header rows to 3 tables, title the one untitled video iframe, darken blue text on gray Class Schedule cells, swap in the six fixed GIFs staged in the a11y gif_fixes folder (each stops within 5 seconds), and apply the new alt text from the register (approved Nov 17 as drafted, skipping the two removed writing handouts). Marty: Kaltura captions, linked documents, and the Ally and Canvas checker run after import.
10. **Pro module organized by CSWP segment (Nov 17).** Text headers for Segment 1 (Parametric Part Modeling: That One Part, Pattern Features, Splines and 3D Sketching, Scale and Multi-Part Files, Weird Flex), Segment 2 (Direct Modeling and Design Changes: Direct Modeling, That Green Part), and Segment 3 (Assemblies: Replacing Parts, Layout Sketches and Blocks, Top-Down, Chains). Direct modeling now follows That One Part. Your Track pacing for the Accelerated and CSWP tracks reordered to match. Already applied to the manifest, text pack, and build script. Segment 3 is ready for the additional assembly exercises Marty plans.
11. **Team Project Meeting Minutes: pass/fail rubric (Nov 17).** Replace the old 1.5 pt rubric with a simple pass/fail rubric attached to the assignment. Grading type Complete/Incomplete, 0 pts, so it stays ungraded and still counts as evidence for team contributions. Rubric is for feedback only (not used for grading, points hidden). Complete means every criterion is met. Also add "at least 5 meetings" to the assignment's Requirements section, since the description doesn't say it yet.

   | Criterion | Meets | Not yet |
   |---|---|---|
   | Legible and organized | One running document submitted as a single readable PDF, entries in date order | Hard to read, missing pages, or scattered across files |
   | At least 5 meetings | 5 or more meetings recorded, spread across the project timeline (kept along the way, not reconstructed at the end) | Fewer than 5, or entries don't line up with the team's timeline |
   | Complete entries | Every entry has a header, attendance, purpose, review of previous action items, discussion summary, decisions, action items, and next meeting | Entries missing required parts |
   | Collaborative decision making | Decisions are recorded with brief reasons, and the minutes show input from the whole team | Decisions missing, or minutes show one person deciding alone |
   | Clear action items | Each action item is specific, has exactly one owner and a due date, and is checked off at the next meeting | Vague tasks, shared or missing owners, or items never followed up |
   | Shared note-taking | The note-taker rotates so every member takes a turn | One person takes every set of notes |

12. **Complex Forms mouse: scroll wheel as a short horizontal cylinder (Nov 17).** The parabolic bump is replaced with a cylindrical scroll wheel built from a perspective box, end-face ellipses, an axis line, and tangent walls, with an enlarged detail inset. New step "Add the scroll wheel" added to HD Perspective Construction: Complex Forms, so the figures renumber to complex_07_scroll_wheel, complex_08_object_and_outline, complex_09_final_overlay. The multiview now shows the wheel in the top and front views. The build copies the hand drawing figures folder as is, so the new SVGs come along. Apply the updated page HTML and alt text from the Project.
13. **Roll Call removed (Nov 17).** The Roll Call Attendance assignment is deleted. Attendance is on paper sign-in sheets, which the syllabus already says. Applied in the build script.
14. **QS Sketch Relationships Quiz removed (Nov 17).** Deleted from Quick Start and the Class Schedule pacing row. The Sketch Relationships page stays. Its concepts move into the QS Screener (After import item 10). Applied in the build script and manifest.
15. **Writing handouts removed (Nov 17).** The two handout images and their "Writing tips" heading are removed from Proposal and Concept Sketches until accessible versions replace them (After import item 11). Applied in the build script.
16. **Text pack approved (Nov 17).** Build from the text pack as drafted.
17. **3D Sketching draft pages deleted (Nov 17).** "3D Sketching" (empty) and "EDIT: 3d Sketching Exercise" (one YouTube video, no text) are deleted. The topic is on the roadmap backlog. Applied in the build script.
18. **Meeting Minutes due wording (Nov 17).** No Canvas due date. The assignment's submission paragraph, the syllabus (grade table and team contribution paragraph), the Grade Breakdown, and the Class Schedule finals block now say the minutes are due during the final exam period per the Registrar's final exam matrix. Applied in the build scripts, syllabus draft, and manifest.
19. **Broken crank GIF removed (Nov 17).** crank_mechanism.gif was missing from the export and showed as a broken image on Mechanical Contraption Project Introduction. The image is removed and the Printables link stays (After import item 12). Applied in the build script.
20. **Tokens and late policies (Nov 18).** The Flexibility Tokens module, its three token assignments, and the Tokens grade group are removed. Students claim a token by typing "Token 1: [new due date]" in the assignment's comment box before it's due. Completion surveys stay locked until the module is done, so for those the survey's first question is the claim. Missing submissions get an automatic 0 (completion surveys included, so a survey shows 0 until it's submitted and stays 0 if it never is), and late submissions lose 1.4% per day, which is 9.8% per week. Marty removes the deduction for token users. Updated in the syllabus, How SolidWorks Credit Works, and the text pack. Applied in the build script.
21. **How to Take the CSWA and CSWP (Nov 18).** New page at the top of the Certification module, restoring the exam instructions that were in the deleted CSWA/CSWP Exam assignment: proctoring, VirtualTester steps, how credit works, CSWA tips, and CSWP tips by segment. Old names are updated, the Dropbox videos are replaced with links to the Pro That One Part and Pro That Green Part solution pages, and the flow chart link points to the QS page. How SolidWorks Credit Works links to it. Applied in the build script and manifest.

22. **HD figures (Nov 18, approved, in the build).** New generated SVGs with alt text in `claude/hand_drawing_figures_alt_text.md`. The HD: Booleans & Complex Forms assignment now gets its figures the same way the lesson pages do (INSERT tags become images with alt text). The old ribbon PNG is retired from the figures folder.
    - **Booleans Common Pitfalls.** Seven Avoid/Preferred figures, `boolean_pitfall_1` to `_7`, one INSERT tag under each pitfall bullet on HD Perspective Construction: Booleans. Revised Nov 18 per Marty: 1 is now Eyeballing openings (layout from the block's edges vs placed by eye), 3 is Arches that meet in a point (two arcs with a cusp vs one half ellipse), and 4 is Minor axis at the wrong angle (a tilted ellipse vs the minor axis running to the VP, the "lead of a pencil"). Bullet text updated to match.
    - **Complex Forms, First, Think Simple.** `ribbon_think_simple_steps.svg` replaces the slide deck PNG: box it (a 2.0 cube), remove two 1.6 corner cubes, round the bends. The page text now says the ribbon is a cube with two corner cubes removed and the bends rounded, not three intersected extrusions.
    - **HD: Booleans & Complex Forms assignment.** New body from `claude/HD_Assignment_Booleans_Complex.html`. The four old camera images are replaced by a simple SLR (`camera_01` to `_03`: multiview, construction, overlay), with each deliverable described by what it contains. Complex Forms gets a wine glass example set (`wineglass_01` to `_04`: multiview with cutting planes A to E, section views, construction, overlay) so students see a revolved form that isn't the lesson's mouse. Construction in the examples is one light blue so it recedes. This supersedes "Calls I made" item 8 (the mouse wording).
    - Sources: `hd3d.py` (shared perspective camera and edge classifier), `boolean_pitfalls.py`, `ribbon_figs.py`, `camera_figs.py`, `wine_figs.py`.
23. **Baseline quiz feedback (Nov 18, approved, in the build).** New build step `quiz_feedback.py`, run after `a11y_fix.py`. Every auto-graded question in the 20 surviving skill-building quizzes gets wrong-answer feedback (85 questions: 44 had none, 41 are extended). Existing feedback is kept.
    - **Numeric questions** get the CSWA checklist: fully defined sketches (blue lines are wrong even if dimensions were typed in the parameter boxes), Measure the finished model against the drawing, check material, units, decimals, and the property asked for, and look for a missed feature. Skipped where the feedback already covers fully defined sketches, and on Measurement Practice, which measures a provided model.
    - **Multiple choice, true/false, matching, multiple answers** with no feedback get a short prompt to check the answer in SolidWorks (Measure, Mass Properties, the design tree).
    - **Every question links** to its quiz's solution page, which holds the Kaltura video. A2 Drawing Tools Quiz and Pro 3D Sketching Practice link to their lesson pages instead (no solution video yet). Chains in Assembly and Weird Flex have no solution page, so they point students to lab or office hours.
    - Skipped: QS placeholders (screener and coilover checkpoints get feedback when they're written), attestations, uploads, and surveys. The full analysis-based feedback pass stays on the roadmap for a later term.
24. **Plagiarism and Verification Note removed (Nov 18).** Deleted from Course Introduction to cut pages to read, since the syllabus's Academic Integrity section already covers it. The one point the syllabus didn't have is added there: a SolidWorks file created before the course, or identical to another student's, gets a 0 and an OSI report. Nothing else linked to the page. Applied in the build script, manifest (148 items), and syllabus draft.

## Queued for the next build

Marty is reviewing the sandbox import and collecting notes. These are applied in the build script and manifest but not in the current package.

25. **Buy a Mouse and The Dunning-Kruger Effect removed (Nov 18).** Deleted from Course Introduction to cut pages to read. The mouse recommendation is already in the syllabus supplies list. Nothing else links to either page. Course Introduction drops to 7 items (manifest 146).
26. **Quick Start gates the SolidWorks modules (Nov 18).** A1, A2, Pro, Pro-Adv, Certification, and Speed Exercises now have SolidWorks Quick Start as their module prerequisite. Quick Start completes when the screener is submitted, so tracks open as soon as placement happens. Course Introduction, Rapid Hand Drawing, and both projects stay open from day one, since Team Topic Brainstorming (1/29) and the Individual Proposal (2/5) fall right at the end of Quick Start (decided Nov 18). Wrap-Up modules keep their own content module as prerequisite, which is gated in turn. The syllabus and How SolidWorks Credit Works now say the SolidWorks modules and Certification open once Quick Start is done. Checked in a dry run of `build.py`. Note for students who arrive already certified: they finish Quick Start before they can upload a certificate.
27. **Due date changes (Nov 24).** HD: Cylinders moves to 2/5, the same date as HD: Cubes. The Individual Project's Proposal & Concept Sketches splits into two assignments: Proposal (2/5) and a new Concept Sketches assignment (2/19), at 2.5% each so the total stays 5% (Marty, Nov 24: the proposal is the first real writing assignment). The new assignment needs its own description and rubric (Marty), and the Grade Breakdown page and syllabus table change to match. Updated in the manifest, syllabus draft, and roadmap; not yet in `build.py` (apply with the next rebuild).
