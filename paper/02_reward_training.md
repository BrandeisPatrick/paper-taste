# Question 2: a personal preference judge as a training reward

> Written for an earlier plan (pictures, monsters). Facts and links still hold, advice may be outdated. The valid rules are in `plan/`; above all, old Mythos ratings never teach anything.

Read-only literature review, 27 December 2026. No model was run, nothing was rented, uploaded or posted.

**Status words.** *Full* = main text read end to end (appendices only where stated). *Part* = results tables and the passages used here. *Abstract/snippet* = nothing beyond that. "My calculation" marks numbers that are not in any paper.

---

## 1. Short answer

1. **Do not train yet.** The pilot judge is at chance (31/62, 33/62, 29/62). A judge at 53% within-prompt accuracy moves the win rate of best-of-8 to about 54% at most (section 3.3, my calculation). No reward method can use a signal that is not there.
2. **Best-of-N with the same judge is the first experiment and the baseline that must be beaten.** For preference-type quality the best 2026 evidence shows best-of-16 and RL roughly level; RL wins clearly only on checkable skills such as object position.
3. **Most feasible allowed route:** a LoRA on an open text-to-image model making monster pictures. Primary: **FLUX.2-klein-base-4B** (Black Forest Labs, Apache-2.0, 3.9B). Cheaper fallback: **SANA1.5-1.6B** (NVIDIA, Apache-2.0 on the card). Order: best-of-N, then offline DPO on best-versus-other pairs, then a short online run only if offline DPO shows something.
4. **Expected human win rates:** about 55-60% over the untrained model; about 50% against best-of-8/16 with the same judge. "Same quality at one sample instead of 8-16" is a realistic success. "Better than best-of-N" is not something to promise.
5. **What is still new:** I found no paper that trains generator weights on one real person's judge and then has that same person rate the result blind against (i) the untrained model, (ii) best-of-N with the same judge, and (iii) a model trained on somebody else's or the average taste.

---

## 2. Key papers

### 2.1 Best-of-N versus training

| Paper | Date, status | Method and compute | Main numbers | Limits |
|---|---|---|---|---|
| [How Many Samples Is RL Worth? 2611.33232](https://arxiv.org/abs/2611.33232) (Bosch) | 24 Nov 2026, full (not supplement) | SD3.5-M versus its public Flow-GRPO checkpoint; 398 prompts; 6,371 human labels from 3 people; about 100 A100-hours | A perfect picker needs 7.5 base images (5.9-10.0) to equal one RL image. Best-of-16 with an 8B VLM picker is 9.3 points **behind** RL overall (-12.8 to -5.7), but level or ahead (+2.2, +1.6) on the 4/5 of prompts without a position request. Same picker lifts the RL model too (68.0 to 77.8). RL cuts variety: 32 images count as 3.1 distinct against 4.3. On PickScore and aesthetics best-of-16 and RL are about equal | Correctness, not taste. One generator is the main case |
| [Do Visual RL Gains Scale at Test Time? 2611.02366](https://arxiv.org/abs/2611.02366) (ByteDance Seed) | 2 Nov 2026, sections 1-6.1 | Oracle best-of-N up to 128 | Composition gains reverse at large N, text gains shrink, **preference gains stay roughly constant** (trained on PickScore, judged by HPSv2) | Judge is a model, not people |
| [Diffusion-DPO 2311.12908](https://arxiv.org/abs/2311.12908) | Nov 2023, part | 851K human pairs, 16 A100 | Humans prefer DPO-SDXL over SDXL 70.0% and 64.7%. One DPO image is worth a median of 3 (SDXL) or 7 (SD1.5) base draws by PickScore. Best-of-100 by PickScore beats a random draw 71.4% (humans) | Population taste; data 1,000 times ours |
| [Symbolic Graphics 2509.05208](https://arxiv.org/abs/2509.05208) | Sep 2025, part | Qwen2.5-7B, SVG code, SigLIP reward, 8 H100 | **Opposite result for code**: best-of-N would need 10^6 to 10^8 samples to match RL | Starting model was very weak (8.8 of 100 on composition); reward is prompt match, not taste |

The two directions fit together: training is worth many samples when the base model almost never produces a good output, and few when it often does. A modern image model already draws good monsters sometimes, so expect the "few" case.

### 2.2 Personal rewards

| Paper | Date, status | Method | Main numbers | Who judged? |
|---|---|---|---|---|
| [Personalize at Test Time (PAT) 2610.09015](https://arxiv.org/abs/2610.09015) | 6 Oct 2026, full with App. A-C | Shared 50-feature scorer on SigLIP plus one linear weight vector per user; generator **frozen**, noise optimised | Held-out pair accuracy 73.1% with 11-20 pairs per user, 77.1% with 31-60, against 67.6-70.3% for average weights. Win over SD3.5 63.0% (PPD 58.5%) | **GPT-5.5**, no humans |
| [PPD 2501.06655](https://arxiv.org/abs/2501.06655) | CVPR 2025, main text | One DPO model conditioned on 4 example pairs per user; Stable Cascade, batch 768 | 76-78% win on unseen users | **GPT-4o** (itself 83% accurate) |
| [PAMELA 2604.07427](https://arxiv.org/abs/2604.07427) | 2026, through sec. 7.1 | 70K ratings, about 200 users; steering by prompt search, **no weight training** | Judge 66.3% per-user pair accuracy (HPSv3 64.3%), 55.2% on pairs where unseen users disagree. **Human study**, 7,650 comparisons, 6 users: Elo own taste 1065, others' taste 1038, untouched 1016, HPSv3 959, Q-Align 922 | **Real users** |
| [PAPA 2607.00486](https://arxiv.org/abs/2607.00486) | 1 Jul 2026, main text | Online like/dislike fine-tuning, 8 images per step; SD1.5 and small sets | 10-20 times fewer samples than D3PO | Simulated by classifiers |
| [Undertone 2609.27110](https://arxiv.org/abs/2609.27110) | Sep 2026, snippet | Personal judge from 1-5 ratings | So few ratings barely move the judge from its prior | not checked |
| [PIGReward 2511.19458](https://arxiv.org/abs/2511.19458) | Nov 2025, snippet | Personal reward used for prompt optimisation | not checked | not checked |

From the PAMELA Elo scores (my calculation): own taste beats untouched 57%, own beats someone else's taste **54%**, HPSv3 *loses* to untouched (42%), Q-Align loses (37%). This is the only real-human personal steering number I found. It says two things: general aesthetic rewards can make this person's result worse, and the purely personal part of the gain is small.

### 2.3 Training algorithms and compute

| Paper | Status | Setting | Published compute |
|---|---|---|---|
| [DDPO 2305.13301](https://arxiv.org/abs/2305.13301) | part | SD1.4, policy gradient | 50K images, about 4 h on a v4-64 TPU pod |
| [DPOK 2305.16381](https://arxiv.org/abs/2305.16381) | part | SD1.5, KL-regularised | 20K reward calls |
| [DRaFT 2309.17400](https://arxiv.org/abs/2309.17400) | part | Backpropagates through the reward (must be differentiable) | Small run 2,000 steps x 4 images, about 1.5 h on 4 TPUv4 |
| [Flow-GRPO 2505.05470](https://arxiv.org/abs/2505.05470) | part | SD3.5-M, LoRA r32, 24 images per prompt | 24 A800; PickScore run 956 GPU-h, OCR 416 (as measured by AWM) |
| [DanceGRPO 2505.07818](https://arxiv.org/abs/2505.07818) | part | FLUX, SD1.4 | 32 / 8 H800, over 10,000 prompts |
| [DiffusionNFT 2509.16117](https://arxiv.org/abs/2509.16117) | part | No CFG, any sampler, LoRA r32, 48 prompts x 24 images | Total hours not stated in the passages read; re-run by FlowRDM: 204 H100-h on GenEval |
| [AWM 2509.25050](https://arxiv.org/abs/2509.25050) | part | SD3.5-M PickScore 21.72 to 23.11 | **27.6 GPU-h** (91.1 h in an early configuration); FLUX 49.8 h. GPU type not stated where I read |
| [2602.04663](https://arxiv.org/abs/2602.04663) | part | SD3.5-M GenEval 0.95 | 90 H100-h against 423 for Flow-GRPO |
| [FlowRDM 2612.16508](https://arxiv.org/abs/2612.16508) | part | Dec 2026; SD3.5-M four rewards | 128 H100-h; DiffusionNFT and ART **peak at 200 updates then decline** |
| [Sol-RL 2604.06916](https://arxiv.org/abs/2604.06916) | part | SANA, FLUX.1, SD3.5-L; low-precision rollouts | 8 "B200" GPUs; up to 4.64 times faster than DiffusionNFT |
| [PNAPO 2605.09433](https://arxiv.org/abs/2605.09433) | part | **Offline** DPO that keeps the starting noise; 20,000 prompts x 2 images | **20.8 H800-h** (SD3-M), 35.2 (FLUX). Small user study: 56% overall |

Every published run uses general rewards and thousands of prompts. **I found no published one-GPU, 24-48 GB run of this kind on a 2-8B model.** Budgets below are therefore my estimates.

### 2.4 3D generators

| Paper | Status | Result |
|---|---|---|
| [Judging to Improve 2606.20364](https://arxiv.org/abs/2606.20364) (18 Jun 2026) | full | TRELLIS, six LoRA/adapter methods, VLM judge. **No method beat the base** (best 0.50, target 0.65). Pairs from the same base model flipped with order 94% of the time, so there was nothing to learn. Only 8 test objects, no humans |
| [OuroReward 2610.03423](https://arxiv.org/abs/2610.03423) (Oct 2026) | experiments | TRELLIS and Hunyuan3D-2.1, LoRA r32, DiffusionNFT, 150 steps on **8 RTX 4090**, 8,000 prompts (rewritten by GPT-5.6). Rewards learned from human-rated 3D sets. Human ranking, 300 prompts x 10 people: plain RL was top choice 1-5% of the time, their version 56-65%. The untrained model has no win rate in the table, so it does not say people prefer RL to no RL |
| [Hybrid3D-RL 2612.12430](https://arxiv.org/abs/2612.12430) (8 Dec 2026) | full (not appendix) | Image-to-3D geometry, 4B model, 16 A800 x 2 days = 768 GPU-h plus reward training. **24 people prefer it to the pretrained model 82.9% (67.5-94.2) on geometry**, 71.7% on match to the image. The reward is geometric detail, not taste; private training meshes |
| [DSO 2503.22677](https://arxiv.org/abs/2503.22677) (ICCV 2025) | experiments | TRELLIS, physics-stability reward (a program). 85.1% to 95.1-99.0% stable. Needed 312,000 generated models, about 870 A100-h at 10 s each (my calculation) |
| [Nabla-R2D3 2506.15684](https://arxiv.org/abs/2506.15684) | part | Differentiable 2D rewards on small Gaussian-splat generators; LoRA r8-16; **two V100 or RTX 3090, under a day**. No human study; authors report hacking when trained too long |
| [PSD 2603.01594](https://arxiv.org/abs/2603.01594) | part | Per-object optimisation, one to several hours each |
| Circular-DPO (CVPR 2026, TRELLIS); "Are We Ready for RL in Text-to-3D" (CVPR 2026); DreamReward; Reward3D; DreamDPO | snippet or not read | The CVF site refused access (403). Not used for any conclusion |

So 3D training is possible, but successes use checkable or geometric rewards and far more compute. The one test closest to our situation (VLM judge, small budget, TRELLIS) was negative. **Correction, 28 December:** the 94% flips in 2606.20364 show a prompted judge answering by position, not that the drafts were equal; with 8 objects the test was too small. See 08.

### 2.5 Code-made visuals

| Paper | Status | Result |
|---|---|---|
| [2611.20612](https://arxiv.org/abs/2611.20612) (16 Nov 2026) | full | Qwen3.5-4B, GRPO with a layered judge, web pages. Experts prefer it to the base **60.0% (55.1-64.7)**. A prompt-optimised agent *without training* got 55.1%. Without tools only 35% of the gain remains. Variety fell (.47 to .454), the one failed criterion |
| [Improving UI Generation from Designer Feedback 2509.16779](https://arxiv.org/abs/2509.16779) (Apple, Sep 2025) | main results | 21 designers, 1,460 annotations. Reward trained on only **181 sketch corrections** improved three models; **1,063 pairwise rankings made the model slightly worse** (Elo 962 against 977). Designers agreed on rankings only 49.2% of the time, on revisions 76.1%. Gains equal 60-67% wins (my calculation). ORPO on about 400,000 generated pages; judges were 6 team members |
| [AesCoder 2510.23272](https://arxiv.org/abs/2510.23272) (ICLR 2026) | part | 4B and 7B models. GRPO phase: 7 days on 8 MI300 = 1,344 GPU-h (which size is not stated). Humans: over 55% against larger open models. SFT data made by GPT-5 and Qwen3-Coder |
| [CTRL-S 2603.16189](https://arxiv.org/abs/2603.16189) | part | SVG, Qwen3-VL-8B, 48 H200 / 32 GPUs. **Training data written by Claude Sonnet 4.5: may not be used here** |
| [Reason-SVG 2505.24499](https://arxiv.org/abs/2505.24499) | part | GRPO with HPSv2 in the reward; 2,000 RL prompts |
| [cadrille 2505.22914](https://arxiv.org/abs/2505.22914) | part | CAD code, Qwen2-VL-2B, RL on 8 H100; geometric reward |
| [3DCodeBench 2606.01057](https://arxiv.org/abs/2606.01057) | part | Contains Claude, GPT and Gemini outputs: testing only |

---

## 3. What this means in numbers

### 3.1 Prices today

Read from [runpod.io/pricing](https://www.runpod.io/pricing) on 27 Dec 2026, on demand, per hour. Hours = $60 divided by price.

| Card | $/h | Hours for $60 |
|---|---|---|
| RTX A5000 24 GB | 0.27 | 222 |
| RTX 3090 24 GB | 0.50 | 120 |
| A40 48 GB | 0.59 | 102 |
| RTX A6000 48 GB | 0.69 | 87 |
| RTX 4090 24 GB | 0.89 | 67 |
| L40S 48 GB | 1.09 | 55 |
| A100 PCIe 80 GB | 2.09 | 29 |
| H100 SXM 80 GB | 4.39 | 14 |

Availability not checked. Older pages show lower prices; use these.

### 3.2 Cost estimate for the recommended route (my calculation, plus or minus a factor of 2)

Basis: FlowRDM's measured updates give about 1.2-1.5 H100-seconds per image, sampling plus training, on SD3.5-M at 512 px without CFG. I assume an A6000 is 3-4 times slower than an H100 and that FLUX.2-klein-base-4B costs 1.55 times SD3.5-M (parameter ratio). Neither assumption is measured.

| Stage | Size | A6000 hours | Cost |
|---|---|---|---|
| Timing and memory check | 1 short run | 1-2 | $1-2 |
| 0. Best-of-N, no training | 300 prompts x 16 images | 5-7 | $4-5 |
| 1. Offline LoRA-DPO from the model's own images | 2,000 prompts x 4 images, about 4,000 pairs, 2 seeds | 25-40 | $17-28 |
| 2. Online NFT/AWM, only if stage 1 passes | 10,000 images | 20-30 | $14-21 |
| **Total** | | **50-80** | **$36-56** |

This buys one main setting, not a hyperparameter search. 10,000 images is far below published preference runs (AWM's 27.6 GPU-h is on the order of 80,000 images by the same arithmetic), so stage 2 may show little. A narrow subject (monsters) should need fewer; that is my inference, not a published finding.

**Software.** [Flow-Factory](https://github.com/X-GenGroup/Flow-Factory) (Apache-2.0; [paper 2602.12529](https://arxiv.org/abs/2602.12529)) lists FLUX.2-klein-base-4B, Z-Image and SD3.5, and offers offline DPO, online DPO, DiffusionNFT, AWM and GRPO with LoRA. Its [data guide](https://raw.githubusercontent.com/X-GenGroup/Flow-Factory/main/guidance/training/datasets.md) lists `flux2-klein` as supported for offline DPO. A [Black Forest Labs guide](https://huggingface.co/blog/black-forest-labs/flux-2-klein-lora) (4 June 2026) says an ordinary LoRA run on the 4B model fits in 24 GB and does 1,800 steps on an RTX 4090 in under an hour. DPO needs two images and a reference model per step, so expect several times more per step. Memory for DPO or RL on this model is not published.

### 3.3 How good must the judge be first? (my calculation)

Win rate of the image chosen by best-of-N over one random draw, if true preference and judge score are normally distributed and the person is perfectly consistent. The person's own inconsistency lowers every number.

| Judge accuracy on two images **from the same prompt and model** | N=2 | N=4 | N=8 | N=16 |
|---|---|---|---|---|
| 52% | 50.9 | 52.0 | 52.4 | 53.0 |
| 55% | 52.5 | 54.5 | 56.3 | 58.0 |
| 60% | 55.1 | 59.0 | 62.1 | 65.3 |
| 65% | 57.5 | 63.2 | 68.2 | 72.2 |
| 70% | 59.4 | 67.4 | 73.5 | 78.4 |
| perfect | 66.6 | 80.0 | 88.8 | 94.2 |

Cross-check: PickScore best-of-100 reached 71.4% with humans in Diffusion-DPO, in line with a 60-65% judge.

**Consequence:** ask for at least 60% held-out accuracy on *same-prompt pairs from the generator that will be trained*, with the lower confidence limit above the theme-only baseline. Accuracy on easy pairs (different monsters, different models) does not count. 2606.20364 failed exactly here.

---

## 4. Licences checked (Hugging Face model cards, 27 Dec 2026)

| Model | Maker | Size | Licence | Use |
|---|---|---|---|---|
| FLUX.2-klein-base-4B, klein-4B | Black Forest Labs | 3.9B | Apache-2.0, open | **Primary** |
| SANA1.5-1.6B, Sana-Sprint-1.6B | NVIDIA (Efficient-Large-Model) | 1.6B | Apache-2.0 on card | **Cheap fallback** |
| Z-Image, Z-Image-Turbo | Alibaba (Tongyi-MAI) | 6.2B | Apache-2.0 | Alternative |
| SD3.5-medium | Stability AI | 2.5B | Stability community, gated | Best studied, but the researcher must accept terms |
| FLUX.3-image-klein-base | Black Forest Labs | 5.5B | "flux-kommunity-license", gated | Avoid unless the terms are read |
| SD1.5 / SDXL / PixArt-Sigma | Runway / Stability / PixArt | 0.9 / 2.6 / 0.6B | OpenRAIL family | Old, usable |
| TRELLIS-image-large, TRELLIS.2-4B | Microsoft | up to 4B | MIT | Later demonstration only |
| Hunyuan3D-2.x | Tencent | - | Tencent community | Avoid |
| Qwen3.5-4B, Qwen2.5-Coder-7B, Qwen3-VL-8B | Alibaba | 4.7 / 7 / 8.8B | Apache-2.0 | Code route or judge. Qwen3-VL-8B is slightly over 8B |
| Qwen2.5-Coder-3B | Alibaba | 3B | Qwen research | Avoid |
| SigLIP2-so400m | Google | - | Apache-2.0 | Judge features |
| HPSv2, HPSv3 | paper authors | - | Apache-2.0 | Second judge, monitoring |
| PickScore v1 | paper authors | - | **none stated** | Do not train with it |

Data warnings: CTRL-S data were written by Claude; 3DCodeBench contains Claude output; the base pages in 2611.20612 come from an unnamed coding agent; AesCode-358K is GPT-5 output; OuroReward's prompts are GPT-5.6 output. None should be training data here. What the image models themselves were pretrained on was not checked.

---

## 5. Conclusions

### (a) Route comparison

| | Text-to-image LoRA | Open 3D generator | Small code model |
|---|---|---|---|
| Fit to Mythos | Medium: pictures of monsters, not the 3D asset | High | **Highest**: Mythos monsters are code |
| Model | FLUX.2-klein-base-4B, or SANA1.5-1.6B | TRELLIS (MIT) | Qwen3.5-4B or Qwen2.5-Coder-7B (Apache-2.0) |
| Best human evidence | 65-70% with 851K pairs; 56% in a small offline study | 82.9% with a geometry reward and 768 GPU-h; null result with a VLM judge | 60%, mostly from a tool loop |
| Fits $60 on one card? | **Yes**, one setting | Unlikely | Unlikely (AesCoder's RL phase: 1,344 GPU-h; hours missing for 2611.20612) |
| Main risk | Result is about pictures, not game assets | No learnable signal | Weak base model; the Claude-made monsters cannot be used as examples |

**Recommendation:** text-to-image LoRA, in this order.

- **Stage 0, no training.** Best-of-4/8/16 with the judge; a prompt-optimisation arm (PAMELA and 2611.20612 both show prompt search captures much of the gain). Go on only if the person prefers best-of-8 over one random draw at 58% or more (proposed threshold).
- **Stage 1, offline.** From the same images, pair best against a random other, keep the starting noise (PNAPO), LoRA r32 DPO.
- **Stage 2, online.** DiffusionNFT or AWM, no CFG, 512 px, 24 images per prompt, KL to the untrained model, at most 10,000 images.
- **Reward.** Frozen SigLIP2 features plus a small per-person linear layer, as in PAT: it costs almost nothing per call and learns from tens of pairs. Human ratings only.
- **Control arms.** The same training with another person's judge (or population average) and with shuffled labels.

Consider collecting *corrections* (sketched edits) as well as picks: in Apple's study 181 corrections beat 1,063 rankings. One study, interface design, large generator.

### (b) Realistic human win rates

| Comparison | Expect | Source |
|---|---|---|
| Trained on a personal judge versus untrained | **55-60%** | PAMELA 57% (steering); 2611.20612 60%; PNAPO 56%; Apple 60-67% |
| Upper end with huge data | 65-70% | Diffusion-DPO |
| Trained versus best-of-8/16, same judge | **about 50%** (45-55) | 2611.33232; Diffusion-DPO's median of 3-7 draws |
| Trained + best-of-8 versus best-of-8 | Some gain | Same picker added about 10 points on top of RL in 2611.33232 (correctness) |
| Own judge versus someone else's | **about 54%** | PAMELA |

Comparisons needed (from 2611.20612, 80% power): **194** to detect 60%, **783** to detect 55%. The own-versus-other question is therefore out of reach for one person in one sitting. Plan the main test at 60% with 200 or more blind pairs and treat smaller effects as descriptive.

### (c) Watching for judge-pleasing

"Published" = number from a paper. "Proposed" = my choice, to be fixed before the run.

| Check | Published evidence | Proposed rule |
|---|---|---|
| Second judge of another family, never in the reward | Quarantine if judge reward rises while the independent check is flat or falling (2611.20612). GenEval .63 to .94 while mixed quality score fell 1.00 to .84 ([GRPO-Guard 2510.22319](https://arxiv.org/abs/2510.22319)) | Stop if reward rises and the second judge does not for 2 checkpoints |
| Reward versus the person | Gap at most 0.05 (2611.20612, achieved .040-.045) | 40 blind pairs per checkpoint as an alarm; 200+ at the end |
| Variety across seeds | -29% when hacked (21.84 to 15.6), -17% in a milder case ([GARDO 2512.24138](https://arxiv.org/abs/2512.24138)). Style coverage .179 to .044 on FLUX ([D2-Align 2512.24146](https://arxiv.org/abs/2512.24146)) | Warn at -10%, stop at -15% (DINO distance) |
| Prompt match | CLIP .315 to .283 when hacked (D2-Align) | Stop at -5% of base |
| Colour, brightness, clutter | Over-saturated, glossy, "oily" pictures in several papers | Warn if the mean moves more than 0.5 standard deviations of the base |
| Defects | Reward models pick the defect-free image only 39-68% of the time ([2601.03468](https://arxiv.org/abs/2601.03468)); a tuned 7B VLM 80% | Person flags defects in 50 images per checkpoint; no reward model as defect check |
| Trick images | Admit a judge only if fooled at most 20% (2611.20612). DDPO models learned to write the answer into the picture | Set with text, logos and piled-on decoration |
| Order and null checks | Same-model pairs near 0.5; clear pairs 0.83-1.0; 7 images per query flipped 100% (2606.20364) | Swap every pair; 2 images per query |
| Amount of optimisation | Over-optimisation within 25,000 calls (DDPO, one prompt); collapse after about 1,200 steps (2601.03468); NFT and ART decline after 200 updates (FlowRDM) | Checkpoint every 1,000 images; hard cap 10,000 |
| Brake | KL weight .01-.04 (Flow-GRPO); without it PickScore runs collapse to one style. LoRA scale below 1 beat early stopping and KL (DRaFT) | Report LoRA scales 0.25, 0.5, 0.75, 1.0 |

The final judge must be the person. 2611.33232 shows why: a judge of the same type as the reward doubled the RL advantage, one of the same type as the picker erased it.

### (d) What is new

- **Open, and ours to take:** one real person, weight training on that person's judge, and that person's own blind verdict against untrained, best-of-N and other-person arms. PAT and PPD were judged by GPT models, PAPA by simulation, PAMELA did not train weights.
- **Open:** "how many samples is training worth" measured for *taste* with human labels. It exists for correctness only.
- **Open:** whether a personal judge avoids the general aesthetic collapse HPSv3 and Q-Align show, or only gives it a personal flavour.
- **Not new:** a personal judge from tens of pairs (PAT), DPO on image LoRAs, best-of-N versus RL in general, RL on TRELLIS.
- **A null result is publishable** if the test is large enough and arms are fixed in advance; 2606.20364 and 2611.33232 are examples.

A single person is a case study. Reviewers will ask for more people; public data with rater identity (PAMELA and similar) is the natural second arm. See the data report for licences.

---

## 6. Not checked

- No one-GPU timing or memory figure for LoRA RL on FLUX.2-klein, SANA or Z-Image. All hours in 3.2 are estimates.
- Whether Flow-Factory's DPO or NFT on klein runs on one 24-48 GB card (its documentation lists the model; I ran nothing).
- Circular-DPO and the CVPR 2026 text-to-3D RL paper (site refused access), DreamReward, Reward3D, DreamDPO, 3DGen-Score training results, HyperAlign, P-GenRM.
- GPU-hours for 2611.20612 and DiffusionNFT's own runs; licence of Apple's released code and data.
- Supplements of most papers. Many papers are recent preprints without review.
- Which AI-made content the open image models were trained on.
- GPU availability at the listed prices.
