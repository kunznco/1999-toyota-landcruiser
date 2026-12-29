"""Writes knowledge/1999-SERVICE.md from src/page/service.json, so the 1999 service plan can be read as text.
run: python3 -X utf8 src/knowledge/service_md.py"""
import json, os

D = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(D + '/../page/service.json', encoding='utf-8'))


def source(s):
    return f'[{s[0]}]({s[1]})' if len(s) > 1 and s[1] else s[0]


def line(it):
    t = ('Inspect: ' if it['kind'] == 'look' else '') + it['t']
    if it.get('from'):
        t += f". First at {it['from']:,} miles"
    more = [it[k] for k in ('spec', 'note') if it.get(k)]
    if it.get('job'):
        more.append(f"Repair in the manual: {it['job']}.")
    return ' '.join([f'- **{t}.**'] + more)


out = ['# Service plan for a 1999', '', S['intro'], '', '> **Warning:** ' + S['warn'], '',
       'This file is made from `src/page/service.json`. Change the data there, then run `python3 -X utf8 src/knowledge/service_md.py`.', '']
for u, U in S['use'].items():
    out += [f"## {U['name']}", '', U['say'], '']
    for e in sorted({it[u] for it in S['items'] if it[u]}):
        out += [f'### Every {e:,} miles or {e // 1250} months', ''] + [line(it) for it in S['items'] if it[u] == e] + ['']
out += ['## Good to know', '', S['months'], '', S['after'], '', S['offroad'], '', S['airbag'], '',
        '## Not settled yet', ''] + ['- ' + t for t in S['open']]
out += ['', '## Where the plan comes from', ''] + ['- ' + source(s) for s in S['sources']] + ['']
open(D + '/../../knowledge/1999-SERVICE.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('items', len(S['items']))
