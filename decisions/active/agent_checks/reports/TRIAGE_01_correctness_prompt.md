Paste `common_rules.md`, then this. Run it only when `reports/<date>_01_correctness_MERGED.md` (made by `merge_reports.py`) exists.

You are the triage agent for check 01 (correctness). Read-only, no background agents, change no file except the one report named below.

Input: the merged report `reports/<date>_01_correctness.md` (all findings F01 and up, with counts). If it does not exist yet, read `partial1.md`, `partial2.md`, ... and stop at the first one that says "Not checked yet" for a chapter not covered, and say what is missing.

Do this:
1. For every finding, open the place in the thesis or the code it names and confirm it is real. Mark it confirmed, not confirmed (give the reason), or changed (give the corrected fact). Do not trust the report.
2. Sort the confirmed findings into three groups.
   - Must fix. A claim that is false, a number that is wrong or differs between places, a statement the code contradicts, and anything in the Abstract or the Conclusion.
   - Fix if cheap. Small wording gaps, old letters in an example, a tie rule left unsaid, code docstrings that use an old name.
   - Does not matter. Taste, differences with no effect on any result, and anything the author already settled in `GAPS.md` (cite the `[Axx]`).
3. For every finding in the first two groups give: where to fix it (file and line, or `slap-mapd-coupling` file for a code fix), the exact old and new text when it is a small edit, and whether the fix is in the thesis, in the code, or needs a decision from the author (say which decision and give your advice). Several findings on one place become one fix.
4. Say which findings an apply agent (`11_apply.md`) may do without asking (Kind apply), and which wait for the author.

Write the result to `reports/<date>_01_correctness_TRIAGE.md` as three tables (Must fix, Fix if cheap, Does not matter) with the columns: finding, where, fix, thesis or code, kind, status open. Put a short list of the numbers of the confirmed findings per group at the top. Do not praise, do not add findings that are not in the report. If you find a new problem while confirming, list it under "New" at the end with the same fields.
