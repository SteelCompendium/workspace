#!/usr/bin/env python3
"""usage: gh254-r1b-sum.py <log> [more logs]  -- one line per recorded cell of a G-S61 outcome line (or FAIL message), plus the verdict."""
import re, sys

for path in sys.argv[1:]:
    t = open(path).read()
    print('==', path.split('/')[-1])
    m = re.search(r'^(uptime before:.*)$', t, re.M)
    print('  ', m.group(1).strip() if m else '')
    v = re.search(r'^OBSIDIAN-LIFECYCLE (G-S61 (?:ok|FAIL)[^\n]{0,60})', t, re.M)
    print('   verdict:', v.group(1) if v else '(none)')
    d = re.search(r'^OBSIDIAN-LIFECYCLE done: ([^\n]*)', t, re.M)
    print('   done:', d.group(1) if d else '(none)')
    # outcome segments: 'LABEL: wrong-card frames: ... of N [ ... ]'
    pat = re.compile(r'(\([a-j]\d?\)[^:]*?): wrong-card frames: pending-on-another-block (\d+), stale (\d+) \(counted (\d+), longest counted run (\d+)\) of (\d+) \[catching up: longest (\d+) frame\(s\) / (\d+) ms.*?stale cards: catching up (\d+), on a torn disk read (\d+), document had the disk value (\d+), neither (\d+); disk reads: torn in (\d+) frame\(s\) \((\d+) explained by a write in flight; longest run of the others (\d+); longest run of torn frames of any kind, what the old rule judged: (\d+)\), failed in (\d+); writes of the note seen (\d+) \(longest (\d+) ms\), missed (\d+)')
    seen = set()
    for mm in pat.finditer(t):
        g = mm.groups()
        key = (g[0], g[5])
        if key in seen:
            continue
        seen.add(key)
        print('   %-62s frames %4s counted %2s(run %s) cu %3s/%3sms torn %3s expl %3s unexplRun %2s anyRun %2s readErr %s writes %s wmax %sms missed %s' % (g[0][:62], g[5], g[3], g[4], g[6], g[7], g[12], g[13], g[14], g[15], g[16], g[17], g[18], g[19]))
    f = re.search(r'^OBSIDIAN-LIFECYCLE G-S61 FAIL: (.*)$', t, re.M)
    if f:
        msg = f.group(1)
        # failing phases: 'LABEL: <message>' pieces separated by ' | '
        head = msg.split(' -- outcomes:')[0]
        parts = re.split(r' \| (?=\([a-j]\d?\))', head)
        for p in parts:
            lab = p.split(':')[0][:70]
            kind = ('torn-run' if "disk read was torn" in p else 'missed-write' if 'missed a write' in p else 'saw-no-write' if 'saw no write' in p else
                    'read-fail' if 'could not read the note' in p else 'cap' if 'did not catch up' in p else 'counted-stale' if 'wrong cards on screen' in p else 'other')
            n = re.search(r'torn in (\d+) frames in a row', p)
            ex = ''
            if kind == 'torn-run' and n: ex = ' N=' + n.group(1)
            if '/write' in p: ex += ' [/write seen in samples]'
            print('   FAIL %-70s %s%s' % (lab, kind, ex))
    pr = re.findall(r'probe\{[^}]*\}', t)
    if pr:
        print('   probe counters (first/last):', pr[0], '...', pr[-1])
