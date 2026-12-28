# Goal

**A draft until the table below is filled in, locked from then on.** That happens when the critics back it and Pat approves it in own words, in answer to a question the main session can see. After that only Pat can change it, a change makes a goal v2, and v1 is kept.

| Lock | |
|---|---|
| Pat's words | (empty) |
| The question they answer | (empty) |
| Date | (empty) |
| Fingerprints | `plan/locks.json` |

## The question
**The bigger question.** Can an AI be trained toward a goal that no program can check? Test case: one person's (Pat's) taste in the shape of 3D assets.
1. Can a judge chosen beforehand predict Pat's choices on unseen 3D assets, and do it better than the best simple judge? This is the only claim tested on Pat. How the known ways compare (prompting, a checklist, training on people's choices, a mix) is described with ranges and is not a ranking. A second, separate test asks on 17 public raters of pictures whether own picks teach a judge more than the crowd and the favourite tool.
2. Can that same judge, used as the training signal, make a 3D generator whose assets Pat prefers when choosing blind?

## Setting
3D assets: single 3D objects that could stand in a game or film. Three kinds in equal parts: props (furniture, household objects, tools, instruments), vehicles, buildings. Pat chose them on 28 December 2026 and wants to review that choice again, so they are **provisional**. New assets from an open 3D generator are the material, shown turning, in grey clay. So all claims are about shape without colour. Pat's question on every screen: "Which 3D model looks better?" The existing monsters of Pat's game Mythos were made by an AI (mostly Claude) and serve for testing only.

**Audience.** Academic. First a workshop paper, perhaps a conference paper later.

## Success and stop
The study runs through the checkpoints in `checkpoints/`, in order. **The part of each page above its lock line belongs to this goal and is locked with it:** the test, the pass rule and what each result means. The same holds for the upper part of `DESIGN.md`: the kinds, the rules for all data and the six judges. Question 1 is answered at checkpoint 5, question 2 at checkpoint 9. Technical settings that a page leaves open are written below the lock line before the run. The first stop ends the way to a trained generator and is reported; what may still be done for the paper stands on the checkpoint page. Better evidence of Pat's taste comes first; no generator is trained before checkpoint 5 is passed. Thresholds never move after the lock.

## Hard limits
- Nothing made by Claude teaches any model: no prompts, labels, scores, rubric wording, examples or data. Briefs come from Pat's theme areas and Wikidata by a fixed rule. Claude writes code and may be an extra judge for testing.
- The judge that trains the generator starts from zero. It learns only from Pat's picks, Pat's own words and published questions. Public votes are for testing and comparing. Votes on objects by makers accused of training on Claude's output (DeepSeek, Zhipu, Alibaba and others) teach nothing at all.
- The crowd judge can be a rival, but never the chosen judge.
- The judge that passes gate 1 is the one that trains the generator. It is not Claude. The other training runs aim at a goal a program can measure and only serve for comparison.
- Open models of 8 billion parameters or fewer, one rented graphics card at a time. No rented training before gate 1.
- Money: $15 at first, $100 at most for this project. Pat also has a limit for all projects together, so ask before each rental. No paid API.
- Pat stays blind until the last sitting: only go on or stop, and counts. Pat's answers stay private: new ones go to a new private data set in Pat's Hugging Face account, never into this repository.
- **Ask Pat each time before** renting, or spending beyond a step Pat has approved; publishing anything or making something public; contacting or recruiting people; pushing to `main`, opening or merging a pull request; accepting terms or opening an account; deleting what cannot be made again.
