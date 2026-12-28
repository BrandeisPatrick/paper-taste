"""EXACT/SIMULATED: step 1 with kinds. Which order is safer: check all pairs first, or drop unclear kinds first?   python step1_kinds.py
Per way: a kind with "can't tell" on half or more of its pairs is dropped; a way passes if enough kinds are left and "can't tell" is under 25% on them.
Rates are INVENTED cases. No model and no data."""
import numpy as np
rng = np.random.default_rng(0); R = 200000
def run(rates, n, least):
    p = np.array(rates); n = np.array(n); c = rng.binomial(n, p, (R, len(p)))
    old = c.sum(1) < .25 * n.sum()
    keep = c < .5 * n; left = keep.sum(1); share = (c * keep).sum(1) / np.maximum((n * keep).sum(1), 1)
    new = (left >= least) & (share < .25); return old.mean(), new.mean(), (left < least).mean(), (left < len(p)).mean()
S = {5: ([8] * 5, 3), 3: ([13, 13, 14], 2)}
print("kinds | true 'can't tell' per kind | one way passes: all pairs first | drop first | too few kinds left | at least one kind dropped")
for K, cases in {5: [[.1] * 5, [.15] * 5, [.2] * 5, [.25] * 5, [.3] * 5, [.4] * 5, [.15] * 4 + [.7], [.15] * 3 + [.7] * 2, [.15] * 2 + [.7] * 3],
                 3: [[.1] * 3, [.15] * 3, [.2] * 3, [.25] * 3, [.3] * 3, [.4] * 3, [.15] * 2 + [.7], [.15] + [.7] * 2]}.items():
    for r in cases: print(K, '|', ' '.join(f'{100 * x:.0f}%' for x in r), '|', ' | '.join(f'{x:.2f}' for x in run(r, *S[K])))
