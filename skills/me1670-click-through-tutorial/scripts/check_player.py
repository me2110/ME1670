"""Render check. Serve out_dir, open it at laptop and phone widths, step through every step, report page errors,
which steps show the magnifier, and save screenshots of chosen steps.

python3 check_player.py out_dir [step numbers to screenshot, 1-based]   -> /tmp/check_<w>_<n>.png"""
import sys, subprocess, time, os
from playwright.sync_api import sync_playwright
d = sys.argv[1]; shots = [int(x) for x in sys.argv[2:]]
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8799'], cwd=d, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
try:
    with sync_playwright() as p:
        b = p.chromium.launch()
        for w, h in ((1100, 900), (390, 800)):
            pg = b.new_page(viewport={'width': w, 'height': h}); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto('http://localhost:8799/index.html'); pg.wait_for_timeout(300)
            n = pg.evaluate('document.getElementById("num").textContent.split("/")[1]'); n = int(n)
            mag = []
            for i in range(n):
                pg.evaluate(f'jump({i})')
                if pg.evaluate("document.querySelectorAll('.loupe').length"): mag.append(i + 1)
                if i + 1 in shots: pg.wait_for_timeout(250); pg.screenshot(path=f'/tmp/check_{w}_{i + 1}.png')
            pg.evaluate("document.getElementById('vAll').click()"); pg.wait_for_timeout(300)
            print(f'{w}px: {n} steps, errors {errs or "none"}, magnifier on {len(mag)} steps {mag}')
        b.close()
finally:
    srv.terminate()
