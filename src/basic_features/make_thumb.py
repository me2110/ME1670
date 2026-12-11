"""Landing page thumbnail for the Seven Basic Features explainer: the finished isometric of the extrude, revolve,
shell and sweep examples, 2 x 2 on white, 720 x 450 (thumbs/basic-features.png in the Pages repo).

Needs Playwright with Chromium and the explainer served locally with three.js reachable
(swap the jsdelivr import map for a local node_modules/three if the CDN is blocked).
Usage: python3 make_thumb.py <url of the served index.html> <out png>"""
import asyncio, sys
from playwright.async_api import async_playwright
from PIL import Image, ImageChops
URL, OUT = sys.argv[1:3]
FEATS = ['extrude', 'revolve', 'shell', 'sweep']

async def grab():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'])
        pg = await b.new_page(viewport={'width': 1500, 'height': 1100}, device_scale_factor=2)
        for f in FEATS:
            await pg.goto(f'{URL}#{f}'); await pg.wait_for_timeout(1200)
            await pg.evaluate("document.getElementById('auto').checked&&document.getElementById('auto').click()")
            await pg.evaluate("const b=document.querySelectorAll('#prog button');b[b.length-1].click()")  # orthographic views
            await pg.wait_for_timeout(3500)
            await pg.locator('.draw').screenshot(path=f'/tmp/bf_{f}.png')
        await b.close()
asyncio.run(grab())
tiles = []
for f in FEATS:
    im = Image.open(f'/tmp/bf_{f}.png').convert('RGB'); W, H = im.size
    cell = im.crop((W // 2 + 2, 60, W, H // 2 - 2))   # the isometric cell, below its label
    bb = ImageChops.difference(cell, Image.new('RGB', cell.size, 'white')).point(lambda v: 255 if v > 12 else 0).getbbox()
    tiles.append(cell.crop(bb))
out = Image.new('RGB', (720, 450), 'white'); cw, ch = 360, 225
for i, t in enumerate(tiles):
    s = min((cw - 24) / t.width, (ch - 20) / t.height); t = t.resize((int(t.width * s), int(t.height * s)), Image.LANCZOS)
    out.paste(t, ((i % 2) * cw + (cw - t.width) // 2, (i // 2) * ch + (ch - t.height) // 2))
out.save(OUT); print('thumb', OUT, out.size)
