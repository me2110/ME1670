"""v4 step: Fun Builds module, with the two CSWA make-ups as its capstones (Dec 2, 2026).

Usage: python3 s04_fun_builds.py <unzipped baseline export>

- New module "Fun Builds (Optional)" after Speed Exercises, gated by Quick Start:
  Marble Machine and Aim a Cannon (unpublished placeholder pages), then the two capstones.
  The module is complete when either capstone is submitted (Complete one requirement).
- The make-ups move out of Certification and become
  "Fun Builds Capstone A: Mechanical Design with Animation" and "Fun Builds Capstone B: Sculptural Form",
  in the 0% Skill Building Practice group with no due date. Their Overview text now explains Fun Builds.
- New module "Fun Builds Wrap-Up" (prerequisite Fun Builds) holds "Fun Builds Completion",
  a graded survey (5 pts, Certification group, due 4/27, 1 attempt, not anonymous).
- Certification group keeps one 5% item: drop lowest 2 of CSWA Attestation, CSWP Attestation, Fun Builds Completion."""
import os, re, sys, html, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cclib import Course, rd, wr, gid, esc, set_xml_field, q_choice, write_qti

X = sys.argv[1]
c = Course(X)
QS = 'SolidWorks Quick Start: Coilover Build'
FB, WRAP = 'Fun Builds (Optional)', 'Fun Builds Wrap-Up'

c.add_module(FB, after_title='Speed Exercises (Optional Practice)', prereq=QS)
c.add_module(WRAP, after_title=FB, prereq=FB)

# placeholder pages
for title, slug, text in (
    ('Fun Builds: Marble Machine', 'fun-builds-marble-machine',
     'PLACEHOLDER (unpublished). Build a track, ramps, and a lift or flipper, then run a Motion Analysis study with gravity and contact so the marble rolls through it.'),
    ('Fun Builds: Aim a Cannon', 'fun-builds-aim-a-cannon',
     'PLACEHOLDER (unpublished). A cannon and a target in a Motion Analysis study. A Design Study varies the barrel angle and uses a sensor goal to land the ball on the target.')):
    pid = gid()
    wr(os.path.join(X, 'wiki_content', slug + '.html'),
       f'<html>\n<head>\n<meta http-equiv="Content-Type" content="text/html; charset=utf-8"/>\n<title>{esc(title)}</title>\n'
       f'<meta name="identifier" content="{pid}"/>\n<meta name="editing_roles" content="teachers"/>\n'
       f'<meta name="workflow_state" content="unpublished"/>\n</head>\n<body>\n<p>{esc(text)}</p>\n</body>\n</html>\n')
    c.add_resource(f'    <resource identifier="{pid}" type="webcontent" href="wiki_content/{slug}.html">\n'
                   f'      <file href="wiki_content/{slug}.html"/>\n    </resource>\n')
    c.insert_item(FB, c.item_xml('WikiPage', title, pid, published=False), at_end=True)

# capstones
OVERVIEW = ('Overview</span></h2>\n<p>This capstone finishes the Fun Builds module. Complete either Capstone A or Capstone B. '
            'Finishing Fun Builds earns the Certification credit (5%) if you have not passed the CSWA or CSWP, '
            'and it shows the same core CAD skills: part modeling, assemblies, and solving design problems.</p>\n<hr>\n<h2><span>')
practice = c.group_id('Skill Building Practice')
for old, new in (('OPTIONAL CSWA Make-Up Assignment: Mechanical Option A', 'Fun Builds Capstone A: Mechanical Design with Animation'),
                 ('OPTIONAL CSWA Make-Up Assignment: Sculptural Form Option B', 'Fun Builds Capstone B: Sculptural Form')):
    it = c.item(old, 'Certification')
    d = os.path.join(X, it['ref'])
    a = os.path.join(d, 'assignment_settings.xml')
    s = rd(a).replace(f'<title>{esc(old)}</title>', f'<title>{esc(new)}</title>')
    s = re.sub(r'<due_at>.*?</due_at>', '<due_at/>', s, count=1)
    s = re.sub(r'<all_day_date>.*?</all_day_date>', '<all_day_date/>', s, count=1)
    s = re.sub(r'<assignment_group_identifierref>.*?</assignment_group_identifierref>',
               f'<assignment_group_identifierref>{practice}</assignment_group_identifierref>', s, count=1)
    wr(a, s)
    h = next(os.path.join(d, f) for f in os.listdir(d) if f.endswith('.html'))
    body = rd(h).replace(f'<title>{esc(old)}</title>', f'<title>{esc(new)}</title>')
    i = body.index('Overview</span></h2>'); j = body.index('Learning Objectives')
    body = body[:i] + OVERVIEW + body[j:]
    wr(h, body)
    c.move_item(old, FB, at_end=True)
    mx = c.module(FB)[0]
    c.mm = c.mm.replace(mx, mx.replace(f'<title>{esc(old)}</title>', f'<title>{esc(new)}</title>'))
    c.set_requirement(FB, new, 'must_submit')

# complete one requirement
mx = c.module(FB)[0]
c.mm = c.mm.replace(mx, mx.replace('<locked>false</locked>', '<locked>false</locked>\n    <requirement_count>1</requirement_count>', 1))

# Fun Builds Completion survey, cloned from Certificate Credit: First Module
src = c.quiz_dir('Certificate Credit: First Module'); old_id = os.path.basename(src)
qid, aid, meta_res = gid(), gid(), gid()
dst = os.path.join(X, qid); shutil.copytree(src, dst)
meta = os.path.join(dst, 'assessment_meta.xml'); s = rd(meta)
s = s.replace(old_id, qid)
s = re.sub(r'<assignment identifier="[^"]+">', f'<assignment identifier="{aid}">', s)
s = s.replace('<title>Certificate Credit: First Module</title>', '<title>Fun Builds Completion</title>')
s = re.sub(r'<assignment_group_identifierref>.*?</assignment_group_identifierref>',
           f'<assignment_group_identifierref>{c.group_id("Certification")}</assignment_group_identifierref>', s)
s = re.sub(r'<points_possible>.*?</points_possible>', '<points_possible>5.0</points_possible>', s)
s = re.sub(r'<due_at>.*?</due_at>', '<due_at>2027-04-28T03:59:00</due_at>', s)
s = re.sub(r'<all_day_date>.*?</all_day_date>', '<all_day_date>2027-04-27</all_day_date>', s)
s = re.sub(r'<description>.*?</description>', '<description>' + html.escape(
    "<p>You finished Fun Builds. Submitting this earns the Certification credit (5%). "
    "If you also pass the CSWA or CSWP, only the best of the three counts.</p>") + '</description>', s, flags=re.S)
s = re.sub(r'<assignment_overrides>.*?</assignment_overrides>', '<assignment_overrides>\n    </assignment_overrides>', s, flags=re.S)
s = re.sub(r'<only_visible_to_overrides>true</only_visible_to_overrides>', '<only_visible_to_overrides>false</only_visible_to_overrides>', s)
wr(meta, s)
write_qti(X, qid, 'Fun Builds Completion', [
    q_choice('<p><strong>Are you using a flexibility token for this module?</strong></p>',
             ["No, I'm submitting on time", 'Yes, Token 1', 'Yes, Token 2'], pts=2.5),
    q_choice('<p><strong>I finished one Fun Builds capstone.</strong></p>', ['Yes, Capstone A', 'Yes, Capstone B'], pts=2.5)])
c.add_resource(f'    <resource identifier="{qid}" type="imsqti_xmlv1p2/imscc_xmlv1p1/assessment">\n'
               f'      <file href="{qid}/assessment_qti.xml"/>\n      <dependency identifierref="{meta_res}"/>\n    </resource>\n'
               f'    <resource identifier="{meta_res}" type="associatedcontent/imscc_xmlv1p1/learning-application-resource" href="{qid}/assessment_meta.xml">\n'
               f'      <file href="{qid}/assessment_meta.xml"/>\n      <file href="non_cc_assessments/{qid}.xml.qti"/>\n    </resource>\n')
c.insert_item(WRAP, c.item_xml('ContextModuleSubHeader', 'Finished a capstone? Your completion survey is below. Submitting it earns the Certification credit.'), at_end=True)
c.insert_item(WRAP, c.item_xml('Quizzes::Quiz', 'Fun Builds Completion', qid), at_end=True)

# Certification keeps the best one of three
c.ag = re.sub(r'(<title>Certification</title>.*?<drop_count>)\d+(</drop_count>)', r'\g<1>2\2', c.ag, count=1, flags=re.S)

c.save()
print('s04 done')
