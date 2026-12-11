"""Assemble the GitHub Pages site from the built players (spec Section 15, v4 plan decision 7).
python3 publish_site.py <work dir with the *_out folders> <site checkout of me2110/me1670-tutorials>
Copies each player to its stable path from site.json and writes a plain index page. Never rename a published path."""
import os, sys, json, shutil, html
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = json.load(open(os.path.join(HERE, 'site.json')))
work, dest = sys.argv[1], sys.argv[2]
rows = []
for t in SITE['tutorials']:
    src, d = os.path.join(work, t['out']), os.path.join(dest, t['path'])
    assert os.path.exists(os.path.join(src, 'index.html')), src
    shutil.rmtree(d, ignore_errors=True); shutil.copytree(src, d)
    ix = os.path.join(d, 'index.html')   # review artifacts carry a draft suffix in the title; the live page never does
    txt = open(ix).read()   # read before opening for write, or the page is truncated to nothing
    assert len(txt) > 1000, ix
    open(ix, 'w').write(txt.replace(' (click-through draft)', '').replace(' (uncropped trial)', ''))
    rows.append(f'<li><a href="{t["path"]}">{html.escape(t["title"])}</a></li>')
open(os.path.join(dest, '.nojekyll'), 'w').close()
open(os.path.join(dest, 'index.html'), 'w').write('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>ME1670 SolidWorks tutorials</title>'
    '<style>body{font-family:Roboto,Arial,sans-serif;max-width:640px;margin:40px auto;padding:0 16px;line-height:1.5}</style></head><body>'
    '<h1>ME1670 SolidWorks tutorials</h1><p>Click-through tutorials for ME1670 at Georgia Tech. Open them from the course in Canvas.</p><ul>'
    + ''.join(rows) + '</ul></body></html>\n')
print('site at', dest, len(rows), 'tutorials')
