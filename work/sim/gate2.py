"""SIMULATION with INVENTED effect sizes for gate 2.   python gate2.py [seed]
Part A three comparisons for one person: fixed order, Holm, no correction. Part B several raters, who share the same briefs. Part C several pairs per brief."""
import sys

import numpy as np
from scipy import stats
from scipy.optimize import brentq
from scipy.special import expit

from common import crit

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 41; rng = np.random.default_rng(seed); R = 40000; pc = lambda x: f'{100 * x:.1f}'
print(f'seed {seed}\n=== A. ONE PERSON, three comparisons with n pairs each (exact sign tests, family error 5%). chance in % to pass comparison 1 / 2 / 3')
print('   1 = trained against untrained, 2 = trained against the same rules in the prompt, 3 = trained against best-of-N by the same judge')
for p in ((.5, .5, .5), (.65, .5, .5), (.65, .60, .50), (.65, .60, .55), (.70, .62, .55), (.60, .58, .52), (.60, .65, .60)):
    for n in (80, 100, 120, 160, 200):
        pv = np.stack([stats.binom.sf(rng.binomial(n, q, R) - 1, n, .5) for q in p], 1)
        fixed = np.cumprod(pv <= .05, 1); o = np.sort(pv, 1); ok = np.cumprod(o <= .05 / np.array([3, 2, 1]), 1); holm = np.zeros_like(ok); np.put_along_axis(holm, np.argsort(pv, 1, kind='stable'), ok, 1)
        null = np.array(p) <= .5; fw = lambda r: pc((r[:, null] > 0).any(1).mean()) if null.any() else '-'
        print(f'   true {p} n={n}: fixed order {" / ".join(pc(v) for v in fixed.mean(0))} (any false claim {fw(fixed)}); Holm {" / ".join(pc(v) for v in holm.mean(0))} ({fw(holm)}); uncorrected any false claim {fw((pv <= .05) * 1)}')


def trials(p, raters, briefs, sr, sb, T=4000):
    z = rng.normal(size=200000) * np.hypot(sr, sb); mu = 0. if p == .5 else brentq(lambda m: expit(m + z).mean() - p, -4, 4)
    return rng.random((T, raters, briefs)) < expit(mu + rng.normal(0, sr, (T, raters, 1)) + rng.normal(0, sb, (T, 1, briefs)))


def tests(y):
    """one-sided p-values: all answers pooled; t over raters; t over briefs; two-way clustered (raters and briefs) with the smaller degrees of freedom"""
    T, r, b = y.shape; n = r * b; e = y - y.mean((1, 2), keepdims=True); m = y.mean((1, 2)); vr = (e.sum(2) ** 2).sum(1) / n ** 2 * r / (r - 1) if r > 1 else np.zeros(T)
    vb = (e.sum(1) ** 2).sum(1) / n ** 2 * b / (b - 1); v0 = (e ** 2).sum((1, 2)) / n ** 2; two = np.maximum(vr + vb - v0, np.maximum(vr, vb)); f = lambda v, df: stats.t.sf((m - .5) / np.sqrt(v + 1e-12), df)
    return stats.binom.sf(y.sum((1, 2)) - 1, n, .5), f(vr, max(r - 1, 1)), f(vb, b - 1), f(two, max(min(r, b) - 1, 1))


print('=== B. SEVERAL RATERS see the same briefs. spread of taste between raters sd .5, between briefs sd .5 (logit). false pass at 50% | power at 58/60/62/65%')
for sr, sb in ((.5, .5), (.25, .5)):
    for r, b in ((5, 40), (8, 40), (10, 30), (12, 40), (16, 30), (20, 20), (20, 40), (30, 20)):
        res = {p: [float((q <= .05).mean()) for q in tests(trials(p, r, b, sr, sb))] for p in (.5, .58, .6, .62, .65)}
        print(f'   sd raters {sr}: {r} raters x {b} briefs = {r * b} taps: ' + '; '.join(f'{name} {pc(res[.5][i])} | {" ".join(pc(res[p][i]) for p in (.58, .6, .62, .65))}' for i, name in ((0, 'pooled count'), (1, 'by rater'), (3, 'by rater and brief'))), flush=True)
print('=== C. ONE PERSON, 120 pairs, fewer briefs than pairs (briefs differ, sd .5 / 1 on the logit scale). false pass: plain count, by brief; power at 65% by brief')
for m in (1, 2, 4, 8):
    b = 120 // m; row = []
    for sb in (.5, 1.):
        def go(p):
            z = rng.normal(size=200000) * sb; mu = 0. if p == .5 else brentq(lambda t: expit(t + z).mean() - p, -4, 4); x = rng.binomial(m, expit(mu + sb * rng.normal(size=(20000, b)))); d = x / m - .5
            return (x.sum(1) >= crit(120)).mean(), (stats.t.sf(d.mean(1) / (d.std(1, ddof=1) / np.sqrt(b)), b - 1) <= .05).mean()
        a, c = go(.5), go(.65); row.append(f'sd {sb}: {pc(a[0])}, {pc(a[1])}; {pc(c[1])}')
    print(f'   {b} briefs x {m}:', ' | '.join(row))
