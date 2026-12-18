# 02_repetition, partial report 2, 2026-12-16
Scope read in this part (chunk 2): `3.Background.tex` in full (355 lines), `5.RelatedWork.tex` in full (as the third telling), `3.ProblemFormulation.tex` lines 1 to 700 (the chunk asked for 1 to 535 and 575 to 655, lines 536 to 574 and 655 to 700 were read again for the cross-check), `4.Method.tex` only the passages that restate the Background or the Problem Formulation (lines 20 to 60, 100 to 134, 248 to 345, 378 to 384, 444 to 458, 506 to 552, 614 to 712, 748 to 792, 850 to 853, 884 to 894, 916 to 934, 1026 to 1034, 1056 to 1064), `4.Implementation.tex` lines 20 to 125 (conflict resolution, Token Passing), `2.Introduction.tex` lines 20 to 60 and 100 to 125.
Method: `python3 -I` near-duplicate script (comments, maths, citations and commands stripped, sentences of 7 words or more, word 4-grams, overlap 0.3 or more, pairs within 6 lines of each other dropped). Run on `3.Background`, `4.Method`, `3.ProblemFormulation`, `5.RelatedWork` (1142 sentences, 73 pairs, all read) and again with `3.Background` against `2.Introduction`, `4.Implementation`, `5.ExperimentalSetup`, `5.Discussion`, `1.Abstract`, `5.Results` (6 pairs involving the Background, all read). Then reading each place, and `GAPS.md` A249 to A252, A258 and A259 so that decided things are not reported again. No build, nothing edited.
Counts in this part: blocker 0, major 1, minor 9, nit 3 (F28 to F40). Together with partial 1 (F01 to F27): blocker 0, major 10, minor 21, nit 9.

## Clusters found in this part, with their number of places
These are for the final table (update it there). The first one is larger than any cluster in partial 1.

| Cluster | Places | Finding |
|---|---|---|
| What the thesis takes from each earlier system (PRIMAL, van Knippenberg, Pham and Bera, Krnjaic) | 17 | F28 |
| The three decisions and the two layers, retold from the Introduction to the Method | 8 | F35 |
| The window of each controller | 7 | F34 |
| Task assignment is one fixed rule, the same in every run | 6 | F32 |
| The priority order, drawn once per run | 5 | F33 |
| Every move costs one | 4 | F39 |
| The reason for the crowd density | 3 | F29 |

## Settled by the author, not reported again (read in GAPS.md for this part)
- A249 and A251: the Background tells each earlier system once, with "one sentence at controller level on what the thesis uses". The one sentence per system in the Background is by design. What F28 reports is the second and third sentence, and the credits that the Method and Related Work add.
- A249, A251 open (a), A253 open (d): "the Method sections still carry their own credits of the papers, they can be lightened by pointing to the Background". The author has asked for this and it is not done. F28 gives the cuts.
- A250: the Problem Formulation restates the three terms of the classic storage problem in three sentences, pointing to the Background. Kept.
- A252: conflict resolution in the Problem Formulation is one paragraph of outcome (followers, one waits, priority order, the cycle that all wait), the steps are in the Implementation. The cycle sentence in both (PF :150 and Implementation :68) is that split and is not reported.
- A252: the layers are named in the opening and again at the start of Who decides. F35 asks whether both are needed, so it is an author decision and not a cut.
- A258 and A259: the Method credit for van Knippenberg and PRIMAL (line 325) is "the only full credit in the chapter". F28 treats it as the home.
- A262: the Token Passing copy in the Implementation is cut, the Background has the only statement of why the version without task swaps is not used.

---

### F28 What the thesis takes from each earlier system is told in the Background, the Method and Related Work
- Severity: major
- Where: PRIMAL: 3.Background.tex:234-236; 4.Method.tex:1031-1032; 5.RelatedWork.tex:105-107. van Knippenberg et al.: 3.Background.tex:312-313; 4.Method.tex:325-327 and :920; 3.ProblemFormulation.tex:70-71 and :77-78; 5.RelatedWork.tex:99-111. Pham and Bera: 3.Background.tex:319-321 and :345-349; 4.Method.tex:382, :546, :788 and :1060-1062; 5.RelatedWork.tex:131-135. Krnjaic et al.: 3.Background.tex:241-243; 5.RelatedWork.tex:85-88.
- Quote: "The learned controllers of the thesis read a crowd density as an input, without the threshold of Pham and Bera." (3.Background.tex:348-349). "It adapts the crowd density of \citet{pham...}, without its threshold." (4.Method.tex:382).
- Problem: For each system the Background says what the thesis takes (one sentence, by A251), and then the Method says it again, in the same words or nearly. The crowd density is "without the threshold" in the Background (:348) and in the Method (:382). The message "is the sender's own embedding, as in Pham and Bera" is in the Background (:319-320), the Method (:788) and Related Work (:135). The joint reward of PRIMAL is in the Background (:236) and the Method (:1031). In all, 17 places say what the thesis takes from four systems.
- Why it matters: The author has asked for the Method to be lightened by pointing to the Background (A249, A251 open (a), A253 open (d)) and it is still open. The reader meets each credit two or three times in three chapters, and the Method's credits are the ones that read like Related Work.
- Fix: Homes are the Background (the system and the one sentence of what the thesis takes), the Method at 325-327 (the only full credit, A258) and Related Work (the differences). Cut in the Method: line 382 "It adapts the crowd density of Pham and Bera, without its threshold." to "(Section bg:congestion)"; line 546 the sentence "Pham and Bera give this reason for their crowd-density feature." (see F29); line 788 ", as in the crowd-aware planner of Pham and Bera" to a pointer to Section bg:gcn, Messages between agents; line 920 keep (the step costs are taken as published, it is the only place); line 1031 "This is the joint reward of PRIMAL, which lets an agent gain from helping the others (Section bg:marl)." keep only "(Section bg:marl, A decentralised policy)" after "mean reward of a group of agents". In the Background cut the second sentence of each credit where a later chapter says it: :319-321 from "The decentralised controller sends messages in the same way" on (also F09), and keep :312-313 and :348-349 as the one sentence per system. In Problem Formulation cut :70-71 "Edges with their own costs, as in the work of van Knippenberg et al. in the Background, are not needed." (see F39).
- Kind: apply
- Status: applied (A273)

### F29 The reason for the crowd density is given three times
- Severity: minor
- Where: 3.Background.tex:343-344; 4.Method.tex:381-382 and :545-546
- Quote: "so that it can avoid a crowded area before it is stuck in one" (Background :343-344). "The agent reads it as an input, so that it can avoid a crowded area before it is stuck in one." (Method :381). "With it the network can route around a crowd before an agent gets stuck in it." (Method :545-546)
- Problem: The reason for the crowding input is in the Background (the idea), in the Method where the crowding is defined and again in the Method where the agent vector is built, two sections later, with the credit "Pham and Bera give this reason".
- Why it matters: Two Method sentences 160 lines apart say what one sentence says.
- Fix: Home is Method :381 (design reason). In :545-546 cut "With it the network can route around a crowd before an agent gets stuck in it. Pham and Bera give this reason for their crowd-density feature." and keep "The crowding is one number for the agent and belongs to no vertex, so it joins here and is not a vertex feature."
- Kind: apply
- Status: applied (A273)

### F30 The receptive field is defined in the Background and again in the Method
- Severity: minor
- Where: 3.Background.tex:282-286 against 4.Method.tex:452 (and :655)
- Quote: "This distance is the receptive field of the network." (word for word in both, overlap 1.00)
- Problem: The Background says "After L layers a vertex holds something about every vertex up to L steps away. This distance is the receptive field of the network. It is set by the number of layers and not by the size of the graph". The Method opens Update from neighbours with "after L layers a vertex has heard from vertices up to L edges away. This distance is the receptive field of the network. It depends only on L." A249 moved the example to the Background and says the Method "keeps what is its own and points back". The definition stayed in both.
- Why it matters: A definition told twice in two chapters, with "steps" in one and "edges" in the other.
- Fix: In the Method keep what is new, the contrast with the window. Old: "Each layer lets information travel one edge, so after $L$ layers a vertex has heard from vertices up to $L$ edges away. This distance is the receptive field of the network. It depends only on $L$. The controller decides something different, the window." New: "The receptive field of the network (Section bg:gcn) is $L$ edges. The controller decides something different, the window."
- Kind: apply
- Status: applied (A273)

### F31 Related Work copies three sentences from the Background and the Method
- Severity: minor
- Where: 5.RelatedWork.tex:105-107, :111 and :135 against 3.Background.tex:234-236, 4.Method.tex:513 and 4.Method.tex:1060
- Quote: "The mask follows PRIMAL, which samples only valid moves in training because that trained more stably than a penalty." (RelatedWork :105-107, the Background :234-235 says "In training it samples only valid moves, because that trained more stably than a penalty for an invalid one"). "so a neighbour can be weighed by its features, for example by whether an agent stands on it" (RelatedWork :111 and Method :513, overlap 0.80)
- Problem: Related Work should hold the comparisons. Three of its sentences are a second copy of a sentence that stands in the Background or the Method. A246 says the Method sentence was moved to Related Work, but it is still in the Method (:513) as well.
- Why it matters: A reader of the Method and then of Related Work reads the same sentence about learned neighbour weights twice, 10 pages apart.
- Fix: Keep :513 in the Method (it is the reason for the learned message function). In Related Work :111 write "In the thesis NBR and UPD are learned instead (Section method:model)." Keep :105-107 but cut "which samples only valid moves in training because that trained more stably than a penalty" because the Background says it, so "The mask follows PRIMAL (Section bg:marl)." For :135 see F09.
- Kind: apply
- Status: applied (A273)

### F32 Task assignment is one fixed rule, the same in every run, told six times
- Severity: minor
- Where: 3.ProblemFormulation.tex:513-514, :529 and :618-621; 4.Method.tex:256-258; 5.Discussion.tex:41-42 and :248-250 (the last two are F22)
- Quote: "Task assignment gives each waiting task to a free agent, by one fixed rule, the same in every run. It is not compared." (PF :513-514). "One fixed rule gives each task to an agent, the same in every run, so that differences between results come from storage and move selection." (Method :256-258)
- Problem: The Problem Formulation says it in the sentence on the deciders, in the table ("Fixed, the same in every run") and in the controllers subsection ("Which agent takes which task is not its decision"), and the Method opens its section with it and gives the reason. The Discussion says it twice more.
- Why it matters: Said three times inside the Problem Formulation within 100 lines, where the chapter should define and point.
- Fix: Home for the rule and the reason is Method :256-258. In the Problem Formulation keep :513-514 in the shorter form "Task assignment gives each waiting task to a free agent by one fixed rule (Chapter method, Task assignment)." and cut "It is not compared." In the table :529 cut ", the same in every run" to "Fixed." In :618-621 cut "Which agent takes which task is not its decision." because the next sentence says what task assignment does. For the Discussion see F22.
- Kind: apply
- Status: applied (A273)

### F33 The priority order is told five times, and the Method's tie rule has lost the link to it
- Severity: minor
- Where: 3.ProblemFormulation.tex:147-149; 4.Method.tex:274-275 and :622; 4.Implementation.tex:28-29 and :53
- Quote: "The agents are ranked once per run, at random so that no agent is always favoured" (PF :147-149). "a fixed ranking of the agents decides. It is drawn at random once at the start of each run, so that no agent is always favoured and a run can be repeated exactly." (Method :274-275)
- Problem: The ranking that settles two agents asking for one vertex (conflict resolution), the order in which the centralised agents choose (:622, "the random ranking of the Problem Formulation") and the tie rule of task assignment (:274) are one ranking in the code (`multi_agent_env.py:1043` passes `self._priority` to `assign_tasks`, `:632` to `resolve_conflicts`). The text defines it in the Problem Formulation with its reason, tells it again with the same reason in the Method (:274-275) for the assignment tie, and A258 cut the clause that named it "the priority order" there, so a reader cannot tell it is the same ranking. The Implementation says the draw is "once per run from the episode seed" (:28-29) and the example of two agents asking for one vertex (:53), which the Problem Formulation says in :147-150.
- Why it matters: Same reason twice, and the one place where the link matters (the assignment tie) does not make it.
- Fix: Home is PF :147-150. Method :274-275 old: "Between two free agents at the same distance, a fixed ranking of the agents decides. It is drawn at random once at the start of each run, so that no agent is always favoured and a run can be repeated exactly." New: "Between two free agents at the same distance, the agent first in the priority order (Problem Formulation, Conflict resolution) gets the task." Keep Implementation :28-29 (the seed is new there). Implementation :53 keep (it is the example for the algorithm).
- Kind: apply
- Status: applied (A273)

### F34 The window of each controller is told in the Problem Formulation and again in the Method
- Severity: minor
- Where: 3.ProblemFormulation.tex:625-650; 4.Method.tex:314, :343, :452-457 and :755-757
- Quote: "The three windows fit inside each other. The centralised controller sees everything the section-based one sees, and that one sees everything a decentralised agent sees." (PF :646-648). "The smallest window is the field of view, and the other windows are larger and contain it." (Method :343)
- Problem: The Problem Formulation defines the three windows in the list (:630-643), says again that they fit inside each other (:646-648) and then retells the figure in words ("the window shrinks from the whole graph in (a), to one zone and the strip past its edge in (b), to the vertices around one agent in (c)", :648-650). The Method lists the three cases again at :314 ("the whole graph, one zone with a strip past its edge, or the field of view around the agent (the three cases of the Figure)") and says again that the windows contain each other (:343). The decentralised subsection opens with the Problem Formulation's sentence ("decides for one agent, from what that agent sees around it", :755, overlap 1.00 with PF :640).
- Why it matters: The author's rule is to point to a figure and not restate it, and the three cases are given three times in 30 lines of the Method and PF.
- Fix: Home is PF :630-644 and the figure. Cut PF :648-650 ("In Figure controllers-example the window shrinks ...") to "Figure controllers-example shows the three windows on one small graph." In the Method cut :314 after "the part of the warehouse the controller lets the agent read" to "(Problem Formulation, The controllers)". Cut the last clause of :343 ("and the other windows are larger and contain it"). Open :755 with "The decentralised controller" and drop "decides for one agent, from what that agent sees around it,".
- Kind: apply
- Status: applied (A273), the window sentence stays and "The policy is memoryless" is cut, as the author asked

### F35 The three decisions and the two layers are retold from the Introduction down to the Method
- Severity: minor
- Where: 2.Introduction.tex:20-27 and :52-57; 3.ProblemFormulation.tex:9-32, :511-517 and :519-534; 4.Method.tex:20-23 and :33-39
- Quote: "The chapter opening named three decisions, and each has its own decider." (PF :511). "It names three decisions, where the stock goes, which agent takes a task and how the agents move, and says what each may see and how a run is measured. It does not say how they are made." (Method :20-23)
- Problem: The Introduction names the transport layer and the storage layer. The Problem Formulation opens with the three decisions (:13-17), the two layers (:19-23), the slow storage clock and "what is decided and what is measured" (:25-32), and then starts Who decides with the same three decisions and the same two layers (:511-516), followed by a table of them. The Method then retells the Problem Formulation's opening (:20-23) and its own route (:33-39). The measure "the time a customer order takes, from its release until it leaves at a dock" is in :30-32 and in :683-685, and in the Method at :852-853.
- Why it matters: The author asked that the Problem Formulation opening must not retell the Introduction. A252 chose to name the layers in the opening and the mapping to the deciders at Who decides, so the Introduction-to-PF part is by decision. The rest is not.
- Fix: Keep the Introduction, PF :13-23 and PF :511-534 (A252). Cut PF :28-32 ("The storage rule and the controller are what is decided. What is measured is the time a customer order takes, from its release until it leaves at a dock.") because the last section of the chapter says it. Cut the first sentence of :511 ("The chapter opening named three decisions, and each has its own decider.", it is about the text) to "Each decision has its own decider." Cut Method :20-23 to "The Problem Formulation names three decisions. This chapter designs them." Option: cut the table :519-534 instead, because the paragraph above it names the same three deciders. My advice is to keep the table, it is the one place that says what each decider sees.
- Kind: author decision
- Status: applied in part (A273), the three Problem Formulation cuts are made, the Method opening stays, as the author asked

### F36 Two definitions of the Problem Formulation are restated in the Method
- Severity: nit
- Where: 3.ProblemFormulation.tex:500-505 against 4.Method.tex:920 and :933; 3.ProblemFormulation.tex:566-568 against 4.Method.tex:117-118
- Quote: "A task stands still when its agent waits by choice or when its move was refused." (PF :500). "The standing-still indicator $\omega_i(t)$ is 1 when it serves a task and stands still, whether it chose to wait or was overridden." (Method :933)
- Problem: The standing-still indicator is defined in the Problem Formulation (A198 moved it there). The Method says what it counts at :920 ("the same standing still that the standing-still indicator of the Problem Formulation counts for the task") and again at :933. The pick frequency is defined in words at PF :566-567 and the Method repeats the words ("the number of order lines of k per step over the same period, as in the Problem Formulation") before the equation. For the pick frequency this is by A196 (the formula moved to the Method). F19 is the same case for the standing-still estimate.
- Why it matters: Small. Both Method sentences carry a pointer.
- Fix: Method :933 cut "whether it chose to wait or was overridden" (the Problem Formulation says it) and keep ". The standing-still indicator $\omega_i(t)$ is 1 when $a_i$ serves a task and stands still." Method :117 keep. 
- Kind: apply
- Status: applied (A273)

### F37 Prioritised planning is told in the Background and twice in the Method
- Severity: nit
- Where: 3.Background.tex:129-134 against 4.Method.tex:624-625 and :631-633
- Quote: "An agent late in the order can therefore find its way blocked by the bookings before it." (Background :133-134). "an agent late in the order only gets what the earlier agents left. This is prioritised planning one timestep ahead" (Method :624)
- Problem: The Background tells prioritised planning to prepare the Method's comparison. The Method then says the analogy twice in one section, first as "prioritised planning one timestep ahead" (:624-625) and again as "the reservation table of prioritised planning, kept for one timestep" (:631-632), and repeats the idea of the late agent.
- Why it matters: The Background was written so that the Method could point to it. The Method uses it twice.
- Fix: Keep :631-633 (it has the one difference, right of way). Cut ":624-625" from "This is prioritised planning one timestep ahead, with a learned policy choosing each move instead of a path search" to nothing, and keep the sentence before it, "though an agent late in the order only gets what the earlier agents left".
- Kind: apply
- Status: applied (A273)

### F38 The task and the order measure are retold in the Method's reward text
- Severity: nit
- Where: 3.ProblemFormulation.tex:30-32 and :683-685 against 4.Method.tex:852-853
- Quote: "What is measured is the time a customer order takes, from its release until it leaves at a dock." (PF :30). "The measure is what the customer sees, the order service time, how long an order takes from its release until it leaves at a dock." (PF :683). "its terms need not add up to the time a customer order takes, from its release until it leaves at a dock" (Method :852-853)
- Problem: The measure is defined twice in the Problem Formulation (the opening and the last section) and once more in the Method's reward text.
- Why it matters: The same clause, "from its release until it leaves at a dock", three times. The Method sentence is a reminder needed to read the sentence it is in, so only the PF repeat is a cut.
- Fix: Cut PF :30-32 (see F35). Keep the Method clause, and cut ", from its release until it leaves at a dock" to "the order service time of the Problem Formulation".
- Kind: apply
- Status: applied (A273)

### F39 Every move costs one, told in four places
- Severity: minor
- Where: 3.Background.tex:99; 3.ProblemFormulation.tex:69-71; 3.Background.tex:308; 4.Method.tex:513
- Quote: "In the simplest case every move takes one step and costs one." (Background :99). "Every move takes one step, because the model has no physical motion. Edges with their own costs, as in the work of van Knippenberg et al. in the Background, are not needed." (PF :69-71). "every edge of the generated warehouses costs 1" (Method :513)
- Problem: The Background says every move costs one (A252 put it there so that the Problem Formulation could point), then says of van Knippenberg et al. "Their edges carry a cost" (:308). The Problem Formulation says it again with the reason and the comparison, and the Method says it a third time with the Implementation's pointer. The comparison with an earlier work in the definition is also a role question for the Problem Formulation.
- Why it matters: The Problem Formulation defines the travel cost one paragraph later (:72-73), so the first two sentences are enough.
- Fix: PF :69-71 old: "Every move takes one step, because the model has no physical motion. Edges with their own costs, as in the work of van Knippenberg et al. in the Background, are not needed." New: "Every move takes one step and costs one (the Background, Multi-Agent Path Finding)." Keep Background :99 and :308 and Method :513 (it is the reason the update has no edge features).
- Kind: apply
- Status: applied (A273)

### F40 Reasons and comparisons with earlier work stand in the Problem Formulation's definitions
- Severity: minor
- Where: 3.ProblemFormulation.tex:51-52, :196-199, :278-288, :311-313, :328-329, :345-347, :474-478 and :600-603
- Quote: "The model uses a general graph and not a lattice, a regular grid of aisles, because real warehouses have one-way aisles and blocks of odd shape." (:51-52). "Categories make the place of a shelf matter. If every workstation could receive every SKU, a shelf close to one workstation would be far from the others" (:196-199)
- Problem: The check says the Problem Formulation defines and points back only. These eight places give a reason or a design choice that no other chapter says: why a general graph (:51), why categories (:196), why the reorder counter (:278-288, with the cited periodic-review rule), why no capacity check at the put-away (:311-313), that packing is not modelled (:328-329), why the dock is drawn at random (:345-347), why a task is active from its assignment and not from the pickup, with the comparison with Ma et al. (:474-478), and why a pallet that fits nowhere is lost (:600-603, "This avoids modelling a dock queue"). None is told twice, so this is not repetition. It is a question of role.
- Why it matters: If the reasons are the design, the Method or the Setup should keep them, and a reader of the Problem Formulation then reads definitions only. A252 kept some of these reasons on purpose (the edge cost, the well-formed paragraph), so this needs the author.
- Fix: Option A, keep as it is, the reasons are one clause each and the author wrote them into A252. Option B, move the four that argue (categories :196-199, the reorder counter :278-288, the lost pallet :600-603, the active task :474-478) to the Setup (The orders, The warehouses) and keep a clause here. My advice is A for the one-clause reasons (:51, :311, :328, :345) and B only for :278-288, which is five sentences with a citation. This belongs to the design and red thread checks as well.
- Kind: author decision
- Status: applied in part (A273), only the reorder counter moved to the Setup, the other reasons stay

---

## Checked and kept (not repetition), chunk 2
- Background :29-35 (how a warehouse fills an order) against PF :324-331 and :339-347. A253 wrote the plain words first on purpose and the Problem Formulation says so at :162.
- Background :96-97 and :249-250, the graph is defined in the path-finding section and again in the graph-network section. The second has "as in Section bg:mapf", a one-clause reminder.
- Background :312 ("They assume every vertex can reach every other") against PF :77-78 and Implementation :22. The Problem Formulation states the condition with its source and the Implementation says the generator builds it. A249: the author said to leave it.
- PF :542-546, the three terms of the classic problem, one clause each with a pointer (A250).
- PF :150-152 and Implementation :68-70, the cycle of agents that all wait (A252, outcome and mechanism).
- Method :392, :545, :573, :579, :614, :772, :824, the grouping "centralised and section-based against decentralised", a one-clause reminder or a table row each time.
- Method :891-892 (Ng et al., Devlin and Kudenko) against Background :208-212. The Method applies the result and says why the condition holds (the restart at a new task), A258.
- Method :852 and :922 ("conflict resolution turns a clashing move into a wait"), a reminder needed to read the sentence.
- PF :375-377 and :477-478 (what is taken from Ma et al. and what is added). The author's rule is to say what is borrowed and what is new.
- PF table of the three decisions (:519-534), a summary of the paragraph above it that is the only place that says what each decider sees.
- Background :174-176 (why Token Passing and not the version with task swaps), the only place it is said since A262 cut the Implementation copy.
- The Background and Related Work agree on Krnjaic et al. (zones, :241-243 and :85-88) without copying. The reason in the Background (the choice grows exponentially) differs from the reason in the Method (the window grows with the warehouse, :689).

## Not checked
- `4.Method.tex` lines outside the passages listed above. Chunk 3 reads them, so the Method findings of this part (F28 to F37) only cover the places that restate the Background or the Problem Formulation.
- `3.ProblemFormulation.tex` lines 700 to 769 were not read again (partial 1 read them, F06 and F12 cover them).
- The appendices, Setup, Results, Discussion and Conclusion (chunk 4 and partial 1).
- `Frontmatter/03terms.tex` and the acronym list.

## Belongs to another check
- Language (08): Background :21-25 "Each idea is explained once here, and later chapters refer back to it" and Related Work :13-15 "The systems that the thesis builds on are told as they are in Chapter ... Here each system is read against the thesis" are sentences about the text. PF :6-11 is a roadmap of the chapter ("This chapter states the problem, apart from any way of solving it. It describes ..."). Method :20-23 and :33-39 are roadmaps too.
- Correctness (01): PF :414-415 uses "$w_1 = \min(4,1)$", "$w_2$", "$v_1$" and "$v_2$" for the example, and the equation at :406 was renamed to $n_i$ and $v_{\mathrm{str}}^{i}$ (A214 says "was w_i, g and v_i"). The example does not match the equation.
- Correctness (01): PF :500 and the standing-still rule use "stands still" for a chosen wait and a refused move. Method :933 says "whether it chose to wait or was overridden", the same, but the Problem Formulation says "its move was refused", so one word for one thing would help (language, 08).
- Design (04 or 05): F40 is a role question as much as a repeat.
