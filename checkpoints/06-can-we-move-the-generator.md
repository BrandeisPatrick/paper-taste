# Checkpoint 6. Can our small training move the generator at all?

Proposed on 28 December 2026. It counts from the day the goal is locked (`plan/GOAL.md`). State: `HANDOFF.md`.

**Why now.** This is the weakest link of the whole study. We can afford about 10,000 training pairs, 3% of the published run on this generator, and that work saw the model collapse with 4,900 drafts. It needs nothing from Pat, uses drafts we already have, and is the likeliest place to fail. So it comes before anything else in part 2.

**Test.** A goal a program can measure exactly: more stretched shapes. That is the longest side of the tightest box around the object's largest connected piece against its shortest side, whichever way it stands. So turning the object or adding a loose piece does not help. The generator learns from the text-to-3D drafts of part 1, up to 1,200. If Pat judges picture-first assets there are only 320 of them. Then it learns from the picture-first drafts, after a short ordinary fine-tuning on them, and that fine-tuned version is the "untrained" generator from here to the end of the study. Strength and learning rate come from short runs; the best one is run to full length. Then trained and untrained generator make one asset each for 300 new briefs.

*Which measure:* the first one on a sealed list, starting with stretch, that differs by at least 10% between two drafts in the middle case, in every kind, on the assets of checkpoint 2.

**Prediction.** 1 in 3 that it passes.

**Pass rule.** It wins at least as often as a judge with mistakes would later need: 79% if the judge was right on 60% at gate 1, 71% at 65%, 67% at 70%. No more than 15% less variety, no more than 10 points more broken shapes (loose pieces, holes, counted by a program), and assets fit their brief no more than 10 points less often (a program picks the right brief out of ten).

| Result | Then |
|---|---|
| Pass | Go on. The settings are locked for checkpoints 8 and 9 |
| At least 165 wins of 300, but under the bar | Change, once: the same test with more training passes, if the money allows it |
| Under 165 (a coin gets that far in 5% of cases), or a limit is broken | Stop. The recipe is too weak. Ask Pat about training the picture stage instead |

**Needs.** Pat's yes to part 2. **Cost.** Inside the tuning budget in `plan/DESIGN.md`. **Numbers from.** `work/sim/noisy_goal.py`.

<!-- LOCK ENDS HERE. Everything above is frozen once Pat approves it. Below, only add. -->

## Settings
Empty. Technical settings that the lock leaves open go here before the run, never after it has started.

## Result
Empty until it is run.

## Drift check
Empty. A fresh agent that sees only `plan/GOAL.md`, this page and the result writes here: same question, or moved?

## Decision
Empty: go on, change or stop, with the date.
