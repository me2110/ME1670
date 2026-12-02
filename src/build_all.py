"""Rebuild the QS Coilover tutorial pages in the feature-box layout from the live Canvas export.
Outputs per page in /home/claude/build/<key>/: images/ (all), body.html (preview, relative), canvas_body.html
(existing files keep Canvas ids, new files stay images/ for the listing swap), new_files.txt."""
import sys, os, re, shutil
sys.path.insert(0, '/home/claude/src')
from sw_tutorial_layout import *

LIVE = '/home/claude/live'; OUT = '/home/claude/build'
MARK = '/home/claude/src/Coilover_Mouse_Markers/markers'
PAGES = {
 'rod':  dict(page='qs-coilover-1-piston-rod', folder='Rod', title='QS Coilover 1: Piston Rod',
              renames={'rod_f3_03_rotate': f'{MARK}/PistonRod/rod_f3_03_rotate.png',
                       'rod_f3_04_second_edge': f'{MARK}/PistonRod/rod_f3_04_second_edge.png',
                       'rod_s06_material_menu': f'{MARK}/PistonRod/rod_s06_material_menu.png'}),
 'nut':  dict(page='qs-coilover-2-preload-nut', folder='Preload Nut', title='QS Coilover 2: Preload Nut',
              phases=[('Body', 'nut_phase_body.png', [1, 2, 3, 4]), ('Slots and Thread', 'nut_phase_slots.png', [5, 6, 7, 8, 9])],
              signs={6: '~', 9: 'o'}),
 'cyl':  dict(page='qs-coilover-3-cylinder-body', folder='Cylinder', title='QS Coilover 3: Cylinder Body',
              phases=[('Body', 'cyl_phase_body.png', [1, 2, 3]), ('Shape the End', 'cyl_phase_end.png', [4, 5]),
                      ('Eye', 'cyl_phase_eye.png', [6, 7, 8, 9]), ('Threaded End', 'cyl_phase_thread_v2.png', [10, 11, 12])],
              renames={'cyl_phase_thread': '/home/claude/cyl/fig/cyl_phase_thread.png'}, signs={5: '~', 12: 'o'}),
 'seat': dict(page='qs-coilover-spring-seat', folder='SpringSeat', title='QS Coilover: Upper Spring Seat'),
 'rodend': dict(page='qs-coilover-rod-end', folder='RodEnd', title='QS Coilover: Rod End'),
}

def build(key):
    c = PAGES[key]; d = f'{OUT}/{key}'; D = f'{d}/images'
    shutil.rmtree(d, ignore_errors=True); os.makedirs(D)
    src = f'{LIVE}/web_resources/QS Coilover/{c["folder"]}'
    for f in os.listdir(src): shutil.copy(f'{src}/{f}', D)
    if key == 'nut':  # the nut page also shows two Rod figures
        for f in ('rod_nav_mouse.png', 'rod_concept_states.png'):
            shutil.copy(f'{LIVE}/web_resources/QS Coilover/Rod/{f}', D)
    before = set(os.listdir(D))
    s = open(f'{LIVE}/wiki_content/{c["page"]}.html').read()
    body = s[s.find('<body>') + 6:s.rfind('</body>')]
    # changed images get a _v2 name and lose their old Canvas link
    for old, path in c.get('renames', {}).items():
        shutil.copy(path, f'{D}/{old}_v2.png')
        body = re.sub(r'<img[^>]*/' + old + r'\.png"[^>]*>',
                      lambda m: re.sub(r'\s*data-api-(endpoint|returntype)="[^"]*"', '', re.sub(r'src="[^"]*"', f'src="images/{old}_v2.png"', m.group(0))), body)
    make_badges(D)
    pics = {}; signs = dict(c.get('signs', {}))
    if key == 'cyl':
        for n in range(1, 13):
            p, sg = picture_from_stage(f'/home/claude/cyl/fig/cyl_stage_{n}.png'); p.save(f'{D}/cyl_pic_{n}.png'); pics[n] = f'cyl_pic_{n}.png'; signs.setdefault(n, sg)
    if key == 'nut':
        rows = slice_phase(f'{D}/nut_phase_body.png') + slice_phase(f'{D}/nut_phase_slots.png')
        for n, r in enumerate(rows[:9], 1):
            W, H = r.size
            pic = trim_pic(r.crop((int(W * 0.245), 0, W, H))); pic.save(f'{D}/nut_pic_{n}.png'); pics[n] = f'nut_pic_{n}.png'
            signs.setdefault(n, sign_of(r.crop((0, 0, int(W * 0.245), H))))
    import zipfile
    zf = zipfile.ZipFile('/mnt/user-data/uploads/QS Coilover/ME1670_Spring2027_build.imscc')
    for p in set(re.findall(r'IMS-CC-FILEBASE\$/([^"]+)"', body)):
        from urllib.parse import unquote
        f = os.path.basename(unquote(p))
        if not os.path.exists(f'{D}/{f}'):
            open(f'{D}/{f}', 'wb').write(zf.read('web_resources/' + unquote(p)))
    new = convert(body, key, D, c.get('phases'), pics, signs)
    assert not re.search('[–—]', new), 'dash'
    open(f'{d}/canvas_body.html', 'w').write(to_canvas(new))
    open(f'{d}/body.html', 'w').write(to_preview(new))
    used = set(re.findall(r'src="images/([^"]+)"', to_canvas(new)))
    open(f'{d}/new_files.txt', 'w').write('\n'.join(sorted(used)))
    return c['title'], sorted(used)

if __name__ == '__main__':
    for k in (sys.argv[1:] or PAGES):
        t, u = build(k); print(k, t, 'new files:', len(u))
