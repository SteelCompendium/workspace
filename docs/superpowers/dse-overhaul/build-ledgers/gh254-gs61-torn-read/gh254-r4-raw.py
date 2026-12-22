import json,re,sys,collections
d=sys.argv[1]; jobs=json.load(open(d+'/jobs.json'))
print('jobs',len(jobs),collections.Counter((re.sub(r'\d+\)$','N)',j['name']),j['conclusion']) for j in jobs)); print('attempts',{j.get('run_attempt') for j in jobs},'shas',{j.get('head_sha') for j in jobs},'run',{j.get('run_id') for j in jobs})
green=0;red8={};tot=collections.Counter();W=collections.defaultdict(collections.Counter);shas=collections.Counter()
for j in jobs:
  m=re.match(r'lifecycle-part \(4, (\d+)\)',j['name'])
  if not m: continue
  t=open(f"{d}/{j['id']}.log",errors='replace').read(); t=re.sub(r'\x1b\[[0-9;?]*[A-Za-z]','',t)
  shas.update(set(re.findall(r'\b9812cebf[0-9a-f]*|\b4ecad2ad[0-9a-f]*',t)))
  dn=re.findall(r'OBSIDIAN-LIFECYCLE done: [^\n]*',t); tot[dn[-1] if dn else 'none']+=1
  ln=[l for l in t.splitlines() if 'OBSIDIAN-LIFECYCLE G-S61' in l]
  assert len(ln)==1,(j['name'],len(ln)); l=ln[0]; ok='G-S61 ok' in l; green+=ok
  for c in re.split(r'; (?=\([a-j]\d?\))',l):
    q=re.search(r'\(([a-j]\d?)\)[^:]*: wrong-card frames: pending-on-another-block (\d+), stale (\d+) \(counted (\d+)',c)
    if not q: continue
    g=lambda p:int(re.search(p,c).group(1))
    T=g(r'torn in (\d+)');E=g(r'\((\d+) explained');U=g(r'others (\d+)');A=g(r'old rule judged: (\d+)');w=g(r'note seen (\d+)');M=g(r'\(longest (\d+) ms\)')
    cu=g(r'catching up: longest (\d+)');cums=g(r'catching up: longest \d+ frame\(s\) / (\d+)');miss=g(r'missed (\d+)');fail=g(r'failed in (\d+)');behind=g(r'behind the disk up to (\d+)')
    tot['cells']+=1;tot['T']+=T;tot['E']+=E;tot['U']+=U;tot['miss']+=miss;tot['readfail']+=fail;tot['counted']+=int(q[4]);tot['pend']+=int(q[2]);W[q[1]][w]+=1
    if T: print(m[1].rjust(3),q[1].ljust(3),'ok' if ok else 'FAIL',f'T={T} E={E} U={U} A={A} W={w} M={M}ms A*16.7={A*16.7:.0f} cu={cu}/{cums}ms behind={behind}',('OLD-RED' if A>=3 else ''))
    if A>=3: red8.setdefault(int(m[1]),[]).append(q[1])
print('green',green,'oldred',len(red8),red8);print(dict(tot));print({k:dict(v) for k,v in W.items()});print(shas)
for j in jobs:
  if j['name'].startswith('w-control'):
    t=re.sub(r'\x1b\[[0-9;?]*[A-Za-z]','',open(f"{d}/{j['id']}.log",errors='replace').read())
    l=[x for x in t.splitlines() if 'LIFECYCLE G-S61' in x]
    v=l[0]; body=v.split('-- outcomes:')[0] if 'FAIL' in v[:80] else ''
    print(j['name'],j['conclusion'],len(l),'ok' if 'G-S61 ok' in v else 'FAIL','torn-run msgs',len(re.findall('torn in \d+ frames in a row',body)),'other problems',len([p for p in body.split(' | (') if 'frames in a row' not in p and p.strip()]))
    if 'ok' in v[:80]: print('   ',re.findall(r'torn in (\d+) frame\(s\) \((\d+) expl.*?others (\d+).*?judged: (\d+)',v), 'cu', re.findall(r'catching up: longest (\d+)',v))
