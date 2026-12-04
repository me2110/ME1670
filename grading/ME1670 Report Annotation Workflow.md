# ME1670 Design Report Annotation Workflow

Report structure and rubric revised Dec 4, 2026: Function Tree is its own section (report Section 2), matching the Spring 2027 proposal.

Instructions for annotating ME1670 individual project reports (Design for Additive Manufacturing, SLS nylon) as in-line PDF comments that students review on their own.

## Context

- **Course:** ME1670, freshman introduction to engineering graphics and design.
- **Assignment:** Individual design report on a mechanism designed in SolidWorks, printed by SLS in nylon, and measured with calipers.
- **Purpose of the report:** Communicate the logic and evidence that led to the design. Credibility comes from showing the reasoning so it is traceable and backed by evidence.
- **Not in scope:** Verification and validation testing, success criteria, repeat trials, or statistics. Students printed one set of parts and measured them once. Do not ask for more than that. The Pass and Fail column in Table 1 is not a success criterion for the design: it records whether each printed feature landed inside the range the printer should hold (nominal ±0.1 mm per printed feature).
- **Audience for comments:** The student. Write to them directly.

## Required report structure (from the handout)

1. **Cover page:** name, class and semester, project title, date.
2. **Introduction:** purpose, chosen mechanism and its common applications, tools (software, printer, measuring tools, sourced hardware), IEEE-cited sources, best hand sketches, and a labeled exploded view that sets the functional terminology (the proposal's terminology table).
3. **Function Tree:** functions, not parts, with each lowest-level function naming the part or feature that performs it. Revised from the proposal to match the built design.
4. **Manufacturing Rules:** at least 5 quantitative SLS nylon rules, each with a number, units and a rationale tied to a functional need or an SLS constraint. Design-specific requirements belong in Design Embodiment, not here.
5. **Design Embodiment (CAD):** an exploded view labeled with the functions each part performs (the Function Tree mapped onto the parts), process from functions to parts, named parts traced to the Function Tree, supplier part numbers (McMaster-Carr) for hardware, captioned and referenced figures, and the dimension and intent for every design decision (clearances, contacts).
6. **3D Prints and Dimensional Analysis:** photos assembled and disassembled; Table 1, Critical Dimensions and Fits, with Part and Feature, Reference, Nominal, Acceptable Range, Actual, Deviation, Print (Pass or Fail). Its rows start from the Critical Dimensions and Clearances table submitted with the CAD. Clearances are calculated from measured sizes and marked with an asterisk.
7. **Conclusions and Opportunities for Improvement:** trends and discrepancies between CAD and prints; each functional issue attributed to the print (a dimension it depends on failed) or the design (every such dimension passed); what they mean for the design's suitability for SLS (not the reliability of the process); specific, quantitative recommendations with McMaster-Carr parts where relevant.
8. **Engineering Drawings:** attached at the end.

In the student handout these are numbered from the Introduction (1. Introduction to 7. Engineering Drawings). The proposal is written as report Sections 1 to 3 under the same headings.

**Writing hints in the handout:** focus on the design, not "I" or "we"; give a rationale for every claim; passive voice and past tense; no vague or hedging language; evidence-based claims; concise; don't restate the assignment; name parts by function, not shape or material.

## Rubric (10 points)

| Criterion | Points |
|---|---|
| Introduction | 1 |
| Function Tree | 1 |
| Manufacturing Rules | 2 |
| Design Embodiment | 2 |
| 3D Prints and Dimensional Analysis | 2 |
| Conclusions and Opportunities for Improvement | 2 |

Use the rubric to decide where comments matter most. Never put scores, rubric levels, or grades in the comments.

## Annotation scheme

| Color | Meaning |
|---|---|
| Green | Works well. Say briefly why, sometimes with a one-line next step. |
| Yellow | Needs support, a number, a source, a figure reference, or a fix to an inconsistency. |
| Red | Vague, hedging, filler, or restated assignment wording that adds nothing to the traceability argument or is not specific to this project. |

- Text on the page gets **highlights** with a pop-up comment.
- Text inside images (drawings, BOM screenshots, function trees, figure labels) gets an **outlined rectangle** with a comment: dark green, orange, or red border.
- Function trees with colored nodes get outlines instead of highlights, because highlights blend into the node colors.
- Author on every comment: **M. Jacobson**.

## Comment style

- Brief: one to three sentences.
- Written to the student. Questions and pointers, not rewrites or replacement text.
- Plain and direct. No em dashes, no AI filler, no softening that hides the problem.
- Use the student's own numbers where possible (for example "Table 1 shows 0.14 mm, so where does 0.3 mm come from?").
- Point to the specific figure, table row or section involved.
- Name parts by function.
- Keep it at freshman level. Stick to the fundamentals: traceability, evidence, specific numbers, consistent terminology.
- Supportive but not soft. A strong report still gets yellow comments on its gaps.

## Color coding

Each printed part keeps one color of the student's choosing and hardware is gray, in the function tree, the exploded views and every figure. Check that a part never changes color and that every colored part is also labeled. Function trees will have colored nodes, so use outlines there (see Annotation scheme).

## What to check, section by section

### Introduction
- Mechanism and its function stated clearly; applications cited.
- Tools, printer, software and hardware named; hardware has part numbers.
- Labeled exploded view present, with every part named by function; these terms are the ones checked everywhere else.
- Figures referenced in the text.
- Red: restated assignment purpose, vague lines about "ensuring accuracy."

### Function Tree
- Branches are functions, not parts; each lowest-level function names the physical part or feature that performs it, colored to match the part.
- Every motion and every connection has a branch.
- Names match the text, exploded view, BOM, Table 1 and drawings.
- Revised to match the mechanism that was built, not left as proposed.

### Manufacturing Rules
- At least 5 rules, each with a number and units.
- Each rationale tied to a function or SLS constraint, not "sturdy," "adequate," "strong."
- Source of each number (printer or vendor guidance, prior prints, a test).
- A figure for each rule (sketch or CAD section) showing the feature with its number.
- Design-specific items (corner radii at fasteners, split-part decisions, project size limits) should move to Design Embodiment.
- Is there a rule for fits and clearances between mating parts?
- Do the rules conflict with the design or with Table 1 (for example a minimum feature size the design violates, a "hollow over 4 mm" rule on solid baseplates)?

### Design Embodiment
- Exploded view labeled with functions, consistent with the Function Tree.
- Every part named; names consistent across text, exploded view, BOM, function tree, Table 1 and drawings.
- Each part traces back to a function in the Function Tree.
- Every key dimension stated with its reason (clearances, interference fits, stroke, offsets).
- Figures referenced in the text and captioned with their purpose.
- BOM complete, with descriptions and quantities that match the text.
- Leftover terms from another design (for example "gear" in a design with no gear).

### 3D Prints and Dimensional Analysis
- Photos of assembled and disassembled parts.
- Reference column filled in and pointing to the right figure or drawing.
- Deviation column shows a sign (+ or -) so trends are visible.
- Every dimension and clearance the mechanism depends on is present, carried over from the CAD submission's Critical Dimensions and Clearances table.
- Acceptable range is nominal ±0.1 mm per printed feature, added for clearances (hardware counts as exact), and each Pass or Fail matches it.
- Printed parts often deviate far more than ±0.1 mm, up to about 1 mm. Fail rows are expected and are not a problem with the report. Comment on how they are used: size, direction, an SLS reason, and the print or design call in the conclusions.
- Arithmetic is correct (recompute each deviation and clearance).
- Units in the column headings.
- Terms in the table match the text and drawings.

### Conclusions and Opportunities for Improvement
- Trend stated **with its size and direction** from Table 1 (for example outer features 0.13 to 0.35 mm small, holes 0.01 to 0.28 mm large), plus an SLS reason.
- Suitability argued for the design, not for "the machine's tolerance."
- Observations instead of verdicts ("functioned as intended," "smoothly," "very little play," "no issues").
- Every recommended number traceable to Table 1 or a stated basis. Show the math where possible.
- Recommendations don't contradict the student's own rules or earlier sections.
- Guesses are labeled as hypotheses and checked against the data available.
- Each functional issue is attributed using the Pass and Fail column: a failed dependent dimension points to the print, all passing points to the design. Flag blame on the printer when the dimensions passed.

### Drawings
- All printed parts have a drawing, referenced in Table 1.
- Title block correct: TITLE reads "Assembly - Part" (for example "Geneva Escapement - Drive Wheel"; the assembly and exploded view sheets use "Assembly" and "Exploded View" as the part), units note matches the dimensions.
- Drawing values match the report and Table 1 (part numbers, pitch diameters, engraving depths, hole sizes).
- Flag notes like "dimensions not shown must be queried from the 3D model": a vendor could not make the part from the sheet.

### References
- IEEE style, and each source cited in the text.

## Cross-checks to run on every report

These have caught the most useful issues:

1. Recompute every deviation and calculated clearance in Table 1, and check each Pass or Fail against its acceptable range.
2. Compare numbers in the text against Table 1 and the drawings (nominal vs. printed, part numbers, diameters).
3. Compare part names across text, figures, BOM, function tree, table and drawings.
4. Check each recommended value against the measured deviations.
5. Check whether a conclusion contradicts a rule or an earlier section.
6. Check hardware fit against printed holes (for example a 3 mm dowel in a 2.4 mm printed hole).

When a comment relies on my own reading of a drawing or general knowledge (for example typical M3 head size), say so in the chat summary so it can be checked before returning the report.

## Technical method (PyMuPDF)

1. Copy the upload to the working folder; save the output as `<original name> - Annotated.pdf` in outputs.
2. Extract text per page to find exact anchor wording.
3. Match anchors by **word sequence**, normalizing zero-width characters, punctuation and case. Plain `search_for` misses text with hidden characters or line breaks.
4. Highlight **all quads** for multi-line anchors. Using only the first quad leaves the second line unhighlighted.
5. Set color, opacity about 0.55, comment text, author and subject on each annotation.
6. For image text, crop and render at high DPI to read it, then place a rectangle annotation with a 2 pt border.
7. Render annotated pages at about 75 to 100 DPI and view them to confirm placement. Adjust rectangle coordinates as needed.
8. Confirm every anchor matched (no missing list) and count the annotations by type and color.

## Chat summary after each report

- First sentence: how many comments, and the file link.
- One line on the color scheme.
- The cross-check findings worth reading before return, as a short list.
- Any comments that rely on my interpretation, flagged for a quick look.
- Note that placement was checked by rendering but comment pop-ups were not opened in a viewer.

## Reports annotated so far

| Student | Mechanism |
|---|---|
| Justin Richardson | Manual 5-speed shifter |
| Riley O'Neill | Gear system (revised from variable-pitch gears) |
| (Function tree only) | Flywheel Nerf dart pusher |
| Sameer Gosalia | Fidget pen clicker |
| Miles McKenzie | Slider crank |
