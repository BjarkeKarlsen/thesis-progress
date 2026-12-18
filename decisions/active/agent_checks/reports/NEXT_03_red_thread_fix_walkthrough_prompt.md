# Walk-through prompt: fix the red thread problems one at a time

Paste this to an agent together with `common_rules.md`, `11_apply.md` and the report `2026-12-17_03_red_thread.md`. Written 2026-12-16, hand-in is **5 January 2027**.

## Your job

Help the author fix the open problems of check 03 (red thread), **one at a time, or two at most**. Do not apply a batch. Do not plan in weeks, each problem is a few minutes to an hour. The author decides every change.

## How to run the walk-through

1. Read `CLAUDE.md`, `AGENTS.md`, `common_rules.md` and `11_apply.md`. Talk to the author in short, simple sentences. No arrows in descriptions. UK spelling. No dashes, colons or semicolons joining clauses in thesis text.
2. Read the report. The line numbers in it were taken before the repetition changes (A273) and the edits of A271 and A272, so **find each quote in the file again before you rely on a line number**.
3. Take the next problem from the list below. Tell the author three things in plain words: the problem, why it matters, and how you would fix it, with the exact proposed text when it is a text change.
4. Where the list says "read first", read that part of the file before you propose text. Say what you found, also when it differs from the report. Where text and code differ, the code decides.
5. Wait. The author answers apply, change, or skip. A "yes" in the middle of a discussion is not a go-ahead.
6. On apply, follow `11_apply.md`. One sentence may go straight into the real file. More than one sentence goes in a `_tmp.tex` copy with a green and red diff PDF, and is merged only when the author says so. Take the next free tag from `SESSION_CONTEXT.md`.
7. After each problem set its status in the report (`applied`, `rejected, <reason>`, or `open, <what is needed>`) and add one line to the GAPS entry. Then ask which one is next. Let the author choose the order.

Do not commit or push. Do not edit anything the author has not approved.

## The open problems

### Small fixes (a sentence or two each)

**F14. The Conclusion's RQ1 ordering is wider than the table.**
- Problem: The Conclusion says the centralised and section-based controllers are about equal and the decentralised one serves less. That holds under fixed and demand storage. Under congestion-aware storage the three cannot be told apart. Under demand storage the section-based controller serves more than the centralised one.
- Fix: Write it in two parts. "Under fixed and demand storage the centralised and section-based controllers are about equal and the decentralised one serves less. Under congestion-aware storage the three cannot be told apart."
- Read first: the tables of Results 7.2 and 7.3 (`tab:exp:storagechange` and the controller table), because "about equal" under demand storage may need a softer word.
- Where: `6.Conclusion.tex` RQ1, `5.Results.tex`.

**F13. The Method ends on a side topic.**
- Problem: The last subsection (What each controller gains from backing out) is about locks. It comes right after the credit, which is the real end of the argument, and nothing ties the two together.
- Fix: Keep the subsection and add a first sentence that ties it to the credit, for example "The credit of the previous subsection also decides what an agent gains from backing out of a lock." Keep the closing line "This completes the design of the three controllers and of how they learn."
- Read first: the subsection and the credit just before it, so the sentence says what is true.
- Where: `4.Method.tex` (near the end, search "backing out").

**F11. The Implementation uses terms the Setup defines later.**
- Problem: The Implementation says "250 training seeds", "validation seeds" and "the twelve policies" before the Setup defines them. The Setup defines the three-way seed split and the twelve policies and never states 250. The checkpoint rule is in the Setup, and the Implementation says "the choice" with no pointer.
- Fix: Add a pointer to the Setup where the split is first used and one where the twelve policies are used. State 250 once in Setup 6.4 (How the controllers are trained). Add a pointer to the checkpoint rule.
- Read first: check that 250 is right against the training config before stating it.
- Where: `4.Implementation.tex` (search "250 training seeds"), `5.ExperimentalSetup.tex`.

**F12. The Results end without a hand-over, and Related Work does not say why it follows them.**
- Problem: The Results end on a figure. Related Work follows, and its last section (How the results compare) reports findings no earlier chapter states (20 to 42 % faster, waiting shares on the large warehouse, the distance cap). The opening of Related Work does not say its last section reports results.
- Fix: End the Results with one sentence ("The next chapter reads these against earlier work, and the Discussion then explains them"). Add to the Related Work opening that its last section sets the thesis's results next to published ones, with a pointer to the appendix for the large warehouse.
- Where: end of `5.Results.tex`, opening of `5.RelatedWork.tex`.

**F16. A heading says "three" and lists four.**
- Problem: "Three changes could bring the learned controllers closer to Token Passing" is followed by four paragraphs. The last one ("Longer test runs") says a change would not help.
- Fix: "Two changes could bring them closer" for the first two paragraphs, keep the critic paragraph as the third, and move "Longer test runs" up beside the training-length paragraph.
- Where: `5.Discussion.tex`, section 9.1.

### Structure fixes (a paragraph or a table)

**F04. RQ3 has no table or figure in the Results.**
- Problem: RQ3 is one of four questions and the Setup spends a long paragraph on its design. The Results give three paragraphs of numbers. The only table behind them is in Appendix J (`tab:app:scale:share`) and holds 32 and 64 agents only. Already open in GAPS [A264] (a).
- Fix: Add a table to Results 7.5, controller by 8, 16, 32 and 64 agents, with mean served share and the number of seeds that keep up, copied from Appendix J and the 8 and 16 agent tables. Shorten the paragraphs to the two points they make.
- Read first: the 8 and 16 agent tables, so the numbers are copied and not retyped. Check 01 owns number checks, so copy exactly and say where each came from.

**F15. Section 7.3 mixes two questions.**
- Problem: The first paragraph of 7.3 answers RQ1 for the learned controllers. The second paragraph and Table 7.4 compare the controllers with each other, which answers no research question and is the only place that does it.
- Fix: Move the controller comparison and Table 7.4 to the end of 7.2 under a paragraph heading "The controllers against each other". 7.3 is then the demand storage change only. Move text word for word (see the memory note: moved text keeps its wording).
- Where: `5.Results.tex`.

**F02. The Setup designs a comparison the Results never make.**
- Problem: The Setup gives a paragraph and an equation (`eq:relgain`) for comparing the percentage gain between controllers. In the Results only Token Passing has a gain, so the comparison is never made. The equation is used only in Appendix D.
- Fix: In the Setup say that the percentage form is used where more than one controller keeps up, and that only Token Passing does at 16 agents. Or move the paragraph to the appendix that uses it. Ask the author which.
- Where: `5.ExperimentalSetup.tex` (about the relative gain), `D.Warehouses.tex`.

**F09. Design details sit in the Results, and the Setup does not mention 128 agents.**
- Problem: The design of the timing runs (128 agents, five seeds, 3 000 steps, the last 1 000 timed, policies trained at 16 agents) is a paragraph of the Results. The Setup lists scale as 8 to 64 and never mentions 128.
- Fix: Move the design paragraph to Setup 6.5 beside the definition of decision time. Add 128 to the scale row of the factor table with a note "decision time only". Leave one sentence in the Results.
- Why Setup and not Implementation: the Setup says what was run and why (fleet sizes, seeds, why 128). The Implementation says how the code does it (how a step is timed, what the log holds). The paragraph is design, and decision time is already defined in the Setup.
- Read first: Implementation 5.4 (Scoring a run, timing). If it already says how the 3 000 steps are timed, leave that part there and move only the reasons. Say what you found before proposing the split.

**F10. The Setup tells three results.**
- Problem: Trip lengths of 17 to 38 steps at 8 agents, Token Passing's waits of at most 74 steps, and "Twenty seeds give an interval on Token Passing's gain of 3 to 6 points either side".
- Fix: Say where each came from ("in the sweep of Appendix X"). Move the interval sentence to the Results.
- Read first: find the source of each number in `results/` or the appendices. Ask before cutting any.

### Needs the author's decision or research

**F07. Five numbers first appear in the Discussion.**
- Problem: The longest stand-still (80 to 321 steps against 9 to 16), the effect of longer training, the share of warehouses with a one-lane workstation aisle (14 and 27 %), the effect of owed shipments (0.04 to 0.08), and the validation drop (0.06 to 0.26). They are findings, not interpretation. The reader cannot check where they come from. Open in GAPS [A268] and [A270]. Approved in principle by the author on 2026-12-17: move them and fix.
- Fix: For each number find the source in `results/`, put it in a table in Appendix J and point to it from the Discussion. For the 14 and 27 % of warehouses find the source first, and ask before cutting. Do the numbers one at a time.

**F03. The effect of demand storage differs between controllers, and the thesis drops it.**
- Problem: Table `tab:exp:storagechange`: the decentralised controller under demand storage serves 0.246 more than under fixed storage on all 20 seeds, and the centralised one serves 0.101 less. The Discussion says nothing about it. The Conclusion says "stays open".
- Fix: Add to Conclusion RQ1: "Under demand storage the decentralised controller serves 0.25 more than under fixed storage and the centralised one 0.10 less". Add a paragraph to Discussion 9.2 on what is known (each policy was trained once under each rule, so the sign can come from training) and what is not traced.
- Status: **waiting for the author's research on the cause.** Do not write it before the author says. If the cause is not found, write what is known and what is not.

**Spine sentence (added by Claude, not in the report).**
- Problem: No sentence in the Abstract or the Introduction says what the thesis found. The questions are asked but the story is not told.
- Fix: One sentence in the Abstract and one at the end of the research questions section, along the lines of: demand storage clearly helps Token Passing, the learned controllers do not yet keep up with it, and they do not carry over to other sizes. Each chapter opening can then point back to it. Propose the wording and wait.

**Contribution 2 framing (added by Claude, not in the report).**
- Problem: The Introduction lists congestion-aware storage as a contribution, as if a success. The Conclusion says it did not beat demand storage for Token Passing and that the rise for the learned controllers cannot be traced to the rule. The surprise comes at the end.
- Fix: One sentence in the Introduction that calls it a rule that is built and tested, with the result open.

**F08, optional. Section 9.1 promises causes and lists what is not known.**
- Status: applied as a retitle and an opening (A272). The 16-agent shortfall still has no supported cause. A small test or trace would turn "not traced" into a finding. Ask the author only if they want to spend research time on it. It competes with F03.

## Applied already, the author reads them later

Do not re-apply. If the author asks, show them in the file.
- **F01** (A272). Decision time and put-away cost in the Conclusion, paragraph "Cost".
- **F05** (A271). Distance label and scale shortfall, Discussion Scale and Appendix I Table `tab:app:scalecap`. Open inside it: "about 86 steps" is old text and not rechecked (check 01). Centralised and section-based were not run with the cap.
- **F06** (A272). The Discussion on messages now opens with the large effect.

## After the last problem

Offer to re-run check 03 (red thread), since it was run before the repetition changes and before these edits. Offer check 01 on the numbers that were added.
