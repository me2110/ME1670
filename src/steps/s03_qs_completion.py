"""v4 step: QS Completion becomes the coilover submission and reflection (Dec 2, 2026).

Usage: python3 s03_qs_completion.py <unzipped baseline export>

- Removes the coilover placeholders: QS Coilover 1 to 4 Checkpoints and QS Coilover: Submit All Files Here.
- QS Completion (graded survey, 10 pts, 1 attempt, not anonymous, due 1/29) moves to the end of the
  Coilover build section, before the screener, with a must-submit requirement. It holds the token question,
  the Pack and Go upload, prior CAD experience questions, and a reflection built on Kember's four levels
  (habitual action, understanding, reflection, critical reflection). Full credit on submission.
All six coilover pages get a must-view requirement, matching Piston Rod and Cylinder Body.
Question text lives here; edit it here, not in Canvas."""
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cclib import Course, rd, wr, set_xml_field, q_choice, q_essay, q_upload, write_qti

X = sys.argv[1]
c = Course(X)
QS = 'SolidWorks Quick Start: Coilover Build'

for t in ('QS Coilover 1 Checkpoint', 'QS Coilover 2 Checkpoint', 'QS Coilover 3 Checkpoint',
          'QS Coilover 4 Checkpoint', 'QS Coilover: Submit All Files Here'):
    c.remove_item(t, QS)

c.move_item('QS Completion', QS, after_title='QS Coilover: Assembly')
c.set_requirement(QS, 'QS Completion', 'must_submit')
for t in ('QS Coilover 2: Preload Nut', 'QS Coilover: Spring Seat', 'QS Coilover: Rod End', 'QS Coilover: Assembly'):
    c.set_requirement(QS, t, 'must_view')  # match Piston Rod and Cylinder Body

DESC = ('<p>You built a complete coilover. Submit the assembly and reflect on how you built it. '
        'Submitting this survey earns Quick Start\'s full credit, and it unlocks the screener.</p>'
        '<p><strong>Your files must be your own work.</strong> SolidWorks files record who created and last saved them, '
        'and on GT computers that record is tied to your GT login. Every submission is checked.</p>')

items = [
    q_choice('<p><strong>Are you using a flexibility token for this module?</strong></p>',
             ["No, I'm submitting on time", 'Yes, Token 1', 'Yes, Token 2'], pts=5.0),
    q_upload('<p><strong>Upload your coilover assembly as one .zip file made with Pack and Go.</strong></p>'
             '<p>In the assembly, choose <strong>File &gt; Pack and Go</strong>, check <strong>Save to Zip file</strong>, '
             'and confirm every part and the assembly are listed before you save.</p>'),
    q_choice('<p><strong>Before this course, how much CAD had you used?</strong></p>',
             ['None', 'A little: one class or one project', 'Some: several classes or projects',
              'A lot: regular use, such as an internship, a job or a competition team']),
    q_choice('<p><strong>Which CAD programs had you used before this course?</strong> Select all that apply.</p>',
             ['None', 'SolidWorks', 'Fusion', 'Onshape', 'Inventor', 'Creo', 'CATIA or 3DEXPERIENCE', 'Tinkercad', 'Other'], multi=True),
    q_choice('<p><strong>About how many hours did the coilover take you, start to finish?</strong></p>',
             ['Less than 2', '2 to 4', '4 to 6', '6 to 8', 'More than 8']),
    q_essay('<p><strong>Reflect on the build in 150 to 250 words.</strong> Work through the four prompts in order. '
            'Each one goes a step deeper than the one before it.</p>'
            '<ol>'
            '<li><strong>What did you do?</strong> Describe the feature or step that took you the longest.</li>'
            '<li><strong>Why was it built that way?</strong> Explain the reason behind that feature\'s approach, '
            'using design intent or the Parametric CAD Flowchart.</li>'
            '<li><strong>How did your approach change?</strong> Compare how you worked on this part with how you would have '
            'approached it before this course.</li>'
            '<li><strong>What will you carry forward?</strong> Name one habit you will keep in your own parts, '
            'and one belief about CAD you now see differently.</li>'
            '</ol>'),
    q_choice('<p><strong>I built every part and the assembly in the Quick Start tutorials.</strong></p>', ['Yes'], pts=5.0),
]

qdir = c.quiz_dir('QS Completion'); qid = os.path.basename(qdir)
meta = os.path.join(qdir, 'assessment_meta.xml')
s = rd(meta)
s = s.replace(s[s.index('<description>'):s.index('</description>') + len('</description>')],
              f'<description>{html.escape(DESC)}</description>', 1)
wr(meta, s)
set_xml_field(meta, 'allowed_attempts', '1', count=1)
set_xml_field(meta, 'anonymous_submissions', 'false', count=1)
write_qti(X, qid, 'QS Completion', items)

c.save()
print('s03 done')
