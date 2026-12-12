# ME1670 Canvas Restructure Roadmap

Version 2.12, Dec 11 2026. **Dec 11:** the certification item bank Tank pilot is the URGENT top item in the Backlog (plan in `src/itembank/ME1670_Cert_ItemBank_Architecture.md`), and the COE2030 Hammer joins A1 in pacing week 6. Version 2.11, Nov 24 2026. **Nov 24:** A1 and A2 lineups revised for CSWA coverage and due date stacking, the week by week submission map is in `claude/ME1670_Spring2027_Due_Date_Map.md`, and the Your Track pages are planned to get timelines (backlog). Version 2.10, Nov 23 2026. **Since Nov 18:** the QS coilover tutorial pages are being built (see section 2), and the A1 lesson series is planned in `claude/A1_Lesson_Plan_DRAFT.md`. A2 revisions are next. Version 2.8, Nov 18 2026: **Final build Nov 18 (4:10 PM):** `ME1670_Spring2027.imscc` includes Build Notes items 1 to 24, verified against all 148 manifest items with zero problems, and the accessibility re-audit is clean. Build calls and the post-import checklist are in `claude/ME1670_Build_Notes.md`. Next: import, mastery path setup, Student View checks, then Quick Start content (coilover series and screener). The package can be imported into Canvas sandboxes as many times as needed, so "final" means current, not frozen. Rebuild whenever changes pile up.

Scope: the SolidWorks sequence, the new Rapid Hand Drawing module, completion credit automation, and course-wide cleanup. The Individual Project and Team Project modules are mostly untouched for now, apart from moving the Technical Report Glossary into the Individual Project and the new Team Meeting Minutes rubric.

## Guiding principles

- Reduce cognitive load. Each page lives in one place, each module has one job, and students never see to-do notes.
- Fading scaffolding. The coilover follow-along teaches the parametric philosophy, the screener sorts students into tracks, and the problem sets take over from there.
- Credit for completion, not correctness. Practice quizzes stay at 0% weight. Real credit comes from feedback surveys that unlock once the module is done.
- Automate the manual work. No hand-entered completion grades, no manual excusing, no manual track assignment. Missing and late deductions apply automatically (Nov 18).
- Creative touchpoints. A few low-constraint builds where the only hard rule is fully defined sketches, placed so they still serve CSWA/CSWP prep.
- Stay on Classic Quizzes, since mastery paths don't support New Quizzes.

## Module order

| # | Module | Notes |
|---|---|---|
| 1 | Course Introduction | Trimmed |
| 2 | SolidWorks Quick Start: Coilover Build | New, replaces Parametric CAD Core Concepts. Required for everyone. Sequential order, ends with the screener, Your Track pages, and QS Completion (Checkpoint merged in). |
| 3 | Rapid Hand Drawing | New, runs alongside the SolidWorks modules, no prerequisites. Open from day one, like Course Introduction and both projects. |
| 4 | A1: Making Perfect Parts (CSWA) | Open to all |
| 5 | A1 Wrap-Up (CSWA track) | A1 survey (CSWA). Prerequisite is A1. |
| 6 | A2: Putting It All Together (CSWA) | Open to all |
| 7 | A2 Wrap-Up (CSWA and Accelerated tracks) | A2 survey (CSWA, due 4/9) and A2 survey (Accelerated, due 3/5). Each student sees only their own. Prerequisite is A2. |
| 8 | Pro: CSWP Prep | Open to all. Organized by CSWP segment with text headers (Nov 17). |
| 9 | Pro Wrap-Up (Accelerated and CSWP tracks) | Pro survey (CSWP, due 3/5) and Pro survey (Accelerated, due 4/9). Each student sees only their own. Prerequisite is Pro. |
| 10 | Pro-Adv: CSWP Advanced Prep | Open to all. Placeholder sections for Sheet Metal, Weldments, Surfacing, Mold Tools. |
| 11 | Pro-Adv Wrap-Up (CSWP track) | Pro-Adv survey (CSWP). Prerequisite is Pro-Adv. |
| 12 | Certification | How to Take the CSWA and CSWP page first (Nov 18), then certificate quizzes, credit claims, make-ups |
| 13 | Speed Exercises (Optional Practice) | Unchanged |
| 14 | Fun Builds (Optional) | New Nov 24. Quick, fun builds with the physics tools: Marble Machine and Aim a Cannon. Ungraded. |
| 15 | Individual 3D Printing Project | Untouched, except the glossary added and the writing handouts removed |
| 16 | Team Project | Meeting Minutes get a pass/fail rubric (Nov 17) |

Gating (Nov 18, queued for the next build): A1, A2, Pro, Pro-Adv, Certification, Speed Exercises, and Fun Builds (Nov 24) require SolidWorks Quick Start complete (the screener submitted). Wrap-Ups keep their content module as prerequisite.

The Flexibility Tokens module was removed Nov 18. Tokens are claimed in assignment comments. The Quick Tips module is removed and its pages are placed inline.

## Naming convention (updated Nov 16)

Module prefixes, aligned with the certification sequence:

- QS: SolidWorks Quick Start (formerly Foundations), for example "QS Coilover 1: Cylinder Body"
- HD: Rapid Hand Drawing. Lessons "HD Perspective Construction: Cubes", assignments "HD: Cubes", solution videos "HD: Cubes Solution"
- A1 and A2: the two CSWA (Associate) modules, formerly Phase 1 and 2. Modules "A1: Making Perfect Parts (CSWA)" and "A2: Putting It All Together (CSWA)"
- Pro: CSWP Prep. Pro-Adv: CSWP Advanced Prep
- Completion surveys: "[Prefix] Completion ([Track])", for example "A2 Completion (Accelerated)"

The build manifest (`claude/ME1670_Build_Manifest_DRAFT.md`) is the source of truth for every item name. Older names in the module sections below (Foundations, P1, P2, CP, CA, feedback surveys) map to these.

## Module contents

### 1. Course Introduction

Keep: Review Syllabus, How SolidWorks Credit Works, Course Supplies, Accessing and Installing SolidWorks 2026, Class Schedule (Grade Breakdown deleted Dec 4: the syllabus grade table covers it), Midterm survey. Buy a Mouse and The Dunning-Kruger Effect are removed (Nov 18, queued for the next build).

Remove: Class Schedule Copy, Implement auto-grading, Roll Call (Nov 17, attendance is on paper sign-in sheets), Plagiarism and Verification Note (Nov 18, covered in the syllabus, to cut pages to read).

### 2. SolidWorks Foundations: Coilover Build

**Setup and orientation** (moved from Phase 1)
- Customization & Shortcuts (merge Hot Key Maps into it)
- Navigating in Space and Time
- Instant3D Is Bad (Quick Tip)

**Parametric philosophy**
- Parametric CAD Process
- Parametric Flow Chart + SW Feature Guide
- Identifying the Seven Basic Features
- Interpreting Drawings (sketch simplification strategy). The drawing interpretation exercises get folded into the coilover sections.
- Selecting and Working With Sketch Relationships (the quiz is removed Nov 17; its concepts move into the QS Screener)
- OG Parametric CAD in 1962 (optional enrichment, currently unpublished)

**Coilover build** (in progress, Nov 19 to 23)
- One page and one quiz per part, in this order with fading scaffolding: Piston Rod (every click), Preload Nut (first guided page), Cylinder (guided, lighter), Spring Seat, Rod End (terse). Levels, layout, and capture settings are in `claude/ME1670_SW_Tutorial_Style_Guide.md`; each part has its page HTML, alt text, and page plan or spec in the Project.
- Spring (Nov 23, leaning): the spring part carries configurations for its lengths (for example free length, installed with preload, and full compression), and switching the configuration in the assembly changes the length. No in-context references to break. In Quick Start students only switch configurations; building them is first taught on the A1 yoke. The in-context line and a flexible part were weighed and set aside for Quick Start.
- Then the suspension assembly, plus the companion pages SolidWorks Part Modeling Dos and Don'ts and Assembly Dos and Don'ts (drafts in the Project).
- The manifest still lists the original four placeholder pages (Coilover 1 to 4). Update it to the five parts plus the assembly before the next build.
- Each checkpoint quiz has a mass value or conceptual questions, plus an integrity upload at 0 pts

**Coilover exercise content notes** (Marty, Nov 18, more to be added). Skills the series should teach, in roughly this order:
- Navigating in 3D and getting oriented in the interface
- Turning off the Simplified Interface (the old Simplified Interface page was removed, so this lives in the coilover now)
- Reading a drawing: extracting the data and building a mental model of the primitives before building anything
- Creating sketches
- Fully defining sketches

Workflow (decided Nov 18): Marty drafts each tutorial in SolidWorks as rough notes with screenshots. Claude cleans up the text in the course voice, puts the screenshots in order, adds callouts and alt text, and drafts the checkpoint quiz and feedback, with answers taken from Marty's model.

**Removed:** the SolidWorks ortho/iso drafting quiz and its solutions page, Drawing Interpretation Exercises, design studies, Simplified Interface, Offset Peanut, PotatoChip, Handoff Activity, bottle with threads, Water Bottle Solution, Crankadillio Assembly, Crankadillio Solution, the QS Sketch Relationships Quiz (Nov 17).

### 3. Foundations Checkpoint (merged into Quick Start, Nov 16)

- F Foundations Feedback Survey (completion credit, 2%)
- F Screener: 90 minutes, 1 attempt, conceptual multiple choice plus hands-on modeling (mass values). No uploads, so it's fully auto-graded and the path releases right away. No certificate question. Now also covers the sketch relationships concepts from the removed quiz.
- Instructions: "Already certified? Take the screener anyway for placement, then submit your certificate in Certification whenever you're ready."
- Your Track pages (CSWA, CSWA Accelerated, CSWP), each released by the screener to its range only. Foundations pacing (common to everyone) goes on the Class Schedule page.

### 4. Rapid Hand Drawing

Grade group "Rapid Hand Drawing," 8%. Points are 3/6/6/15, the same 1:2:2:5 ratio as planned, chosen so the rubrics come out in clean values.

- HD Orthographic & Isometric Views (new lesson page with 13 generated figures, Nov 17, replacing Orthographic views.pptx and Creating Orthographic Drawings)
- HD: Orthographic & Isometric (3 pts, assignment rewritten with a three-level rubric, Nov 17)
- HD Perspective Construction: Cubes (lesson page), HD: Cubes (6 pts), HD: Cubes Solution video
- HD Perspective Construction: Cylinders (lesson page), HD: Cylinders (6 pts), HD: Cylinders Solution video
- HD Perspective Construction: Booleans (lesson page). Seven Common Pitfalls figures, Avoid vs Preferred, drafted Nov 18.
- HD Perspective Construction: Complex Forms / Construction from Cross-Sections (lesson page, mouse example with a scroll wheel step, Nov 17). The First, Think Simple ribbon is now a generated three-step figure (cube, two corner cubes removed, bends rounded), drafted Nov 18.
- HD: Booleans & Complex Forms (15 pts, due 2/12, before Concept Sketches). New example deliverables drafted Nov 18: a simple SLR camera for the Boolean set (multiview, construction, overlay) and a wine glass for the Complex Forms set (multiview with cutting planes, section views, construction, overlay). Construction in the examples is one light blue. Solution video placeholder.
- The old Perspective Drawing rubric is split across the three assignments, and the solution videos page is split per assignment
- 2-Point Perspective Trainer (prototype Nov 24, built in a separate chat; file in the Project as `claude/Perspective_Trainer_index.html`). An ungraded practice app for the Cubes and Cylinders lessons: students construct an assigned figure (cube, three rectangular prisms, a vertical cylinder, two horizontal cylinders) from click-placed lines, then check it and get a percent score with a numbered per-line breakdown. Two modes: Ruled (VPs on the page, lines snap) and By eye (VPs off the page, lines graded on angle). Tools follow the course color code (green verticals, blue to the left VP, orange to the right VP, gray construction that isn't graded, plus an ellipse tool). Score weights: rules 35%, construction 45%, proportion 20%. After checking, students can show the answer, extend their lines to see where they converge, or zoom out to the real VPs in By eye mode. Setup numbers in the URL let Marty give the whole class the same figure, and a PNG download carries the name, setup, score, and attempts if submissions are ever wanted. See the backlog item for hosting and next steps.

### 5. A1: Making Perfect Parts (replanned Nov 23)

Full plan in `claude/A1_Lesson_Plan_DRAFT.md`. The old video lesson pages and most of the old practice quizzes are dropped. Eight lessons with fading scaffolding, each one page plus one quiz with a mass check:

1. V-Block: Decompose, Then Build (full step by step; Trim, end conditions, custom coordinate system)
2. Yoke and Adjustable Screw (guided; multi-body, Combine Subtract for the threads, ellipse for the oval thumb grip, a 3D printing clearance revision, and the first configurations: Nominal, As Built, and LMC and MMC)
3. Hex Key and Screw Bit (drawing only)
4. Shaft Collar (drawing only, quick)
5. Tank (drawing only; draft and shell)
6. Pillow Block (part from the drawing, guided assembly with a McMaster bearing, snap ring, shaft, and the collar, plus the first width mate)
7. Gear Train (terse; modified McMaster gears, gear mate, slot mate, a downloaded motor, plus the U-joint and zipped subassembly walkthrough). Moved ahead of the stepper Nov 24 so it lands before the 2/26 CAD submission.
8. NEMA 17 Stepper configured to 23 and 34, the A1 capstone (guided; global variables, equations, configurations, Linear Sketch Pattern; optional Replace Components swap into the gear train)

The Creative Build is dropped (Marty, Nov 24: no room).

Added Dec 11: **COE2030 Hammer** (Marty's addition), built from the actual COE2030 hammer drawings. Handle: revolve plus a cosmetic thread. Head: prismatic with pockets and a circular chamfer. Pacing week 6 (2/19), before the Gear Train, with the handle threaded into the head as a two-part assembly. Details in `src/A1_Lesson_Plan_DRAFT.md`.

Open: the Equations quiz, the sketch drill quizzes, and whether the gear train reuses the stepper, pillow blocks, and collars. The manifest still lists the old A1 items; update it once the plan settles.

### 7. A2: Putting It All Together (revisions started Nov 23, order settled)

Plan in `claude/A2_Lesson_Plan_DRAFT.md`. Kept: Daisy Cylinders, Lid and Cap, and the Phone, which gets a new full step by step page because it introduces splines, 3D sketch, loft, sweep, and cavity (Nov 23). Draft order: Chain walkthrough, Ball Bearing with Cage (new Nov 24: guided; races, balls, cage, first circular pattern and circular component pattern), Daisy Cylinders, Lid and Cap, Phone, Drill Housing (new: injection moldable housing bridging CSWA and CSWP, assembled around sourced internals with width and limit mates, an exploded view, and a motion study; replaces Creative Build 3), CSWA Assembly Practice (new Nov 24: one quiz with two or three exam-style assembly problems, center of mass answers), Tape Measure, Drawings. Refining a Mechanical Design is cut (Nov 23).

Decided so far:
- The chain assembly (old A1 Assembly Practice) moves here with a walkthrough page, first in A2 (Nov 23). It carries angle and parallel mates and changing a key value in an assembly (Nov 23).
- Retractable tape measure (moved from A1, Nov 23): draft, sweep, lip and groove, and configurations for extended and retracted with the tape held at the correct length.
- Rework the Drawing Tools Quiz (backlog).
- Daisy Cylinders gets more detail (Marty, Nov 23), to be specified.
- TolAnalyst (Nov 23): a worst-case tolerance stack study on an A2 assembly, building on the yoke's LMC and MMC configs. See the backlog item.

From the earlier plan:
- Renamed with the P2 prefix
- P2 Splines and 3D Sketching stays here (single copy) to prepare for P2 Loft and Sweep: Phone
- P2 Creative Build 3: Injection Molded Part (placeholder). DFM focus on injection-molded part design, possibly including mold tooling with the Cavity feature.

### 9. CSWP Prep

- Existing CSWP content, renamed with the CP prefix and the numbering mix fixed
- SW Wizard: Chains in Assembly and SW Wizard: Weird Flex, But OK added
- Organized by CSWP segment (Nov 17): Segment 1 Parametric Part Modeling, Segment 2 Direct Modeling and Design Changes, Segment 3 Assemblies. Direct modeling follows That One Part. Segment 3 is ready for more assembly exercises.
- Brake Rotor (Nov 23, moved here from the A2 proposal): a vented, cross-drilled rotor with a hat for Segment 1. Revolve, vanes and cross-drilled holes as circular patterns, lug holes and center bore, optional curved slots, and a "change the vane count and re-measure" question. Marty models his own; the GrabCAD Brembo model is a placeholder used for inspiration only.
- TolAnalyst (Nov 23): a deeper tolerance stack study than A2's, with DimXpert tolerances on several parts. See the backlog item.
- Optimization design study (Nov 24): a physics based Design Study. Students set design variables (global variables or simulation parameters), constraints and goals through sensors, and let the optimizer find the best design, for example minimizing a bracket's mass while keeping stress under a limit. Subject to be picked. Optimization needs Premium, which Student Premium covers. Not a CSWP exam topic, so it sits after the three segments.
- Removed: Cavity/Core exercise and its solution (scrapped), the duplicate Splines page, empty pages, and the two unused 3D Sketching drafts (Nov 17)

### 11. CSWP Advanced Prep

Built Dec 4 (step s11, sources in `src/pro_adv/pages/`). Each required section is a short page and a 0 pt upload quiz for the final files from the MySolidWorks CSWPA sample exams, plus one reflection question. Students have MySolidWorks access through their SolidWorks student accounts (confirmed by Marty, Dec 4).
- Drawing Tools (path 18), first, so CSWP students meet it the week the 4a drawing draft is due
- Sheet Metal (path 20)
- Weldments (path 22)
- Surfacing (path 21, one sample exam)
- Going Further page, optional: Mold Making (path 19) and the CSWE course (path 16)

### 13. Certification

No sequential order (ungated, decided Nov 16).
- How to Take the CSWA and CSWP (new page at the top, Nov 18): proctoring, VirtualTester steps, how credit works, and CSWA and CSWP tips, restored from the deleted CSWA/CSWP Exam assignment. Links to the Pro That One Part and That Green Part solution pages.
- CSWA Certificate Upload and CSWP Certificate Upload: quizzes with one file upload question, 0 pts, must submit
- CSWA Attestation and CSWP Attestation: auto-graded statement quizzes, 5 pts each (Nov 16), unlimited attempts, keep highest. Each is a mastery path trigger.
- Two shared certificate credit claims (first module, second module), graded surveys released by either attestation
- OPTIONAL CSWA Make-Up A and B, 5 pts each. They replace a CSWA attempt only, and earn only the Certification credit, never module credit.

### 14. Fun Builds (Optional), new Nov 24

Quick, fun, ungraded builds that use the physics tools. Gated behind Quick Start like the other SolidWorks modules.
- Marble Machine: a quick build of a track, ramps, and a lift or flipper, run in a Motion Analysis study with gravity and contact so the marble actually rolls through it.
- Aim a Cannon: a cannon and a target in a Motion Analysis study. A Design Study varies the barrel angle (and optionally the launch speed) and uses a sensor goal to land the ball on the target. A gentle first look at the optimization tools Pro uses.

## Grading structure

| Group | Weight | Items | Rule |
|---|---|---|---|
| Rapid Hand Drawing | 8% | HD Ortho/Iso 3, Cubes 6, Cylinders 6, Booleans & Complex Forms 15 | None |
| Foundations Completion | 2% | Foundations survey | None |
| First Module Completion | 10% | Phase 1 survey (CSWA), Phase 2 survey (Accelerated), CSWP Prep survey (CSWP), certificate claim | Drop lowest 1 |
| Second Module Completion | 15% | Phase 2 survey (CSWA), CSWP Prep survey (Accelerated), CSWP Advanced survey (CSWP), certificate claim | Drop lowest 1 |
| Certification | 5% | CSWA Attestation, CSWP Attestation, Make-Up A, Make-Up B, all 5 pts | Drop lowest 3 (keeps the best one) |
| Skill Building (0%) | 0% | All practice, checkpoint, and creative quizzes, plus the screener | None |
| Team Project, Individual Project (formerly DFM Project) | Unchanged | | |

The total for the SolidWorks and hand drawing groups is 40%, the same as CAD Skill Building today. CSWP Ungraded merges into Skill Building. The empty Assignments group is removed. Roll Call is removed (Nov 17). The Tokens group is removed (Nov 18).

Why drop lowest 1 works. Only one item per student in each completion group can ever be a zero (the survey they haven't submitted). Certificate claims are released only when earned. So a student's grade for each group is the best of what they've earned, and certifying at any point backfills credit.

Make sure unassigned items don't count. A graded item that isn't assigned to a student doesn't count in their grade. Mastery paths decide which surveys each student gets.

## Tokens and late policy (decided Nov 18)

- The Flexibility Tokens module, its three token assignments, and the Tokens grade group are removed.
- A student claims a token by typing "Token 1: [new due date]" in the assignment's comment box before it's due. Completion surveys stay locked until the module is done, so for those the survey's first question is the claim.
- Missing submissions get an automatic 0 once the due date passes, completion surveys included. A survey shows 0 until it's submitted and stays 0 if it never is. Nothing shows 0 before its due date.
- Late submissions lose 1.4% per day (9.8% per week), set in the package's late policy.
- Marty clears the Late status for token users in the Grade Detail tray.

This replaces the Nov 15 decision to apply late penalties by hand.

## Tracks and mastery paths

### Screener (trigger in Foundations Checkpoint)

| Score | Track | Releases |
|---|---|---|
| Below 70% | CSWA: Phase 1, then Phase 2 | Your Track: CSWA (page), Phase 1 survey (CSWA), Phase 2 survey (CSWA) |
| 70 to 89% | CSWA accelerated: Phase 2, then CSWP Prep | Your Track: CSWA Accelerated (page), Phase 2 survey (Accelerated), CSWP Prep survey (Accelerated) |
| 90% and up | CSWP: CSWP Prep, then CSWP Advanced | Your Track: CSWP (page), CSWP Prep survey (CSWP), CSWP Advanced survey (CSWP) |

Every track is two modules. All first modules are due 3/5 and all second modules are due 4/9, so weekly reminders work the same for everyone. Track-specific surveys are separate items with their own due dates, and students only see the ones released to them. Survey titles carry the track in parentheses for the instructor; student-facing wording can be identical.

Pacing (decided Nov 15): practice challenge quizzes have no due dates. Each track gets a "Your Track" page, released by the screener, that welcomes the student to the track, explains what's ahead, and lists suggested pacing dates for every challenge in the order that track does them, plus the two module due dates. Planned Nov 24: the pacing list becomes a timeline with every graded deadline on it too (see the backlog item Your Track timelines). Marty reviews upcoming dates in lecture twice a week. Items without due dates don't appear in the Canvas calendar or To Do list, which is acceptable given the lecture reviews.

The cutoffs are a starting point. What matters most is that the screener content differentiates well.

### Certificate quizzes (triggers in Certification)

- Passing the CSWA or CSWP attestation (100%) releases the two shared certificate credit claims (first module, second module). Attestations allow unlimited attempts, keep highest.

### Survey gating

Each survey lives in its Wrap-Up module, with the content module as the prerequisite. Content modules use "complete all requirements." Quizzes with integrity uploads use "must submit" (test 1 showed upload quizzes can't auto-grade). Quizzes without uploads may use "score at least" with wiggle room.

## Due dates (Spring 2027)

Every item gets a due date for pacing. The existing Class Schedule page is the source of truth and is already on Spring 2027 dates (Fridays 1/15 to 5/7, MLK in week 2, spring break in week 9, final lectures 4/26 A and 4/27 C). Official GT final instructional days are Apr 26-27, 2027. Final exam periods confirmed by Marty (Nov 16): Section A Wed May 5, 11:20 AM-2:10 PM; Section C/C01 Thu May 6, 8:00-10:50 AM. Spring break confirmed: Mon Mar 8 to Fri Mar 12.

Defaults agreed Nov 15:
- Foundations runs weeks 1 to 3. Screener due 1/29. Phase 1 starts week 3 as now.
- First modules due 3/5 (Phase 1 for CSWA, Phase 2 for Accelerated, CSWP Prep for CSWP). Second modules due 4/9 (Phase 2 for CSWA, CSWP Prep for Accelerated, CSWP Advanced for CSWP).
- Rapid Hand Drawing: Ortho/Iso 1/22, Cubes and Cylinders 2/5 (same date, Nov 24), Booleans & Complex Forms 2/12 (moved Dec 4 to prepare students for Concept Sketches).
- Individual Project (Nov 24): Proposal & Concepts splits into Proposal (2/5) and a separate Concept Sketches assignment (2/19), 2.5% each (Marty: the proposal is the first real writing assignment).
- Certificate quizzes and make-ups due 4/27, the last final instructional day (the syllabus accepts nothing after that except the final presentation). Exams can be taken any time, proctored in any lab period or office hours session, week 15 at the latest. Passing early exempts students from remaining module content with full credit (decided Nov 16).
- Final Presentation and Team Meeting Minutes have no Canvas due date in the package. Every schedule and doc says they're due during the final exam period per the Registrar's final exam matrix. Marty sets section due dates after the sections merge (Nov 17).
- Practice challenges carry no Canvas due dates. Their suggested pacing dates live on the Your Track pages (and on the Class Schedule page for Foundations), spaced evenly between each module's start and due date. Graded items keep real due dates: module surveys, Rapid Hand Drawing assignments, certificate quizzes, make-ups, and the projects.
- Marty reviews all dates after import.

## Build manifest

Saved as `claude/ME1670_Build_Manifest_DRAFT.md` (Nov 16): every module and item in final order with names, types, requirements, groups, and dates, plus the mastery path setup table. Its four open decisions were resolved Nov 16 (see the manifest). The manifest is the source of truth for names and order where it differs from the module sections above.

## Text pack

Saved as `claude/ME1670_Text_Pack_DRAFT.md` (Nov 16, approved Nov 17): survey templates, the three Your Track pages with pacing tables, screener instructions, Wrap-Up intro, certificate upload, attestation, and credit claim wording, and the How SolidWorks Credit Works outline. Token wording updated Nov 18.

## Module count (decided Nov 16, updated Nov 18)

Quick Start Checkpoint is merged into Quick Start, which uses sequential order (screener, Your Track pages, and QS Completion at the end). Track modules stay non-sequential with separate Wrap-Up modules, so every module stays open for review. Wrap-Up modules are named by track (decided Nov 16), since students on other tracks may see them as empty headers. With Flexibility Tokens removed Nov 18, the final list is 15 modules (see the manifest). Fun Builds makes it 16 (Nov 24, not yet in the manifest). No sandbox test needed.

## Surveys (decided Nov 16)

Gating (confirmed Nov 16): each completion survey is released by track (mastery paths) and locked by its Wrap-Up module's prerequisite (content module complete, all requirements). Certificate credit claims are the exception: released by an attestation with no module gate.

Each module's credit item is a two-question completion survey (token question, plus "I've completed every challenge"), graded and not anonymous, 10 pts, 1 attempt. Course feedback moves to one anonymous ungraded midterm survey in Course Introduction (open 2/22 to 3/5). No end-of-term survey, since the institute's external end-of-course evaluation covers it.

## Syllabus

Spring 2027 syllabus draft saved as `claude/ME1670_Syllabus_Spring2027_DRAFT.md` (Nov 15, updated through Nov 18). New grade table, a "How Skill Building Works" section explaining tracks, surveys, and certificates, and Spring 2027 dates.

Decided Nov 15, revised Nov 18: tokens are claimed in the assignment comment box (or the survey's first question for completion surveys), and Canvas applies missing and late deductions automatically (see Tokens and late policy). Office hours TBD.

Open syllabus items: TA. Attendance is on paper sign-in sheets, so Roll Call is removed (Nov 17). Spring break and final exam periods confirmed Nov 16.

## Sandbox tests (done Nov 16)

1. A quiz with a numeric question and a 0-pt file upload. Does the module requirement "score at least" complete right away, and does a mastery path release right away, or do both wait for manual review?
2. A graded survey with essay questions. Does it award full points on submission?
3. Can one item be released by mastery paths on two different triggers?
4. If a trigger's score changes (edited or retaken), does the path re-evaluate?
5. Drop lowest 1 in a group where one item isn't assigned to the student. Does Canvas compute correctly?

**Test 1 result (Nov 16): fails.** A quiz with a file upload, even at 0 pts, can't auto-grade for mastery paths. Decisions:
- Skill building modules use "complete all requirements," with "must submit" on quizzes that have integrity uploads. A pending upload still counts as submitted, so Wrap-Up surveys unlock without manual review. Integrity uploads stay inside the quizzes. Trade-off: a student could submit wrong answers and still complete the module, so the "score at least" wiggle-room idea is dropped for upload quizzes. Quizzes without uploads (multiple choice, for example) can still use "score at least."
- The screener has no uploads, so it's unaffected.
- Coilover (decided Nov 16): one "Submit all files here" quiz in Foundations with "must submit," due before the screener. Other coilover checkpoints have no uploads.
- Certification (decided Nov 16): one Certification module with no sequential order (ungated). CSWA and CSWP Certificate Upload quizzes (must submit, 0 pts), CSWA and CSWP Attestation quizzes (auto-graded, unlimited attempts, keep highest; statement: passed in a proctored ME1670 session, lab or office hours, and uploaded the certificate), the two shared credit claims released by either attestation, and Make-Up A and B. Gating was dropped because sequential order would lock CSWP-only students behind the CSWA upload. A missing upload shows in the Gradebook as an attestation score next to an empty upload.

**Test 2 result (Nov 16): passes.** Graded surveys award full credit automatically on submission, and they can be released by mastery paths. The survey-based credit design stands.

**Test 3 result (Nov 16): passes.** One item can be released by more than one trigger. Build two shared certificate credit claims (first module, second module), released by either the CSWA or the CSWP attestation.

**Test 4 result (Nov 16):** when a trigger is retaken or regraded, Canvas moves students up a tier but never down. Decisions:
- Screener: single attempt (prevents retaking to climb tiers). Extra attempts only by instructor moderation.
- Attestation quizzes: unlimited attempts, keep highest, so a misclick can't lock a student out. Retakes can only add credit they're entitled to.
- If a screener score is ever lowered (for example after fixing a bad question), students already on a higher track stay there until moved manually.

**Test 5 result (Nov 16): passes.** In a weighted group with drop lowest 1: a skipped survey (0) with no other assigned item counts as 0, not as an empty group; a completed survey gives full credit; a certificate claim covers a skipped survey; both completed gives full credit. Items not assigned to a student are excluded from that student's grade by Canvas, which is what protects students from other tracks' items in the real course.

## Hand drawing figures

All HD lesson and example figures are generated SVGs with outlined Roboto text, PNG previews, and alt text in `claude/hand_drawing_figures_alt_text.md`. The build copies them into a hidden `hand_drawing_figures` folder. Style rules are in `claude/ME1670_figure_style_guide.md`.

| Set | Script | Status |
|---|---|---|
| Ortho/iso guide block (13) | `ortho_figs.py` | In the build (Nov 17) |
| Booleans block lesson (9) | `boolean_figs.py` | In the build |
| Booleans Common Pitfalls (7) | `boolean_pitfalls.py` | In the build (Nov 18; 1, 3, and 4 revised per Marty) |
| Complex Forms mouse (12) | `mouse_figs.py` | In the build (scroll wheel step Nov 17) |
| Think Simple ribbon steps (1) | `ribbon_figs.py` | In the build (approved Nov 18). Replaces the slide deck PNG. Page text now says cube, two corner cubes removed, bends rounded. |
| Assignment camera example (3) | `camera_figs.py` | In the build (approved Nov 18) |
| Assignment wine glass example (4) | `wine_figs.py` | In the build (approved Nov 18) |

`hd3d.py` is the shared perspective camera and visibility and cutting edge classifier used by the Nov 18 scripts. The car sketches in the Complex Forms deck appear to be another artist's signed work, so they're not used.

The Complex Forms deliverable (decided Nov 15) mirrors the Boolean structure, four pages: orthographic multiview with cutting plane lines (no isometric), section views labeled A-A and so on, perspective construction with all three line weights, and a traced overlay. The HD: Booleans & Complex Forms rubric has matching Complex Forms criteria.

## Gradebook order (decided Nov 16)

- The build sets assignment group positions in course order and item positions within each group in module order, so the default Gradebook order follows the course as closely as Canvas allows (default order sorts by group, then position).
- For an exact match: Gradebook gear icon (Settings) > View Options > Arrange By > Module > Apply Settings. In older layouts it's View > Arrange By > Module. It is not in the column header menu.
- To declutter, use View > Filters to hide the 0% Skill Building group, leaving only the columns that affect grades. Items not assigned to a student (other tracks) appear grayed out.

## Accessibility (Title II)

Static audit and fixes in `claude/ME1670_Accessibility_Audit.md` and `claude/ME1670_Alt_Text_Register.md`, applied by `a11y_fix.py` after the build (Nov 17). The re-audit finds no remaining static issues. After import, Marty handles Kaltura captions, linked documents, and the Ally and Canvas checker run.

## Watch item

- Mastery paths only work with Classic Quizzes. If GT announces a required move to New Quizzes before New Quizzes supports mastery paths, the tracks and automated credit need rework.

## Quiz feedback pass (deferred until after the build, added Nov 16)

Decision Nov 16: do this after the build is done, as follow-up work.

Update Nov 18: the analysis-based pass won't happen this term. Instead, every auto-graded question gets baseline feedback in the build (Build Notes item 23, `quiz_feedback.py`): a CSWA-style troubleshooting checklist on numeric questions, a "check it in SolidWorks" prompt on the rest, and a link to the solution video page. The plan below stays for a later term, and its feedback replaces the baseline question by question.

Goal: helpful feedback, with figures where possible, for every wrong answer on every auto-graded quiz question that survives the restructure.

Scope from the audit of the export: 21 surviving quizzes plus the "Unfiled Questions" bank (31 gradable questions, counted in the original audit), about 120 auto-graded questions in total (71 numeric, 43 multiple choice, 5 matching, 1 true/false). About half have any incorrect-answer feedback today, much of it generic or empty (19 empty blocks, 6 that only say "Solution Video:"). Only 8 include an image. New quizzes (coilover checkpoints, screener, creative builds, gears, CSWP Advanced) get feedback when their content is written.

Canvas constraint: Classic Quizzes can only give per-answer feedback on multiple choice. A numeric question has one incorrect-answer feedback block, because every numeric "answer" Canvas accepts is treated as correct. So numeric feedback is a diagnostic checklist specific to that part, with the most common mistakes first and a figure marking the feature students most often miss.

Plan:
1. Pull the Student Analysis report for each surviving quiz from the Fall 2026 course (and earlier terms if available). Clustering actual wrong answers shows which mistakes happen most, so the feedback targets real errors. Batch options: Claude drives Canvas through Claude in Chrome using Marty's logged-in session (Quiz Reports API, no token needed), or a Python script with a personal access token. Either way, strip student names, IDs, and sections before anything leaves Marty's machine (FERPA), and check GT guidance on student data with AI tools.
2. Claude drafts a Quiz Feedback Register (markdown, like the Drawing Comment Register): per question, the correct answer, the common mistakes in frequency order, the feedback text, and a figure plan. Multiple choice gets feedback on every wrong choice.
3. Figures: annotated crops of each question's own drawing (marking the commonly missed feature or dimension), in the figure style guide's colors and outlined Roboto text, plus schematic figures where a crop can't show the mistake.
4. Marty reviews the register, then the approved feedback and figures go into the live course (by import or edited in Canvas).

Open decisions: whether feedback may give the approximate correct value (some current feedback does, such as "around 115g"), and feedback voice (default: the course's supportive, direct voice, about what to check rather than the answer).

## Build split

### Claude builds in the .imscc

- Module order, Wrap-Up modules with prerequisites, and item requirements
- Grade groups, weights, and drop rules, plus the missing and late policies
- 37 integrity uploads set to 0 pts. Measurement Practice converted to a graded quiz.
- All removals, moves, Quick Tip placements, renames, and duplicate cleanup listed above
- Perspective split into three assignments, with rubrics and solution pages split; the HD lesson pages and figures
- Placeholders: Coilover 1 to 4 with checkpoint quizzes, screener shell, Creative Builds 1 to 4, McMaster gears activity, CSWP Advanced topic sections
- Completion surveys and certificate claims, each with the token question. Surveys are not anonymous, so token use shows up per student.
- CSWA and CSWP Certificate quizzes and attestations, and the How to Take the CSWA and CSWP page
- Your Track pages for CSWA, CSWA Accelerated, and CSWP with pacing tables; due dates removed from all practice challenge quizzes
- Spring 2027 due dates
- Glossary moved to the Individual Project
- Title II fixes (`a11y_fix.py`)

### Marty does in Canvas after import

The full list is in the Build Notes, After import. In short:
- Mastery path rules on the screener and both attestations, then verify the released items show "Mastery Paths" in Assign To. Check "Allow in mastery paths" on the three Your Track pages first, or they won't appear in the path item picker.
- Check the late policies carried over, and reconnect TurnItIn
- Set Final Presentation and Meeting Minutes due dates per section after the sections merge
- Tune the requirement passing scores and review the due dates
- Author the new content and publish as it's ready
- Student View tests at low, middle, and high screener scores, plus a certificate submission, and a check that unpublished placeholders don't block QS Completion

## Backlog

In rough priority order, with URGENT items first. When Marty asks what's next for ME1670, start here.

### URGENT (top of the list)

- **Certification item banks: Tank pilot** (added Dec 11, URGENT). Graded CSWA/CSWP-style quiz banks in Canvas, built from drawing families with letter variables and SolidWorks-verified answers. Full plan and status in `src/itembank/ME1670_Cert_ItemBank_Architecture.md`, code in `src/itembank/`. Done: architecture, the CadQuery answer pipeline, the Tank model from the 5B Tank drawing (mm, ABS) with the McMaster 5350K32 fitting cut, 56 variants, base mass 44.67 g, ±0.25 % tolerance, ports 50 to 65. Next, in order:
  1. ~~Letters~~ Approved Dec 11: A wall 2.0, B top draft 12°, C port length 50, D top height 40, E bottom height 40.
  2. ~~Lettered base drawing~~ Draft Dec 11 for Marty's review (`src/itembank/families/tank/tank_drawing.py`).
  3. ~~One filled-in drawing per variant~~ Done Dec 11 (56 sheets, same script with `--variants`).
  4. ~~SolidWorks spot checks~~ Done Dec 11: base plus four extremes all within 0.016 % of CadQuery.
  5. Q1 distractor feedback (missing R3, missing fitting cut, wrong wall, default material).
  6. Canvas test package (question banks, quiz, drawings in hidden Course Files), then the sandbox tests in the plan (multiple dropdowns import, hidden-file images).
  7. Propose the me1670-cert-item-bank skill update with the proven workflow, then the next families: Hex Key and Screw Bit (A1), and from A2 the Bearing Chase ball cage (already variable-driven), Lid and Cap, and a new Linear Rail (Marty, Dec 11).

### Everything else

- **Quick Start content:** the coilover series (Coilover 1 to 4 and their checkpoints) and the screener, which now also carries the sketch relationships concepts. Needed by weeks 1 to 3. See the coilover content notes under Module contents, section 2.
- **Your Track timelines** (added Nov 24): replace each Your Track page's plain pacing table with a vertical timeline like the draft in the ME1670 Track Timelines artifact (one colored line per track, a station for every submission, graded work as rings with its weight, practice as dots, a week rail with the share of the grade due). Each page shows only its own track, and every graded deadline sits on the line alongside the practice stops, so students see the whole week in one place. Source data is `claude/ME1670_Spring2027_Due_Date_Map.md`; the build script generates the three timelines from it, so a date change updates every page. Canvas limits: pages strip `<style>` and `<script>` and allow only some inline styles, so the timeline is a table or list styled inline (a colored left border for the line, bold rings as text badges), with no filters or sticky headers. Keep it real HTML, not an image, so each challenge name still links to its quiz and screen readers read it in order. Check it in the Canvas editor, on the mobile app, and with Ally before the screener opens (Your Track pages release 1/29). Also consider the combined three-track view on the Class Schedule page for instructors and TAs.
- **2-Point Perspective Trainer** (added Nov 24, prototype in the Project as `claude/Perspective_Trainer_index.html`; built in the "2-point perspective drawing app" chat). Remaining steps:
  - Marty tries it on each figure and tunes the grading tolerances at the top of the script (current guesses: ruled lines get full credit within 0.5° of the VP, proportions within ±15%).
  - Publish on GitHub Pages (a public repo with the file as `index.html`, then Settings > Pages > main branch).
  - Ask GT's Canvas admins whether iframes from github.io are allowed. Then embed it on HD Perspective Construction: Cubes and Cylinders, about 1000px tall, with an "Open in new tab" link under it, since Canvas mobile handles iframes poorly.
  - Keep it optional practice. The hand drawing assignments stay the graded path, and the lesson pages already teach the same steps in text and figures, so students who can't use a pointer-driven tool lose nothing. Run it through an accessibility check (keyboard use, labels, contrast) before it goes live.
  - Scoring assumes the viewer looks straight at the front edge, which is a convention, so proportion carries only 20%. It works on a phone but the figure is small; a laptop or tablet fits better.
  - Next figures: triangular prisms and inclined planes, which need sloped lines to vanishing points above or below the horizon. These would support HD Perspective Construction: Booleans.
- **Quiz feedback pass** (see the section above), a later term. Baseline feedback is in place (Nov 18). Also write solution pages for Pro 3D Sketching Practice, Chains in Assembly, and Weird Flex, then point their feedback links there.
- **Rework the A2 Drawing Tools Quiz completely** (added Nov 17). It's weak as written. Write new questions with figures and wrong-answer feedback, and fresh alt text (the current register entries for this quiz are interim).
- **Tolerance stack activity** (added Nov 17): a new activity before or alongside the Engineering Drawings deliverable. Students work a 1D worst-case stack (and optionally RSS) on a simple fixture or locating problem, choose datums, and show whether a positioned feature meets its spec. Goal is to prepare students for industry intern design challenges (fixture design, datuming strategy, tolerance stack). Build it from an original example, not from any company's confidential challenge materials.
- **TolAnalyst in A2 and Pro** (added Nov 23): teach worst-case tolerance stack-up with DimXpert plus TolAnalyst. A2 gets a first study (the yoke's LMC and MMC configs in A1 set up the idea), and Pro goes deeper. Pairs naturally with the tolerance stack activity above: students work the stack by hand, then check it in TolAnalyst. License confirmed (Nov 23): GT students have SolidWorks Student Premium, which includes TolAnalyst. It's an add-in, so the lesson needs a step to turn it on.
- **Reshoot the Visualize walkthrough** (added Nov 23, on hold Nov 24 since the A1 Creative Build is dropped): the existing Canvas page for the A1 Creative Build uses Marty's hand-drawn labels. Reshoot the screenshots and redo the labels at the quality of the QS coilover series, and cover what the build requires (depth of field in the camera, an emissive appearance or light). Same workflow as the coilover pages: Marty captures, Claude labels, orders, cleans the text, and writes alt text.
- **Individual project, tolerancing and inspection** (added Nov 17): require integral tolerance and fit callouts on the drawing package (fits on mating features, tolerances tied to function), and clearly defined inspection dimensions shown in the rounded inspection frame (ASME Y14.5). Update the drawing assignment, rubric, and feedback to match.
- **Replace the two writing handouts** (Basic Writing Expectations, Topic Sentences) on Proposal and Concept Sketches with accessible versions (added Nov 17). Removed from the build until then.
- **3D sketching exercise** (added Nov 17): two unused drafts were deleted from the course, an empty "3D Sketching" page and "EDIT: 3d Sketching Exercise" (a single YouTube video, youtube.com/watch?v=bGOE_f-AFfA, with no text). Build a proper 3D sketching exercise for the Pro module, alongside Pro 3D Sketching Practice and its solution page, which is still to be created.
- **Orthographic bracket template** (Marty, Illustrator, added Nov 18): update the bracket template for HD: Orthographic & Isometric.
- **Crank mechanism animation:** re-upload crank_mechanism.gif to Mechanical Contraption Project Introduction if wanted, stopping within 5 seconds (WCAG 2.2.2).
- **CSWP Advanced content:** Sheet Metal, Weldments, Surfacing, Mold Tools.
- **A1 lesson series** (planned Nov 23, `claude/A1_Lesson_Plan_DRAFT.md`): eight new lesson pages and quizzes, each needing Marty's model first. The McMaster gears activity is now the A1 gear train capstone.
- **A2 revisions** (next): lineup with the chain walkthrough and tape measure, in the same fading style as A1.
- **Instructional content revision:** phase out the old video-based lesson content (keep solution videos), building skills like materials, Measure, and mass properties into scaffolded tutorials such as the coilover. Transitional duplicates (for example the Splines page in both P2 and CSWP Prep) get resolved then.
- **Individual project:** DFM focus, fit coupon activity, drawing review in lecture, notes on drawings, peer review, Technical Report Glossary revision
- **Team project:** more structure with a defined project set and cutaways, intermediate assignments, team schedule, concept sketches
- **Hand-drawn exemplars (optional):** scans of real student or instructor drawings showing the three line weights on paper, to sit beside the generated camera and wine glass examples

### Fall 2027 (added Dec 4)

Dropped from the Spring 2027 A2 for time. Full scope notes are in the A2 lesson plan's history.
- **Drill Housing** (A2): an injection moldable housing that bridges CSWA and CSWP part modeling. Shell, draft, ribs, screw bosses, lip and groove, grip curves. Then an assembly around sourced internals with limit mates, width mates, an exploded view, a motion study, and interference and collision detection. Open: which vendors for the internals and how much interior to model.
- **Retractable Tape Measure** (A2 capstone): draft, sweep, lip and groove, and configurations for extended and retracted with the tape held at the correct length. Also the natural subject for the A2 Drawings lesson.
- **SolidWorks Practice Problem 18.6a and 18.6b** (dropped from A1 for time, Dec 4): a lever arm covering Mirror and Hole Wizard. Hole Wizard moved into the A1 Gear Train; Mirror has no home yet.
- **Zipped files and flexible subassemblies** (dropped with the A1 U-joint, Dec 4): download, extract before opening, insert a subassembly and make it flexible. Students struggle with zipped files on the exam.

### Done since Nov 16

- Rapid Hand Drawing orthographic and isometric: new lesson page, assignment rewrite, three-level rubric, Creating Orthographic Drawings retired (Nov 17, in the build)
- HD Perspective Booleans and Complex Forms lesson pages with generated figures (in the build)
- HD: Booleans & Complex Forms examples replaced with the camera and wine glass sets, matching the deliverables page for page (drafted Nov 18, Build Notes item 22)
- Booleans Common Pitfalls figures and the Think Simple ribbon steps (drafted Nov 18, Build Notes item 22)
- Tokens and late policy redesign (Nov 18)
- How to Take the CSWA and CSWP page restored (Nov 18)
- Meeting Minutes pass/fail rubric and final exam period wording (Nov 17)
- Baseline wrong-answer feedback on every auto-graded quiz question (Nov 18, Build Notes item 23)
- Ribbon, camera, and wine glass figures approved; Booleans pitfalls 1, 3, and 4 revised (Nov 18)
