"""Private re-check of the first blind evaluation, from raw logs to the published counts.
Reads only the private archive and the public pairs.json. No model is run."""
import json,re,glob,sys
A=(sys.argv[1] if len(sys.argv)>1 else '/home/user/private/archive').rstrip('/')+'/'
P=json.load(open(sys.argv[2] if len(sys.argv)>2 else '/home/user/brandeispatrick/manuscripts/taste-judge/data/pairs.json'))
raw=json.load(open(A+'answers/pairs.json'))
# 1 owner picks from the raw export
drafts={}
for r in raw:
    d=r['data']; rid=r['id']; m,rd=rid.rsplit('-',1)
    if rd.startswith('d'): drafts[m]=(d['old'],d['v'],r['updatedAt'],r['version'],rd)
from collections import Counter
print('draft rows',len(drafts),Counter(('none' if v[1]=='none' else 'same' if v[1]=='same' else 'pick') for v in drafts.values()))
bad=0
for p in P:
    o,v,t,ver,rd=drafts[p['monster']]
    got={'a':o[0],'b':o[1]}[v]
    if got!=p['owner']: bad+=1; print('OWNER MISMATCH',p['monster'],o,v,p['owner'])
print('owner picks differing from the raw export:',bad,'of',len(P))
print('tap window', min(drafts[p['monster']][2] for p in P), max(drafts[p['monster']][2] for p in P), 'versions',Counter(drafts[p['monster']][3] for p in P))
side=Counter(drafts[p['monster']][1] for p in P); print('side the owner tapped',side)
# 2 judge answers from the raw helper logs
names=[('nothing',0,'01'),('nothing',1,'02'),('notes',0,'03'),('notes',1,'04'),('examples',0,'05'),('examples',1,'06')]
tot={}
for k,o,n in names:
    f=glob.glob(A+f'helpers/{n}_*.jsonl')[0]
    L=[json.loads(l) for l in open(f)]
    outside=[];ans={}
    folder=re.search(r'Folder: (\S+)',L[0]['text']).group(1)
    for d in L:
        if d['kind']=='action':
            s=json.dumps(d['input']) if not isinstance(d['input'],str) else d['input']
            for path in re.findall(r'/(?:tmp|home|root|mnt)/[^\s"\'\\>]+',s):
                if not path.startswith(folder): outside.append(path)
            for a,b,c in re.findall(r'(?:"""|\\"|\\n|\n)(\d{1,2}) ([LR]) (\d{2,3}) ',s): ans[int(a)]=(b,int(c))
    ok=mis=0; 
    for p in P:
        sh=p['shown'][o]; left=sh['left']; right=[x for x in p['drafts'] if x!=left][0]
        if sh['pair'] not in ans: mis+=1; continue
        pk={'L':left,'R':right}[ans[sh['pair']][0]]
        if pk!=p['judges'][k][o]['pick'] or ans[sh['pair']][1]!=p['judges'][k][o]['confidence']: mis+=1; print('  diff',k,o,p['monster'],ans[sh['pair']],p['judges'][k][o])
        ok+= pk==p['owner']
    tot[k]=tot.get(k,0)+ok
    print(f'{k} order {o+1}: parsed {len(ans)}, right {ok}/31, records that differ from the public file {mis}, paths outside its folder {sorted(set(outside))}, first {L[0]["time"]} last {L[-1]["time"]}')
print(tot)
