"""Rebuild one player from site.json: python3 bp.py <out>"""
import json, sys, subprocess, shutil
K = '/home/claude/me1670/skills/me1670-click-through-tutorial/scripts'
site = json.load(open('/home/claude/me1670/src/clickthrough/site.json'))
for e in site['tutorials']:
    if e['out'] == sys.argv[1]:
        st = '/home/claude/me1670/' + e['steps'] if e['steps'].endswith('.py') else e['steps'] + '/steps.json'
        img = ['--img', e.get('img', e['steps'] + '/img')]
        shutil.rmtree('/home/claude/ct/' + e['out'], ignore_errors=True)
        subprocess.run(['python3', K + '/build_player.py', '--steps', st, *img, '--icons', 'icons', '--out', e['out'], '--title', e['title'], '--key', e['key']] + (['--titles', '/home/claude/me1670/src/clickthrough/' + e['titles']] if e.get('titles') else []), cwd='/home/claude/ct', check=True)
        subprocess.run(['python3', K + '/check_player.py', e['out']], cwd='/home/claude/ct', check=True)
