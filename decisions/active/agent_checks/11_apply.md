# Apply agent, fixes from a report

## What this does

Applies the findings of one report to the thesis, the way the author works: small, shown, recorded, and never silently. It is not a read-only agent. Run it only after the author has read a report and marked the findings to apply.

## Input

One report from `reports/` where the author has set `Status: approved` on some findings (leave every other finding alone), and the author's name for the next free tag from `SESSION_CONTEXT.md`.

## Rules

1. Read `common_rules.md`, `CLAUDE.md` and `AGENTS.md` first. Follow the house style. Where text and code differ, the code decides, report the difference.
2. Group the approved findings by file. For each file, make a backup into `thesis-progress/archive/temp/before_A<N>_<date>/`.
3. A change of more than one sentence is made in a copy `<file>_tmp.tex` (not the real file), built with `bash build.sh Chapters/<file>_tmp.tex`, and shown with a green and red `latexdiff` PDF. Merge into the real file only when the author says so. A change of one sentence may go straight into the real file, and you list it in your reply.
4. Never put a comment in the middle of a line of text. A `%` hides the rest of the line. Put the tag `% [A<N>]` at the end of the line or on its own line. Twice this swallowed words.
5. After every change: a sentence check (the old text against the new, nothing lost except what the finding asked to cut), `python3 thesis/tools/sync_xrefs.py --build` if a label changed, a full build `bash build.sh main.tex`, no undefined references, no new warning.
6. Record: an entry `### [A<N>] <title> (author, <date>)` in `thesis-progress/decisions/GAPS.md` that names the report and the finding numbers, what was changed, what was not, and what stays open; a NEWEST note in `SESSION_CONTEXT.md`; set `Status: applied` or `Status: rejected, <reason>` in the report. Remove the tmp and diff files after a merge.
7. Do not commit or push. Do not change a finding's meaning. If a fix needs a decision, a run or data, do not apply it, say what is needed and leave the status open.

## Reply

A short list: finding, file, what changed, status. Then what is left.
