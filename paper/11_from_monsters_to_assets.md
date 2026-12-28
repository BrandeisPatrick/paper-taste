# From monsters to 3D assets: what changes

> Later changes: the 3D votes are for testing only, and Pat chose three kinds (provisional). Reasons: `log/decisions.md`.

28 December 2026. Reason: Pat asked for 3D assets instead of monsters.

## Short answer
1. Five kinds fit the public data: creatures, buildings, furniture, tools, vehicles.
2. Several kinds make one person's taste harder to learn. Simulated loss 0.5 to 2.5 points of accuracy, depending on how much of the taste is common to all kinds.
3. Whether drafts differ more for some kinds is not known. Creatures ranged from 0.16 to 0.44 in the one published test, the only car had 0.42. (An earlier version of this line said cars probably differ more. That was too strong.)
4. New question for the paper, free of cost: does one person's taste in one kind predict taste in another?

## Public votes by kind [counted in the data]
[Rapidata text-to-3D with LLM code](https://huggingface.co/datasets/Rapidata/text-to-3d-with-llm-code), CC BY 4.0. 500 prompts, 100 per kind. Strict part: both objects made by models with MIT or Apache licences. Question: "Which 3D model looks better?"

| Kind | Strict pairs with that question | Two voters agree (all rows without Claude) |
|---|---|---|
| Animals and creatures | 361 | 69.9% |
| Buildings and architecture | 397 | 69.0% |
| Furniture and household objects | 373 | 65.9% |
| Instruments and tools | 365 | 65.3% |
| Vehicles | 358 | 69.8% |
| **All** | **1,854** | |

## Do tastes carry over between kinds?
- [Pham and Chikazoe, Frontiers in Neural Circuits, 21 May 2026](https://doi.org/10.3389/fncir.2026.1793443), read in part: 37 people rated art, faces and scenes. A person's art ratings could be predicted from other people who share their taste in faces: correlation .35, against .55 when taste in art itself was used. With only 5 people in the pool about .25. Direct correlations between kinds were weak to moderate, .39 at best. One culture.
- [Dev, 2505.12373](https://arxiv.org/abs/2505.12373), May 2025, read in part: 22,301 crowd comparisons of 3D shapes (1,228 models: club chairs, dining chairs, lamps, mugs, tables). Some drivers are shared by all kinds, some belong to one kind. No individual people.
- [Vessel and others, Cognition 2018](https://doi.org/10.1016/j.cognition.2018.06.009), summary only: people agree much more about faces and landscapes than about buildings, interiors and art.
- Not found: a study of one person's taste across kinds of 3D objects. One extended search, so not proof.

## Do drafts differ?
[2604.14914](https://arxiv.org/abs/2604.14914), table for TRELLIS (spread of the results; response to the text): car 0.420 and 1.124, Labrador 0.441 and 0.788, husky 0.381 and 0.799, cute puppy 0.376 and 0.990, astronaut 0.260 and 0.638, surgeon 0.196 and 0.515, scary wolf 0.156 and 0.640. One car class only, and prompts were changed, not the random start.

## Simulation (`work/sim/kinds.py`, invented effect sizes)
A judge that knows there are kinds, 350 comparisons from Pat.

| Share of taste common to all kinds | 1 kind | 3 kinds | 5 kinds | 5 kinds, 600 comparisons |
|---|---|---|---|---|
| 90% | 61.1% | 60.6% | 60.6% | 61.2% |
| 70% | 61.1% | 59.9% | 59.5% | 60.2% |
| 50% | 61.1% | 59.2% | 58.6% | 59.5% |

Chance of at least 120 right of 200: 65% with one kind, 60, 47 and 38% with five.

## Words for briefs [counted on Wikidata, entries known in 10 or more languages]
Vehicles 9,318, tools 16,189 (weapons 2,764 of their own), buildings 919, furniture 278, creatures 3,709 (counted on 27 December), geometric shapes 602, architectural styles 246, art movements 281. Many entries are brands or hard to picture, so a fixed filter is needed.

## Three kinds or five: the table Pat's choice rests on
Pat chose three kinds on 28 December 2026. This table stood in the plan until then. The numbers for a judge that starts from zero: `work/sim/out/kinds_zero.txt`.

| Point | Only monsters | Three kinds (chosen) | Five kinds |
|---|---|---|---|
| Public 3D votes on these kinds, for testing the judges | 361 pairs | 1,493 | 1,854 |
| Learning Pat's taste, in our simulation | Easiest: 120 of 200 reached in 60% of runs | 0.5 to 2 points lower, reached in 42 to 56% | 0.5 to 2.5 points lower, reached in 34 to 55% |
| Words for the briefs (Wikidata) | Plenty | Plenty | Furniture is short: 278 entries for about 320 briefs |
| What the paper can say | About one kind of design | About 3D assets, with a first look at whether taste carries over | The same, with creatures, but with less data for each kind |
| Pat's time, money | The same for all three | | |

## The picture votes [counted]
[open-image-preferences-v1-results](https://huggingface.co/datasets/data-is-better-together/open-image-preferences-v1-results), Apache 2.0. 10,000 pairs, 30,080 answers, 21,082 clear picks (first written as 21,092, which counted ten answers that were not submitted). 870 pairs ask for a "3D Model" look.
- Pictures: FLUX.1 dev against Stable Diffusion 3.5 Large, in **every** pair. All clear picks together: 48% for FLUX.
- Picture prompts were partly rewritten by a language model. The [makers' script](https://github.com/huggingface/data-is-better-together/blob/main/community-efforts/image_preferences/01_synthetic_data_generation_total.py) names Qwen2.5-72B in a comment and Llama 3.1 in the code. No Claude found.
- 17 people have 200 or more *clear* picks. (24 have 200 or more answers. The plan said 24 before.)
- Always picking one's favourite tool would be right on 57% at most for these 17. Learned from 100 picks: 55%.
- The licence of Stable Diffusion 3.5 forbids using results "to create or improve any foundational generative AI model" ([text](https://stability.ai/community-license-agreement), read 28 December). Not defined there. So these votes teach nothing that trains a generator.

## What losing the 3D votes costs [simulated, invented effects]
Three kinds, 350 comparisons. The crowd start carries 45%, 20% or 5% of the common taste: judge right 60.6, 60.4 or 60.3% (90% of taste shared between kinds), 59.3, 59.0 or 59.0% (50% shared).
