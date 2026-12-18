# Index of the reports folder

Updated 2026-12-18. Hand-in is 5 January 2027. Read this file first and nothing else in the folder until it points you there.

## Status at a glance

| Check | Run? | Applied | Open |
|---|---|---|---|
| 01 Correctness | Part A done, Part B (numbers) not run | none | 9 findings, F01 to F09 |
| 02 Repetition | chunks 1 to 3 done, chunk 4 (Appendices) not run | F01 to F10 (A276), F28 to F49 (A273) | 19 findings: F11 to F27, F50, F51. F52 rejected |
| 03 Red thread | done in one pass | F01, F05, F06, F07, F08 (A271, A272, A274, A275) | 10 findings: F02, F04, F09 to F16. F03 is with the author |
| 12 Appendix review | not run | | new prompt `../12_appendix_review.md` |
| 13 Number readiness | not run | | new prompt `../13_number_readiness.md`, runs after 12 is applied |
| 04 to 10 | not run | | prompts only, in `../` |

## Do next

**Another agent can do these alone (read-only, they write a report)**
1. Check 01 Part B, numbers against sources. Prompt: `NEXT_01_correctness_prompt.md`. Most likely to find a real error, so first.
2. Check 02 chunk 4, the appendices. Prompt: `NEXT_02_repetition_prompt_chunk4.md`. Lower priority.

**An agent does these with you, one at a time (you decide each)**
3. Check 03 open findings. Prompt: `NEXT_03_red_thread_fix_walkthrough_prompt.md`. Paste it with `../common_rules.md`, `../11_apply.md` and the report.
4. Check 01 F01, F03, F04, F06, F08 are one or two sentences each. First mark them `approved` in the partial, then run `../11_apply.md`.

**Only you can do these**
5. Check 03 F03: why demand storage hurts the centralised controller. You are researching it.
6. Read the text already applied and marked "the author reads it later": check 03 F01, F05, F06, F07, F08 (A271, A272, A274, A275), plus A277.
7. In check 01, set Status to `approved` or `rejected, <reason>` on F01 to F09. F05 looks already changed in the text (no "one-hot" left in the Method), so confirm it and mark it.
8. Decide the open 02 findings F11 to F27 when time allows. They are cuts of repeated text and cannot make the thesis wrong.

Before applying anything, take the next free `[Axx]` tag from `GAPS.md` (A277 is the last used) and do not build while another session builds.

## Files that matter

| File | What it is | Used for |
|---|---|---|
| `2026-12-17_03_red_thread.md` | check 03 report, has a Handover block at the top | step 3 |
| `NEXT_03_red_thread_fix_walkthrough_prompt.md` | walk-through prompt for check 03 | step 3 |
| `2026-12-16_01_correctness_partial1.md` to `partial4.md` | check 01 findings F01 to F09, Part A | steps 4, 7 |
| `2026-12-16_01_correctness_MERGED.md` | interim merge of partials 1 to 4, still correct | read only, remade after Part B |
| `NEXT_01_correctness_prompt.md` | prompt for Part B | step 1 |
| `TRIAGE_01_correctness_prompt.md` | last step, run only after the final 01 merge | later |
| `2026-12-16_02_repetition_partial1.md` | F01 to F27. F01 to F10 applied, F11 to F27 open | step 8 |
| `2026-12-16_02_repetition_partial2.md` | F28 to F40, all applied | record only |
| `2026-12-16_02_repetition_partial3.md` | F41 to F52. F41 to F49 applied, F50 and F51 open, F52 rejected | step 8 |
| `NEXT_02_repetition_prompt_chunk4.md` | prompt for chunk 4 | step 2 |
| `done/` | stale or used, do not read | nothing |

## What is in `done/`
- `2026-12-16_02_repetition_MERGED.md`, stale. Made before partials 2 and 3 existed, shows 27 findings all "open" when most are applied. The merge is remade after chunk 4.
- `NEXT_02_repetition_prompt.md`, `..._after_partial2.md`, `..._after_partial3.md`, used. They started chunks 2 and 3.
- Nothing was deleted. The folder is not under git, so a delete could not be undone.

## Naming rule
`<date>_<check>_partialN.md` is work in progress, one chat. `NEXT_<check>_prompt.md` is what to paste into the next chat. `<date>_<check>_MERGED.md` is made by `../merge_reports.py` and never edited by hand. `TRIAGE_<check>_prompt.md` and `<date>_<check>_TRIAGE.md` are the last step. Finding ids are `<check number>-Fxx` in a merged file, so 01-F03 and 02-F03 are different findings. The merge script reads only `*_<check>_partial*.md` in this folder, so partials stay here.

## How to merge
From `agent_checks/`: `python3 -I merge_reports.py 01_correctness` (or `02_repetition`). It sorts findings blocker, major, minor, nit, adds the check number to each id, recomputes the counts and lists what the last partial says is not checked yet. When that part is empty the merged file is final and the triage prompt may be run on it.
