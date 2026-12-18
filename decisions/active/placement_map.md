# Placement map: where each fact belongs, and why

Started 2026-12-18 by the author and Claude together. Hand-in is 5 January 2027.
Nothing in `thesis/` was changed to make this file. It is a map, not an edit list.

## How to use this file (for the author and for the next agent)

Read this file before you move, cut or add text in a chapter or an appendix. It says three things.
1. What each chapter is for, so you can tell if a fact is in the right chapter.
2. Which facts the reader needs, and why, judged against the research questions.
3. Where each fact is now, so you see at once what is missing, wrong or in the wrong place.

Rules of this file:
- The reader is assumed **not** to open the appendices. Every fact that a claim or the reader's understanding depends on must be in the main text. An appendix holds detail and proof.
- The agent proposes the verdict on each row. **Only the author fills in the last column.** A row is settled when the author has written a decision there.
- Do not edit a chapter because of a row until the author has decided it. Changes to the thesis follow the normal rules (tmp copy, diff, a `GAPS.md` entry).
- Check a row against the code or the text before you rely on it. Line numbers move, so rows name sections, not lines.

## The test for every fact

A fact is judged against the research goals of the thesis, in the words of the Introduction.

Main question: how much does demand storage shorten the service time of orders, how does that gain differ between the three controllers, and does closing the loop add to it?
- **Question 1.** How much shorter is the order service time under demand storage than under fixed storage, and how does that gain differ between the three controllers?
- **Question 2.** How does closing the loop, so that storage also avoids shelves where robots keep standing still, change the order service time compared with demand storage?
- **Question 3.** How does the share of work a learned controller serves change when it is moved from the warehouse size it was trained at to a larger or smaller one, with the fleet and the orders growing in step?
- **Question 4.** How do learned messages between nearby robots change the share of work the decentralised controller serves, and does that depend on the storage rule?

Ask these in order.
1. **Answer test.** Does the answer to one of the four questions, or a claim in the Abstract, Results, Discussion or Conclusion, depend on this fact? If yes, the verdict is **Needed**. It stays in the main text, in the chapter whose job it is.
2. **Trust test.** If not, would a reader doubt a result, or misread it, without this fact? If yes, the verdict is **One sentence**. The main text gives it briefly, and the appendix keeps the detail.
3. **Repeat test.** If not, is it only needed to repeat the run or to check a number? Then the verdict is **Detail**. It belongs in the appendix or the Implementation, and the main text need not mention it.

## What each chapter is for

These statements come from the author's decisions. A chapter that holds something outside its job, or lacks something inside it, is a row below.

| Chapter | Its job | It must give | It must not give | Decided by |
|---|---|---|---|---|
| Method (4) | Explain why the controllers and the learning are designed as they are | The design and the reason for each choice: storage rules, task assignment, the three controllers, what an agent sees, the reward, what is learned from whose reward | Parameter values, a pointer to an appendix for a value, run outcomes | Author, 7 December 2026 (no values in the Method), reward table moved out |
| Implementation (5) | Say how the design was built and run in code, so the reader can find the model in the code and repeat a run | The software parts and how they fit. What the model left open and the code decided. Evidence the code is the model. How a run is repeated (seeds, streams, what is logged). The software and hardware used. Where the code and data are | The model itself, experiment choices, values, results | Author, 9 December 2026 (engineering only, warehouse generator kept) |
| Experimental Setup (6) | Be the design of the experiments, held before any number is read | What varies, the warehouses and orders, the load, how the controllers are trained, what is measured, how a condition is judged, and where each value comes from | Results | Author, 16 and 17 December 2026 (split from the Results chapter) |
| Appendices | Hold detail and proof for those who check | The numbers behind a choice, pilots, curves, tables, hours, how to repeat | Anything a claim depends on and the main text lacks | Author, 18 December 2026 (this file) |

Still to write with the author, one chapter at a time: Problem Formulation, Results, Discussion, Related Work, Conclusion.

## Ledger 1: training facts

The first part of the map. A row is one fact.

Verdict key: Needed, One sentence, Detail (see the test above).
Status key: **ok** the main text has it where it belongs. **missing** the fact is needed but only the appendix has it. **wrong** the main text says something the appendix or code contradicts. **told twice** it is in the right place and also repeated elsewhere. **verify** the agent has not checked it.

| ID | The fact, in full | Why the reader needs it (which question or trust) | Verdict | Belongs in | Now in the main text | Now in an appendix | Status | Author decision |
|---|---|---|---|---|---|---|---|---|
| T01 | Each controller and storage rule has its own trained policy, trained under the rule it is tested with | Questions 1 and 2 compare whole systems (rule plus policy), so part of a gain can come from training | Needed | Method (Learning) | Method, Discussion | none | ok | |
| T02 | The training credit is the mean reward of a group, whole fleet for centralised, one zone for section-based, the agent alone for decentralised, so the three controllers do not learn the same thing | Question 1 compares controllers and Question 4 asks about messages. The credit is part of what deciding locally costs | Needed | Method (Learning) | Method | none | ok | |
| T03 | The algorithm is PPO, and its critic sees only what the policy sees | Trust. A critic that saw more would favour some controllers | Needed | Method (Learning) | Method | Appendix H | ok | |
| T04 | Messages are learned together with the rest of the network | Question 4 | Needed | Method (Learning) | Method | none | ok | |
| T05 | Seeds are split three ways before any run: training, validation (chooses the checkpoint) and test (gives the results). The counts are 250, 5 and 20 | Trust. The test seeds must not choose anything. The reader also needs the counts to judge the evidence | Needed | Experimental Setup (How the controllers are trained) | Setup gives the split, 5 validation seeds in the checkpoint rule and 20 test seeds. **The 250 training seeds are not given in the Setup** | Appendix B table, Appendix H | ok after A283 (250, 5 and 20 are in the algorithm) | |
| T06 | At 16 agents training has two stages for every controller and rule. First 500 000 steps on episodes of 2000 steps, then 2 000 000 steps on episodes of 16 000 steps | Every result at 16 agents comes from these policies | Needed | Experimental Setup (Two stages) | Setup | Appendix H | ok | |
| T07 | **Why there is a second stage.** The first-stage policies fell behind at 16 agents. A pilot found two causes. The episodes were too short, because a policy broke down after 10 000 to 20 000 steps, later than a training episode ever reaches. The budget was too small, because a second run kept learning | The reader sees a second stage and asks why. Without the reason it looks arbitrary | One sentence (the reason). The pilot numbers stay as Detail | Experimental Setup (Two stages) | Setup says only that it saves training time and that the episodes are longer than a test run | Appendix H, under its Method heading | ok after A283 (the reason is in the Setup) | |
| T08 | **Where the second stage starts.** It starts from the checkpoint the first run was tested with, between 0.20 and 0.50 million steps into the first stage, not from the end of the first run. So the twelve policies start from different points | Each policy has its own training path. This is part of why one training run per rule is a real limit, and it shows that the validation seeds shaped the starting point (the test seeds did not) | One sentence | Experimental Setup (Two stages) | Setup says "from the weights of the first run" and nothing more | Appendix H (checkpoint table and text) | ok after A283 | |
| T09 | Every one of the twelve policies serves more after the second stage than after the first. The first-stage runs are kept as earlier runs | A result at 500 000 steps would give a different picture. It shows that training length decides what the learned controllers achieve | One sentence | Discussion (training length) | The Discussion may point to the appendix table (to verify) | Appendix H table, first stage against long stage | verify | |
| T10 | Several runs were still improving when the budget ended | A learned controller that has not finished learning looks worse than it is. This weakens the claim that the learned controllers fall behind | Needed | Results (Training) and Discussion | Results, Discussion | Appendix H curves | ok | |
| T11 | The checkpoint rule: of the checkpoints that keep up on every validation seed, take the one with the shortest mean pick service time. If none keeps up, take the highest throughput. A checkpoint is saved every third iteration, every checkpoint is kept | Trust. The reader must know how the tested policy was chosen | Needed | Experimental Setup (The checkpoint) | Setup. Also told in the Implementation and in Appendix H | Appendix H | ok after A283 (the rule is in the algorithm, the Setup paragraph points to it) | |
| T12 | Validation plays the same episode length the run trained on | Detail. It explains why the drop from validation to test is large | Detail | Implementation | Implementation | Appendix H | ok | |
| T13 | No value is tuned for one controller. Every controller trains with the same values | Trust. A difference between controllers should not be a difference in training effort | Needed | Experimental Setup (Values) | Setup | Appendix H, B | ok | |
| T14 | **Where the learning values come from.** Learning rate, clipping value and GAE parameter are cited from the PPO paper. Epochs (5), minibatch size (128) and entropy coefficient (0.02) were not tuned and have no source. The KL penalty and the value-loss clip are library defaults | Trust. This limits how far the learned controllers can be judged | Needed | Experimental Setup (Values), and one sentence in the Discussion limits | **Setup says "the learning values from cited sources"** | Appendix H and B say three are open and two are defaults | wrong | |
| T15 | The network was set once and not searched: 2 message-passing layers, width 32. A pilot with 4 layers was run, looked no better in training curves, and is parked, not evaluated | The Discussion limit "the network was set once" depends on it | Needed (the limit). Pilot is Detail | Discussion (limits) | Discussion says it was set once | Appendix H says no sweep was run. The reasons for 2 layers and width 32 are an open decision of the author | ok, reasons open | |
| T16 | No training or test run is stopped when agents jam | A stop would make a jam cheaper, so jams are seen in full | One sentence | Experimental Setup | Setup | none | ok | |
| T17 | A training episode stops after a fixed number of steps, and the critic's estimate stands in for what comes after. Work left open at the stop is not charged | A policy whose critic is poor may care too little about late work. Longer episodes reduce this | One sentence | Implementation, with the consequence in the Discussion | Implementation, Discussion | none | ok | |
| T18 | Three runners play side by side. One iteration is one whole episode from each runner. A checkpoint holds the weights, the optimiser state and the settings | Repeat test | Detail | Implementation | Implementation | Appendix H | ok | |
| T19 | Twelve policies are trained, all at 16 agents. The 8, 32 and 64 agent warehouses are played by the 16-agent policies trained under congestion-aware storage. No policy set was trained for another size | Question 3 depends on it entirely | Needed | Experimental Setup (Twelve policies and the test of scale) | Setup | none | ok | |
| T20 | Python 3.10, PyTorch 2.13 with CUDA 12.6, Ray RLlib 2.57 | Repeat test | Detail | Implementation | Implementation | none | ok | |
| T21 | **The machine decision time was timed on.** An 8-core Intel i7-9700K PC with an NVIDIA RTX 2070 Super. Learned controllers run on the GPU, Token Passing on the CPU | The Costs result compares decision times across hardware. The reader needs the machine to read the numbers | One sentence | Implementation | Implementation points to a table that is in an appendix | Appendix H machine table | missing | |
| T22 | Training took about 520 hours in all. A long stage took 25 to 55 hours per policy, on different machines, and several moved between machines | A reader judging the learned controllers may ask what training effort stands behind them | One sentence (author decides) | Experimental Setup, or Detail | none | Appendix H hours table | verify | |
| T23 | Five long-stage runs were restarted on a Colab machine from their own checkpoint, with fresh optimiser state, because of a software error in resuming. The weights carried over | It bears on the claim that every run was trained the same way | Author decision. The author left it out of the paper on purpose on 24 November 2026 | | none | Appendix H mentions restarts only through the hours table | verify | |
| T24 | Each policy has one training run, so a difference between two policies also holds the luck of the training | A central limit on every comparison | Needed (said once, with a pointer) | Discussion (one training run per rule) | Abstract, Setup, Results, Discussion, Conclusion (cut to fewer by the repetition check) | Appendix J | ok | |
| T25 | The pilot behind the second stage, with its numbers: 0.079 to 0.184 tasks per step in training, served share 0.37 to 0.56 on test seeds, budget and episode length changed together so it cannot say which helped more | Repeat and check test | Detail | Appendix H, under Results | Appendix H, under the heading Method | Appendix H | told in the wrong place in the appendix | |
| T26 | Learning curves, PPO health plots, per-policy training hours | Check test | Detail | Appendix H | Results shows the main learning figure | Appendix H | ok | |

## What these rows say, in plain words

- **Four facts the paper needs are only in an appendix:** the number of training seeds (T05), the reason for the second stage (T07), where the second stage starts (T08), and the PC used for timing (T21).
- **One sentence in the paper is wrong as written:** the Setup says the learning values come from cited sources (T14).
- **Three rows need the agent to look first:** T09, T22 and T23.
- Everything else is in the right place. The checkpoint rule is told in three places (T11), which the repetition check can handle.

## Not yet in this map

- The Implementation chapter, fact by fact (the six things it must give).
- The Method, the Problem Formulation, the Results, the Discussion, Related Work and the Conclusion.
- Appendix H's own structure (an unnamed temporary copy of it exists, `H.Training_tab_tmp.tex`, whose owner is not known yet).
- A check of the training rows against the code in `slap-mapd-coupling`.

## Open questions for the author

1. Does the Setup state the three values with no source (T14) in a sentence, and does the Discussion get one limit sentence about them?
2. T22: is the training effort worth a sentence in the paper?
3. T23: the five restarted runs were left out on purpose in November. Does that still stand?
4. Is `H.Training_tab_tmp.tex` your work in progress? Nobody edits Appendix H until this is answered.
