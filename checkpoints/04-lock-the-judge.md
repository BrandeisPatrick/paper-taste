# Checkpoint 4. Has any judge learned something general, before we spend the test?

Proposed on 28 December 2026. It counts from the day the goal is locked (`plan/GOAL.md`). State: `HANDOFF.md`.

**Why now.** The 200 test pairs can be used only once. Choosing the judge after seeing them would make the result worthless. The danger here is a judge that remembers the learning picks and nothing else.

**Test.** Sitting 4: 50 four-way screens, then Pat says in own words what makes a 3D asset look good, five short points at most, used word for word (15 minutes). Then all six judges are scored on the learning picks, always on themes they did not learn from.

**Prediction.** The best one is right on 58 to 62%, and the curve still rises at the last learning pick.

**Pass rule.** The best of judges 1, 2, 3, 5 and 6, from now on *the chosen judge*, is right on at least 55%. The crowd judge (4) cannot be chosen, because of the licence of its pictures.

| Result | Then |
|---|---|
| 55% or more | Go on |
| Under 55% | Stop: gate 1 counts as missed, no training. Pat may still give the test picks for the paper (32 minutes, Pat's choice then) |

No "change" after the lock.

**Locked and sealed at the end of this page's run:** the chosen judge; *the named rival*, the best on the same picks among the simple judges in `plan/DESIGN.md`, other than the chosen one. It can be the crowd judge; all settings and weights; the predictions for the 200 test pairs in two files, 1 to 100 and 101 to 200. Pat hears only "go on" or "stop".

**How sure is the rule?** One useless judge passes in 8% of cases, but the best of several useless ones in a quarter or more. Checkpoint 5 then catches it. The rule stops a judge that is truly right on 58% in 18% of cases (`work/sim/cv_filter.py`, made for the earlier plan with a similar number of picks).

**Watch for.** A prompted judge that answers by position: ask in both orders and average. The mix trusting judge 5 too much: use only scores on themes judge 5 did not learn from.

**Also run here,** because a card is rented: the prompted judges on the 17 people of checkpoint 1. It decides nothing.

**Needs.** 15 minutes of Pat's. Cost is part of the $11.

<!-- LOCK ENDS HERE. Everything above is frozen once Pat approves it. Below, only add. -->

## Settings
Empty. Technical settings that the lock leaves open go here before the run, never after it has started.

## Result
Empty until it is run.

## Drift check
Empty. A fresh agent that sees only `plan/GOAL.md`, this page and the result writes here: same question, or moved?

## Decision
Empty: go on, change or stop, with the date.
