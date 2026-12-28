# Checkpoint 9. Main result: does Pat like the trained generator's work better? (gate 2)

Proposed on 28 December 2026. It counts from the day the goal is locked (`plan/GOAL.md`). State: `HANDOFF.md`.

**Why now.** The judge, the choosing and the recipe have each been shown to work alone. Now a hit or a miss means something. The dangers: a generator that learned to please the judge, and cheap tricks that do as well as training.

**Test.** The generator learns from the chosen judge, exactly as it passed gate 1. Then Pat compares blind, a new brief each time, always with bare briefs, in this order:
1. trained against untrained;
2. trained against untrained with Pat's own points in the prompt, in the wording (all points or one alone) that the judge scores best on learning themes;
3. both sides draw four drafts and the judge picks the best on each side.

**Prediction.** A true win rate of 55 to 60%.

**Pass rule.** In each comparison 52 of 80, or 91 of 160 after a second look.

| Result, in any comparison | Then |
|---|---|
| 52 or more of 80 | Go on to the next comparison |
| 42 to 51 of 80 | 80 more pairs, then 91 of 160 decides |
| 41 or fewer of 80, or under 91 of 160 | Stop there and report how far it got |

If this is not finished on 27 January 2027, Pat chooses before any result is opened: close it for good, or keep it open and stay blind.

**How sure is the rule?** False pass at most 5% overall. A true 60% passes one comparison in 80% of cases, all three in 50% (`work/sim/gate2.py`).

**Noticing a fooled judge during training.** Four times per run, on 24 fixed briefs with four drafts, a program checks: do drafts grow alike (stop at 15% less variety, within a brief or between briefs)? Do more shapes come out broken? Do assets still match their brief? Does the judge's score rise while the crowd judge stays flat (weak evidence)?

If Pat judged picture-first assets, the fine-tuned version from checkpoint 6 is the "untrained" one here too, and 40 pairs against the original TRELLIS are reported as well.

**Needs.** 11 to 64 minutes of Pat's.

<!-- LOCK ENDS HERE. Everything above is frozen once Pat approves it. Below, only add. -->

## Settings
Empty. Technical settings that the lock leaves open go here before the run, never after it has started.

## Result
Empty until it is run.

## Drift check
Empty. A fresh agent that sees only `plan/GOAL.md`, this page and the result writes here: same question, or moved?

## Decision
Empty: go on, change or stop, with the date.
