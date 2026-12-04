"""Baseline wrong-answer feedback for every auto-graded question in the surviving skill-building quizzes.

Run after a11y_fix.py:  python3 quiz_feedback.py COURSE_DIR

Rules
- Numeric questions get the CSWA-style troubleshooting checklist, unless their existing feedback
  already covers fully defined sketches. Existing feedback is kept and the checklist goes after it.
- Multiple choice, true/false, matching, and multiple answers questions with no real feedback get a
  short "check it in SolidWorks" prompt. Existing feedback is kept.
- Every question gets a link to the quiz's solution page (or lesson page) unless it already links there.
- Placeholder quizzes (QS coilover checkpoints, screener), attestations, uploads, and surveys are skipped.
Only non_cc_assessments is edited. Canvas imports quiz content from there.
"""
import glob, html, os, re, sys

WIKI = "$WIKI_REFERENCE$/pages/"
SOL, LES = "Watch the solution video", "Review the lesson"

# quiz identifier prefix -> (page identifier, link text)
LINKS = {
    "g00ee08b": ("gce693bec83ab4f6b5d17c78c53dad29f", SOL),   # A1 Equations
    "g11ae186": ("g1eec9713768abf635fbc55245278007f", SOL),   # A1 Troubleshooting Sketches
    "g2f70b84": ("geb5941c41bd28298573f8ab225e9236e", SOL),   # A1 Variables & Configurations
    "g4b99038": ("gdb995d9ec6c9cd55f8a78f3b00b4536c", SOL),   # A1 Fully Defining Patterns
    "g5154354": ("g73eb5dcffd020b42f22a3b4c64c47a54", SOL),   # A1 Multi-Body Modeling (V-Block)
    "g6cc2de0": ("g92e4ca08bb5182a7c833bfeb567a1c7c", SOL),   # A1 Measurement Practice
    "g7f3301a": ("g9e3872953cfdf1fac103105c05cc1c20", SOL),   # A1 Revolved Solids
    "ga5b9953": ("gb9005a6b17fd3b794eb9c3b06319cf60", SOL),   # A1 Assembly Practice
    "geffa8bd": ("g309449ad9fc774211c78759be1c4ff08", SOL),   # A1 Extruded Solids
    "g4231a13": ("g7b562d934589f6190456bf9c3c1cc654", LES),   # A2 Drawing Tools Quiz (no solution page)
    "g48ce59a": ("g5da23b93237536de2720d76078f4ade5", SOL),   # A2 Refining a Mechanical Design
    "g55c5386": ("g6274319b446a5cf2d7eaf478e595b2d9", SOL),   # A2 Daisy Cylinders
    "g8b18f47": ("g261f6eeed4fadcb40c996e47fe0650d9", SOL),   # A2 Loft and Sweep: Phone
    "gdeb3650": ("g9df7511d86bdf61bf1b8cc001c06f0e0", SOL),   # A2 Lid and Cap Challenge
    "g0eb40e1": ("gb31f220519861211aa540394d404a450", SOL),   # Pro That One Part
    "g70da002": ("g469313bb5f356a6b0c9cb227d9359a6c", SOL),   # Pro That Green Part
    "gc17d1a8": ("g6866bc6f6f4fadd67fe9385622d7419a", SOL),   # Pro Direct Modeling
    "gef27349": ("gb03c8d15582e1b1a377962b1cec6c0a2", LES),   # Pro 3D Sketching Practice (solution page not written)
    "g00059c2": (None, None),                                 # Pro SW Wizard: Chains in Assembly (no solution page)
    "g2cd0a11": (None, None),                                 # Pro SW Wizard: Weird Flex, But OK (no solution page)
}
NO_CHECKLIST = {"g6cc2de0"}    # Measurement Practice measures a provided model, so the modeling checklist doesn't apply
AUTO = {"numerical_question", "multiple_choice_question", "true_false_question", "matching_question",
        "multiple_answers_question"}

CHECKLIST = (
    "<p><strong>Not quite. Treat this like the CSWA exam and check these first.</strong></p>"
    "<ul>"
    "<li>Every sketch is fully defined (black lines). A sketch with any blue lines is wrong, even if you typed "
    "the dimensions into the parameter boxes on the left side of the screen.</li>"
    "<li>Use the Measure tool to confirm the finished model matches the drawing. It's easy to enter a parameter "
    "and assume that's what the model ended up as, but often it isn't.</li>"
    "<li>Check the material, the units, and the decimal places the question asks for, and that you're reporting "
    "the right property (mass, volume, or surface area).</li>"
    "<li>Look for a missed feature, like a fillet, a hole, a draft, or a pattern instance.</li>"
    "</ul>")
CONCEPT = ("<p><strong>Not quite.</strong> Check it in SolidWorks instead of judging by eye. Open the model or "
           "drawing and confirm your answer with Measure, Mass Properties, or the FeatureManager design tree.</p>")
NO_LINK_NOTE = "<p>If you're still stuck, bring your file to lab or office hours.</p>"

def plain(s): return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()

def link_html(page, label):
    if not page: return NO_LINK_NOTE
    return f'<p>Still stuck? <a href="{WIKI}{page}">{label}</a>.</p>'

def fix_item(it, page, label, checklist=True):
    qt = re.search(r"<fieldlabel>question_type</fieldlabel>\s*<fieldentry>(.*?)</fieldentry>", it).group(1)
    if qt not in AUTO: return it, None
    m = re.search(r'(<itemfeedback ident="general_incorrect_fb">.*?<mattext texttype=")([^"]*)(">)(.*?)(</mattext>)', it, re.S)
    old = ""
    if m:
        old = html.unescape(m.group(4))
        if m.group(2) == "text/plain": old = "<p>" + html.escape(old) + "</p>"
    has_text = len(plain(old)) >= 25
    parts = [old] if has_text else []
    if qt == "numerical_question" and checklist:
        if "fully defined" not in plain(old).lower():
            parts.append(CHECKLIST if not has_text else CHECKLIST.replace("Not quite. Treat", "Treat"))
    elif qt != "numerical_question" and not has_text:
        parts.append(CONCEPT)
    elif not has_text:
        parts.append("<p><strong>Not quite.</strong> Check which faces or edges you selected and the units the question asks for.</p>")
    if not (page and page in old) and not (page is None and has_text):
        parts.append(link_html(page, label))
    new = "".join(parts)
    if new == old: return it, "kept"
    enc = html.escape(new, quote=False)
    if m:
        it = it[:m.start()] + m.group(1) + "text/html" + m.group(3) + enc + m.group(5) + it[m.end():]
    else:
        cond = ('          <respcondition continue="Yes">\n            <conditionvar>\n              <other/>\n'
                '            </conditionvar>\n            <displayfeedback feedbacktype="Response" '
                'linkrefid="general_incorrect_fb"/>\n          </respcondition>\n        ')
        if 'linkrefid="general_incorrect_fb"' not in it:
            it = it.replace("</resprocessing>", cond + "</resprocessing>", 1)
        fb = ('\n        <itemfeedback ident="general_incorrect_fb">\n          <flow_mat>\n            <material>\n'
              f'              <mattext texttype="text/html">{enc}</mattext>\n            </material>\n'
              '          </flow_mat>\n        </itemfeedback>')
        it = it.replace("</resprocessing>", "</resprocessing>" + fb, 1)
    return it, ("added" if not has_text else "extended")

def main(course):
    counts = {"added": 0, "extended": 0, "kept": 0}
    for path in sorted(glob.glob(os.path.join(course, "non_cc_assessments", "*.xml.qti"))):
        qid = os.path.basename(path)
        key = next((k for k in LINKS if qid.startswith(k)), None)
        if key is None: continue
        page, label = LINKS[key]
        s = open(path, encoding="utf-8").read()
        out, pos = [], 0
        for m in re.finditer(r"<item ident=.*?</item>", s, re.S):
            new, how = fix_item(m.group(0), page, label, key not in NO_CHECKLIST)
            if how: counts[how] += 1
            out.append(s[pos:m.start()]); out.append(new); pos = m.end()
        out.append(s[pos:])
        open(path, "w", encoding="utf-8").write("".join(out))
    print("quiz feedback:", counts)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
