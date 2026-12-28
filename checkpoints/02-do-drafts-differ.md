# Checkpoint 2. Do drafts of the same thing differ enough to have a favourite?

Proposed on 28 December 2026. It counts from the day the goal is locked (`plan/GOAL.md`). State: `HANDOFF.md`.

**Why now.** If two drafts look alike, there is no taste to learn, and unsteady picks at checkpoint 3 would be the generator's fault while we blame Pat. Nobody has published how much several drafts of one brief differ. It also shows a kind of object the generator cannot make.

**Test.** 40 briefs, 4 drafts, 4 ways of making them, 640 assets:
1. text-to-3D, only the random start changes;
2. text-to-3D, each draft also gets two design words;
3. picture first, four pictures;
4. picture first, one picture, four 3D starts.

A program measures how far drafts are apart (DINOv2 distance over 8 views) and counts broken shapes, for each way and kind. Pat sees 40 pairs of way 2 and 40 of way 3, with a third button, "can't tell".

**Prediction.** 4 in 5 that a way passes. Drafts from text alone are too alike; design words or pictures first repair that.

**Pass rule.** Unclear kinds go first: in each way, a kind with "can't tell" on half or more of its pairs is dropped (7 of 13 or 14). Then at least two of the three kinds are left, and "can't tell" is under 25% of their pairs. Read from the top, the first row that fits decides:

| Result | Then |
|---|---|
| Way 2 passes and is at least 70% as varied as way 3 | Go on. Pat judges text-to-3D assets |
| Way 3 passes | Go on. Pat judges picture-first assets. The text-to-3D model can still learn from them, because both share the same 3D code |
| Way 2 passes | Go on. Pat judges text-to-3D assets |
| No way passes | Stop and report: nothing to learn from |

If a kind was dropped in the way that goes on, its share goes to the other two (table in `plan/DESIGN.md`).

**How sure is the rule?** Counting everything before dropping would fail a way in 96% of runs if one of three kinds is bad; dropping first cuts that to 10%. The price: if "can't tell" is truly 30% everywhere, a way still passes in 25% of runs. A good kind, with a true rate of 20%, is lost by mistake in 2% of runs.

**Before Pat goes on tapping: can the judges read clay at all?** Two cheap checks on the finished assets, before checkpoint 3:
- made-up raters with a hidden *shape* rule pick between the clay drafts. The trained judge, **without its shape numbers**, must predict them on at least 65% of new pairs. With the shape numbers it could pass without seeing the clay. If it fails, change: other picture features, and this check again;
- the prompted judge (1, without Pat's points) answers 300 of the 1,493 public pairs of 3D objects while the card is rented. Under 165 right (a coin gets that far in 5% of cases) we say so and expect little from judges 1 to 3. It decides nothing. Those objects have colours, so this says nothing about clay.

**How to run it.**
1. Rent one RTX 4090 with the CUDA version TRELLIS asks for. Set `ATTN_BACKEND=xformers`. Installing is the main time trap: plan 3 paid hours and save the disk image.
2. Make 10 assets and time them, with the surface and the clay pictures: the plan counts 22 seconds an asset, and that leaves out the clay surface. Work out the total. Over $15: stop.
3. Make all 640 and save their rough-shape codes: checkpoint 6 trains on them. Draw the clay clips. Skip finished GLB files with colour, they are slow.
4. Let the prompted judge answer the 300 public pairs (see above).
5. Copy everything to private Hugging Face storage. Shut the machine down and log the real cost.

**Needs.** Pat's yes to at most $15, then 11 minutes of tapping (sitting 1). **Cost.** About $9, cap $15. **Numbers from.** `work/sim/step1_kinds.py`.

<!-- LOCK ENDS HERE. Everything above is frozen once Pat approves it. Below, only add. -->

## Settings
Empty. Technical settings that the lock leaves open go here before the run, never after it has started.

## Result
Empty until it is run.

## Drift check
Empty. A fresh agent that sees only `plan/GOAL.md`, this page and the result writes here: same question, or moved?

## Decision
Empty: go on, change or stop, with the date.
