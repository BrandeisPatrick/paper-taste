"""SIMULATION with INVENTED effect sizes: can the planned data show that taste carries over between kinds of asset?   python carry.py [runs]
Same world as kinds.py. For every kind, a judge learns from the other kinds only ("others"), and a second one from equally many picks of all kinds ("mixed").
Both are tested on that kind; kinds are pooled (200 pairs in all). "Seen" = the one-sided exact test at 5% where the two judges disagree."""
import os
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ[v] = '1'
import sys
from multiprocessing import Pool
import numpy as np
from scipy.special import expit
from scipy.stats import binom
D, R2, KT, RHO = 40, .24, 3., .45
def fit(Z, kind, y, K, s, pop, v):
    N = len(y); X = np.zeros((N, D * (K + 1))); X[:, :D] = Z
    for i, k in enumerate(kind): X[i, D * (k + 1):D * (k + 2)] = Z[i]
    c = KT * np.sqrt(R2) * .8; prior = np.concatenate([v * s * (1 - RHO ** 2)] + [v * max(1 - s, 1e-3)] * K) * c * c + 1e-6
    m = np.zeros(D * (K + 1)); m[:D] = c * np.sqrt(s) * RHO * pop; t = m.copy()
    for _ in range(15):
        p = expit(X @ t); H = (X * (p * (1 - p))[:, None]).T @ X + np.diag(1 / prior); st = np.linalg.solve(H, X.T @ (y - p) - (t - m) / prior); t += st
        if np.abs(st).max() < 1e-4: break
    return t[:D] + t[D:].reshape(K, D)
def one(a):
    seed, K, s, N = a; rng = np.random.default_rng(seed); v = 1 / np.arange(1, D + 1); v /= v.sum()
    unit = lambda x: x / np.linalg.norm(x); w = lambda: rng.normal(size=D) * np.sqrt(v)
    pop = unit(w()); common = unit(RHO * pop + np.sqrt(1 - RHO ** 2) * unit(w()))
    T = np.array([unit(np.sqrt(s) * common + np.sqrt(1 - s) * unit(w())) for _ in range(K)])
    def pairs(kind):
        Z = rng.normal(size=(len(kind), D)); u = np.sqrt(R2) * (Z * T[kind]).sum(1) + np.sqrt(1 - R2) * rng.normal(size=len(kind))
        return Z, (rng.random(len(kind)) < expit(KT * u)).astype(float)
    kind = np.arange(N) % K; Z, y = pairs(kind); tk = np.arange(200) % K; TZ, ty = pairs(tk); O, M, C = (np.zeros(200, bool) for _ in range(3))
    for k in range(K):
        o = kind != k; mix = rng.permutation(N)[:o.sum()]; te = tk == k
        O[te] = ((TZ[te] @ fit(Z[o], kind[o], y[o], K, s, pop, v)[k]) > 0) == ty[te]
        M[te] = ((TZ[te] @ fit(Z[mix], kind[mix], y[mix], K, s, pop, v)[k]) > 0) == ty[te]; C[te] = ((TZ[te] @ pop) > 0) == ty[te]
    seen = lambda a, b: binom.sf((a & ~b).sum() - 1, (a ^ b).sum(), .5) < .05
    return O.mean(), M.mean(), C.mean(), seen(O, C), seen(M, O)
if __name__ == '__main__':
    R = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    print('share of taste common to all kinds | kinds | others only | mixed | crowd | others beat crowd, seen | mixed beats others, seen')
    with Pool(4) as pool:
        for s in (.9, .5, .1):
            for K in (3, 5): r = np.array(pool.map(one, [(i, K, s, 350) for i in range(R)]), float).mean(0); print(s, '|', K, '|', ' | '.join(f'{x:.3f}' for x in r[:3]), '|', ' | '.join(f'{x:.2f}' for x in r[3:]))
