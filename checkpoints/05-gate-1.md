# Checkpoint 5. Main result: does the judge predict Pat on new things? (gate 1)

Proposed on 28 December 2026. It counts from the day the goal is locked (`plan/GOAL.md`). State: `HANDOFF.md`.

**Why now.** A judge that cannot predict Pat would teach the generator its own mistakes. So nothing is trained before this.

**Test.** Sittings 5 and 6: 200 fresh pairs from 40 themes and from objects no judge has seen, mixed with the 40 pairs of sitting 3 again. Pat is blind. After 100 test pairs only the first sealed file is opened.

**Prediction.** 1 in 5 that it passes, if we get here.

**Pass rule.** The chosen judge is right on at least 120 of 200, **and** ahead of the named rival where the two disagree (one-sided exact test, 5%). The result counts only when a second script, written by a fresh agent from this page alone, gives the same numbers. Both scripts must first agree on made-up data.

| Result | Then |
|---|---|
| Both hold | Go on, after a new yes from Pat for part 2 |
| 50 or fewer right of the first 100 | Stop. Pat may finish the other 100 for the paper |
| A miss after 200 | Stop: no training. The paper is about the judges |

**How sure is the rule?**

| True accuracy, chosen judge / rival | Passes |
|---|---|
| 50 / 50 | 0.1 to 0.2% |
| 60 / 60 | 4% |
| 60 / 55 | 21 to 23% |
| 60 / 50 | 44 to 47% |
| 65 / 55 | 61 to 73% |
| 65 / 50 | 87 to 92% |
| 70 / 55 | 92 to 98% |

**What may be claimed.** Only one thing is tested on Pat: chosen judge against named rival. All six are scored on the same 200 pairs, about 7 points either way, and described with ranges, not ranked. A 5-point gap between two judges would show in fewer than 1 in 5 studies of this size. The crowd judge has only seen pictures, so beating it does not mean beating the crowd's taste in 3D.

**Also reported, deciding nothing, at no extra cost:**
- accuracy after a quarter, half and all of the learning picks, and for each kind with its range;
- all judges on the 1,493 public pairs of 3D objects and on the old Mythos monsters (testing only);
- a first look at whether taste carries over: judge 5, without shape numbers, taught by the other kinds only, against judge 5 taught by equally many picks of all kinds. It is weak: a taste shared by 90% would beat the crowd visibly in only a quarter of runs (`work/sim/carry.py`).

**Needs.** 32 minutes of Pat's. **Numbers from.** `work/sim/gate1_simple.py`.

<!-- LOCK ENDS HERE. Everything above is frozen once Pat approves it. Below, only add. -->

## Settings
Empty. Technical settings that the lock leaves open go here before the run, never after it has started.

## Result
Empty until it is run.

## Drift check
Empty. A fresh agent that sees only `plan/GOAL.md`, this page and the result writes here: same question, or moved?

## Decision
Empty: go on, change or stop, with the date.
