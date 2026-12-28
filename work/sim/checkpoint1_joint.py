"""SIMULATION, invented effects. Checkpoint 1, part B: how often does the judge with own picks (3) beat
the crowd judge (1), crowd plus favourite tool (2) and crowd plus tool plus another person's picks (4), all at once?
17 people, 100 test picks each, one-sided t-tests at 5%, people are the unit.
Each judge is right on a pick by a shared part plus its own part, so that two judges disagree on about 24% of picks (first line of the output)."""
import numpy as np
from scipy.stats import t as T, norm
rng = np.random.default_rng(3); R, N, S = 17, 100, 4000; crit = T.ppf(.95, R - 1)
def run(g1, g2, g4, sd, rho=.72, base=.60):
    """g1, g2, g4: true points by which judge 3 beats judge 1, 2 and 4. sd: spread of the gain between people."""
    p3 = base + sd * rng.normal(size=(S, R)); ps = [p3, base - g1 + 0 * p3, base - g2 + 0 * p3, base - g4 + 0 * p3]
    c = rng.normal(size=(S, R, N)); x = [((np.sqrt(rho) * c + np.sqrt(1 - rho) * rng.normal(size=c.shape)) < norm.ppf(p)[..., None]).mean(-1) for p in ps]
    w = []
    for k in (1, 2, 3):
        d = x[0] - x[k]; w.append(d.mean(1) / (d.std(1, ddof=1) / np.sqrt(R)) > crit)
    return w[0].mean(), (w[0] & w[1]).mean(), (w[0] & w[1] & w[2]).mean()
c = rng.normal(size=400000); a, b = [(np.sqrt(.72) * c + np.sqrt(.28) * rng.normal(size=c.size)) < norm.ppf(.6) for _ in range(2)]
print('two judges disagree about being right on', round((a != b).mean(), 2))
print('true gain over crowd | over crowd+tool | over other person | spread | beats 1 | beats 1 and 2 | beats 1, 2 and 4')
# own taste only: over 1 = taste + tool, over 2 and 4 = taste.   general quality only: over 1 = quality + tool, over 2 = quality, over 4 = 0
for g in [(.03, .015, .015), (.05, .03, .03), (.07, .05, .05), (.035, .02, 0), (.045, .03, 0), (.015, 0, 0), (0, 0, 0)]:
    for sd in (.02, .05): print(*g, sd, *[round(float(z), 2) for z in run(*g, sd)], sep=' | ')
