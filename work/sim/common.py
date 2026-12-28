"""Exact binomial helpers shared by the simulation scripts. Invented numbers only; no model, judge or owner data is read."""
import numpy as np
from scipy import stats

ALPHA = .05                                                       # one-sided throughout


def tail(n, k, p):
    """P(X >= k), X ~ Bin(n, p)"""
    return stats.binom.sf(np.asarray(k) - 1, n, p)


def crit(n, p0=.5, alpha=ALPHA):
    """Smallest k with P(X >= k | p0) <= alpha. n may be an array. n + 1 means: cannot reach significance."""
    n = np.asarray(n)
    k = stats.binom.isf(alpha, n, p0).astype(int) + 1
    k = np.where(stats.binom.sf(k - 1, n, p0) > alpha, k + 1, k)
    return np.where(stats.binom.sf(k - 2, n, p0) <= alpha, k - 1, k)


def need(p, power, p0=.5, alpha=ALPHA, floor=0., top=6000):
    """Smallest n such that power stays >= the target for this n and the next 20 (binomial power is a sawtooth). floor = minimum observed share."""
    n = np.arange(5, top)
    k = np.maximum(crit(n, p0, alpha), np.ceil(floor * n - 1e-9).astype(int))
    ok = tail(n, k, p) >= power
    run = np.convolve(ok, np.ones(21), 'valid') == 21
    return int(n[np.argmax(run)]) if run.any() else None


def clopper(k, n, conf=.95):
    a = (1 - conf) / 2
    return (stats.beta.ppf(a, k, n - k + 1) if k else 0., stats.beta.ppf(1 - a, k + 1, n - k) if k < n else 1.)
