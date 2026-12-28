# Design: data, methods, cost

What all checkpoints share. State: `../HANDOFF.md`. Tests and pass rules: `../checkpoints/`. If files disagree, the goal wins, then the checkpoint page, then this page. The one page below is a summary for Pat in Pat's own format; it is the only place that repeats facts.

## One page

**1. Question.** Can an AI learn what Pat finds good in the shape of 3D assets, something no program can check? And can such a judge, a program that predicts Pat's picks, then train a 3D generator to make assets Pat likes better?

**2. What we do.** Ten checkpoints, each with one question. First try our judges on people whose picks are public. Then compare five known ways to build a judge, plus our own mix, on 3D assets Pat has never seen (gate 1). Only a judge that passes trains the 3D generator. Then Pat compares the results blind (gate 2).

**3. Data (size).** About 1,500 new 3D assets of three kinds (props, vehicles, buildings), shown turning as grey clay, and about 550 screens answered by Pat. Public: picks by 31 people between AI pictures try our method first. 1,493 voted pairs of 3D objects of the three kinds also only test.

**4. Methods (exact).** Judges: prompted; prompted with Pat's picks; checklist; trained on the crowd; trained on Pat; the mix. Generator: TRELLIS text-to-3D (Microsoft, MIT licence), its rough-shape stage tuned by DPO, which means learning from better and worse pairs.

**5. Budget (cost, time).** Checkpoint 1 is free, checkpoint 2 costs $15 at most. About $87 to $94 for everything, cap $100, paid API $0. Pat: about 85 minutes of tapping in 6 sittings, then 11 to 97 more if gate 1 is passed.

**6. Target (score, stop rule).** Gate 1 (checkpoint 5): right on 120 of 200 fresh pairs and clearly ahead of the best simple judge. Gate 2 (checkpoint 9): the trained generator wins 52 of 80 (or 91 of 160 after a second look) against each of three untrained rivals. Stop at the first miss. My guess: 1 in 10 to pass gate 1, under 1 in 100 for everything.

**7. Reviewers.** Two fresh critics at each critical point: the plan, a checkpoint's settings before it runs, the first results, the main claims, the final text. First venue: the SciEval workshop at ICLR 2027 (1 February, tentative) for the judge comparison.

**8. Your call.** Do you approve this goal, as written? A yes locks it but starts nothing: checkpoints 1 and 2, up to $15, need your go. Say if you disagree with grey clay, or with you alone as the judge of the final assets.

## The kinds of 3D asset
A *3D asset* here is one 3D object that could stand in a game or film. The claim is about its **shape, without colour**. **Three kinds: props (furniture, household objects, tools, instruments), vehicles, buildings.** Pat chose them on 28 December 2026 and wants to review that choice again, so they are provisional. Creatures are out, so the study says nothing about monsters like those in Mythos.

Compared with one kind only, the judge has it harder: in our simulation (invented effects) it is right 0.5 to 2 points less often and reaches 120 of 200 in 42 to 56% of runs instead of 60%. In return the paper can speak about 3D assets, with a first look at whether taste carries over between kinds. The comparison with five kinds: `../paper/11_from_monsters_to_assets.md`.

Whether drafts differ more for some kinds is not known. In the one published test creatures ranged from 0.16 to 0.44 and the only car had 0.42 ([2604.14914](https://arxiv.org/abs/2604.14914)), and that test changed the words, not the random start.

Does taste carry over? In part. In [one study](https://doi.org/10.3389/fncir.2026.1793443) of 37 people, tastes in faces predicted tastes in art, but clearly less well than tastes in art did (correlation 0.35 against 0.55). For 3D shapes, [crowd votes](https://arxiv.org/abs/2505.12373) on chairs, lamps and mugs show some drivers shared by all kinds and some of one kind only. People also agree less about [buildings than about landscapes](https://doi.org/10.1016/j.cognition.2018.06.009). For one person and 3D objects we found no study.

**How the numbers are shared.** Totals and thresholds never change. Every sitting and every set holds the kinds in parts as equal as possible; spare ones are given out in a fixed random order. A kind can be dropped at checkpoint 2, then the others share its part.

| Pairs or briefs for each kind | 3 kinds | 2, if one is dropped |
|---|---|---|
| Checkpoint 2, for each way (40) | 13 or 14 | |
| New learning pairs (100) | 33 or 34 | 50 |
| Learning four-way screens (70) | 23 or 24 | 35 |
| Test pairs of gate 1 (200) | 66 or 67 | 100 |
| Briefs in the training pool (250) | 83 or 84 | 125 |
| Gate 2, first look of each comparison (80) | 26 or 27 | 40 |

Results for one kind alone are rough (10 to 15 points either way at gate 1, more at gate 2). They are reported and decide nothing.

## Words used
- A *brief* is one object of one kind in one theme. A *draft* is one 3D asset for a brief. A *pair* is always two drafts of the same brief.
- A pair screen shows two turning assets in grey clay and asks "Which 3D model looks better?", the words the public voters saw. A *four-way screen* shows four drafts of one brief and asks for the best looking and the worst looking. "Prefers" and "likes" mean that answer.
- *Design words* are a random form (such as a geometric shape) and a random style (from architecture and art) from Wikidata lists. They make drafts differ in shape. Every draft in learning, in gate 1 and in the training pool has them. Words used in the test never appear in learning. The *bare brief* has none. In training, both assets of a pair carry the bare brief as text.
- *Text-to-3D* makes the asset straight from words. *Picture first* draws a picture, then turns it into 3D.

## Rules for all data
- **Splits are by theme and by object.** A theme, an object (such as "rocking chair") and the design words each belong to one split only. Inside a split an object may appear with several themes. One exception: the pairs of checkpoint 2, in the way that goes on, are used again for learning. Check the splits with a program before every sitting.
- **Kinds** in parts as equal as possible in every split and every sitting: props, vehicles, buildings. The numbers for each kind, also after one is dropped, are in the table above. Spare ones go out in a fixed random order.
- **Question on every screen:** "Which 3D model looks better?", word for word as in the public votes.
- **Briefs** come from Wikidata (CC0) and Pat's eight theme areas by a fixed rule and a fixed seed. No Claude wording.
- **Display:** grey clay, drawn from the *surface* (mesh) that TRELLIS makes, with nvdiffrast. Not from its coloured points (splats): they have no surface to shade. Same light and camera height, 40 frames (every 9 degrees) at 512 pixels, turned by dragging. Judges get 8 of these frames, 45 degrees apart.
- **Seeds** are written into the log before a run.
- **All of Pat's sittings:** 80 pairs (checkpoint 2), sittings 2 and 3 (checkpoint 3), sitting 4 (checkpoint 4), sittings 5 and 6 (checkpoint 5). For learning that gives up to 140 pairs (40 from checkpoint 2, 100 new) and 70 four-way screens. One four-way screen settles five of its six pairs. "Can't tell" pairs and dropped kinds teach nothing, so expect 120 to 140 pairs.

## The six judges

| Judge | How | Model |
|---|---|---|
| 1. Prompted | "Which 3D model looks better?" plus Pat's own five points | Gemma 4 E4B (Google, Apache 2.0) |
| 2. Prompted with examples | The same, plus 8 to 16 of Pat's picks | Gemma 4 E4B |
| 3. Checklist | Questions people wrote for 3D quality (3DGen-Bench) plus Pat's points, all weighted the same | Gemma 4 E4B |
| 4. Trained on the crowd | A small model on frozen picture features, from public votes on AI pictures. For comparison: it can be the rival, never the chosen judge | SigLIP 2 (Google) and DINOv2 (Meta), Apache 2.0 |
| 5. Trained on Pat | The same small model plus shape numbers, from Pat's learning picks. **It starts from zero.** One taste for all kinds, plus a small correction for each kind | as 4 |
| **6. The mix (ours)** | Checklist answers and the score of judge 5, weighted by Pat's picks. A "broken shape" answer can veto | Gemma 4 E4B and judge 5 |

- All judges get the same 8 views. The prompted ones see them in one sheet per asset. The trained ones read each view separately and average, because they shrink pictures.
- Prompted judges are asked in both orders and their two probabilities are averaged. An answer that flips with the order becomes a weak one, not a wrong one.
- The mix uses scores that judge 5 gives on themes it did not learn from, or it would trust judge 5 too much. Judge 5 is also reported without the shape numbers.
- No Claude wording enters any judge. The question, Pat's points and the published criteria are copied unchanged.
- A sixth known way, fine-tuning a whole vision-language model on Pat's picks, is left out. It needs rented training before gate 1, and it lost to small models at this data size in the studies we read.
- **Simple judges,** from which the named rival comes: the bare question without Pat's points, the crowd (4), a public judge of pictures (ImageReward, Tsinghua, Apache 2.0), a model that sees only shape numbers (loose pieces and holes are among them; the full list is sealed before sitting 1, so that it doesn't colour Pat's own words), and a model that reads only the words.
- When and how one of them is chosen and tested: checkpoints 4 and 5.

## What the public data is for
**No public vote teaches the judge that trains the generator.** That judge starts from zero and learns only from Pat's picks, Pat's own words and published questions. In our simulation this costs under 1 point against a good start from the crowd.

**People's votes on AI pictures** ([open-image-preferences](https://huggingface.co/datasets/data-is-better-together/open-image-preferences-v1-results), Apache 2.0, 21,082 clear picks by 244 people) are the material of checkpoint 1. They also teach the crowd judge, which is only compared. Reason: half of the pictures come from Stable Diffusion 3.5, and [its licence](https://stability.ai/community-license-agreement) forbids using results "to create or improve any foundational generative AI model". The term is not defined, and a judge that tunes a 3D generator might fall under it.

**People's votes on 3D objects are for testing only.** 1,493 pairs of our three kinds with the question "Which 3D model looks better?": furniture 373, tools 365, vehicles 358, buildings 397 ([Rapidata](https://huggingface.co/datasets/Rapidata/text-to-3d-with-llm-code), CC BY 4.0, only objects whose makers use MIT or Apache licences). Two voters agree on 65 to 70% of such pairs, so no judge can score much higher. These objects were written as code by language models, and every pair has one from DeepSeek, Zhipu or Alibaba. In September 2026 [Anthropic accused](https://www.anthropic.com/threat-intelligence-report-september-2026) these companies of training on Claude's output. It is an allegation, and these model versions are mostly not named. But Pat's rule is that nothing Claude made may teach a model, so we keep these votes out of all teaching.

<!-- LOCK ENDS HERE. Everything above is locked with the goal once Pat approves it. Below, agents may change things, with the reason in log/decisions.md. -->

## The generator and its training
TRELLIS-text-xlarge (2 billion parameters), only the stage that makes the rough shape: body, pose and proportions. Small add-on weights (LoRA), offline DPO, 10 passes, clearly different pairs count more. That weighting helped most in the nearest precedent, which tuned the same model toward easy 3D printing, but with 50,000 steps on eight cards ([SEG](https://arxiv.org/abs/2511.16434)).

The runs of checkpoints 8 and 9 use the same pool of 2,000 assets (250 briefs, 8 drafts) and 1,000 pairs of better and worse. Checkpoint 6 comes before the pool and learns from the drafts of part 1, up to 1,200 of them. Its settings are then locked for the later runs.

## What to expect
Two independent critics (AI sessions, not people) back the goal, this page and all ten checkpoints (28 December 2026). What Pat should know before deciding:
- **The likeliest good outcome is a modest paper about judges, not a better generator.** Part 2 is worth about $53 to $60 only if an honest "it did not work" is worth it too.
- **It is about one person and about shape only,** with wide ranges.
- **Money is tight.** If the clay pictures take 4 seconds more for each asset than planned, the training pool has to shrink.
- **Checkpoint 1 will probably end in "change", not in "go on".** That would not mean that the idea has failed.

## What is known already

**How are such judges built today?** There is no agreed standard for visual taste. For average taste, training on people's choices beats prompting, mostly by 5 to 18 points. On graphic design, prompted open models are right 53 to 54% of the time, and bigger ones are no better ([TASTE](https://arxiv.org/abs/2605.20731)). On 3D objects, prompted GPT-4V reached 67 to 68% and trained judges 73 to 77%, with 68,000 votes ([3DGen-Bench](https://arxiv.org/abs/2503.21745)). For one person the gain is smaller, 2 to 5 points over the crowd ([2612.05377](https://arxiv.org/abs/2612.05377)). The newest recipe is a mix: a score learned from people's choices, plus checklist scores, and detectors for cheating that can only veto. It won 69 rating points in blind public voting ([2610.02967](https://arxiv.org/abs/2610.02967), October 2026).

**Has such a judge trained a 3D generator?** Yes, in about 15 works, mostly with crowd taste, geometry rules or a closed commercial model as the judge.
- **Worked:** the closest one trained a judge on one researcher's 4,346 rankings of 3D faces and tuned the generator on one graphics card. 17 outside people preferred the tuned shape 74% of the time ([Moore et al.](https://arxiv.org/abs/2606.27305), June 2026). But the goal was clean shapes, the ranker never judged the result, and judges were not compared.
- **No gain:** a small test with a prompted judge ([2606.20364](https://arxiv.org/abs/2606.20364)). The judge changed its answer in 94% of cases when the order was swapped, and only 8 objects were tested.
- **Fooled:** a generator rewarded for objects that don't fall over began to add a flat slab underneath ([DSO](https://arxiv.org/abs/2503.22677)). Judges that saw one view were at chance, those that read the full 3D shape were far better (Moore et al.).

**Prompt or train?** For one person, two studies compared some of the ways on flat designs. [DesignPref](https://arxiv.org/abs/2511.20513), 20 designers: prompted 58%, prompted with own examples 59%, trained on the crowd 57%, trained on the person 60%. [2604.09876](https://arxiv.org/abs/2604.09876) found much the same for app screens. So the gaps are small. New here: 3D models, measured steadiness of the person, the mix, and using the winning judge to train a generator. We found no study where the same person whose taste trained a 3D generator then judged it blind. That is a search result, not proof.

## The paper in five parts

| Part | Content |
|---|---|
| Existing methods | Five ways to build a judge (table above) |
| Data set | Pairs of 3D assets for the same brief, three kinds, with one person's picks and hidden repeats |
| Metrics | Share of Pat's fresh picks predicted; steadiness of Pat; Pat's blind win rate; the gap between what the judge promised and what Pat gave |
| Evaluation | Fresh themes and objects, the same comparison on 17 public raters, rules fixed beforehand, a blind final verdict, and the same training on a goal a program *can* check |
| What we propose | The mix, and advice on when a judge is good enough to train with |

## What is left if the study stops early
1. How well a judge chosen beforehand predicts one person's taste in 3D, how the six ways compare (with ranges), how steady the person is, and the same comparison on 17 public raters. The part on Pat needs the test sittings; the part on the 17 does not. If Pat turns out unsteady, only the steadiness and the draft test remain.
2. A cheap test that shows whether a 3D generator's drafts differ enough to learn from.
3. For Mythos: keep picking by hand.
4. A next idea for Pat to decide: train toward the crowd's taste instead, where judges are far better.

## Honest odds (my guesses)

| Step | Chance |
|---|---|
| The drafts differ enough (checkpoint 2) | 4 in 5 |
| Pat is steady enough, if so (3) | 3 in 5 |
| Gate 1 is passed, if so (4 and 5) | 1 in 5 |
| **So gate 1 is reached and passed** | **about 1 in 10** |
| **Everything passes** | **under 1 in 100** |
| A paper comparing the judges comes out either way | likely, if the drafts differ, Pat is steady and the test sittings are done |

The weakest link in part 2 is the size of the training, not the judge.

## Money (Runpod list prices, 27 December 2026)
One RTX 4090 at $0.89 an hour. Speeds are estimates; the first paid hour times 10 assets.

| Checkpoint | Hours | Cost |
|---|---|---|
| 1: on this machine | | $0 |
| 2: set-up, 640 assets | 8 | $9 with disk, **cap $15** |
| 3 to 5: 880 assets, prompted judges, public raters | 12 | $11 |
| 6, 8, 9, 10: 2,000 assets, tuning, three runs, checks, test assets, 20% waste | 55 to 62 | $49 to $56 |
| 7: 640 assets | 4 | $4 |
| Disk for a month | | $14 |
| **Total** | | **about $87 to $94, cap $100** |

The higher number is for the case that every gate 2 comparison needs its second look. **There is almost no slack.** Drawing the clay surface is not in the 22 seconds an asset. About 4 seconds more, or a second look at checkpoint 7, uses up what is left under the cap. So the pool size is set from the speed measured at checkpoint 2, and the pool shrinks, not the number of runs. The pool size is fixed before training starts, once the real speed is known: 2,000 assets, or fewer if making them or training on them is slower than planned (22 seconds an asset, 1.3 seconds a pair; my estimates run from 18 to 25 seconds an asset). If that would mean under 1,500, Pat is asked. Paid API: $0.

## Time

| When | What | Pat |
|---|---|---|
| Days 1 and 2, counted from Pat's go | Checkpoint 1 | none |
| Day 2 | Checkpoint 2 | 11 min |
| Days 3 to 8 | Checkpoints 3 and 4 | 41 min |
| Days 9 to 13 | Checkpoint 5, critics check | 32 min |
| Then until 27 January | Checkpoints 6 to 10, if gate 1 is passed | 11 to 97 min |
| Until 1 February | Paper on part 1 | reading and writing |

SciEval's rules: 4 to 8 pages, no names in the text (double-blind), and a section on how language models were used. Minutes assume 8 seconds a pair and 14 seconds a four-way screen, not yet measured. No result is opened while blind choices are still open, except the counts a stop rule needs. The first venue is the SciEval workshop at ICLR 2027 (1 February, tentative). Part 1 takes about two weeks and writing one, so checkpoint 1 must start by about 10 January to make that date (estimate).

## Licences and makers

| Thing | Maker | Licence | Used for |
|---|---|---|---|
| TRELLIS text and image models | Microsoft | MIT. Its training captions were written by GPT-4o; no Claude found | Generator |
| FLUX.2 klein Base 4B | Black Forest Labs; reads text with Qwen3-4B (Alibaba, April 2025, before the alleged copying of Claude) | Apache 2.0 | Pictures for "picture first" |
| Gemma 4 E4B | Google | Apache 2.0. Probably learned from other Google models; no Claude documented | Judges 1, 2, 3, 6 |
| SigLIP 2; DINOv2 | Google; Meta | Apache 2.0 | Judges 4, 5, 6 |
| ImageReward | Tsinghua, Zhipu | Apache 2.0 | Rival only |
| Rapidata 3D votes, strict part | Rapidata; objects by DeepSeek, Zhipu, Alibaba and one other maker | CC BY 4.0; MIT or Apache objects | **Testing only** (see above) |
| 3DGen-Bench criteria | Shanghai AI Lab and others | published paper, quoted | Checklist |
| open-image-preferences | Hugging Face community; pictures by FLUX.1 dev (Black Forest Labs) and Stable Diffusion 3.5 Large (Stability). Picture prompts partly rewritten by an open Llama or Qwen 2.5 model, no Claude found | Apache 2.0; both picture makers limit what their results may train, so nothing that trains a generator learns from it | Checkpoint 1, and judge 4 (comparison only) |
| Rendering tools (nvdiffrast) | NVIDIA | research only | Draws the clay surface. Fine for the paper, not for a shipped game |
| Mythos monsters and notes | an AI, mostly Claude | | **Testing only** |

Left out: Tencent Hunyuan3D (bars using its output to improve other models) and Molmo 2 (its training data names Claude). The training code by the DSO authors has no licence file, so we write the published formula ourselves. Briefs are built by a program from Wikidata (CC0; counts of entries known in 10 or more languages: 919 buildings, 278 pieces of furniture, over 3,700 each for creatures, tools and vehicles) and eight theme areas Pat names. Claude writes none of them.

## Alternatives, and why they rank lower

| Alternative | Why not first |
|---|---|
| One kind only | Easiest to learn, but not what Pat asked for |
| Teach a second generator with a simpler judge | Would ask whether a better judge makes a better generator. One run each cannot show that. The money goes to checkpoint 6 instead. Later work |
| Start judge 5 from many separate people | Best new idea for one person ([2604.09876](https://arxiv.org/abs/2604.09876)), but there the others judged the same things. The large set we could use rates paintings and is non-commercial ([LAPIS](https://arxiv.org/abs/2504.07670)). Later work |
| Train only the picture stage, judge the finished 3D | Best looks and most variety, but then the trained part makes pictures. It is the backup if the 3D recipe is too weak |
| Train colour and skin too | No public code found, and it does not fit the budget |
| A small code model that writes monsters | Closest to how Mythos was made, but the ready ones learned from GPT output and none was shown to make good creatures |
| Reward training while generating (online) | Published on eight cards at once, too large for us |

## The old proposed test (NEXT.md): change it
`NEXT.md` is a test that the old, paused study proposed and never ran. Keep: hidden repeats first, a sealed plan, stop rules. Drop: the five written rules on Claude-made assets, because those taps could never train a judge.

## Keeping Pat blind
What is sealed and how: `work/README.md`. Until the last sitting Pat stays out of the old study's `taste-judge` folder, its `HANDOFF.md` and `NEXT.md`, the Mythos taste notes and the private archive. To report as limits: Pat is author and only rater, and may have read earlier summaries and notes.

## Risks and what could not be checked
- **Several kinds, few picks.** With three kinds, about 45 learning pairs and 23 four-way screens fall on each. If Pat's taste differs a lot between kinds, the judge learns little about any of them.
- **Shape without colour.** Windows, panels and materials often exist only as colour. Clay hides them, which hurts buildings and vehicles most.
- **Rough shape only.** The fine surface comes from a stage we don't train, yet Pat and the judge see it. Clay hides colour, not that.
- **Weak assets.** Microsoft calls its text-to-3D models "less creative" and advises picture first. A 2026 study found their shapes often alike for different texts ([2604.14914](https://arxiv.org/abs/2604.14914)). Checkpoint 2 tests exactly this.
- **Too little training.** The published run on TRELLIS used 312,000 generated objects. With 19,200 it worked about as well, with 4,900 and the same long training the model collapsed. SEG needed 50,000 steps. We can afford 2,000 objects and far fewer passes. So the recipe may do too little, or damage the model. Hence the measurable goal first, and a stop if variety drops.
- **Not published anywhere:** this kind of training on one 24 GB card, TRELLIS speed on that card, how much several drafts of one brief differ, and learning from picture-first assets with the text model.
- **Gemma 4** may be weak on grey clay. Then the trained judges carry the study.
- The first blind evaluation of the old study has no validation note. We recomputed it and the numbers match (`../work/validation/README.md`), but Pat has not accepted that yet.
- One person proves little. Claims are about this person. The 17 public raters show the comparison for more people, but on pictures.

## Sources
Notes with links and reading depth: `../paper/`. Scripts and outputs: `../work/sim/`.
