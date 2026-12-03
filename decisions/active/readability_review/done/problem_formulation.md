The Problem Formulation chapter is not only a problem formulation. It states the problem, defines your solution's rules and design choices, and sets out the evaluation protocol. I read 4.1–4.6 in full and the later sections more briefly. These notes are from your newest `main.pdf` (pp. 9–28). 

## The core problem

The chapter opens by saying it "states the problem, apart from any way of solving it", but it then defines the solution. The sections 4.3, 4.4, 4.7 and 4.8 define your three storage rules, the pickup rule, the observation features and the controllers' policy structure. All of these are design choices, and none of them is part of the problem.

The overlap with Chapter 5 shows this. The Method headings (5.1 Where arriving stock goes, 5.2 Who takes which task, 5.3 How an agent chooses its move, 5.4 Choosing together) repeat the topics of 4.3, 4.6 and 4.7. A reader meets each concept twice, once in prose and once in notation.

## Specific structural symptoms

- **There is no single formal statement of the problem.** A reader cannot find "given X, decide Y, subject to Z, minimise W" in one place. The informal summary at the chapter's start does not list the decision variables. The objective, mean service time, only appears at the end in 4.10.
- **The problem is defined as a comparison of solutions.** "The thesis compares pairs of a storage rule and a controller" describes an experiment. The problem should say what is decided and what is optimised. The comparison belongs in Experiments.
- **Terms are used before they are defined.** 4.3 talks about order lines, picks, put-aways and agents that stand still. These are only defined in 4.4 and 4.5. The reader has to carry open questions for several pages.
- **Your own contribution is buried.** Congestion-aware storage appears as one bullet in 4.3 and again as a sub-case in the pickup rule in 4.4. The core idea, that the two layers close the loop, only arrives in 4.9, near the end. That section is the conceptual heart of the chapter.
- **Section 4.10 is an evaluation protocol.** It includes the keep-up check, served share, throughput and the checks on put-aways. Chapter 7.1 repeats the keep-up definition. Only the objective belongs in the problem.
- **Section 4.8 splits the learning problem.** It says the reward is "left open", yet Section 5.6 defines it. A learning problem without its reward is half-stated, and the reward is a design choice anyway.
- **The formality level is uneven.** Some definitions are fully formal, such as the stock condition and the task tuple. Others are deferred to appendices, such as the pickup rule (C.3) and the zone partition. The assignment rule, which the controller definition needs, is only defined in Section 5.2.
- **The chapter is too long and repetitive.** It runs about 20 pages, partly because every concept appears first in prose and then again under "Formally". There are also many examples, with one new example per concept.
- **Conflict resolution mixes layers.** The environment enforces collisions after the agents choose. That is a mechanism, not a constraint of the problem. The problem statement should say moves must not collide, and the mechanism belongs in Method or Implementation.

## What belongs where

| Currently in Chapter 4 | Better place |
|---|---|
| Warehouse graph, agents, collision constraints | Stay in 4 |
| Storage state, stock arrival, room constraint | Stay in 4 |
| Orders, tasks, task life, service time | Stay in 4 |
| Storage rules F_fix, F_dem, F_cng and what they read | Method 5.1 |
| Pickup rule and its congestion-aware variant | Method |
| Centralised, section-based and decentralised policy formulas | Method |
| Field of view, crowding feature, messages | Method |
| Learning problem, reward | Method (with 5.6) |
| Keep-up check, served share, put-away checks | Experiments |
| "Closing the loop" idea | Introduction and a short coupling section in 4 |
| Limits of the model | Stay in 4, near the start of the chapter or as scope |

## Suggested outline

1. Setting: warehouse graph, agents, collision rules.
2. Stock and storage: storage state, arrivals, room constraint.
3. Orders and tasks: orders, the three task kinds, task life.
4. Decisions: what the storage rule and the controller each decide, and when. Give their signatures only, with no rules.
5. Objective: minimise mean service time, with the stability condition that makes it meaningful.
6. The coupling: how storage changes routing and routing changes storage.
7. Assumptions and limits.

Add a boxed formal statement of the problem after 4.4 and a notation table at the start. Keep one running example instead of one per concept. If your supervisor expects a Dec-POMDP, put the observation and reward there as a separate short section, framed as a model and not as design.

I read all of Chapter 4 (4.1–4.11) in your newest `main.pdf`.  I also ran a few searches of later chapters to cross-check claims. My last answer was wrong on one point: the chapter does contain a formal decision problem (Eq. 4.24, end of 4.10). It is buried, and it describes something other than what the thesis does (see M10). [ppl-ai-file-upload.s3.amazonaws](https://ppl-ai-file-upload.s3.amazonaws.com/web/direct-files/attachments/157420003/f5b9c258-59b7-4eac-a5ac-939e3ab41356/main.pdf)

## What checks out

- Eq. 4.2–4.3 are correct. The "or" in the swap rule is right.
- The Table 4.1 arithmetic holds: shelf A is 12+8=20, B uses 12 of 15, and C uses 7 of 10.
- The Figure 4.4 update is correct: B and C each have room for one 3-unit pallet, and the third is lost.
- The congestion-aware example is consistent. A costs d+5 and C costs d+3+1, so C wins if it is at most 3 farther.
- The crowding values 0, 0.25 and 0.25 average to about 0.17.
- The claim that any joint choice can be written autoregressively (4.12) is valid by the chain rule.

## Logic and consistency errors

**M1. The ω̂ definition does not match its use (4.3, 4.4, 4.9).**
- ω̂_t(v) is "steps an agent fetching from shelf v stood still, whatever the reason". That covers the whole trip, including a workstation queue and aisle jams far from the shelf.
- The text then treats a high ω̂ as "a crowded place to put popular stock". A shelf can look bad because of a workstation queue.
- Fix: measure stillness at or near the shelf, or say it is a per-trip proxy.

**M2. Chosen waits count as "blocked" (4.10, Eq. 4.22).**
- "Standing still covers both a chosen wait and a move that conflict resolution turned into a wait."
- A learned policy that waits voluntarily inflates "blocked time" and ω̂. The congestion-aware rule then reacts to the controller's own behaviour, and 4.10 says blocked time "grows with congestion".
- Fix: separate forced waits from chosen ones, or rename the measure.

**M3. The reward statements contradict each other (4.8).**
- The text says agents are "trained for the whole team, on the reward the fleet earns together".
- It then says "a decentralised agent is not charged for the delay it causes others". With one shared team reward, it would be.
- Fix: say which reward each controller gets, and whether it is shared or local.

**M4. The observation tuple (4.17) is incomplete.**
- o_i = (G_i, v*, δ_i) holds a subgraph, a target and a crowding number. It does not hold where other agents stand, or the distance labels the text relies on ("tell how far each vertex in view is from its target").
- Fix: add occupancy and distance features to the tuple, or move the claims to Method.

**M5. The one-way coupling claim is overstated (4.9).**
- "With demand storage the coupling still runs one way." Traffic can still affect storage in two ways, and neither is placement.
- Slow put-aways delay stock availability.
- If picks lag, shelves stay full and pallets are lost. Lost pallets are a rule-dependent outcome.
- Fix: say the coupling is one-way only in placement information.

**M6. "The same stock arrives under every rule" (4.3) is not strictly true.**
- Pallets that fit nowhere are lost, and 4.3 says their units do not count towards the next pallet.
- So arrivals under Eq. 4.6 can depend on the rule.
- Eq. 4.5 also constrains x_t, but in-transit pallets are not in x_t. The room condition then needs a separate in-transit term.

**M7. The service-time split does not sum to the headline result (4.10).**
- Eq. 4.22 splits the pick's service time, and 4.21 reports the order's service time. The order includes the last line's wait and the shipment.
- Eq. 4.21 averages over orders that left by T, with no stated window. Throughput uses a warm-up and this does not.
- Fix: state the window, and say the split explains picks only, not the order result.

**M8. The backlog is possibly double-counted (4.5 and 4.10).**
- Q_t is defined by release time, and a pick made from a waiting line keeps its order's release time.
- Such a pick would count in Q_t before it exists, and also in |Z^wait|, inside N_t = |Q_t|+|B_t|+|Z^wait|.
- Fix: define Q_t by creation time.

**M9. Token Passing and the controller definition (4.6).**
- A controller is (π_assign, π_route), and all three controllers share one assignment rule.
- Token Passing assigns its own tasks, and 5.8 says it is "not a fourth controller". It still appears in comparisons that use the same score.
- Fix: say outright that Π excludes TP, and why comparing it still makes sense.

**M10. Eq. 4.24 states a problem the thesis does not solve.**
- It is an argmin over rule-controller pairs. Then it says "The thesis does not search for the best pair."
- Its constraint (the keep-up check) is a property of a run, but the objective is an expectation. Mixing them is unclear.
- It sits at the end of the chapter, after the scoring details.
- Fix: put a formal statement after 4.4. State the decision variables as placements, assignments and moves, and say the comparison is a study of that problem.

**M11. The order stream is under-specified for the chapter's claims (4.4).**
- P_ord is written without time dependence, yet the text says popularity "changes over time". The drift (Zipf weights, ranking moved 5% every 200 steps) is only given in the experiments.
- The test load is defined in the Terminology as order lines per step. 4.4 only says a random number of orders arrives each step.
- Fix: define the arrival rate and the drift in 4.4, even if briefly.

**M12. The label "(R,nQ) policy" needs a check.**
- The text describes a periodic "reorder what was sold" rule. The standard (R,nQ) policy is usually described with a reorder point R.
- Verify this against the cited source.

## Notation clashes

- Q is the pallet size, and Q_t is the set of waiting tasks.
- R is the agent reward, R^pick_T is the released-task count, and "R" appears in "(R,nQ)".
- δ_i is crowding and Δ is the storage period. They look alike in print.
- ζ is used for task-level and order-level service time, and the Terminology table defines service time at order level only.
- T is both a window and a superscript.
- N_t is the backlog and N^+(v) is the neighbour set.
- N is used for the units of q_j, but storage uses N_0.
- There is no notation table.

## Wording and format

- "Robot" becomes "agent" mid-chapter ("From here on a robot is called an agent"), but Chapters 1–3 mix both. Put this in the Terminology table.
- Eq. 4.15 ends with a comma, and then a new sentence starts with a capital.
- "The state s_t is the one of Who decides" is awkward. Say "the state defined in Section 4.6".
- "Each agent looks at what its controller's window shows". "Window" is undefined.
- "The controllers share the rest of the game" is vague.
- "Not everyone has to be paired" is informal.
- The citations switched from author-year to numeric ("Ma et al. "). Pick one style across the thesis.
- 4.11 says "The Introduction names the limits that matter most". The new Introduction is shorter, so check that the claim still holds.

## Priority order for fixes

1. M3 and M4: the learning-problem definition has to be consistent.
2. M1 and M2: they affect how the thesis's own rule is justified.
3. M10 and M11: restate the problem and define the order stream.
4. M5–M9: correct the claims and definitions.
5. Notation and wording last, together with the restructuring from my previous answer.

I checked equations against their text and against Chapter 7's setup. I have not run any code or verified the appendices.


Here is the line-by-line check of **4.1 The environment**. It is short and mostly sound. The problems are a mix of wording, a missing assumption and two claims that need a citation check.

## Line-by-line

**"The warehouse is a network of positions joined by moves."**
- Fine. This is a clear opening.

**"A position is a place an agent can stand, such as a cell in an aisle, a shelf, a workstation or a dock."**
- Fine. "Cell" is the only word that hints at a grid, which the next paragraph says you do not use. Consider "an aisle position" instead.

**"A move takes an agent from one position to the next."**
- Fine.

**"Some aisles are one-way, so a move from one position to another does not mean the move back exists."**
- Fine. This is a good plain-language lead-in to the graph.

**"Formally, the warehouse is a directed graph G = (V, E), where an edge (v, w) ∈ E is a move from v to w."**
- Fine. This is the right level of formality.

**"The model uses a general graph and not a grid, because real warehouses have one-way aisles and blocks of odd shape."**
- Fine. The claim is plausible, but it is a modelling choice, not a proven fact. "Because real warehouses have" reads as a universal claim. Consider "because the model needs to represent one-way aisles and irregular layouts".

**"Appendix D shows complete warehouses."**
- Fine. This is a good forward reference.

**"The positions are numbered once, V = {v_1, ..., v_|V|}."**
- Minor. "Numbered once" is vague. Say "indexed once at the start of a run" or "given a fixed order".

**"The numbers are only used to break ties, for example between two shelves that are equally near."**
- Fine. This is a good reason to include the numbering.

**"Some positions have a special role."**
- Fine.

**"Shelves V_str hold the stock."**
- Fine.

**"Workstations V_work are where the items of an order are gathered."**
- Fine.

**"Docks V_dock are where new stock comes in and finished orders leave."**
- Fine.

**"Endpoints V_ep are where an idle agent waits out of the way."**
- Fine. This is the first use of "endpoint", and it is defined here.

**"All four are subsets of V."**
- Fine.

**"Each of them is a dead end next to an aisle."**
- Fine. This is a structural assumption. It is worth stating as one, since it shapes the whole generator.

**"An agent comes in from the aisle position beside it and leaves the same way."**
- Fine. This is a consequence of the dead-end assumption.

**"Figure 4.1 shows the corner of one warehouse that the examples below use."**
- Fine.

**"Every move takes one timestep."**
- Fine.

**"The model allows a cost c(v, w) for each edge, but every generated warehouse sets it to 1, so distance and time are measured in the same unit."**
- Fine. This is honest about a simplification.

**"The distance between two positions is the length of the shortest route from one to the other, following the one-way aisles."**
- Fine.

**"Formally, it is the shortest-path cost d_G(v, w)."**
- Fine.

**"Every generated warehouse is well-formed in the sense of Ma et al.."** [mitcommlab.mit](https://mitcommlab.mit.edu/aeroastro/commkit/creating-an-outline-for-your-masters-thesis/)
- Fine as a claim, but "well-formed" is a technical term that needs a definition at first use. The next sentence gives it in words, which is good.

**"Idle agents have enough places to wait out of the way, and an agent can move between any two shelves, workstations, docks or endpoints without passing through a third."**
- Fine. This is the right plain-language version of the condition.

**"Token Passing needs this to promise that every task is finished."**
- Fine. This is a correct use of the condition.

**"It also means that every position can reach every other, the condition Knippenberg et al.  ask for."** [academia.stackexchange](https://academia.stackexchange.com/questions/79164/difference-between-introduction-and-related-work)
- Fine. This is a second use of the same property.

## Issues found

**A1. "Cell" implies a grid.**
- The text says the model is a general graph, not a grid. "Cell" is grid language.
- Fix: "an aisle position" or "a position in an aisle".

**A2. The dead-end assumption is stated as a fact, not a choice.**
- "Each of them is a dead end next to an aisle" is a design constraint of the generator, not a property of all warehouses.
- Fix: "In the generated warehouses, each of these is a dead end next to an aisle."

**A3. "Real warehouses have one-way aisles and blocks of odd shape" is a universal claim.**
- Some real warehouses are grids with two-way aisles.
- Fix: soften to "can have" or "often have".

**A4. "Well-formed" needs a forward reference.**
- The term is used before it is defined in full. The next sentence explains it, but a reader may not connect the two.
- Fix: "well-formed (Ma et al., 2017), meaning that idle agents have enough places to wait out of the way, and that an agent can move between any two shelves, workstations, docks or endpoints without passing through a third."

**A5. The well-formed condition is used for two different claims.**
- One is Token Passing's guarantee. The other is Knippenberg et al.'s reachability condition.
- These are related but not the same. State them as two separate uses.

**A6. The cost c(v, w) is introduced but never used.**
- It is set to 1 everywhere, so it is dead notation.
- Fix: either drop it or say "we set c(v,w)=1 throughout".

**A7. "Distance" and "time" are used interchangeably.**
- The text says they are "measured in the same unit", but they are still different concepts.
- Fix: pick one term per context. "Travel cost" for the graph, "timestep" for time.

## Suggested rewrite

```latex
\section{The environment}
The warehouse is a network of positions joined by moves. A position is a place an
agent can stand, such as an aisle position, a shelf, a workstation or a dock. A move
takes an agent from one position to the next. Some aisles are one-way, so a move from
one position to another does not imply a move back.

Formally, the warehouse is a directed graph \(G=(V,E)\), where an edge
\((v,w)\in E\) is a move from \(v\) to \(w\). The model uses a general graph rather
than a grid, because it must represent one-way aisles and irregular layouts. Appendix~D
shows complete warehouses. Positions are indexed once at the start of a run,
\(V=\{v_1,\dots,v_{|V|}\}\). The indices are used only to break ties, for example
between two shelves that are equally near.

Some positions have a special role. Shelves \(V_{\mathrm{str}}\) hold stock.
Workstations \(V_{\mathrm{work}}\) are where the items of an order are gathered.
Docks \(V_{\mathrm{dock}}\) are where new stock enters and finished orders leave.
Endpoints \(V_{\mathrm{ep}}\) are where an idle agent waits out of the way. All four
are subsets of \(V\). In the generated warehouses, each is a dead end next to an
aisle: an agent enters from the adjacent aisle position and leaves the same way.
Figure~4.1 shows the corner of one warehouse used in the examples below.

Every move takes one timestep. The model allows a cost \(c(v,w)\) per edge, but every
generated warehouse sets it to \(1\), so travel cost and time use the same unit. The
travel cost between two positions is the cost of the shortest route between them,
following the one-way aisles. Formally, it is the shortest-path cost \(d_G(v,w)\).

Every generated warehouse is well-formed in the sense of Ma et al.~\cite{ma2017}:
idle agents have enough places to wait out of the way, and an agent can move between
any two shelves, workstations, docks or endpoints without passing through a third.
Token Passing needs this to guarantee that every task is finished. It also gives the
reachability that Knippenberg et al.~\cite{knippenberg2021} require.
```

## What I would keep

- The graph definition.
- The four vertex roles.
- The one-timestep move.
- The well-formed condition, with the two uses separated.

## What I would change

- Replace "cell" with "aisle position".
- State the dead-end rule as a generator constraint.
- Soften the "real warehouses" claim.
- Define "well-formed" at first use.
- Decide whether c(v,w) stays or goes.
- Separate the two uses of the well-formed condition.

## What I would verify

- That "well-formed" in Ma et al. 2017 means exactly what you wrote.
- That Knippenberg et al. 2021's condition is reachability, and that your generated warehouses satisfy it.
- That the dead-end rule holds for every generated warehouse, not just the examples.

This section is one of the cleaner ones. The problems are mostly wording and a missing assumption, not a logic error.