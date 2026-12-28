# 04. Open models, licences and money

> Written for an earlier plan (pictures, monsters). Facts and links still hold, advice may be outdated. The valid rules are in `plan/`; above all, old Mythos ratings never teach anything.

Checked 27 December 2026. Read-only: no model was run, no machine rented, no account opened.
Licences below are what the licence files say, or the model page where no file exists. This is not legal advice.
Every link opened (code 200), except that this machine blocks github.com web pages; there I read the same files through raw.githubusercontent.com.

How to read the labels: **[measured]** = a number someone published. **[derived]** = my arithmetic from published numbers. **[assumed]** = my guess, stated so it can be challenged.

## 0. Short answer

| Part | Pick | Licence | Why |
|---|---|---|---|
| Encoder | SigLIP 2 So400m/14, 384 px, frozen (second view: DINOv2-L) | Apache-2.0 | Runs free on this CPU. No LLM output in its training as documented. PAMELA uses the same design. |
| Judge head | Bradley-Terry / ridge on frozen features (ours) | ours | Trains in seconds on CPU. Small enough for a few hundred labels. Differentiable. |
| Generator | FLUX.2 [klein] 4B: train on Base, sample with the 4-step model | Apache-2.0 (both) | 3.9B parameters, fits 24 GB, about 2,770 pictures per hour on a 4090. |
| Trainer | Flow-Factory (offline DPO first, online RL second) | Apache-2.0 | One code base covers klein and Z-Image, and DPO, GRPO and DiffusionNFT. |
| GPU | RTX 4090 24 GB, $0.89/h | - | Best value for training. |
| Fallback | Z-Image 6B + Flow-Factory + L40S or RTX 6000 Ada 48 GB, $1.09/h | Apache-2.0 | Same trainer, stronger model, more memory. If Flow-Factory itself fails: SDXL + the diffusers DPO script. |

Money: first useful step about **$10**. Likely whole project about **$110**. Ask for a cap of **$150**. Training at 1024 px with several seeds breaks the budget, so train at 512 px.

## 1. Judge backbones

"Train others?" = does the licence let us use the model or its scores to train another model and keep the result.

| Model | Maker | Size | Licence | Train others? | Known AI-made content in its training | Use here |
|---|---|---|---|---|---|---|
| [SigLIP 2](https://huggingface.co/google/siglip2-so400m-patch14-384) B/16, L/16, So400m, g | Google | 0.38B / 0.88B / 1.14B / 1.87B (image + text) | Apache-2.0 ([file](https://github.com/google-research/big_vision/blob/main/LICENSE)) | Yes | None named in the paper. Web pictures and alt-text (WebLI). | **Main encoder** |
| [DINOv2](https://huggingface.co/facebook/dinov2-large) B, L | Meta | 87M / 304M | Apache-2.0 ([file](https://github.com/facebookresearch/dinov2/blob/main/LICENSE)) | Yes | Paper not checked | **Second encoder** (shape, less text bias) |
| [DINOv3](https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m) B, L | Meta | 86M / 303M | [DINOv3 License](https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md): custom, commercial allowed, must pass on the licence and acknowledge in papers | Yes, no ban found | None named | Optional. **Gated: owner must accept terms and share details.** |
| [Perception Encoder](https://huggingface.co/facebook/PE-Core-L14-336) B, L, G | Meta | B/L/G | Apache-2.0 ([file](https://github.com/facebookresearch/perception_models/blob/main/LICENSE.PE)) | Yes | Captions by Meta's own Llama models | Good alternative |
| [CLIP ViT-L/14](https://huggingface.co/openai/clip-vit-large-patch14) | OpenAI | 428M | Code MIT ([file](https://github.com/openai/CLIP/blob/main/LICENSE)); model page states no licence | Probably, unclear for weights | None named | Baseline only |
| [OpenCLIP ViT-H/14](https://huggingface.co/laion/CLIP-ViT-H-14-laion2B-s32B-b79K) | LAION | 986M | MIT | Yes | Web data | Alternative |
| [LAION aesthetic predictor](https://github.com/christophschuhmann/improved-aesthetic-predictor) | C. Schuhmann | tiny head on CLIP-L | Apache-2.0 | Yes | Rated pictures include AI art | Baseline "generic taste" |
| [PickScore v1](https://huggingface.co/yuvalkirstain/PickScore_v1) | Kirstain et al. | 986M | Code repo MIT ([file](https://github.com/yuvalkirstain/PickScore/blob/main/LICENSE)); **weights page states no licence** | Unclear for weights | Human picks on open-model pictures | Baseline; ask authors before use as reward |
| [ImageReward](https://github.com/zai-org/ImageReward) | Tsinghua / Zhipu | not checked | Apache-2.0 | Yes | Human experts | Baseline, allowed as helper reward |
| [HPSv2](https://github.com/tgxs002/HPSv2) | CUHK | CLIP-H size | Apache-2.0 | Yes | Prompts cleaned by ChatGPT | Baseline |
| [HPSv3](https://huggingface.co/MizzenAI/HPSv3) | Mizzen AI | about 8B (Qwen2-VL-7B) | Card says Apache-2.0, [repo file](https://github.com/MizzenAI/HPSv3/blob/master/LICENSE) is MIT | Yes by licence | **331,955 Midjourney pictures** taken from Discord ([paper](https://arxiv.org/abs/2508.03789)) | Baseline / test only |
| [VisionReward-Image](https://huggingface.co/zai-org/VisionReward-Image) | Zhipu | about 19B base | CogVLM2 licence (custom) | Not checked | ChatGPT cleaned prompts | Out: too big |
| [UnifiedReward 2.0](https://huggingface.co/CodeGoat24/UnifiedReward-2.0-qwen3vl-2b) 2B, 4B, 8B | Y. Wang et al. | 2.1B / 4.4B / 8.8B | MIT | By licence yes | **GPT-4o**: 50K of its samples are LLaVA-Critic. That paper also names Claude-3-Sonnet as a reference model; whether such text got in is not documented. | Test only |
| [UnifiedReward-Flex](https://arxiv.org/abs/2602.02380) | same | 2B to 32B | MIT | By licence yes | **90K reasoning traces distilled from GPT-5.2** | Test only |
| [PIGReward](https://arxiv.org/abs/2511.19458) (personal reward) | see paper | Qwen2-VL-7B | not checked | not checked | **GPT-4o** reasoning traces | Test only |
| [Qwen3-VL](https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct) 2B, 4B, 8B | Alibaba | 2.1B / 4.4B / 8.8B | Apache-2.0 ([file](https://github.com/QwenLM/Qwen3-VL/blob/main/LICENSE)) | Yes | Report names distillation from own larger teachers; **Claude appears only as an evaluator / comparison** | Stage-2 judge if frozen features fail |
| [Qwen3.5](https://huggingface.co/Qwen/Qwen3.5-4B) 0.8B, 2B, 4B, 9B (all read pictures) | Alibaba | 0.9B / 2.3B / 4.7B / 9.7B | Apache-2.0 | Yes | Not documented | Same role, newer |
| [Qwen2.5-VL-3B](https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct) | Alibaba | 3.8B | **Qwen Research** (non-commercial) | With label "Built with Qwen" | not checked | Avoid (the 7B is Apache-2.0) |
| [InternVL 3.5](https://huggingface.co/OpenGVLab/InternVL3_5-4B) 2B, 4B, 8B | Shanghai AI Lab | 2.3B / 4.7B / 8.5B | Apache-2.0 | Yes | not checked | Alternative |
| [Gemma 4 E2B, E4B](https://huggingface.co/google/gemma-4-E4B-it) | Google | 5.1B / 8.0B | Apache-2.0 | Yes | not checked | Alternative, not from a lab accused of distilling Claude |
| [Molmo2-4B](https://huggingface.co/allenai/Molmo2-4B) | Ai2 | 4.9B | Apache-2.0 | Yes | not checked | Alternative |

### Claude contamination flag (matters for the hard rule)

- February 2026: Anthropic said DeepSeek, Moonshot and MiniMax ran more than 16 million exchanges with Claude through about 24,000 fake accounts to train their models ([Anthropic](https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks)).
- June 2026: Anthropic accused operators linked to **Alibaba and its Qwen lab** of about 29 million exchanges between April and June 2026 ([The Next Web](https://thenextweb.com/news/anthropic-accuses-alibaba-distillation-claude-qwen)). Alibaba gave no comment. No Qwen model was named. These are allegations.
- **Added 28 December.** September 2026: [Anthropic's report](https://www.anthropic.com/threat-intelligence-report-september-2026) names Alibaba (over 151 million exchanges, May to July 2026, said to have gone into Qwen 3.5, 3.6 and 3.7), Moonshot, DeepSeek, Zhipu, Xiaomi, SenseTime and MiniMax. Neither the report nor [the news article](https://thehackernews.com/2026/09/anthropic-says-seven-china-based-ai.html) records an answer from the companies. So Qwen3.5 is not safe either, against the older reading below.
- My reading: Qwen3 (April 2025), Qwen3-VL (October 2025), Z-Image (November 2025) and Qwen3.5 (February 2026) came out **before** the alleged April to June campaign. Qwen3.8 (August 2026) and Qwen4 (December 2026) came after. **Avoid Alibaba models released after April 2026, and avoid MiniMax models.** Also avoid community merges that name Claude models in the title.
- The rule we must keep is about *our* training signal. A frozen vision encoder and human labels keep it cleanly. SigLIP 2 and DINOv2 are safer here than any language-model judge.

### CPU time to embed 1,000 pictures on this machine

Machine seen: 4 vCPU Intel Xeon 2.6 GHz with AVX-512, 15 GB memory. Time = published work per picture ([OpenCLIP table](https://github.com/mlfoundations/open_clip/blob/main/docs/model_profile.csv)) divided by an **assumed** 100 to 200 billion operations per second. **Not measured.** SigLIP 1 rows stand in for SigLIP 2 (same shapes).

| Encoder | GFLOPs per picture | Minutes per 1,000 pictures |
|---|---|---|
| SigLIP 2 B/16, 224 px (and PE-Core-B) | 35 | 3 to 6 |
| ViT-L/14, 224 px (CLIP-L, DINOv2-L at 224) | 162 | 14 to 27 |
| ViT-H/14, 224 px (PickScore, HPSv2) | 335 | 28 to 56 |
| ViT-L/14, 336 px / SigLIP 2 L/16, 384 px | 382 / 384 | 32 to 64 |
| **SigLIP 2 So400m/14, 384 px** | 670 | **56 to 112** |
| Qwen3-VL-2B, one pass, picture shrunk to 448 px | about 1,000 to 2,000 [assumed] | about 90 to 330 |

So all existing pictures (a few hundred) and 2,000 new ones embed **free, in one night at most**. The judge head trains in seconds.

## 2. Generators of 8B parameters or fewer

### 2a. Text to picture: usable

| Model | Maker | Size | Licence | Fine-tune and train on outputs? | Memory | Speed | Trainer support |
|---|---|---|---|---|---|---|---|
| **[FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)** (4 steps) | Black Forest Labs | 3.88B + Qwen3-4B text encoder | **Apache-2.0** ([file](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/blob/main/LICENSE.md)) | **Yes** | 13 GB (maker); 20.0 GiB peak without offload | **1.30 s on a 4090 at 1024 px** [[measured, one user](https://discuss.huggingface.co/t/flux-2-klein-4b-vs-z-image-turbo-on-an-rtx-4090-1-30-s-vs-4-50-s-same-prompts/192513)] = 2,770/h | Flow-Factory |
| **[FLUX.2 klein Base 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B)** (50 steps) | same | 3.88B | **Apache-2.0** | **Yes**; maker recommends it for LoRA | 13 GB | about 22 s on a 4090 [derived] = 160/h | Flow-Factory, ai-toolkit, diffusers |
| **[Z-Image](https://huggingface.co/Tongyi-MAI/Z-Image)** (28 to 50 steps) | Alibaba Tongyi | 6.15B + Qwen3-4B | **Apache-2.0** ([file](https://github.com/Tongyi-MAI/Z-Image/blob/main/LICENSE)) | **Yes**. [Report](https://arxiv.org/abs/2511.22699) says it did not distil other models and filtered out AI pictures | 24 GB is tight; use 48 GB | slow: up to 100 passes | Flow-Factory, ai-toolkit, diffusers |
| [Z-Image-Turbo](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo) (8 to 9 steps) | same | 6.15B | Apache-2.0 | Yes, but maker marks it *not* fine-tunable | 22.7 GiB peak [measured] | 4.50 s on a 4090 [measured, same source] = 800/h | Flow-Factory, ai-toolkit |
| [MOSS-Image Base / SFT](https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base) (Oct 2026) | OpenMOSS / MOSI | 5.08B + Qwen3.5 encoder | Apache-2.0 | Yes. AI pictures removed; captions by Gemma 4 ([report](https://arxiv.org/abs/2610.23374)) | not checked | not found | ai-toolkit; not in Flow-Factory's list |
| [ERNIE-Image / Turbo](https://huggingface.co/baidu/ERNIE-Image) (Apr 2026) | Baidu | 8.03B | Apache-2.0 | Yes | 24 GB | not found | ai-toolkit |
| [Iris-3B](https://huggingface.co/speridlabs/iris-3b) (Oct 2026) | Sperid Labs | 2.99B + Qwen3-VL-4B | Apache-2.0 | Yes | 8.4 GB RAM in a CPU build | turbo 0.7 s on H100 [maker] | ai-toolkit |
| [SANA 1.5](https://huggingface.co/Efficient-Large-Model/SANA1.5_1.6B_1024px_diffusers) / [SANA-Sprint](https://nvlabs.github.io/Sana/Sprint/) | NVIDIA, MIT | 0.6B, 1.6B, 4.8B + Gemma-2-2B | Apache-2.0, plus Gemma terms for the text encoder | Yes | under 8 GB with 4-bit | Sprint 0.3 s on a 4090 [maker] = 12,000/h | NVIDIA's own RL code (Sol-RL), diffusers |
| [SDXL base](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0) | Stability AI | 2.57B | [OpenRAIL++-M](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/LICENSE.md) | Yes; use limits must be passed on, also to models trained on its outputs to imitate it | not checked | 2.0 s for 30 steps on a 4090 [vendor page, unverified] | diffusers DPO LoRA script |
| [Lumina-Image 2.0](https://huggingface.co/Alpha-VLLM/Lumina-Image-2.0) | Alpha-VLLM | 2.61B | Apache-2.0 | Yes | not checked | not checked | ai-toolkit |
| [CogView4-6B](https://huggingface.co/zai-org/CogView4-6B) | Zhipu | 6.37B | Apache-2.0 | Yes | not checked | not checked | not in either trainer's list |
| [PixArt-Sigma](https://huggingface.co/PixArt-alpha/PixArt-Sigma-XL-2-1024-MS) | PixArt | 0.61B | OpenRAIL++ (weights) | Yes, use limits | small | not checked | old |
| [PRX 1024](https://huggingface.co/Photoroom/prx-1024-t2i-beta) | Photoroom | 1.17B | Apache-2.0 | Yes | small | not checked | own code |

### 2b. Text to picture: out, and why

| Model | Reason |
|---|---|
| [MiniMax-H3-Image](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE) | **Licence excludes the United States**, EU, UK and South Korea, and bans using outputs to improve other AI. Maker accused of distilling Claude. |
| [FLUX.3 Image Klein](https://huggingface.co/black-forest-labs/flux-3-image-klein-base), 5.6B, Oct 2026 | "FLUX Kommunity License": free under $5M revenue and for research. **Gated; I could not read the file**, so training on outputs is unknown. 50-step base takes 12.5 s on a 5090. Best upgrade if the owner accepts the terms. |
| [Qwen-Image-2.1](https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE), 7.1B, Sep 2026 | Qwen Research licence, non-commercial. Outputs may train models with a "Built with Qwen" label. Released after the alleged campaign. |
| [SD3.5 medium](https://huggingface.co/stabilityai/stable-diffusion-3.5-medium), 2.5B | Best-studied RL model, but gated. Stability Community licence bans using it **or its outputs** to build any foundation model other than its own derivatives. Tuning SD3.5 itself is fine. Clause read in the [sd-turbo copy](https://huggingface.co/stabilityai/sd-turbo/blob/main/LICENSE.md) of that licence. |
| FLUX.2 klein 9B, FLUX.1-dev | Non-commercial. FLUX.1-dev bans training a competing model on outputs ([text](https://github.com/black-forest-labs/flux/blob/main/model_licenses/LICENSE-FLUX1-dev)). |
| FLUX.1-schnell 11.9B, Chroma1-HD 8.9B, Krea 2 12.8B, Boogu 10.3B, Nucleus 16.9B, HiDream 17.1B, Qwen-Image 20.4B, GameAsset-Tex | Over 8B, or too new to trust. |
| Anima, Fibo 2.0 | Non-commercial. |

### 2c. Picture or text to 3D

| Model | Size | Licence | Memory, speed | Note |
|---|---|---|---|---|
| **[TRELLIS.2-4B](https://github.com/microsoft/TRELLIS.2)** (Microsoft) | 4B | **MIT** | 24 GB or more; about 3 s, 17 s, 60 s per asset at 512, 1024, 1536 (maker, on H100) | Best allowed choice. Training code is public. Its renderers [nvdiffrast](https://github.com/NVlabs/nvdiffrast/blob/main/LICENSE.txt) and nvdiffrec are **research or evaluation only**: use another renderer for the game. |
| [TRELLIS-text-xlarge](https://huggingface.co/microsoft/TRELLIS-text-xlarge) | not checked | MIT | not checked | Direct text to 3D |
| [Direct3D-V3](https://huggingface.co/wushuang98/Direct3D-V3) (Nov 2026) | not checked | MIT | not checked | Default pipeline pulls in Qwen-Image-2.1 (research only) and DINOv3. Training code not out. |
| [TripoSG](https://huggingface.co/VAST-AI/TripoSG) | 1.44B | MIT | not checked | Shape only |
| [Step1X-3D](https://github.com/stepfun-ai/Step1X-3D) | not checked | Apache-2.0 | not checked | |
| [SAM 3D Objects](https://github.com/facebookresearch/sam-3d-objects/blob/main/LICENSE) | not checked | SAM License (custom, no output ban found) | gated | |
| [Hunyuan3D 2.x](https://huggingface.co/tencent/Hunyuan3D-2.1/blob/main/LICENSE) | - | Tencent community | - | **Out: outputs may not improve any other AI model**; not valid in EU, UK, South Korea |
| Stable Fast 3D | 1.0B | Stability community, gated | - | Same output ban as SD3.5 |
| Apple FLiTo, Meta ActionMesh V2, Meta grog3d | - | research / non-commercial | - | Out |

**Correction, 28 December: wrong, see 09. Public code trains the shape stage of TRELLIS.** Earlier text: Training a 3D model by reward is out of reach here: I found no ready trainer for it, and each step needs mesh decoding and several renders. **Tune the 2D picture model, then use TRELLIS.2 frozen to turn a few finalists into 3D.**

### 2d. Small code models (if monsters stay code-built)

| Model | Size | Licence |
|---|---|---|
| [Qwen2.5-Coder-7B](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) (1.5B also) | 7.6B / 1.5B | Apache-2.0 |
| Qwen2.5-Coder-3B | 3.1B | Qwen Research, non-commercial: avoid |
| Qwen3-Coder | smallest is 30.5B total | too big |
| [Qwen3-4B, 8B](https://huggingface.co/Qwen/Qwen3-8B), [Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B) | 4.0B / 8.2B / 4.7B | Apache-2.0 |
| [Olmo 3 7B](https://huggingface.co/allenai/Olmo-3-7B-Instruct) (Ai2), [Granite 4.0 tiny](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) (IBM), [Ministral 3 3B](https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512) | 7.3B / 6.9B / 3.8B | Apache-2.0 |

The Mythos monster code was written by Claude, so it cannot be used as training examples for any of these.

### 2e. Traps in the training tools

- Flow-Factory's klein recipe points to a sample data set named `sharegpt4o_image_mini` (GPT-4o pictures by its name). Do not train on it. Use our own prompts.
- **Prompts are training data too.** Prompts written by Claude would break the rule. Use prompts written by the owner, or a word-list program.
- Flow-Factory's klein recipe assumes **8 GPUs**, 384 px, 8 steps, guidance 4, 48 prompts x 16 pictures = 768 pictures per round. We need our own one-GPU recipe. The offline DPO example file is for SD3.5; klein is listed as supported but has no ready DPO recipe.

## 3. Runpod prices

Source: [runpod.io/pricing](https://www.runpod.io/pricing), page dated 15 December 2026, fetched 27 December 2026. Secure Cloud, on demand, one card, billed per second. Per-card pages for the 4090, A5000 and L40S show the same prices.

| GPU | Memory | $/h | Assumed speed, 4090 = 1 | $ per 1,000 klein pictures |
|---|---|---|---|---|
| RTX A5000 | 24 GB | **0.27** | 0.37 | 0.26 |
| RTX 3090 | 24 GB | 0.50 | 0.5 | 0.36 |
| A40 | 48 GB | 0.59 | 0.45 | 0.47 |
| L4 | 24 GB | 0.69 | 0.3 | 0.83 |
| RTX A6000 | 48 GB | 0.69 | 0.5 | 0.50 |
| L40 | 48 GB | 0.82 | not assumed | - |
| **RTX 4090** | 24 GB | **0.89** | 1 | **0.32** |
| **L40S** | 48 GB | 1.09 | 1.0 | 0.39 |
| RTX 6000 Ada | 48 GB | 1.09 | 1.0 | 0.39 |
| RTX 5090 | 32 GB | 1.39 | 1.35 | 0.37 |
| A100 PCIe / SXM | 80 GB | 2.09 / 2.19 | 0.9 | 0.84 / 0.88 |
| H100 PCIe / NVL / SXM | 80 / 94 / 80 GB | 2.89 / 3.19 / 4.39 | 1.5 / - / 2 | 0.70 / - / 0.79 |

Speed column is **assumed** from chip specifications, only to rank cards. L4 and A100 are poor value here.

Storage per GB per month: container disk $0.10; volume disk $0.10 running, **$0.20 stopped**; network volume $0.09 (fast tier $0.14). [No fee for data in or out](https://docs.runpod.io/pods/pricing). 150 GB of network volume = $13.50 a month. klein 4B and Base are 23.7 GB each to download.
At zero balance pods stop, and pods without a network volume are **deleted with their data**.

**Could not check: Community Cloud and spot prices.** The price API needs a working key. The FAQ on the pricing page says only on-demand pods are sold.

## 4. What the work costs

### 4a. Published speeds used

| Fact | Number | Source |
|---|---|---|
| klein 4B LoRA, normal fine-tuning, 512 px | 1,800 steps in under 1 h on a 4090 = at most 2 s per step | [BFL guide](https://huggingface.co/blog/black-forest-labs/flux-2-klein-lora) |
| Z-Image LoRA, 1,000 steps x 4 pictures | 5 H800 hours = 4.5 s per picture | [D-OPSD](https://arxiv.org/abs/2605.05204), Table 4 |
| Online RL, SD3.5-M 2.5B, 512 px | DiffusionNFT 0.408 H100 hours per 1,152 pictures = 1.3 s each; DiffusionART 1.2 s each | [FlowRDM](https://arxiv.org/abs/2612.16508), Appendix F |
| Online RL, FLUX.1 12B | 2.6 to 2.7 H100 s per picture | same |
| Flow-GRPO, SD3.5-M, 10 steps | 864 pictures in 768 s on H200 = 0.9 s each | [FDFO](https://arxiv.org/abs/2603.12893), Table 2 |

Derived for klein 4B at 512 px: DPO about 5.4 s per pair on a 4090 (two pictures, plus a frozen copy of the model: 2.7 x one step). RL about 1.5 H100 s, so about 2.7 s per picture on a 4090. At 1024 px, times 4.3.

### 4b. Cost per job (one run)

| Job | Low | **Likely** | High |
|---|---|---|---|
| Generate 2,000 pictures, 1024 px | A5000, 4-step: 2.0 h, $0.53 | **4090, 4-step: 0.7 h, $0.64; with set-up about 2 h, $2** | Base at 50 steps: 12.8 h, $11.40 |
| Embed 2,000 pictures | CPU: $0 | **CPU overnight: $0** | GPU: minutes, under $0.10 |
| LoRA by DPO, 1,000 pairs | 512 px, 1 pass: 1.5 h, $1.33 | **512 px, 3 passes: 4.5 h, $4.00** | 1024 px, 5 passes: 32 h, $28.40 |
| Online RL | 5,000 pictures, 512 px: 3.8 h, $3.34 | **20,000 pictures, 512 px: 15 h, $13.35** | 20,000 pictures, 1024 px: 64 h, $57.40 |
| Z-Image DPO, 1024 px, 3 passes (fallback) | | H100 PCIe: 10.5 h, $30 | |

These are estimates. The first hour of any rental must time 20 real steps and redo this table.

### 4c. Whole project

| Stage | Content | Likely $ |
|---|---|---|
| A | 2,000 pictures to rate, trainer smoke test | 5 to 10 |
| B | DPO: 3 arms x 2 seeds, 512 px, 27 h, plus 40% waste | 34 |
| C | RL: 3 runs of 20,000 pictures, 512 px, 45 h, plus 40% waste | 56 |
| D | 5,000 test pictures | 2 |
| Disk | 150 GB for one month | 14 |
| **Total** | | **about 110 to 115** |

Low case (A, one small B run, no C): about $10 to $15. High case (B and C at 1024 px with the same seeds): **over the limit, not allowed**. Suggested cap $150, released in steps: $10, then $40, then the rest after gate 1.

### 4d. What small-budget RL can and cannot show

- Full published runs are out of reach: 500 updates on SD3.5-M = 288,000 pictures and 97 to 128 H100 hours, or **$280 to $370** at the cheapest H100 price here. DiffusionNFT needed 204 hours.
- But gains come early. FlowRDM's 50-update test (28,800 pictures) already reached 0.80 to 0.81 on GenEval; DiffusionNFT's paper gives 0.24 for the untrained model without guidance. That is a **checkable, noise-free reward**. A taste judge trained on a few hundred labels will be far noisier.
- Reward hacking is documented: Flow-GRPO saw variety collapse without a KL penalty, and smaller groups of pictures per prompt collapsed. [DRaFT](https://arxiv.org/abs/2309.17400) models collapsed to near-identical high-scoring pictures. [Diffusion-SDPO](https://arxiv.org/abs/2511.03317) found plain DPO can lower picture quality.
- Two cheap comparisons cost almost nothing and must be in the plan: **best-of-N picking by the judge** (no training) and DPO on **shuffled labels**.
- FDFO learns from pairs of pictures and their reward difference, which matches pairwise taste. Worth watching; not in Flow-Factory's list.

### 4e. What is free on this machine

- Yes: all embedding, all judge heads, cross-validation, statistics, rating pages, DPO data preparation.
- No, for bulk pictures. [FastSD CPU](https://github.com/rupeshs/fastsdcpu/blob/main/Readme.md) publishes 1.7 s (SD Turbo, 512 px) and 10 s (SDXL Lightning, 768 px, 2 steps) on a 12-core i7-12700; this machine is several times weaker [assumed]. klein 4B runs on CPU in 8 GB at 512 px, no speed given; I estimate **2 to 8 minutes per picture**, so 2,000 would take 3 to 11 days.
- SANA-Sprint 0.6B may take about 1 minute per 1024 px picture [assumed]. That is fine for a few dozen, not 2,000. The same 2,000 cost $0.64 on a rented card.

## 5. Free or other options

| Option | What you get | Limits | Owner's yes? |
|---|---|---|---|
| [HF ZeroGPU](https://huggingface.co/docs/hub/spaces-zerogpu) | Free account: **5 GPU minutes a day** on half an RTX Pro 6000 (48 GB); up to 2 own Spaces if the account is over 30 days old with a verified email | Gradio apps only, no long training. About 230 klein pictures a day at 1.3 s [derived], so 2,000 in about 9 days | Yes: makes a Space |
| HF PRO | [$9 a month](https://huggingface.co/pricing): 40 GPU minutes a day, $2 credit, extra at $1 per 10 minutes | A paid plan | Yes: spending |
| [HF Inference Providers](https://huggingface.co/docs/inference-providers/pricing) | Free users now get **no** credit | Paid only | Yes |
| [HF Jobs](https://huggingface.co/docs/hub/jobs-pricing) | L40S $1.80, A100 $2.50, RTX Pro 6000 $2.75, H200 $5.00 per hour, billed by the minute | Dearer than Runpod except H200 ($5.29 there). Useful backup, no new account | Yes: spending |
| [Kaggle](https://www.kaggle.com/docs/efficient-gpu-usage.md) | 30 GPU hours a week or more; its page names P100, other sites say two T4 cards | 16 GB cards, tight for klein. Phone check. Terms page opened but not read | Yes: account, terms |
| [Colab](https://research.google.com/colaboratory/faq.html) | Free GPU, type varies | Not guaranteed, up to 12 h, no remote control or background workers on the free tier, no multiple accounts | Yes: account, terms |

None beats $0.64 for 2,000 pictures. Kaggle could save about $30 on DPO but adds an account, 16 GB limits and set-up risk. Not worth it.

## 6. Recommended stack

1. **Encoder:** SigLIP 2 So400m/14-384, frozen, Apache-2.0. DINOv2-L as second view, Apache-2.0. On CPU, free.
2. **Judge head:** Bradley-Terry logistic model with strong shrinkage on frozen features, plus theme as a control. PAMELA ([paper](https://arxiv.org/abs/2604.07427)) uses the same idea (frozen SigLIP 2 plus a small network) and can supply a starting point from many raters.
3. **Generator:** FLUX.2 klein Base 4B for training, klein 4B for fast sampling, both Apache-2.0.
4. **Trainer:** Flow-Factory 0.6.1, Apache-2.0, offline DPO on **human** pairs first. Online RL only if the judge passes gate 1.
5. **GPU:** one RTX 4090 at $0.89/h, 512 px training.

**Fallback:** Z-Image 6B (Apache-2.0), same trainer, L40S or RTX 6000 Ada 48 GB at $1.09/h. If the trainer fails: SDXL (OpenRAIL++-M) with the diffusers DPO script (Apache-2.0), 24 GB card.

Decisions only the owner can make: accept gated terms (DINOv3, FLUX.3 klein, SD3.5); fix the Runpod key; accept that klein and Z-Image use a frozen Alibaba text encoder (Qwen3-4B, April 2025, before the alleged campaign).

## 7. Not checked, or weak

- Community and spot prices (API key refused).
- FLUX.3 klein and SD3.5 licence files (gated). SAM 3D memory and size. Kaggle terms text.
- Training data of FLUX.2 klein: the model card does not describe it.
- klein DPO or RL on one 24 GB card: no published run found. Memory fit is my estimate.
- The 4090 speeds come from one user's post. All CPU times are estimates.
- "None named" for AI-made training content means no mention found by word search of the paper; it is not proof.
- Papers: I searched the full text of 20+ papers for models, licences and compute and read those sections (FlowRDM section 4 to 5 and Appendix F, FDFO Appendix B, DiffusionNFT method and set-up, D-OPSD Appendix C to D). **I did not read any paper from start to finish.**
