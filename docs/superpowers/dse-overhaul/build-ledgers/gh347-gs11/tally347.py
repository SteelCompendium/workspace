#!/usr/bin/env python3
"""Tabulate the gh347 probe logs. Usage: tally347.py <dir of downloaded artifacts> <jobs.json>"""
import collections, json, os, re, statistics, sys

root, jobs_file = sys.argv[1], sys.argv[2]
jobs = json.load(open(jobs_file))['jobs']
arms = ['new', 'old-L1', 'new-L1', 'old-L0', 'new-L0']
concl = collections.defaultdict(collections.Counter)
for j in jobs:
    arm = j['name'].rsplit('-c', 1)[0]
    concl[arm][j['conclusion'] or j['status']] += 1


def st(v):
    return f'n={len(v)} min={min(v)} median={statistics.median(v)} max={max(v)}' if v else 'n=0'


data = {a: {'cells': 0, 'green': 0, 'red': 0, 'nodone': [], 'fails': [], 'pins': [], 'win': [], 'ok': 0, 'total': 0, 'cpu': collections.Counter(), 'cache': collections.Counter()} for a in arms}
for d in sorted(os.listdir(root)):
    m = re.match(r'log-(.+)-c(\d+)-(\d+)$', d)
    if not m:
        continue
    arm, copy = m.group(1), int(m.group(2))
    text = open(os.path.join(root, d, 'gh347.log'), errors='replace').read()
    a = data[arm]
    a['cells'] += 1
    h = re.search(r'GH347-HOST .*cpu="([^"]*)".*cache-hit=(\w+)', text)
    if h:
        a['cpu'][h.group(1)] += 1
        a['cache'][h.group(2)] += 1
    done = re.search(r'OBSIDIAN-LIFECYCLE done: (\d+)/(\d+) ok, (\d+) failed', text)
    if not done:
        a['nodone'].append(copy)
    else:
        a['green' if int(done.group(3)) == 0 and done.group(1) == done.group(2) else 'red'] += 1
        a['ok'] += int(done.group(1))
        a['total'] += int(done.group(2))
    first = True
    for line in text.split('\n'):
        if ' FAIL: ' in line and line.startswith('OBSIDIAN-LIFECYCLE'):
            a['fails'].append(f'c{copy}: {line}')
        elif line.startswith('GH347-PIN '):
            a['pins'].append(dict(json.loads(line[10:]), copy=copy))
        elif line.startswith('GH347-WIN '):
            for p in json.loads(line[10:])['pins']:
                a['win'].append(dict(p, first=first))
                first = False

for arm in arms:
    a = data[arm]
    print(f'== {arm}: job conclusions {dict(concl[arm])}; logs {a["cells"]}: {a["green"]} green, {a["red"]} red, no done line {a["nodone"]}; scenarios ok {a["ok"]}/{a["total"]}; cache-hit {dict(a["cache"])}; cpu {dict(a["cpu"])}')
    for f in a['fails']:
        print('  FAIL', f)
    if a['pins']:
        miss = [p for p in a['pins'] if p['miss']]
        by_label = collections.Counter((p['label'], p['miss']) for p in miss)
        print(f'  helper pins {len(a["pins"])}, first-look misses {len(miss)} (cells with a miss: {len({p["copy"] for p in miss})}); by (label, kind): {dict(by_label)}; ms until there on a miss: {st([p["ms"] for p in miss])}')
    for k, label in (('view', 'stamped->view'), ('panel', 'stamped->panel')):
        for name, sel in (('all', a['win']), ('first pin of a cell', [w for w in a['win'] if w['first']]), ('later pins', [w for w in a['win'] if not w['first']])):
            print(f'  {label} ms, {name}: {st([w[k] for w in sel if w[k] is not None])}; missing {sum(1 for w in sel if w[k] is None)}')
