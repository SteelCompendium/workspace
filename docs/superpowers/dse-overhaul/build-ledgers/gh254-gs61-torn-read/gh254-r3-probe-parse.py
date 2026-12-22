#!/usr/bin/env python3
"""usage: gh254-r3-probe-parse.py <dir with jobs.json and <jobid>.log files> <out.tsv>
jobs.json = the .jobs array of `gh api .../actions/runs/<id>/jobs` (all pages). One TSV row per part-4 copy x recorded G-S61 cell; summary on stdout."""
import json, re, statistics, sys
from datetime import datetime

d, out = sys.argv[1], sys.argv[2]
jobs = json.load(open(d + '/jobs.json'))
TS = re.compile(r'^\ufeff?\d{4}-\d\d-\d\dT[\d:.]+Z ', re.M)
CELL = re.compile(
    r'(\([a-j]\d?\)[^:]*?): wrong-card frames: pending-on-another-block (\d+), stale (\d+) \(counted (\d+), longest counted run (\d+)\) of (\d+) '
    r'\[catching up: longest (\d+) frame\(s\) / (\d+) ms.*?stale cards: catching up (\d+), on a torn disk read (\d+), document had the disk value (\d+), neither (\d+); '
    r'disk reads: torn in (\d+) frame\(s\) \((\d+) explained by a write in flight; longest run of the others (\d+); longest run of torn frames of any kind, what the old rule judged: (\d+)\), '
    r'failed in (\d+); writes of the note seen (\d+) \(longest (\d+) ms\), missed (\d+)')
NAMES = ['pending', 'stale', 'counted', 'countedRun', 'frames', 'cuFrames', 'cuMs', 'kCu', 'kU', 'kDd', 'kX', 'T', 'E', 'U', 'A', 'F', 'W', 'M', 'missed']


def secs(j):
    f = '%Y-%m-%dT%H:%M:%SZ'
    return (datetime.strptime(j['completed_at'], f) - datetime.strptime(j['started_at'], f)).total_seconds()


rows, copies, controls = [], {}, []
for j in jobs:
    m = re.match(r'lifecycle-part \(4, (\d+)\)', j['name'])
    w = re.match(r'w-control \((old|new), (\d)\)', j['name'])
    if not (m or w) or j['status'] != 'completed':
        continue
    t = TS.sub('', re.sub(r'\x1b\[[0-9;?]*[A-Za-z]', '', open('%s/%d.log' % (d, j['id']), errors='replace').read()))
    if w:
        a = re.findall(r'^(ASSERT ok.*|AssertionError.*)$', t, re.M)
        controls.append((w.group(1), int(w.group(2)), j['conclusion'], a[-1][:200] if a else '(no assert line)', j['id']))
        continue
    n = int(m.group(1))
    lines = {sid: (st, rest) for sid, st, rest in re.findall(r'^OBSIDIAN-LIFECYCLE (G-S\d+[a-z]?) (ok|FAIL)([^\n]*)', t, re.M)}
    done = re.search(r'^OBSIDIAN-LIFECYCLE done: ([^\n]*)', t, re.M)
    c = copies[n] = {'conclusion': j['conclusion'], 'id': j['id'], 'min': secs(j) / 60, 'done': done.group(1) if done else '(none)',
                     'status': {k: v[0] for k, v in lines.items()}, 'fails': {k: v[1] for k, v in lines.items() if v[0] == 'FAIL'}, 'cells': []}
    seen = set()
    for mm in CELL.finditer(lines.get('G-S61', ('', ''))[1]):
        g = mm.groups()
        label = re.sub(r'^.*(?=\([a-j]\d?\))', '', g[0])
        if label in seen:
            continue
        seen.add(label)
        v = dict(zip(NAMES, map(int, g[1:])))
        v.update(copy=n, cell=label.split(' ')[0].strip('()'), verdict=lines['G-S61'][0])
        c['cells'].append(v)
        rows.append(v)

cols = ['copy', 'cell', 'verdict'] + NAMES
with open(out, 'w') as f:
    f.write('\t'.join(cols) + '\n')
    for r in sorted(rows, key=lambda r: (r['copy'], r['cell'])):
        f.write('\t'.join(str(r[k]) for k in cols) + '\n')

done = sorted(copies)
green = [n for n in done if copies[n]['conclusion'] == 'success']
print('copies parsed', len(done), 'green', len(green), 'red', len(done) - len(green))
for n in done:
    c = copies[n]
    if c['conclusion'] != 'success':
        print(' RED copy', n, c['id'], c['conclusion'], c['done'], c['status'])
        for k, v in c['fails'].items():
            print('   ', k, 'FAIL', v)
s61 = [n for n in done if 'G-S61' in copies[n]['status']]
print('G-S61 lines', len(s61), 'ok', sum(copies[n]['status']['G-S61'] == 'ok' for n in s61), 'FAIL', sum(copies[n]['status']['G-S61'] == 'FAIL' for n in s61))
print('cells per copy', sorted({len(copies[n]['cells']) for n in done}), 'cell-runs', len(rows))
old = sorted({r['copy'] for r in rows if r['A'] >= 3})
print('old-rule reds (copies with a cell where A >= 3):', len(old), old)
for r in rows:
    if r['A'] >= 3:
        print('  copy %d cell %s T=%d E=%d U=%d A=%d M=%d frames=%d cu=%d/%dms counted=%d copy=%s' % (r['copy'], r['cell'], r['T'], r['E'], r['U'], r['A'], r['M'], r['frames'], r['cuFrames'], r['cuMs'], r['counted'], copies[r['copy']]['conclusion']))
torn = [r for r in rows if r['T'] > 0]
print('cell-runs with a torn frame', len(torn), 'all explained (E=T)', sum(r['E'] == r['T'] for r in torn), 'with U>0', sum(r['U'] > 0 for r in torn))
print('  torn frames total', sum(r['T'] for r in rows), 'explained', sum(r['E'] for r in rows), 'max U', max([r['U'] for r in rows] or [0]))
print('A histogram (torn cell-runs):', {a: sum(r['A'] == a for r in torn) for a in sorted({r['A'] for r in torn})})
if rows:
    M = sorted(r['M'] for r in rows)
    print('M ms: median', statistics.median(M), 'p90', M[int(0.9 * (len(M) - 1))], 'max', M[-1])
    print('max catch-up ms', max(r['cuMs'] for r in rows), 'max counted', max(r['counted'] for r in rows), 'max pending', max(r['pending'] for r in rows))
    print('missed>0', sum(r['missed'] > 0 for r in rows), 'failed-in>0', sum(r['F'] > 0 for r in rows), 'writes seen', sorted({r['W'] for r in rows}))
for text in ('saw no write', 'missed a write', 'still in flight', 'write wrapper failed', 'torn in'):
    hit = [n for n in done if any(text in v.split(' -- outcomes:')[0] for v in copies[n]['fails'].values())]
    if hit:
        print('FAIL text', repr(text), 'in copies', hit)
if done:
    print('job minutes: median %.1f max %.1f' % (statistics.median(copies[n]['min'] for n in done), max(copies[n]['min'] for n in done)))
for c in sorted(controls):
    print('control', c)
