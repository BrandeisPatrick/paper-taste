"""EXACT/SIMULATED with INVENTED effect sizes: can each checkpoint tell a working step from a broken one?   python checkpoints.py"""
import numpy as np
from math import sqrt
from scipy.stats import norm, binom, t as T
rng = np.random.default_rng(3)
print('1. Practice on 17 public raters, 100 test picks each. Gain of own judge over crowd (spread between people 3 / 6 points): clear at one-sided 5%')
def clear(gap, sd, R=17, n=100, S=6000):
    h = 0
    for _ in range(S):
        g = np.clip(gap + sd * rng.normal(size=R), -.34, .34); x = np.array([rng.multinomial(n, [(.35 + a) / 2, (.35 - a) / 2, .65]) for a in g]); d = (x[:, 0] - x[:, 1]) / n
        h += d.mean() / (d.std(ddof=1) / sqrt(R)) > T.ppf(.95, R - 1)
    return h / S
for g in (-.03, 0, .02, .03, .05): print(f'  true gain {100 * g:+.0f}: {clear(g, .03):.2f} / {clear(g, .06):.2f}')
print('   Made-up raters, 100 picks, 40 features with a falling spread: judge right on the rule (share), start from zero')
def made_up(noise, n=100, D=40, S=400):
    v = 1 / np.arange(1, D + 1); v /= v.sum(); out = []
    for _ in range(S):
        w = rng.normal(size=D); Z = rng.normal(size=(n, D)) * np.sqrt(v); w /= np.sqrt((w * w * v).sum()); u = Z @ w
        y = np.where(rng.random(n) < noise, rng.random(n) < .5, u > 0).astype(float); b = np.zeros(D)
        for _ in range(12):
            p = 1 / (1 + np.exp(-Z @ b)); H = (Z.T * (p * (1 - p))) @ Z + np.eye(D) * .1; b += np.linalg.solve(H, Z.T @ (y - p) - .1 * b)
        Q = rng.normal(size=(2000, D)) * np.sqrt(v); out.append(np.mean((Q @ b > 0) == (Q @ w > 0)))
    return np.mean(out), np.quantile(out, .05), np.quantile(out, .95)
for z, l in ((0, 'always follows a hidden rule'), (.5, 'follows it, but tosses a coin half of the time'), (1, 'always tosses a coin')): print('  ', l, [round(float(x), 2) for x in made_up(z)])
print('3. Repeat rate r -> best any judge can be right (upper bound):', {r: round(.5 + .5 * sqrt(2 * r - 1), 2) for r in (.6, .667, .7, .75, .8)})
print('6. Picking check, best of 8 against a random draft: true win rate, then chance of >40, >=48, 41-47, <=40 of 80')
for a in (.5, .55, .6, .65, .7):
    r = np.sin(np.pi * (a - .5)); e = rng.normal(size=(200000, 8)); s = r * e + sqrt(1 - r * r) * rng.normal(size=e.shape); q = np.mean(e[np.arange(len(e)), s.argmax(1)] > rng.normal(size=len(e)))
    print(f'  judge right {a:.2f}: wins {q:.3f} |', ' | '.join(f'{x:.2f}' for x in (binom.sf(40, 80, q), binom.sf(47, 80, q), binom.cdf(47, 80, q) - binom.cdf(40, 80, q), binom.cdf(40, 80, q))))
print('7. Trial, 300 briefs: at least 180 right, and more than half in every kind')
for q in (.55, .6, .65):
    for K in (3, 5): x = rng.binomial(300 // K, q, (200000, K)); a = x.sum(1) >= 180; b = (x > 150 / K).all(1); print(f'  true {q} | {K} kinds | 180 alone {a.mean():.2f} | both {np.mean(a & b):.2f}')
