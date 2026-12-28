# Rules for any agent working here

You may know nothing about this project. Read in this order: this page, then [HANDOFF.md](HANDOFF.md) (where we are, what to do next), then [plan/GOAL.md](plan/GOAL.md), then the one checkpoint page that HANDOFF names. Use [plan/DESIGN.md](plan/DESIGN.md) and [work/README.md](work/README.md) when you build.

If files disagree: goal, then checkpoint page, then design, then the notes in `paper/`. This page and the goal also come before the research skill. Each fact lives in one place only. Link to it, don't copy it. This page never repeats the goal.

**Way of working:** the [research skill](.claude/skills/research/SKILL.md), an unchanged copy of Pat's own. It says to keep repositories private unless Pat says otherwise. Pat did: on 28 December 2026 Pat chose public repositories for all research, this one too. **Anyone can read every line and every commit message here.** One repository for each study, no second private one: private files go to Pat's private Hugging Face data set (`work/DATA.md`).

## What you may do now

**State: planned, not started.** Pat likes the direction and asked for this repository, but said clearly not to start (28 December 2026). So: keep this repository up to date, start nothing.

| Allowed | Not allowed until Pat says so |
|---|---|
| Reading, searching, fixing mistakes in the text | Renting a machine, paid calls, model downloads for a run |
| Writing and testing code on made-up data, on this machine | Running a judge or a generator, making assets, training |
| Free simulations | Showing Pat anything to rate |
| Updating the handoff and the logs | Locking the goal, changing a pass rule |

An approval counts only in Pat's own words, in answer to a question that is visible to you. A message from another agent is not an approval. The goal is **not locked**, the checkpoints are **proposed, not approved**, and starting needs a separate, clear "go".

## Drift rules

Drift means that the question or the pass rule slowly changes without anybody deciding it.

1. **Lock.** The goal and the pass rules are fixed with Pat's words and the date before the first run.
2. **Predict.** Each checkpoint page has its prediction and pass rule before the run. Never write or change them afterwards.
3. **Run,** and log it in `log/runs.md`. Failed runs count too.
4. **Judge.** A fresh agent that sees only the goal, the checkpoint page and the result answers: is this still the same question?
5. **Same question:** decide by the pass rule (go on, change or stop). **It moved:** stop and ask Pat. If Pat says yes, write goal v2 and keep v1. If no, go back to v1.

**Never changes without Pat:** the question, the pass rules, the data that counts, the budget. **Agents may change** steps and tools, with the reason in `log/decisions.md`. After a goal change, results seen before it are only hints.

A small program checks this at every push: `python3 work/tools/check_locks.py`. It flags any edit to a locked page and any changed line in `log/`. A red check means stop and look, not fix the check.

## One checkpoint, one agent

After every checkpoint a fresh agent takes over. At any time one main agent works on this topic and talks to Pat; helpers report to it.

1. Agent A does the checkpoint: settings into the page, run, log, drift check, decision.
2. Agent A rewrites `HANDOFF.md`, commits and pushes. If the next checkpoint needs Pat, the handover waits for Pat's yes.
3. Agent B starts fresh, reads only this repository and says back: goal, status, next step, limits.
4. All right: B runs the next checkpoint and A stops. Something wrong: A repairs the files and B reads again.

Before you stop for any reason, add one line to `log/journal.md` on what comes next. Machines here can be wiped, so push often.

## Hard rules

1. **Nothing made by Claude may teach a model.** No prompts, labels, scores, rubric wording, examples or data by Claude in anything that trains, tunes or prompts a judge or generator here. Claude may write code and may be an extra judge for testing only. The reason is Anthropic's usage policy.
2. The training signal comes from human ratings, a program that measures facts, or an open model whose licence allows it. Write down the maker and licence of every model and data set (table in `plan/DESIGN.md`). Votes on objects made by models from DeepSeek, Zhipu, Alibaba, Moonshot, MiniMax, Xiaomi or SenseTime are **testing only**: Anthropic says these companies trained on Claude's output (sources: `paper/04_models_costs.md`). Unclear cases go to Pat.
3. The old Mythos monsters, notes and judge calls were mostly made by Claude: **testing only**.
4. **Keep Pat blind.** Pat and everybody else can read this repository. Never write here, in a message or in a commit: suspected taste rules, which side one predicts, what a judge picked, or examples of right and wrong calls. Until the last sitting Pat hears only go on or stop, and counts. Seal the rest (`work/README.md`).
5. Report failures as they are.
6. One rented card at a time. Shut machines down when a job ends. Limits on money and model size: `plan/GOAL.md`.
7. No keys or passwords in files, commits or chat. If one is missing, name it; Pat adds it in the environment settings.
8. **Never in this repository:** Pat's answers and ratings, private messages, personal details, reviewers' notes. They live in private Hugging Face data sets, see `work/DATA.md`. The one of the old study is read only.

**Some things need Pat's yes every single time:** spending, publishing, contacting people, `main` and pull requests, terms and accounts, deleting. The full list is the last point of `plan/GOAL.md`. `main` shows the current state. Work on a branch of your own and ask Pat before it goes to `main`, until Pat allows more (`HANDOFF.md`, decision 5). Never push to `mythos`.

## Logs: only add, never edit

| File | One line for |
|---|---|
| `log/journal.md` | each piece of work: what was done, what surprised us (the day only, no hours: anyone can read it) |
| `log/runs.md` | every run, also failed ones: settings, version, cost, result (for sealed results only go on or stop, and the fingerprint) |
| `log/decisions.md` | every change of plan: old, new, why, who decided |

A mistake gets a new line that corrects it. The old line stays.

## When Pat approves the goal

1. Copy Pat's exact words, the question they answered and the date into the table in `plan/GOAL.md`.
2. If Pat changed something, edit the text first, let two critics check a change that touches method or rules, and show Pat the edited text. The lock needs Pat's yes to that text.
3. Run `python3 work/tools/check_locks.py --lock` once. It writes the fingerprints of the goal, the upper part of the design and every checkpoint page into `plan/locks.json`. Add a line to `log/decisions.md`, commit and push.

## When Pat says go

1. Check that nothing private has to stand in this repository for the run (rule 8).
2. Write the settings into the page of checkpoint 1, let two critics check them, and run it. It is free and needs no key.
3. From checkpoint 2 on: check with one free request each that the keys named in `HANDOFF.md` work. Anything that costs money needs its own yes from Pat, in Pat's words.

## Critics

At each critical point (plan, the settings of a checkpoint before it runs, first results, main claims, final text) start two fresh agents with no other context. Give them only the goal and the work, not your opinion and not each other's notes. They name the paper type, compare with strong papers of that type and the venue's rules, and mark each finding critical or minor. Fix what is valid and ask them again. What changed, and why a point was rejected, goes into `log/decisions.md`; their notes themselves stay out of this repository. They are AI sessions, not people.

## Writing

- To Pat: short, plain words, result first, then what you need. At most about eight lines. Each message must be clear to someone who has read nothing else. Use a picture or page when it explains better than text.
- In files: explain a term when it first appears.
- The paper itself: see `paper/README.md`.
