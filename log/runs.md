# Runs

One line per run, also failed ones. Only add, never edit. Everything so far ran free on the machine of the session. No model, judge or generator has run, and nobody has rated anything for this study.

| Date | Checkpoint | What ran | Settings, version | Cost | Result |
|---|---|---|---|---|---|
| 27 Dec 2026 | plan | Recheck of the first blind evaluation from the raw logs | `work/validation/` | $0 | The numbers match: 31, 33 and 29 of 62. Waits for Pat to accept it |
| 28 Dec 2026 | plan | Sample sizes and pass rules | `gate1_simple.py`, `gate2.py`, `noisy_goal.py`, `cv_filter.py`, `checkpoints.py`, `recheck_main.py` | $0 | The rules on the checkpoint pages |
| 28 Dec 2026 | plan | Several kinds of asset | `kinds.py` (also `300 0`: judge starts from zero), `carry.py`, `step1_kinds.py` | $0 | More kinds cost 0.5 to 2.5 points; starting from zero costs under 1 point; kinds must be dropped before "can't tell" is counted |
| 28 Dec 2026 | plan | Count of public raters, their favourite tool, power for 17 of them | `public_raters.py` | $0 | 17 people with 200 or more clear picks; the favourite tool alone is right on 55% |
| 28 Dec 2026 | plan | Joint odds of checkpoint 1, part B | `checkpoint1_joint.py`, 4,000 repeats, invented effects | $0 | Passes in 13 to 16% if own picks add 3 points, 41 to 60% if 5. General quality plus tool passes in 4 to 5% |
| 28 Dec 2026 | plan | Public votes on 3D objects counted again with a script that is kept | `public_votes.py` | $0 | 1,493 pairs of the three kinds, as before |
| 28 Dec 2026 | plan | What more picks would bring (proposal only) | `more_data.py 600`, invented effects | $0 | `plan/MORE_DATA.md` |
| 28 Dec 2026 | plan | Built the hand-over data set, checked it after a fresh download, takeover test by a fresh agent, rebuilt with the fixes | scripts and check in the data set itself | $0 | All checks pass after the fixes |
| 29 Dec 2026 | plan | Added four newer answers of Pat to the hand-over data set, rebuilt it from the raw copies | build and check scripts in the data set itself | $0 | 1,043 answers, 759 usable. The older 1,039 are unchanged, all checks pass |
