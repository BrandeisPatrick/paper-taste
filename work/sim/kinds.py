"""SIMULATION with INVENTED effect sizes: does mixing several kinds of 3D asset make one person's taste harder to learn?   python kinds.py [runs]
Taste for kind k is sqrt(s) * common + sqrt(1 - s) * own-to-kind, in d picture features. s = 1: one taste for everything; s = 0: a new taste per kind.
The person answers N pairs, spread evenly over K kinds (a four-way screen counts as 3 pairs). u = sqrt(R2) * features + rest; a tap follows sigmoid(k u / sqrt 2).
Learner: Bayesian logistic regression that knows the structure (common part plus a part per kind). It starts from the crowd, which carries rho of the common taste.
Accuracy = agreement with one fresh tap, averaged over kinds. Only the differences between rows mean something."""
import os
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ[v] = '1'
import sys
from multiprocessing import Pool
import numpy as np
from scipy.special import expit
from scipy.stats import binom

D, R2, KT, RHO = 40, .24, 3., float(sys.argv[2]) if len(sys.argv) > 2 else .45  # second argument 0: the judge starts from zero
def one(a):
    seed, K, s, N = a; rng = np.random.default_rng(seed)
    v = 1 / np.arange(1, D + 1); v /= v.sum()
    unit = lambda x: x / np.linalg.norm(x)
    pop = unit(rng.normal(size=D) * np.sqrt(v)); common = unit(RHO * pop + np.sqrt(1 - RHO ** 2) * unit(rng.normal(size=D) * np.sqrt(v)))
    T = np.array([unit(np.sqrt(s) * common + np.sqrt(1 - s) * unit(rng.normal(size=D) * np.sqrt(v))) for _ in range(K)])
    def pairs(n):
        kind = np.arange(n) % K; Z = rng.normal(size=(n, D))
        u = np.sqrt(R2) * (Z * T[kind]).sum(1) + np.sqrt(1 - R2) * rng.normal(size=n); return kind, Z, u
    kind, Z, u = pairs(N); y = (rng.random(N) < expit(KT * u)).astype(float)
    X = np.zeros((N, D * (K + 1))); X[:, :D] = Z
    for i, kk in enumerate(kind): X[i, D * (kk + 1):D * (kk + 2)] = Z[i]
    c = KT * np.sqrt(R2) * .8
    prior = np.concatenate([np.full(D, 1.) * v * s * (1 - RHO ** 2)] + [v * max(1 - s, 1e-3)] * K) * c * c + 1e-6
    m = np.zeros(D * (K + 1)); m[:D] = c * np.sqrt(s) * RHO * pop; t = m.copy()
    for _ in range(15):
        p = expit(X @ t); H = (X * (p * (1 - p))[:, None]).T @ X + np.diag(1 / prior); st = np.linalg.solve(H, X.T @ (y - p) - (t - m) / prior); t += st
        if np.abs(st).max() < 1e-4: break
    kind, Z, u = pairs(4000); y = rng.random(4000) < expit(KT * u); score = (Z * (t[:D] + t[D:].reshape(K, D)[kind])).sum(1)
    crowd = (Z * pop).sum(1); return (np.mean((score > 0) == y), np.mean((crowd > 0) == y))

if __name__ == '__main__':
    R = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    print('share s of taste common to all kinds | kinds | learning pairs | judge right | crowd right | at least 120 of 200')
    jobs = [(s, K, N) for N in (350, 600) for s in (.9, .7, .5) for K in (1, 3, 5) if not (N == 600 and K == 1)]
    with Pool(4) as pool:
        for s, K, N in jobs:
            r = np.array(pool.map(one, [(1000 + i, K, s if K > 1 else 1., N) for i in range(R)])); a, b = r.mean(0)
            print(f'{s if K > 1 else 1.} | {K} | {N} | {a:.3f} | {b:.3f} | {np.mean(binom.sf(119, 200, r[:, 0])):.2f}')
