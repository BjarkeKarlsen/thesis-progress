# Handover: how the author and Claude work on the thesis text, and where they stand

Written 2026-12-18. Hand-in is 5 January 2027. Read this file, then `SESSION_CONTEXT.md` (the NEWEST 2026-12-18 block), then `thesis-progress/decisions/active/placement_map.md`.

## Start a new session with this

> Read `thesis-progress/decisions/active/HANDOVER_placement_workflow_2026-12-18.md` and follow it. Work the way it describes, one problem at a time. Take the next step from its list and tell me which one you take and why. Do not change, build or move any file before I have said so.

## How we work (the loop)

One problem at a time. The author can hold one thing in the head. Never batch.

1. **Say the problem in plain words, with the whole context.** Short sentences. No shorthand such as "item 12" or "F08". Name the section in words and quote the sentence. Few references.
2. **Check the facts first.** Read the thesis text, the appendix, the code and `GAPS.md` before proposing. The code decides. Reading is always fine. When the author's idea is not supported by the records, say so and give the reason (examples this session: "saves training time" has no test, "congestion occurs often" contradicts Token Passing's 2 steps, "there was one training stage" is false). Be honest about what was not checked.
3. **Propose the exact text.** Old text and new text, the reason in a sentence, the cost in words. For a larger change a "move sheet" in chat. Wait for apply, change or skip. A "yes" in the middle of a discussion is not a go-ahead.
4. **Ask before any action that writes, builds or moves a file.** The author said this twice. If unsure what "apply" or "go ahead" means, ask.
5. **Apply in a temporary copy only.** Name it `<chapter>_<topic>_tmp.tex` in `thesis/Chapters/` (copy with `cp -n`, check `cmp` against live). Edit the copy with exact strings (a short `python3 -I` script that asserts each start and end marker is found once is safer than long multi-line edits, a line break can sit inside a sentence). Never put a `%` comment in the middle of a line of text. Tag every change `% [A<N>]`.
6. **Build and show a comparison.** `bash thesis/build.sh Chapters/<file>.tex`. Check no errors, no undefined citation, and that every undefined reference exists in the live text (a chapter built alone cannot see other chapters). Make the comparison with `latexdiff --encoding=utf8 live.tex tmp.tex > x_diff.tex`, replace `\color{blue}` by `\color{green!50!black}`, build it, and tell the author the PDF path and the page of each change. Green is added, red is removed. Check no other session is building first (`pgrep -af 'latexmk|pdflatex|build.sh'`).
7. **The author reads.** Merge only on a clear word ("merge", "put it in"). The author may say hold.
8. **Merge.** Back up the live file to `thesis-progress/archive/temp/before_A<N>_<date>/`. If the live file is unchanged since the copy, applying the same edits gives a file identical to the reviewed copy (check with `cmp`). If another edit has landed, replace by exact text and never copy a tmp over live. Delete only your own tmp and diff files and their PDFs. Run `python3 thesis/tools/sync_xrefs.py --build` (it also builds main), check the page count and undefined references.
9. **Record.** An entry `### [A<N>] ...` appended to `thesis-progress/decisions/GAPS.md` (what, why, what was checked, what stays open). The old text word for word in `thesis-progress/decisions/active/MOVES_A<N>.md`. A NEWEST block in `SESSION_CONTEXT.md`. Take the next free tag by searching `GAPS.md` and the live text. Never commit or push, the author does.
10. **Never touch another session's temporary files.** See the list below.

No sub-agents unless the author says so in that message. Work for another agent is written as a prompt file the author pastes into a new session (examples: `agent_checks/12_appendix_review.md`, `13_number_readiness.md`, `trace_tooling_prompt_2026-12-18.md`).

## How we test a text as a reader

The reader knows some machine learning and a little reinforcement learning, is weak on graphs and graph networks, has read the Introduction to the Method, and has not seen the code, any appendix, or (for the Implementation) the Setup and Results.

- **First use.** Every term must be defined earlier or where it is first used. Run `thesis-progress/scripts/reader_checks/first_use.py`. It found that "benchmark", "rack" and "open grid" were never introduced.
- **Why.** Every design choice and every measure says why it is there, in the text where it is used. No overview schema or table whose job is to summarise. A table is fine when it holds data the reader looks up.
- **One claim, one place.** The paper holds every fact a claim depends on, an appendix holds detail and proof. Test: the answer test, the trust test, the repeat test (see `placement_map.md`).
- **Honest limits.** State what was not tried. Do not smooth over something that happened.
- **Pages.** The main text runs from printed page 1 to 86 of a limit of about 60 (note of 2026-10-19, the author may go a little over). Every addition should replace something. `scripts/reader_checks/section_words.py` counts words per section.
- **A cold read** by a fresh agent (check 07) or a real person on the printed pages, after a merge.

## Decisions the author made in this work (do not reopen without a reason)

- The reader does not open the appendices. Chapter jobs: Method gives the design and its reasons with no values and no results. Implementation says how it was built and run (what the model left open, evidence that the code is the model, how to repeat a run, the stack, where the code is). Setup is the design of the experiments with where each value comes from, no results. Details in `placement_map.md`.
- Implementation shape: a short simulator part (generator paragraph and map, then the evidence paragraph from Appendix I), and a stronger Learning section. Pseudocode only where it replaces words (the training and checkpoint algorithm). No code-map table or block diagram of the parts.
- Training is said as it was: two stages at 16 agents, with the reason (the first run left the learned controllers behind), the pilot (Appendix H), and the untried alternative (random weights on the long episodes), pointing to the Discussion's limit on one training run per rule.
- Measures: each explained in the text where it is used. The result is the order service time where a fleet keeps up and the served share where it does not. The others explain or guard. The guards (lost units, stalls, locks) sit after the keep-up check.
- Wording: "built so that congestion can arise". Token Passing avoids blocking by waiting, so an idle agent that waits for a free endpoint is also standing still. The Discussion may say this later.
- The Abstract and the Conclusion wait until the appendices are checked. The Introduction is provisional (wording of Question 1, the roadmap).

## Where we stand

**Applied, with backups, log entries and moves files:** A281 (four moves Method to Implementation, new subsection Assigning tasks and placing stock), A282 (generator paragraph and map figure, orienting sentence for the graph network, layout paragraph cut from the Setup), A284 (Setup, What is measured, table cut, guards moved), A285 (four small cuts in the Setup), A286 (Implementation cuts, about 136 words, the weights table is one sentence). Main text builds, 105 pages.

**Also applied:** A283 (training algorithm, the two-stage argument with the author's account, the equal-budget reasoning, Setup 6.4) and A287 (the threat to validity of the training in the Discussion), old text in `MOVES_A283_A287.md`. Main text builds, 106 pages. **Nothing of mine is left in a temporary copy.** The next session takes the Results chapter, see `PROMPT_results_session_2026-12-18.md`.

**Another session's temporary files (do not touch):** `4.Implementation_tmp.tex`, `5.ExperimentalSetup_tmp.tex`, `5.Results_tmp.tex`, `5.Discussion_tab_tmp.tex`, `H.Training_tab_tmp.tex`, `I.Checks_tab_tmp.tex`, `J.Results_tab_tmp.tex`. The tags A278 and A280 are only inside those temporary files, in no live file and not in `GAPS.md` (this was reported wrongly at first and corrected on 2026-12-18). The files hold unmerged work, for example the Results sentences that every policy serves more after the long stage and that the timing runs were made on one PC, the KL penalty sentence in the Implementation, the restructure of Appendix H into Values that were not tuned, and new tables in Appendices I and J. Do not delete them without asking the author. On 2026-12-18 the author decided to take these files in another session. The rule for then: delete a temporary file only after its unique content is merged or rejected. To see what is unique, compare it with the live file (the lines only in the temp copy) and read those lines with the author. The nine old review PDFs of 2026-12-16 (the `f07` and `today` diffs of the Discussion, Conclusion and Appendices H, I and J) were deleted on 2026-12-18 because their changes are merged and logged (A274, A275, A276). `thesis/Chapters/tmp1.tex` (September, tracked by git) was not touched. Whether `H.Training_tab_tmp.tex` is the author's own work is still an open question to ask.

**Known problems not from this work:** three references are undefined in the main build (`tab:app:firststage`, `tab:app:scalecap`, `tab:app:lockslayout`, labels of tables in Appendices H, I, J).

## Next steps, in the order I suggest

1. **Done (A283 and A287).**
2. **Done (A286):** the need-and-placement pass for the Implementation. Two items were left out on purpose (the sentence that is the argument for "no collision remains", and the Token Passing path clause). What is left for the Implementation is steps 3 and 4 below.
3. **The evidence paragraph** in Implementation, Checks and the log: the four checks and the reproduction of Ma et al. (8 per cent shorter service times on average, from 34 per cent shorter to 3 per cent longer over 30 settings, storage and orders switched off). Say that Token Passing has three jobs, evidence here, load setter in the Setup, reference in the Results. A draft is in the chat history of 2026-12-18 and in `placement_map.md` (row I12).
4. **The Learning section of the Implementation**, from the training rows of `placement_map.md` (T05 to T21): the missing facts are the machine used for timing, the second stage's start point, and that three PPO values have no source (the Setup says "cited", Appendix H says not tuned).
5. **Group 2 of the Method move sheet:** the number of zones, the reward values and the distance scale value are missing from the Setup, the limit of the shaping guarantee from the Discussion, and the value five in How standing still is read.
6. **The trace tooling:** paste `trace_tooling_prompt_2026-12-18.md` into a fresh session. The run figure for the Implementation waits for it.
7. **Appendix review and number audit:** `agent_checks/12_appendix_review.md`, then `13_number_readiness.md`. Then check 01 Part B for the Abstract and Conclusion numbers. `agent_checks/reports/INDEX.md` has the state of every check.
8. **Then Results and Discussion**, with the same loop. The Results should mirror the Setup: the answer first, then the explanation, then the guards.

## Files

- Map of what belongs where and why: `thesis-progress/decisions/active/placement_map.md` (chapter jobs, tests, 26 training rows).
- What each merge changed: `MOVES_A281.md`, `MOVES_A282.md`, `MOVES_A284.md`, `MOVES_A285.md` in `thesis-progress/decisions/active/`, and the entries in `GAPS.md`.
- Agent checks and their state: `thesis-progress/decisions/active/agent_checks/` (`reports/INDEX.md` first).
- Helper scripts: `thesis-progress/scripts/reader_checks/first_use.py` and `section_words.py`.
- Backups: `thesis-progress/archive/temp/before_A<N>_2026-12-18/`.
