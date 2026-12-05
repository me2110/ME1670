"""Individual Project (Spring 2027): one source for the milestone assignments and their rubrics.

Read by steps/s07_individual_project.py (the build) and preview.py (the review page).
A milestone page's "How it's graded" table is generated from its rubric here, so the page
and the Canvas rubric cannot drift apart. Edit the criteria here, never in the page files.

Page text and rubrics never name a date: Canvas owns due dates, so manual date changes in Canvas cannot leave the text out of sync.
Rubric levels follow the report rubric's ratios: Proficient 100%, Approaching 65%, Developing 35%, Missing 0.
Due dates are 11:59 pm Eastern, stored in UTC the way Canvas exports them (EDT from 3/14/2027)."""

LEVELS = (('Proficient', 1.0), ('Approaching', 0.65), ('Developing', 0.35), ('Missing', 0.0))

# Each criterion: (name, points, proficient, approaching, developing). Missing is always "not present".
ASSIGNMENTS = [
    dict(key='proposal', title='Individual Project 1: Proposal', page='01_proposal.html',
         old='Mechanical Contraption - Project Proposal and Concept Sketches',
         points=2.5, due='2027-02-06T04:59:00', day='2027-02-05', ext='pdf,doc,docx',
         rubric=[  # criteria named and judged as report Sections 1 to 3
             ('Introduction', 0.5,
              'The mechanism, its motion and its common applications are stated in specific terms, with IEEE citations. Tools are named: software, printer, measuring tools, and planned hardware with McMaster-Carr numbers. The terminology table names every part by its function and gives each printed part its color, hardware gray.',
              'The mechanism is clear, but applications, citations, tools or the terminology table are missing or vague.',
              'The mechanism or its function is hard to identify.'),
             ('Function Tree', 1.0,
              'Every node is a function. Every motion and every connection has a branch. Each lowest-level function names the part that performs it and is colored to match the terminology table. The figure is captioned and referenced.',
              'Mostly functions, but some nodes are parts, some motions, connections or part names are missing, or colors do not match the terminology table.',
              'The tree lists parts instead of functions, or covers only part of the mechanism.'),
             ('Manufacturing Rules', 1.0,
              'Five rules, each with a number, a unit, a rationale tied to a function or an SLS constraint, a source, and a figure that shows the feature. One rule covers clearance between mating parts. None is a design-specific requirement.',
              'Five rules with numbers, but some lack a unit, a specific rationale, a source or a figure, or one is design-specific.',
              'Fewer than five rules, or the rules are mostly qualitative.'),
         ]),
    dict(key='sketches', title='Individual Project 2: Concept Sketches', page='02_concept_sketches.html',
         clone_of='proposal', points=2.5, due='2027-02-20T04:59:00', day='2027-02-19', ext='pdf,jpg,jpeg,png',
         rubric=[
             ('Concept generation', 1.0,
              'At least three concepts that perform the same function in clearly different ways.',
              'Three concepts, but two differ only in size, angle or detail.',
              'Fewer than three concepts, or they do not address the proposed function.'),
             ('Final concept sketch', 1.0,
              'Constructed in 2-point perspective or isometric, with three distinct line weights. Motion and every connection are shown. The concept could be made from 3 to 5 printed parts that fit the project limits.',
              'Constructed, but line weights are not distinct, or motion or a connection is not shown.',
              'Freehand without construction, shaded, or the concept cannot work within the project limits.'),
             ('Labels match the function tree', 0.5,
              'Every part and function is labeled with the exact names used in the proposal, and part labels on the final concept carry the part colors.',
              'Most parts are labeled, but some names differ from the proposal.',
              'Few or no labels.'),
         ]),
    dict(key='cad', title='Individual Project 3: CAD and Embodiment', page='03_cad_embodiment.html',
         old='3D Printing Project - CAD Submission',
         points=10.0, due='2027-02-27T04:59:00', day='2027-02-26', ext='zip,stl,pdf',
         rubric=[
             ('Submission requirements', 2.0,
              'Pack and Go zip that opens, one STL per printed part, 3 to 5 printed parts, 2 or more moving parts, every part within 75 x 75 x 25 mm, total volume under 50,000 mm³, every part mechanically connected, hardware modeled.',
              'One requirement is missed, such as a missing STL, a part slightly over size, or hardware not modeled.',
              'Several requirements are missed, or the zip does not open.'),
             ('Sketch definition and design intent', 3.0,
              "Every sketch fully defined. Values are chosen design values, not leftovers. Functional relationships are dimensioned directly. Follows Part Modeling Dos and Don'ts.",
              'A few under-defined sketches or leftover values, or some functional relationships only implied.',
              'Many under-defined sketches, and dimensions that do not reflect design intent.'),
             ('Assembly function and clearances', 3.0,
              'Mates allow exactly the intended motion. No unintended interference. Clearances follow your SLS rules and fit the hardware. Every part carries its color from the terminology table, hardware gray.',
              'Motion works, but a clearance is missing or does not follow your rules, or a mate over- or under-constrains a part.',
              'Parts do not move as intended, or mating parts have zero clearance or unintended interference.'),
             ('Embodiment table', 2.0,
              'Every part maps to functions in the tree. The Critical Dimensions and Clearances table lists every dimension and clearance the function depends on, each with a nominal value, an acceptable range and an intent. The BOM is complete with quantities and McMaster-Carr numbers. Names match across all three tables and the files.',
              'All three tables are present, but critical dimensions are missing, some rows lack a range or an intent, the BOM is incomplete, or names differ.',
              'One or more tables are missing.'),
         ]),
    dict(key='drawings_pr', title='Individual Project 4a: Engineering Drawings (Peer Review)', page='04a_drawings_peer_review.html',
         clone_of='drawings_final', points=2.0, due='2027-03-20T03:59:00', day='2027-03-19', ext='pdf',
         peer_review=dict(count=1, due='2027-03-24T03:59:00', anonymous=False, automatic=False),
         rubric=[  # the review is graded on the quality of the feedback (Dec 4)
             ('Draft', 0.5,
              'One sheet per printed part, on the ME1670 template, with a complete title block, and dimensioned as a real attempt at a finished drawing.',
              'A part sheet is missing, or a sheet is largely undimensioned.',
              'Views with few dimensions.'),
             ('Feedback is actionable', 0.5,
              'Every finding names the sheet and the feature and says what a vendor could not make, measure or check from the sheet, so the author knows exactly what to change.',
              'Some findings are specific, others are general, such as "check your dimensions."',
              'General remarks only, such as "looks good."'),
             ('Feedback is thorough', 0.5,
              'Every checklist question is answered for every sheet. Three specific questions a vendor would call about. Annotations on the PDF at each feature.',
              'Some sheets or checklist questions are skipped, or there are no PDF annotations.',
              'One or two comments on the whole package.'),
             ('Feedback is trustworthy', 0.5,
              'Each finding names the course guidance it rests on, such as one of the Five Fundamentals or a section of Engineering Drawing Best Practices, and reads the drawing correctly.',
              'Some findings cite guidance, or a finding misreads the drawing.',
              'Opinions with no guidance cited, or findings that are wrong.'),
         ]),
    dict(key='drawings_final', title='Individual Project 4b: Engineering Drawing Package (Final)', page='04b_drawing_package_final.html',
         old='3D Printing Project - Engineering Drawing Package',
         points=3.0, due='2027-03-27T03:59:00', day='2027-03-26', ext='pdf', publish=True,
         rubric=[
             ('Dimensioning best practices', 1.0,
              'On every part sheet, every feature has a size and a location, overall sizes are given to edges, functional relationships are single dimensions, precision matches our printers, and no feature is dimensioned twice or to a tangent point or hidden line.',
              'Most features are fully dimensioned, with a few missing sizes or locations, double dimensions or precision issues.',
              'Missing critical dimensions, functional relationships left to calculation, or widespread double dimensioning.'),
             ('Communication of design details', 1.0,
              'Section and detail views show internal features. Fits are stated in notes. The assembly sheet shows how the mechanism works. The exploded view has explode lines, a balloon on every part, and a complete BOM whose names match the part sheets.',
              'Assembly and exploded views are present, but balloons or BOM lines are missing, names differ, or internal features lack a section.',
              'The assembly sheet or the exploded view with BOM is missing.'),
             ('Legibility and layout', 0.5,
              'Views fill the sheet in third-angle projection. Dimensions are grouped by feature and placed outside the part. Title blocks are complete, with "Assembly - Part" titles and a correct units note on every sheet.',
              'Minor crowding, overlapping text, or an incomplete title block.',
              'Cluttered sheets, scattered dimensions, or several parts on one sheet.'),
             ('What changed after review', 0.5,
              'Specific changes, each with a sheet and feature, including one decision not to change something and the reason.',
              'Changes are listed but some are general, or no decision to keep something is explained.',
              'A general statement such as "fixed the dimensions."'),
         ]),
    dict(key='report', title='Individual Project 5: Report', page='05_report.html',
         old='3D Printing Project - Report',
         points=10.0, due='2027-04-17T03:59:00', day='2027-04-16', ext='pdf',
         rubric=[
             ('Introduction', 1.0,
              'Mechanism, function and applications stated and cited. Tools, printer, software and hardware named, hardware with part numbers. Best concept sketch, and a labeled exploded view that names every part with the functional terminology. Figures referenced in the text.',
              'Purpose and mechanism are clear, but tools, citations, the sketch, the labeled exploded view or figure references are missing.',
              'Vague, restates the assignment, or omits the mechanism or its purpose.'),
             ('Function Tree', 1.0,
              'Every node is a function. Every motion and every connection has a branch. Each lowest-level function names the part or feature that performs it in the final design and is colored to match, with names that match the rest of the report.',
              'Mostly functions, but some nodes are parts, or some part names are missing or differ from the report.',
              'A list of parts, or a tree that does not match the mechanism that was built.'),
             ('Manufacturing Rules', 2.0,
              'At least five SLS rules, each with a number, a unit, a rationale, a source and a figure that shows the feature. A rule for clearance between mating parts. No design-specific items. No conflict with the design or with Table 1.',
              'Five quantitative rules, but some rationales or sources are vague, or a rule is design-specific or conflicts with the design.',
              'Fewer than five rules, or mostly qualitative.'),
             ('Design Embodiment', 2.0,
              'An exploded view labeled with functions maps the Function Tree onto the parts. Every figure shows each part in its color. Every part named consistently and traced to the Function Tree. Every key dimension stated with its intent. Captioned and referenced figures, complete BOM.',
              'Parts are identified, but the function-labeled exploded view is missing, some names differ, some key dimensions lack an intent, or figures are not referenced.',
              'Process unclear, parts incompletely identified, and few captioned figures.'),
             ('3D Prints and Dimensional Analysis', 2.0,
              'Photos assembled and disassembled. Table 1, Critical Dimensions and Fits, carries every critical dimension and clearance with reference, acceptable range, actual, signed deviation and Pass or Fail, with correct arithmetic.',
              'Photos and Table 1 are present, but critical rows, ranges, signs or Pass and Fail are missing, or some arithmetic is wrong.',
              'Limited photos, or Table 1 is incomplete.'),
             ('Conclusions and Opportunities for Improvement', 2.0,
              'Trends stated with size and direction from Table 1, with an SLS reason. Each functional issue is attributed to the print or the design using the Pass and Fail results. Recommendations are specific numbers traceable to Table 1, with McMaster-Carr parts where relevant.',
              'Trends identified, but without size or an SLS reason, issues blamed on the print or the design without the Pass and Fail evidence, or recommendations not traceable to Table 1.',
              'Vague observations and qualitative recommendations.'),
         ]),
]

PAGES = [
    # (canvas title, old title or None, source file, kind)
    ('Individual Project: Start Here', 'Mechanical Contraption Project Introduction', '00_start_here.html', 'replace'),
    ('Writing Standards', 'Technical Report Glossary', '90_writing_standards.html', 'replace'),
    ('Engineering Drawing Best Practices', 'Engineering Drawing Best Practices', ('91_best_practices_top.html',), 'wrap'),
    ('Design Tool: Functions Tree', 'Design Tool: Functions Tree', '94_functions_tree_top.html', 'swap:SliderCrank_2.png|</details>'),
    ('Design Tool: Functions Tree', 'Design Tool: Functions Tree', '93_functions_tree_examples.html', 'before:<h2 dir="ltr">Going forward'),
]

# Module order after the step. Items not listed keep their relative order after these.
MODULE = 'Individual 3D Printing Project'
ORDER = ['Individual Project: Start Here', 'Writing Standards', 'Engineering Drawing Best Practices',
         'Design Tool: Functions Tree', '4b- 3d Printing Design Rules.pptx', '4a- Personal Project - Gears Intro.pptx',
         'Snap Fit Guide.pdf'] + [a['title'] for a in ASSIGNMENTS]
DELETE_PAGES = ['Peer Review Assignment']


def rubric_table(a):
    """The "How it's graded" table for a milestone page."""
    rows = ''.join(f'<tr><td>{n}</td><td>{p:g}</td><td>{prof}</td></tr>\n' for n, p, prof, _, _ in a['rubric'])
    return ('<table style="border-collapse: collapse; width: 100%;" border="1" cellpadding="6">\n<thead>\n'
            '<tr><th style="text-align: left;">Criterion</th><th style="text-align: left;">Points</th>'
            '<th style="text-align: left;">Proficient means</th></tr>\n</thead>\n<tbody>\n' + rows + '</tbody>\n</table>')


def check():
    for a in ASSIGNMENTS:
        tot = round(sum(c[1] for c in a['rubric']), 2)
        assert tot == a['points'], (a['title'], tot, a['points'])
    assert sum(a['points'] for a in ASSIGNMENTS) == 30.0


check()
