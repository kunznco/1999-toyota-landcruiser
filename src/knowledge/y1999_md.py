"""Writes knowledge/1999-DIFFERENCES.md from src/page/y1999.json, so the 1999 notes have one home.
run: python3 -X utf8 src/knowledge/y1999_md.py"""
import csv, json, os

D = os.path.dirname(os.path.abspath(__file__))
Y = json.load(open(D + '/../page/y1999.json', encoding='utf-8'))
NAMES = {'sus': 'Suspension view'}   # a view of the page, with no repairs of its own
for r in csv.DictReader(open(D + '/../../knowledge/procedures.csv', encoding='utf-8-sig')):
    NAMES[r['system_id']] = r['system']
FIT = {'same': 'Same on a 1999', 'check': '2006 data, not checked for 1999', 'differs': 'Differs on a 1999',
       'option': 'Only with the option', 'absent': 'Not on a 1999'}


def source(s):
    return f'[{s[0]}]({s[1]})' if len(s) > 1 and s[1] else s[0]


E = Y['edition']
out = ['# What differs on a 1999', '', E['intro'], '', '> **Warning:** ' + E['warn'], '',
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
out += ['## 1999 trouble codes', '', C['intro'], '']
out += [f"- **{', '.join(g['codes'])}.** {FIT[g['fit']]}. {g['note']} Sources: " + ' · '.join(source(s) for s in g['src']) for g in C['groups']]
out += ['', '| 1999 code | Meaning | Sources |', '|---|---|---|']
out += [f"| {a['c']} | {a['t']} | {' · '.join(source(s) for s in a['src'])} |" for l in C['add'].values() for a in l]
out += ['', C['addnote'], '', '## System by system', '']
order = sorted(NAMES, key=lambda k: Y['systems'].get(k, {}).get('fit') == 'absent')
for k in order:
    S = Y['systems'].get(k, {'fit': 'check'})
    out += [f'### {NAMES[k]}', '', f"**{FIT[S['fit']]}.** {S.get('note') or E['unchecked']}", '']
    if S.get('all'):
        out += [f"Each repair of this system: {FIT[S['all']]}.", '']
    for n, r in (S.get('repairs') or {}).items():
        out.append(f"- **{n}.** {FIT[r['fit']]}. {r.get('note', '')}")
    if S.get('repairs'):
        out.append('')
    if S.get('src'):
        out += ['Sources: ' + ' · '.join(source(s) for s in S['src']), '']
for head, text, absent in (('Left out of the 1999 truck', E['left'], True), ('Drawn as the 1999 part', E['drawn'], False)):
    out += ['## ' + head, '', text, '']
    for g in Y['parts']:
        if (g['fit'] in ('absent', 'option')) != absent:
            continue
        what = ['group ' + n for n in g.get('groups', [])] + g.get('names', [])
        out += [f"- **{FIT[g['fit']]}.** {g['note']} Parts: {', '.join(what)}. Sources: " + ' · '.join(source(s) for s in g['src'])]
    out.append('')
PN = json.load(open(D + '/../page/pn.json', encoding='utf-8'))
out += ['## 1999 part numbers', '', Y['pn']['note'], '', 'Seen on ' + Y['pn']['seen'] + '. Source: ' + ' · '.join(source(s) for s in Y['pn']['src']), '', '| Part | 1999 | 2006 |', '|---|---|---|']
side = lambda e: ', '.join(x for x in (e.get('n'), e.get('L') and 'left ' + e['L'], e.get('R') and 'right ' + e['R']) if x)
for k, e in Y['pn']['list'].items():
    assert k in PN, k
    out.append(f"| {k} | {side(e)} | {side(PN[k]) or 'no number'} |")
out.append('')
out += ['## Not settled yet', ''] + ['- ' + t for t in Y['open']]
out += ['', '## Where the 1999 facts come from', ''] + ['- ' + source(s) for s in Y['sources']] + ['', E['help'], '']
missing = [k for k in Y['systems'] if k not in NAMES]
assert not missing, missing
open(D + '/../../knowledge/1999-DIFFERENCES.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('systems', len(order), 'with a 1999 note', sum(1 for k in order if Y['systems'].get(k, {}).get('fit', 'check') != 'check'))
