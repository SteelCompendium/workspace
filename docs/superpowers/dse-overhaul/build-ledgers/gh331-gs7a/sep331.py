import json,glob,sys
rows=[];gaps=[]
for run in ['w1-50647047630','w2full']:
  for f in glob.glob(f'{sys.argv[1]}/runs/{run}/**/timeline-*.json',recursive=True):
    r=json.load(open(f));P=r.get('page') or {};fr=sorted(P.get('frames',[]))
    H=r['harness'];c=next((e[0] for e in P.get('ev',[]) if e[1]=='click-query'),None)
    if not fr or c is None: print('nodata',f,r['result']);continue
    rows.append((run[:2],int(r['launch']),r['cell'],round(fr[0]-c),r['result']!='ok'))
    pr=[p for p in P.get('probe',[]) if p[0]>fr[0]]
    if pr: gaps.append((max(p[1] for p in pr),r['cell'],r['launch']))
cold=[r for r in rows if r[1]==1]; warm=[r for r in rows if r[1]>1]
for n in ('w1','w2'): print(n,'cold',sum(r[0]==n for r in cold),'red',sum(r[4] for r in cold if r[0]==n))
print('cold',len(cold),'red',sum(r[4] for r in cold),'warm',len(warm),'red',sum(r[4] for r in warm))
print('first frame minus click: red min',min(r[3] for r in cold if r[4]),'max',max(r[3] for r in cold if r[4]))
print('green max',max(r[3] for r in rows if not r[4]))
print('rAF latency after first frame, probe launches, worst',sorted(gaps,reverse=True)[:6],len(gaps))
