# Checkpoint 7. Is the judge useful for choosing, not only for predicting?

Proposed on 28 December 2026. It counts from the day the goal is locked (`plan/GOAL.md`). State: `HANDOFF.md`.

**Why now.** Gate 1 asks about random pairs. Training needs the judge to be right about its *favourites*, and there it is easiest to fool. This costs $4; the pool and the runs after it more than ten times as much.

**Test.** For 80 briefs the judge picks the best of 8 drafts from the generator that will be trained, with design words, like the training pool. Pat compares it blind with a random draft.

**Prediction.** 50 to 55 wins of 80, if the judge is right on 60 to 65% of random pairs.

**Pass rule.** 52 of 80, or 91 of 160 after a second look, the same rule as gate 2. A useless judge passes in 5% of cases, one that is right on 60% in 92%. (The first draft of the goal said "more than 40 of 80". A useless judge would have passed that in 47% of cases.)

| Result | Then |
|---|---|
| 52 or more of 80 | Go on |
| 42 to 51 | 80 more pairs, then 91 of 160 decides |
| 41 or fewer, or under 91 of 160 | Stop: no training on taste |

**What a pass does not show.** A judge that only spots broken shapes might pass too. Gate 1 guards against that: loose pieces and holes are among the numbers of a simple judge there.

**Needs.** 11 minutes, or 22 with a second look. **Cost.** $4, or $8. **Numbers from.** `work/sim/checkpoints.py`, `work/sim/gate2.py`.

<!-- LOCK ENDS HERE. Everything above is frozen once Pat approves it. Below, only add. -->

## Settings
Empty. Technical settings that the lock leaves open go here before the run, never after it has started.

## Result
Empty until it is run.

## Drift check
Empty. A fresh agent that sees only `plan/GOAL.md`, this page and the result writes here: same question, or moved?

## Decision
Empty: go on, change or stop, with the date.
