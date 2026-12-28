# Simulations

Free, no model, a few minutes on four cores (Python 3, numpy, scipy). Outputs are in `out/`.

| Script | Answers | Used in the current plan |
|---|---|---|
| `gate1_simple.py` | How often does a judge pass gate 1 (200 pairs)? | **yes** |
| `noisy_goal.py` | What does passing the measurable goal say about taste? | **yes** |
| `cv_filter.py` | What does the 55% check let through? | **yes** |
| `kinds.py` | Do several kinds of asset make one person's taste harder to learn? With `300 0` the judge starts from zero (`out/kinds_zero.txt`), which is the plan | **yes** |
| `step1_kinds.py` | Drop unclear kinds before or after counting "can't tell"? | **yes**, invented rates |
| `carry.py` | Can the data show that taste carries over between kinds? | **yes** |
| `public_raters.py` | How many clear picks do the public raters have, and what gap would show? | counts real, spread invented |
| `public_votes.py` | How many public votes on 3D objects are there for each kind? | **yes**, counts real |
| `more_data.py` | What would more picks bring at gate 1? | only for the proposal `plan/MORE_DATA.md` |
| `checkpoint1_joint.py` | How often does part B of checkpoint 1 hold, with three comparisons at once? | **yes** |
| `checkpoints.py` | Can each checkpoint tell a working step from a broken one? | **yes** |
| `gate2.py` | How often is gate 2 passed? | **yes** |
| `recheck_main.py` | Second, separate calculation of steadiness and gate 2 | **yes** |
