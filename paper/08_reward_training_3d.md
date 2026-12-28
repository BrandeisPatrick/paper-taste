# Has anyone used a judge to train a model that makes 3D models?

Read-only literature search. Searches run 27-28 December 2026 (UTC). No model was run, nothing was rented or uploaded. This extends section 2.4 of `02_reward_training.md` and corrects one point there (marked **CORRECTION**).

**How far each paper was read.** *Full* = main text end to end. *Part* = method, results tables and compute lines. *Abstract* = nothing else. "My calculation" and "my inference" mark things no paper states. GPU-h = graphics-card hours (cards x wall-clock hours).

---

## 1. Short answer

1. **Yes, many times.** At least 15 works train or steer a 3D generator with a judge. Most use population taste, a geometry formula or a closed commercial model as the judge.
2. **One has already used a single person's choices: [Moore et al. 2606.27305](https://arxiv.org/abs/2606.27305), 25 June 2026.** One annotator (the lead researcher) ranked 3D faces; 4,346 best-versus-worst pairs trained a judge; the judge fine-tuned a 3D face generator, all runnable on one RTX 4090 (their code page); 17 outside people preferred the tuned shape 74.4% of the time (20.7% the original, 4.9% neither). The full claim in file 02 (weights trained on one person's judge, **and** that same person rating the result blind against untrained, best-of-N and other-person versions) still stands. Any shorter version, such as "first to train a generator on one person's taste", is now false. This paper must be cited as the nearest earlier work.
3. **The signal was real there because the drafts differed a lot.** Pairs were the best and worst of a batch of 2-6, and many drafts were visibly broken. That is repair of defects more than taste.
4. **The null result 2606.20364 shows less than it says.** Its 0.00 scores do not mean the base was preferred, its test had about a 17% chance of detecting its own 65% target, and its training pairs taught the model something it already did. Section 6.
5. **Nobody has published a head-to-head of a prompted and a trained judge as the training signal for 3D with people as the final check**, nor best-of-N against training for 3D, nor another person's judge as a control.

---

## 2. Table of works

### 2.1 Native 3D generators, weights trained

| Work, read | Generator | Judge | Data | Method | Compute | Who checked | Result |
|---|---|---|---|---|---|---|---|
| **[Moore et al. 2606.27305](https://arxiv.org/abs/2606.27305)** Jun 2026, part (method, results, limits) | EG3D face GAN | **Trained on ONE person's rankings**; reads the 3D density field | 4,346 pairs (3,042 train / 652 / 652) | Reward gradient added to the GAN loss, plus a pull toward the old shape; 20,000 images shown | "End-to-end runnable on a single RTX 4090" (code page); hours not found | **17 people x 40 shapes = 680 answers** | Tuned 74.4%, original 20.7%, neither 4.9%. FID worsened 4.09 to 6.66 (5.34 with no reward) |
| [Judging to Improve 2606.20364](https://arxiv.org/abs/2606.20364) Jun 2026, full | TRELLIS (image to 3D), furniture | Prompted Qwen2.5-VL-7B to train; prompted InternVL3-8B to test | Number of training pairs **not stated** | LoRA: SFT, DPO, ORPO; image-feature adapter | "H100-class"; hours not stated | AI only, **8 objects** | Best 0.50, target 0.65. Null |
| [OuroReward 2610.03423](https://arxiv.org/abs/2610.03423) Oct 2026, part | TRELLIS-base, Hunyuan3D-2.1 | Trained on human ratings (HyperScore, Rank2Score) | 8,000 prompts (GPT-5.6 rewritten) | DiffusionNFT or GRPO, LoRA r32, 150 steps, 8 drafts per prompt | 8 RTX 4090; hours not stated | People: 300 prompts x 10 raters | Its version first choice 62-65% on TRELLIS; plain DiffusionNFT 2-3%. **The untrained model was not in the vote** |
| [Hybrid3D-RL 2612.12430](https://arxiv.org/abs/2612.12430) Dec 2026, part | 4B image-to-3D shape model on Hunyuan3D-2.1 | Geometry judge trained on automatic pairs (mesh compressed more or less) + image-match program | Half private meshes | Flow-GRPO type | 768 GPU-h (from file 02) | **24 people** | 82.9% (67.5-94.2) prefer it on geometry, 71.7% (54.6-85.8) on match. Offline DPO barely moved the scores (Uni3D .3657 to .3669; theirs .3730) |
| [Flow3D-Pro / DHO 2610.01233](https://arxiv.org/abs/2610.01233) Oct 2026, part | Hunyuan3D-2.1 | **Prompted Gemini 3.1 Pro**, score 1-5 from six views | 1,000 images, 5,000 meshes for SFT | New method against GRPO, DPO, NFT; 5,000 steps, 8 drafts | 32 H20 (28 make drafts, 4 train); hours not stated | "Technical art experts" rank six versions; 200 images; number of experts not found | Rank score 0-5 (stage I): base 0.60, SFT 1.93, DPO 2.36, GRPO 3.02, NFT 3.07, DHO 4.02 |
| [Flow3D-OPD 2609.07137](https://arxiv.org/abs/2609.07137) Sep 2026, part | Hunyuan3D-2.1 (3B) | **Prompted Gemini-3-Flash** with tools | not noted | Online DPO, three specialists merged into one | 16 H20, 5,000 steps per stage | GPT-5.5 and people (ranking) | GPT-5.5: tuned wins 51.4%, base wins 9.9%, rest ties. Human rank 4.40 against 3.56 for plain DPO; no base row for people |
| [DreamCharacter-1 2607.07817](https://arxiv.org/abs/2607.07817) Jul 2026, part | An unnamed 3D foundation model | Human choices + geometry formulas + tuned model judges | Not given | Preference tuning, several goals | Not given | People, average score chart | Product report; not reproducible |
| [Are We Ready for RL in Text-to-3D (AR3D-R1) 2512.10949](https://arxiv.org/abs/2512.10949) CVPR 2026, part | ShapeLLM-Omni 7B (writes 3D as tokens) | Mix: HPSv2.1 and UnifiedReward (trained on people's image choices) + prompted Qwen2.5-VL-7B | 8,400 captions | GRPO variants, 8 drafts, 1,200 steps | 8 GPUs, type and hours not found | **No people found.** CLIP and image-distance scores | CLIP 22.7 to 29.3 on Toys4K, 19.8 to 28.5 on their hard set |
| [Nabla-R2D3 2506.15684](https://arxiv.org/abs/2506.15684) 2025, part | DiffSplat, GaussianCube (small splat models) | Image judges: LAION aesthetic, HPSv2; normal-map consistency | G-Objaverse prompts | Reward gradient, LoRA r8-16 | **Two V100 or RTX 3090, under a day = at most 48 GPU-h** | No people | Aesthetic 4.81 to 6.02 (DiffSplat-SD1.5), but image distance FID 68 to 155. Rivals reached 6.1-6.4 with FID about 396 |
| [DSO 2503.22677](https://arxiv.org/abs/2503.22677) ICCV 2025, part | TRELLIS image | **Physics program** (does it fall over) | 13,000 objects x 6 views x 4 drafts = 312,000 meshes | DPO 8,000 steps; DRO 4,000 steps; LoRA r64 | 4 A100 to train (hours not stated); about 870 A100-h to make the drafts at 10 s each (my calculation) | Program, 65 objects x 12 views | Stable 85.1% to 95.1% (DPO), 99.0% (DRO), geometry not worse. **1/16 of the data (19,200 meshes) worked about as well; 1/64 (about 4,900) made the model collapse** |
| [SEG 2511.16434](https://arxiv.org/abs/2511.16434) Nov 2025, part | TRELLIS-text-XL | **Printability formula** (support material) | 9,840 prompts x 10 drafts | DPO with a margin for how different the drafts are; LoRA r64, 50,000 steps | 8 A100 40 GB; hours not found | Program | Support volume 0.343 to 0.176; plain DPO only 0.310; **DRO broke the model (5.999)** |
| [DeepMesh 2503.15265](https://arxiv.org/abs/2503.15265) 2025, part | Mesh-writing transformer | People's choices after a geometry filter | 5,000 pairs | DPO | not found | User study (size not noted) | Mixed measure, small geometric gains |
| [Mesh-RFT 2505.16761](https://arxiv.org/abs/2505.16761), [Mesh-Pro 2603.00526](https://arxiv.org/abs/2603.00526), part | Mesh-writing transformers | Geometry formulas (holes, edge flow) | - | Masked DPO; online ranking method | 64 H20 x 8 h = 512 GPU-h; Mesh-Pro one day on a cluster | Art experts rank | Better than rivals; topology, not looks |
| [Circular-DPO, CVPR 2026](https://cvpr.thecvf.com/virtual/2026/poster/38192), **abstract only** | "Multi-stage" 3D generator (file 02 says TRELLIS; the abstract does not name it) | not known | not known | DPO on the last stage, then its outputs make pairs for the first stage; weights reliable pairs more | not known | not known | "Better alignment", no number seen. The CVF site returned 403; no arXiv copy found |

### 2.2 One object at a time, or image models used for 3D (no reusable 3D generator is trained)

| Work, read | What is optimised | Judge | Numbers |
|---|---|---|---|
| [DreamReward / Reward3D 2403.14613](https://arxiv.org/abs/2403.14613), part | One NeRF per prompt | Trained: 25,304 pairs, 2,530 prompts | People score it above five older methods on a 1-6 scale. The dataset authors first dropped about half the prompts because the drafts had collapsed |
| [3DGen-Bench 2503.21745](https://arxiv.org/abs/2503.21745), part | MVDream per prompt with 3DGen-Score | Trained: 68,000 votes, 56,000 scores, 47 paid annotators, about $4,700 | Pictures only for the training use, no numbers. Too high a reward weight "shows signs of collapse" |
| [DreamDPO 2502.04370](https://arxiv.org/abs/2502.04370), part | One NeRF per prompt | HPSv2/ImageReward type, or prompted Qwen-VL | About 2 h per object on one RTX A6000 |
| [DreamCS 2506.09814](https://arxiv.org/abs/2506.09814), part | One mesh per prompt | 3D-reading judge, 30,000 meshes scored by an AI then checked by people | Two-faced objects: 52% base, 44% with an image judge, 30% with the 3D judge (60 prompts). People, plausibility: 2.87 / 3.15 / 3.72 |
| [PSD 2603.01594](https://arxiv.org/abs/2603.01594), part | Per object | Image judges | 23-24 people; one to several hours per object |
| [VLM3D 2511.14271](https://arxiv.org/abs/2511.14271), part | Per object, or steering a ready 3D model at draw time | Prompted Qwen2.5-VL-7B, "yes/no" probability as a gradient | 2.2 h per object, or about 60 s when steering; tested by GPT-4o-mini |
| [Carve3D 2312.13980](https://arxiv.org/abs/2312.13980), part | Multi-view image model (SDXL based) | Consistency program | 48 A100; 15 people, 68.3% find it more consistent |
| [Texture rewards 2506.18331](https://arxiv.org/abs/2506.18331), part | Texture painter (SD based) | Hand-written differentiable formulas | **LoRA + checkpointing 20 GB peak, 40 s per step**, 0.8M trained numbers. 40 people x 11 pairs: 89-98% prefer it. Very few items (2-3 per reward), so not a wide test |

MVReward (AAAI 2025) was only seen in search snippets: a judge plus a tuning method for multi-view image models, not a 3D generator.

### 2.3 Models that write 3D as code

| Work, read | Model | Judge | Numbers | Can we use it? |
|---|---|---|---|---|
| **[Dust 2612.20963](https://arxiv.org/abs/2612.20963)** 13 Dec 2026, part | Qwen3.5 2B, 4B, 9B writing "Sand3D" Python for Blender | Programs (does it build, right size, parts attached, shape and picture match) + frozen prompted Qwen3.5-9B when only text is given | 3,956 GPU-h for all: 4B = 545 (SFT) + 832 (RL). Valid programs near 0 before SFT, about two thirds after, nearly all after RL. No human vote found | Teaching data: **no**. All 116,151 programs were "written by a frontier LLM agent" that is not named. Weights CC BY-NC, trained on that data: testing only |
| [CADFusion 2501.19054](https://arxiv.org/abs/2501.19054), abstract + method | Text to CAD | AI image judge scores make DPO pairs | Not extracted | Closest to "prompted judge trains 3D code" |
| [cadrille 2505.22914](https://arxiv.org/abs/2505.22914), [CAD-Coder 2505.19713](https://arxiv.org/abs/2505.19713), [ConCAD 2609.34494](https://arxiv.org/abs/2609.34494) | CAD code | Geometry programs | see file 02 / abstract only | Checkable goal, not taste |
| [BlenderFORGE 2611.10768](https://arxiv.org/abs/2611.10768) Nov 2026, abstract + parts | Qwen3-VL-8B, Qwen3.5-9B editing Blender scenes | Program compares scene state | Better on all four edit types | Checkable goal; its teacher runs come from another model (not identified here) |

**I found no work that trains a three.js writer with a taste judge, and none for part-based generators.** Search coverage for these two is thin: arXiv's search service refused several queries (error 429).

---

## 3. What went wrong, how it was seen, what helped

| Problem | Evidence in 3D | How they noticed | What helped |
|---|---|---|---|
| **Fooling the judge** | OuroReward: plain GRPO raised HyperScore 3.47 to 3.78 while Rank2Score fell 3.71 to 3.70 and CLIP fell. On Hunyuan, a prompted Qwen3-VL-8B score fell 6.90 to 6.59 | Judges **not** used in training | One goal at a time in a set order; choosing prompts |
| | Nabla: rivals gained 1.3-1.6 aesthetic points while FID went from 68 to about 396 | FID and prompt match beside reward | Stop early, low-rank update, a method that keeps the old model's range |
| | Dust: adding **loose floating parts** raised shape score and picture score | Looking at outputs in development | Floating parts cannot earn score |
| **Trained too long** | DSO with DRO: best at 4,000 steps; at 5,000 stability stayed 98.7% while shape error doubled (.0440 to .0853). AR3D: 2x steps +0.9, 3x steps worse | A shape measure **outside** the reward | Fixed stop; save many checkpoints |
| | DSO again: trained too long, the model "cheats" by adding a **flat slab under the object** so it cannot fall | Looking at outputs, shape error | Stop early |
| **Method collapse** | DRO was best in DSO and destroyed the model in SEG (support 0.34 to 6.0, CLIP 22.1 to 20.5). DPO with a strong setting diverged in 2606.20364 | Loss and geometry checks | DPO with a margin for how different the drafts are. **Do not assume DRO/KTO is safe** |
| **All shapes alike** | Little measured. Moore: FID 4.09 to 6.66, and good and poor starts end at almost the same score (slope 0.33). Their check: 93-98% of shapes stayed nearer their own start than the average face | Compare with the average shape | Pull toward the old shape; cap on the reward |
| **Good from one view only** | Two-faced objects: 52% base, 44% with an image judge, 30% with a 3D-reading judge (DreamCS). Nabla: direct image gradient (DRaFT) gave severe two-faced shapes. Moore: **single-view depth judge = chance (0.50), three views 0.74, full 3D 0.91** | Turntable video, count of two-faced objects | Several views; normal maps; judge that sees 3D |
| | AR3D scores each view and keeps the **maximum**, which rewards one good side (my inference) | - | Use mean or worst view (my proposal) |
| **Bright or odd texture** | Texture work: colours over-saturate without a brake; repeated pattern artefacts appear | Side-by-side pictures | Colour term, limit on LoRA size |
| **Drafts nearly equal** | 2606.20364: 15 of 16 same-model pairs flipped when the order was swapped. Flow3D-OPD: noisy sampling makes drafts differ more and gives better training pairs | Swap test | Noisy sampling; best against worst of many; margin or weight by gap; more varied inputs |
| **Order effect in the judge** | Seven pictures at once: Qwen2.5-VL answered by position 100% of the time | Swap test | Two pictures only, both orders, drop disagreements |
| **Broken geometry hidden** | Splat renders make holes look clean (2606.20364) | Normal-map renders | Show a four-view normal-map grid |
| **Judge tied to one generator** | Moore: the judge's score range shrank about 22-fold on another face generator | Test on other models | Retrain the judge on the target model's own drafts |

A useful warning from 2D code ([2612.02434](https://arxiv.org/abs/2612.02434), Dec 2026, part): on 510 pairs, the judge that agreed least with people trained a better model than one that agreed more. **Agreement with people does not alone predict usefulness as a reward**; how well scores are spread matters too.

---

## 4. One person's taste, prompted against trained, and what is open

**One person: one paper.** Moore et al. tried several raters first; that attempt "did not converge to a stable preference", so they used the main researcher alone. Limits, compared with our plan:

- The goal was mostly clean geometry (nose, sides of the face), not style or design.
- One narrow class (faces), an older generator type, no text or image input.
- **The person whose choices were used did not judge the result.** Outsiders did. So it shows that defects one person dislikes are disliked by others; it does not show personal taste was captured.
- The human vote compared tuned with untrained only. No best-of-N, no other person's judge, and the no-reward control was scored by FID and reward, not by people.
- I did not find a statement that the raters were blind to which was which.
- 4,346 rankings is far more than a few hundred.

**Prompted against trained judges, as judges.** Trained wins, by modest amounts on pairs and large ones on geometry:

| Test | Prompted | Trained |
|---|---|---|
| [3DGen-Bench](https://arxiv.org/abs/2503.21745) agreement with people, text to 3D | GPT-4V 0.677 | 3DGen-Score 0.725 |
| same, image to 3D | GPT-4V 0.670 | 0.767 |
| same, unseen generator (InstantMesh) | 0.763 | 0.780 |
| same, general image judges | HPSv2.1 0.505, LAION aesthetic 0.535 | - |
| [DB-3DME 2606.10142](https://arxiv.org/abs/2606.10142) (Jun 2026, part), geometry score exactly right | GPT-5-high 0.340, Gemini-2.5-pro 0.431, Qwen2.5-VL-7B 0.439 | Same Qwen, tuned: **0.618** (correlation 0.25 to 0.59) |
| same, match to the prompt | GPT-5-high 0.679 | 0.695 |

Those pairs mix different generators, so they are easier than pairs from one model.

**As training signals.** Only AR3D compares both inside one 3D training study: trained image judges beat prompted Qwen by 0.4 CLIP points for looks and prompt match, while prompted Qwen helped for 3D consistency (+0.6). Scored by CLIP, not people.

**Still open** (as far as I found):
1. One person's choices train the judge, and **the same person** rates the outcome blind.
2. Own judge against another person's judge, with the same training.
3. Training against best-of-N with the same judge, for 3D, with people as the check.
4. Prompted against trained judge as the reward for 3D, with people as the check.
5. A goal of style or design in a native text/image-to-3D model, where the drafts are all technically fine.
6. How many choices are needed. Published: 4,346 to 25,000 pairs. No curve at 100-1,000 in 3D.
7. Creatures or game monsters as a class.

---

## 5. Smallest recipes that worked, code and checkpoints

| Recipe | Model and update | Memory | Hours | Objects | People say it worked? |
|---|---|---|---|---|---|
| **Moore (EG3D)** | GAN, reward gradient | One 24 GB card (code page) | not found | 4,346 rankings; 20,000 images shown | **Yes, 74.4%** |
| Nabla-R2D3 | Small splat models, LoRA r8-16 | Two V100 or RTX 3090 | at most 48 GPU-h | prompts only | Not tested |
| Texture rewards | SD LoRA, 0.8M numbers | 20 GB | 40 s per step; steps not noted | few | Yes, but tiny item set and formula goals |
| OuroReward | TRELLIS-base LoRA r32, 150 steps | 8 x 24 GB | not stated | 8,000 prompts; at most 9,600 drafts if batch 8 is the total number of prompts per step (my reading) | Only against other tuned versions |
| DSO, reduced data | TRELLIS LoRA r64, up to 8,000 steps (DPO) | 4 x A100 80 GB | about 53 GPU-h of drafts (my calculation) + training, not stated | **19,200 meshes**; 4,900 failed | Program only |
| DSO, full | same | same | about 870 GPU-h of drafts + training | 312,000 | Program only |

**Smallest with human proof: Moore.** **Smallest on a modern native 3D model without human proof: Nabla-R2D3.** For TRELLIS I found no published single-card success. **DSO gives the only size curve: 19,200 drafts enough, about 4,900 too few, for a clean yes/no goal.** At 10 s per mesh on an A100, 19,200 drafts take about 53 hours, or $111 at the $2.09 per hour in file 02, before any training (my calculation). That is over the whole budget, and taste is a noisier goal than "falls over". Fewer steps per draft, or a faster generator, would lower it.

**Code, licences, checkpoints** (checked on GitHub and Hugging Face, 27-28 Dec 2026)

| Item | Licence seen | Public weights to test without training | Problem |
|---|---|---|---|
| [DSO code](https://github.com/RuiningLi/dso), [weights](https://huggingface.co/rayli/DSO-finetuned-TRELLIS) | **None stated** in either place | **Yes: `dpo-8000iters`, `dro-4000iters`** for TRELLIS | Ask the authors before reuse |
| [TRELLIS](https://github.com/microsoft/TRELLIS) (Microsoft) | MIT | Yes (base) | Base for the DSO comparison |
| [3DGen-R1 / AR3D](https://github.com/Ivan-Tang-3D/3DGen-R1) | Weights Apache-2.0 on the card; code repository has no licence file | **Yes, the one-step version**; base ShapeLLM-Omni 7B (MIT) also public | Rewards HPSv2 (Apache-2.0) and UnifiedReward (MIT); origin of UnifiedReward's training labels not checked |
| [Moore, eg3d-rlhf-geometry](https://github.com/apmoore499/eg3d-rlhf-geometry) | NVIDIA source licence, **non-commercial research** | **Yes: tuned generator, judge, ranking data** | Full training needs the original face photos, which they cannot share |
| [Nabla-R2D3](https://github.com/nabla-R2D3/nabla-R2D3) | MIT; base DiffSplat MIT | Tuned weights: not found | LAION aesthetic judge licence not checked |
| [3DGen-Score](https://huggingface.co/3DTopia/3dgen-score-mvclip-v1) | MIT | Judge weights yes | Human votes; the data set needs an access request; which generators made its 3D items matters for our rule and was not checked |
| [Reward3D](https://huggingface.co/yejunliang23/Reward3D) | MIT | Judge weights yes | Human labels on MVDream outputs |
| [HyperScore](https://github.com/zhangyujie-1998/HyperScore), MVReward, DreamDPO code | No licence file | - | Do not build on them without permission |
| Hunyuan-based (Hybrid3D-RL, Flow3D-OPD, Flow3D-Pro) | Tencent terms | not searched | Out under our rule; the last two also trained on Gemini scores. Public weights not searched |
| [Dust 9B](https://huggingface.co/Sandflow/dust-research-v1-9b), [Sand3D programs](https://huggingface.co/datasets/Sandflow/sand3d-objaverse) | CC BY-NC weights; CC BY data; Apache-2.0 language | Yes | Programs written by an unnamed frontier model: **not for training**. The Sand3D *language* itself is usable |

**A no-training test is possible now:** draw the same images with TRELLIS and TRELLIS+DSO, and the same prompts with ShapeLLM-Omni and 3DGen-R1. Ask the person and the judge blind. It shows (a) whether a known reward-trained change is visible to a person, and (b) whether our judge sees it. DSO is a real contrast: its goal is "does not fall over", not looks.

---

## 6. What the null result 2606.20364 really shows

**What they did.** TRELLIS, furniture images it was trained on. Six light methods. Scores on 8 held-out objects by a prompted model, with answers dropped when they changed with order. No people.

**Problems, most serious first**

1. **0.00 is not "the base won".** On clean inputs the paper says tuned against base "both flip", and that the tuned outputs were "essentially identical to base". Flipped answers are not counted as wins, so identical outputs give 0.00, not 0.50. The table does not show wins, losses and dropped pairs separately. The honest reading is **"no difference the judge could see"** (my inference from their text). The "rise" 0.125, 0.25, 0.50 is 1, 2 and 4 objects of 8, and could partly be a rise in how often the judge gave a steady answer.
2. **Far too few objects.** 4 of 8 has a 95% range of 16-84%; 0 of 8 allows up to 37%. With 8 objects, a true 65% win rate is detected about 17% of the time, and 7 of 8 wins are needed (my calculations, exact one-sided 5% test).
3. **The training pairs could not teach improvement.** Drafts from the same model gave no usable order, so they made pairs of a full 25-step draft against a crippled 2-step draft. The stated aim was for normal-setting drafts to approach full-setting ones, but most of the contrast sits in the crippled loser. The lesson was mainly "do not look like a 2-step draft", which the base already followed at normal settings (my inference). The 0.89 judge accuracy is for this easy contrast.
4. **"No learnable preference" is about the judge, not the drafts.** It rests on 16 pairs and one prompted 7B judge. A judge guessing at random would flip about half the time. **94% flips means it was answering by position**, not by quality. The paper's own reading (no gap gives a flip rate near 1.0) is wrong on this point. A person might still have had clear choices; nobody asked one. **CORRECTION to file 02**, which said "there was nothing to learn".
5. **The update did not reach the output.** Geometry change was 0.00 for most methods although training loss fell. DSO moved the same generator with r64 LoRA, 4,000-8,000 steps and as few as 19,200 drafts, so "TRELLIS cannot be tuned by light methods" is not supported. This paper gives no pair count and no step count, so I cannot say how much smaller it was.
6. **Easy inputs.** Furniture renders from the kind of data the base was trained on leave little room.

**What it does show, and we should keep:** swap every pair; show two pictures, not seven; use normal maps as well as colour; test with a different judge; check that the judge can order same-model drafts **before** training.

### A better small test

| Step | Do this | Stop if |
|---|---|---|
| 1. Is there room? | 30 monster prompts x 8 drafts, one open generator. The person picks best and worst, blind; 60 pairs are repeated later in the other order | The person agrees with himself or herself below about 70% |
| 2. Does the judge see it? | Trained and prompted judge on held-out **same-prompt** pairs, both orders. Report right / wrong / unstable separately | Trained judge under 60%, or its lower limit touches 50% |
| 3. Does choosing help? | Person: judge's best of 8 against a random draft, 100-160 prompts | Under 58% (rule from file 02) |
| 4. Can training move the model at all? | Same recipe with an easy program goal first, for example "taller" or "fewer loose parts" | Output does not change: fix the recipe, not the judge |
| 5. Train | Real pairs: person's or judge's best against worst of 8, weighted by gap. Not "good against sabotaged" | Shape check outside the reward gets worse |
| 6. Final vote | **160 or more separate prompts** detect 60% with 81% power; 100 detect 65% with 91%; 60 detect 65% with 75% (my calculation; one answer per prompt, exact one-sided 5% test). Arms: untrained, best-of-8, trained, trained on shuffled labels. Ties recorded | - |

Step 4 is what the null paper lacked: without it, a flat result cannot be blamed on the taste signal.

**Advice for the plan** (my view). A native 3D weight-training run stays a poor first use of $100. The cheap, new and defensible order is: judge test, best-of-N with the person's blind vote, then, only if both pass, one small LoRA run on a generator with an open licence, with the "easy goal" check first.

---

## 7. Not checked

- Circular-DPO's paper (site refused access; no arXiv copy found), MVReward's full text, CADFusion's and ConCAD's numbers, all supplements unless named.
- Hours for Moore, OuroReward, DSO's training phase, DHO, AR3D, SEG. Where a table says "not found", I searched the text for card and hour words and did not see it.
- What data or AI output is inside the pretraining of TRELLIS, DiffSplat, ShapeLLM-Omni, EG3D, UnifiedReward, HPSv2 and the 3DGen-Bench items.
- arXiv searches for texture, Blender and three.js reinforcement learning were cut short by rate limits, so newer work may be missing. "Nobody has" in this file means "I did not find".
