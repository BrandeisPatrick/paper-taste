# 09. What a small budget can really run on 3D models

Search date: 27 December 2026 (machine clock 28 December, UTC). Read-only: no model was run, no card rented, no login.
Extends section 2c and the price table of `04_models_costs.md`.

Labels: **[maker]** = maker's page or paper. **[user]** = someone else's report. **[code]** = I read it in the public code or config. **[estimate]** = my arithmetic or assumption, shown so it can be checked. GitHub web pages are blocked here; I read files through raw.githubusercontent.com.

## 0. Short answer

1. **A 3D generator can be trained on this budget.** File 04 said "I found no ready trainer". That is wrong. [DSO](https://github.com/RuiningLi/dso) (ICCV 2025) publishes a DPO trainer with LoRA for TRELLIS. It trains the first stage (rough 3D shape). A small run on 2,000 pairs is about 4 to 7 hours on one RTX 4090, $3 to $7 [estimate].
2. **Cheapest true-3D route: TRELLIS text models (MIT) + DSO-style DPO on the shape stage.** No login needed for any part.
3. **The big risk is not money. It is sameness.** A July 2026 paper shows TRELLIS text models often give nearly the same shape for different prompts, and its "scary wolf" case varied least of eight subjects. A judge cannot learn from drafts that look alike. **Test this first, for about $10.**
4. **Backup that stays 3D:** make varied monsters by picture then 3D (klein, then TRELLIS image-large), and train the TRELLIS *text* model on those results. Both TRELLIS models use the same 3D code, so this is possible. Nobody has published it as far as I found [my inference].
5. What this budget does **not** give: training of colour and skin. The public DPO code covers shape only.

## 1. The three routes side by side

RTX 4090 is slower than the makers' cards. I convert with one published table, [Idol's](https://huggingface.co/speridlabs/idol) speed on eight cards [maker]: H100 6.7 s, A100 16.3 s, L40S 16.6 s, RTX 4090 19.1 s. So **4090 = 2.85 x H100 time = 1.17 x A100 time; L40S = 0.87 x 4090 time**. These ratios come from another 3D model, so treat results as plus or minus 50%.

| Route and model | Size | Licence | Memory | Published speed | Seconds on 4090 [estimate] | $ per 1,000 on 4090 ($0.89/h) | $ per 1,000 on 48 GB L40S ($1.09/h) |
|---|---|---|---|---|---|---|---|
| **A** [TRELLIS-text-xlarge](https://huggingface.co/microsoft/TRELLIS-text-xlarge) | 2.0B | MIT | 16 GB or more [maker] | none for this size | **18** (range 12 to 30), splat only | **4.45** (3 to 7.4) | 4.7 |
| **A** TRELLIS-text-large / -base | 1.1B / 342M | MIT | 16 GB | none | 9 / 3 to 6 | 2.3 / 0.7 to 1.5 | 2.5 / 0.8 to 1.6 |
| **B** klein 4B picture | 3.9B | Apache-2.0 | see file 04 | 1.3 s on 4090 [user] | 1.3 | 0.32 | 0.39 |
| **B** + [TRELLIS-image-large](https://huggingface.co/microsoft/TRELLIS-image-large) | 1.2B | MIT | 16 GB | 10 s on A100, 12+12 steps ([DSO paper](https://arxiv.org/abs/2503.22677)); 7.1 s on H100, 50+50 steps (Idol table); "25 to 30 s" on 4090 ([Clore](https://docs.clore.ai/guides/3d-generation/trellis-3d), rental firm, unverified) | 12 to 20 | 3 to 5 | 3.2 to 5.3 |
| **B** + [TRELLIS.2-4B](https://github.com/microsoft/TRELLIS.2), 512 | 4B (three 1.3B stages) | MIT | 24 GB [maker] | 3 s on H100 | 9 + GLB export | 2.1 + export | 2.3 + export |
| **B** + TRELLIS.2-4B, 1024 | same | MIT | 24 GB | 17 s on H100 | 48 + export | 12 + export; up to 35 | 12.6 + export |
| **B** + [Idol](https://huggingface.co/speridlabs/idol) (Oct 2026) | 371M main part, 1.8B in all | Apache-2.0 | **7.2 GB** [maker] | **19.1 s on 4090, 16.6 s on L40S** [maker] | 19 | 4.7 | 5.0 |
| **B** + [Step1X-3D](https://github.com/stepfun-ai/Step1X-3D) | 1.3B shape + 3.5B texture | Apache-2.0 | **27 to 29 GB** [maker]: not for 24 GB | 152 s, card not named where I read | does not fit | - | about 46 |
| **B** + [TripoSG](https://huggingface.co/VAST-AI/TripoSG) | 1.5B | MIT | over 8 GB | not found | not estimated | - | shape only, no texture |
| **B** + [Direct3D-V3](https://huggingface.co/wushuang98/Direct3D-V3) (Nov 2026; V3-1.1 Dec) | not checked | MIT | not found | not found | - | - | **shape only**: texture model and training code not released |
| **C** small code model + Blender | 4B to 9B | Apache-2.0 | 24 GB | not found | not estimated | - | see section 1C |

Arithmetic: dollars per 1,000 = seconds x 1,000 / 3,600 x price. Text-xlarge: 7.1 s x 2.85 = 20 s for image-large at 50+50 steps; the text model's own settings are 25+25 steps [code], so x 0.5; it has 1.76 x the parameters (2.0B against 1.17B counted from the files); 20 x 0.5 x 1.76 = 18 s.

**A finished GLB file costs extra time.** TRELLIS's own export renders 100 views and runs 2,500 texture-fitting steps per object [code]. I found no published time; I assume 20 to 60 s, which adds $5 to $15 per 1,000. A [user report](https://forums.developer.nvidia.com/t/pixal3d-image-to-3d-on-dgx-spark-what-it-takes-on-gb10-and-why-low-vram-should-be-off/385703) on Pixal3D (same backbone as TRELLIS.2, 1024, low-memory mode, 1 million faces, 4096 texture) measured **136 to 143 s per finished object on an RTX 4090** = about $35 per 1,000. **So: render turning videos straight from the 3D output for everything, and export GLB only for finalists.**

### 1A. Text to 3D directly

- Four TRELLIS files matter. Microsoft itself advises against the text models: "less creative and detailed due to data limitations"; it recommends picture first [maker README].
- People still liked them against 2024 rivals: 67.1% of about 1,349 votes (my count from their table) in the text test, against 94.5% in the picture test (over 100 people, 68 text and 67 picture prompts, [TRELLIS paper](https://arxiv.org/abs/2412.01506), in part). No creature-only score exists.
- **Variety is the weak point.** [Beyond Prompts, 2604.14914](https://arxiv.org/abs/2604.14914) (v2 July 2026, read in part) made objects for eight subjects with many different prompts each and measured how far apart the pictures were (SigLIP distance over a full turn):

| Subject | Spread of the 3D results | Response to the prompt (below 1 = weak) |
|---|---|---|
| **Scary wolf** | **0.156 (lowest)** | 0.640 |
| Surgeon | 0.196 | 0.515 |
| Astronaut | 0.260 | 0.638 |
| Cute puppy | 0.376 | 0.990 |
| Dancing girl | 0.512 | 1.205 |

  The scores come from a program (SigLIP), prompts from Gemini 3 Pro. The test changed the *prompt*, not the *seed*. **I found no published test of several seeds for one brief.** Same authors: the model *can* make varied shapes, it just stops listening to unusual text. That is the reason for the step-1 test.
- Text goes in through CLIP ViT-L/14 [code], which reads at most 77 tokens. Keep briefs short.
- **AI content inside:** the training captions were written by **GPT-4o** [maker paper]. No Claude mention found. This affects the text models; the picture models learn from rendered pictures.
- Newer open text-to-3D: I sorted Hugging Face by date and by likes. Nothing newer is clearly better *and* open *and* textured. Seen: Roblox CubePart (May 2026, OpenRAIL, shape parts), VoxelModel v1 (July 2026, MIT, 32-cube blocks, no colour), OctLLM (Sep 2026, MIT, not checked), Stability "Arbor" (May 2026, custom licence, not checked), AR3D-R1 ([2512.10949](https://arxiv.org/abs/2512.10949), CVPR 2026, trained on 8 cards on ShapeLLM-Omni; paper says code is out, I could not open it).

### 1B. Text to picture to 3D

- **Best quality and variety today.** Differences come from the picture model: four pictures give four body plans. But several 3D seeds from **one** picture differ mostly at the back and in small parts [my inference]. This matters: *if only the 3D stage is trained here, the picture has already fixed most of what a person judges.*
- TRELLIS-image-large needs **no login**: it uses DINOv2 (Apache-2.0) and u2net [code].
- TRELLIS.2 is sharper, but its default parts are gated: DINOv3 (request reviewed by hand) and RMBG-2.0 (custom licence).
- Direct3D-V3's page suggests feeding it pictures from ChatGPT and by default uses Qwen-Image-2.1-Turbo (research licence). Use `--no-enhance` if ever used.
- Step1X-3D's texture part reuses rasteriser code from **Hunyuan3D 2.0** [maker README]. Avoid: that code's licence is Tencent's.
- Idol makes splats (coloured points), **not a mesh**. Fine for looking, not for a game. Hunyuan3D stays out.

### 1C. Small code model

- [BlenderFORGE](https://arxiv.org/abs/2611.10768) (NeurIPS 2026, in part): Qwen3-VL-8B and Qwen3.5-9B, but it *edits* scenes, first learned from **GPT-5.2** examples, and used RTX 5090 cards plus up to eight more for rendering.
- [BlenderLLM](https://arxiv.org/abs/2412.14203): Apache-2.0, trained on scripts written by **GPT-4o**, for simple CAD parts.
- [Code Any Shape](https://arxiv.org/abs/2612.11712) (Dec 2026, in part): Qwen3.5-4B, one picture to a 3D program. On its test even the strongest closed models are far from perfect.
- Verdict: cheapest per object and very easy to render, but I found no small open model shown to make good creatures from text. All ready ones carry OpenAI output. Clean start data does not exist (Claude-written monster code is banned here). **Not recommended.**

## 2. Rendering and showing on a phone

| Tool | Licence (file read today) | Use |
|---|---|---|
| **gsplat** | Apache-2.0 | **First choice**: fast turning videos from splats |
| PyTorch3D | BSD | Mesh rendering, slower |
| Blender | GPL (tool only; pictures you make are yours) | Good-looking mesh videos, fair light |
| nvdiffrast, nvdiffrec | NVIDIA: **research or evaluation only** | Allowed for this study, not for a shipped game |
| mip-splatting, diffoctreerast (inside TRELLIS) | Inria: research, non-commercial only | Same. Replace with gsplat; skip diffoctreerast (only for radiance fields) |
| FlexiCubes, kaolin | **Apache-2.0** now | Fine |

Practical set-up [all sizes estimated]:

- **For rating:** 36 frames, one every 10 degrees, 512 px, plain grey background, same light and camera height for all. As a short looping video 0.2 to 0.5 MB. Let the person drag to turn it (frame scrubbing). 2,000 objects = about 1 GB or less.
- **For the judge:** 8 views at 45 degrees from those same frames. Person and judge then see the same object, and the encoder runs free on this CPU.
- **For finalists:** GLB cut to 50,000 faces with one 1024 texture: faces 0.6 MB + points about 1 MB + picture 0.3 MB = **about 2 MB**, shown with three.js or model-viewer. TRELLIS.2's default (1 million faces, 4096 texture) is about 30 MB or more: too heavy.
- Do not send raw splat files to the phone: 262,144 points x about 60 bytes = 16 MB each.

## 3. Training: what, with which code, how long

TRELLIS works in two stages. **Stage 1, sparse structure:** rough 3D shape in a 64-cube grid, so body plan, pose, size of parts. **Stage 2, structured latent:** fine shape and colour.

| Code | What it trains | Public? | Published set-up |
|---|---|---|---|
| [TRELLIS `train.py`](https://github.com/microsoft/TRELLIS) | Both stages, **including all three text sizes**. Full training, no LoRA, no DPO | Yes, MIT | 64 A100 cards for XL from scratch |
| **[DSO `finetune.py`](https://github.com/RuiningLi/dso)** | **Stage 1 only**, TRELLIS-image-large, **LoRA rank 64, DPO or DRO** | Yes, **but I found no licence file** | 4 x A100 80 GB, batch 6 per card, 8,000 steps, effective batch 48, learning rate 5e-6, beta 500 |
| [HF fine-tuning guide](https://huggingface.co/blog/3d-lora-finetuning) (Nov 2026), code [trellis2-finetuning](https://github.com/suvadityamuk/trellis2-finetuning) | TRELLIS.2 stage 1 (rank 8) and shape stage (rank 16). LoRA, normal fine-tuning, no DPO. Texture frozen | Said to be MIT; page blocked here | **Measured on one A100 80 GB: stage 1 7.2 h, shape 3.6 h**, 3,000 steps x 16 objects. A 24 GB setting (batch 2) had only a short smoke test |
| [OuroReward 2610.03423](https://arxiv.org/abs/2610.03423) (Oct 2026, in part) | "TRELLIS-base", LoRA rank 32, online reward training (DiffusionNFT) | **No code link found.** Stage not stated where I read | **8 x RTX 4090**, 150 steps, batch 8, group 8, learning rate 3e-5. Hours not given. Prompts by GPT-5.6. 10 people ranked results on 300 prompts |
| [Nabla-R2D3 2506.15684](https://arxiv.org/abs/2506.15684) (v2 Dec 2026, in part) | Older models (DiffSplat, GaussianCube), LoRA rank 8 to 16 | Not checked | Two V100 or RTX 3090 cards, **under one day** |

So reward training of true 3D models on consumer cards is now published, by two groups.

### Hours for DPO on 2,000 pairs, stage 1 [estimate]

1. Published: 3,000 x 16 = 48,000 objects in 7.2 h on an A100 = **0.54 s per object** (1.3B model, 4,096 tokens).
2. TRELLIS-text-xlarge stage 1 is 0.99B with the same 4,096 tokens [code]: x 0.76.
3. One DPO pair = two objects, plus a frozen copy: x 2.7 (same rule as file 04).
4. RTX 4090 against A100: x 1.17.
5. 0.54 x 0.76 x 2.7 x 1.17 = **1.3 s per pair**. Could be half or double.

| Run | Hours on 4090 | Cost |
|---|---|---|
| 2,000 pairs, 5 passes | 3.6 | $3.20 |
| 2,000 pairs, 10 passes | 7.2 | $6.40 |
| DSO's full run (8,000 x 48 = 384,000 pair draws) | about 138 | about $123 |

**Warning:** ten passes is only **5% of DSO's training**. With DSO's settings our whole run would sit inside its 2,000-step warm-up and probably change nothing. Use a short warm-up and a higher learning rate (OuroReward used 3e-5, the HF guide 1e-4), and check for damage. Whether 5% is enough is unknown.

Memory: two copies of a 1B model in half precision are 4 GB; with checkpointing I expect 10 to 18 GB at batch 1 to 2. Fits 24 GB [estimate]. **No published DPO run on one 24 GB card.**

What must be written by us: DSO reads three saved files per pair: the condition, the winner's rough-shape code, the loser's [code]. For text we save CLIP features instead of picture features and replace its "falls over" rule with the human choice. The LoRA layer names match. Small job. Because there is no licence file, ask the authors or write the loss ourselves (it is the standard Diffusion-DPO formula).

Stage 2 (colour, skin): **no public DPO code found.** Extra problem: winner and loser fill different cells, so they do not line up. Leave it frozen. Then people must know that only shape can improve; a judge that mostly rewards colour cannot be satisfied by stage-1 training. Collect a second question, "better shape?", or show part of the pairs in plain grey clay.

Route B, picture stage only: LoRA DPO on klein at 512 px, about $4 per 1,000 pairs (file 04). The judge can look at the finished 3D object while the picture model learns. It works, but then the trained generator makes pictures, not 3D.

### The mixed option (backup) [my inference, unpublished]

TRELLIS image and text models share one set of 3D encoders and decoders (README: all are stored in the image-large files; the text pipeline loads them from there [code]). So: klein makes varied monsters, TRELLIS-image-large turns them into 3D, the person rates the **3D**, and we train the **text-to-3D** model on the saved 3D codes with the brief as text. Risk: these examples lie outside what the text model makes by itself; a short normal fine-tuning first may be needed. TRELLIS.2 shares only the stage-1 code, not stage 2.

## 4. Traps

- **Installing is the top time-waster.** Original TRELLIS defaults to PyTorch 2.4 / CUDA 11.8 and installs seven GPU packages [code]. Building flash-attn from source took 66 minutes on one unusual machine and is reported to take 30+ minutes or fail elsewhere [user]; set `ATTN_BACKEND=xformers` (TRELLIS), or `sdpa` where supported. Match the rented image to that CUDA version. Save the working disk image. Plan 3 paid hours.
- **Easier installs, both recent:** [diffusers-3d](https://huggingface.co/suvadityamuk/TRELLIS-text-large-diffusers-3d) runs TRELLIS text in plain PyTorch with gsplat (version 0.1 dev, by one developer). [ComfyUI](https://blog.comfy.org/p/trellis2-and-pixal3d-are-now-native) runs TRELLIS.2 with no compiled packages and no non-commercial parts.
- **Logins:** none for TRELLIS text, TRELLIS-image-large, klein, CLIP. Needed for DINOv3 (manual review), RMBG-2.0, FLUX.2-dev (Idol's picture encoder). BiRefNet (MIT, open) replaces RMBG.
- 24 GB cards: Pixal3D at its default 1536 did not fit a 4090 [user]; its low-memory mode also needs a lot of normal memory (two runs failed on a 64 GB machine).
- My advice: keep a fixed set of 20 briefs and look at their results after every training run.
- GPT-written prompt sets ship with many 3D papers. Do not use them. Briefs: owner's own words or a word-list program.

## 5. Recommendation

**Route: TRELLIS-text-xlarge (MIT), drafts shown as turning videos, judge on 8 views of the same object, stage-1 LoRA trained by DPO. RTX 4090 at $0.89/h.**

### Step 1: no training, about $10 (cap $15)

40 short briefs, 4 drafts each, four ways = 640 objects:

| Set | Question it answers |
|---|---|
| 1. text-xlarge, 4 seeds | Are text drafts different enough? |
| 2. text-large, 4 seeds | Is the smaller, cheaper model as varied? |
| 3. klein, 4 pictures, one 3D each (image-large) | How much variety does the picture route add? |
| 4. klein, 1 picture, 4 3D seeds | Can the 3D stage alone create real differences? |

Cost: set-up 3 h ($2.70) + 640 x 25 s = 4.4 h ($4.00) + pictures ($0.10) + 100 GB disk for one week ($2.10) = **about $9**; up to $13 if speeds are 2 x worse.
Measure: SigLIP/DINOv2 spread over 8 views (free, CPU), and the person's rate of "can't tell / both the same" on 40 pairs per set.
Decide (suggested limits, set them before looking):
- Set 1 at least about 70% as varied as set 3, and "same" under about 25%: go on with text-xlarge alone.
- Set 1 too uniform, set 3 fine: use the mixed option.
- Set 3 good but the person rejects the text model's quality: train the picture stage, and say in the paper that the trained part makes pictures.

### Whole project [estimate]

| Part | Content | $ |
|---|---|---|
| 1 | Variety test | 10 |
| 2 | 2,400 objects to rate, 25 s each = 16.7 h, plus 40% waste | 21 |
| 3 | DPO: 3 arms (human labels, judge labels, shuffled labels) x 2 seeds x 5 passes = 21.6 h, plus 30% waste | 25 |
| 4 | 2,000 test objects = 13.9 h | 12 |
| 5 | Disk, 150 GB, one month | 14 |
| **Total** | | **about 82** |

Ten passes instead of five adds $25 and breaks $100. Online reward training is not in this budget. The free, strong comparison is best-of-4 picked by the judge without training.

**Is it true that only the picture stage can be trained? No.** The rough-shape stage can. Fine shape and colour cannot, on this budget, with public code.

## 6. Not checked or weak

- No 4090 time for TRELLIS text models or TRELLIS.2 was found; all are converted. The first paid hour must time 10 objects and 20 training steps.
- GLB export time, video sizes, memory for DPO: estimates.
- OuroReward: "TRELLIS-base" is probably the 342M text model; not stated plainly.
- Licence of the DSO code and weights: no file or label found (tried four names).
- CVPR 2026 "Multimodal Semantic Bias Mitigation for Diverse Text-to-3D" looks directly relevant; the site refused me (403).
- Text of RMBG-2.0, DINOv3 and Arbor licences not read this time.
- Papers read **in part** only: TRELLIS, TRELLIS.2, DSO (method, appendix B-C), OuroReward (set-up), Nabla-R2D3 (appendix D), Beyond Prompts (abstract, section 4), BlenderFORGE, Code Any Shape, BlenderLLM, AR3D-R1. None in full.
- The HF guide's numbers came through a [Korean summary](https://discuss.pytorch.kr/t/microsoft-to-3d-trellis-2-179-lora/12510); I confirmed the 7.2 h and 3.6 h in the guide itself.
