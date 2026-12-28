# Can an AI learn a goal only a person can judge?

## Question

Can an AI be trained toward a goal that no program can check? Test case: one person's taste in the shape of 3D assets, single 3D objects for games or film. The person is Pat (BrandeisPatrick), who owns this study. The exact goal: [plan/GOAL.md](plan/GOAL.md).

## Status

**Proposed. Not approved, not started.** Details and the next step: [HANDOFF.md](HANDOFF.md).

## Plan in short

First we look for an AI judge that predicts Pat's picks. Only if one works does it train a 3D generator, and Pat compares the results blind. Data, methods, cost and odds: [plan/DESIGN.md](plan/DESIGN.md). A proposal for more data, not decided: [plan/MORE_DATA.md](plan/MORE_DATA.md).

```mermaid
flowchart TD
  A["1 to 4<br/>Test the judges, the drafts<br/>and how steady Pat is"] --> G1{"5. Gate 1<br/>Does the judge predict<br/>Pat on new things?"}
  G1 -->|yes, and Pat agrees| B["6 to 8<br/>Test the training<br/>before taste is used"]
  B --> G2{"9. Gate 2<br/>Does Pat like the trained<br/>generator's work better?"}
  G2 --> C["10<br/>What caused it?<br/>Does every number hold?"]
  G1 -->|no| C
  C --> P["Paper"]
```

## Checkpoints

Ten, each with one question, a prediction and a pass rule written before the run: [checkpoints/](checkpoints/README.md). A stop at any of them is reported.

## How to continue

Read [AGENTS.md](AGENTS.md), then [HANDOFF.md](HANDOFF.md), then [plan/GOAL.md](plan/GOAL.md), then the one checkpoint page that the handoff names. The way of working is in the [research skill](.claude/skills/research/SKILL.md).

## Layout

| Place | What it holds |
|---|---|
| [AGENTS.md](AGENTS.md) | Rules for agents, with the drift rules. `CLAUDE.md` only points to it |
| [HANDOFF.md](HANDOFF.md) | Where we are, what comes next, what waits for Pat |
| [plan/](plan/GOAL.md) | `GOAL.md`: question, success, limits. `DESIGN.md`: one page first, then data, judges, cost, risks. `MORE_DATA.md`: a proposal, not decided |
| [checkpoints/](checkpoints/README.md) | One page per checkpoint |
| [log/](log/) | [Journal](log/journal.md), [runs](log/runs.md), [decisions](log/decisions.md). Only added to, never edited |
| [work/](work/README.md) | Code. [work/DATA.md](work/DATA.md) lists all data and where it lives |
| [paper/](paper/README.md) | Draft and sources |
| `.claude/skills/research/` | The research skill, copied from Pat's skills |
| `.github/workflows/` | Free check that nobody edits a locked page |
