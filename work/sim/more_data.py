"""SIMULATION with INVENTED effect sizes: how much do more learning picks help at gate 1?   python more_data.py [runs]
Same world and same learner as kinds.py: three kinds of asset, the judge starts from zero, a four-way screen counts as 3 pairs.
350 pairs is the plan (140 pairs and 70 four-way screens); each further 70 four-way screens add 210.
R2 = how much of the liking the judge's features can carry (0.24 in kinds.py). s = share of taste common to all kinds.
'start from others' = the judge starts from other people's picks that carry 45% of the common taste (an upper bound: their direction is known without error).
Gate 1 = at least 120 of 200 right, more than 50 of the first 100, and ahead of a rival that is right on 55% (one-sided exact 5%), as in gate1_simple.py."""
import sys
from multiprocessing import Pool
import kinds  # first: it limits the maths library to one thread per process
import numpy as np
from scipy.stats import binom

def job(a):
    seed, s, N, r2, rho = a
    kinds.R2, kinds.RHO = r2, rho
    return kinds.one((seed, 3, s, N))[0]

def gate(p, rng, tests=200, base=.55, rho=.3, n=400):
    """chance to pass for one judge with true accuracy p; tests = number of test pairs, the bar stays at 60%"""
    c = rho * np.sqrt(p * (1 - p) * base * (1 - base)); both = min(p * base + c, p, base)
    P = [p - both, base - both, both, 1 - p - base + both]
    a, b = rng.multinomial(tests // 2, P, n), rng.multinomial(tests // 2, P, n); t = a + b
    first, right, differ = a[:, 0] + a[:, 2], t[:, 0] + t[:, 2], t[:, 0] + t[:, 1]
    return np.mean((first > tests // 4) & (right >= tests * 3 // 5) & (binom.sf(t[:, 0] - 1, differ, .5) <= .05))

if __name__ == '__main__':
    R = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    rng = np.random.default_rng(77)
    print('R2 | s | learning pairs | start | judge right % | at least 120 of 200 % | gate 1 passed % | the same with 400 test pairs %')
    with Pool(4) as pool:
        for r2 in (.24, .15):
            for s in (.9, .7, .5):
                for N, rho in ((350, 0), (560, 0), (770, 0), (1190, 0), (350, .45)):
                    p = np.array(pool.map(job, [(5000 + i, s, N, r2, rho) for i in range(R)]))
                    print(f"{r2} | {s} | {N} | {'from others' if rho else 'from zero'} | {100 * p.mean():.1f} | {100 * np.mean(binom.sf(119, 200, p)):.0f} | {100 * np.mean([gate(x, rng) for x in p]):.0f} | {100 * np.mean([gate(x, rng, 400) for x in p]):.0f}", flush=True)
