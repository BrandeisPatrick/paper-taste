# 06 Statistics: the two gates, and how many taps they need

> Written for the earlier plan with pictures. The method still holds, the designs changed. Of the scripts named in section 8 only `gate2.py` is still here; the others belonged to that plan and were removed on 28 December 2026. Current numbers: `plan/DESIGN.md` and the scripts marked current in `work/sim/README.md`.

27 December 2026. Exact binomial calculations and simulation on this machine's CPU. **Every effect size is invented. No model, judge or owner answer was used.** Facts about the owner are left out here.

## 1. Answer in one page

| Step | Taps | Rule in plain numbers | A useless judge passes | A good one passes |
|---|---|---|---|---|
| **Gate 0**, steadiness: 60 pairs shown again on another day, hidden, sides swapped | 60 repeats | **Go on at 40 or more of 60 the same.** Below that, stop: the taps are too unsteady to teach or test a judge | an owner who repeats 50% / 60%: 1% / 18% | repeats 70% / 75% / 80%: 76% / 95% / 100% |
| **Check before the test**, no taps | 0 | Accuracy on held-out themes inside the training taps under 55%: do not spend test taps | true 50%: 8% go on | true 65%: over 99% go on |
| **Gate 1**, first look: 60 same-theme pairs where judge and baseline disagree, 40 where they agree | 100 | **Pass at 41 of 60 disagreements and accuracy of 60% or more. Stop at 31 of 60 or fewer.** Otherwise a second sitting | | |
| **Gate 1**, second look | +100 | **Pass at 70 of 120 disagreements and accuracy of 60% or more** | coin judge 0.2%; copy of a 60% baseline 3.3% | true 65%: 92% (baseline 50%), 81% (baseline 55%). True 70%: 99% or more |
| **Gate 2**, trained against untrained, one pair per brief | 80, +80 if unclear | **Pass at 52 of 80. Stop at 41 of 80 or fewer. Else pass at 91 of 160** | 4.7% | true win rate 60% / 62% / 65%: 80% / 91% / 98% |
| then trained against the same rules in the prompt | 80, +80 | the same rule, only tested if the first passed | total for any false claim stays at 5% | the same |
| then trained against best-of-N picked by the same judge | 160 | "not worse by more than 10 points": 75 of 160 | 4.6% | truly equal: 81% |

"Accuracy" in gate 1 is weighted back to ordinary pairs: d x (right share among disagreements) + (1 - d) x (right share among agreements), where d is how often judge and baseline disagree on all fresh same-theme pairs. d is counted before the owner taps anything.

**Tap budget**

| Sitting | What | Taps | Minutes (assumed 4 s a pair, 7 s a four-way screen) |
|---|---|---|---|
| 1 | 60 pairs + 50 "pick the coolest of 4" | 110 | 10 |
| 2, at least a day later, better a week | the 60 pairs again (hidden among the rest) + 50 four-way. **Gate 0** | 110 | 10 |
| 3 | 100 four-way. Then train, freeze the judge, choose the test pairs | 100 | 12 |
| 4 | **Gate 1**, first look | 100 | 7 |
| 5, only if unclear | second look | 100 | 7 |
| 6, 7 | **Gate 2** against untrained | 80 to 160 | 5 to 11 |
| 8, 9 | against the prompt | 80 to 160 | 5 to 11 |
| optional | against best-of-N | 160 | 11 |

Answer to question 1: 420 taps, 520 at most. With gate 2 (first two comparisons): 580 to 840 taps, 6 to 9 short sittings, about an hour of tapping. If the owner is unsteady, it ends after 220. The seconds per screen are a guess. Only single ratings were ever timed.

If all goes well (repeat rate 75%, a truly 65% judge, a generator that truly wins 62 to 65%), the whole chain up to gate 2, first comparison, passes in about 70 to 85% of trials. If nothing can be learned, it passes in far under 1%.

## 2. What changes the plan

1. **Same-theme pairs only.** If about a third of the liking belongs to the theme, a judge that knows *only the theme* is right on about 65 to 67% of mixed pairs and passes a plain coin test in 99% of trials. On same-theme pairs it is at 50% by construction. The price is small: the repeat rate falls from about 70 to 66%, or 77 to 73%, because same-theme pictures are closer calls.
2. **The baseline, not the coin, sets the number of taps.** A 65% judge beats a coin in 76 pairs (80% power). Beating a 55% baseline on the same pairs takes 228 to 316. A 60% judge against a 55% baseline needs 885 to 1,248. That comparison is out of reach for one person.
3. **Show mostly pairs where judge and baseline disagree.** Only those carry information in a paired test, and we know them before the owner taps. This cuts 228-316 random pairs to 80-156 taps. A minority of agreement pairs is kept to estimate plain accuracy.
4. **Name one baseline before the test.** Choosing "the best baseline" from the test itself lowers power for a 65% judge at 160 random pairs from 54-72% to 23-56%, because luck picks a strong-looking rival. Rule: the named baseline is whichever of (a) the public-taste scorer and (b) a small model on picture statistics (brightness, colour, size, part count) does better on the training taps. The other is reported. "Always left" and "theme" are 50% by design (balanced sides, same-theme pairs).
5. **"Coolest of 4" beats pairs for learning.** In theory one such tap is worth 1.5 pair picks, not 3, because its three results share one winner. In the simulation 200 of them teach about as much as 400 pairs, or 300 if four pictures make the owner 30% less steady. "Cool / not cool" is worth half a pair.
6. **More taps help slowly.** From 300 to 600 pairs adds about 1 to 2 points. What the picture features can express, and whether public raters' taste carries over, matters more.
7. **The old test was too small to notice a decent judge.** 31 pairs with a bar of 21 notice a truly 65% judge 46% of the time, a 70% judge 69%.

## 3. Gate 1 in detail

**Against a coin** (exact, one-sided 5%). Fresh pairs needed:

| True agreement | 60% | 65% | 70% | 75% |
|---|---|---|---|---|
| 80% power | 169 | 76 | 42 | 28 |
| 90% power | 224 | 102 | 58 | 35 |

**"Significant and at least 60% right", fixed number of pairs**

| Pairs | Pass at | False pass (50%) | True 55% | 60% | 65% | 70% |
|---|---|---|---|---|---|---|
| 80 | 48 | 4.7% | 22% | 55% | 85% | 98% |
| 100 | 60 | 2.8% | 18% | 54% | 87% | 99% |
| 160 | 96 | 0.7% | 12% | 53% | 92% | 100% |
| 200 | 120 | 0.3% | 9% | 53% | 94% | 100% |

A truly 60% judge passes about half the time at any size, because the bar sits at 60%. That is intended.

**Against a baseline on the same pairs** (exact McNemar, that is a sign test on the pairs where the two disagree). The range is for errors that are correlated 0.3 to not at all.

| Judge / baseline | Random pairs, 80% power | 90% power | Only disagreements, 80% | 90% |
|---|---|---|---|---|
| 60 / 50 | 234-326 | 315-443 | 87-169 | 113-224 |
| 65 / 50 | 105-148 | 141-199 | 40-76 | 51-102 |
| 70 / 50 | 60-83 | 80-111 | 23-42 | 28-58 |
| 75 / 50 | 39-53 | 50-70 | 16-28 | 18-35 |
| 60 / 55 | 885-1,248 | 1,210-1,713 | 315-627 | 419-856 |
| 65 / 55 | 228-316 | 307-430 | 80-156 | 109-216 |
| 70 / 55 | 101-142 | 136-191 | 35-69 | 49-96 |
| 75 / 55 | 57-79 | 76-106 | 21-40 | 26-51 |

An observed gap of 5 points or more is met automatically at these sizes. A 60% judge against a 55% baseline can then never exceed 50% power, since its true gap is exactly the bar.

**The recommended two-look rule** (simulated, 20,000 trials per case, judge and baseline errors correlated 0.3)

| Judge / baseline | Passes | Average taps |
|---|---|---|
| 50 / 50 | 0.2% | 135 |
| 55 / 55 | 1.6% | 135 |
| 60 / 60 (judge learned nothing personal) | 3.3% | 135 |
| 55 / 50 | 7.8% | 170 |
| 60 / 50 | 49% | 178 |
| 60 / 55 | 26% | 169 |
| 65 / 50 | 92% | 150 |
| 65 / 55 | 81% | 173 |
| 70 / 50 | 99.8% | 117 |
| 70 / 55 | 99.2% | 138 |

- The disagreement test alone has an exact false-pass rate of 4.0% over both looks, even if the early stop is ignored. The first look spends 0.3% (O'Brien-Fleming type).
- An easier first bar (38 of 60, then 71 of 120) saves about 25 taps for a good judge and has the same power. The strict one is recommended, because an early pass is then hard to doubt.
- Cheaper: 50 + 30 taps a sitting (35 of 50, stop under 27, 59 of 100): 88% / 74% for a 65% judge against a 50% / 55% baseline.
- Fixed 200 random pairs instead: 85% / 70% against a 52% / 55% baseline.
- If d is under 30%, 70 of 120 no longer means a gap of 5 points. Then raise the share needed to 0.5 + 0.025/d, for example 60% at d = 25%.

**Clusters.** Eight pairs per theme and a skill that varies by theme (sd 10 points) lift the false-pass rate of a plain count from 5% to 7%, sixteen to 10%. A picture used in 2 test pairs: 5.7%, in 4: 8.1%, in 8: 12.4%. So: about 40 themes (Mythos has 23 decks, so new ones are needed), 5 test pairs or fewer per theme, no picture in more than 2 test pairs, no test picture ever seen in training. Also report a t test over themes, which stayed at 5% in every case.

**Pictures needed.** 200 test pairs at two uses each: 200 fresh pictures. Training (60 pairs, 200 screens of 4) at about three uses each: about 300. A few hundred new pictures, not a few dozen.

## 4. The owner's steadiness sets the ceiling

Let r be the chance that the same pair gets the same answer twice. For independent answers, the best possible judge agrees with one tap in

**r <= ceiling <= (1 + sqrt(2r - 1)) / 2**

The right end holds if all pairs are equally hard, the left if each pair is either clear or a pure coin flip. (Proof: with p the chance to pick the better side and D = 2p - 1, r = (1 + mean D²)/2 and ceiling = (1 + mean |D|)/2, and mean D² <= mean |D| <= sqrt(mean D²).) With equal noise, a judge right on a share s of the *settled* preferences shows as 0.5 + (s - 0.5) x sqrt(2r - 1).

| Repeat rate | Ceiling | A judge right on 75% of settled preferences shows | Pairs against a coin, 80% / 90% power | s needed to show 65% |
|---|---|---|---|---|
| 60% | 60-72% | 61% | 137 / 184 | 84% |
| 70% | 70-82% | 66% | 69 / 91 | 74% |
| 80% | 80-89% | 69% | 47 / 60 | 69% |
| 90% | 90-95% | 72% | 35 / 47 | 67% |

At a repeat rate of 60% a judge must be right on 84% of the settled preferences to show 65%. That is not realistic, hence the bar at 40 of 60. The old study cannot tell: its few repeats came from different questions.

**Hidden repeats for +-8 points** (95%): 145 at a rate of 60%, 127 at 70%, 97 at 80%, 55 at 90%. For 90% confidence: 102, 89, 68, 39.
- 60 repeats give about +-12 (42 of 60: 57 to 81%). Enough to stop or go, not enough to publish as a number.
- For the paper add 60 more, repeated from gate 1 pairs in later sittings: 120 give +-8 (84 of 120: 61 to 78%).
- Memory inflates repeats. Use a gap of a day or more and swapped sides, and do not use designs from the old study.
- Do **not** ask every test pair twice to "clean" it. For the same taps this multiplies the signal by 1/sqrt(2r): 0.85 at 70%. New pairs are worth more.

## 5. How well could a judge learn? (simulation, invented world)

World: a linear taste vector in d picture features that explain 60% of the settled liking. Public raters know nothing about the average taste of this owner (correlation 0, in line with the open scorers at chance), but differ from each other along 10 directions that also hold 70% of the owner's taste. Mean accuracy on one tap, random pairs, 120 imagined owners:

| Training pairs | 100 | 200 | 300 | 400 | 600 | Best linear judge / ceiling |
|---|---|---|---|---|---|---|
| d = 50, repeat 70%, no public data | 62.4 | 64.7 | 65.6 | 66.3 | 67.1 | 70 / 78 |
| d = 50, repeat 70%, public directions | 65.0 | 66.6 | 67.3 | 67.7 | 68.1 | 70 / 78 |
| d = 300, repeat 70%, no public data | 58.9 | 60.8 | 61.9 | 62.6 | 63.5 | 70 / 78 |
| d = 300, repeat 70%, public directions | 63.7 | 65.4 | 66.1 | 66.6 | 67.0 | 70 / 78 |
| d = 300, repeat 77%, no public data | 61.2 | 63.4 | 64.5 | 65.2 | 66.2 | 73 / 83 |
| d = 300, repeat 77%, public directions | 66.9 | 68.7 | 69.3 | 69.7 | 70.1 | 73 / 83 |
| the same, but the public directions are wrong for monsters | 56.4 | 58.8 | 60.2 | 61.3 | 62.8 | 73 / 83 |
| the same, right directions, features explain only 30% | 59.9 | 61.3 | 61.9 | 62.2 | 62.6 | 66 / 83 |

- **Plausible after 300 pairs: 60 to 69%, and about 55% if the features explain little and the public data misleads.** Reaching 65% needs either about 50 good features or public data that carries over. Neither is known.
- A public prior is worth 2 to 5 points at 300 pairs if right and costs 2 to 5 if wrong. So fit both versions and let the training taps choose.
- Choosing pairs cleverly (largest expected information, batches of 50) adds 0.5 to 1 point. Not worth delaying a sitting, and such pairs must never be used for testing.
- These learners know the true noise level and prior shape. Real ones do worse.

**What one tap teaches**

| Question | Per tap (algebra, pair = 1) | Per picture looked at | Accuracy after 200 taps (d = 100, repeat 77%, no public data) | If 4 pictures make the owner 30% less steady |
|---|---|---|---|---|
| Pair | 1 | 1 | 66.2 | 66.2 |
| Cool / not cool, bar drifts between sittings | 0.5 | 1 | 64.6 | 64.6 |
| Coolest of 4 | **1.5** | 0.75 | **68.1** | **67.2** |
| Coolest and least cool of 4 (2 taps a screen) | 1.42 | **1.42** | 67.6 | 66.7 |

If fresh pictures, not taps, are scarce, ask for the coolest and the least cool. "Coolest of 4" would also test a judge in about a third fewer screens (54 against 85 for a 64% judge), but it needs twice the pictures of a pair and has no simple "65% right" reading. Keep pairs for the test.

## 6. Gate 2 in detail

**One person, one pair per brief** (exact). Pairs needed at 80% (90%) power:

| True win rate | 58% | 60% | 62% | 65% | 70% |
|---|---|---|---|---|---|
| alpha 5%, fixed order | 258 (348) | 169 (224) | 115 (156) | 76 (102) | 42 (58) |
| alpha 1.67%, first step of Holm | 362 (472) | 232 (305) | 165 (208) | 103 (134) | 60 (76) |

**Fixed order beats Holm here.** At true win rates 65 / 60 / 50% and 120 pairs each, fixed order passes comparisons 1 and 2 in 95% and 65% of trials, Holm in 87% and 53%. Both hold any false claim at 5% or less, no correction gives 11 to 14% when nothing works. Fixed order loses only if comparison 1 is the weakest, which is unlikely against an untrained model.

**What gate 1 buys.** If the judge simply picks the best of N drafts and nobody games it, the owner prefers the pick over a random draft this often:

| Judge on pairs | Best of 4 | Best of 8 | Best of 16 |
|---|---|---|---|
| 55% | 55% | 56% | 58% |
| 60% | 59% | 62% | 65% |
| 65% | 63-64% | 68% | 72% |
| 70% | 67% | 73% | 78% |

- That is why 60% is the lowest judge worth training with: below it, best of 16 or fewer gives a win so small that it takes about 275 or more pairs to see.
- Training on the judge can fall short of these numbers through reward gaming, and best-of-N is a hard rival with the same judge. So the third comparison is "not worse by more than 10 points, at the cost of one draft instead of N", not "better".
- Tapping noise shrinks win rates too: at a repeat rate of 70%, better on 80% of briefs shows as 69%, better on all shows as 82%.

**Fewer briefs than pairs.** With 15 briefs of 8 pairs each, a plain count gives 7 to 12% false passes. Use a new brief for every pair, or test by brief.

**Several raters** (same briefs for all, taste spread between raters 0.5 on the logit scale). A pooled count of all taps gives **16 to 21%** false passes, a t test over raters alone 6 to 11%. Errors clustered by rater *and* brief hold 5%:

| Raters x briefs | Taps in all | Power at 58 / 60 / 62 / 65% |
|---|---|---|
| 5 x 40 | 200 | 28 / 39 / 48 / 66% |
| 10 x 30 | 300 | 44 / 62 / 75 / 90% |
| 12 x 40 | 480 | 56 / 73 / 87 / 96% |
| 20 x 20 | 400 | 58 / 75 / 87 / 97% |
| 20 x 40 | 800 | 72 / 88 / 96 / over 99% |

One person supports "this owner prefers it". "People prefer it" needs about 20 raters with 20 briefs each. That is a conference-size question and needs the owner's yes to recruit.

## 7. Limits

- Gate 1 (part C, two-look), learning, question types and several raters are simulations with invented effects. Gate 0, the coin and baseline tables and the one-person gate 2 tables are exact.
- After gate 0, rerun with the measured repeat rate. **The bars must not move after the lock.** Only sample sizes may, and only before the first test tap.
- The judge must be frozen, with its hash logged, before test pairs are chosen. Choosing by disagreement uses no answers, so it leaks nothing.
- Fatigue and drift within a sitting are not modelled, except a drifting bar for "cool / not cool".
- Method names (McNemar, Holm, O'Brien-Fleming type spending, two-way clustering) are standard. No papers were looked up for this file.

## 8. Rerun

Python 3 with numpy 2.5.3 and scipy 1.18.1, four CPU cores, about five minutes in all. In `work/sim/`:

| Command | Seed | What | Saved output |
|---|---|---|---|
| `python check.py` | 1 | exact code against brute force; reproduces 37 of 60 and 58% power from the paused study | `out/check.txt` |
| `python exact.py` | none | sections 1, 3, 4, 6, exact parts | `out/exact.txt` |
| `python learning.py 11 120` | 11 | learning curves | `out/learning.txt` |
| `python formats.py 21 100` | 21 | question types | `out/formats.txt` |
| `python gate1.py 31` | 31 | theme, clusters, which pairs, baselines, best-of-N | `out/gate1.txt` |
| `python gate2.py 41` | 41 | order of comparisons, several raters | `out/gate2.txt` |
| `python final.py 51` | 51 | the recommended rules as used | `out/final.txt` |
