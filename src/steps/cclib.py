"""Shared helpers for the v4 build steps (Dec 2, 2026).

Works on an unzipped Canvas course export folder. Everything is found by title, so the
steps keep working on a fresh export whose ids have changed."""
import os, re, glob, html, uuid, shutil

def gid(): return 'g' + uuid.uuid4().hex
def rd(p): return open(p, encoding='utf-8').read()
def wr(p, s): open(p, 'w', encoding='utf-8').write(s)
def esc(s): return html.escape(s, quote=False)


class Course:
    def __init__(self, x):
        self.x = x
        self.mm_path = os.path.join(x, 'course_settings', 'module_meta.xml')
        self.man_path = os.path.join(x, 'imsmanifest.xml')
        self.ag_path = os.path.join(x, 'course_settings', 'assignment_groups.xml')
        self.mm, self.man, self.ag = rd(self.mm_path), rd(self.man_path), rd(self.ag_path)

    def regen_org(self):
        """Rebuild the manifest's module outline from module_meta.xml (Canvas reads module_meta; this keeps the two consistent)."""
        out = ['      <item identifier="LearningModules">\n']
        for mx, mid, mt in self.modules():
            out.append(f'        <item identifier="{mid}">\n          <title>{mt}</title>\n')
            for it in self.items(html.unescape(mt)):
                if it['ref']:
                    out.append(f'          <item identifier="{it["id"]}" identifierref="{it["ref"]}">\n            <title>{esc(it["title"])}</title>\n          </item>\n')
                else:
                    out.append(f'          <item identifier="{it["id"]}">\n            <title>{esc(it["title"])}</title>\n          </item>\n')
            out.append('        </item>\n')
        out.append('      </item>\n')
        self.man = re.sub(r'\s*<item identifier="LearningModules">.*?</item>\s*(?=</organization>)', '\n' + ''.join(out) + '    ', self.man, count=1, flags=re.S)

    def save(self):
        self.regen_org()
        wr(self.mm_path, self.mm); wr(self.man_path, self.man); wr(self.ag_path, self.ag)

    # ---------- lookup ----------
    def modules(self):
        return re.findall(r'(<module identifier="([^"]+)">\s*<title>(.*?)</title>.*?</module>)', self.mm, re.S)

    def module(self, title):
        hits = [m for m in self.modules() if html.unescape(m[2]) == title]
        assert len(hits) == 1, f'module {title!r}: {len(hits)}'
        return hits[0]  # (xml, id, title)

    def items(self, module_title=None):
        out = []
        for mx, mid, mt in self.modules():
            if module_title and html.unescape(mt) != module_title: continue
            for ix, iid in re.findall(r'(<item identifier="([^"]+)">.*?</item>)', mx, re.S):
                t = html.unescape(re.search(r'<title>(.*?)</title>', ix, re.S).group(1))
                ref = re.search(r'<identifierref>(.*?)</identifierref>', ix)
                ct = re.search(r'<content_type>(.*?)</content_type>', ix).group(1)
                out.append(dict(xml=ix, id=iid, title=t, ref=ref.group(1) if ref else None, type=ct, module=html.unescape(mt)))
        return out

    def item(self, title, module_title=None):
        hits = [i for i in self.items(module_title) if i['title'] == title]
        assert len(hits) == 1, f'item {title!r}: {len(hits)}'
        return hits[0]

    def group_id(self, title):
        m = re.search(rf'<assignmentGroup identifier="([^"]+)">\s*<title>{re.escape(esc(title))}</title>', self.ag)
        assert m, f'group {title!r}'
        return m.group(1)

    def quiz_dir(self, title):
        for f in glob.glob(os.path.join(self.x, '*', 'assessment_meta.xml')):
            if html.unescape(re.search(r'<title>(.*?)</title>', rd(f)).group(1)) == title:
                return os.path.dirname(f)
        raise AssertionError(f'quiz {title!r}')

    def page_file(self, title):
        for f in glob.glob(os.path.join(self.x, 'wiki_content', '*.html')):
            m = re.search(r'<title>(.*?)</title>', rd(f))
            if m and html.unescape(m.group(1)) == title: return f
        raise AssertionError(f'page {title!r}')

    # ---------- removal ----------
    def _renumber(self, module_xml):
        n = iter(range(1, 10000))
        return re.sub(r'(<item identifier="[^"]+">.*?<position>)\d+(</position>)', lambda m: m.group(1) + str(next(n)) + m.group(2), module_xml, flags=re.S)

    def remove_item(self, title, module_title=None, delete_content=True):
        it = self.item(title, module_title)
        mx = self.module(it['module'])[0]
        new = mx.replace(it['xml'], '')
        new = re.sub(rf'\s*<completionRequirement type="[^"]+">\s*<identifierref>{it["id"]}</identifierref>.*?</completionRequirement>', '', new, flags=re.S)
        self.mm = self.mm.replace(mx, self._renumber(new))
        if delete_content and it['ref']: self.delete_resource(it['ref'])
        return it

    def delete_resource(self, ref):
        """Delete a page, quiz or assignment and its manifest resources."""
        res = re.search(rf'<resource identifier="{ref}"[^>]*>.*?</resource>', self.man, re.S)
        if not res: return
        files = re.findall(r'<file href="([^"]+)"', res.group(0))
        deps = re.findall(r'<dependency identifierref="([^"]+)"', res.group(0))
        self.man = self.man.replace(res.group(0), '')
        for d in deps:
            r2 = re.search(rf'\s*<resource identifier="{d}"[^>]*>.*?</resource>', self.man, re.S)
            if r2:
                files += re.findall(r'<file href="([^"]+)"', r2.group(0)); self.man = self.man.replace(r2.group(0), '')
        for f in files:
            p = os.path.join(self.x, html.unescape(f))
            if os.path.exists(p): os.remove(p)
        d = os.path.join(self.x, ref)
        if os.path.isdir(d): shutil.rmtree(d)
        q = os.path.join(self.x, 'non_cc_assessments', ref + '.xml.qti')
        if os.path.exists(q): os.remove(q)

    def remove_module(self, title, delete_content=True):
        mx, mid, _ = self.module(title)
        for it in self.items(title):
            if delete_content and it['ref']: self.delete_resource(it['ref'])
        self.mm = self.mm.replace(mx, '')
        n = iter(range(1, 1000))
        self.mm = re.sub(r'(<module identifier="[^"]+">\s*<title>.*?</title>.*?<position>)\d+(</position>)',
                         lambda m: m.group(1) + str(next(n)) + m.group(2), self.mm, flags=re.S)

    def remove_group(self, title):
        self.ag = re.sub(rf'\s*<assignmentGroup identifier="[^"]+">\s*<title>{re.escape(esc(title))}</title>.*?</assignmentGroup>', '', self.ag, flags=re.S)

    # ---------- module edits ----------
    def item_xml(self, ctype, title, ref=None, published=True, indent=0):
        r = f'\n        <identifierref>{ref}</identifierref>' if ref else ''
        return (f'      <item identifier="{gid()}">\n        <content_type>{ctype}</content_type>\n'
                f'        <workflow_state>{"active" if published else "unpublished"}</workflow_state>\n'
                f'        <title>{esc(title)}</title>{r}\n        <position>0</position>\n        <new_tab>false</new_tab>\n'
                f'        <indent>{indent}</indent>\n        <link_settings_json>null</link_settings_json>\n      </item>\n')

    def insert_item(self, module_title, xml, after_title=None, before_title=None, at_end=False):
        mx = self.module(module_title)[0]
        if at_end:
            new = mx.replace('</items>', xml + '    </items>')
        else:
            anchor = self.item(after_title or before_title, module_title)['xml']
            new = mx.replace(anchor, anchor + '\n' + xml) if after_title else mx.replace(anchor, xml + anchor)
        self.mm = self.mm.replace(mx, self._renumber(new))

    def move_item(self, title, to_module, **where):
        it = self.remove_item(title, delete_content=False)
        self.insert_item(to_module, it['xml'] + '\n', **where)

    def set_prereq(self, module_title, prereq_title):
        mx = self.module(module_title)[0]
        pid = self.module(prereq_title)[1]
        block = (f'<prerequisites>\n      <prerequisite type="context_module">\n        <title>{esc(prereq_title)}</title>\n'
                 f'        <identifierref>{pid}</identifierref>\n      </prerequisite>\n    </prerequisites>')
        if '<prerequisites>' in mx: new = re.sub(r'<prerequisites>.*?</prerequisites>', block, mx, flags=re.S)
        else: new = mx.replace('<items>', block + '\n    <items>', 1)
        self.mm = self.mm.replace(mx, new)

    def set_requirement(self, module_title, item_title, rtype):
        """rtype: must_submit, must_view, or None to clear."""
        mx = self.module(module_title)[0]
        it = self.item(item_title, module_title)
        new = re.sub(rf'\s*<completionRequirement type="[^"]+">\s*<identifierref>{it["id"]}</identifierref>\s*</completionRequirement>', '', mx)
        if rtype:
            req = f'<completionRequirement type="{rtype}">\n        <identifierref>{it["id"]}</identifierref>\n      </completionRequirement>'
            if '<completionRequirements>' in new: new = new.replace('<completionRequirements>', '<completionRequirements>\n      ' + req, 1)
            else: new = new.replace('<items>', f'<completionRequirements>\n      {req}\n    </completionRequirements>\n    <items>', 1)
        self.mm = self.mm.replace(mx, new)

    def add_module(self, title, after_title, sequential=False, prereq=None):
        mid = gid()
        mod = (f'  <module identifier="{mid}">\n    <title>{esc(title)}</title>\n    <workflow_state>active</workflow_state>\n'
               f'    <position>0</position>\n    <require_sequential_progress>{"true" if sequential else "false"}</require_sequential_progress>\n'
               f'    <locked>false</locked>\n    <items>\n    </items>\n  </module>\n')
        anchor = self.module(after_title)[0]
        self.mm = self.mm.replace(anchor, anchor + '\n' + mod)
        n = iter(range(1, 1000))
        self.mm = re.sub(r'(<module identifier="[^"]+">\s*<title>.*?</title>.*?<position>)\d+(</position>)',
                         lambda m: m.group(1) + str(next(n)) + m.group(2), self.mm, flags=re.S)
        if prereq: self.set_prereq(title, prereq)
        return mid

    def add_resource(self, xml):
        self.man = self.man.replace('</resources>', xml + '  </resources>', 1)

    def add_file(self, path_in_package):
        self.add_resource(f'    <resource type="webcontent" identifier="{gid()}" href="{esc(path_in_package)}">\n'
                          f'      <file href="{esc(path_in_package)}"/>\n    </resource>\n')


def set_xml_field(path, tag, value, count=0):
    s = rd(path)
    s, n = re.subn(rf'<{tag}>.*?</{tag}>|<{tag}/>', f'<{tag}>{value}</{tag}>', s, count=count, flags=re.S)
    assert n, f'{tag} in {path}'
    wr(path, s)


# ---------- QTI question builders (Classic Quizzes) ----------
def _meta(qtype, pts, answer_ids=''):
    return (f'        <itemmetadata>\n          <qtimetadata>\n'
            f'            <qtimetadatafield>\n              <fieldlabel>question_type</fieldlabel>\n              <fieldentry>{qtype}</fieldentry>\n            </qtimetadatafield>\n'
            f'            <qtimetadatafield>\n              <fieldlabel>points_possible</fieldlabel>\n              <fieldentry>{pts}</fieldentry>\n            </qtimetadatafield>\n'
            f'            <qtimetadatafield>\n              <fieldlabel>original_answer_ids</fieldlabel>\n              <fieldentry>{answer_ids}</fieldentry>\n            </qtimetadatafield>\n'
            f'          </qtimetadata>\n        </itemmetadata>\n')

def _mat(h): return f'          <material>\n            <mattext texttype="text/html">{html.escape(h)}</mattext>\n          </material>\n'
_RES = ('        <resprocessing>\n          <outcomes>\n            <decvar maxvalue="100" minvalue="0" varname="SCORE" vartype="Decimal"/>\n'
        '          </outcomes>\n')

def q_choice(prompt_html, choices, pts=0.0, multi=False):
    ids = [str(10000 + i) for i in range(len(choices))]
    labels = ''.join(f'              <response_label ident="{i}">\n                <material>\n                  <mattext texttype="text/plain">{esc(c)}</mattext>\n                </material>\n              </response_label>\n' for i, c in zip(ids, choices))
    qt = 'multiple_answers_question' if multi else 'multiple_choice_question'
    return (f'      <item ident="{gid()}" title="Question">\n' + _meta(qt, pts, ','.join(ids)) +
            '        <presentation>\n' + _mat(prompt_html) +
            f'          <response_lid ident="response1" rcardinality="{"Multiple" if multi else "Single"}">\n            <render_choice>\n{labels}            </render_choice>\n          </response_lid>\n        </presentation>\n'
            + _RES + '        </resprocessing>\n      </item>\n')

def q_essay(prompt_html, pts=0.0):
    return (f'      <item ident="{gid()}" title="Question">\n' + _meta('essay_question', pts) +
            '        <presentation>\n' + _mat(prompt_html) +
            '          <response_str ident="response1" rcardinality="Single">\n            <render_fib>\n              <response_label ident="answer1" rshuffle="No"/>\n            </render_fib>\n          </response_str>\n        </presentation>\n'
            + _RES + '          <respcondition continue="No">\n            <conditionvar>\n              <other/>\n            </conditionvar>\n          </respcondition>\n        </resprocessing>\n      </item>\n')

def q_upload(prompt_html, pts=0.0):
    return (f'      <item ident="{gid()}" title="Question">\n' + _meta('file_upload_question', pts) +
            '        <presentation>\n' + _mat(prompt_html) + '        </presentation>\n' + _RES + '        </resprocessing>\n      </item>\n')

def q_text(html_body):
    return (f'      <item ident="{gid()}" title="Question">\n' + _meta('text_only_question', 0.0) +
            '        <presentation>\n' + _mat(html_body) + '        </presentation>\n      </item>\n')

def write_qti(x, qid, title, items, attempts=1):
    body = ('<?xml version="1.0" encoding="UTF-8"?>\n<questestinterop xmlns="http://www.imsglobal.org/xsd/ims_qtiasiv1p2" '
            'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://www.imsglobal.org/xsd/ims_qtiasiv1p2 '
            'http://www.imsglobal.org/xsd/ims_qtiasiv1p2p1.xsd">\n'
            f'  <assessment ident="{qid}" title="{html.escape(title)}">\n    <qtimetadata>\n      <qtimetadatafield>\n'
            f'        <fieldlabel>cc_maxattempts</fieldlabel>\n        <fieldentry>{attempts}</fieldentry>\n      </qtimetadatafield>\n'
            f'    </qtimetadata>\n    <section ident="root_section">\n{"".join(items)}    </section>\n  </assessment>\n</questestinterop>\n')
    wr(os.path.join(x, 'non_cc_assessments', qid + '.xml.qti'), body)
    p = os.path.join(x, qid, 'assessment_qti.xml')
    if os.path.exists(p): wr(p, body.replace('http://www.imsglobal.org/xsd/ims_qtiasiv1p2p1.xsd', 'http://www.imsglobal.org/profile/cc/ccv1p1/ccv1p1_qtiasiv1p2p1_v1p0.xsd'))


def q_numeric(prompt_html, answer, margin, pts=1.0):
    """Canvas numerical question: exact answer with an error margin (answer +/- margin scores full points)."""
    lo, hi = answer - margin, answer + margin
    return (f'      <item ident="{gid()}" title="Question">\n' + _meta('numerical_question', pts) +
            '        <presentation>\n' + _mat(prompt_html) +
            '          <response_str ident="response1" rcardinality="Single">\n            <render_fib fibtype="Decimal">\n'
            '              <response_label ident="answer1"/>\n            </render_fib>\n          </response_str>\n        </presentation>\n'
            + _RES + '          <respcondition continue="No">\n            <conditionvar>\n              <or>\n'
            f'                <varequal respident="response1">{answer}</varequal>\n                <and>\n'
            f'                  <vargte respident="response1">{lo:.4f}</vargte>\n                  <varlte respident="response1">{hi:.4f}</varlte>\n'
            '                </and>\n              </or>\n            </conditionvar>\n            <setvar action="Set" varname="SCORE">100</setvar>\n'
            '          </respcondition>\n        </resprocessing>\n      </item>\n')
