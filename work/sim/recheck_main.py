"""Independent recheck of the numbers quoted in an earlier plan; steadiness and gate 2 are still in use. Pure stdlib + numpy simulation, invented effects."""
from math import comb,sqrt
import numpy as np
sf=lambda k,n,p: sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))
pmf=lambda i,n,p: comb(n,i)*p**i*(1-p)**(n-i)
def two(n1,hi,lo,n2,k2,p):
    s=sf(hi,n1,p)
    for a in range(lo+1,hi): s+=pmf(a,n1,p)*sf(k2-a,n2,p)
    return s
print('gate0 40/60:',{r:round(sf(40,60,r),3) for r in (.5,.6,.65,.7,.75,.8)})
print('gate2 52/80,stop41,91/160:',{p:round(two(80,52,41,80,91,p),3) for p in (.5,.55,.58,.6,.62,.65,.7)})
print('  all three pass:',{p:round(two(80,52,41,80,91,p)**3,2) for p in (.58,.6,.62,.65,.7)})
print('picking check stop at 40 or fewer of 80:',{p:round(1-sf(41,80,p),3) for p in (.5,.55,.59,.62,.65,.68)})
# gate 1: judge J, baseline B, errors correlated via shared latent; weighted accuracy
def gate1(pj,pb,rho=.3,n=40000,seed=7,cap=None):
    g=np.random.default_rng(seed)
    # joint of correctness with correlation rho
    c=rho*sqrt(pj*(1-pj)*pb*(1-pb)); p11=pj*pb+c;p10=pj-p11;p01=pb-p11;p00=1-p11-p10-p01
    d=p10+p01; a=p10/d; b=p11/(p11+p00)
    x1=g.binomial(60,a,n);y1=g.binomial(40,b,n);x2=x1+g.binomial(60,a,n);y2=y1+g.binomial(40,b,n)
    acc1=d*x1/60+(1-d)*y1/40; acc2=d*x2/120+(1-d)*y2/80
    p1=(x1>=41)&(acc1>=.6); stop=(x1<=31); p2=~p1&~stop&(x2>=70)&(acc2>=.6)
    return round(float((p1|p2).mean()),3), round(float((100+100*(~p1&~stop)).mean())), round(d,2)
for c in [(.5,.5),(.55,.5),(.55,.55),(.6,.6),(.57,.5),(.6,.5),(.6,.55),(.62,.5),(.62,.55),(.65,.5),(.65,.55),(.7,.5),(.7,.55)]: print('gate1 judge/base',c,gate1(*c))
# best of N win rate for a judge with pair accuracy A (normal model)
g=np.random.default_rng(1)
from math import pi,sin
for A in (.55,.6,.65):
    r=sin(pi*(A-.5))
    out={}
    for N in (4,8,16):
        z=g.standard_normal((200000,N));e=g.standard_normal((200000,N));s=r*z+sqrt(1-r*r)*e
        t=z[np.arange(200000),s.argmax(1)]; out[N]=round(float((t>g.standard_normal(200000)).mean()),3)
    print('best of N',A,out)
