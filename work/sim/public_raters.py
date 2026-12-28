"""COUNTS from public data, then a power calculation with INVENTED spread between raters.   python -I public_raters.py results.parquet
File: huggingface.co/datasets/data-is-better-together/open-image-preferences-v1-results (Apache 2.0). Clear picks only (no "both good", "both bad")."""
import sys
import pandas as pd, numpy as np
from scipy.stats import t as T
d=pd.read_parquet(sys.argv[1]); d.columns=[c.replace('.','_') for c in d.columns]
v=[]
for i,(a,u,s,m) in enumerate(zip(d.preference_responses,d.preference_responses_users,d.preference_responses_status,d.model_1)):
    if a is None: continue
    for x,y,z in zip(a,u,s):
        if x in('image_1','image_2') and z=='submitted': v.append((i,y,(x=='image_1')==(m=='dev')))
v=pd.DataFrame(v,columns=['pair','user','flux']); c=v.groupby('user').flux.agg(['size','mean'])
for k in (200,150): 
    b=c[c['size']>=k]; fav=np.maximum(b['mean'],1-b['mean']); print(k,len(b),'share for FLUX',b['mean'].round(2).tolist(),'favourite-tool rule right',round(fav.mean(),3))
rs=np.random.default_rng(0); r=[]
for u in c[c['size']>=200].index:
    f=v[v.user==u].flux.values
    for _ in range(300): q=rs.permutation(f); r.append((q[100:]==(q[:100].mean()>=.5)).mean())
print('favourite tool learned from 100 picks, right on the other picks:',round(float(np.mean(r)),3))
print('people',len(c),'clear picks',len(v),'share of the 17',round(c[c['size']>=200]['size'].sum()/len(v),2),'people with 100 to 199',int(((c['size']>=100)&(c['size']<200)).sum()),'with 500 or more',int((c['size']>=500).sum()))
print('all votes FLUX share',v.flux.mean().round(3))
rng=np.random.default_rng(1)
def power(R,n,gap,sd,S=3000):
    h=0
    for _ in range(S):
        g=gap+sd*rng.normal(size=R); x=np.array([rng.multinomial(n,[(.35+a)/2,(.35-a)/2,.65]) for a in np.clip(g,-.34,.34)]); e=(x[:,0]-x[:,1])/n
        h+=e.mean()/(e.std(ddof=1)/np.sqrt(R))>T.ppf(.975,R-1)
    return h/S
for g in (.03,.04,.05,.07): print('17 raters, 100 test picks each, gap',g,[round(power(17,100,g,s),2) for s in (.03,.06)])
