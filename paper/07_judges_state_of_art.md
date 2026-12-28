# 07 - How judges for goals that cannot be verified are built today

Search date: 27 December 2026 (machine clock 28 December UTC).
Read status: unless a line says otherwise, each paper below was read **in part** (abstract, results tables, the passages quoted). None was read end to end, and appendices were mostly not checked. "My reading" or "inference" marks my own conclusions.
Notes 01, 02 and 04 already hold several of these papers. They are named here only where the comparison needs them.

Accuracy means "share of pairs where the judge picks the same item as the people". Chance is 50%.

## 0. Short answers

1. There are five families: prompted model, prompted model with examples, rubric judge, trained reward model, and mixes. The 2026 trend is the mix: many small yes/no questions whose **weights are fitted on preference pairs**.
2. On subjective goals, plain prompting of an open model of 8B or less sits near chance to about 60%. Training on in-domain human choices wins in most direct comparisons, usually by 5 to 13 points, but those studies had thousands of labels. For **one person with 100 to 400 labels**, the only thing with repeated support is a small linear model on frozen picture features, and its gain is small (about 2 to 5 points).
3. As a training signal, every single judge type has been fooled in some study. The best result checked by real people combined a human-preference score with rubric checks used only as a **veto**.
4. No paper found names one accepted standard for subjective visual taste. A 2026 survey says a standard benchmark for controlled comparison is still missing.
5. A rubric can be made without Claude in four ways (section 5). The cleanest is the person's own words, copied unchanged.
6. **Correction to note 04:** Molmo 2 was listed as an alternative, "not checked". Its training data contains Claude output. Treat it as out. InternVL 3.5 contains OpenAI output.

## 1. The main families

### (a) General model prompted with instructions

| Paper | Who judged, how many | Result |
|---|---|---|
| [TASTE, 2605.20731](https://arxiv.org/abs/2605.20731), graphic design | 10 professional designers, 9 criteria; target is the majority of 5 | Qwen3-VL 4B / 8B / 32B: 53.0 / 53.9 / 53.6%. Gemma 3 27B 52.8. InternVL3.5-14B 52.5. HPSv2.1 54.3. PickScore 52.2. Nothing above 55; size does not help |
| [WritingPreferenceBench, 2510.14616](https://arxiv.org/abs/2510.14616), creative writing | 1,800 human pairs | 14 prompted judges average 53.9%; best 68.7 (English), 62.7 (Chinese) |
| [AUV-Bench, 2609.34854](https://arxiv.org/abs/2609.34854), web interfaces | 51 professional designers, 1,395 interfaces | GPT-5.4 with the designers' rubric: rank correlation 0.570; more lenient than the designers |
| [DB-3DME, 2606.10142](https://arxiv.org/abs/2606.10142), 3D meshes | 2,619 meshes, human scores 1 to 3 | Geometry score, exact match / correlation: Qwen2.5-VL-7B 0.439 / 0.253; GPT-5 about 0.34 / 0.27; Gemini 2.5 Pro 0.431 / 0.346 |

What fails:
- **Position habit.** In TASTE, Qwen3-VL-4B chose the same side 77.5% of the time after the pair was swapped, and the 8B 67.9%. Always ask in both orders and average.
- **Agreement between AI judges is not evidence.** [2606.18451](https://arxiv.org/abs/2606.18451) found image-to-3D judges agree with each other 83% of the time (kappa 0.66), with no human check.
- **Personas add little**: at most 3 points on humour ([2502.20356](https://arxiv.org/abs/2502.20356)).

### (b) Prompted with a person's or a crowd's examples

Results conflict.
- **Helps.** [2612.05377](https://arxiv.org/abs/2612.05377) (3 December 2026; 58 PAMELA people, 40 rated images each, GPT-5.6-terra): raw rated images in the prompt 61.53%; a written profile made from them 60.30%; a linear direction on frozen features 62.52%. No difference between these three was detectable. The person's own profile beat another person's by 4.96 points [1.12, 8.87] and no profile by 5.09 [1.81, 8.35].
- **Helps a little.** DesignPref (note 01): GPT-5 57.70% to 58.89% with 8 personal examples.
- **Hurts.** [2604.11374](https://arxiv.org/abs/2604.11374): 10 in-context examples gave open models a correlation of .20 to .41, below no examples (.46 to .57). [Auto-Rubric, 2510.17314](https://arxiv.org/abs/2510.17314): five examples lowered a text judge from 81.84 to 79.32.

My reading: large closed models use examples a little; small open models often do not. Small models need this arm tested, not assumed.

### (c) Rubric or checklist judges

| Paper | Who wrote the rubric | Result |
|---|---|---|
| [Rubrics as Rewards, 2507.17746](https://arxiv.org/abs/2507.17746), medicine and science | o3-mini / GPT-4o, from reference answers | Up to 31% relative gain over a plain 1-to-10 score on HealthBench, AI-judged. One fixed rubric for every prompt did worse than prompt-specific ones |
| [RubricBench, 2603.01562](https://arxiv.org/abs/2603.01562) (ACL 2026), 1,147 text pairs, no aesthetics | People vs models | Human rubrics about 85%; model-written high 50s: a gap of about 27 points. More model-written items did not close it |
| [Auto-Rubric, 2510.17314](https://arxiv.org/abs/2510.17314), text | Qwen3-32B, from 70 preference pairs | Qwen3-8B judge 74.37 to 80.91 on RewardBench 2; a reward model trained on 26M pairs 78.20. Rubrics by Qwen3-32B transferred better than those by Claude 4 Sonnet or GPT-4o |
| [Support Vector Rubrics, 2606.08077](https://arxiv.org/abs/2606.08077), text | Mined from preference pairs, then weighted | 82.8 with learned weights, 64.3 with equal weights. **The weights mattered most.** Labels came from an AI judge |
| [Inverse Constitutional AI, 2406.06560](https://arxiv.org/abs/2406.06560), text | Model, from 65 pairs | A person's rules fit that person and did not carry over to another. Few samples, and no held-out test for that part |
| [C2, 2604.13618](https://arxiv.org/abs/2604.13618), text | 8B generator trained from yes/no preferences | Matches rubrics from a model four times larger. Poor rubrics mislead the judge |

What fails: rubrics a model writes for itself with no human choices behind them. [RRD, 2602.05125](https://arxiv.org/abs/2602.05125) reports GPT-4o falling from 55.6% to 42.9% with naive self-written rubrics.
Gap: almost all of this is text with fairly factual quality. Evidence on looks is thin (AutoRubric-T2I below is the main one).

### (d) Trained reward models

| Paper | Labels | Result |
|---|---|---|
| TASTE (as above) | Designer pairs | Small head on **frozen** Qwen3-VL-Embedding-2B: 58.3%; using the difference of the pair: 61.1%. Fine-tuning the encoder with LoRA: 52.8%. One designer against the majority: 74.1% |
| [3DGen-Bench, 2503.21745](https://arxiv.org/abs/2503.21745) | 68,000+ votes, 11,200 3D models | Text-to-3D / image-to-3D: trained CLIP-type score 72.5 / 76.7; trained chat model 67.2 / 73.1; prompted GPT-4V 67.7 / 67.0; PickScore 64.5 (text-to-3D only) |
| DB-3DME (as above) | About 2,095 training meshes | Geometry exact match / correlation: vision-encoder LoRA plus score head 0.618 / 0.594; score head alone on the frozen last token 0.460 / 0.011 |
| [LitBench, 2507.00769](https://arxiv.org/abs/2507.00769), stories | 43,827 pairs | Trained Llama-8B 78%; best prompted 73% (Claude 3.7 Sonnet); small prompted models 58 to 66%. Adding step-by-step reasoning lowered the trained judge to 72% |
| [Z-Reward, 2606.09076](https://arxiv.org/abs/2606.09076), images, Alibaba | Internal human scores, size not found | 27B reasoning teacher 89.6%; 9B student without reasoning 88.6% (own test set) |

Two contradictions to know about:
- **Does a frozen model plus a small head work?** Yes in TASTE, 2604.11374 and DesignPref. No in DB-3DME (correlation 0.011). The failing case used the last token of a *chat* model; the working ones used *embedding* models or pooled features. My reading: use features built for similarity (SigLIP 2, DINOv2, Qwen3-VL-Embedding), not a chat model's last token.
- **Does reasoning first help?** RM-R1-Qwen2.5-7B is quoted at 81.8% on WritingPreferenceBench. Its sister models get 56.8 and 62.5 on the same test, and preferred texts there are much longer (mean 1,450 vs 840 words). Do not cite 81.8 as a family result. LitBench finds reasoning hurts; Z-Reward finds it can be distilled away for one point.

### (e) Mixes: rubric answers with weights fitted on human choices

- **[AutoRubric-T2I, 2605.17602](https://arxiv.org/abs/2605.17602)** (May 2026), the closest match to this project. Gemini 3 Flash writes candidate questions from 256 preference pairs; Qwen3-VL-8B answers each as a probability of "yes"; an L1 logistic regression picks and weights them. MMRB2: 62.5% vs 59.4 for the same model with a plain pairwise prompt. But reward models trained in that domain still win: HPSv3 test 74.0 vs 63.9; PickScore test 70.5 vs 63.2.
- **[AutoMetrics, 2512.17267](https://arxiv.org/abs/2512.17267)**, text: model-written criteria plus a regression on human labels. Better than a plain prompted judge by up to 33.4% in rank correlation. **Gains level off at about 80 to 100 human labels.** A fine-tuned small model with so few labels was far worse (.04 to .08). Code MIT.
- **[LLM-Rubric, 2501.00274](https://arxiv.org/abs/2501.00274)**, dialogue: 9 questions **written by people**, model answers as probabilities, a small network with **separate weights per human judge**, under 750 dialogues. Error halved against the unfitted judge. The authors say correlation is still poor.
- **[Quantitative LLM Judges, 2506.02945](https://arxiv.org/abs/2506.02945)**: a small regression on top of a frozen judge. With 10% of the data it matched or beat fine-tuning on some sets and lost on others.
- **[2606.01034](https://arxiv.org/abs/2606.01034)** (abstract only): with few human labels, simple weighted averaging of several judges had lower error than a richer combination in 16 of 20 cells. Keep the mix simple.

## 2. Head to head: prompting or training, and how many labels

**Average taste (many people)**

| Domain | Labels | Prompted | Trained | Gap |
|---|---|---|---|---|
| Graphic design, TASTE | hundreds of pairs per criterion | 53 to 54 | 61.1 (frozen + head) | about +7 |
| 3D, 3DGen-Bench | 68,000 votes | 67.7 / 67.0 | 72.5 / 76.7 | +5 to +10 |
| 3D geometry, DB-3DME (exact match) | about 2,095 | 43.9 | 61.8 | +18 |
| Stories, LitBench | 43,827 pairs | 73 (best closed), 58 to 66 (small open) | 78 | +5 to +20 |
| Cartoon captions, [2502.20356](https://arxiv.org/abs/2502.20356), easy pairs | 5,580 pairs | 67.3 (GPT-4o) | 82.4 (GPT-4o tuned) | +15 |
| Cartoon captions, hard pairs | same | 53.9 | 63.2 | +9 |
| Text-to-image, HPSv3 test | very large | 63.9 (fitted rubric) | 74.0 | +10 |

**One person's taste**

| Paper | Labels from that person | Result |
|---|---|---|
| 2612.05377, designers within one brief | about 360 pairs | crowd 56.5, personal 58.8; gain +2.3 [0.9, 3.8] |
| 2612.05377, PAMELA photos and pictures | 90 or more rated pictures each (152 people) | crowd 65.6, personal 70.7; gain +5.2 [4.5, 5.9] |
| DesignPref (note 01) | 360 pairs | personal last layer 60.2, pooled 57.5, prompted GPT-5 57.7 |
| 2604.11374 | 100 ratings | linear model on frozen features .57 to .61 (correlation); LoRA .49 to .58 or .03 to .20; a 2B model as good as an 8B |
| 2604.09876 (note 01), new user | 8 pairs | other people's data plus retrieval 62.1; LoRA 58.9; written rubric with GPT-5.2 58.0; direct examples 56.8 |
| [2609.27110](https://arxiv.org/abs/2609.27110) | 10, then 100 ratings | crowd start: .640, .648, .676. Own data only: .325, .606 |

**Learning curves found.** Personal: 2609.27110 above, and 2610.09015 (73.1% at 11 to 20 own pairs, 78.2 at 61 or more; shared model 67.6 to 70.3). Fitted rubric weights: flat after 80 to 100 labels (AutoMetrics, text). Reward used for training: see [2610.02967](https://arxiv.org/abs/2610.02967) below; 10,000 pairs gave almost no gain.
**Not found:** a curve at 100 / 200 / 400 pairs for one person choosing between designs made from the same brief, in 2D or 3D. That is an opening for this project.

My reading: at 100 to 400 pairs from one person, expect 55 to 65% on close pairs, and expect fine-tuning to lose to the small head.

## 3. Judges used as a training signal, then checked by real people

| Study | Judge | What people said |
|---|---|---|
| **[2610.02967](https://arxiv.org/abs/2610.02967)** (Arena / UCLA, October 2026), images | Human-preference score + rubric score + rubric "cheat detectors" as a one-way veto | Live blind voting: FLUX.2-dev 1132.8 to 1202 (+69 Elo); Ideogram 4 1204 to 1224 |
| AutoRubric-T2I | Fitted rubric only | 30 graduate students, 600 choices: picked 44.8% [40.7, 48.9] of the time among 4 (chance 25) |
| Z-Reward | Trained score, four human-defined dimensions | Net +41.3% better-minus-worse over the starting model; 400 prompts, professional raters |
| [POLARIS, 2606.04095](https://arxiv.org/abs/2606.04095), stories | Prompted Gemini 3 Flash with a written rubric | 2 annotators, 60 pairs: 67.5% [55, 80] over the base 9B model |
| [2611.20612](https://arxiv.org/abs/2611.20612), web design, 4B model | Program checks + rubric judges admitted only after matching experts | Experts prefer it 60.0% [55.1, 64.7], N = 400; reward gain and expert gain 0.045 apart |
| PAMELA (note 01) | Personal score | Elo 1065 (own) vs 1016 (untrained). **HPSv3 959 and Q-Align 922: worse than no training** |
| OuroReward, [2610.03423](https://arxiv.org/abs/2610.03423), 3D | Trained 3D score, four dimensions | Plain training was top choice 1 to 5% of the time; training one dimension at a time 56 to 65% (four trained models compared; the untrained model was not in the vote) |

Inside 2610.02967 (AI-judged, not people): preference-only training gave Ideogram a 27 to 33% win rate against its own starting point, so it got worse. A veto beat adding the scores (.635 vs .526). By number of human pairs behind the reward: 10K .537, 100K .607, 500K .611, 5.6M .642.

**Studies of fooling** (the "true" judge here is another AI):
- [2603.12246](https://arxiv.org/abs/2603.12246): judges that do not reason were fooled quickly, and **adding rubrics did not fix it**. A reasoning 4B judge produced about 90% wins in creative writing, but through outputs that also fooled much larger judges.
- [2605.12474](https://arxiv.org/abs/2605.12474): after rubric training, rubric judges preferred the trained model on 85.8% of prompts, while judges without the rubric preferred the *untrained* one on 78.4%. The gain was the rubric's own blind spot.
- [2609.37145](https://arxiv.org/abs/2609.37145): a more accurate judge did not always train a better model. Using the judge only to pick the best of N improved results steadily.
- [2601.03468](https://arxiv.org/abs/2601.03468) and [2312.09244](https://arxiv.org/abs/2312.09244): averaging several reward models reduces fooling but does not remove it.

**Hardest to fool (my conclusion):** a preference score plus separate rubric or program checks used as a veto, with early stopping. No study compares judge types head to head with a real person as the final check, so this ranking is not proven. For $100, best-of-N selection is the low-risk way to use a judge.

## 4. What 2026 papers call the standard way

- Names in use: "LLM-as-a-judge" for prompting; "reward model" (Bradley-Terry) for training on pairs; "rubrics as rewards" or "rubric-guided reinforcement learning" for the newer way.
- The closest thing to a statement of the standard: [A Survey on Rubric-Guided RL for Language Models, 2608.27505](https://arxiv.org/abs/2608.27505) (Findings of EMNLP 2026). It calls learning a reward from human preferences the "dominant paradigm" and rubric-guided training a "paradigm shift". It also says a **standardised benchmark for controlled comparison remains an open need**.
- A second survey, [2606.08625](https://arxiv.org/abs/2606.08625) (June 2026), describes the move from one overall score to structured criteria.
- Benchmarks: RubricBench, WritingPreferenceBench, LitBench, TASTE, MMRB2, 3DGen-Bench, DB-3DME. None compares all five families on one person's taste.

Fair wording for the paper: "the two common baselines are a prompted judge and a reward model trained on preference pairs; rubric judges with fitted weights are the recent alternative."

## 5. Making a rubric without Claude writing it

1. **The person's own words.** The person speaks or types why they chose, on about 30 to 60 pairs. Those phrases become the questions, **copied unchanged**. If Claude tidies the wording, Claude has written part of the rubric. The person or a fixed template turns a phrase into a question.
2. **Published criteria made by people.** TASTE's nine criteria came from interviews with the designers (overall, mood and tone, visual hierarchy, colour harmony, typography, and prompt-match items); data MIT. For 3D, better fitting: 3DGen-Bench's five (geometry plausibility, geometry detail, texture quality, geometry-texture match, prompt match), and DB-3DME's rater rubric (geometry, prompt match; data MIT).
3. **An open model proposes, the person's choices decide.** Show Gemma 4 or Qwen3-VL the person's pairs and picks, let it write 30 to 60 candidate questions, then keep only those the regression supports. Precedent: Qwen3-32B (Auto-Rubric, text). **Not tested at 8B or less on pictures**; published picture work used Gemini 3 Flash. The instruction given to the open model must also be written by the person or taken from a paper.
4. **No words at all.** Define each concept by example pictures: [2603.18108](https://arxiv.org/abs/2603.18108) uses 100 to 200 examples and as many counter-examples per concept, on frozen features, then a sparse weighting. Interpretable part alone vs with a leftover term, rank correlation: 0.697 vs 0.745 (AADB), 0.803 vs 0.877 (PARA). [WIMHF, 2510.26202](https://arxiv.org/abs/2510.26202) finds 32 features automatically and recovers 67% of a reward model's signal on text; a language model is used only to *name* them, so naming could be skipped (inference). Both need more data than one person gives, so concepts would come from public pictures.

Record for every prompt and question who wrote it. That log is what a reviewer will ask for.

## 6. Proposed comparison: five methods and one mix

Same person, same pairs, same rendered views, same held-out split by monster theme, both orders averaged, and a curve at 25 / 50 / 100 / 200 / 400 pairs. (Design is my proposal.)

| # | Method | Model | Words needed | Claude wording needed |
|---|---|---|---|---|
| 1 | Prompted judge, one plain question | Gemma 4 E4B | One question, taken from a published human study or written by the researcher | No |
| 2 | Same, with 8 to 16 of the person's own pairs shown | Gemma 4 E4B | Same question | No |
| 3 | Rubric judge, equal weights | Gemma 4 E4B | Human-made criteria, or the person's own words | No |
| 4 | Small linear head on frozen features, trained on pair differences | SigLIP 2 So400m + DINOv2-L | **None** | No |
| 5 | Fine-tuned model: LoRA on the vision part + score head | Qwen3-VL-4B (or 2B) | None (the score head reads pictures) | No |
| Mix | Rubric answers as probabilities + the score of method 4, into one L1/ridge logistic regression with weights of zero or above | Gemma 4 E4B + method 4 | As method 3 | No |

Notes on the mix: fit the method-4 score out of fold, or the mix will over-trust it. Fit few weights (about 10 to 20 questions for 100 to 400 pairs). When training a generator, use the rubric items as a veto and not as added points.
Expected order at a few hundred pairs (inference): mix about equal to 4, both above 3, then 1 and 2, with 5 unstable. Method 5 may win if thousands of public 3D votes are used first.
Useful controls: another person's judge, a crowd-only judge, and the person re-judging some pairs to give the ceiling.

### Model provenance

| Model | Maker, licence, size | Claude / OpenAI / Google output in training data |
|---|---|---|
| **Gemma 4 E4B / E2B** | Google, Apache-2.0, 8.00B / 5.12B | Google output likely (own teacher model; inference). Synthetic sources not disclosed. No Claude or OpenAI documented ([report 2607.02770](https://arxiv.org/abs/2607.02770)) |
| **SigLIP 2 So400m** | Google, Apache-2.0, 1.14B | No chat-model output documented |
| **DINOv2-L** | Meta, Apache-2.0 | Pictures only, no text |
| **Qwen3-VL 2B / 4B / 8B** | Alibaba, Apache-2.0, 2.13B / 4.44B / 8.77B | "Open-source and proprietary sources", not itemised. None *documented*, which is not the same as none. Released October 2025. The 8B is over the 8B limit |
| Qwen3-VL-Embedding-2B | Alibaba, Apache-2.0, 2.13B | Same doubt as Qwen3-VL |
| InternVL 3.5 4B / 8B | Shanghai AI Lab, Apache-2.0, 4.73B / 8.53B | **OpenAI output: yes**, through inherited sets such as ShareGPT4V, ShareGPT4o and ALLaVA. No Claude documented |
| **Molmo 2 4B / 8B / O-7B** | Ai2, Apache-2.0, 4.85B / 8.66B / 7.76B | **Claude output: yes. Out.** The paper ([2601.10611](https://arxiv.org/abs/2601.10611)) says no distillation from closed models, yet also says first-draft answers came from Claude Sonnet 4.5. Ai2's data cards name Claude Sonnet, GPT-4.1 and GPT-5 |
| Molmo 1 | Ai2 | Its [PixMo-docs](https://huggingface.co/datasets/allenai/pixmo-docs) and ask-model-anything cards also name Claude. **Out** |
| LLaVA-OneVision-1.5 4B | LMMs-Lab, Apache-2.0, 4.74B | Not established |

If Google output must also be excluded, no chat model checked here is documented as clean. Method 4 is the only one that avoids chat-model output altogether.

## 7. What could not be checked

- What is really inside the Qwen3-VL and Gemma 4 training data beyond what the makers say.
- Size of Z-Reward's human data, and its weights and licence.
- AutoRubric-T2I's code licence: no licence file was reachable.
- Exact percentages of the people's vote in RubricRL ([2511.20651](https://arxiv.org/abs/2511.20651)); they appear only in a figure.
- Whether any 2026 paper tests a rubric written by an open model of 8B or less on pictures or 3D. None was found.
- Two further survey-type preprints on preprints.org were seen only as search snippets and are not used.
