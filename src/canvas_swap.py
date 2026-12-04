"""Swap images/<name> links for Canvas file links, from a folder listing.
python3 canvas_swap.py canvas_body.html listing.json out.html
listing.json: the JSON from /api/v1/folders/<id>/files?per_page=100 (after uploading the new files).
Checks every images/ link resolves, no scripts, no en or em dashes."""
import json, re, sys
body, listing, out = sys.argv[1:4]
L = {f['display_name']: f['id'] for f in json.load(open(listing))}
L.update({f['filename']: f['id'] for f in json.load(open(listing))})
h = open(body).read()
missing = sorted({n for n in re.findall(r'src="images/([^"]+)"', h) if n not in L})
assert not missing, f'not in the folder listing: {missing}'
def r(m):
    i = L[m.group(1)]
    return f'src="/courses/593354/files/{i}/preview" data-api-endpoint="https://gatech.instructure.com/api/v1/courses/593354/files/{i}" data-api-returntype="File"'
h = re.sub(r'src="images/([^"]+)"', r, h)
assert 'images/' not in h and '<script' not in h and not re.search('[–—]', h)
open(out, 'w').write(h)
print('ok', len(re.findall('/preview"', h)), 'image links')
