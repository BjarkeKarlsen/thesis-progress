# Check agents for the thesis

`common_rules.md` is the shared header, it is pasted before any check and is not a check. Ten read-only review prompts, `01` to `10`, are numbered in the order to run them, and one apply prompt, `11`. Each check reads the thesis for one kind of problem and writes a report where every finding says the problem, why it matters and how to fix it, so the author can decide and an apply agent can act. Written 2026-12-17.

## The checks

| No. | Check | Problem it analyses, and why |
|---|---|---|
| 01 | Correctness | Whether the text is true. A: model and code statements against the code (the code decides). B: every number against its source, arithmetic recomputed. |
| 02 | Repetition | Every claim, finding, limit or reason said in more than one place, and which one place should keep it. |
| 03 | Red thread | From the Implementation to the Conclusion: what each chapter is for, the joints between chapters, the trace of each question and contribution, terms used before they are met. |
| 04 | Design holes | Whether the design can answer the questions asked: unanswerable questions, confounded comparisons, objective and reward mismatch, fairness against the reference planner, missing baselines. |
| 05 | Validity | Whether the conclusions follow: internal, construct, statistical and external validity, leakage, claims worded stronger than the evidence, missing threats. |
| 06 | Examiner | The 40 hardest defence questions and whether the thesis answers them. |
| 07 | Cold reader | A reader who knows ML but not this field reads only the PDF and logs every place they get lost. Finds what the author can no longer see. Run again at the end. |
| 08 | Language | How the lines are written. Broken, hard or off-style sentences cost the reader the point. Also finds words swallowed by a `%` comment. |
| 09 | Figures and tables | Captions against the rules, floats against text and code, layout faults from the rendered pages. |
| 10 | Reproducibility | Whether the Implementation's promise to repeat a run holds against the repository, configs and notes. Any time. |
| 12 | Appendix review | Whether the appendices are in a sensible order, each number has a home, every table says how to read it, and the hand-in folder uses the current letters. Read-only, run before 13. |
| 13 | Number readiness | Every number of the appendices, and every number the main text takes from them, against its source and against the other places, and whether the results make sense. Run last. |
| 11 | Apply | Not a check. Applies the findings the author approved, with backup, tmp copy, diff PDF, `GAPS.md` entry. |

The numbers are the order to run them in. Content first (01 to 05), then what is still unanswered (06), then the cold reader (07), then wording and layout (08, 09), and reproducibility any time (10). Wording and layout checks run late so that they are not done twice.

Checks that already exist as skills in `thesis-progress/.claude/skills` and are not repeated here: citations (`auditing-thesis-citations`), definitions and notation (`auditing-thesis-definitions`), labels and references (`auditing-thesis-references`), structure (`auditing-thesis-structure`), the rubric (`evaluating-thesis-rubric`), the overall validator (`validating-latex-theses`), style (`reviewing-thesis-style`) and the author's own red margin notes (`reviewing-like-the-author`).

## How to use one check

1. Build the thesis once (`bash thesis/build.sh`) so `pdf/main.pdf` is current, and let nothing build while the agent works.
2. Open a fresh Claude Code session in `/home/bjarkek/Documents/thesis`. Paste `common_rules.md` and then one prompt file (start with `01_correctness.md`) as the message. Each check is meant to run alone, in its own session or sub-agent, so it does not carry the other checks in its head.
3. The agent prints its report. Save it as `reports/<date>_<name>.md` (make the folder if it is missing).

Or tell the main session "run check 01" and it starts one sub-agent with `common_rules.md` and that prompt.

## The loop

1. Run a check as above. Read the report.
2. In the report, change `Status: open` to `Status: approved` on the findings to apply, `rejected, <reason>` on the others. Findings with Kind `author decision`, `needs data` or `needs code run` are not applied by an agent until you have decided.
3. Run the apply agent (`11_apply.md`) on that report. It works in tmp copies, shows a diff PDF, merges on your word, logs `GAPS.md`, and sets the status to applied.
4. Rebuild and run the same check again. A finding that comes back is not fixed.

## Notes

- The agents are read-only and told not to build or commit. The reports are untrusted until read: an agent can be wrong, so every finding with a quote and a line is checked by the author before it is applied. Checks 01 and 07 are the ones most likely to find real errors, and check 07 only works if the agent does not read the source.
- The agents search `GAPS.md` and do not report what the author settled. They may still report something that is settled, tell them so in the report and mark it rejected.
- Rerun a check after big edits. Run them in the order of the numbers.
