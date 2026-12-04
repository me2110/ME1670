"""Fill the placeholders in an Individual Project page source (Dec 4, 2026).

Placeholders, resolved by a callback so the build and the preview share one renderer:
  {{page:Title}}    link target of a course page
  {{assign:Title}}  link target of an assignment
  {{file:path}}     link target of a course file, path under web_resources/
  {{block:name}}    HTML carried over from the current Canvas item (images, embeds, links)
  {{rubric}}        "How it's graded" table, from spec.py
  {{points}}        the assignment's points, from spec.py
  {{fig:name}}      a figure from figs.py, as an image with its alt text"""
import os, re
from spec import rubric_table

HERE = os.path.dirname(os.path.abspath(__file__))


def source(name):
    return open(os.path.join(HERE, 'pages', name), encoding='utf-8').read()


def render(body, resolve, assignment=None):
    if assignment:
        body = body.replace('{{rubric}}', rubric_table(assignment)).replace('{{points}}', f"{assignment['points']:g}")
    out = re.sub(r'\{\{(page|assign|file|block|fig):([^}]+)\}\}', lambda m: resolve(m.group(1), m.group(2)), body)
    left = re.findall(r'\{\{[^}]*\}\}', out)
    assert not left, f'unresolved placeholders: {left}'
    return out
