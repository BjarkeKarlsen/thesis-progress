# Check 10, reproducibility and artefacts

## When to run

Tenth. It does not change the text, so it can run at any time.

## What this check analyses and why

Whether another person could repeat the results from what the thesis and the hand-in say. The Implementation chapter promises that a run can be repeated. This check tests that promise against the repository, the configs and the notes.

## Scope

Chapter 5 (Implementation), Appendices B, D, E, F, H, I, J, the repository `slap-mapd-coupling`, `README.md`, `configs/`, `scripts/`, `requirements*.txt`, `pyproject.toml`, `environment.yml`, and the notes that name run folders (`thesis-progress/results`, `RUNS.md`).

## Method

1. List every claim in chapter 5 and its appendices about commands, versions, seeds, files and data (the commands `simulate`, `train`, `resume`, `evaluate`, `sweep`, the versions of Python, PyTorch, CUDA and RLlib, the seed ranges, the hand-in archive and what it holds, the scripts that make every table and figure).
2. Check each against the repository: does the command exist (read its `--help` text from the source, do not run training), are the versions pinned, do the config files exist for every condition in the Setup, do the seed ranges in the configs equal the ones in the text, do the scripts named for the tables exist.
3. Check that each table and figure of the Results can be traced to a script and a result file, and name the chain for ten of them.
4. List what a reader cannot repeat: files that are not in the hand-in, random sources that are not seeded, steps done by hand, machines that matter.
5. Check that the numbers of Appendix B equal the configs and that Appendix I's checks name tests that exist.

## Output

Report as in the common rules. Add before the findings a table: claim, where it is made, found in the repository (yes, partly, no). Name the report `10_reproducibility`.
