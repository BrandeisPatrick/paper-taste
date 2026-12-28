"""Bell-curve model: training moves the generator by `shift` along the signal it is given.
A judge right on share p of pairs has correlation r = sin(pi*(p-.5)) with the true goal."""
from math import sin,pi,sqrt
from scipy.stats import norm,binom
def gate2(q):   # 52/80 pass, <=41 stop, else 91/160
    from functools import reduce
    f=binom.sf(51,80,q); return f+sum(binom.pmf(k,80,q)*binom.sf(90-k,80,q) for k in range(42,52))
print('judge right | win rate on its own signal | true win rate | first gate 2 comparison passes')
for p in (.6,.62,.65,.7):
    r=sin(pi*(p-.5))
    for own in (.65,.70,.75,.80):
        sh=norm.ppf(own)*sqrt(2); t=norm.cdf(r*sh/sqrt(2)); print(p,own,round(t,3),round(gate2(t),2))
print('true rate 60% on a goal with equally noisy labels -> gate 2 comparison passes',round(gate2(.6),2))
print('bar 180 of 300 on the true measure: passes at',[(q,round(binom.sf(179,300,q),2)) for q in (.5,.55,.58,.6,.62,.65)])
print('48 of 80:',[(q,round(binom.sf(47,80,q),3)) for q in (.5,.55,.6,.62,.65)],'41 of 80:',[(q,round(binom.sf(40,80,q),3)) for q in (.5,.55,.6,.62,.65)])
