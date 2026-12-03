# Thesis review: new red comments (main.pdf, 87 pages)

Six new red comments were extracted, on pages 25, 28, 30, 31 and 32. They are mostly sound: the main structural issue is that Section 4.8 mixes problem formulation with method/implementation, and the notation for storage rules is inconsistent.

## #1 [p. 25, tasks and Table 4.2]
> "Consistensy with table
here is no row
line
Should we not do most in the same way?
then instead of a dock just dock? workstation?
so forget about a? is it not the same?"

- Verdict: partly. The prose and table should use one consistent vocabulary, but "a dock" and "a workstation" are not interchangeable with bare "dock" and "workstation" in every sentence.
- Reasoning: The table uses the bare nouns dock, shelf and workstation as location types. The prose uses "a dock", "a workstation" and "the order's workstation". That is acceptable English, but the reader sees three near-identical formulations. The more substantive inconsistency is the table's "released" column: "at the storage update" for put-away, "when its order came in" for pick, and "when the last pick is delivered" for shipment. The prose defines a task by release time, pickup, delivery, SKU and quantity, but does not state these release events in the same compact form.
- Action: Keep the table's bare location names and make the prose match where natural: "a put-away carries one pallet from a dock to a shelf"; "a pick carries units from a shelf to a workstation"; "a shipment carries an order from a workstation to a dock." Do not replace "a dock" with "dock" in running prose; it reads unnaturally. Add one sentence before the table: "A task is released when its units become available for an agent: at a storage update for a put-away, when its order arrives for a pick, and when the last pick reaches the order's workstation for a shipment."

## #2 [p. 28, storage-rule notation]
> "Again i asked for F_place. not F^place.... Why is this a thing the LLM agent keeps want to keep? Is it not more clear as F_place?
same for rank. And here we are confusing the reader with the F_fix and F_dem and the F^place. Why are we using the same letter for two different things or is more less the same thing. But just a implemntation of them???"

- Verdict: yes. Use `F_place` and `F_rank`, not superscripts, and separate the rule family F from the three concrete rules.
- Reasoning: The PDF renders `F place` and `F rank` as superscripts, which look like exponents or labels rather than named components. The letter F is then used both for the pair F = (F^place, F^rank) and for the set of admissible rules ("F holds every rule..."). That is a genuine notation collision: F is first a tuple and later a set.
- Action: In LaTeX write

```latex
\mathcal{F}_{\mathrm{place}}, \qquad \mathcal{F}_{\mathrm{rank}}, \qquad
\mathcal{F} = (\mathcal{F}_{\mathrm{place}}, \mathcal{F}_{\mathrm{rank}}).
```

Use a different symbol for the set of valid storage rules, for example `\mathcal{R}_{\mathrm{storage}}`. Then: "A storage rule is a pair F = (F_place, F_rank). Let R_storage be the set of storage rules whose placement satisfies Equations 4.14-4.15 and whose ranking gives every order line a shelf order."

## #3 [p. 30, arrow in Equation 4.13]
> "Do not say the arrow does not count anything... more be clear about what it does."

- Verdict: yes. "The arrow does not count anything itself" is true but unhelpful; say what the mapping notation means.
- Reasoning: The sentence tries to stop the reader reading the arrow as a quantity, but does not explain the notation. The reader needs to know that F_place is a function from the five inputs to a placement.
- Action: Replace with: "The arrow denotes a function: F_place maps the five inputs to the placement phi_t, which gives the number of pallets of each SKU assigned to each shelf." Shorter: "Here, F_place is a function: it maps the five inputs to the placement phi_t."

## #4 [p. 30, readability of the storage update]
> "Can the reader understand this? or is it too complex?"

- Verdict: partly. The mathematics is understandable, but the surrounding prose explains the same constraints twice and introduces "stock on its way" without enough operational support.
- Reasoning: Equation 4.14 combines current shelf stock, inbound stock and newly placed pallets; Equation 4.15 limits placements to arrived pallets. The prose then restates both conditions almost verbatim. The reader must also infer that the inbound stock means pallets already assigned but not yet at a shelf.
- Action: Keep both equations, shorten the prose to one interpretation: "At a storage update, the rule assigns each arrived pallet to a shelf. The placement must respect shelf capacity, counting stock already on shelves, stock already assigned but not yet delivered, and the new pallets. It may place only the pallets that arrived in this update." Move the unplaced-pallet rule into its own short paragraph: "A pallet that fits on no shelf is discarded rather than held at a dock. This avoids modelling dock capacity; its units do not become available until the next storage update."

## #5 [p. 31, controller definition]
> "A controller was described in the section who decides where we state it controls the warehouse, and here we describe there is two kind of jobs for it. We already defined a task, so remove the A task get at most one agent
and since it is a life long MAPD we do not need 3 lines about maybe not all agent get a task.
Do we also over explain the routing? So a controller is formally 2 parts? a assignment rule and routing rule, but does it make sense to describe it this way. Also we use we state the \PI is a set of the three controllers below and why do we use pi and Pi for the rule? Be critical of why does it make sense to introduce it here or should it first be a little later?
Here we should not mention that the Token Passing is the planer measured against since it part of method."

- Verdict: yes on trimming and on moving method content; partly on removing the controller decomposition. The two-part definition is useful, but the paragraph over-explains assignment and prematurely introduces evaluation and method choices.
- Reasoning: Section 4.8 already says the controller decides which agent takes each waiting task and how each agent moves. Repeating that a task gets at most one agent, that not every agent must be paired, and that Token Passing is excluded from Pi adds implementation and evaluation detail rather than problem structure. The decomposition into assignment and routing is still useful, because the later comparison depends on it: all controllers share assignment, and differ in routing scope.
- Action: Delete "A task gets at most one agent." Delete or compress "Not everyone has to be paired...". Delete the Token Passing sentence. Replace with:

```latex
\subsection{The controller}

A controller decides what the agents do. It has two parts: an
assignment rule pairs free agents with waiting tasks, and a routing
rule chooses one legal action for every agent at each timestep.
Formally, a controller is
\[
\pi = (\pi_{\mathrm{assign}}, \pi_{\mathrm{route}}).
\]
Let \(\Pi\) be the set of controllers compared in this thesis.
```

Move the Token Passing comparison and the shared-assignment statement to Method. Lowercase pi for one controller and uppercase Pi for the set is conventional; state it once.

## #6 [p. 32, routing, shared components, method boundary]
> "Should the routing rule not refere to the joint action of move for all agent given in the agent movement section. Here it is a reintroduction to the same issue. Either we should move the explantion earlier for the joint action with the example but we should not have it both places explained.
Fine with the action how it is chosen is different from controllers but it feel reversed.
We defined controllers as two parts rule but what they share is also the assignment rule. Since it is not the storage rule. And since we do not define a storage rule as a controller why is that but the assignment as one? The word concepts is a bit off because of that.
If the assignment is the same the do we need to define it as a object that can be switched out?
Now we mention learned policy before the section about the policies? Is it either that it should come later or that it should be in method?
What of this belong in the method? since it is the way of the study and maybe not the problem formulation as it is for the graph itself?
The way they are built and trained are again method or implementation. So here we can only mention the overall ideas for them. And how the result compares for the controller is also method."

- Verdict: yes. Define the joint action once, earlier; state the shared assignment rule as a fixed model component rather than a switchable part; move training, architecture and result interpretation to Method.
- Reasoning: The joint action u_t and the three-agent example appear on p. 32, after agent movement and conflict resolution were introduced in Section 4.2. That is a reintroduction. The text also says all three controllers "assign tasks by the same rule", so assignment is not varied, and treating it as a swappable part overstates its role. "Learned policy", network type, training budget and result attribution are method choices, not parts of the warehouse model.
- Action: Move the joint-action definition and example into Section 4.2, right after individual legal actions: "At each timestep, the model chooses a joint action u_t = (u_1(t), ..., u_m(t)), one legal action per agent. For example, with three agents, u_t = (move, wait, move) means agents 1 and 3 move while agent 2 waits." In Section 4.8.2 refer back to it. State assignment as an assumption: "All controllers use the same central assignment rule. Assignment is therefore not varied in the controller comparison; the controllers differ only in how they choose the joint action." Move to Method: learned-policy architecture, training budget, how controllers are built and trained, and result attribution. Keep in Problem Formulation: the three decision scopes, the state they may observe, the action space and their formal distinction.

## Hand-off checklist
- Replace all F^place / F^rank with subscripted F_place and F_rank.
- Rename the set currently called F, for example R_storage.
- Rewrite the explanation of Equation 4.13 as a function mapping.
- Compress the storage-update constraints to one interpretation plus the two formal conditions.
- Move the joint-action definition and example to Section 4.2 and refer to it from Section 4.8.2.
- Remove the repeated task-assignment explanation and the Token Passing remark from Section 4.8.2.
- State the common assignment rule as a fixed assumption.
- Move learned-policy construction, training and result attribution to Method.

## Priority order
1. #2: notation collision and superscript rendering.
2. #6: Problem Formulation / Method boundary.
3. #5: trim the controller definition.
4. #1: align task prose with Table 4.2.
5. #3: replace the arrow explanation.
6. #4: reduce duplication around Equations 4.14-4.15.

---

# Where the controller material belongs: Method or Problem Formulation

Recommendation: move most of the controller material on pp. 31-32 into the Method chapter, and keep only a minimal formal abstraction in the Problem Formulation. The Method chapter already explains the controllers, their networks, assignment, conflict resolution, reward and training, so repeating the "how" in Chapter 4 blurs the boundary between model and study.

## What belongs where

| Content | Best place | Why |
|---|---|---|
| Agents, tasks, graph, legal moves, collision rules | Problem Formulation | They define the environment every method must operate in. |
| That a controller assigns tasks and chooses moves | Problem Formulation | The model needs a decision-maker. |
| The joint action and its example | Problem Formulation, agent-movement section | It is part of the action space, not of one controller. |
| The three decision scopes (centralised, section-based, decentralised) | Problem Formulation, briefly | They define what information and authority a controller has. |
| The fixed assignment rule and its formula | Method | A design choice held constant, not a varied factor. Section 5.2 already says it is held fixed on purpose. |
| Network architecture, observations, messages, action masking | Method | Implementation choices of the learned controllers. |
| PPO, reward shaping, training budget, checkpoints | Method | They say how policies are produced, not what problem is solved. |
| Token Passing as reference planner | Method | A baseline used in the experiment. |
| What a result can or cannot attribute to a controller | Method or Experiments | Experimental-design reasoning, not warehouse modelling. |

## The strongest argument

The Problem Formulation answers: what problem is solved, what decisions exist, what constraints bind them. The Method answers: how this thesis solves it, what it compares, and how it keeps the comparison fair.

Under that rule, the controller's existence and decision scope belong in Chapter 4. The learned policy, shared network, training budget, Token Passing baseline and attribution caveats belong in Chapter 5. The sentence on p. 32 that the controllers "route with a learned policy, built from the same kind of network and given the same training budget" is a fairness condition of the study, not a property of the warehouse. Likewise "all controllers assign tasks by the same rule" explains an experimental control: assignment is fixed so differences come from routing.

## What to retain in Chapter 4

```latex
\subsection{The controller}

A controller decides what the agents do. It assigns waiting tasks to
free agents and chooses a joint action for all agents at each
timestep, as defined in Section 4.2.

The thesis compares controllers that differ in the part of the
warehouse a decision covers: the whole fleet, one section, or the
surroundings of one agent. This scope determines what a controller
may observe, whether it knows the moves chosen by other agents in the
same timestep, and whose outcome its choices are judged against.

The assignment rule and the way the controllers are built and trained
are choices of the method and are described in Chapter 5.
```

## What to move to Chapter 5

- The exact tuple pi = (pi_assign, pi_route), if kept at all.
- The statement that all three controllers use the same assignment rule.
- The learned-policy statement and the equal training-budget statement.
- The three-agent joint-action example, if not already in Section 4.2.
- The detailed explanation of prioritised, sequential action selection.
- The statement that results compare controllers as a whole and cannot identify which component caused a difference.
- Any mention of Token Passing in the controller definition.

## A useful test

Move something to Method because it is a choice made by this study, not because it is mathematical.

- "A controller chooses one legal action per agent" is problem structure.
- "The controller uses a graph neural network with message passing" is method.
- "All controllers receive the same training budget" is method.
- "A centralised controller sees the whole warehouse" can stay in Chapter 4 as decision scope.
- "The centralised controller chooses sequentially because the joint action space is exponential" is method. The exponential growth is a fact about the problem, but the priority-order solution is your design.

## Suggested opening for the Method section

```latex
\subsection{Controllers compared}

The Problem Formulation defines a controller by the part of the
warehouse over which it decides. This chapter gives the assignment
rule shared by the learned controllers, the policy that chooses their
moves, and the way the three controllers differ.

All learned controllers use the same assignment rule. This holds
assignment fixed, so a difference between controllers reflects their
routing decisions rather than a difference in task allocation. The
controllers differ in the scope of a routing decision: centralised,
section-based, or decentralised.
```

## One caveat

Do not move all controller detail out of Chapter 4. If it says only "a controller runs the agents", the reader cannot see why centralised, section-based and decentralised controllers differ. Keep the decision scope, the observation boundary and the joint-action constraint there.

Rule of thumb: Chapter 4 defines the decision problem and its information constraints; Chapter 5 defines the particular controllers and how they are trained.
