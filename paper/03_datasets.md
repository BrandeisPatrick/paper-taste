# 03. Public data sets of human visual preference

> Written for an earlier plan (pictures, monsters). Facts and links still hold, advice may be outdated. The valid rules are in `plan/`; above all, old Mythos ratings never teach anything.

Date: 27 December 2026. Scope: which outside human ratings may pretrain or test a judge of one person's taste in 3D fantasy monsters. No model was run and nothing needing a login was opened.

**How to read the "checked" marks.** [D] = I opened the data file and counted. [C] = read on the data card, repository or licence text. [P] = read in the paper. [S] = second-hand (another paper or a search result). Numbers marked [D] are my own counts and can be redone from the links.

"Pairwise accuracy" below means: take two pictures one person judged differently and ask how often the guess gets their order right. A coin scores 50%.

## 1. Short answer

1. **Smallest set to pretrain the judge while keeping personal signal: LAPIS + open-image-preferences-v1.** Neither needs a picture from OpenAI, Google, Midjourney or Claude. Both keep a rater ID. One owner decision is needed first: LAPIS is non-commercial.
2. **PAMELA is the best match in kind (AI pictures, 199 raters, about 14 raters per picture), but it is not clean yet.** Its pictures come from FLUX.2 and Google's Nano Banana, and the release does not say which picture came from which. Do not train on it until the owner and the authors have answered (section 7).
3. **TASTE (purvanshi) should be test only.** All 644 pictures come from four commercial generators, there are only 10 raters, and it is graphic design. The data card itself tells users to check the generators' terms.
4. **3DGen-Bench could not be opened.** It needs a login and sharing contact details. Whether it keeps rater IDs is unknown. Its 3D models carry the licence of each generator, not MIT.
5. **New and closest to Mythos: Rapidata "Text-to-3D with LLM code"** (CC BY 4.0, 256,660 comparisons, last updated 15 December 2026). Models write code that builds a 3D object, which is also how the Mythos monsters were made (Blender scripts); people pick the better one. 100 of 500 prompts are animals and creatures, 10 are fantasy creatures. It includes Claude models: every row with a Claude model must be dropped before any training. IDs exist for only 2.6% of votes, so it teaches general taste, not personal taste.
6. **No public set holds many votes per person on fantasy monsters or game creatures.** I found none after a wide search. The owner's own ratings stay the only source for the target domain.

### Numbers that should shape the plan

| Question | Number | Source |
|---|---|---|
| How well do *other people* predict one person's choice? | PAMELA 65.8% (195 raters), LAPIS 65.7% (553 raters), TASTE overall preference 62.4% (10 designers), HPDv2 test 82% (10 raters) | [D] |
| How far do raters differ on that? | PAMELA raters range from 48% up; the lowest tenth is at or below 57% | [D] |
| How often do two raters agree on a pair? | open-image-preferences 58%; Rapidata 3D creatures 70% | [D] |
| How steady is one person on a repeat? | Pick-a-Pic v1: same answer on 79.8% of 1,602 repeated pairs (688 users; 87% of repeats came within a minute, so this flatters steadiness). LAPIS: correlation 0.72 on 614 repeats from 63 people. XPASS-Vis: 0.57 to 0.59 | [D], [D], [P] |
| What do personal ratings add over the crowd? | +5.2 points on PAMELA (95% interval 4.5 to 5.9; 145 of 152 people gained), +2.3 on TASTE | [P] [2612.05377](https://arxiv.org/abs/2612.05377) |

Reading: a good crowd judge lands near 65% and personal data adds a few points. Steadiness on repeats suggests a rough ceiling near 80%, not 100%; the owner's own steadiness is still unmeasured. Published gains from personalisation are small, so a test with 62 picks cannot see them.

## 2. The three sets named by the owner

### bethgelab/PAMELA
[Data](https://huggingface.co/datasets/bethgelab/PAMELA) · [paper](https://arxiv.org/abs/2604.07427) (relevant sections read)
- **Licence.** One tag, CC BY 4.0, for the whole release [C]. No separate statement on the pictures or the generators' terms.
- **Pictures.** 5,077, made with "Flux 2 and Nano Banana" [P]. 1,977 art pictures use LAPIS prompts, 3,100 are photo-like. **No field names the generator**, and 60 sampled files carry no metadata and are resized to 512 px [D]. The two makers cannot be separated from the release.
- **Raters.** 199, IDs kept, 69,904 scores on a 1 to 5 slider. Per rater: minimum 26, median 200, mean 351, maximum 1,394. 13.8 raters per picture [D].
- **Repeats.** None [D]. Steadiness cannot be measured, so taste and noise cannot be separated: picture 25%, how generous the rater is 20%, the rest (taste plus noise) 55% of the spread [D].
- **Fit 3/5.** AI pictures and dense raters, but landscapes, portraits, products and food. Only a handful of captions mention a dragon, monster or creature, and some of those are snapdragons and a Monstera plant [D].

### purvanshi/TASTE
[Data](https://huggingface.co/datasets/purvanshi/TASTE) · [paper](https://arxiv.org/abs/2605.20731) (method sections read)
- **Licence.** MIT for ratings and pictures (Copyright 2026 Lica). The card adds that each generator has its own terms and users "should still consult the relevant generator's TOS" [C].
- **Pictures.** 644: GPT Image 1.5, Nano Banana 2, FLUX.2 [max], Seedream 5.0 Lite, 161 each [D], generated through fal.ai [P].
- **Raters.** 10 paid designers in two separate groups of 5, IDs kept. 14,460 rank rows (the card's "~50k" is wrong). For overall preference each designer ranked 4 pictures for about 80 prompts [D].
- **Repeats.** None [D]. **Fit 2/5** (posters, logos, flyers).

### 3DGen/3DGen-Bench (now 3DTopia/3DGen-Bench)
[Data](https://huggingface.co/datasets/3DTopia/3DGen-Bench) · [paper](https://arxiv.org/abs/2503.21745) (data, annotation and licence sections read)
- **Licence.** Prompts and votes MIT. "The 3D assets follow the original licenses of the respective methods" [P]. I did not check all 19 methods one by one.
- **Access.** Automatic approval, but only after login and sharing contact details: needs the owner's yes. README and files return "restricted". **I could not verify the fields.**
- **Size [P].** 11,220 models, 1,020 prompts, 13,680 pairs voted by 47 paid annotators on five questions (114,576 raw votes before cleaning), plus 8,045 anonymous public votes. About half the packs were labelled by two people; nobody is described as judging the same pair twice.
- **Rater ID:** unknown, the paper does not mention one. **Fit 3/5:** real 3D, but 2022 to 2024 quality.

## 3. Main table, sorted by usefulness here

"Train?" applies the project rule: no Claude content, and makers' terms that allow it.

| # | Data set | Maker | Licence: ratings / pictures | Generators | Size | Rater ID? | Repeats? | TRAINING here? | Fit | Use |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | [open-image-preferences-v1-results](https://huggingface.co/datasets/data-is-better-together/open-image-preferences-v1-results) | Hugging Face / Argilla community | Apache 2.0 / Apache 2.0 tag plus model licences | FLUX.1 [dev], Stable Diffusion 3.5 Large | 248 raters, 10,000 pairs, 30,080 votes; 3 per pair. Median 14 per rater; 44 raters have 100+, 24 have 200+, 11 have 500+, top 5,519 [D] | **Yes** | No | **Yes for a judge**, pictures and votes only. **Ask** before its reward trains a generator (section 5) | 4 | Pretrain, personal and general. Has Fantasy art (782 pairs), 3D Model (870), Anime (848) |
| 2 | [LAPIS](https://huggingface.co/datasets/asmaerten/LAPIS) (cleaned October 2026) | KU Leuven | CC BY-NC 4.0 / same tag; pictures from WikiArt, some by modern artists | None: human art | 555 raters, 11,723 works, 281,174 scores; median 479 per rater, 24 raters per picture [D] | **Yes** | Not by design: 614 repeats, 63 raters [D] | **Yes if non-commercial**; ask | 3 | Pretrain the personal part |
| 3 | [PAMELA](https://huggingface.co/datasets/bethgelab/PAMELA) | Univ. Tübingen, KU Leuven | CC BY 4.0 / same tag | FLUX.2 (version not stated), Google Nano Banana, not labelled | 199 raters, 5,077 pictures, 69,904 scores, median 200 | **Yes** | No | **Unclear**: Google and BFL terms | 3 | Test now. Train if cleared |
| 4 | [Rapidata Text-to-3D with LLM code](https://huggingface.co/datasets/Rapidata/text-to-3d-with-llm-code) | Rapidata | CC BY 4.0 / same tag; clips by 39 models | GPT-6.x, Gemini, Grok, **Claude Opus 5.5, Fable 5.1 and 5.2**, Qwen, GLM, DeepSeek, Kimi, others | 256,660 rows, 2.44 million votes, 500 prompts, about 5 votes per row. Creature prompts: 51,228 rows; fantasy creatures: 5,115 [D] | Mostly no: 64,015 votes (2.6%) from 20,033 people, only 45 with 30+ [D] | 18 | **Part.** Drop the 42,241 Claude rows. The strict subset (both models MIT or Apache) is 4,826 pairs, 987 on creatures [D]. The rest: ask | **5** | Test: does the judge work on code-built 3D? Later a small general 3D adapter |
| 5 | [Pick-a-Pic v1](https://huggingface.co/datasets/pickapic-anonymous/pickapic_v1) ([no-image copy](https://huggingface.co/datasets/CarperAI/pickapic_v1_no_images_training_sfw)) | Tel Aviv Univ., Stability AI | **Unclear.** The original pages no longer open without login. The anonymous copy states none, a third-party copy says MIT | Dreamlike Photoreal 2.0, SDXL alpha and beta, SD 2.1 | No-image copy: 3,295 raters, 294,418 choices, median 19; 608 raters have 100+, 135 have 500+ [D] | **Yes** | 1,602 pairs | **Unclear**: ask | 3 | Largest personal set. No pair was judged by two users, so personal and crowd taste cannot be told apart. About 4.5% monster-like prompts |
| 6 | [HPDv2, test part](https://huggingface.co/datasets/ymhao/HPDv2) | CUHK MMLab | Apache 2.0 / same tag | SD 1.4 and 2.0, CogView2, **DALL-E 2**, others, COCO photos | 10 raters **each ranked the same 400 sets** of 9: 14,400 pairs per rater [D]. Training part: 645,090 pairs, no ID [D] | **Test part only** | No | **No** (OpenAI pictures, no model names in the training file) | 3 | Test the method: same items, every rater |
| 7 | [Rapidata image-to-3D](https://huggingface.co/datasets/Rapidata/image-to-3d-single-object-human-feedback-benchmark) | Rapidata | CC BY 4.0 / same tag | TRELLIS 1 and 2, Hunyuan3D, Meshy, Tripo, Rodin, Seed3D, SAM 3D, others | 79,657 rows, 522,918 votes, 381 input pictures (162 tagged GPT Image) [D] | Part: 120,920 votes from 22,468 people; 424 have 30+, 131 have 50+, 13 have 100+ [D] | 2 | **Mostly no.** Tencent bars using outputs to improve other models. Only 732 rows are TRELLIS against TRELLIS.2 (both MIT) | 4 | Test only. Asks about geometry and faithfulness, not liking |
| 8 | [Rapidata, more votes on set 1](https://huggingface.co/datasets/Rapidata/open-image-preferences-v1-more-results) | Rapidata | Apache 2.0 | As set 1 | 17,192 pairs, about 11 votes each in the rows I saw | No | No | **Yes for a judge**, as set 1 | 4 | Optional: firmer general signal on pictures already used |
| 9 | [TASTE](https://huggingface.co/datasets/purvanshi/TASTE) | Lica, Contra Labs | MIT / MIT plus "check generator terms" | GPT Image 1.5, Nano Banana 2, FLUX.2 [max], Seedream 5.0 Lite | 10 raters, 644 pictures, 14,460 rank rows | **Yes** | No | **No**: four commercial makers | 2 | Test only |
| 10 | [3DGen-Bench](https://huggingface.co/datasets/3DTopia/3DGen-Bench) | Shanghai AI Lab, CUHK and others | MIT / each method's own | 19 older 3D methods | 47 annotators, 13,680 pairs, 11,220 models [P] | Unknown | Unknown | **Unclear**: login, mixed asset licences | 3 | General 3D test, if the owner accepts the access step |
| 11 | [PARA](https://arxiv.org/abs/2203.16754) | OPPO, Xidian Univ. | "Academic research" [S]; site text not readable without running it / CC and Unsplash photos | None | 438 raters, 31,220 photos, about 25 per photo; about 1,843 per rater [S] | **Yes** | 5 per 80-picture session [P]; whether released: not checked | **Unclear**, probably research only | 2 | Standard benchmark for comparing with papers |
| 12 | [EVA](https://github.com/kang-gnak/eva-dataset) | Kang and others | CC0 file in the repository / photos from a photo contest, rights not cleared there | None | 1,094 raters, 4,070 photos, 136,943 votes; median 27, 175 raters have 100+ [D] | **Yes** | No | **Unclear** (photo rights) | 1 | Spare |
| 13 | [FLICKR-AES and REAL-CUR](https://github.com/alanspike/personalizedImageAesthetics) | Rutgers, Adobe | "Research purpose only" / Creative Commons photos | None | 210 raters, 40,000 photos, about 952 per rater [S] | **Yes** | Not checked | Research only; ask | 1 | Spare |
| 14 | [Simulacra Aesthetic Captions](https://github.com/JD-P/simulacra-aesthetic-captions) | Pressman, Crowson | **CC0 / CC0** | Early latent diffusion, early Stable Diffusion (2022) | 176,939 scores, 146,372 pictures, 294 IDs [D]. 7,506 scores on monster-like prompts | **Looks like it, but do not trust it** (below) | See below | **Yes**, for general taste | 3 | Cleanest licence. Pictures are dated and the file is 87 GB |
| 15 | [ImageRewardDB](https://huggingface.co/datasets/zai-org/ImageRewardDB) | Tsinghua, Zhipu | Apache 2.0 | Mostly Stable Diffusion | Not counted | **No** (field list has no ID) [C] | No | Probably yes, general only | 2 | Not needed |
| 16 | [HPDv3](https://huggingface.co/datasets/MizzenAI/HPDv3) | Mizzen AI | MIT tag | FLUX.1 dev, Kolors, others, **331,955 Midjourney pictures** | 1.17 million pairs [C] | No, only vote counts | No | **No** as a whole; Midjourney rows out | 2 | Not needed |
| 17 | [Rapidata text-to-image](https://huggingface.co/datasets/Rapidata/text-to-image-human-feedback-benchmark) | Rapidata | CC BY 4.0 tag | Many commercial models | 932,422 rows, 454 GB | Not in the rows I saw | Not checked | **No**, mostly commercial makers | 2 | Not needed |
| 18 | [Human Creativity Benchmark](https://huggingface.co/datasets/contralabs/HumanCreativityBenchmark) | Contra Labs | CC BY 4.0 tag | GPT, Gemini, FLUX, Seedream, **Claude Opus 4.6**, video models | 31 professionals, 3,174 pairs, median 108 each [D] | **Yes** | 321 rows repeat a pair for the same person [D] | **No** | 1 | Not needed |
| 19 | [Hi3DBench](https://huggingface.co/datasets/3DTopia/Hi3DBench) | 3DTopia | MIT tag / mixed | 30 3D methods | Scores per object, not per person [C] | No | No | **Unclear** | 2 | 3D quality, not taste |
| 20 | [3DRewardDB](https://huggingface.co/datasets/yejunliang23/3DRewardDB) | DreamReward authors | Apache 2.0 | MVDream (SD 2.1) | 1,000 of 2,530 prompts released [C] | None stated | Not checked | Likely yes, general only | 2 | Not needed |
| 21 | [Objaverse++](https://huggingface.co/datasets/cindyxl/ObjaversePlusPlus) | Lin and others | ODC-By / each object's own | Human-made 3D | 10,000 objects labelled by people; the other ~790,000 labelled by a model [C] | No | No | Only the human part, if separable | 2 | Quality filter, not taste |
| 22 | [PIPBench](https://huggingface.co/datasets/AirRain03/PIPBench) | Wu and others, 2026 | CC BY-NC 4.0 | Open diffusion model, prompts written by GPT-5 | 76 real users, 650 cases, plus 175 **simulated** users [P] | Yes | Not checked | **No** (simulated users, GPT prompts) | 2 | Not needed |

### Found but not usable today

| Set | Why |
|---|---|
| [XPASS-Vis](https://arxiv.org/abs/2606.15629) | 129 raters, 6,526 items, about 681 each, 12 planned repeats per domain. Best design for steadiness. "Will be publicly available … upon acceptance"; I found no download |
| [DesignPref](https://arxiv.org/abs/2511.20513) | 20 designers, 12,000 interface pairs. TASTE's authors say it was not released; I found no download |
| [PPSD (CVPR 2026)](https://cvpr.thecvf.com/virtual/2026/poster/38681) | 767 users, about 70 pairs each, photo colour and tone. Release promised, none found [S] |
| PIGBench ([2511.19458](https://arxiv.org/abs/2511.19458)) | 75 user records, 5 to 15 sets each. Too small, no download found |
| [3D Arena](https://huggingface.co/datasets/3d-arena/3d-arena) | 123,243 votes from 8,096 users [P], median 8 each. The public files hold only 3D outputs. **The votes are not in the release** |
| [Artificial Analysis AA-3D v2](https://huggingface.co/datasets/ArtificialAnalysis/AA-3D-v2-Public) | 15 briefs only, no votes |
| [Arena-T2I-Training](https://huggingface.co/datasets/lmarena-ai/Arena-T2I-Training) | 992 prompts and checklists, no votes, no licence |
| [GenAI-Arena logs](https://huggingface.co/datasets/TIGER-Lab/GenAI-Arena-logs) | CC BY 4.0. Left out to be careful with privacy; not opened, so nothing is known against it |
| [Behance likes](https://mcauleylab.ucsd.edu/public_datasets/data/datasets.html) | 63,497 users, 178,788 items, 1,000,000 likes. Old picture features instead of pictures [S], likes only, no licence seen |
| datapointai picture sets on Hugging Face | CC BY 4.0 tag, but gated. Not opened |

Useful as **unrated pictures** to show the owner: [openart-mythic-creatures](https://huggingface.co/datasets/jaddai/openart-mythic-creatures), 12,933 public-domain museum works, CC0. It has no ratings. Leave out its captions, which were written by Gemma and checked by Gemini.

### Two traps
- **Simulacra IDs.** The card says a survey number acts as the user ID. In the file, all 176,939 scores carry the same ID as the person who *made* the picture, and 24,419 pictures have several scores under one ID that hardly agree (correlation 0.32; for comparison, 0.72 in LAPIS). My reading, not confirmed by the authors: the ID marks the prompt writer, not always the rater. Use it for general taste only.
- **Rapidata `userId`.** It appears only on votes synced in December 2026, the card does not document it, and it may vanish. We don't use or keep any details about the voters.

## 4. Which sets keep personal signal

A set can teach "how people differ" only if it has an ID, many votes per person, *and* several people on the same item.

| Set | Raters with 100+ votes | Raters per item | Personal signal usable? |
|---|---|---|---|
| LAPIS | 553 [D] | 24 | **Yes, strongest** |
| PAMELA | 160 [D] | 13.8 | **Yes**, if cleared |
| HPDv2 test | 10 [D] | 10 | Yes, test only. Raters mostly agree there (82%), so there is little to personalise |
| open-image-preferences | 44 [D] | 3 | Some; also gives the right look |
| Pick-a-Pic v1 | 608 [D] | 1 | Weak: each user judged their own prompts |
| Rapidata image-to-3D | 13 [D] | 5+ | Barely |
| Rapidata LLM code | 0 [D] | 5 | No |

## 5. What the makers' terms say

| Maker | Text read | What it means here |
|---|---|---|
| FLUX.1 / FLUX.2 [dev] | "You may not use the Output to train, fine-tune, or distill a model that is competitive with a FLUX Model." ([FLUX.1](https://github.com/black-forest-labs/flux/blob/main/model_licenses/LICENSE-FLUX1-dev), [FLUX.2](https://huggingface.co/black-forest-labs/FLUX.2-dev/blob/main/LICENSE.md)) | A judge does not make pictures, so it looks allowed. A generator trained with it is closer to the line |
| FLUX through BFL's own service | Users may not "use Output to train, distill or fine-tune any other AI models" ([terms](https://bfl.ai/legal/terms-of-service), revised 1 August 2026) | Much stricter: any model. It matters which route PAMELA and TASTE used |
| Stable Diffusion 3.5 | No use of outputs "to create or improve any foundational generative AI model" ([licence](https://huggingface.co/stabilityai/stable-diffusion-3.5-large/blob/main/LICENSE.md)) | Judge looks allowed. **Using that judge to improve a generator needs a decision** |
| Google Gemini / Nano Banana | "You may not use the Services to develop models that compete with the Services" ([terms](https://aistudio.google.com/docs/terms), effective 23 March 2026) | Unclear for a judge |
| OpenAI | Not allowed: "Use Output to develop models that compete with OpenAI." ([terms](https://openai.com/policies/row-terms-of-use/), effective 1 January 2026) | Unclear for a judge. I treat it as no |
| Tencent Hunyuan3D 2.0 and 2.1 | Bars using outputs or results to improve any other AI model; does not apply in the EU, UK and South Korea ([licence](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/blob/main/LICENSE)) | No for training |
| TRELLIS and TRELLIS.2 | MIT tag ([model](https://huggingface.co/microsoft/TRELLIS.2-4B)) | Yes |
| Open code-writing models in set 4 | Tags on the makers' own pages: DeepSeek V4 and V4.1 and GLM-5.3-Flash MIT; Qwen3.8-27B, Qwen4-35B-A3B and Inkling-2-Mini Apache 2.0; Kimi, Mistral Large 4, MiniMax, GLM-5.4, Muse Spark "other" | Only the MIT and Apache ones are in the strict subset |
| Midjourney, ByteDance, Ideogram, Recraft, xAI, Meta (SAM 3D), Meshy, Tripo, Rodin | **Not checked** (Midjourney's page refused the request) | Treat as no until read |

These terms bind the person who used the service. Whether they reach someone who downloads the pictures under CC BY or MIT is a legal question I cannot settle. The table takes the cautious side.

## 6. Recommendation

**Pretraining set (smallest that keeps personal signal)**
1. **LAPIS**: teaches how people differ. 555 raters, human art, no AI maker involved. Condition: the owner agrees to a non-commercial judge.
2. **open-image-preferences-v1-results**: brings AI pictures and the fantasy and 3D-render look, with IDs. Use pictures and votes, **not the prompts**: an unnamed language model rewrote them.

Why two: LAPIS alone has no AI pictures or creatures. open-image-preferences alone has only 44 raters with 100+ votes. If the owner says no to non-commercial data, set 2 alone remains, with much weaker personal signal.

**Add only after a clear yes**
- **PAMELA**, if the authors name the generator per picture and the route used. The FLUX part alone may be enough.
- **Rapidata LLM code, strict subset** (4,826 pairs, 987 on creatures; 1,854 and 361 of these answer "which looks better?"): small general adapter for the code-built 3D look.

**Testing only**
- **PAMELA and HPDv2 test**: does the personal method work on people we do not know, before the owner spends time? PAMELA has a published result to match (+5.2 points).
- **Rapidata LLM code, creature prompts** (22,969 "which looks better?" rows): does the general judge read code-built 3D creatures? Two voters agree on 70% of these, which limits any judge's score there.
- **TASTE**: optional second check.
- Mythos pictures, notes and judge calls: test only, as already decided.

**What outside data cannot do.** It cannot show how steady the owner is, nor what the owner likes in monsters. PAMELA, TASTE and HPDv2 have no repeats at all. Planned repeats of the owner's own picks are needed.

## 7. Questions for the owner

1. **LAPIS is non-commercial and Mythos is a game.** Is a judge used only for the paper, never to make Mythos assets for sale, acceptable? Its pictures come from WikiArt and include modern artists, so some paintings may still be under copyright whatever the tag says.
2. **PAMELA:** may we train on a CC BY 4.0 set whose pictures partly come from Google's Nano Banana, or only on a FLUX part if the authors can separate it? May we write to the authors? (Contacting people needs your yes.)
3. **open-image-preferences:** the pictures come from FLUX.1 [dev] and Stable Diffusion 3.5. Is it acceptable that a judge trained on them later acts as the reward for a generator? The Stability wording is the risk.
4. **Rapidata LLM code:** only the MIT and Apache subset, or also pairs with GPT, Gemini and Grok? Default: subset only. Claude rows are out either way.
5. **3DGen-Bench:** log in and share contact details to open it? Default: no, it is not needed.
6. **Pick-a-Pic v1:** use a set whose original page is gone and whose licence is unclear? Default: no training; only the steadiness figure above.
7. **PARA, FLICKR-AES, EVA:** research-only or unclear. Default: not used.

## 8. Not checked
- github.com pages were blocked from this machine, so I read those licences and data cards through raw.githubusercontent.com. The github.com links above were not opened as web pages.
- Fields, rater IDs and repeats of 3DGen-Bench; the 19 methods' licences.
- Full official terms of PARA; raw rater files of FLICKR-AES and PARA.
- AADB ([repository](https://github.com/aimerykong/deepImageAestheticsAnalysis): "research purpose only"; about 190 raters [S]). RichHF-18K (scores on Pick-a-Pic pictures, no rater ID among the listed fields; licence not found).
- ArtEmis, WikiArt Emotions, GPTEval3D votes, MHP, Pinterest sets: not opened.
- Who wrote the prompts of the Rapidata sets and of open-image-preferences.
- Whether the "open" models in set 4 were themselves trained on Claude outputs. This cannot be seen from a licence tag.
- Papers: I read the data, annotation and licence parts of PAMELA, TASTE, 3DGen-Bench, LAPIS, XPASS-Vis, 3D Arena, PIPBench and 2612.05377, not every page in full.
- Search is never complete. "None found" means not found on Hugging Face, arXiv and the web on this date.
