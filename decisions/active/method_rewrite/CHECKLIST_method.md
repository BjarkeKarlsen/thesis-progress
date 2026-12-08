# CHECKLIST_method.md

Old file: `method_old.tex` (read-only, never edit). New file: `method_new.tex`. Ledger: `LEDGER_method.md`.

## Rules for the agent
- Author rule 2026-12-07: the Method has no parameter value and no pointer to an appendix for a value. Overview items that return later (conflict resolution, what an agent sees, the consequence for learning) are written in their own sections, not in the opening.
- One section per session. Draft, update this file and the ledger, build, report, STOP. Continue only when the author writes "next".
- Tick `drafted` and `built` yourself. Only the author ticks `reviewed`.
- Every ledger row needs a decision (KEPT, MOVED, CUT) before the chapter counts as done.
- Anything marked NEEDS AUTHOR stays a TODO in the text until the author answers.
- Tags: ADD new text, FIX change existing text, SHORTEN, MOVE to another place, CUT delete, KEEP unchanged apart from term fixes, CHECK or VERIFY look it up.

## Author decisions (fill in before starting)
- [x] D1 Game: informal in 5.2, formal at the end of 5.6. Answer:
- [x] D2 Controller order in 5.6 (centralised, section-based, decentralised, as in Chapter 4, or decentralised first). Answer:
- [x] D3 Beta and the pick-ranking weight (marked OPEN in the source). Answer:  Beta is simply just set to 1 to keep it easy and pick-ranking weight is in the code
- [x] D4 Reward table stays in the Method or moves to app:params. Answer: Move it values belong in the experiment. 
- [x] D5 Section-based field of view: one sentence in the main text, or stay in the appendix. Answer: With appendix the reader will not understand how we modelled it so in main text.
- [x] D6 Network diagram in the main text, or keep in Implementation. Answer: /home/bjarkek/Documents/thesis/thesis-progress/decisions/active/readability_review/diagram.tex has the 3 diagrams where we simplify it


## 5.1 Overview (no section any more, the chapter opening, decided 2026-12-07)
Says what is fixed, what varies, and how one step runs.

- [ ] 1.1 ADD: One sentence defining "environment": the warehouse and its fixed rules (map, task creation, stock updates, conflict resolution).  (from: new; reader is never told what it is)
  - drafted [x]  built [x]  reviewed by author [ ]  note: no new definition, the opening names the environment of the Problem Formulation. OPEN: "environment" has two meanings (thesis and code), see report
- [ ] 1.2 ADD: Table of fixed (environment, assignment rule, conflict resolution) vs varied (3 storage rules, 3 controllers, Token Passing as reference). Replaces the prose paragraph.  (from: sec:method:overview, paragraph 3)
  - drafted [x]  built [x]  reviewed by author [ ]  note: no table in the third draft (2026-12-07), the author did not want it. The opening says the aim and the route instead
- [ ] 1.3 FIX: Figure methodloop: remove "write the log", cut each box to a few words, explain the stages in one sentence after the figure.  (from: fig:methodloop)
  - drafted [x]  built [x]  reviewed by author [ ]  note: drafted. Figure source methodloop_new.tex, Images/methodloop_new.pdf
- [ ] 1.4 FIX: Implementation sentence "the parts run in the order of Figure methodloop" no longer holds once the log leaves the figure.  (from: sec:impl:steps (cross-reference))
  - drafted [x]  built [x]  reviewed by author [ ]  note: Implementation says stage 5 also writes the log (A197)
- [ ] 1.5 ADD: One sentence on where the parameter values come from. NEEDS AUTHOR wording (tuned by running Token Passing in the generated warehouses).  (from: new; check app:params, app:instances)
  - drafted [x]  built [x]  reviewed by author [ ]  note: moved to the Experiments setup, no value or appendix pointer stays in the Method (author, 2026-12-07)
- [ ] 1.6 CUT: Token Passing description down to a pointer to sec:impl:reference.  (from: sec:method:overview, paragraph 3)
  - drafted [x]  built [x]  reviewed by author [ ]  note: drafted
- [ ] 1.7 CUT: "Only the move-selection stage differs among the learned controllers." The caption says it.  (from: sec:method:overview, after figure)
  - drafted [x]  built [x]  reviewed by author [ ]  note: drafted

## 5.2 Setting and the three windows (dissolved 2026-12-07, A192. No section any more. The window and its figure are in the Problem Formulation, the informal game is in the chapter opening, how agents choose goes to 5.6)
Informal game and the window table. The formal game closes 5.6.

- [ ] 2.1 ADD: Short informal paragraph: agents, partial view, reward, one shared policy. No tuple.  (from: sec:method:game, first paragraph)
  - drafted [x]  built [x]  reviewed by author [ ]  note: done in the chapter opening, two sentences for all three controllers
- [ ] 2.2 MOVE: Definition of "window" and a table: decentralised = own field of view; section-based = zone plus strip; centralised = whole warehouse; who chooses at the same time vs one after another.  (from: sec:method:model, "What the learned controllers share")
  - drafted [x]  built [x]  reviewed by author [ ]  note: window defined in one sentence in the Problem Formulation (controllers subsection), no table, no section (A192)
- [ ] 2.3 ADD: Mention the priority order (drawn once per episode), because 5.4 uses it for ties.  (from: new; forward reference in sec:method:assignment)
  - drafted [x]  built [x]  reviewed by author [ ]  note: moved to the opening of 5.6 (TODO block in method_new.tex)
- [ ] 2.4 MOVE: Figure controllers-example here.  (from: sec:method:game)
  - drafted [x]  built [x]  reviewed by author [ ]  note: figure moved to the Problem Formulation, label controllers-example kept (A192)
- [ ] 2.5 CUT: Every later re-definition of the window (field of view section, figure captions). Replace with a pointer to 5.2.  (from: sec:method:reads and captions)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note: nothing to cut yet, the later re-definitions of the window are cut when 5.5 and 5.6 are drafted

## 5.3 Storage rules (A195: the three rules are named in the Problem Formulation and built here, the tea figure arrival_storage moved here from the Problem Formulation)
Placement and ranking for three hand-made rules.

- [ ] 3.1 ADD: Table of 3 rules x 2 jobs (place new stock, rank shelves for picks) at the top.  (from: new; sec:method:storage opening)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note: NOT drafted. The Problem Formulation already has Table rules (3 rules x places and ranks), so a table here repeats it. Author to decide
- [ ] 3.2 FIX: "Hand-made, not learned": keep only the reason (a learned rule would learn alongside the controllers). Drop the mention of results.  (from: sec:method:storage, paragraph 2)
  - drafted [x]  built [x]  reviewed by author [ ]  note: moved to the Discussion (sec:disc:design), the Method says nothing about learned rules (author, 2026-12-07)
- [ ] 3.3 FIX: Shelf score: keep the "idea before the symbols" sentence, cite Heskett and de Koster right after it, add one line on why the two trips are scored separately (a unit is put away once, picked many times).  (from: sec:method:storage, The shelf score)
  - drafted [x]  built [x]  reviewed by author [ ]  note: drafted. Added why only two rules have a score, trips named put-away and pick, symbols d^put and d^pick (A193), the table text more precise
- [ ] 3.4 ADD: Reason omega-hat is added only on the shelf-to-workstation leg: the rule can change where stock sits, not where docks or workstations are.  (from: eq:storagegreedy paragraph)
  - drafted [x]  built [x]  reviewed by author [ ]  note: drafted with the reason of the old text. The outline reason is not in the text or the code, author to decide
- [ ] 3.5 CHECK: Beta = 1 in every run and not tuned; pick-ranking weight is marked OPEN (A182). NEEDS AUTHOR before writing.  (from: sec:method:storage, A182 comments)
  - drafted [x]  built [x]  reviewed by author [ ]  note: D3 answered: beta = 1 to keep it easy, the pick weight is 1 in the code. Both are values, so they are not in the Method. The value of beta and its reason go to the Experiments (receiving box)
- [ ] 3.6 FIX: Heading "The three rules" -> "Placement and ranking in the three rules". Rewrite "Nearest counts both legs" in plain words.  (from: sec:method:storage, The three rules)
  - drafted [x]  built [x]  reviewed by author [ ]  note: drafted. The author asked for math, so the placement and ranking keys are equations (A194). "about three times" cut as a value
- [ ] 3.7 SHORTEN: "Choosing a shelf for a pick" to what is new: no dock leg, omega-hat with weight 1. Point to the pickup rule in Chapter 4.  (from: sec:method:storage, last subsection)
  - drafted [x]  built [x]  reviewed by author [ ]  note: folded into the three rules, no separate subsection
- [ ] 3.8 KEEP: Limit "placement and ranking change together" (it covers the ablation).  (from: sec:method:storage)
  - drafted [x]  built [x]  reviewed by author [ ]  note: moved to the Discussion (sec:disc:design), author 2026-12-07
- [ ] 3.9 VERIFY: How omega-hat is read and how ties are broken already live in sec:impl:storage. Nothing of it stays here.  (from: sec:impl:storage)
  - drafted [x]  built [x]  reviewed by author [ ]  note: verified, sec:impl:storage holds how the estimate is read and the ties

## 5.4 Task assignment
One fixed rule for all learned controllers.

- [ ] 4.1 KEEP: Opening, oldest-first to nearest free agent, eq:assignmentrule.  (from: sec:method:assignment)
  - drafted [x]  built [x]  reviewed by author [ ]  note: drafted
- [ ] 4.2 CUT: The tea example (points to an earlier table and a later section).  (from: sec:method:assignment, paragraph 2)
  - drafted [x]  built [x]  reviewed by author [ ]  note: cut. The author wrote "I talked about the description", still unclear which description, ask
- [ ] 4.3 ADD: One line: Token Passing picks the waiting task closest to a free agent by its own rule; see sec:impl:reference.  (from: new)
  - drafted [x]  built [x]  reviewed by author [ ]  note: cut from the Method entirely (A203), the reference planner lives in sec:impl:reference
- [ ] 4.4 ADD: Consequence of the shared queue: a growing queue delays put-aways, so replenishment slows.  (from: sec:method:assignment, queue paragraph)
  - drafted [x]  built [x]  reviewed by author [ ]  note: drafted as a consequence of the rule (one queue, oldest first, and slow put-aways delay stock in the Problem Formulation), the author approved
- [ ] 4.5 FIX: "Tasks released in the same timestep" -> "created in the same timestep".  (from: sec:method:assignment)
  - drafted [x]  built [x]  reviewed by author [ ]  note: not done on purpose, "released" is the Problem Formulation word (author, 2026-12-07)
- [ ] 4.6 MOVE: Hungarian-matching remark to the Discussion.  (from: sec:method:assignment, last sentence)
  - drafted [x]  built [x]  reviewed by author [ ]  note: moved to the Discussion, "The assignment rule is fixed"

## 5.5 The shared network
Inputs, message passing, move score. Shared by all controllers.

- [ ] 5.1 KEEP: Field of view with Figure observation. Make the caption self-contained, without tau_1 at t=12. Say once that a4 is outside the view.  (from: sec:method:reads, The field of view)
  - drafted [x]  built [x]  reviewed by author [ ]  note: part 2 written (A204), caption self-contained, a_4 said once, D5 sentence added
- [ ] 5.2 KEEP: Current target and the target of an agent with no task. Give one reason for the "in the way" rule.  (from: sec:method:reads, The current target)
  - drafted [x]  built [x]  reviewed by author [ ]  note: written (A204), then the in-the-way rule moved to the Problem Formulation, A task's life (A206). The Method keeps one line
- [ ] 5.3 KEEP: Crowding feature delta with its figure. It is computed on the field of view for all three controllers.  (from: sec:method:reads, How full the neighbourhood is)
  - drafted [x]  built [x]  reviewed by author [ ]  note: part 2 written (A204), crowding on the field of view for all three controllers, said in the closing sentence
- [ ] 5.4 SHORTEN: Vertex features to one line each. Point to 5.6 for the "earlier agent has chosen it" feature.  (from: sec:method:model, How the network reads what it sees)
  - drafted [x]  built [x]  reviewed by author [ ]  note: written (A205) as five facts in one paragraph, "earlier agent has chosen it" points to the controllers section
- [ ] 5.5 FIX: Relative distance: reason before the formula. Make the 48-step example match the figure.  (from: eq:relativeeta paragraph)
  - drafted [x]  built [x]  reviewed by author [ ]  note: written (A205), reason before the formula, the 48-step example matches the figure (checked)
- [ ] 5.6 MOVE: History of the 50 divisor ("the benchmark broke down beyond 50", "larger warehouse can push it past 1") to Experiments. Keep one sentence.  (from: scaled distance label paragraph)
  - drafted [x]  built [x]  reviewed by author [ ]  note: the Method keeps no value. The text waits word for word in the TODO block, the Experiments placement is not decided
- [ ] 5.7 FIX: Message passing: plain walkthrough first, equations after. Leave the third readout term generic (messages or pooled mean).  (from: sec:method:passing)
  - drafted [x]  built [x]  reviewed by author [ ]  note: written (A207, A208): the passing, the messages and the readout, with the third readout term generic
- [ ] 5.8 FIX: Move score: one walkthrough sentence; attribute the pointer mechanism (Vinyals) and the slot structure (Knippenberg).  (from: sec:method:scoring)
  - drafted [x]  built [x]  reviewed by author [ ]  note: written (A208), the pointer mechanism of Vinyals attributed, the slot structure of van Knippenberg attributed
- [ ] 5.9 FIX: Heading "Only moves that exist" -> "Which moves exist", plain words.  (from: sec:method:scoring)
  - drafted [x]  built [x]  reviewed by author [ ]  note: written (A208) without a heading, "Only moves that exist" is a paragraph of the score part
- [ ] 5.10 KEEP: "No memory" in three sentences.  (from: sec:method:scoring)
  - drafted [x]  built [x]  reviewed by author [ ]  note: written (A208), three sentences
- [ ] 5.11 CUT: "What is borrowed" to one sentence plus pointer to app:controllers:sources. Cite Knippenberg once.  (from: sec:method:scoring, last paragraph)
  - drafted [x]  built [x]  reviewed by author [ ]  note: written (A208), a few clauses and the pointer, Knippenberg cited once in its own sentence
- [ ] 5.12 FIX: Figure architecture: explain "the value" in the caption and check the agent-1 arrow.  (from: fig:architecture)
  - drafted [x]  built [x]  reviewed by author [ ]  note: fig:architecture is replaced by fig:network, fig:round and fig:heads (A204, A207, A208). The caption names the value estimate

## 5.6 The three controllers
Window, order of choosing, policies. Formal game at the end. Order: centralised, section-based, decentralised (DECISION D2).

- [ ] 6.1 ADD: One-line opening: a later agent sees earlier moves. State that decentralised agents choose at the same time and conflict resolution settles clashes.  (from: new; sec:method:controllers opening)
  - drafted [x]  built [x]  reviewed by author [ ]  note: written (A210), the opening names the group and says who chooses together
- [ ] 6.2 KEEP: State s_t, the priority order and the a2, a1, a3 example.  (from: sec:method:controllers, Choosing one agent after another)
  - drafted [x]  built [x]  reviewed by author [ ]  note: written (A210), s_t, the priority order and the a_2 a_1 a_3 example
- [ ] 6.3 FIX: Claim mask: add why it exists; rewrite the swap and conflict-resolution fragment as a full sentence.  (from: sec:method:controllers, The claim mask)
  - drafted [x]  built [x]  reviewed by author [ ]  note: written (A210), the reason added, the swap and conflict-resolution fragment is a full sentence
- [ ] 6.4 FIX: Pooled readout: purpose first (L rounds cannot see far), then the formula.  (from: sec:method:controllers, What a wider window adds)
  - drafted [x]  built [x]  reviewed by author [ ]  note: written (A210), purpose first, inside "The centralised controller"
- [ ] 6.5 FIX: Centralised policy: put "what sets it apart" before the equation.  (from: sec:method:controllers, The centralised controller)
  - drafted [x]  built [x]  reviewed by author [ ]  note: written (A210), what sets it apart before the equation
- [ ] 6.6 KEEP: Section-based partition, policy and Figure claimmask. Define "zone border" in one sentence. Shorten halo to definition plus reason.  (from: sec:method:controllers, The section-based controller)
  - drafted [x]  built [x]  reviewed by author [ ]  note: written (A210), the halo is a definition plus its reason, no value
- [ ] 6.7 KEEP: Decentralised policy, communication graph (rename "Who it hears"), messages in three sentences.  (from: sec:method:reads, Who it hears; The decentralised policy)
  - drafted [x]  built [x]  reviewed by author [ ]  note: written (A210), the decentralised policy, the communication graph and the messages are in the network section (A208)
- [ ] 6.8 MOVE: Formal game (tuple, transition, eq:obsfunction) to the end of this section.  (from: sec:method:game)
  - drafted [x]  built [x]  reviewed by author [ ]  note: moved to the start of section 7, Learning (A205, A212), not the end of the controllers
- [ ] 6.9 MOVE: "Three zones, not tuned" to Experiments.  (from: sec:method:controllers)
  - drafted [x]  built [x]  reviewed by author [ ]  note: MOVED, word for word in the TODO block of 4.Method_new.tex, the Experiments placement is not decided
- [ ] 6.10 CUT: "A zone is not a category of SKUs".  (from: sec:method:controllers)
  - drafted [x]  built [x]  reviewed by author [ ]  note: CUT (A210)

## 5.7 Reward, credit, training
What is learned and from whose reward.

- [ ] 7.1 KEEP: Reward in words and Table rewardterms.  (from: sec:method:rl, The reward terms)
  - drafted [x]  built [x]  reviewed by author [ ]  note: written (A211), the terms in words, the table of values moves to the Experiments (TODO block)
- [ ] 7.2 SHORTEN: Progress potential. Move restart and shaping-guarantee paragraphs to app:reward:method. Define the indicator 1[.].  (from: sec:method:rl, Progress through a task)
  - drafted [x]  built [x]  reviewed by author [ ]  note: written (A211) with the potential and its boundary, the indicator defined. The shaping-guarantee limit goes to the Discussion, not to the appendix (author, 2026-12-07)
- [ ] 7.3 FIX: Order: moving, then standing still, then being overridden.  (from: sec:method:rl)
  - drafted [x]  built [x]  reviewed by author [ ]  note: written (A211), moving, then standing still, then being overridden
- [ ] 7.4 MOVE: 12-step example and step arithmetic to the appendix. Keep one sentence.  (from: sec:method:rl, Moving, and what one step is worth)
  - drafted [x]  built [x]  reviewed by author [ ]  note: the arithmetic and the 12-step example wait for the Experiments, with the table (not the appendix, author 2026-12-07)
- [ ] 7.5 SHORTEN: Crowding term to a pointer to delta.  (from: sec:method:rl, Crowding)
  - drafted [x]  built [x]  reviewed by author [ ]  note: written (A211), three sentences and a pointer to eq:congestion
- [ ] 7.6 KEEP: Objective. Say R_i(t) is the reward of one step.  (from: sec:method:training, The training objective)
  - drafted [x]  built [x]  reviewed by author [ ]  note: written (A212), R_i(t) is said to be the reward of one step
- [ ] 7.7 MOVE: "Pays in time instead" and the episode-truncation paragraph to Implementation.  (from: sec:method:training)
  - drafted [x]  built [x]  reviewed by author [ ]  note: moved word for word to the Implementation, Training (A212)
- [ ] 7.8 KEEP: Credit: mean not sum, equation.  (from: sec:method:training, Credit)
  - drafted [x]  built [x]  reviewed by author [ ]  note: written (A212), credit as a mean, eq:credit
- [ ] 7.9 FIX: Value estimate: one plain sentence on what it is and why, next to the objective.  (from: sec:method:training, The value estimate)
  - drafted [x]  built [x]  reviewed by author [ ]  note: written (A212), one plain sentence, the critic of PPO and what it estimates
- [ ] 7.10 KEEP: One policy per storage rule.  (from: sec:method:training)
  - drafted [x]  built [x]  reviewed by author [ ]  note: written (A212)
- [ ] 7.11 FIX: "Backing out": plain walkthrough of the workstation lock first.  (from: sec:reward)
  - drafted [x]  built [x]  reviewed by author [ ]  note: written (A212), a short walkthrough of the lock that points back to the Problem Formulation, which holds it in full

## Receiving checkboxes (moved items must land somewhere)
- [x] Controllers section opening (5.6): how the agents choose and the priority order, from the dropped first section (A210)
- [x] Experiments: the value of beta (1) and its reason (to keep it easy, a step stood still counts as a step of travel), from L019 and L026
- [x] Discussion: "The storage rules are made by hand" (from L010) and "Placement and ranking change together" (from L024), done 2026-12-07
- [x] Experiments setup: pointer to Appendices B and D (from L004), done 2026-12-07
- [x] Implementation: episode truncation and the run-time sentence (A212). The log description was done in A197
- [ ] Experiments: history of the 50 divisor, zone count
- [x] Appendix: reward arithmetic, shaping guarantee, halo detail (L = 2). Changed 2026-12-07: the arithmetic goes with the table of values in the Experiments, the limit of the shaping guarantee to the Discussion, the halo reason stays in the Method (A211, A213)
- [x] Discussion: Hungarian matching

## Final check (last session of the chapter)
- [ ] Every ledger row has a decision (157 of 158, L066 the Pham reason for crowding is parked for the author)
- [x] Every old \label appears in the ledger as kept, moved or cut (checked 2026-12-07, A212)
- [x] No unresolved \ref and no missing \cite (main build, 2026-12-07)
- [x] No term defined twice; Terminology table updated (capacity, size, unit, window, observation), rows added in A200 to A212
- [x] Implementation sentence about the loop figure fixed (1.4, A197)
- [x] Thesis builds without errors (90 pages, 2026-12-07)

## Restructure of 2026-12-08 (GAPS [A218], [A221])
Rows of the old *The network*, *What an agent reads* and *The controllers* now sit in *The controllers* as subsections (the policy, what an agent sees, the network, how agents choose, the three controllers). The labels are kept or listed in [A218]. The content of Appendix C moved into the Method and the Experiments (list in [A221]). The row count stays 158. The location column of the single rows was not rewritten, use this note and `MOVE_LIST_2026-12-08.md`.
