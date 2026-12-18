# Check 13, every number ready to hand in

## When to run

After check 12 is applied and the appendices are rebuilt. Run it last on the numbers, and again after the final edits. If check 01 Part B has been run, read its partials first and do not repeat what they verified.

## Rules for this session

Paste `common_rules.md` first. Read-only. No sub-agents and no background agents. No build, no training, no test suite. `python3 -I` scripts that only read and print are allowed, and so are scripts that recompute a table from the raw rows if they write only into your scratchpad directory. Never write into `thesis/`, `thesis-progress/` or `appendix/`.

## What this check analyses and why

Whether every number in the appendices, and every number the main text takes from them, is correct, has a source, says the same everywhere and makes sense as a result. This is the last look before the hand-in. It differs from check 01 Part B in two ways. It starts from the appendices, not from the chapters, and it also asks whether the results are believable.

## Scope

- Numbers: `thesis/Appendices/B`, `D`, `E`, `F`, `G`, `H`, `I`, `J` (A and C hold none).
- The main text that quotes them: `1.Abstract`, `2.Introduction`, `5.ExperimentalSetup`, `5.Results`, `5.Discussion`, `6.Conclusion`.
- Sources: `thesis-progress/results/` (folders `D_warehouses`, `E_load`, `F_demand`, `G_storage`, `K_checks`, `L_results`, `training`), the table scripts in `thesis-progress/scripts/images/`, the copy in `appendix/results/` and `appendix/sweeps/`, and `RUNS.md`. The notes in `thesis-progress/results/README.md` say what each folder holds.
- The code `slap-mapd-coupling/` for values that are set and not measured.

## Method

### 1. Register

Take each appendix in turn. List every table, figure and stated number with its place. Group them as measured (from a run), set (a value chosen) and derived (computed from other numbers). Count them. Do not list a verified number one by one in the report, count it.

### 2. Source

For each measured number find its source, a result file or a script output. For each set number find where it is set (a config in `slap-mapd-coupling/configs`, a sweep, a decision in `GAPS.md`). Where a script exists for a table, read the script and its input rows and recompute the cells you can with a small script into your scratchpad. Compare cell by cell. For tables you cannot recompute, compare against the generated output file the script wrote. A number with no source is a finding, say where it probably comes from.

### 3. Arithmetic

Recompute every difference, ratio, percentage, range and count from the cells. Check the sign of every difference against the stated direction. Check that "x to y" covers the true minimum and maximum. Check intervals (mean and half-width, 20 seeds, the t value used) and that the number of seeds in each table is the number the Setup states.

### 4. The same number everywhere

Take each number the main text quotes from an appendix. Find the cell. They must be equal to the stated precision. Report differences in the form: place A says x, place B says y, the source says z. A wrong number in the Abstract or the Conclusion is a blocker.

### 5. Do the results make sense

Read each result table as a reader would, and ask whether it is believable.
- Direction. Does the effect go the way the text says, in every cell the text names? Is a "rises" or "falls" in the text true for all rows it covers?
- Size. Are the magnitudes plausible against each other (served share against lost stock against the keep-up count, step time against fleet size, the standing-still time against the share that is served)? Does one table contradict another?
- The reference. Does Token Passing behave as the Setup says it must (it keeps up on every seed at the load set from it)? Any row where it does not is a finding.
- Odd cells. Shares above 1, a zero, a value far from its neighbours, a seed that drives the mean, an interval wider than the effect. For each, check whether the text or the caption explains it.
- Counts. Keep-up counts, lost units and seed counts must fit the number of seeds and the share they sit next to.
- Claims against cells. For each sentence of the Results and the Discussion that states a finding, check it against the cells and say whether the table supports it, supports it in part (say what is missing) or does not.

### 6. Ready to hand in

- No `TODO`, `TBD`, `\mockup`, red text, `??`, empty cell or placeholder remains in an appendix, except the parameters that Appendix B marks as genuinely undecided (name them and say if the text around them still reads well).
- Each appendix PDF in `thesis/pdf/` is newer than its `.tex` and its tables (use `ls -l`, do not build). Report any that are older.
- The hand-in folder `appendix/` holds the same tables as the thesis. Compare the table files and scripts there with the ones in `thesis-progress/`, and report a difference. `README.txt` says the folder is not yet the hand-in version, say what is still missing.
- The tables in the PDFs fit the page and no figure is cut.

## Output

Report as in the common rules, name it `13_number_readiness`. Put these blocks before the findings.
1. A readiness table, one row per appendix: numbers counted, verified, wrong, no source, and a verdict (ready, ready after the fixes listed, not ready) with the reason in one line.
2. A table of numbers the main text quotes: place, the value there, the cell, equal or not.
3. A short list in plain words of the results that do not make sense or are not supported by a table, in the order of how much they matter to the conclusion.

Each finding gives the quote, the source, the recomputed value, the fix as old text and new text, and Kind (`apply`, `needs data`, `needs code run`, `author decision`). A number you cannot check without a run is `needs code run`, state which run. End with what you did not check.
