# CHECKLIST_method.md

Old file: `method_old.tex` (read-only, never edit). New file: `method_new.tex`. Ledger: `LEDGER_method.md`.

## Rules for the agent
- One section per session. Draft, update this file and the ledger, build, report, STOP. Continue only when the author writes "next".
- Tick `drafted` and `built` yourself. Only the author ticks `reviewed`.
- Every ledger row needs a decision (KEPT, MOVED, CUT) before the chapter counts as done.
- Anything marked NEEDS AUTHOR stays a TODO in the text until the author answers.
- Tags: ADD new text, FIX change existing text, SHORTEN, MOVE to another place, CUT delete, KEEP unchanged apart from term fixes, CHECK or VERIFY look it up.

## Author decisions (fill in before starting)
- [ ] D1 Game: informal in 5.2, formal at the end of 5.6. Answer:
- [ ] D2 Controller order in 5.6 (centralised, section-based, decentralised, as in Chapter 4, or decentralised first). Answer:
- [ ] D3 Beta and the pick-ranking weight (marked OPEN in the source). Answer:
- [ ] D4 Reward table stays in the Method or moves to app:params. Answer:
- [ ] D5 Section-based field of view: one sentence in the main text, or stay in the appendix. Answer:
- [ ] D6 Network diagram in the main text, or keep in Implementation. Answer:


## 5.1 Overview
Says what is fixed, what varies, and how one step runs.

- [ ] 1.1 ADD: One sentence defining "environment": the warehouse and its fixed rules (map, task creation, stock updates, conflict resolution).  (from: new; reader is never told what it is)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 1.2 ADD: Table of fixed (environment, assignment rule, conflict resolution) vs varied (3 storage rules, 3 controllers, Token Passing as reference). Replaces the prose paragraph.  (from: sec:method:overview, paragraph 3)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 1.3 FIX: Figure methodloop: remove "write the log", cut each box to a few words, explain the stages in one sentence after the figure.  (from: fig:methodloop)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 1.4 FIX: Implementation sentence "the parts run in the order of Figure methodloop" no longer holds once the log leaves the figure.  (from: sec:impl:steps (cross-reference))
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 1.5 ADD: One sentence on where the parameter values come from. NEEDS AUTHOR wording (tuned by running Token Passing in the generated warehouses).  (from: new; check app:params, app:instances)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 1.6 CUT: Token Passing description down to a pointer to sec:impl:reference.  (from: sec:method:overview, paragraph 3)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 1.7 CUT: "Only the move-selection stage differs among the learned controllers." The caption says it.  (from: sec:method:overview, after figure)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:

## 5.2 Setting and the three windows
Informal game and the window table. The formal game closes 5.6.

- [ ] 2.1 ADD: Short informal paragraph: agents, partial view, reward, one shared policy. No tuple.  (from: sec:method:game, first paragraph)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 2.2 MOVE: Definition of "window" and a table: decentralised = own field of view; section-based = zone plus strip; centralised = whole warehouse; who chooses at the same time vs one after another.  (from: sec:method:model, "What the learned controllers share")
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 2.3 ADD: Mention the priority order (drawn once per episode), because 5.4 uses it for ties.  (from: new; forward reference in sec:method:assignment)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 2.4 MOVE: Figure controllers-example here.  (from: sec:method:game)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 2.5 CUT: Every later re-definition of the window (field of view section, figure captions). Replace with a pointer to 5.2.  (from: sec:method:reads and captions)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:

## 5.3 Storage rules
Placement and ranking for three hand-made rules.

- [ ] 3.1 ADD: Table of 3 rules x 2 jobs (place new stock, rank shelves for picks) at the top.  (from: new; sec:method:storage opening)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 3.2 FIX: "Hand-made, not learned": keep only the reason (a learned rule would learn alongside the controllers). Drop the mention of results.  (from: sec:method:storage, paragraph 2)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 3.3 FIX: Shelf score: keep the "idea before the symbols" sentence, cite Heskett and de Koster right after it, add one line on why the two trips are scored separately (a unit is put away once, picked many times).  (from: sec:method:storage, The shelf score)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 3.4 ADD: Reason omega-hat is added only on the shelf-to-workstation leg: the rule can change where stock sits, not where docks or workstations are.  (from: eq:storagegreedy paragraph)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 3.5 CHECK: Beta = 1 in every run and not tuned; pick-ranking weight is marked OPEN (A182). NEEDS AUTHOR before writing.  (from: sec:method:storage, A182 comments)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 3.6 FIX: Heading "The three rules" -> "Placement and ranking in the three rules". Rewrite "Nearest counts both legs" in plain words.  (from: sec:method:storage, The three rules)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 3.7 SHORTEN: "Choosing a shelf for a pick" to what is new: no dock leg, omega-hat with weight 1. Point to the pickup rule in Chapter 4.  (from: sec:method:storage, last subsection)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 3.8 KEEP: Limit "placement and ranking change together" (it covers the ablation).  (from: sec:method:storage)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 3.9 VERIFY: How omega-hat is read and how ties are broken already live in sec:impl:storage. Nothing of it stays here.  (from: sec:impl:storage)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:

## 5.4 Task assignment
One fixed rule for all learned controllers.

- [ ] 4.1 KEEP: Opening, oldest-first to nearest free agent, eq:assignmentrule.  (from: sec:method:assignment)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 4.2 CUT: The tea example (points to an earlier table and a later section).  (from: sec:method:assignment, paragraph 2)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 4.3 ADD: One line: Token Passing picks the waiting task closest to a free agent by its own rule; see sec:impl:reference.  (from: new)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 4.4 ADD: Consequence of the shared queue: a growing queue delays put-aways, so replenishment slows.  (from: sec:method:assignment, queue paragraph)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 4.5 FIX: "Tasks released in the same timestep" -> "created in the same timestep".  (from: sec:method:assignment)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 4.6 MOVE: Hungarian-matching remark to the Discussion.  (from: sec:method:assignment, last sentence)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:

## 5.5 The shared network
Inputs, message passing, move score. Shared by all controllers.

- [ ] 5.1 KEEP: Field of view with Figure observation. Make the caption self-contained, without tau_1 at t=12. Say once that a4 is outside the view.  (from: sec:method:reads, The field of view)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 5.2 KEEP: Current target and the target of an agent with no task. Give one reason for the "in the way" rule.  (from: sec:method:reads, The current target)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 5.3 KEEP: Crowding feature delta with its figure. It is computed on the field of view for all three controllers.  (from: sec:method:reads, How full the neighbourhood is)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 5.4 SHORTEN: Vertex features to one line each. Point to 5.6 for the "earlier agent has chosen it" feature.  (from: sec:method:model, How the network reads what it sees)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 5.5 FIX: Relative distance: reason before the formula. Make the 48-step example match the figure.  (from: eq:relativeeta paragraph)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 5.6 MOVE: History of the 50 divisor ("the benchmark broke down beyond 50", "larger warehouse can push it past 1") to Experiments. Keep one sentence.  (from: scaled distance label paragraph)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 5.7 FIX: Message passing: plain walkthrough first, equations after. Leave the third readout term generic (messages or pooled mean).  (from: sec:method:passing)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 5.8 FIX: Move score: one walkthrough sentence; attribute the pointer mechanism (Vinyals) and the slot structure (Knippenberg).  (from: sec:method:scoring)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 5.9 FIX: Heading "Only moves that exist" -> "Which moves exist", plain words.  (from: sec:method:scoring)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 5.10 KEEP: "No memory" in three sentences.  (from: sec:method:scoring)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 5.11 CUT: "What is borrowed" to one sentence plus pointer to app:controllers:sources. Cite Knippenberg once.  (from: sec:method:scoring, last paragraph)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 5.12 FIX: Figure architecture: explain "the value" in the caption and check the agent-1 arrow.  (from: fig:architecture)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:

## 5.6 The three controllers
Window, order of choosing, policies. Formal game at the end. Order: centralised, section-based, decentralised (DECISION D2).

- [ ] 6.1 ADD: One-line opening: a later agent sees earlier moves. State that decentralised agents choose at the same time and conflict resolution settles clashes.  (from: new; sec:method:controllers opening)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 6.2 KEEP: State s_t, the priority order and the a2, a1, a3 example.  (from: sec:method:controllers, Choosing one agent after another)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 6.3 FIX: Claim mask: add why it exists; rewrite the swap and conflict-resolution fragment as a full sentence.  (from: sec:method:controllers, The claim mask)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 6.4 FIX: Pooled readout: purpose first (L rounds cannot see far), then the formula.  (from: sec:method:controllers, What a wider window adds)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 6.5 FIX: Centralised policy: put "what sets it apart" before the equation.  (from: sec:method:controllers, The centralised controller)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 6.6 KEEP: Section-based partition, policy and Figure claimmask. Define "zone border" in one sentence. Shorten halo to definition plus reason.  (from: sec:method:controllers, The section-based controller)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 6.7 KEEP: Decentralised policy, communication graph (rename "Who it hears"), messages in three sentences.  (from: sec:method:reads, Who it hears; The decentralised policy)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 6.8 MOVE: Formal game (tuple, transition, eq:obsfunction) to the end of this section.  (from: sec:method:game)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 6.9 MOVE: "Three zones, not tuned" to Experiments.  (from: sec:method:controllers)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 6.10 CUT: "A zone is not a category of SKUs".  (from: sec:method:controllers)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:

## 5.7 Reward, credit, training
What is learned and from whose reward.

- [ ] 7.1 KEEP: Reward in words and Table rewardterms.  (from: sec:method:rl, The reward terms)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 7.2 SHORTEN: Progress potential. Move restart and shaping-guarantee paragraphs to app:reward:method. Define the indicator 1[.].  (from: sec:method:rl, Progress through a task)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 7.3 FIX: Order: moving, then standing still, then being overridden.  (from: sec:method:rl)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 7.4 MOVE: 12-step example and step arithmetic to the appendix. Keep one sentence.  (from: sec:method:rl, Moving, and what one step is worth)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 7.5 SHORTEN: Crowding term to a pointer to delta.  (from: sec:method:rl, Crowding)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 7.6 KEEP: Objective. Say R_i(t) is the reward of one step.  (from: sec:method:training, The training objective)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 7.7 MOVE: "Pays in time instead" and the episode-truncation paragraph to Implementation.  (from: sec:method:training)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 7.8 KEEP: Credit: mean not sum, equation.  (from: sec:method:training, Credit)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 7.9 FIX: Value estimate: one plain sentence on what it is and why, next to the objective.  (from: sec:method:training, The value estimate)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 7.10 KEEP: One policy per storage rule.  (from: sec:method:training)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:
- [ ] 7.11 FIX: "Backing out": plain walkthrough of the workstation lock first.  (from: sec:reward)
  - drafted [ ]  built [ ]  reviewed by author [ ]  note:

## Receiving checkboxes (moved items must land somewhere)
- [ ] Implementation: log description, run-time cost, episode truncation (with TODO naming the old location)
- [ ] Experiments: history of the 50 divisor, zone count
- [ ] Appendix: reward arithmetic, shaping guarantee, halo detail (L = 2)
- [ ] Discussion: Hungarian matching

## Final check (last session of the chapter)
- [ ] Every ledger row has a decision
- [ ] Every old \label appears in the ledger as kept, moved or cut
- [ ] No unresolved \ref and no missing \cite
- [ ] No term defined twice; Terminology table updated (capacity, size, unit, window, observation)
- [ ] Implementation sentence about the loop figure fixed (1.4)
- [ ] Thesis builds without errors
