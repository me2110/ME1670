"""Move built players onto the current player template without rebuilding from plates.

python3 retemplate.py <player dir or index.html> [...]

Each built index.html carries its own data: title, search description, figures (FIG), steps (S0) and storage key.
This reads them back and writes them into assets/player_template.html, so a template fix reaches every published
player even when the raw plates are not at hand. img/ is untouched. A full rebuild with build_player.py gives the
same page. Fails if a player's data cannot be found."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
T = open(os.path.join(HERE, '..', 'assets', 'player_template.html')).read()


def grab_json(h, marker):
    i = h.index(marker) + len(marker)
    obj, end = json.JSONDecoder().raw_decode(h, i)
    return obj


for arg in sys.argv[1:]:
    p = arg if arg.endswith('.html') else os.path.join(arg, 'index.html')
    h = open(p, encoding='utf-8').read()
    title = re.search(r'<title>(.*?)</title>', h, re.S).group(1)
    desc = re.search(r'<meta name="claude:search" content="([^"]*)"', h).group(1)
    key = re.search(r"const KEY = '([^']*):' \+ location\.pathname;", h).group(1)
    fig, steps = grab_json(h, 'const FIG = '), grab_json(h, 'const S0 = ')
    out = T.replace('{{TITLE}}', title).replace('{{DESC}}', desc).replace('{{KEY}}', key)
    out = out.replace('/*FIGS*/null', json.dumps(fig, ensure_ascii=False)).replace('/*STEPS*/null', json.dumps(steps, ensure_ascii=False))
    open(p, 'w', encoding='utf-8').write(out)
    print(f'{p}: {len(steps)} sub-steps, {len(fig)} figures, key {key}')
