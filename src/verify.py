"""Check a built course folder before it is zipped (Dec 2, 2026).

Usage: python3 verify.py <built course dir> [baseline dir]

Fails on: an XML file that does not parse, a module item or manifest file that points at nothing,
an image or file link that does not resolve, an image with no alt attribute, a page link to a
missing page, a completion requirement for a missing item, or (if a baseline is given) an en or
em dash added anywhere new. Prints a summary and exits 1 on any failure."""
import os, re, sys, glob, html
import xml.dom.minidom as minidom
from urllib.parse import unquote

X = sys.argv[1]; BASE = sys.argv[2] if len(sys.argv) > 2 else None
def rd(p): return open(p, encoding='utf-8').read()

def check(X):
  fail = []

  xmls = [os.path.join(X, 'imsmanifest.xml')] + glob.glob(os.path.join(X, 'course_settings', '*.xml')) + \
         glob.glob(os.path.join(X, '*', 'assessment_meta.xml')) + glob.glob(os.path.join(X, '*', 'assessment_qti.xml')) + \
         glob.glob(os.path.join(X, '*', 'assignment_settings.xml')) + glob.glob(os.path.join(X, 'non_cc_assessments', '*.qti'))
  for f in xmls:
      try: minidom.parse(f)
      except Exception as e: fail.append(f'XML does not parse: {os.path.relpath(f, X)}: {e}')

  man = rd(os.path.join(X, 'imsmanifest.xml'))
  res_ids = set(re.findall(r'<resource [^>]*identifier="([^"]+)"', man))
  for f in re.findall(r'<file href="([^"]+)"', man):
      if not os.path.exists(os.path.join(X, html.unescape(f))): fail.append(f'manifest file missing: {f}')

  mm = rd(os.path.join(X, 'course_settings', 'module_meta.xml'))
  item_ids = set(re.findall(r'<item identifier="([^"]+)">', mm))
  for ct, ref in re.findall(r'<item identifier="[^"]+">\s*<content_type>(.*?)</content_type>.*?<identifierref>(.*?)</identifierref>', mm, re.S):
      if ct in ('ExternalUrl', 'ContextExternalTool'): continue
      if ref not in res_ids and not os.path.isdir(os.path.join(X, ref)): fail.append(f'module item points at missing resource {ref}')
  for ref in re.findall(r'<completionRequirement type="[^"]+">\s*<identifierref>(.*?)</identifierref>', mm):
      if ref not in item_ids: fail.append(f'completion requirement for missing item {ref}')

  page_ids = {re.search(r'name="identifier" content="([^"]+)"', rd(f)).group(1) for f in glob.glob(os.path.join(X, 'wiki_content', '*.html'))}
  page_ids |= res_ids
  docs = glob.glob(os.path.join(X, 'wiki_content', '*.html')) + glob.glob(os.path.join(X, '*', '*.html')) + glob.glob(os.path.join(X, 'non_cc_assessments', '*.qti'))
  imgs = 0
  for f in docs:
      s = rd(f)
      if f.endswith('.qti'): s = html.unescape(s)
      for l in re.findall(r'\$IMS-CC-FILEBASE\$/([^"?#<\s]+)', s):
          if not os.path.exists(os.path.join(X, 'web_resources', unquote(html.unescape(l)))): fail.append(f'broken file link in {os.path.relpath(f, X)}: {l}')
      for l in re.findall(r'\$WIKI_REFERENCE\$/pages/([^"?#<\s]+)', s):
          if l.startswith('g') and l not in page_ids: fail.append(f'broken page link in {os.path.relpath(f, X)}: {l}')
      for im in re.findall(r'<img [^>]*>', s):
          imgs += 1
          if 'alt=' not in im: fail.append(f'image without alt in {os.path.relpath(f, X)}: {im[:80]}')
  return fail, len(xmls), len(docs), imgs

fail, nx, nd, ni = check(X)
if BASE:
    old = set(check(BASE)[0])
    pre = [f for f in fail if f in old]
    fail = [f for f in fail if f not in old]
    if pre: print(f'{len(pre)} issues already in the baseline (not counted)')
if BASE:
    def dashes(root):
        n = {}
        for f in glob.glob(os.path.join(root, 'wiki_content', '*.html')) + glob.glob(os.path.join(root, '*', '*.html')) + glob.glob(os.path.join(root, 'non_cc_assessments', '*.qti')):
            s = html.unescape(rd(f)); n[os.path.relpath(f, root)] = s.count('—') + s.count('–')
        return n
    a, b = dashes(BASE), dashes(X)
    for k, v in b.items():
        if v > a.get(k, 0) and not (k.startswith('g') and a.get(k) is None and v == 0):
            if v > a.get(k, 0): fail.append(f'en or em dash added in {k}: {a.get(k, 0)} -> {v}')

print(f'checked {nx} XML files, {nd} documents, {ni} images')
if fail:
    print('FAILED:'); [print('  ' + x) for x in fail[:60]]; sys.exit(1)
print('verify passed')
