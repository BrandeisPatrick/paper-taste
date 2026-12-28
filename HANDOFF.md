# Handoff

Rewritten at the end of every checkpoint, and whenever the state changes. **Last change: 28 December 2026.**

## Where we are

**On hold for Pat's review. Not started, $0 spent.** The goal is a draft, the ten checkpoints are proposed, and the three kinds of asset are provisional. No test, rental, training, paid call or judge run has happened, and none is approved. Planned time and cost: `plan/DESIGN.md`.

| Step | State |
|---|---|
| Goal, design and ten checkpoint pages, checked by two fresh critics (AI sessions) | both back all of it |
| Pat's approval of the goal | **not given** |
| Checkpoints 1 to 10 | not started |

## Do this next

Go through the table below with Pat, in this order. When Pat approves the goal, follow "When Pat approves the goal" in `AGENTS.md`. Nothing else before that.

Meanwhile an agent may write and test code on made-up raters **and made-up pictures**. The real pictures belong to checkpoint 1 and wait for the go. `work/README.md` lists what can be built.

## Waits for Pat

| # | Decision | Advice | Until then |
|---|---|---|---|
| 1 | Confirm or change the three kinds (props, vehicles, buildings), and name eight theme areas, one or two words each | Keep them: they have the most public votes to test with, and creatures would bring back the monsters that an AI made | Provisional. No briefs can be made |
| 2 | 70 more four-way screens (`plan/MORE_DATA.md`)? | Yes. About 16 minutes and $2 for better odds | The plan stays as it is |
| 3 | Grey clay, and Pat alone as the judge of the final assets | Yes. Only shape can be trained at this price | Written as if yes. Pat has not said so |
| 4 | Approve `plan/GOAL.md` and the ten checkpoints. Pat's earlier yes was about a summary and said not to start | Yes, after 1 to 3 | The goal stays a draft |
| 5 | May agents bring text, logs and results to `main` here without asking each time? | Yes. Otherwise the next agent reads an old state | **Partly yes** (Pat, 28 December): data card, handover notes and logs may go to `main` once the data set is ready, nothing private. For everything else ask each time, as `plan/GOAL.md` says |
| 6 | A "go" for checkpoint 1 | Yes, soon after the lock. It is free, takes one to two days, and must start by about 10 January for the first venue | Nothing runs |
| 7 | A "go" for renting one card for checkpoint 2, $15 at most. May be given together with 6 | Yes, but the money is used only if checkpoint 1 says go on | No renting |
| 8 | Accept the recheck of the first blind evaluation (`work/validation/README.md`) | Yes. All numbers match the raw files | Its numbers are called unvalidated |
| 9 | Make this repository public | | **Done.** Public since 28 December 2026; Pat chose to skip the review before that. The review of the research decisions above is still open. The data sets stay private |

## Small points to settle in the text before the lock

A fresh reader found these on 28 December. They are not changed yet, because goal and checkpoints stay as they are until Pat's review. Pat need not decide them, but the critics must read the final wording.

| Place | Point | Proposal |
|---|---|---|
| Checkpoint 1, part A | The 14 people have 100 to 199 clear picks, and 100 teach. For some nearly nothing is left to test | Teach with two thirds of each person's picks, test with the rest |
| Checkpoint 1, part A | No pass rule for these 14 | Say so: they serve to find faults and decide nothing |
| Checkpoint 1 | May the picks of the 17 teach the crowd judge while the software is repaired? | No. They stay closed until part B |
| `plan/GOAL.md`, hard limits | "Starts from zero" does not fit the prompted judges, which may also be chosen | "A trained judge starts from zero; a prompted one gets only Pat's picks, Pat's words and published questions" |
| `plan/GOAL.md`, question 1 | Names the crowd and the favourite tool, but not the third comparison of checkpoint 1 | Add "and more than another person's picks do" |
| `plan/GOAL.md`, hard limits | Pat's answers go to "a new private data set", but `work/DATA.md` uses the folder `answers/` in the archive | The folder in the archive |

## Old versions

This repository starts fresh on 28 December 2026 with one clean version. The versions before it are in private storage (`work/DATA.md`). **Never push them here.**

## Don't do

- Start anything, rent, train, or show Pat anything to rate. Lock the goal.
- Use public votes, or anything about Mythos, to teach a judge or a generator.
- Use a key for a paid API, even if one is saved in the environment.
- Copy the authors' code for this 3D training (DSO). It has no licence file. Write the published formula yourself.
- Tell Pat, or write here, what Pat's picks have in common.

## Traps (each cost us time)

- The first venue wants AI use disclosed, and reviews are double-blind. No names in the submitted text, and no link to this repository.
- The study was about monsters until 28 December. The notes 01 to 10 in `paper/` still say monsters, and 01 to 06 were written for a plan with pictures.
- `paper/09` suggests a slightly different first step. The checkpoint pages are right.
- Two early claims were wrong and are corrected in the notes: "no public code trains a 3D generator this way" (one does, for the rough shape) and "nobody compared these ways for one person" (two studies did, on flat designs).
- Pat is author and only rater. An ethics office may want to know, if one is responsible (`paper/05`).
- 3DGen-Bench votes need Pat's own login and terms. We don't use them.
- Checkpoint 1 looks quick but its pictures need one to two days on a small machine without a graphics card.
- A fix made at the last minute opened new holes twice. Let the critics read every changed rule again.

## Still running

Nothing. No rented machine, no job, no cost.

## Access needed (names only, never the keys)

| What | State |
|---|---|
| GitHub: this repository | read and write |
| Hugging Face key, with writing | works. Never start paid jobs with it |
| Runpod key | **not working yet**; needed for checkpoint 2 |
| `TASTE_SEAL_PASSWORD` | not there yet; needed before Pat's first sitting (`work/README.md`) |

## Where the rest lives

| What | Where | Note |
|---|---|---|
| **The data set to start with** | Hugging Face, private data set `BrandeisPatrick/paper-taste-data` | Pat's answers with the pictures, public votes on 3D objects, published criteria. Start with its README. Almost all of it is for testing only; picks to learn from don't exist yet. **Pat stays out** |
| All data and result files | [work/DATA.md](work/DATA.md) | with sizes and checksums |
| The archive behind it | Hugging Face, private data set `BrandeisPatrick/paper-taste-private` | Old versions, first logs, critics' reports. It also names the old study's data set. **Don't open the two `sealed-` folders before the judge is locked** |
| The old, paused study (`HANDOFF.md`, `NEXT.md`, `taste-judge/`) | Private storage, folder `sealed-old-taste-notes/` | Its branch in `BrandeisPatrick/manuscripts` was no longer on GitHub on the evening of 28 December 2026. **Not to be read by anyone who builds or tests a judge before the lock. Pat stays out until testing ends** |
| The game and its monsters | `BrandeisPatrick/mythos` | Never push there. Testing only |
| Pages made for Pat | [the plan](https://claude.ai/artifact/GP7soXuZrP3apwJtCvw8xP) (the text that Pat is asked to approve; the text of 28 December 2026, before small fixes of wording), [newest methods](https://claude.ai/artifact/H1Aqw58PqQBMTsSgkPNmfo) | Only Pat can open them. The plan page is built by `work/page/build.py`. Before the lock, build it again and check that Pat sees the text that gets locked |
