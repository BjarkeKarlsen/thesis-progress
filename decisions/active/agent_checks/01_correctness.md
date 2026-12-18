# Check 1, how right the text is

## When to run

First. Wrong numbers and text that differs from the code are fixed before anything else, so every later check reads correct text.

## What this check analyses and why

Whether what the thesis says is true. Part A checks statements about the model and the code against the code, because where they differ the code decides. Part B checks every number against its source and recomputes the arithmetic. A wrong number in the Results or the Conclusion is the worst kind of error, and numbers that have no source in the thesis cannot be checked by a reader.

## Part A, text against code

1. List the statements in the Problem Formulation, Method, Implementation and Experimental Setup that describe a behaviour, an equation, a procedure or a value: the conflict-resolution procedure, the storage rules and their ranking, the assignment rule, the observation and its features, the network layout and the number of weights, the reward terms and their values, the masks, the Token Passing rules as built, the training settings, the evaluation settings, the warehouse generator facts.
2. For each, find the code with `THESIS_MAP.md`, `thesis_section.py` and `grep` in `slap-mapd-coupling/src` and `configs/`, and compare. Compare the values of Appendix B (`B.Parameters.tex`) with `configs/fleet_16/*.yaml` and the defaults in `training/config.py`.
3. Verdict per statement: matches, differs (give both with `file:line`), cannot be found in the code.

## Part B, numbers against sources

1. Take every number in the Abstract, Introduction, Experimental Setup, Results, Discussion and Conclusion that states a measured or computed value (not a design value such as 16 agents).
2. Find where it comes from: a table or figure in the thesis, an appendix, or a result file under `thesis-progress/results/`. Recompute differences, ratios, percentages and ranges from the table cells, check the sign of every difference, check that "x to y" covers the true minimum and maximum, and check that the same number is the same in every chapter.
3. Report: wrong, inconsistent between places, no source inside the thesis (say where it probably comes from), verified (give only the count).
4. You may read result files and run small scripts that read and print. Do not run simulations.

## Output

Report as in the common rules. Add two short lists before the findings, Part A counts (matches, differs, not found) and Part B counts (verified, wrong, inconsistent, no source). Name the report `01_correctness`. A number in the Abstract or the Conclusion that is wrong is a blocker.
