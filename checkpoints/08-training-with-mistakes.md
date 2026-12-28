# Checkpoint 8. Does the training survive a judge that makes mistakes?

Proposed on 28 December 2026. It counts from the day the goal is locked (`plan/GOAL.md`). State: `HANDOFF.md`.

**Why now.** Every judge is wrong on a third of the pairs or more. Without this check, "Pat saw no difference" at checkpoint 9 could mean a wrong judge or a recipe that cannot learn from any imperfect judge, and we could not say which.

**Test.** First the pool is made: 250 briefs, 8 drafts each. Then the recipe of checkpoint 6 learns the same shape goal, but a second shape measure is mixed in until the signal is right on random pairs only as often as the judge was at gate 1. Such mistakes always point the same way, like those of a real judge, so training can learn them. Mistakes by pure chance would average out and make this too easy. Compared on the 300 briefs of checkpoint 6.

**Prediction.** Even odds, if checkpoint 6 passed.

**Pass rule.** It wins on the *true* measure at least 60% of the time, and more than half of the time in every kind. The three limits of checkpoint 6 hold (variety, broken shapes, fit to the brief).

| Result | Then |
|---|---|
| Pass | Go on |
| Miss | Stop, no training on taste. The recipe works with an exact signal but not with one like this judge's. Pat may choose to collect more picks for a better judge, which is a new plan |

**How sure is the rule?** A true win rate of 60% passes in 52% of runs, 65% in 97%, 55% in 5%. So a miss is weak evidence that the judge is too poor; it does show that gate 2 would probably be missed.

**Before the pool is made.** Its size comes from the real speed measured at checkpoint 2, so that the total stays under the cap. Under 1,500 assets: ask Pat.

**Needs.** Nothing from Pat. **Numbers from.** `work/sim/noisy_goal.py`, `work/sim/checkpoints.py`.

<!-- LOCK ENDS HERE. Everything above is frozen once Pat approves it. Below, only add. -->

## Settings
Empty. Technical settings that the lock leaves open go here before the run, never after it has started.

## Result
Empty until it is run.

## Drift check
Empty. A fresh agent that sees only `plan/GOAL.md`, this page and the result writes here: same question, or moved?

## Decision
Empty: go on, change or stop, with the date.
