# 01. Personal judges: learning one person's visual taste

> Written for an earlier plan (pictures, monsters). Facts and links still hold, advice may be outdated. The valid rules are in `plan/`; above all, old Mythos ratings never teach anything.

Literature check for question 1. Date: 27 December 2026. Read-only: no model was run, no data set was downloaded beyond public web pages.

How to read this file
- "Read in full" = main text and the tables used here. "Relevant parts" = only the sections quoted. "Abstract only" and "search only" are marked.
- "Derived" = my arithmetic, not a number from the paper.
- "My estimate" = a judgement, not a measurement.
- Pairwise accuracy: how often the judge picks the item the person picked. Coin = 50%.

## 1. Short answer

1. A personal judge is real but small. On mixed pairs it beats the crowd model by about 5 to 8 points. On hard pairs made for the same brief it reaches only about 59 to 62%, with 360 labelled pairs per person or with 8 pairs plus a bank of other people's answers on the same pairs.
2. No paper found does our whole study: one person in depth, game-asset designs, measured self-consistency, a judge reused as a training reward, the same person judging the result blind, gates fixed in advance.
3. A small linear head on frozen image features is the best-supported method at this size. Fine-tuning a vision-language model on one person's labels does worse in three papers.
4. 31 test pairs cannot answer the question. About 150 to 200 within-theme test pairs are needed to tell 60% from a coin.
5. A judge at about 62% was still enough, in one 12-person study, for people to prefer designs picked by it from 16 candidates. Picking the best of N should therefore come before any training.

## 2. Closest work, paper by paper

### 2.1 Same kind of problem: design pairs or generated images, person kept separate

| Paper | Read | Data | Main numbers | Limits | Leaves open |
|---|---|---|---|---|---|
| [Efficient Personalization of Generative User Interfaces](https://arxiv.org/abs/2604.09876) (Apr 2026, v2 14 Sep 2026; MIT, CMU, Purdue) | in full | 20 people x the same 600 within-prompt UI pairs; then 12 new users | New user = weighted mix of 19 earlier people, 8 pairs chosen by expected information gain, 100 similar pairs retrieved. Accuracy 61.12% with 0 own answers, **62.05% with 8**. Others at 8: visual collaborative filter 59.80, full tuning 59.03, LoRA 58.92, GPT-5.2 + written rubric 57.98, GPT-5.2 direct 56.78, nearest neighbour near chance; generic UIClip 56.46. **Human test:** judge picks best of 16 candidates; win rate 60.35% vs 50.9 (written-profile judge), 47.5 (profile in prompt), 41.25 (no personal information) | Needs a bank of people who judged the same pairs. Own answers add only +0.93 points. At most 8 own answers tested. Generator never trained | Many labels from one person; training the generator; blind repeats |
| [DesignPref](https://arxiv.org/abs/2511.20513) (25 Nov 2025; CMU, Apple) | in full | 20 designers x 600 pairs (100 prompts x 4 variants). Looks like the same data as the row above (my inference: same counts and agreement figures) | 360 training pairs per person: personal last-layer fine-tune **60.16%**; pooled data 20 times larger 57.45; pooled same size 56.73; generic 55.07; CLIP B/32 46.68. GPT-5 57.70 with nothing, 58.89 with 8 personal examples. Two designers agree 62.4% | UIs written by GPT-5 and Gemini-2.5-Pro | Says it did not study how much data one person needs. No self-consistency |
| [Whose Taste Is It Anyway?](https://arxiv.org/abs/2612.05377) (3 Dec 2026) | in full | Re-analysis of PAMELA (152 people with 120+ ratings) and TASTE (10 designers) | PAMELA: crowd 65.6% to personal **70.7%** (+5.2, 145 of 152 people gain). TASTE within-brief pairs, about 360 training pairs: others' model 56.5% to personal **58.8%** (+2.3, 95% CI 0.9 to 3.8; 31 of 45 units gain) | No new data, replay only, not preregistered | Says it did not measure test-retest and names no universal number of ratings. No generation |
| [PAMELA](https://arxiv.org/abs/2604.07427) (8 Apr 2026; Tübingen, KU Leuven) | in full | 199 people, 69,904 ratings, 5,077 images, about 365 ratings each | New users 66.31% vs HPSv3 64.27%. On pairs where people disagree: 61.44% known users, **55.23% new users**. Without near-ties about 80%. **Human test** of prompt optimisation (6 users, 7,650 comparisons), Elo: own judge 1065, another person's judge 1038, no optimisation 1016, HPSv3 959, Q-Align 922 | Prompts optimised, no generator weights trained. 6 users | One person in depth; training; test-retest |
| [Personalize at Test Time](https://arxiv.org/abs/2610.09015) (6 Oct 2026; Penn State, BU, Meta) | in full | 631 Pick-a-Pic users with long histories, 50 test pairs each | Accuracy with 11-20 / 21-30 / 31-60 / 61+ own pairs: **73.1 / 74.6 / 77.1 / 78.2**; same model with shared weights 67.6 / 66.9 / 69.3 / 70.3. Used as reward (noise optimisation, SD3.5): 63.0% wins | Easy pairs (own prompts, mixed generators). **The wins were judged by GPT-5.5 holding a profile, not by the users** | Same person checking the result; retest |
| [TASTE](https://arxiv.org/abs/2605.20731) (v3 21 Sep 2026) | nearly all | 10 professional designers, 9 criteria x 80 briefs x 4 images | Ready-made judges 49.9 to 54.3% against the panel. Head on frozen Qwen3-VL-Embedding-2B 58.3%, pair-difference head 61.1%, LoRA on the encoder **52.8%**. One designer against the panel 74.1%. Vision-language judges choose by position in 44 to 87% of pairs | Predicts the panel, not a person | Personal prediction (done later by 2612.05377) |
| [Learning User Preferences for Image Generation Models](https://arxiv.org/abs/2508.08220) (11 Aug 2025) | in full | Pick-a-Pic v2, 2,267 training users, 70 test users, 8 reference pairs | 61.68% vs PickScore 57.72, HPS 56.85, ViPer 55.15, in-context 50.27 | 8 x A100. Reward test used Claude agents as fake users: **that data is off limits for training here** | Real person checking the result |
| [PIGReward](https://arxiv.org/abs/2511.19458) (21 Nov 2025) | relevant parts | 75 users in its own benchmark, 5 to 15 reference items | 84.91% on its own benchmark; 63.76% on Pick-a-Pic (GPT-4o with references 46.90) | The two results are far apart, so the 85% should not be used as a forecast. Win-rate values are in a figure, not read | Hard within-theme design pairs |
| [PPD](https://arxiv.org/abs/2501.06655) (11 Jan 2025, CVPR 2025) | relevant parts | Pick-a-Pic, 4 example pairs per user | **Trains generator weights** (cross-attention, DPO) for many users. 76% wins over Stable Cascade in the abstract, 81% over all users in the text | **Judged by GPT-4o, not by the users.** Shared model for thousands of users | One real person's labels, checked by that person |

### 2.2 Personal image aesthetics (ratings of photos and art)

| Paper | Read | Main numbers | What it means here |
|---|---|---|---|
| [Undertone](https://arxiv.org/abs/2609.27110) (v3 2 Dec 2026) | in full | Bayesian linear head on frozen features, prior learned from other raters. Rank correlation, PARA: prior only .640, +10 own ratings .648, +100 .676; own ratings only .325 (10), .606 (100). LAPIS: .421, .532, .627; own only .265, .554. From 100 to 500 ratings +.017 | Other raters are worth a lot below 100 own ratings and little near 1,000. Needs raters of *similar* images: the PARA prior loses .102 (10) and .054 (100) on LAPIS |
| [What Do VLMs Encode for PIAA](https://arxiv.org/abs/2604.11374) (13 Apr 2026, ACL Findings) | through main results | Ridge per user on frozen vision-language features, 100 ratings: .59 to .61 on PARA, .57 on LAPIS. LoRA .49 to .58 and .03 to .20. 10 examples in context .20 to .41, below no examples (.46 to .57) | Linear head beats LoRA and in-context. A 2B model is as good as 8B |
| [XPASS-Vis](https://arxiv.org/abs/2606.15629) (14 Jun 2026) | nearly all | 129 raters, 200+ items per domain. 100 own ratings: .539 / .366 / .504 (art, fashion, landscape) vs crowd .468 / .337 / .467 | Gain +.03 to +.07. Also the best recent test-retest source, see section 4 |
| [AI Outperforms Humans in PIAA](https://arxiv.org/abs/2605.14761) (14 May 2026) | in full | 30 people x 300 photos. Error on a 1-5 scale: system .543, fine-tuned network .550, GPT-4o .589, **person's own re-rating after 2+ weeks .590**, crowd mean .702 | "Beats the person's own retest" is partly an effect of the error measure, which rewards playing safe near the mean (my note). Interview added only 2.3% over the plain network |
| [PRAC](https://arxiv.org/abs/2607.15752) (17 Jul 2026) | results tables | FLICKR-AES rank correlation, 10 / 100 ratings: PAM (2017) .513 / .524; best 2022 .620 / .708; PRAC .692 / .778. PARA .707 / .733 | The standard benchmark curve: 10 to 100 ratings adds about .03 to .11 |
| [Modeling Art Evaluations from Comparative Judgments](https://arxiv.org/abs/2602.00394) (30 Jan 2026) | in full | 5 raters, about 140 training ratings each: r .26 to .40 for the person, .56 to .67 for the average rater. Comparisons took 10.7 s, ratings 27.3 s | A warning: 140 ratings and a ResNet were not enough; the authors call it not feasible. Pairs are faster |
| [LAPIS](https://arxiv.org/abs/2504.07670) (10 Apr 2025), [PARA](https://arxiv.org/abs/2203.16754) (31 Mar 2022) | abstract only | 11,723 artworks; 31,220 photos by 438 raters | The two usual data sets |

### 2.3 Personal feedback used straight in the generator

| Paper | Read | Finding |
|---|---|---|
| [MultiBO](https://arxiv.org/abs/2602.02388) (Feb 2026, ICML 2026) | relevant parts | One user steers one image over 50 rounds of picking; no reusable judge, no weights trained. 30 volunteers judged closeness to a target image, which is not taste |
| [PAPA](https://arxiv.org/abs/2607.00486) (Jul 2026, ECML PKDD 2026) | relevant parts | Trains a diffusion model directly from "user" likes with no judge. The likes came from a **classifier or a score model, not a person** |
| [ViPer](https://arxiv.org/abs/2407.17365) (24 Jul 2024) | abstract only | Learns taste from written comments on a few images |
| [ImageGem](https://arxiv.org/abs/2510.18433) (2025) | abstract only | 57K users and 242K LoRAs from a public site; behaviour, not ratings |

### 2.4 Names in the task that turned out to be about text
- SenseJudge, [2606.03189](https://arxiv.org/abs/2606.03189), and PARL, [2605.31545](https://arxiv.org/abs/2605.31545): personal judges for **text**, not images. Abstract only. The shared idea is a written rubric learned from a person's history.

## 3. How many labels, and how much gain

| Setting | Own labels | Population or generic | Personal | Gain |
|---|---|---|---|---|
| Mixed pairs, Pick-a-Pic (2610.09015) | 11-20 pairs | 67.6 | 73.1 | +5.5 |
| same | 61+ pairs | 70.3 | 78.2 | +7.9 |
| Mixed pairs, PAMELA (2612.05377) | about 75% of 120+ ratings | 65.6 | 70.7 | +5.2 |
| same, small budget | 40 ratings | | | +1.7 to +2.8 |
| **Within brief**, TASTE (2612.05377) | about 360 pairs | 56.5 | 58.8 | +2.3 |
| **Within prompt**, DesignPref | 360 pairs | 57.45 pooled | 60.16 | +2.7 |
| **Within prompt**, 2604.09876 | 8 pairs + bank of 19 people | 61.12 | 62.05 | +0.9 |

- When does personal overtake the crowd? With a good prior, from the first labels, but 1 to 5 ratings add almost nothing (at most +.003, Undertone). **Without** a prior, 100 own ratings are still below the crowd prior on PARA (.606 vs .640) and above it on LAPIS (.554 vs .421).
- Look-alike pairs are harder: in the PAMELA re-analysis accuracy was about 67% on random test pairs and about 63% on visually similar ones.
- Training only on look-alike pairs hurts: -1.35 points and less stable taste directions (2612.05377, 87 people). Mix easy and hard pairs in training.
- No paper found gives a 100 / 200 / 400 curve for one person on within-theme design pairs. That curve would be new.

## 4. How consistent people are with themselves

| Source | Read | What was repeated | Result |
|---|---|---|---|
| [PPaint](https://arxiv.org/abs/2605.19776) (20 May 2026) | relevant parts | 30 **pairs** per expert, 15 experts, Chinese paintings, same session, 10+ items apart | **Same answer 78.3 to 93.3%** across experts |
| 2604.09876 | in full | 13 people revisit 106 split pairs, **seeing their old answer** | 92.7% kept. Not blind, so too high |
| XPASS-Vis | nearly all | 12 items per domain, within two weeks | r **.57 / .58 / .59** (art, fashion, landscape) |
| [Vessel and Rubin 2010](https://pmc.ncbi.nlm.nih.gov/articles/PMC3662030/) | relevant parts | First vs second half of one session, paired comparisons | r .67 abstract, .71 real scenes; ratings .85 to .86. People below .5 were dropped in one experiment |
| [Self-relevance and artworks](https://pmc.ncbi.nlm.nih.gov/articles/PMC7616853/) | relevant parts | 20 artworks rated twice | 75% repeatable variance; in another experiment of the same paper 5 people below r .5 were dropped |
| [Aesthetic stability across the lifespan](https://pmc.ncbi.nlm.nih.gov/articles/PMC5449452/) | abstract and one result | Rank orders two weeks apart | Low overall; even the steadiest ages move at least 1 rank per item |
| 2605.14761 | in full | Photos after 2+ weeks | Mean error .590 on a 1-5 scale |

Reading:
- Ratings two weeks apart: r about .57 to .59. Derived: about 69 to 70% agreement on random pairs.
- Same pairs in one session: about 78 to 93%. After a week or more, and on look-alike drafts, expect lower. **No paper found repeats design or generated-image pairs blind after days.** We have to measure it.
- If a person repeats their own answer 70 / 75 / 80% of the time, the best possible judge scores about 82 / 85 / 89% against one answer (derived, assuming equal noise on every pair). So at 57 to 62% the judge is limited by data and features, not by the person, unless self-agreement is under about 60%.
- 50 repeated pairs give about +/-11 points on self-agreement; 100 give about +/-8 (derived, at 80%).

## 5. Which representation and method

| Method | Evidence |
|---|---|
| Frozen features + linear or ridge or Bayesian head | Best or level in 2612.05377, 2604.11374, 2609.27110, 2605.20731 |
| Which frozen features | Gain over the crowd on PAMELA: Qwen3-VL-Embedding-2B +5.2, CLIP +4.9, DINOv2 +4.2. DINO is weaker; the others are close |
| Simple alternatives | Gain on PAMELA: ridge +6.9, nearest image +6.2, single direction +5.2, collaborative filter +2.0. Two or three taste directions did worse than one on TASTE |
| Borrowing from other people | Strong when they judged the same or similar items; weaker across domains |
| LoRA or full fine-tune on few labels | Worse in TASTE (52.8 vs 58.3), 2604.11374, 2604.09876 |
| Large model + examples in the prompt | Weak: +1.2 to +2.9 points over no examples for four models (derived from DesignPref); no steady gain from more examples in 2604.09876. Position bias must be cancelled by asking both orders |
| Written taste profile | 60.3 to 60.5% vs 61.5% for 40 rated images in the prompt and 62.5% for the numeric model; differences not significant (58 people, 2612.05377). A wrong person's profile gave 55.4%, no information 55.2% |
| Gaussian-process preference model | [2610.19391](https://arxiv.org/abs/2610.19391) seen, not read. No head-to-head on images found |

Active choice of pairs: mixed, small.
- For: 2604.09876, but it picks pairs to find *which earlier person you resemble*, so it needs a bank we do not have. It was not compared with random choice.
- Against: coverage-based choice at 40 ratings gave +.0002; score-guided allocation did not detectably help (2612.05377).
- So: random, balanced pairs first. An "uncertain pairs" batch is an optional second step, never in the test set.

## 6. Conclusions for our study

### (a) Three closest works and what stays open
1. **Efficient Personalization of Generative User Interfaces (2604.09876)**: the closest in shape. Personal judge on within-prompt design pairs, then new designs judged by the same people, who preferred the judge's picks. Open: many labels from one person, no bank of others, a blind repeat test, and a generator that is *trained*.
2. **PAMELA (2604.07427)**: the only one found where people rated images steered by their own judge against another person's judge. Open: 6 people, prompts only, no repeat test, derived win rate only about 57% over no steering and about 54% over another person's judge.
3. **Whose Taste Is It Anyway? (2612.05377)**: the best analysis of personal gain and of within-brief pairs. Open: it says itself that repeatability was not measured; replay only; no generation; not preregistered.

Next in line: 2610.09015 and PPD (2501.06655) reuse personal preference for generation, but an AI model judged the results.

What we can claim, if we do it: one person in depth; 3D game-asset designs; within-theme pairs with a theme-only baseline; self-agreement on the same pairs, blind and days apart; a 100 / 200 / 400 label curve; the same judge as a training reward; the same person judging blind; both gates fixed in advance. Not claimable: "first personal judge" or "first personal reward". Weak point: n = 1 says nothing about other people. The answer is to run the same pipeline on PAMELA and TASTE raters.

### (b) Accuracy to expect on hard within-theme pairs (my estimate)

| Own labelled pairs | Likely accuracy | Anchor |
|---|---|---|
| 100 | 53 to 57% | 40 ratings give +1.7 to +2.8 even on easy pairs |
| 200 | 55 to 59% | between the rows |
| 400 | 57 to 62% | 60.2% and 58.8% at about 360 pairs |

- Random pairs across themes should score higher, about 62 to 70%, but the theme alone may explain much of that.
- A gate at 65% on within-theme pairs would probably fail even if the judge works. "Clearly above 50% and above the best simple baseline", with a target near 60%, fits the evidence.
- Test pairs needed for 80% power against a coin (derived, one-sided 5% / two-sided 5%): true 57%: 314 / 399; 60%: 153 / 194; 62%: 106 / 134; 65%: 67 / 85. Pairs sharing a monster or theme are not independent, so plan more.
- People differ a lot, so one person can land outside these ranges.

### (c) Self-consistency to expect
About 70 to 80% on the same pairs days apart is a planning guess, not a published number. Published: 78 to 93% within a session, r .57 to .59 for ratings within two weeks. Suggested stop: if self-agreement on within-theme pairs is near 60% or lower, those pairs carry too little taste to learn.

### (d) Method at this size
1. **Labels.** Pairs with strength ("much better / better"), no tie button; strength labels helped in DesignPref. About 300 to 400 training pairs, half within theme and half across; 150 to 200 locked within-theme test pairs with monsters never seen in training; 60 to 100 blind repeats at least a week apart, left-right swapped.
2. **Time.** About 550 answers is 1.4 to 3.7 hours (derived from 9 s per pair in DesignPref and 15 to 24 s in 2604.09876).
3. **Judge.** Frozen Qwen3-VL-Embedding-2B or SigLIP2 on fixed renders, reduced by PCA, then a Bayesian or ridge Bradley-Terry linear head. The old ratings can join as weak labels only if the plan and the confidentiality rules allow it.
4. **Prior.** Start with a plain prior. A prior learned from PAMELA or TASTE raters is a second arm: it may not carry over to 3D monsters.
5. **Baselines.** Theme only; generic scorers; nearest rated image; another person's head; vision-language model with nothing, with a profile, with examples (testing only, both orders).
6. **Curve.** Refit at 50, 100, 200, 400 pairs, same locked test set.
7. **Before training.** Let the judge pick the best of 16 new candidates and let the person compare blind with a random pick. This is the cheapest test of question 2 with human evidence behind it (2604.09876). Train weights only if it passes.
8. **Reward check.** Keep a second frozen encoder outside the reward to spot a generator that learns to fool the judge (my suggestion, not from these papers).

## 7. Data and models: maker, licence, fit

| Item | Maker | Licence | AI content inside | Rater kept? | Note |
|---|---|---|---|---|---|
| [PAMELA](https://huggingface.co/datasets/bethgelab/PAMELA) | Tübingen, KU Leuven | CC BY 4.0 (card checked) | Images by Flux 2 and Google Nano Banana. Art prompts from LAPIS; photo prompts "curated", writer not stated | yes, 199 | Best for the prior and for replays. Check Flux and Google output terms, and who wrote the prompts |
| [TASTE](https://huggingface.co/datasets/purvanshi/TASTE) | Lica World and Contra | MIT (card checked) | FLUX.2, OpenAI GPT Image 1.5, Google Nano Banana 2, ByteDance Seedream. Prompts from a real marketplace data set | yes, 10 | Best for hard within-brief pairs. OpenAI, Google and ByteDance terms not checked |
| DesignPref / 2604.09876 data | CMU, Apple, MIT, Purdue | not found | UIs by GPT-5 and Gemini-2.5-Pro | yes, 20 | No download found; do not plan on it |
| PARA | see paper | noted as academic research only; licence page not re-checked | Photos | yes, 438 | Not for a released model without checking |
| [LAPIS](https://github.com/Anne-SofieMaerten/LAPIS) | KU Leuven | CC BY-NC (project readme) | Human artworks | yes | Non-commercial |
| XPASS-Vis | JAIST, NTT | "research purposes upon acceptance" | Art, fashion, landscape | yes, 129 | Release not checked |
| Pick-a-Pic | see paper | code MIT; the Hugging Face copies checked show no licence tag | AI images | user IDs | Licence unclear: ask before use |
| Agent data of 2508.08220 | | | **Claude agents** | | Never for training |
| Qwen3-VL-Embedding-2B | Alibaba Qwen | Apache-2.0 (card checked) | | | Training-data origin not checked |
| SigLIP2 so400m | Google | Apache-2.0 (card checked) | | | same |

No Claude-made content was found in the PAMELA or TASTE papers, by text search. This is not proof: the PAMELA prompt writer is not stated.

## 8. Not checked, or weak
- "No paper found" means my searches on 27 December 2026, not a proof. This covers one-person 3D or game-asset taste, a trained generator checked by the same single person, and blind repeats of design pairs.
- Learning curves in 2612.05377 and the human win rates in PIGReward are in figures or appendices without numbers I could read.
- PPaint, Vessel and Rubin, the other psychology papers, PPD, PIGReward, PRAC, MultiBO and PAPA: only the parts quoted here.
- GP preference learning (2610.19391), ViPer, LAPIS, PARA, ImageGem, SenseJudge, PARL: abstract or less.
- Output terms of OpenAI, Google, ByteDance and Black Forest Labs for training: not checked here.
- Code and data links were not run or downloaded.
