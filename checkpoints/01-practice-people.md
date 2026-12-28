# Checkpoint 1. Do our judges work on people whose picks we already have?

Proposed on 28 December 2026. It counts from the day the goal is locked (`plan/GOAL.md`). State: `HANDOFF.md`.

**Why first.** It needs no money and none of Pat's time. A broken judge found at checkpoint 5 would have wasted 84 minutes of Pat's. It exposes two dangers: software that does not work, and too few picks to teach anything.

**Test.** Only the trained judges (4 and 5 in `plan/DESIGN.md`), on pictures. Material: [open-image-preferences](https://huggingface.co/datasets/data-is-better-together/open-image-preferences-v1-results), where people picked between two AI pictures.

*Part A, repair as often as needed.*
- Made-up raters on the real picture features: 20 who always follow a hidden rule (a random mix of the 40 strongest directions in the picture features, drawn with a fixed seed), 20 who follow it but toss a coin half of the time, 20 who always toss a coin. 100 picks teach.
- 14 real people with 100 to 199 clear picks.

Then the software is locked.

*Part B, opened once.* 17 other people with 200 or more clear picks. For each, 100 picks teach and at least 100 test. Four judges:
1. the crowd judge, which never sees this person's picks or test pictures and takes at most 200 picks from anyone, because 17 people made 74% of all picks;
2. the crowd judge plus the person's favourite tool. Every pair is FLUX against Stable Diffusion, and knowing the favourite tool is already right on 55%;
3. the crowd judge plus the person's own 100 picks: a small model learned from these picks is added to the crowd judge's score, with a strength chosen inside the 100 picks;
4. the crowd judge plus the person's favourite tool plus 100 picks of *another* person.

**Prediction.** Judge 3 beats judge 1 by 2 to 5 points, and judges 2 and 4 by less. 1 in 4 that part B holds.

**Pass rule.** Part A: all three groups are predicted within 3 points of a standard program (logistic regression from scikit-learn) on the same data; those who always follow the rule on at least 70%; the coin-tossers between 45 and 55% on average. Part B: judge 3 beats judge 1 **and** judge 2 **and** judge 4 on average over the 17 people (paired t-test over people, each one-sided, 5%). Judge 4 is on the list because a judge that only learned general quality, which anybody's picks can teach, would beat the other two.

| Result | Then |
|---|---|
| A and B hold | Go on |
| A holds, B is not clear | Change. This is the likelier outcome, so it does not end the study. Pat hears the new odds, with the from-zero result below, and chooses: more learning picks, a smaller claim, or stop |
| A fails | Stop. The software is broken. Nothing else starts until it is repaired |

**How sure is the rule?** If own picks truly add 3 points over the crowd, half of that only through the favourite tool, part B holds in 13 to 16% of cases. With 5 points, 2 of them through the tool: 41 to 60%. A judge that only learned general quality and the tool passes in 4 to 5%, without judge 4 on the list in 29 to 72%.

**What a pass does not show.** Pat's judge starts from zero, not from the crowd. So part B says that own picks carry something, not that Pat's judge will work. Closest to that: for the 9 people with 500 or more picks, a judge that starts from zero with 350 picks. It is reported beside part B, and the odds Pat hears rest on it.

**Also reported.** At checkpoint 4, when a card is rented, the prompted judges run on the same 17 people. Together this is the paper's second result, on pictures and not on 3D.

**Needs.** Pat's word to start. **Cost.** $0. About 13,000 pictures take one to two days on this machine. **Numbers from.** `work/sim/checkpoint1_joint.py`, `work/sim/checkpoints.py`, `work/sim/public_raters.py`.

<!-- LOCK ENDS HERE. Everything above is frozen once Pat approves it. Below, only add. -->

## Settings
Empty. Technical settings that the lock leaves open go here before the run, never after it has started.

## Result
Empty until it is run.

## Drift check
Empty. A fresh agent that sees only `plan/GOAL.md`, this page and the result writes here: same question, or moved?

## Decision
Empty: go on, change or stop, with the date.
