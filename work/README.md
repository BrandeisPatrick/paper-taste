# Work: code, data, how to build it

Nothing for the study itself has been built or run yet. What exists: free simulations (`sim/`), the recheck of the first blind evaluation (`validation/`), the source of the page made for Pat (`page/`) and the check of locked pages (`tools/`). File names and formats below are proposals. Change them freely before a checkpoint runs, not after.

What data exists and where: [DATA.md](DATA.md).

## Folders to create

```
work/briefs/      themes and briefs, made by a program
work/assets/      one line per asset (the 3D files stay on Hugging Face, private)
work/sittings/    what each screen showed (sealed: it marks the hidden repeats)
work/answers/     Pat's taps. PRIVATE: only on this machine and in Pat's private storage, never in git
work/judges/      code of the six judges. Fitted weights and scores are sealed
work/results/     numbers, one file per checkpoint. Pat may see only the ones listed under Sealing
work/plain/       open working copies of sealed files. Ignored by git, never committed
work/sealed/      encrypted files, with fingerprints
work/app/         the tapping page
```

Can be written and tested before Pat's yes, with made-up data: the brief builder, the tapping page, the spread measure, the split checker, the sealing script, the made-up raters of checkpoint 1.

## Records

One JSON line each. Every record also carries `made_at` and the commit of the code that wrote it.

| Record | Fields |
|---|---|
| brief | `brief_id`, `kind`, `theme_area`, `theme`, `object`, `text`, `split` (check, learn, test, pool, goal, gate2) |
| asset | `asset_id`, `brief_id`, `way` (1 to 4), `design_words`, `model`, `model_version`, `seed`, `seconds`, `file_sha256` |
| screen | `screen_id`, `sitting`, `position`, `format` (pair, four), `asset_ids` in the order shown, `repeat_of` |
| answer | `screen_id`, `best`, `worst` (four-way only), `cant_tell` (sitting 1 only), `milliseconds`, `answered_at` |
| prediction (sealed) | `judge`, `pair_id`, `probability_first`, `order` |

## The tapping page
Works on a phone, both sides equal in size, shuffled order and sides, saves every tap at once, goes on where Pat stopped, no way back, shows no result, does not mark repeats. Third button "can't tell" only at checkpoint 2.

## Sealing

Pat and everybody else can read this repository. Until the last sitting, these are committed only in encrypted form:

- `work/sittings/` (it marks repeats, sides and which generator made what);
- records of gate 2 assets, and any prompt text for gate 2;
- predictions, fitted weights and scores of all judges, and the names of the chosen judge and the rival;
- the list of shape numbers used by judges, and the list of measures for checkpoint 6, before sitting 1.

Pat may see: go on or stop, counts, costs and how many assets exist.

```
f=predictions_1_100.jsonl
tar cz -C work/plain $f | openssl enc -aes-256-cbc -pbkdf2 -iter 600000 -pass env:TASTE_SEAL_PASSWORD -out work/sealed/$f.enc
sha256sum work/sealed/$f.enc > work/sealed/$f.sha256    # of the encrypted file: a short open text could be guessed from its own checksum
openssl enc -d -aes-256-cbc -pbkdf2 -iter 600000 -pass env:TASTE_SEAL_PASSWORD -in work/sealed/$f.enc | tar xz -C work/plain    # opens it again
```

**Password (proposal):** Pat makes one up, 20 characters or more because the sealed files are public, and saves it as `TASTE_SEAL_PASSWORD` in the environment settings, never in chat. Then any later agent can seal and open, even on a new machine. Pat could open the files too and agrees not to; the paper reports this. For sealed files `log/runs.md` gets only the fingerprint and the file name, not what is inside.

## Still to be settled before a checkpoint runs

| Checkpoint | Open point |
|---|---|
| 1 | Versions of the two picture models and the picture size; settings of the small model and of the crowd judge; which other person feeds judge 4 (fixed seed); where the program for made-up raters keeps its seeds; a list of packages with versions. Where the pictures are: `DATA.md` |
| 2 | The exact Wikidata list for each kind and the rule that builds a brief (brand names and hard-to-draw entries must go, by a fixed rule); TRELLIS settings; how four drafts are turned into the one pair Pat sees |
| 3 | Which two of a brief's drafts form a pair; how the tapping page saves answers into the private data set (`DATA.md`) |
| 4 | Where the picture checklist for the public raters comes from (written by people, published); exact question text and the source page of each checklist item; settings of the small model |
| 6 and 8 | The second shape measure; learning rate, LoRA size, how pairs are weighted; how "match to the brief" is measured |

Settle these in the open, write them under "Settings" on the checkpoint page, and let the critics check them before the run.
