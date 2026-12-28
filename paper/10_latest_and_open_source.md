# Latest and most promising methods, and what is open source
Search of 28 December 2026. Asked for by Pat. Licences read in the repositories themselves (default branch) unless marked.

## Answer
1. **One person's taste, few answers: learn many people first, then adjust with that person's picks.**
   - [2604.09876](https://arxiv.org/abs/2604.09876) (v2, 14 Sep 2026): 20 people judged the same 600 pairs of app screens. 12 new people then compared four pipelines: 60.35% wins for this method, 50.9% for a prompted judge given the person's own words, 47.5% for generation from those words, 41.25% for the plain generator. Real people judged. Offline, 8 own choices added only 0.93 points: the shared start does most of the work. No code link found.
   - [Undertone-P, 2609.27110](https://arxiv.org/abs/2609.27110) (v3, 2 Dec 2026): frozen open models, a prior over raters, one closed-form update. Rank correlation .640 with no own ratings, .648 with 10, .676 with 100 (best earlier: .581 with 10, .620 with 100). On artworks 100 own ratings add .206. Its stated limit: the prior needs many raters of similar images. No code link found.
   - [PAT, 2610.09015](https://arxiv.org/abs/2610.09015) (6 Oct 2026): 77 to 78% on held-out choices of 631 users. Its 63% win rate comes from an AI judge, not people. No code link found.
2. **Training a generator on taste: preference score plus checklist scores, with cheat detectors.** [2610.02967](https://arxiv.org/abs/2610.02967) (19 Oct 2026), +69 rating points in blind public voting. Pictures. Data subset [Arena-T2I-Training](https://huggingface.co/datasets/lmarena-ai/Arena-T2I-Training): no licence tag. In text, [RcRL, 2611.06244](https://arxiv.org/abs/2611.06244) (4 Nov 2026) keeps changing the checklist during training: 70.5% human win rate over the base model in creative writing. No code link found.
3. **3D: training on taste stays rare.** Closest: Moore et al., [2606.27305](https://arxiv.org/abs/2606.27305) (one researcher's rankings of 3D faces, 74.4% preferred by 17 outside people; details in 08; December 2026 works there too, all with rule or model judges). New here: [ECCV 2026 poster](https://eccv.ecva.net/virtual/2026/poster/5670), Hunyuan3D-2 tuned on 8 A100 cards with a rule-based oracle (closed, smooth, enough faces), 90 people, 60% of votes against CLAY, not against its own base model. So the "preference" there is rules. Read in part.

## Open source
| Item | Code licence | Last change | Learned from | For this project |
|---|---|---|---|---|
| [Auto-Rubric as Reward](https://github.com/OpenEnvision/AutoRubric-as-Reward) (2605.08354) | Apache 2.0 | 25 Sep 2026 | Open model writes criteria from example choices; Qwen3-VL-8B gains 3.0 to 6.3 points | Usable idea for judges 2 and 3 |
| [RubricRM](https://github.com/zijiankan/RubricRM) (2608.26956), 4B and 9B | Weights Apache 2.0 (4B card); code no licence file | 28 Aug 2026 | Reasoning written by Gemini 3.1 Pro | Test only |
| [UnifiedReward-Flex](https://github.com/CodeGoat24/UnifiedReward) (2602.02380), 2B to 32B | MIT | 9 Dec 2026 | 90K reasoning texts by GPT-5.2 | Test only |
| [AutoRubric-T2I](https://github.com/johnsonkao0213/AutoRubric-T2I) (2605.17602) | No licence file | 8 Jun 2026 | Gemini writes criteria | Idea only |
| [TRELLIS.2](https://github.com/microsoft/TRELLIS.2) + [LoRA kit](https://github.com/suvadityamuk/trellis2-finetuning) | MIT, MIT | 5 Jun, 30 Nov 2026 | Example shapes, not better/worse pairs | Newer and sharper, picture to 3D. Needs DINOv3, behind Meta's terms: Pat's yes. Measured 7.2 h + 3.6 h on an A100 80 GB |
| [DSO](https://github.com/RuiningLi/dso) | None stated | see 08 | Better/worse pairs | Only code that trains TRELLIS this way. We write our own from the formula |
| [3DGen-R1](https://github.com/Ivan-Tang-3D/3DGen-R1) | Code no licence file | 28 Feb 2026 | Mixed judges | Idea only |
| [CHERRL](https://github.com/THUAIS-Lab/CHERRL) (2606.04923) | Apache 2.0 | 21 Nov 2026 | Text | Test bed for judges being fooled |

## What this changes
The plan holds. One suggested change, **not yet checked by critics and not in the plan**: judge 5 gets a second possible starting point, learned from many separate people instead of the average crowd vote. The choice between the two starts is made on the learning picks. No extra money or taps.
- Data: LAPIS, 567 raters of artworks, non-commercial licence (Pat must accept). PAMELA is not clean (see 03). No 3D set with known rater identities was confirmed.
- Risk: artworks are not clay monsters, and Undertone-P says its prior needs similar images. It may add nothing.

## Not checked
Circular-DPO (CVPR 2026): site refused (403). The ECCV PDF was read in part; its file ended early. Undertone, PAT, 2604.09876, RubricRM, ARR, RcRL: relevant sections only. No code was run.
