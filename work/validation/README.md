# Recheck of the first blind evaluation

**Status: recomputed on 27 December 2026, awaiting Pat's acceptance. Until Pat accepts it, call the numbers unvalidated.**

What it is: the test of 26 December 2026 in which six fresh AI judges predicted Pat's pick on 31 draft pairs (two judges each: knowing nothing, with written notes, with 139 rated pictures).

Was it validated before? The private record holds no validation note, no sign-off and no log after 26 December 2026. It does hold informal rechecks of the numbers by AI helpers on the same day. So: a note that says "validated" is missing.

What was checked now, from raw files to published counts (`validate.py`, no model run):

| Check | Result |
|---|---|
| Checksums of the private archive | all match |
| Pat's 31 picks, raw export against the public file | 31 of 31 the same, each saved once |
| 186 judge answers (pick and confidence), raw logs against the public file | 186 of 186 the same |
| Counts | 31, 33 and 29 of 62, as published then |
| Plan written before the judges ran | yes, 45 seconds before the first judge started |
| Judges opened files outside their folder | no pictures or answers; four touched a scratch script in /tmp |
| Published scripts `analyse.py`, `power.py`, `ratings.py` | rerun, same numbers |

What cannot be checked:
- the exact model behind the judges (never written down);
- the picture sheets they saw (left out of the archive), so a layout fault cannot be excluded;
- how steady Pat's own picks are, so "chance" may be partly Pat's noise;
- 31 pairs cannot rule out a judge that is right about two thirds of the time.

New limits found: all 31 monsters also appear, as an earlier design, among the 139 example pictures, and four are named in the notes the judges read. Neither gives away the picks.

The raw output of the script is not in this repository, because it shows single answers. `validate.py` makes it again from the private archive.
