"""Simple gate 1: 200 fresh random same-brief pairs, every judge scored on all of them.
Pass = chosen judge right on >=120 of 200 AND ahead of the named baseline on the pairs where they disagree (one-sided exact 5%).
Stop halfway if the judge is right on <=50 of the first 100."""
import numpy as np
from scipy.stats import binom
rng=np.random.default_rng(5)
def run(pj,pb,rho,n=20000,N=200,bar=120,fut=50):
    c=rho*np.sqrt(pj*(1-pj)*pb*(1-pb)); p11=min(pj*pb+c,pj,pb); P=[pj-p11,pb-p11,p11,1-pj-pb+p11]
    a=rng.multinomial(N//2,P,n); b=rng.multinomial(N//2,P,n); s=a+b
    J1=a[:,0]+a[:,2]; J=s[:,0]+s[:,2]; D=s[:,0]+s[:,1]
    sig=binom.sf(s[:,0]-1,D,.5)<=.05
    ok=(J1>fut)&(J>=bar)&sig
    return ok.mean().round(3),((J1>fut)&(J>=bar)).mean().round(3),(J1<=fut).mean().round(2),round(P[0]+P[1],2)
print('judge/base  rho  pass  pass60only  stopped-half  disagree')
for c in [(.5,.5),(.55,.55),(.6,.6),(.57,.5),(.6,.5),(.6,.55),(.62,.5),(.62,.55),(.65,.5),(.65,.55),(.7,.55),(.7,.6)]:
    for rho in (0.,.3): print(c,rho,*run(*c,rho))
# single judge against a coin, Holm-type bar for five judges
for a in (.05,.01):
    k=next(k for k in range(100,201) if binom.sf(k-1,200,.5)<=a); print('bar vs coin at',a,k,[ (p,round(binom.sf(k-1,200,p),2)) for p in (.55,.58,.6,.62,.65,.7)])
# steadiness 40/60 unchanged; interval for accuracy at 200
print('95% half width at 200:',round(1.96*(.6*.4/200)**.5,3))
