# 05 Venues, ethics and what reviewers want

> Written for an earlier plan (pictures, monsters). Facts and links still hold, advice may be outdated. The valid rules are in `plan/`; above all, old Mythos ratings never teach anything.

27 December 2026. Web reading only: no model run, no account, nothing posted. "Checked" means the page itself was opened today. AoE = 23:59 anywhere on Earth.

## 1. Answer in one page

| | Choice | Why |
|---|---|---|
| **Primary** | **SciEval, ICLR 2027 workshop**. Due **1 Feb 2027** (site marks its dates "tentative"), 4-8 pages, non-archival, double-blind | Accepted workshop. It asks by name for psychometrics and clinical-trial methods: "power, preregistration, and multiplicity". That is this study |
| **Backup** | **ACM UMAP 2027 Late-Breaking Results**. Due **22 Mar 2027 AoE**, 4 pages including references, authors named | Comes after the ICLR answer (26 Feb), topic is personalisation, a public repo is no problem. Cost: archival and in person |
| **Later, long version** | **TMLR**, rolling, reopens 4 Jan 2027 | Judges whether claims are supported, not whether they are big. A non-archival workshop paper does not block it; an archival one does |
| **Paper type** | A preregistered **single-person (N-of-1) measurement study** with a negative pilot, repeated on many raters from public data | Not a "new method" paper. That type was rejected when human evidence was thin |

Four things that change the plan:

1. **Only question 1 fits by 1 February.** Reward training plus a blind human test cannot honestly be finished in five weeks. Promise question 2 as the next paper.
2. **The expected effect is small.** The closest rival finds personal models only 5.2 points better than the crowd's model on PAMELA and 2.3 on TASTE. In PAMELA's own user study, pictures tuned to *my* taste beat pictures tuned to *other people's* taste by 27 Elo points, about a 54% win rate (my conversion; the text I read does not claim that this gap is significant). One person would need roughly 1,000 pairs to show that. Test "personal reward beats no training" or "beats a public reward" instead (about 57% and 65% there).
3. **Simulated people are the top reason personal-reward papers get marked down.** Real picks from one real person are the asset here. Never let the judge, or another AI, grade its own success.
4. **One author-rater has precedent**, but only with a repeat test and a modest claim. The nearest one had a 97% repeat rate; ours is unmeasured.

## 2. Venues

### 2a. ICLR 2027 workshops (San Francisco, 29-30 April)

No official list of accepted workshops is public yet. I found 22 on OpenReview, but SciEval and MMJudge were not among them, so that list is incomplete. **None of the 22 is on personalisation, pluralistic alignment, 3D, creativity or human feedback.** ICLR suggests 1 Feb for papers and requires answers by 26 Feb AoE ([guidelines](https://iclr.cc/Conferences/2027/WorkshopGuidelines), [dates](https://iclr.cc/Conferences/2027/Dates)).

| Workshop | Status today | Deadline | Length | Archival / blind | AI-use rule | Fit |
|---|---|---|---|---|---|---|
| [SciEval](https://science-of-eval.github.io/) | **Accepted**. OpenReview link not up yet | 1 Feb 2027, tentative; time zone not stated | 4-8 pages + refs, appendix | Non-archival, double-blind. Hybrid | Separate "LLM Usage" section if substantial; hiding it may mean desk rejection | **Best.** Single-person studies not mentioned either way |
| [MMJudge](https://mmjudge-workshop.github.io/) | **Unconfirmed.** Site still says "Proposal Submitted", last changed 11 Oct, before the 7 Dec decisions | "Late January 2027" | 8 or 4 | Non-archival, double-blind | Not checked | Would be excellent; welcomes "well-documented negative results". Do not plan on it. Look again in the first week of January |
| [RLE](https://rle-workshop.github.io) | Accepted, opens early January | **24 Jan 2027 AoE**, answer 18 Feb | short and tiny; page limits not checked | Non-archival, double-blind | AI-generated papers not accepted for tiny papers | Medium: graders, learned rewards, reward hacking, negative results |
| [Beyond the Judge](https://beyond-the-judge.github.io/iclr2027/) | Accepted, portal open | 1 Feb 2027 AoE | 8 / 4 / 2 | Non-archival, double-blind | LLM statement | Weak: agents and long tasks |
| [GUC](https://guc-2027.github.io/) | Accepted, opens 4 Jan | 1 Feb 2027 AoE | 4 or 8 | Non-archival, double-blind | Statement in the PDF and the form | Weak: generation under constraints |
| Goldilocks, CogInterp, EconEvals, [HAI](https://how-agents-investigate.github.io/) | Accepted | 1 Feb (HAI: 22 Jan) AoE | - | - | - | Off topic |

**ICLR rules that matter here**
- AI use must be disclosed, including help with ideas, study design, code and reading results ([policy](https://iclr.cc/Conferences/2027/AIPolicyForAuthors)). Workshops may add their own rules. Short and tiny papers must be "primarily human-authored". Claude has done much of this project, so the text needs real writing by the owner, and the section must be frank.
- Anonymity: naming yourself in the paper or supplement is a desk rejection. A public arXiv version is allowed if cited in the third person ([author guide](https://iclr.cc/Conferences/2027/AuthorGuidelines)).

### 2b. Other venues after 10 January 2027

| Venue | Deadline | Length | Archival | Blind | Fit and catch |
|---|---|---|---|---|---|
| [UMAP Late-Breaking Results](https://um.org/umap2027/call-for-late-breaking-results-lbr-demos/), Chicago 9-12 June | **22 Mar 2027 AoE**, answer 22 Apr | 4 pages incl. refs | **Yes**, ACM proceedings; no publishing fee, but registration | **Authors named** | Good. In-person poster |
| [UMAP full/short](https://um.org/umap2027/) | 22 Jan abstract, 29 Jan paper, AoE | 8+2 or 4+2 | Yes | Double. Preprints allowed, not linked | Good but too early |
| [CHI 2027 Posters](https://chi2027.acm.org/authors/posters/) | 21 Jan 2027 AoE | 4 pages + A0 poster | No | Anonymous | Welcomes "short, self-contained studies and case studies". Ethics note required. Too early |
| [ICCC'27](https://computationalcreativity.net/iccc27/2026/11/20/full-papers/), San Jose | 22 Feb abstract, 1 Mar paper, AoE | 8+2 | Proceedings (assumed archival) | Double | Good: special topic on "creative voice" and generic AI output, plus evaluation. Must not be under review elsewhere |
| [FDG Late-Breaking](http://fdg2027.org/authorinformation.html), Melbourne | 8 Mar 2027 AoE | 6 + refs | Yes | Double | Games audience, "Generative AI and Games" track. Travel cost |
| IEEE CoG 2027, Japan | 1 Mar full, 15 May short, **unverified** ([third party](https://www.beri.net/events/ieee-cog-2027)) | 4 (short, 2026) | Yes | Not checked | Games fit. Official site not reached |
| CVPR 2027 workshops | Decided 22 Dec, **no list yet** ([dates](https://cvpr.thecvf.com/Conferences/2027/Dates)) | - | Archival track due 29 Mar | - | Watch [P13N](https://p13n-workshop.github.io) (personalised generation). 2026: 4 pages, non-archival, due 20 Apr. 2027 edition not announced |
| CVPR AI Art | 31 Mar 2027 AoE | - | - | - | For art, not for a study |
| ICML 2027 main, Rio | 14 Jan abstract, 22 Jan paper, AoE | 8 | Yes | Double | Has a "Negative Results" type and a $20 fee ([call](https://icml.cc/Conferences/2027/CallForPapers)). Too early |
| ICML 2027 workshops | Not chosen until 26 Feb; suggested paper date **30 Apr 2027** AoE ([dates](https://icml.cc/Conferences/2027/Dates)) | - | Usually not | - | Second chance for question 2. [Pluralistic Alignment](https://pluralistic-alignment.github.io/) ran in 2026; 2027 unknown |
| ACL 2027 workshops, Kyoto | Listed, no dates ([list](https://2027.aclweb.org/program/workshops/)) | - | - | - | Text only. Weak |
| DIS 2027 | 11 Jan abstract, 18 Jan paper, AoE | ~7-8k words | Yes | Relaxed | Home of first-person design research. Too early |
| C&C 2027, online 13-16 June | **No call posted** ([site](https://cc.acm.org/2027/)). 2026 posters: 16 Apr | - | - | - | Check in February |
| UIST 2027 | **Not checked**, site blocked | - | - | - | - |
| [SIGGRAPH 2027 Posters](https://s2027.siggraph.org/program/posters/) | 27 Apr 2027, 22:00 UTC | Not posted | Not checked | Not checked | Only with a generator result to show |
| [TMLR](https://jmlr.org/tmlr/) | Rolling, reopens 4 Jan 2027 | Any | Yes | Double. arXiv allowed, not linked | **Best long-term home.** Refuses overlap with archival papers |

### 2c. Does our public repository break anonymity?

- It does not break it by existing, but **linking to it does**. The public notes sit under the owner's name.
- Do: submit an anonymised copy of the code, write "one of the authors rated all items", cite earlier public notes in the third person, and do not post the final text under the same title before review ends.
- Reviewers may still guess. Named-author venues (UMAP Late-Breaking) avoid the issue.

## 3. Ethics

*My reading, not legal advice.*

**The author rates designs alone**
- US rules cover research "conducted, supported, or otherwise subject to regulation by any Federal department or agency" ([45 CFR 46.101](https://www.law.cornell.edu/cfr/text/45/46.101)). A person without public funding or an institution is probably outside them.
- They define a human subject as "a living individual about whom an investigator ... obtains information" ([46.102](https://www.law.cornell.edu/cfr/text/45/46.102)). They do not exclude the investigator, and say nothing about self-study.
- Universities differ. Houston says the rules "are silent" and asks for a protocol ([page](https://uh.edu/research/compliance/irb/policies/self-experimentation/index.php)); Tufts wants a submission first ([page](https://ouri.tufts.edu/self-experimentation-policy)). Anyone who belongs to a university should ask its office.
- Precedent: in the "MyConnectome" study of one author over 532 days, the University of Texas found it "did not meet the requirements for human subjects research"; Washington University had an approved protocol ([Poldrack 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4682164/)).
- In the paper: state that the only rater is an author, that no board reviewed it and why, and that raw answers cannot be made anonymous. The owner decides which answers go public.

**Public rater data (PAMELA, TASTE):** secondary analysis. The closest rival says this falls outside human-subject research and sought no review ([2612.05377](https://arxiv.org/abs/2612.05377)).

**Outside raters are recruited: this changes**

| Needed | Source |
|---|---|
| A decision from an ethics board **before** recruiting. Rating pictures probably fits an exempt category, but the researcher should not decide that alone | [46.104(d)(2),(3)](https://www.law.cornell.edu/cfr/text/45/46.104) |
| No institution? NeurIPS accepts "an equivalent informal process (e.g. via their peers or an internal ethics review)". ACM requires its principles even where no law applies (second-hand source, policy page blocked) | [NeurIPS](https://neurips.cc/public/EthicsGuidelines), [2608.13295](https://arxiv.org/abs/2608.13295) |
| Written consent that names public release **and model training**; adults only; right to withdraw; coded IDs; at least local minimum wage | [NeurIPS](https://neurips.cc/public/EthicsGuidelines), [ICLR](https://iclr.cc/public/CodeOfEthics) |
| The owner's explicit yes first. Price of a commercial ethics board: not checked | project rule |

## 4. What got papers accepted

OpenReview asked for a browser check, which I did not go around. I read reviews from two openly published copies: [ICLR 2027](https://huggingface.co/datasets/nielsr/iclr-2027-reviews) (CC BY 4.0) and [ICLR 2026](https://huggingface.co/datasets/JerMa88/ICLR_Peer_Reviews_2026) (no licence stated, so nothing is quoted here). Check against OpenReview before citing.

### 4a. Same type of paper

| Paper | Result | Reviewers liked | Reviewers attacked | Read |
|---|---|---|---|---|
| [P-GenRM](https://arxiv.org/abs/2602.12116), personal reward model | ICLR 2026 **oral** (6/4/4) | Important bottleneck, thorough ablations | No error bars, cost, averages instead of per-person results, no test of generation | Partly + reviews |
| [WebDevJudge](https://openreview.net/forum?id=CCSPm6V5EF), AI judges against humans | ICLR 2026 **oral** (4/8/6/8) | Clear negative finding (best judge 66%), error analysis, 89.7% rater agreement | **Only two annotators**, 654 items, no significance tests | Reviews only |
| [Metamers of scene understanding](https://openreview.net/forum?id=cSDXx8V6K9), 45 people | ICLR 2026 **oral** (6/8/6) | Careful experiments with people | Key control (random fixations 27.7% vs 29.4%) hidden in the discussion | Reviews only |
| [What's In My Human Feedback?](https://openreview.net/forum?id=sC6A1bFDUt) | ICLR 2026 **oral** (4/8/8/6) | Separates what data *can* show from what people prefer | AI judges checking AI output, so the proof is circular | Reviews only |
| [PreferThinker](https://openreview.net/forum?id=iFrdyBKMff), personal image taste | ICLR 2026 poster (4/8/6/6) | Useful task | Synthetic profiles; asked for a small set of real human answers. **Training data holds Claude 3.7 text: unusable for us** | Reviews |
| Learning User Preferences for Image Generation (ktpTOChZhJ) | ICLR 2026 **rejected** (2/4/8/4) | | Unclear if it predicts or generates; untested assumption | Reviews |
| PrefGen (8iGclsodrJ) | ICLR 2026 **rejected** (4/4/4/8) | | Too little checking by people | Reviews |
| [Personalize at Test Time](https://arxiv.org/abs/2610.09015) | ICLR 2027, open (3/2/2 of 4) | | An AI judged the wins, not the users; unequal history; why not best-of-n | Reviews |
| Learning Individual Scientific Taste (VIe8NO0bpF) | ICLR 2027, withdrawn (2/2/1 of 4) | | 7 people, gain 0.680 to 0.693, no crowd-only control, so it may be noise | Reviews |

Scores only, reviews not read: PRISM, NeurIPS 2024 oral (9/9/10), ratings kept per person; [VPL](https://arxiv.org/abs/2408.10075), NeurIPS 2024 spotlight (4/5/6/7), mostly simulated people.

**The pattern**
1. Real human answers, even few, beat many simulated ones.
2. Three controls: the crowd's model, the wrong person's profile, the same amount of history.
3. Error bars per person, not one average.
4. A small, clearly negative finding can be an oral if the errors are explained.
5. If the word "reward" is in the title, reviewers ask for the generator result.

### 4b. Closest rivals

- **[Whose Taste Is It Anyway?](https://arxiv.org/abs/2612.05377)** (3 Dec 2026; main text read in full). Personal beats crowd by 5.2 points on PAMELA (70.7 vs 65.6%; 145 of 152 people gain) and 2.3 on TASTE. A written profile from 40 rated pictures does as well as the pictures. Look-alike sets are harder. **It takes "do profiles capture a person". It leaves open: steadiness over time, the owner correcting the profile, and generation.**
- **[PAMELA](https://arxiv.org/abs/2604.07427)** (read to section 7.2). Closes the loop with people: 6 users, 18 prompts, 7,650 comparisons. Elo: own taste 1065, others' taste 1038, untouched 1016, HPSv3 959, Q-Align 922. It steers by rewriting prompts, not by training. On pairs where people disagree, accuracy is only 61.4% (known users) and 55.2% (new users). Pictures come from Flux 2 and Google's Nano Banana: check training terms.
- **[2605.14761](https://arxiv.org/abs/2605.14761)** (read to section 6). 30 people, 300 photos each. People re-rating 45 photos after two weeks were *less* accurate than the model (error 0.561 vs 0.549, p = 0.033). Proof that steadiness must be measured first.

### 4c. One rater, or the author as rater: precedents and their defence

| Precedent | Setup | Defence |
|---|---|---|
| **[McCormack & Lomas 2020](https://arxiv.org/abs/2009.12216)** (nearly full). **Closest of all** | One rater, a co-author artist; 1,774 rendered pictures of 3D forms, scored 0-10; judge 87.0% right on category | "Ecological validity": a real artist's real work. Repeated 100 pictures: 97% the same. Says results are "specific to an individual artist"; only the method carries over |
| [Poldrack 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4682164/) (relevant parts) | One author, 532 days | Dense data on one person shows what averages hide; open data |
| [Smith & Little 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6267527/) (large parts) | Argument paper | The person is "the replication unit"; each extra person is a full repeat. **Cite this** |
| [Lucero et al. 2021](https://users.aalto.fi/~luceroa1/publications/2021/lucero21_longitudinal.pdf) (parts), [2018](https://arxiv.org/abs/1804.04833) (abstract) | Author studies himself | State the study's limits, long time span, add a larger sample beside the single one. Admits "hurtful reviews" |
| Neustaedter & Sengers, DIS 2012 (abstract) | Designers using their own systems | Genuine need, real use |
| [Kandinsky personalisation](https://arxiv.org/abs/2402.06389) (skimmed) | One user's votes steer a generator | Admits the lack of a user study |
| Easton et al., EvoMUSART 2024 (abstract) | Personal taste in 3D sculptures | Shown on "several examples" |

I found no machine-learning paper where **one author's taste was both the judge and the training reward, tested blind**. The search was not exhaustive.

## 5. Top 8 objections and the cheapest fix

| # | Objection | Cheapest fix |
|---|---|---|
| 1 | **One person proves nothing.** | Claim only "for this person". Run the identical pipeline on PAMELA raters (152 usable in the rival paper), so each is one repeat of the study. Cite Smith & Little |
| 2 | **Is the person even consistent?** Perhaps nobody could predict these picks. | Hidden repeats at least a day apart, better two weeks, sides swapped. Print the repeat rate beside every accuracy. Cost: about 60 taps |
| 3 | **The rater is the author and knows the hypothesis.** | Write the rules down with a dated hash first; coded file names, shuffled sides, answers locked before results are opened. State what the owner had already seen |
| 4 | **The judge learned general quality, or the theme.** | Four baselines: theme only, a public scorer, the crowd's model, a wrong person's profile with the same amount of history. Test on pairs from the same theme |
| 5 | **Too small; null means nothing.** 31 pairs notice a truly 65% judge only 46% of the time. | Fix the number of pairs and the stop rule first. Report counts and intervals. Call the pilot "too small to tell", not "judges cannot do it" |
| 6 | **Circular: the judge grades what it trained.** | Freeze the judge first. Success = blind human picks on new briefs only. Compare with no training, a public reward, and best-of-n at equal cost |
| 7 | **Narrow, AI-made pictures; leaks; licences.** | Split by monster and theme, never by picture. Claude-made monsters for testing only. One table of maker, licence and AI source. One second domain |
| 8 | **What is new? McCormack & Lomas did it in 2020; PAMELA has 199 raters.** Plus: who wrote this, a person or an AI? | Sell the measurement: steadiness, owner-corrected profile, blind loop, honest failure. One simple method. Frank AI-use section, owner-written text, short ethics note |

Pairs needed for 80% power, one-sided 5%, against a coin (exact binomial, computed here): true rate 54% about 1,075; 55% 650; 57% 325; 60% 160; 65% 80; 70% 40. `06_statistics.md` gives the full design and slightly different roundings.

**Warning for gate 2 in that file.** It is sized for a trained generator that wins 60-65% against the untrained one. PAMELA's comparable figure (own-taste pictures against untouched ones) is about 57%. At 57%, its final bar of 91 out of 160 is reached only 55% of the time, before counting its early stop.

## 6. Conclusion

**Primary: SciEval at ICLR 2027, 1 February.** Suggested claim: *how to tell whether an AI judge has learned one person's taste, and how often a small test fools you.* Contents: the negative pilot, the repeat rate, the judge against four baselines, the same pipeline on public raters, the power table. The reward loop appears only as next step.

**Backup: UMAP Late-Breaking Results, 22 March.** Take it only if a short archival paper is acceptable, because TMLR will not take overlapping material later. To keep TMLR open, prefer a non-archival slot: P13N at CVPR (about April, if it returns) or an ICML workshop (30 April).

**Timing risk.** Five weeks is enough only if the owner's repeat test starts in early January. If steadiness fails, that is still a SciEval paper: "the taste was too unsteady to teach".

## 7. Not checked

- Official ICLR and CVPR 2027 workshop lists (not public); whether MMJudge was accepted; SciEval's submission time zone.
- RLE's page limits; UIST 2027 and C&C 2027 calls; the official CoG site; SIGGRAPH poster rules; whether ICCC proceedings count as archival for TMLR.
- ACM's human-participants policy (page blocked); Johns Hopkins's self-study policy (blocked); price of an independent ethics board.
- Whether PAMELA's and TASTE's picture makers allow training (see `03_datasets.md`).
- Reviews of PRISM and VPL; full text of Easton 2024 and Neustaedter & Sengers 2012; appendices of the rival papers.
- The OpenReview paper links come from the review copies; the pages themselves show a browser check, so I did not open them.
- The Elo-to-win-rate figures are my own conversion on the usual 400-point scale, not numbers from PAMELA.
