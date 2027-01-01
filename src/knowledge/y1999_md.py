"""Writes knowledge/1999-FACTS.md from src/page/y1999.json, so the 1999 facts have one home.
run: python3 -X utf8 src/knowledge/y1999_md.py"""
import csv, json, os

D = os.path.dirname(os.path.abspath(__file__))
Y = json.load(open(D + '/../page/y1999.json', encoding='utf-8'))
NAMES = {'sus': 'Suspension view'}   # a view of the page, with no repairs of its own
for r in csv.DictReader(open(D + '/../../knowledge/procedures.csv', encoding='utf-8-sig')):
    NAMES[r['system_id']] = r['system']


def source(s):
    return f'[{s[0]}]({s[1]})' if len(s) > 1 and s[1] else s[0]


def sources(l):
    return ' · '.join(source(s) for s in l)


E = Y['edition']
out = ['# Facts of a 1999 truck', '', E['intro'], '', '> **Warning:** ' + E['warn'], '',
       'This file is made from `src/page/y1999.json`. Change the data there, then run `python3 -X utf8 src/knowledge/y1999_md.py`.', '',
       '## A 1999 at a glance', '', '| Item | 1999 US truck | Note |', '|---|---|---|']
out += [f"| {g['k']} | {g['v']} | {g.get('note', '')} |" for g in Y['glance']]
F = Y['fuses']
out += ['', '## 1999 fuses', '', F['intro'], '']
for b in F['boxes']:
    out += ['### ' + b['n'], '', b['where'], '', '| No. | Fuse | Rating | What it feeds |', '|---|---|---|---|']
    for n in sorted(x for r in b['rows'] for x in r if x > 0):
        f = F['list'][n - 1]
        out.append(f"| {f['n']} | {f['name']} | {f['amps']} A | {f['use'] or F['none']} |")
    out.append('')
out += ['Source: ' + ' · '.join(source(s) for s in F['src']), '', '## 1999 specifications', '', E['specs'], '']
for g in Y['specs']:
    out += ['### ' + g['h'], '', '| Item | 1999 US truck |', '|---|---|'] + [f'| {a} | {b} |' for a, b in g['rows']]
    out += ['', 'Source: ' + ' · '.join(source(s) for s in g['src']), '']
C = Y['codes']
out += ['## 1999 trouble codes', '', C['generic'], '', '| Code | Meaning | Sources |', '|---|---|---|']
out += [f"| {a['c']} | {a['t']} | {sources(a['src'])} |" for l in C['add'].values() for a in l]
out += ['', C['owner'], '']
out += [f"- **{c}.** {n['note']} Sources: {sources(n['src'])}" for c, n in C['notes'].items()]
out += ['', '## System by system', '']
live = [k for k in NAMES if not Y['systems'][k].get('gone')]
for k in live:
    S = Y['systems'][k]
    out += [f'### {NAMES[k]}', '', S['note'], '']
    out += [f'- **{n}.** {t}' for n, t in (S.get('repairs') or {}).items()] + ([''] if S.get('repairs') else [])
    if S.get('hold'):
        out += [E['hold'] + ': ' + '; '.join(S['hold']) + '.', '']
    if S.get('src'):
        out += ['Sources: ' + sources(S['src']), '']
out += ['## Systems that a 1999 does not have', '']
out += [f"- **{NAMES[k]}.** {S['note']} Sources: {sources(S['src'])}" for k, S in Y['systems'].items() if S.get('gone')] + ['']
for head, text, fits in (('Parts of an option', 'The whole truck leaves these parts out. The search finds them.', ['option']),
                         ('Notes on parts of the 3D model', 'The card of each part shows its note.', ['differs']),
                         ('Parts that a 1999 does not have', 'The page never shows these parts of the model file.', ['absent'])):
    out += ['## ' + head, '', text, '']
    for g in Y['parts']:
        if g['fit'] in fits:
            what = ['group ' + n for n in g.get('groups', [])] + g.get('names', [])
            out.append(f"- {g['note']} Parts: {', '.join(what)}." + (f" Sources: {sources(g['src'])}" if g.get('src') else ''))
    out.append('')
out += ['## 1999 part numbers', '', Y['pn']['note'], '', 'Seen on ' + Y['pn']['seen'] + '. Source: ' + sources(Y['pn']['src']), '', '| Part | Number |', '|---|---|']
side = lambda e: ', '.join(x for x in (e.get('n'), e.get('L') and 'left ' + e['L'], e.get('R') and 'right ' + e['R']) if x)
out += [f'| {k} | {side(e)} |' for k, e in Y['pn']['list'].items()]
out += ['', '## Not settled yet', ''] + ['- ' + t for t in Y['open']]
out += ['', '## Where the facts come from', ''] + ['- ' + source(s) for s in Y['sources']] + ['', E['help'], '']
missing = [k for k in Y['systems'] if k not in NAMES] + [k for k in NAMES if k not in Y['systems']]
assert not missing, missing
open(D + '/../../knowledge/1999-FACTS.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('systems', len(live), 'part numbers', len(Y['pn']['list']))
