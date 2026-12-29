# Data: what exists and where it lives

State of 29 December 2026. **No data of this study itself exists yet:** no assets, no sittings, no answers of Pat. Checksums are the first 16 characters of SHA-256.

## Start here: the hand-over data set, Hugging Face, `BrandeisPatrick/paper-taste-data` (private)

Everything the study can use today, cleaned, in one format, with the pictures. Built on 28 December 2026 from the archive below and from the pages Pat answered on; four answers added on 29 December. 105 MB. Its README explains every field, how far to trust each answer, the rules and what is missing. `python scripts/check.py` there tests a download. A fresh agent tested the takeover; the 13 faults it found are fixed or stated there. Split Pat's answers by `split_group`, never by name.

| Part | Rows | Use |
|---|---|---|
| Pat's answers of 25 to 28 December on Mythos designs | 1,043, of them 759 usable with pictures: 322 clean, 211 with care, 226 weak | **testing only,** checkpoint 5, never before the judge is locked |
| Public votes on 3D objects, with four views of each object | 1,493 pairs, 1,824 objects | **testing only** |
| Public votes on AI pictures, one line per vote, without the pictures | 21,082 votes | checkpoint 1 and the crowd judge only |
| Published criteria for 3D quality, word for word | 5, of them 3 fit grey clay | **teaching** |
| Pat's picks on props, vehicles and buildings | **none yet** | teaching. The study has to make them after Pat's go |

**Pat stays out of it until the last sitting.** Its README names no taste.

## Public data that the scripts read (not copied here, download again)

| Data set | Used by | Version | Size | Licence | May teach a model? |
|---|---|---|---|---|---|
| [open-image-preferences-v1-results](https://huggingface.co/datasets/data-is-better-together/open-image-preferences-v1-results), one parquet file | `sim/public_raters.py`, checkpoint 1 | `532865f46c87`, file `a1aee998ea7ca8c7` | 11 MB | Apache 2.0 | only the crowd judge, which is only compared |
| [text-to-3d-with-llm-code](https://huggingface.co/datasets/Rapidata/text-to-3d-with-llm-code), 514 parquet files | `sim/public_votes.py`, side check of checkpoint 5 | `ed01e97d4567` | 93 MB | CC BY 4.0 | **no, testing only** |

The pictures behind the first set, about 13,000 for checkpoint 1, were not downloaded. Each row names its two files. They now live in [open-image-preferences-v1](https://huggingface.co/datasets/data-is-better-together/open-image-preferences-v1) (`071719e8f4b2`, public, no login, Apache 2.0; the old name in the rows leads there). One picture was opened as a test: 1024 x 1024, 240 kB, so expect about 3 GB. Models, makers and licences: `../plan/DESIGN.md`.

## The archive behind it: Hugging Face, `BrandeisPatrick/paper-taste-private`

Only Pat's account can open it. Its README explains each folder, its `SHA256SUMS` lists every file. A test on 28 December downloaded everything, checked the checksums and restored the old history from it.

| Folder | What | Files | Size |
|---|---|---|---|
| `github-history/` | All old versions of this repository, the first local version that was never on GitHub, and a copy of the clean `main` | 3 | about 750 kB |
| `old-log/` | The first logs with Pat's exact words | 3 | 23 kB |
| `review-notes/` | Reports of the critics and of the handover tests | 11 | 86 kB |
| `old-plans/` | The plan with pictures, the source of the methods page | 2 | 41 kB |
| `validation/` | Raw output of the recheck of the first blind evaluation. Shows single answers | 1 | 1 kB |
| `newer_picks/` | Pat's picks on Mythos monsters and cards after 26 December 2026. 493 rows from 39 messages, 96 of them on 3D monsters. **Testing only:** an AI, mostly Claude, made the designs. None was given blind, and in 419 rows Claude's own recommendation was on the page. 26 picks of 26 and 27 December are missing. Read up to 29 December; Pat's main chat can't be opened by an agent | 10 | 390 kB |
| `sealed-old-taste-notes/` | The notes of the old study and its whole branch, the only known copy: the branch was no longer on GitHub on the evening of 28 December 2026. **Never teaches. Whoever builds or tests a judge doesn't read it before the lock** | 25 | 4.8 MB |
| `sealed-raw-pages/` | The pages behind Pat's picks as they were, input of the data set. They show Claude's advice and marks of AI viewers. **Same rules** | 2 | 114 MB |

**Pat stays out of `newer_picks/`, `validation/`, both `sealed-` folders and later `answers/` until the last sitting.** New taps go into `answers/` there as they come. Only the learning part of them is later copied into the hand-over data set, as `data/teaching_picks.jsonl`. Pat's answers from the old study are in a second private data set, named in that README: read only.

## Results in this repository

All are printed by the script of the same name in `work/sim/`, free, in minutes. All effects are invented, except the counts in `public_raters.txt` and `public_votes.txt`. `kinds_zero.txt` comes from `kinds.py 300 0`, `more_data.txt` from `more_data.py 600`.

| File | Bytes | Checksum |
|---|---|---|
| `work/sim/out/carry.txt` | 402 | `d14ae2a490d9950d` |
| `work/sim/out/checkpoint1_joint.txt` | 780 | `8c4c1b076a3bae95` |
| `work/sim/out/checkpoints.txt` | 1,463 | `6f1f3213d8462f8e` |
| `work/sim/out/cv_filter.txt` | 240 | `72b29047b94414df` |
| `work/sim/out/gate1_simple.txt` | 1,335 | `357f3e663bc4876b` |
| `work/sim/out/gate2.txt` | 8,731 | `8be0ebecb3284f48` |
| `work/sim/out/kinds.txt` | 593 | `46a0cfaac86311f4` |
| `work/sim/out/kinds_zero.txt` | 667 | `ca210e13c22910c5` |
| `work/sim/out/more_data.txt` | 1,656 | `49fcc3be9a8438ed` |
| `work/sim/out/noisy_goal.txt` | 976 | `3a911193fa80bd7d` |
| `work/sim/out/public_raters.txt` | 840 | `ac40441ec8518e37` |
| `work/sim/out/public_votes.txt` | 283 | `79da13430e733a06` |
| `work/sim/out/recheck_main.txt` | 1,158 | `ebe0c7e7d79f7658` |
| `work/sim/out/step1_kinds.txt` | 951 | `4d4cc366face858b` |

The recheck of the first blind evaluation: `validation/README.md`.

## Only on the temporary machine of 27 and 28 December

Nothing that is needed. It held copies of papers and public data that can be downloaded again, copies of this repository for the critics, and the working logs of the search helpers, whose results are the notes in `../paper/`.
