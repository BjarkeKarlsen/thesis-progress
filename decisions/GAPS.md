# GAPS: every controller arm as a GCN

Companion notes to `GAPS.tex`, for the architecture change agreed on
2026-09-29. `GAPS.tex` explains the REVISION 2 fixes (`[Gxx]`, `[Kxx]`,
`[Mxx]`). This file explains the `[Axx]` tags.

**Decision.** All three routing arms (centralised, section-based,
decentralised) become GCN policies trained with PPO, following the
centralised vs decentralised setup of van Knippenberg, Holenderski and
Menkovski (2021). Prioritised planning (space-time A\*) stays as a
non-learned reference.

**Why.** Before the change, the centralised and section-based arms were
planners and only the decentralised arm was learned. So RQ2 compared
algorithm classes as well as information regimes, and any difference
between arms mixed the two. With one encoder family, one training
algorithm and one budget per arm, only the window of
`tab:information` differs. That is the contrast RQ2 asks about, and it is
what the thesis contract promises. It also turns the tragedy of the
commons into a measured contrast. A centralised learner on the team
objective internalises congestion by construction, a zone learner does so
only inside its zone, and a decentralised learner with its own `R_i` does
not.

**Revised 2026-10-16, [A32].** The arms no longer differ only in their
window. The centralised arm lets the agents choose one at a time, each
seeing the earlier choices, the section-based arm does the same per zone,
and the decentralised arm is unchanged. They differ in how many agents one
decision covers. The commons question is no longer part of the study, so
the internalisation argument above is history. Entries [A1] to [A6],
[A8], [A9], [A12], [A13] and [A29] are rewritten to match the chapters as
they now stand, each with a short History line for what it said before.

**Where the edits live.** The changes were drafted in `_gcn` copies and
adopted on 2026-09-29 by renaming them over
`thesis/Chapters/2.Introduction.tex` and
`thesis/Chapters/4.Implementation.tex` (commit `f1a3027`). Each change is
tagged inline as `% [Axx]`. Those chapters, as `thesis/main.tex` includes
them, are the source of truth for the model (see the workspace
`AGENTS.md`).

The older drafts in `thesis-progress/archive/temp/` (`problem_formulation_fixed.tex`,
`method_implementation_skeleton.tex`) are history and are not updated.

Severity key, same as `GAPS.tex`, plus one new kind.
**Design change** means a considered change of what the study does.
**Gap** means underspecified where the text otherwise commits to full formality.
**Error** means wrong as stated.

---

## Index

Status of every tag. *In force* entries are below. *History* entries are in
`done/GAPS_history.md`.

| Tag | Title | Status |
|---|---|---|
| [A1] | Framing: learned arms plus a reference baseline | In force |
| [A2] | Who decides: one learned family and the table of architectures | In force |
| [A3] | Policy forms for the centralised and section-based arms | In force |
| [A4] | Objective, loop and research formula | In force |
| [A5] | Controller realisations and overview | In force |
| [A6] | Section-based boundary rule: ownership plus halo | In force |
| [A7] | Section-based assignment in `tab:information` | In force |
| [A8] | Model: two open points for full-graph and zone passes | History, resolved by [A29] |
| [A9] | Training: equal budget and credit | In force |
| [A10] | Computational cost reporting | In force, hardware per method in [A95] |
| [A11] | Model figure | In force |
| [A12] | The learning problem still described one learned arm | In force |
| [A13] | The critic sees the same window as the policy | In force |
| [A14] | Messages are learned embeddings, part of the policy | In force |
| [A15] | Per-agent action space as numbered moves | In force |
| [A16] | Fixed-vector policy head | History, not adopted, replaced by [A17] (see closed items) |
| [A17] | Per-edge policy head | In force |
| [A18] | Future work: attention-based controller parts | In force |
| [A19] | The reference planner leaves the formulation, stays as a baseline | In force |
| [A20] | A simple score for a run, following lifelong MAPD | In force |
| [A21] | Field of view counts hops | History, superseded by [A25] |
| [A22] | Hearing is one way in the communication graph | In force |
| [A23] | The learning problem explained in words first | In force |
| [A24] | One definition of the blocked indicator | In force |
| [A25] | Field of view is measured by travel cost, not hops | In force |
| [A26] | Storage estimates cover one storage period, per step | In force |
| [A27] | The message is the sender's embedding, with no message head | In force |
| [A28] | Deadlock in dead-end corridors, Token Passing as the baseline | In force |
| [A29] | The wider routers: one pass per agent, a pooled readout, and a window that is never truncated | In force |
| [A30] | A standing-still step costs `c_wait` in the reward | In force |
| [A31] | Keep-up threshold, horizon and load levels | In force |
| [A32] | Real centralised and section-based controllers | In force |
| [A33] | The commons question folded into RQ4 | In force |
| [A34] | Skewed demand that drifts | In force |
| [A35] | Starting stock from expected demand, in blocks | In force |
| [A36] | How a wait is attributed to an edge | Replaced by [A93] (the edge estimates are gone) |
| [A37] | Storage rule wording fixes | In force |
| [A38] | Storage decided when stock arrives | In force |
| [A39] | Orders take a unit from the nearest shelf, or wait for stock | In force |
| [A40] | Put-away distance replaces relocations per update | History, revised by [A47] |
| [A41] | Research questions built around the main result | In force |
| [A42] | RQ3 asks about congestion-aware storage only | In force |
| [A43] | Edge cost and step costs from van Knippenberg et al. | In force |
| [A44] | The main result is adaptive storage, and the loop is closed in RQ3 | In force, measure revised by [A50] and [A51] |
| [A45] | Keep-up against released tasks, a backlog slope, and stalls | Revised by [A49], slope dropped |
| [A46] | Orders with several lines and amounts | In force |
| [A47] | Robots carry the put-away | In force, result measure revised by [A50] |
| [A48] | The storage rule is a dynamic SLAP, solved with rules | In force |
| [A49] | Keep-up is throughput against the release rate | In force, the measure is the served share since [A96] |
| [A50] | The result is the mean service time of picks | In force |
| [A51] | The gain between controllers is a percentage of fixed-storage service time | In force |
| [A52] | Borrowed concepts and fewer equations | In force |

## Problem Formulation (`2.Introduction.tex`)

### [A1] Framing: learned arms plus a reference baseline (Design change, revised 2026-10-16 by [A32])

- **Where.** Introduction paragraph "This thesis investigates", Aim and
  scope item "controller architecture", RQ2.
- **Change.** All three controllers are graph-neural policies trained by
  one RL procedure. They differ in how many agents one decision covers, the
  whole fleet, one zone or a single agent, and what each sees follows from
  that. Token Passing is named as the reference baseline ([A28]). The
  controller factor reads "each a learned policy that decides for the whole
  fleet, one zone, or one agent". RQ2 asks about controllers "that share
  one learning method and differ in how many agents one decision covers".
- **Why.** States the experimental contrast where a reader meets the
  research questions.
- **History.** Until [A32] the text said the controllers "differ only in
  the information they condition on", with a prioritised planner as
  reference.

### [A2] Who decides: one learned family and the table of architectures (Design change, revised 2026-10-16 by [A32])

- **Where.** `sec:pf:controllers`, after "heuristics, optimisation methods,
  or learned policies", and `tab:information`.
- **Change.** A paragraph states that every architecture's routing rule is
  a learned policy from one family, trained by one procedure, and that the
  architectures differ in how many agents one decision covers.
  `tab:information` has the columns Architecture, One decision covers,
  Assignment conditions on, and Routing conditions on. The centralised row
  routes on the global state and the earlier agents' actions, the
  section-based row on the zone-local state, the boundary protocol and the
  earlier agents' actions in the zone, and the decentralised row on
  `o_i(t)` plus messages. There is no reference row.
- **Why.** `Π` holds only the learned controllers, so RQ2 compares one
  learning family. The new column names what separates the architectures.
- **History.** The first version added a "Routing rule" column (learned or
  planner) and a "Reference" row. [A19] took the planner out of the
  formulation, and [A32] added the "One decision covers" column and the
  earlier actions.

### [A3] Policy forms for the centralised and section-based arms (Design change, revised 2026-10-16 by [A32])

- **Where.** `sec:pf:controllers`, the block after the critic paragraph.
  Labels `eq:centralisedpolicy`, `eq:sectionpolicy`.
- **Change.**
  - Centralised. The agents choose one at a time in the episode priority
    order, each from the global state and the earlier choices,
    `u_t ~ ∏_i π^cen_θ(u_i(t) | s_t, u_{≺i}(t), i)`, drawn in priority order.
    This is the chain rule, so any joint distribution can be written this
    way, at `m` evaluations per decision.
  - A collision rule. An agent may not move onto a vertex an earlier agent
    has chosen, may not swap with an earlier agent, and may not move onto a
    vertex whose agent has not chosen yet. Waiting is always allowed, so a
    centralised decision never needs conflict resolution.
  - Section-based. The same per zone, for `ℓ_i(t) ∈ Y_q`,
    `u_i(t) ~ π^sec_θ(· | s_t^(q), u^(q)_{≺i}(t), i)`. Zones choose in
    parallel and do not see each other's choices, so cross-zone clashes go
    to conflict resolution. With one zone it is the centralised arm.
  - Decentralised. Unchanged, each agent chooses independently.
- **Why.** With independent factors the centralised arm was the
  decentralised arm with a large view, since no agent saw another's choice.
  The chain rule keeps the joint action tractable and gives the arm real
  coordination. It is prioritised planning one timestep ahead with a
  learned policy in place of the path search. Knippenberg's single pass
  over the complete graph was rejected because no agent sees another's
  choice. A distribution over all joint actions was rejected because it is
  exponential in `m`. The scaling cost now shows as runtime, `m` network
  runs per timestep. Two `% TODO cite` comments mark where prioritised
  planning and turn-by-turn policies are to be cited.
- **History.** The first version sampled the factors independently,
  `∏_i π^cen_θ(u_i(t) | s_t, i)`, called it Knippenberg's single-agent
  setup, and left all clashes to conflict resolution. It quoted only the
  graph-size half of Knippenberg's Table 4. The table shows that a larger
  fleet degrades the single-agent setup too.

### [A4] Objective, loop and research formula (Design change, revised 2026-10-16 by [A32])

- **Where.** Paragraph after `eq:objective`, the loop sentence in
  `sec:pf:coupling`, and the paragraph after `eq:rqformal`.
- **Change.** `eq:objective` applies to each of the three learned
  controllers, with θ ranging over that controller's own parameters. Token
  Passing has no θ, is not trained against it, and stays outside the
  factorial design ([A19]). The loop sentence says every learned
  controller's `π(· | s_t)` is a product of per-agent distributions, and
  that under the centralised and section-based controllers each factor also
  reads the choices of the earlier agents in the same decision. The
  paragraph after `eq:rqformal` names the first factor as "the controller,
  how many agents one decision of π covers".
- **Why.** The old text allowed any one regime to be learned. Now all
  three are.
- **History.** Until 2026-10-16 the loop sentence said each agent chooses
  "from its own window", and the first factor was "the window of π".

### [A12] The learning problem still described one learned arm (Error + Gap, revised 2026-10-16 by [A32])

- **Where.** `sec:pf:game` throughout, one sentence in
  `sec:method:resolution`. New label `eq:obsfunction`.
- **Change.**
  - **Observation function per architecture.** New `eq:obsfunction`:
    `O_i(s_t) = (s_t, i)` centralised, `(s_t^(q), i)` with `ℓ_i(t) ∈ Y_q`
    section-based, `o_i(t)` decentralised. Every other element of `M` is
    shared. The controllers differ in what each agent observes and in
    which agents choose together ([A32]). The earlier agents' choices are
    made inside the policy within the timestep, so they are not part of
    the state or of any observation, and `eq:posg` and `eq:obsfunction`
    stay as they are. The centralised version is fully observed. Apart
    from messages, each narrower observation can be computed from the next
    wider one. `tab:posg`'s `𝒪_i` and `O_i` rows point to
    `eq:obsfunction` instead of `o_i(t)`.
  - **Opening paragraph.** No longer says every agent acts "from
    `o_i(t)`". Since [A32] it says that, except under the centralised
    controller, an agent neither sees the whole warehouse nor knows what
    every other agent will do.
  - **Policy paragraph.** Since [A32], under the centralised controller the
    agents draw their actions one after another, each seeing the earlier
    draws, and the section-based controller does the same inside each zone.
  - **`P` contains the shared, non-learned rules.** `tab:posg`'s `P` row
    now lists conflict resolution and the assignment rule next to
    `eq:transition` and `eq:storageupdate`, with one sentence saying why
    (neither is any agent's action, both are the same for every
    controller). This is what [A6] relies on when it calls conflict
    resolution part of the environment.
  - **Priority order is part of the state.** `sec:method:resolution` draws
    the resolution priority once per episode from the seed, and called the
    operator a function of "the state and the episode seed", while
    `sec:pf:scope` said "deterministic given the state". Now the order is
    in `tab:posg`'s `𝒮` row, and the Method sentence says the state
    includes it. Both chapters agree and `P` stays stochastic only through
    order arrivals.
  - **Objective vs. credit.** Paragraph after the [A4] paragraph.
    `eq:objective` is the shared target. Since [A32] each update credits
    an agent's action with the mean reward of the agents that chose
    together with it (`eq:credit`), the whole fleet, one zone or the agent
    alone, because agents that choose together act as one decision-maker.
    This is why one shared objective still gives controllers that differ
    in how much congestion they cause. Before [A32] the credit was an open
    [A9] choice tied to a predicted commons ordering.
  - **Smaller fixes in the same section.** Masked actions get zero
    probability under the policy, not under `P`. `R_i(t)` is stated as
    shorthand for `R_i(s_t, u_t, s_{t+1})`. `O_i` is stated as deterministic
    including messages, since the message payload of `sec:method:rl` reads
    positions and targets from `s_t`. `δ_i(t)` is readable from every
    window, not only part of `o_i(t)`.
- **Why.** [A4] patched only the paragraph after `eq:objective`. The rest
  of the section still assumed only the decentralised arm was learned.
  These were also points 1 to 3 of `learning_problem_guide.tex`, which is
  updated to match.

### [A13] The critic sees the same window as the policy (Design change, revised 2026-10-16 by [A32])

- **Where.** `sec:pf:controllers`, the sentence after "Parameter sharing
  is appropriate". `sec:method:model`, the critic paragraph, and the
  "critic input" row in `tab:modelparams`.
- **Change.** The conditional definition of centralised training with
  decentralised execution is replaced by a commitment. This thesis does
  not use it. Every router's value head reads the same embedding `z_i` as
  its policy head. The critic therefore conditions on
  `(s_t, u_{≺i}(t), i)` for the centralised router,
  `(s_t^(q), u^(q)_{≺i}(t), i)` for the section-based router, and `o_i(t)`
  plus messages for the decentralised router, the same window as that
  router's policy. The critic's target is the return under the credit
  `eq:credit` ([A32]), the mean reward of the whole fleet, of the agent's
  zone, or of the agent alone.
- **Why.** Chosen by the author over a global critic for every router
  (MAPPO style). Two reasons. A decentralised learner with a local critic
  and its own `R_i` gets no training signal that prices the congestion it
  causes outside its window, which is the congestion contrast the
  comparison is meant to show. A global critic would partly teach it that
  cost and blur the contrast. And what a controller sees is set by the
  agents it decides for, so it should limit how the controller learns as
  well as how it acts. The accepted cost is that a weaker decentralised
  result combines seeing less when acting with learning from a noisier
  critic. The text states the global critic as the standard alternative
  that is not used.
- **History.** The second reason used to read "the architecture is its
  window", and the first was framed as the commons contrast, which is no
  longer a research question.
- **Code.** `rl_module.py` feeds one `z_i` to both actor and critic, so
  the critic follows the claim feature of [A32] once that is built.

### [A14] Messages are learned embeddings, part of the policy (Design change)

- **Where.** `sec:pf:controllers` (decentralised policy and
  `tab:information`), `sec:pf:observations` (intro, "Messages from nearby
  agents", `eq:observation`, `tab:observationexample`), `sec:pf:game` (the
  nesting paragraph), `3.Background.tex` ("Precedents for local
  communication"), `sec:method:controllers`, `sec:method:rl`,
  `sec:method:model` (new `eq:message`), `tab:modelparams`,
  `2.Notation.tex`, `references.bib`, and the architecture figure.
- **Change.**
  - The hand-picked message `(d_G(l_i, l_j), eta_j)` is replaced by a
    learned message `xi_j(t) = MSG_theta(h^(L)_{l_j(t)})`, a fully
    connected head over the sender's own final embedding, trained end to
    end through the policy loss, as in CRAMP and PICO. The receiver
    aggregates the messages from its neighbours in `G^A_t` in
    `eq:readout`.
  - Because a learned message depends on `theta`, not only on the state,
    messages move out of the observation. `o_i(t)` now has three pieces
    (field of view, direction, crowding), and messages are a communication
    step inside the decentralised policy. The nesting of the observation
    functions in `sec:pf:game` now holds with no exception.
  - Messages travel one hop of `G^A_t` per timestep. More rounds would
    relay what agents beyond the field of view send and widen the
    decentralised window past `d_obs`.
  - Communication has its own switch (drop the message term), so `L = 0`
    now only removes structural aggregation. This settles the old open
    refinement that one `L = 0` removed both.
  - The forward pass takes all agents of a timestep together. Execution
    stays decentralised.
  - PICO (`li2022pico`) is added to the bibliography and to
    `3.Background.tex`, next to CRAMP. The thesis takes from both the
    learned message content, and keeps who may talk to whom and conflict
    priority fixed, so the only learned element of communication is what
    is sent.
- **Why.** Decided by the author, reasoning in `message_design.md`. The
  network rather than the designer decides what is worth sending, it
  matches CRAMP and PICO, and a failure of communication to help cannot be
  put down to a poorly chosen message. The hand-picked payload also could
  not say which way the sender is heading, which is what RQ5 is about.
- **Reverses.** The [A12] sentence that messages keep `O_i` deterministic
  because they are read from the state.
- **Not yet done.** `slap-mapd-coupling` still builds the hand-picked
  two-number message and batches agents separately. Its message builder
  and the decentralised forward pass need to follow `eq:message`.

### [A15] Per-agent action space as numbered moves (Gap)

- **Where.** `sec:pf:game`, the action-space paragraph, and `tab:posg`'s
  `U_i` row. `2.Notation.tex` gains `d_max`.
- **Change.** `U_i` was the union of every vertex's action set, so it held
  a move toward every vertex in the graph. It is now
  `{wait, move_1, ..., move_{d_max}}`, where `move_k` is the k-th outgoing
  edge of the current vertex in a fixed order and `d_max` is the largest
  out-degree. Moves beyond the current vertex's out-degree are masked,
  leaving exactly `U(v)`. The paragraph explains this in words with an
  example before the equation.
- **Why.** Easier to read, and it is what `eq:mask` in the Method chapter
  already implements (`d_max + 1` logits), so the two chapters now agree.
  The union form did not match the slot-based mask.
- **Order of the moves.** `move_k` needs each vertex's outgoing edges in
  a fixed order, which neither chapter stated. `sec:pf:env` now numbers
  the vertices once, `V = {v_1, ..., v_|V|}`, and the action-space
  paragraph lists each vertex's outgoing neighbours in increasing vertex
  number. The code currently uses the order in which edges were added
  when the graph was built (`graph.py` `legal_actions`, and the
  `spaces.py` docstring says the thesis gave no rule), so it should sort
  by vertex number to match.

### [A17] Per-edge policy head (Design change)

- **Where.** `sec:method:rl` ("Action space and masking"),
  `sec:method:model` (new "Per-edge policy head" paragraph, `eq:edgescore`,
  `fig:edgescore`), `tab:modelparams`, `2.Notation.tex`, `references.bib`.
  New figure source `thesis-progress/scripts/images/edgescore.tex`.
- **Change.** Each move's logit is now computed from the vertex it leads
  to, `logit(move to w) = SCORE_theta(z_i || h_w^(L) || xibar_w(t))`, with
  one small network shared by every edge, and `logit(wait) =
  SCORE^wait_theta(z_i)`. `xibar_w(t)` is the message of the agent
  standing on `w`, zero if `w` is free, and is dropped with communication
  off. The scores go into the move slots by vertex number and are masked
  by `eq:mask`, so the action space `U_i` is unchanged.
- **Why.** On a graph a move has no name of its own. A head reading all
  move logits from `z_i` cannot tell which neighbour is which slot,
  because `eq:msgpass` combines neighbours as an unordered set. Checked:
  van Knippenberg et al. (2021) use a fixed output vector and have the same
  gap, and CRAMP avoids it only because its grid gives fixed directions
  (N, E, S, W). Scoring each candidate and taking a softmax over the
  candidates is the pointer mechanism of Vinyals, Fortunato and Jaitly
  (2015), cited for that idea only. Kool et al. (2019) was considered and
  not cited, since it would suggest a Transformer encoder, which the
  thesis does not use. Placing messages on the sender's vertex ties a
  message to a direction, which the averaged messages in `z_i` could not.
- **Supersedes.** The [A16] decision to keep the fixed-vector head, and
  its caveat about node IDs.
- **Not yet done.** `slap-mapd-coupling`: the policy head, and placing
  messages on the sender's vertex.

### [A18] Future work: attention-based controller parts (Design note)

- **Where.** `6.Conclusion.tex`, new subsection `sec:future`.
- **Change.** One paragraph noting that the encoder, the communication
  step and the per-edge head could each become an attention version
  without changing the formulation, cheapest first (head, then
  communication, then encoder), and that any such change must be made for
  all three learned controllers at once. Cites SePar only. The full plan
  is in `transformer_extension_guide.tex` at the workspace root.

### [A19] The reference planner leaves the formulation, stays as a baseline (Design change)

- **Where.** `2.Introduction.tex`: the opening paragraph, Aim and scope
  item 2, the [A2] paragraph in `sec:pf:controllers`, `tab:information`,
  the objective paragraph of `sec:pf:game`, the paragraph after
  `eq:rqformal`. `4.Implementation.tex`: the section intro,
  `sec:method:overview`, `sec:method:controllers`. Also
  `learning_problem_guide.tex`.
- **Change.** The prioritised planner is no longer part of the problem
  formulation. It is removed from `tab:information` (row and the
  now-redundant "Routing rule" column), from `Pi`, from the factor list
  and from `eq:rqformal`. It stays in the Method chapter as a "Reference
  baseline", reported next to the learned routers under a few main
  conditions (fixed storage, main loads), not across the full factorial
  design. The Introduction's opening paragraph says it is reported as a
  classical reference point outside the main comparison.
- **Why.** Decided by the author. No research question is about the
  planner, and as a fourth member of `Pi` it broke the "three
  architectures that differ only in their window" story and added a fourth
  arm to every factorial condition. It is kept, not removed, because it is
  the only check that the learned controllers are competitive with a
  classical method, and its code already exists.
- **Partly reverses.** [A2] (reference row, routing-rule column, planner in
  `Pi`) and the planner part of [A4].
- **Still to decide.** Exactly which conditions the baseline is reported
  under, once the experiment chapter is written.

### [A20] A simple score for a run, following lifelong MAPD (Design change)

- **Where.** `2.Introduction.tex`: `sec:pf:measures` rewritten, the
  opening paragraph, contribution (iii), the dependent variables, the main
  RQ, RQ1, RQ3 and RQ4, and the [K2] deadline paragraph of `sec:pf:scope`.
  `4.Implementation.tex`: the section intro, `sec:impl:logging` and the new
  `tab:evalparams`. `2.Notation.tex`: the cost group and the scoring group.
  New figure `fig:timeline` (`thesis-progress/scripts/images/timeline.py`).
- **Change.** The weighted criterion `J(F,pi)` (`eq:functional`) and its
  five weights `q` are removed, and so are traffic concentration (`H_T`,
  `C_T`, `E^+_T`, `p_T`, `mu_T`, `eq:entropy`, `eq:concentration`, the [G8]
  convention, `fig:concentration`), movement cost `c_T` (`eq:movementcost`)
  and robustness as a term of the main RQ. The score now has six parts.
  1. Keeping up, `Lambda_T >= f_up * lambda_task` (`eq:throughput`), with
     the backlog `B_t` logged every timestep. A check, applied first.
  2. Mean service time (`eq:meanservice`), the result.
  3. Its split into waiting for an agent, travel and blocked time
     (`eq:split`), which add up to it. `W_T` (`eq:waiting`) is the blocked
     part.
  4. Crowding, the mean of `delta_i(t)` (`eq:crowding`), the congestion
     measure.
  5. Units relocated per storage update (`eq:relocation`), the slow-loop
     cost.
  6. Runtime per timestep (`eq:runtime`).
  The decision problem minimises expected service time subject to keeping
  up. `eq:rqformal` is a paired t-test over seeds, the 95% confidence
  interval of the mean per-seed gain lying above zero.
- **Why.** Decided by the author after the proposals in
  `scoring_proposal/` at the workspace root (versions 2 to 4). The weights
  `q` were never set anywhere, so `eq:rqformal` could not be computed, and
  any choice of weights would have set exchange rates between timesteps,
  cost units, task counts and a fraction. Ma et al. (2017), who define
  lifelong MAPD, judge an algorithm by service time and accept a run only
  if service time stays bounded, which the keep-up check states. Each
  measure is a count or an average, and each source is named. Service
  time, the keep-up condition and runtime come from Ma et al., throughput
  from the pick rate of Krnjaic et al. (2022), and the crowding density
  follows CRAMP, which uses it only in its reward. The split of service
  time, the averaging of crowding and the relocation count are the
  thesis's own. Concentration was dropped because it costs nothing unless
  it causes crowding and blocking, which are measured, and the storage
  rule already guards against it through `K`. Movement cost was dropped
  because the travel part shows the storage effect in the unit of the
  result. Robustness was dropped as a term because none of the papers in
  `thesis-progress/papers/` measures it as a quantity. They report means
  over many runs and vary the load, which `eq:rqformal` and RQ4 do. The
  paired test is possible because the order stream is seeded apart from
  the policy and the environment (`sec:impl:instances`).
- **Supersedes.** [G7] in part (`W_T` stays, as the blocked part of
  service time), [G8], and the objective part of [A4].
- **Still to decide.** `f_up`, the evaluation horizon `T` and the number
  of evaluation seeds (`tab:evalparams`).

### [A7] Section-based assignment in `tab:information` (Error)

- **Where.** `tab:information`, Section-based row, and the zone sentence
  before `eq:partition`.
- **Change.** Assignment for the section-based arm now reads "global state
  (held fixed across arms)", like the decentralised row. The zone sentence
  no longer says tasks are handed across the boundary.
- **Why.** The table said section-based assignment conditions on
  zone-local state, but the Method chapter realises assignment as one
  global greedy rule shared by all controllers, and the text says only
  routing differs. The table was the inconsistent side. This error
  existed before the GCN change.

### [A22] Hearing is one way in the communication graph (Error)

- **Where.** `sec:pf:observations`, the paragraph before `eq:commgraph`
  and the sentence after it. `tab:notation`, the `G^A_t` row.
- **Change.** The text now says an agent hears every agent inside its own
  field of view, and that on the directed graph hearing is one way. An
  edge `(a_i,a_j)` means `a_i` hears `a_j`.
- **Why.** The text said "each lies inside the other's field of view",
  but `eq:commgraph` tests one direction only, `eq:readout` aggregates over
  exactly those edges, and `communication_neighbours` in
  `slap-mapd-coupling` does the same. Three places agreed, so the
  sentence changed. (The code still takes a separate `communication_radius`
  instead of `d_obs`. Open item below.)

### [A23] The learning problem explained in words first (Clarity)

- **Where.** `sec:pf:game`, the opening up to `tab:posg`, the caption of
  `tab:posg`, and the paragraph on the assignment rule and conflict
  resolution.
- **Change.** The eight elements of the game are named in words before
  `eq:posg`. Two new paragraphs separate the policy (what each agent
  tries to do, a probability over its legal actions) from the transition
  kernel (the rule that turns state and joint action into the next state).
  The reward's domain now reads `U_1 x ... x U_m` instead of the undefined
  `U^m`.
- **Why.** The validation report flagged `U^m` as undefined and the
  section as equation-led. A citation for the POSG definition is still
  missing (`% TODO` in the text).

---

## Method (`4.Implementation.tex`)

### [A5] Controller realisations and overview (Design change, revised 2026-10-16 by [A32])

- **Where.** Section intro, `sec:method:overview`,
  `sec:method:controllers`, and the opening of `sec:method:rl`.
- **Change.**
  - Overview counts four controllers (three learned, one reference).
  - "Stages 2--3" becomes "stage 3". Stage 2 (assignment) is shared, so it
    never changes with the controller. This also matches the caption of
    `fig:methodloop`.
  - The reference router is Token Passing ([A28]).
  - **Centralised** is `π^cen_θ`, one network over all movable vertices,
    run once for each agent in priority order. Each run sees the agent's
    own `η_i` and the vertices the earlier agents have chosen, and its
    drawn move becomes part of what the next agent sees. A timestep takes
    `m` runs, so runtime grows with the fleet. Conflict resolution never
    overrides a centralised agent, so the override term of `eq:reward` is
    always zero for it. The text no longer calls this Knippenberg's
    centralised setup.
  - **Full-view setting** ([A32]). The decentralised router with every
    movable vertex in view and the pooled readout, each agent choosing
    alone on its own reward. It separates seeing more from choosing
    together with a shared reward. It runs under a few main conditions
    only and is not in `Π`.
  - The closing paragraph says the three learned routers share the encoder
    family, the masks, the reward, the training procedure and the budget,
    and differ in which agents choose together, so a difference in results
    is a difference in how many agents one decision covers.
  - `sec:method:rl` says the four RL components are reused on the larger
    graph (`V_mov`, or `Y_q ∪ H_q`), with two additions, the claim feature
    in `eq:features` and the claim mask `eq:claimmask`.
- **Why.** Realises [A2] and [A3].
- **History.** The centralised encoder ran once per timestep on all of `G`
  (first version), then once per agent ([A29]), and now once per agent in
  priority order with the earlier choices ([A32]). The closing paragraph
  said the routers "differ only in the graph the encoder runs on".

### [A6] Section-based boundary rule: ownership plus halo (Design change, revised 2026-10-16 by [A32])

- **Where.** `sec:method:controllers`, Section-based paragraph. New label
  `eq:halo`.
- **Change.**
  - **Ownership.** Zone `Y_q` owns the agents with `ℓ_i(t) ∈ Y_q` and runs
    the network once for each of them in priority order, as the
    centralised router does over the whole graph ([A32]).
  - **Halo.** Its network runs on `Y_q ∪ H_q`, where
    `H_q = { v ∉ Y_q : d_G(w,v) ≤ d_obs for some w ∈ Y_q }`. Halo vertices
    carry role and occupancy features, but no heads and no loss. The halo
    *is* the boundary protocol of `tab:information`.
  - **Other zones' agents.** A zone does not know their choices, so an
    agent treats every occupied halo vertex as a vertex whose agent has not
    chosen yet and does not move onto it ([A32]).
  - **Handover.** Ownership passes to the next zone on the timestep an
    agent enters it. Weights are shared across zones, so handover changes
    context, not policy.
  - **Cross-boundary conflicts.** Zones run in parallel. Two zones may
    still send agents onto the same empty vertex at the boundary, and the
    existing conflict-resolution operator removes these, as everywhere
    else.
  - **Nesting.** With `p = 1` the halo is empty and `π^sec_θ = π^cen_θ`.
- **Why.** The old rule ("yield at the boundary to whichever zone has
  fewer active agents") compared planned routes. A learned policy acts one
  step at a time and produces no route to compare. The halo is the
  standard way to run a GNN on a partitioned graph.
  - Tying its depth to `d_obs` adds no new parameter.
  - It matches the formulation's statement that a section-based field of
    view is not cut off at the zone boundary, so `δ_i(t)` means the same
    thing under every architecture.
  - The conflict-resolution operator is part of the environment, not a
    controller's information (`sec:pf:agents`), so using it at boundaries
    does not widen the section-based window.
  - The `p = 1` property makes centralised, section-based and
    decentralised a continuum in how many agents one decision covers. It
    used to read "in how much each controller sees", before [A32].
  - η_i is computed from `d_G` on the whole graph, so a boundary agent
    still knows which way a goal in another zone lies. That is the agent's
    own task information, as for the decentralised arm.
- **Rejected alternatives.** Zones exchanging embeddings (that is
  communication and would blur into RQ5). Overlapping zones with both
  proposing actions (needs an arbiter and duplicate heads).
- **Noted variant, not adopted (2026-09-30).** Halo plus learned messages
  from the agents standing in the halo, the [A14] message head applied
  across the zone edge. It would keep the halo, so the boundary protocol
  and the meaning of `delta_i(t)` at the boundary are unchanged, and add a
  learned channel on top. Not adopted because it makes the section-based
  window depend on `theta`, moves it toward the centralised one, and mixes
  a communication effect into the section-based results that RQ5 is meant
  to isolate. Replacing the halo by messages alone was ruled out, since
  boundary crowding counts need the halo's occupancy.

### [A9] Training: equal budget and credit (Design change, credit decided 2026-10-16 by [A32])

- **Where.** `sec:method:training`, `eq:credit`, and `tab:trainparams`.
- **Change.**
  - Each learned router is trained separately under the same PPO procedure
    with the same environment-step budget, and both training regimes
    (under `F_fix` only, and matched) apply to each.
  - One environment step is one timestep of the warehouse, however many
    agents choose within it.
  - Each agent's choice is one training sample with its own value
    estimate, credited with `eq:credit`, the mean reward of the agents that
    chose together with it at that timestep. These are the whole fleet for
    the centralised router, the agents in the same zone at `t` for the
    section-based router, and the agent alone for the decentralised router
    and the full-view setting.
  - The credit row of `tab:trainparams` is gone. The budget row says "one
    per timestep".
- **Why.** An equal budget keeps the comparison about the controller, not
  training effort. Counting a timestep as one step means the centralised
  arm's `m` network runs per timestep show as runtime and training time,
  not as extra experience. Knippenberg's 24-hour wall-clock budget mixes
  compute speed with learning, and the step budget keeps the two apart.
  Credit follows the agents that choose together, because they act as one
  decision-maker.
- **History.** The credit choice was left TBD as the lever behind the
  commons contrast. The commons question is no longer part of the study.
- **Open.** Each agent's choice is its own PPO sample with its own ratio.
  Updating on the whole joint action of one decision is the alternative.
  To be settled in the code, not stated in the thesis yet.

### [A10] Computational cost reporting (Design change)

- **Where.** `sec:impl:cost`.
- **Change.** Training and inference time are reported for each of the
  three learned controllers. The planner has no training cost, and its
  planning time per decision is the comparison point for inference time.

### [A11] Model figure (Gap)

- **Where.** `fig:architecture` in `sec:method:model`. Applied to **both**
  `4.Implementation.tex` and `4.Implementation_gcn.tex`, because the
  decentralised model is unchanged by the GCN decision.
- **Change.** Replaced the `\fbox` placeholder with
  `Images/architecture.pdf`. It is adapted from Knippenberg's Figure 3,
  with the message-passing block expanded (local subgraph, `Q` rounds,
  readout `z_i`, FC + ReLU, masked softmax and value head), agents
  `1..m` with shared θ, observations `o_i(t)` and rewards `R_i(t-1)`, and
  conflict resolution before the environment.
- **Source.** `thesis-progress/scripts/images/architecture.tex`.

### [A24] One definition of the blocked indicator (Error)

- **Where.** `sec:method:rl` (the override-flag sentences after
  `eq:reward`), `sec:method:resolution` (the paragraph on the override
  flag), `sec:impl:logging`.
- **Change.** The Method now follows `eq:split` in the Introduction.
  `omega_j(t)` is 1 when the serving agent stands still, either by a chosen
  wait or by an override. The override flag is one of the two inputs to
  it, and alone it is the reward's override indicator.
- **Why.** The Method said the override flag "defines" `omega_j(t)`,
  which would leave chosen waits out of blocked time and break the
  three-part split of service time. The author confirmed the Introduction
  is the intended definition.

---

### [A25] Field of view is measured by travel cost, not hops (Error)

- **Where.** `sec:pf:env` (the field-of-view paragraph and
  `eq:localsubgraph`), `eq:congestion` (one sentence before it),
  `sec:pf:observations` (the field-of-view subsection, the "anything past"
  sentence, `eq:commgraph`, `tab:observationexample`), `eq:halo` and the
  `d_obs` row of the parameter table in the Method, and `tab:notation`
  (the `d^hop_G` row is removed, rows for `H_q`, `d_obs`, `V_i^(d_obs)` and
  `G^A_t` reworded).
- **Change.** The field of view, the halo, the congestion feature and the
  communication graph are bounded by the travel cost `d_G`. `d^hop_G` is
  gone. `d_obs` is a positive real in the unit of edge cost, not an
  integer hop count. Hearing stays one way, with the distance taken from
  the listener's position to the sender's. The value of `d_obs` stays TBD.
  Replaces the hop count of [A21].
- **Why.** An edge's cost is its length. With every cost equal to 1 the
  world behaves like a lattice, and an edge of cost 5 behaves like five
  cells, so how far an agent sees or hears must depend on edge cost. The
  hop count of [A21] came from a misunderstanding of one word. The code
  already uses the cost distance.

### [A26] Storage estimates cover one storage period, per step (Design change)

- **Where.** `sec:pf:storage` (new paragraph and `eq:estimates` after the
  causality sentence of `eq:storageupdate`), the "steady pattern" paragraph
  in `sec:pf:coupling` (two-timescale consequence), the `W_T` versus
  `\hat w_t(e)` paragraph in the service-time section, the storage ladder
  in the Method (new paragraph after `eq:storagegreedy`), and the
  `\hat\rho`, `\hat\mu`, `\hat w` rows of `tab:notation`.
- **Change.** The three estimates are computed over a tumbling window equal
  to the storage period. At an update an estimate covers only the steps
  since the previous update, and the next window starts fresh. They are
  per step (a count divided by the number of steps), so their size does not
  depend on `Delta`. If no order was released in the window, for example
  before the first update, the update is skipped and the placement stays.
  `\hat w_t(e)` is described as a forecast from past data only, not as
  looking ahead.
- **Why.** A short fixed window matches what the thesis already says about
  traffic settling between updates and adds no new parameter. Per step
  units keep `beta` comparable across the sweep of `Delta`. Skipping an
  empty first update avoids relocating stock on no evidence.
- **Open.** Which edge a wait is charged to is not decided. The thesis
  still says "attributed to an edge or its downstream contention point"
  (`sec:pf:storage`, the sentence after `eq:storageupdate`) and
  `eq:estimates` says "waits attributed to `e`".

### [A27] The message is the sender's embedding, with no message head (Design change)

- **Where.** `sec:method:model` (`eq:message` and the paragraph after
  `eq:readout`), `tab:modelparams` (the message-width row is gone) and the
  `\xi_j(t)` row of `2.Notation.tex`.
- **Change.** `xi_j(t) = h^(L)_{l_j(t)}` replaces
  `MSG_theta(h^(L)_{l_j(t)})`. A message is the sender's own final-layer
  embedding, sent as it is, with the width of that embedding (the hidden
  width, or the raw vertex features at `L = 0`). Messages are still trained
  end to end, because the receiver's loss reaches the sender's embedding
  through the shared weights.
- **Why.** The readout takes a mean of the messages and feeds it to a
  linear layer. A plain linear message head in front of that adds only a
  narrowing step and an undecided width, so it is dropped. Sharing the
  embedding follows CRAMP (check its Figure 2, "Local broadcasting"). Chosen
  with the L2 design in `fix_prs_plan.md` ("L2a and L2b design"), which also
  rejected storing the sender's embedding in the sample (it needs RLlib
  connectors) in favour of carrying the senders' views in the receiver's
  sample.
- **Code.** L2b (`fix/learned-messages`).
- **Open.** Both citations after "as in" in the new paragraph should be
  checked against the sources. PICO uses a message head, and CRAMP may
  share the encoder vector directly.

### [A28] Deadlock in dead-end corridors, Token Passing as the baseline (Design change, thesis text edited 2026-10-13)

- **Where.** `4.Implementation.tex`, the "Reference baseline" paragraph and
  the sentence on the shared assignment above it, and `2.Introduction.tex`,
  the well-formedness paragraphs in `sec:pf:agents` (`fig:wellformed`). All
  four places carry a `% [A28]` tag.
- **What the edit says (2026-10-13).**
  - The reference baseline is Token Passing. It chooses its own tasks and
    does not use the assignment rule, so the sentence saying the reference
    planner shares the assignment is removed. Prioritised A\* is not
    described in the thesis. It stays in the code as a second reference.
  - Agents ask for the token in order of agent index. "Closest" is the
    number of moves. A planned path treats a vertex as taken from one step
    before another agent arrives on it until one step after it leaves, so
    conflict resolution never has to change a plan. Ma et al. allow agents
    to follow each other and conflict resolution here does not.
  - The well-formedness paragraph names Token Passing as the one baseline
    (the mention of the centralised MAPD baseline is gone), defines a
    non-task endpoint as a vertex of $V_{\mathrm{ep}}$ in neither
    $V_{\mathrm{str}}$ nor $V_{\mathrm{del}}$, and says the guarantee
    depends on the baseline's task rule and planning, that it means no
    deadlock, and that it says nothing about how the backlog develops.
  - Condition a) of Ma et al.'s Definition 1, a finite number of tasks, is
    left out on purpose. It is a property of the order stream, not of the
    instance. Well-formedness is required of every instance as an
    assumption. In the paper it is a sufficient condition, so the text does
    not call it necessary for solvability.
  - Open in the code, not in the text. `check_well_formedness` counts
    $V_{\mathrm{ep}} \cup V_{\mathrm{str}} \cup V_{\mathrm{del}}$ against
    $m$, and the environment needs $m$ vertices in $V_{\mathrm{ep}}$ to
    place the agents. The text now says non-task endpoints, so the
    validator should count those.
- **What was found (2026-10-13).** On the example 04 instance (seed 42,
  `slap-mapd-coupling` at `0c7b08b`) delivery vertex 22 has one exit,
  vertex 21, at the end of a one-lane corridor (19, 20, 21, 22). An agent
  rests at 22 after delivering and needs 21 to leave, while another agent
  arrives at 21 to deliver to 22. Swapping places is forbidden by the swap
  rule, and conflict resolution only turns a conflicting move into a wait,
  so neither ever moves again.
  - Reference planner: 12 tasks complete by t = 84 of 2000, none after,
    and every agent stands still for about 1,980 steps.
  - Learned policy after only 7 PPO iterations: 166, 25 and 26 tasks in
    three evaluation episodes. In the two low episodes all agents ended in
    the corridor.
  - The instance passes the well-formedness check, because a dead end is
    never on the route between two other endpoints.
- **Cause in the planner.** Prioritised A\* plans the earliest-assigned
  agent first and treats a lower-priority agent's resting vertex as free.
  The lower-priority agent then finds every way out crossing the reserved
  route, waits, and the whole thing is replanned from scratch every tick
  with the same result. Nothing makes an agent back off.
- **Decision (author, 2026-10-13).** The reference baseline is Token Passing
  (Ma et al.), not prioritised A\*. The well-formedness assumption exists
  for its guarantee, and `2.Introduction.tex` already calls it a baseline.
  The Method paragraph must be rewritten to match. For now the thesis text
  names one baseline, Token Passing, and does not describe prioritised A\*.
- **Proposed for the three learned arms (not yet confirmed).** No change to
  the arms, the shared assignment rule or conflict resolution for now.
  The thesis already says a run that does not keep up is reported as such
  (`eq:throughput`). First measure how often a trained policy ends in a
  jam, as a stall rate per arm over the evaluation seeds, from the episode
  trace. The 7-iteration result says little about a trained policy, and the
  reward already charges `n_blocked` every step. If trained policies still
  jam often, choose between two fixes, trying the first:
  1. Tighten the instance assumption so that no storage or delivery vertex
     sits in a dead-end corridor (a generator check and a sentence in the
     well-formedness paragraph). It applies equally to every arm and
     touches no decision logic, but it only reduces the problem, since
     head-on agents in any one-lane corridor can still jam.
  2. Add Token Passing's task rule to the shared assignment, so a task is
     handed out only if its pickup and delivery vertices are not another
     agent's goal. Fair to every arm, but it changes `eq:assignmentrule`.
  Undecided: ending a training episode early on a stall, since a jammed
  episode wastes the rest of its 2000 steps on stuck agents. It is a
  training rule the thesis does not have, and it needs a threshold for how
  many steps count as a stall (the study value is TBD, no default). The
  trace command uses 50 as a display setting (`DEFAULT_DEAD_AFTER`), about
  3.5 times the longest healthy still run measured so far, 14 steps, which is
  one episode of a barely trained policy. The stall is defined as
  the whole fleet standing still (no agent changing vertex, overridden or
  chosen wait alike) for N steps in a row while a task is active. The
  per-agent version, an agent holding a task that has not moved for N
  steps, fires earlier and may be better. N must exceed the longest still
  run in healthy trained episodes, measured in B20. Measured so far, the
  planner jams for good (about 1900 steps) while a sampled policy recovers
  from stretches of 94 and 223 steps, so a small N would cut runs that
  recover. In evaluation it is only a flag in the trace, never a stop.
  It could also make a jam
  cheaper, because the override penalty stops being charged once the
  episode is cut. If chosen, it should truncate and bootstrap, not
  terminate, apply to training only, and get a sentence in
  `sec:method:training`. Measure the stall rate in training first.
- **Why.** The study compares learned arms that differ only in their
  window. Giving a controller Token Passing logic would make it a planner
  and remove that contrast. The guarantee of Token Passing comes from how it
  plans and assigns, not from the instance property alone, which the
  well-formedness paragraph already says.
- **Open.**
  - Whether Token Passing runs on its own task selection or on the shared
    assignment. Its guarantee needs its own rule, so the planner would have
    to take over stage 2 of the loop for that run.
  - Whether prioritised A\* stays in the code as a second reference. The
    thesis text names one baseline for now, so this does not hold up the
    thesis edit.
  - Noticed while reading, not part of this change: the proof in
    `sec:method:resolution` that a wait is always feasible does not hold
    for a higher-priority agent moving into a lower-priority agent's vertex.
    The code works around it with a current-vertex reservation and says so
    in the `conflict_resolution.py` docstring.
- **Code.** Specs B15 to B20 and D2 in `fix_prs_plan.md` (workspace root).

### [A29] The wider routers: one pass per agent, a pooled readout, and a window that is never truncated (Design change, thesis text edited 2026-10-13, revised 2026-10-16 by [A32])

**Revision note ([A32]).** The per-agent pass, the pooled readout and the
padding cap all stay. Three things changed. The passes now run in priority
order, and each sees the vertices the earlier agents have chosen. The
single shared pass is rejected because no agent would see another's
choice, not because it replaces the vertex features. The credit is no
longer open (`eq:credit`). The arm this entry describes, a per-agent pass
over the whole graph with independent choices, is kept as the full-view
setting. The text below is the 2026-10-13 entry, and the points it gets
wrong under [A32] are marked.

- **Where.** `4.Implementation.tex`, the [A8] paragraph in `sec:method:model`
  (replaced), `tab:modelparams` (the two [A8] rows replaced and two rows
  added), the centralised paragraph in `sec:method:controllers`, and the
  visible vertex set in `sec:method:rl`. `2.Notation.tex` gets one row and
  `styles/eqnames.tex` gets `eq:pooledreadout`. The places carry a `% [A29]`
  tag.
- **What the edit says.**
  - Each agent runs the network on its own copy of the window, with its own
    η_i in the vertex features and shared weights. This is the first option
    of [A8]. A single pass with each agent's task marked at the vertex it
    occupies is named and not used, because it replaces the vertex features.
  - The centralised and section-based readouts add the mean of the
    final-layer embeddings over the vertices the router owns, all movable
    vertices for the centralised router and the zone for the section-based
    router.
    The halo is left out. The decentralised readout has no such term. The
    pooled term sits between the own embedding and δ_i(t), a placement the
    code makes and the text now states (`eq:pooledreadout`).
  - The centralised window is all movable vertices, not all of V, so the
    sentence in `sec:method:rl` now says V_mov.
  - The sentence that said the encoder runs once per timestep on G now says it
    runs on G for each agent, and the sentence that said agents share one
    graph pass is gone.
  - New `tab:modelparams` rows: the padding cap (set to the largest window so
    that none is truncated) and the number of zones p (TBD, sweep). The
    pooling row says "none" is an ablation.
- **Why.** The study compares learned arms that differ only in their window
  (no longer true under [A32]).
  Without pooling a window larger than L hops adds nothing, so the
  centralised arm would carry the same information as a decentralised arm with
  no messages. One pass per agent keeps `eq:features` as written. The cost
  was measured in the code (spike 0B in `L4_design.md`): the whole-graph
  window costs about 1.1 to 2.5 times the example 04 field of view per
  rollout step and 3.3 to 4.7 times per training minibatch, and about 1.5
  times an untruncated field of view. Each arm pools over its own space so
  that the pooled term follows the window and adds no other difference.
- **Open.**
  - The zone rule. The thesis defines the zone partition (`eq:partition`)
    and not how zones are drawn. The code draws blocks of consecutive aisles
    as equal as possible (design choice, no citation), and the thesis has no
    sentence for it yet.
  - Mean pooling is a plausible choice and has not been tested for
    learning. A sum or a max would behave differently, and a mean dilutes a
    local signal in a large graph. The `none` setting is kept as an ablation.
  - The credit signal of [A9] stays TBD. The code supports both options and
    has no default. Decided by [A32], `eq:credit`. The code default is to be
    set when the controllers are rebuilt.
  - Example 04 truncated its field of view at 12 nodes while most were
    larger. The code now raises when a window exceeds the cap (decision 15
    of `thesis-progress/decisions/decision_log.md`), and the examples are being changed to set the
    cap from the graph.
- **Code.** `L4_design.md` and `L4_agent_plans/` (workspace root). Packages
  B1 (zones by aisle), B2 (the window), B3 (pooling).

### [A30] A standing-still step costs `c_wait` in the reward (Design change, thesis text edited 2026-10-14)

- **Where.** `4.Implementation.tex`, `eq:reward` and the paragraph after it in
  the Reward paragraph, one row in `tab:rlparams`, and the sentence at the end
  of `sec:method:training`. `2.Notation.tex`, the `c_wait` row. The places
  carry a `% [A30]` tag.
- **What the edit says.**
  - `eq:reward` gets a fifth term, `- c_wait * omega_i(t)`. `omega_i(t)` is
    the blocked indicator of `eq:split` for the task agent i serves, and 0
    for an idle agent, so a parked free agent pays nothing.
  - A chosen wait and an override both cost `c_wait`, and an override also
    costs `n_blocked`. Yielding is therefore never dearer than being
    overridden.
  - The shaping term and `c_wait` are in the units of an edge cost, so the
    policy weighs a step of waiting against a step away from the target. The
    wait term is not shaping, as the congestion term is not.
  - `tab:rlparams` gets `c_wait` = 0.1, below the cheapest edge (0.5 in the
    example instance). The sentence at the end of `sec:method:training`
    now says `c_wait` is a reward weight reported with the training
    configuration, where it used to point at a footnote.
  - The `% [A24]` sentence that said an override is one of two ways to stand
    still moved into this paragraph, where the same fact is now stated through
    `omega_i(t)`. The `[A24]` tags in the logging text are unchanged.
- **Why.** `c_wait` was defined (`eq:onestepcost`) and nothing read it, so the
  sentence that it decides whether an agent yields or detours was not true
  of any result (issue #147). With a flat penalty on chosen waits alone, a
  forced stop would have been cheaper than yielding, because an override
  costs `n_blocked` = 0.5. Counting every standing-still step of a serving agent
  fixes that order. The trained arms stand still in about 4 to 15% of their
  steps (waited plus overridden), so at 0.1 the term is of the order of the
  override term and well below shaping and delivery. That is measured on the
  fixed-storage runs of 2026-10-14 and inferred for the new reward.
- **Open.**
  - 0.1 is a starting value. Whether the wait term changes behaviour, or
    only adds noise, is not known until the retrained arms are compared with
    the old ones.
  - Token Passing still minimises timesteps and does not price a wait at
    `c_wait`. The thesis says so in the Reference baseline paragraph, and
    that choice is not changed here.
- **Code.** `environment/reward_function.py` needs the term, a
  `wait_cost` argument and a fifth key in the logged reward terms, and
  example 04 sets `WAIT_COST` to 0.1. Not done yet.

### [A31] Keep-up threshold, horizon and load levels (Thesis values set 2026-10-14)

- **Where.** `4.Implementation.tex`, `tab:evalparams` (values, one new row)
  and the paragraph after it. `2.Introduction.tex`, the "Keeping up"
  paragraph after `eq:throughput`. The places carry a `% [A31]` tag.
- **What the edit says.** `f_up` = 0.8, `T` = 630 and the load levels
  `lambda_task` = 0.15, 0.25, 0.3 and 0.4 tasks per step. The paragraph says
  where they come from, a Token Passing pilot on the example instance with
  three agents, and that they are set again when the fleet or the instance
  changes. The Keeping up paragraph says arrivals are random and tasks under
  way at the horizon do not count as finished, so `f_up` is below 1.
- **Why (measured, `slap-mapd-coupling` sweep of 2026-10-14, 6 seeds).**
  Token Passing finishes about 0.3 tasks per step at most. `eq:throughput` divides by
  the nominal `lambda_task`, but the tasks released vary by run (85 to 108
  against a nominal 94 at 0.15). At `f_up` = 0.9 Token Passing failed 2 of 6
  healthy seeds at 0.15 and 3 of 6 at 0.25. At 0.8 it passes 6 of 6 at 0.15,
  0.25 and 0.3 and 0 of 6 at 0.4, so the threshold sits where the fleet
  stops keeping up. The learned arms, trained at 0.15, pass 6 of 6 at 0.15
  and mostly fail at 0.25, so one policy per load level is needed (issue
  #146).
- **Open.**
  - The alternative, dividing by the tasks actually released, would remove
    the arrival noise from the check. It changes `eq:throughput` and is not
    adopted.
  - The values rest on one instance, three agents and 6 seeds. The training
    regime (one policy per load level or one policy at every load) and the
    rollout length, which now equals `T`, are still open in
    `tab:trainparams`.
- **Code.** `keep_up_threshold` is still unset in the examples. Setting it
  to 0.8 in examples 04 and 05 is not done yet.

### [A32] Real centralised and section-based controllers (Design change, thesis text edited from 2026-10-16, in progress)

- **Where.** So far `2.Introduction.tex`, the overview paragraph, the
  controller factor in `sec:pd-aim-and-scope` and RQ2. `5.Experiments.tex`,
  the RQ2 results placeholder and the "What deciding together changes"
  discussion placeholder. `sec:pf:controllers`, the joint action sentence,
  `tab:information` (new column "One decision covers"),
  `eq:centralisedpolicy`, `eq:sectionpolicy`, the collision rule and the
  critic reason. `2.Notation.tex`, the `u_{\prec i}(t)` row. The places
  carry a `% [A32]` tag. `sec:pf:game`, the cycle paragraph, the policy
  paragraph, the paragraph after `eq:obsfunction` (the controllers differ
  in what an agent observes and in which agents choose together), the
  nested observations paragraph and the credit paragraph (credit follows
  the agents that choose together). `eq:posg` and `eq:obsfunction` are
  unchanged, since earlier agents' choices are made inside the policy and
  are not part of the state. `4.Implementation.tex`,
  `sec:method:controllers`, the centralised and section-based paragraphs
  (one run per agent in priority order, occupied halo vertices are not
  entered, zones in parallel), a new "Full-view setting" paragraph and the
  closing paragraph. The false claim that the centralised router is
  Knippenberg's centralised setup is gone. The override term of
  `eq:reward` is always zero for a centralised agent. `sec:method:rl`, the
  opening paragraph, a fourth entry in `eq:features` (vertex chosen by an
  earlier agent, set `V_{\prec i}(t)`, empty for the decentralised router),
  the claim mask `eq:claimmask` added to `eq:mask`. `sec:method:model`, the
  per-agent copy paragraph (runs follow the priority order), one sentence
  on why the pooled readout stays, the critic paragraph, two rows of
  `tab:modelparams`. `2.Notation.tex`, rows for `V_{\prec i}(t)` and
  `M^{\prec}_i`. `styles/eqnames.tex`, `eq:claimmask`.
  `sec:method:training`, one environment step is one timestep, and the
  open credit choice is replaced by the credit `eq:credit`, the mean reward
  of the agents that choose together. The credit row of `tab:trainparams`
  is gone. `2.Notation.tex`, the `A_i(t)`, `bar R_i(t)` row.
  `styles/eqnames.tex`, `eq:credit`. Chapter text done 2026-10-16.
  - The full-view comparison separates seeing more from choosing together
    with a shared reward, since a full-view agent is credited with its own
    reward. A fourth setting to split choosing together from the shared
    reward is not added.
- **What the edit says.**
  - The controllers differ in how many agents one decision covers, the whole
    fleet, one zone or a single agent, and what each sees follows from that.
    They no longer "differ only in the information they condition on".
  - RQ2 asks how the coupling effect differs between controllers that differ
    in how many agents one decision covers. Its results placeholder reports
    mean runtime `kappa_T` next to the gain.
  - The discussion uses the full-view setting (the decentralised controller
    with the whole graph in view) to tell seeing more apart from deciding
    together.
  - The overview paragraph names Token Passing as the reference baseline. It
    still said "prioritised planner", which `[A28]` had replaced.
- **Why.** The arms as built after `[A3]` and `[A29]` are one per-robot policy
  with a wider window, sampled independently, so the centralised arm is the
  decentralised arm with a large view (Knippenberg's multi-agent setup, not
  his single-agent one). The design decided with the author is in
  `thesis-progress/decisions/done/real_centralised_design.md`, Part 3.
  - Centralised. Agents decide one at a time in the episode priority order,
    each seeing the vertices earlier agents have claimed this timestep. The
    policy is the chain rule over agents, so it can represent any joint
    distribution at a cost linear in `m`.
  - Section-based. The same per zone on the zone plus halo, zones in
    parallel, cross-zone clashes to conflict resolution.
  - An agent may enter an occupied vertex only if its agent has already
    decided to leave it, so a unit never produces a clash.
  - Credit is the unit's mean reward. The credit row of `tab:trainparams`
    goes.
  - The training budget stays in environment steps. Runtime `kappa_T` is
    where the cost of deciding for more agents shows.
  - The original "which architecture degrades slowest" question and the
    commons question are not used.
- **Open.**
  - Citations for policies that choose agents' actions one after another
    (Wen et al. 2022, Fu et al. 2022), not yet verified.
  - The chain-rule sentence after `eq:centralisedpolicy` says any joint
    distribution can be written as the product. The network sees only
    occupancy and an unlabelled set of chosen vertices, within L hops plus
    the pooled readout, and only its own target. A sentence saying so was
    added on 2026-10-16.
  - First in the priority order means choosing first, not right of way. An
    earlier agent may not enter the vertex of a later agent that has not
    chosen, so in a corridor the later agent is the one that steps aside.
    A sentence after "prioritised planning one timestep ahead" was added on
    2026-10-16.
  - The fleet size RQ2 is run at. Decided by the author later on
    2026-10-16, not yet in the thesis: the first result uses a generated
    warehouse with 8 agents and 94 vertices (9 aisles, 3 zones), at load
    0.3, which is an overload there (Token Passing finishes 0.26 to 0.27).
    `sec:impl:instances` and `tab:evalparams` still need the wording
    (`thesis-progress/archive/workspace/ROADMAP.md`, Milestone 1).
  - Resolved. RLlib's turn-based multi-agent environment supports the
    sub-steps (step 0 spike of `real_controllers_plan.md`, 2026-10-16).
  - `[A1]`, `[A2]`, `[A3]`, `[A4]`, `[A5]`, `[A6]`, `[A8]`, `[A9]`, `[A12]`,
    `[A13]` and `[A29]` rewritten to match on 2026-10-16. The two `[A4]`
    sentences (the loop sentence and the first factor after
    `eq:rqformal`) and `3.Background.tex` ("the same three controllers of
    `tab:information`") were brought into line the same day.
- **Code.** Plan in `real_controllers_plan.md` at the workspace root.
  Every step merged into `main` on 2026-10-16 (#161 claim mask, #162 claim
  feature, #163 credit and full-view setting, #164 turn-based adapter, #165
  budget per timestep and the seed fix), then #166 (evaluation through
  turns) and #167 (configs and docs). Checkpoints from before #162 no longer load,
  since the vertex features grew from 6 to 7 entries.

### [A34] Skewed demand that drifts (Design change, thesis text edited 2026-10-17)

- **Where.** `2.Introduction.tex`, `sec:pf:tasks`, after `P_ord` is named.
  `4.Implementation.tex`, `sec:impl:instances` (three paragraphs) and two
  rows of `tab:evalparams`. The places carry a `% [A34]` tag.
- **What the edit says.** Popularity is skewed and changes over time, and
  the storage layer only sees the orders. In the realisation each order asks
  for one SKU, the SKU in rank r is asked for in proportion to 1/(r+1) (Zipf,
  skew 1), and the ranking moves five places every 200 steps. Pickup and
  delivery are drawn as before. The draw uses the same random numbers
  whatever is in stock, so the orders are identical under every controller
  and storage rule. No new symbols, since the values are fixed.
- **Why (measured, demand probe of 2026-10-17,
  `thesis-progress/decisions/done/demand_probe_2026-10-17.md`).** Uniform demand
  gives adaptive storage nothing to gain, so RQ1 was empty
  (`thesis-progress/decisions/decision_log.md` #1). With a fixed skew the demand rule gained almost
  nothing over a good starting stock. With the drift, Token Passing under
  fixed storage lost about 15% throughput and the demand rule won most of it
  back, and at load 0.3 service time fell by 27% (Token Passing) and 44% to
  59% (the night's decentralised policies).
- **Open.** The values come from one instance, one planner and two policies
  trained under uniform demand. A sweep of the skew and the drift is not
  planned yet.
- **Code.** PR A of `adaptive_storage_impl_plan.md` (workspace root), in
  progress.

### [A35] Starting stock from expected demand, in blocks (Design change, thesis text edited 2026-10-17)

- **Where.** `4.Implementation.tex`, `sec:impl:instances`, after the [A34]
  paragraphs. Tagged `% [A35]`.
- **What the edit says.** Every storage rule starts from the same `x_0`,
  computed once from the popularity at t = 0. Storage vertices are ordered by
  mean distance to the delivery vertices, and the most popular SKUs fill the
  nearest vertex, ceil(|K| / |V_str|) SKUs per vertex, then the next.
- **Why.** A random start makes fixed storage a weak baseline (#95). In the
  probe the block placement beat one popular SKU per vertex under fixed
  storage (0.443 against 0.391 throughput with 100 SKUs). The mean distance
  is used because an order picks its delivery vertex uniformly.
- **Open.** `F_dem` and `F_cng` still rank storage vertices by the nearest
  delivery vertex (`thesis-progress/decisions/decision_log.md` #9, decided to stay until the
  congestion rule is settled).
- **Code.** PR B of `adaptive_storage_impl_plan.md`.

### [A36] How a wait is attributed to an edge (Gap, thesis text edited 2026-10-17)

- **Where.** `4.Implementation.tex`, `sec:method:storage`, after the [A26]
  paragraph. Tagged `% [A36]`.
- **What the edit says.** Whenever the agent serving a task stands still,
  one wait is counted on the next edge of its shortest route to its current
  goal, whether it chose to wait or was overridden. No wait for an agent
  without a task or at its goal.
- **Why.** `eq:estimates` only said "waits attributed to e"
  (`thesis-progress/decisions/decision_log.md` #21). The code counted only overridden moves, so
  for Token Passing and the centralised arm, which never collide, `w_hat`
  was always 0 and `F_cng` equalled `F_dem`. The rule was decided in
  `adaptive_storage_plan.md` section 2, and on 2026-10-17 the author agreed
  it also replaces how overridden moves are charged.
- **Code.** PR C of `adaptive_storage_impl_plan.md`.

### [A37] Storage rule wording fixes (Error, thesis text edited 2026-10-17)

- **Where.** `4.Implementation.tex`, `sec:method:storage`, the opening
  paragraph and `eq:storagegreedy` with the sentence after it. Tagged
  `% [A37]`.
- **What the edit says.** The ladder sentence no longer calls the
  `F_dem` to `F_cng` gap "exactly this thesis's contribution". It is the
  storage half of RQ3 (`thesis-progress/decisions/decision_log.md` #20). The access term reads
  `min_{g in V_del} d_G(v, g)` (#10, was the typo `d_G(v, min_g)`). SKUs are
  placed in descending order of demand, each to the free vertex with the
  lowest score (#8, read literally the old text gave rarely ordered SKUs the
  best vertices first).
- **Code.** None, the code already did this.

### [A38] Storage decided when stock arrives (Design change, thesis text edited 2026-10-18, uncommitted)

- **Where.** `2.Introduction.tex`, `sec:pf:storage`: the paragraphs from "Stock
  changes in two ways" to the storage objective, the estimates paragraph,
  the new `eq:arrivals`, the fixed-storage paragraph, the definition of F, and
  `eq:storageobjective` with the paragraphs after it; `sec:pf:coupling`, two
  sentences of the loop paragraph. `4.Implementation.tex`,
  `sec:method:storage` (the three rules, the [A26] sentence, the paragraph
  that replaces the hard cap, the pilot result, `tab:storageparams`) and
  `sec:impl:instances` (starting stock). `2.Notation.tex` and
  `styles/eqnames.tex`. All tagged `% [A38]`.
- **What the edit says.** Picking uses stock up. Every Delta timesteps new
  stock arrives at the receiving vertices V_rcv (the delivery vertices), and
  the storage rule decides which shelves it goes to. Stock already on a shelf
  never moves. The storage update becomes `x_t = F(x_t^-, y_t, estimates)`
  with `x_t >= x_t^-` and at most `y_t(k)` units added per SKU. The arrivals
  `eq:arrivals` fill each SKU up to `max(x_min, ceil((1 + epsilon) Delta
  rho_hat))` plus its waiting orders, the same under every rule. F_fix is
  dedicated storage (arrivals to the home shelf), F_dem and F_cng place
  arrivals by access distance and by the congestion-aware score. The
  reassignment term R, its weight chi and the cap nu are gone. New symbols:
  `V_rcv`, `x_t^-`, `y_t(k)`, `x^up_t(k)`, `epsilon`, `x_min`. Removed:
  `R`, `chi`, `nu` (the cap).
- **Why (measured, arrival probe of 2026-10-18,
  `thesis-progress/decisions/done/arrival_probe_2026-10-18.md`).** Relocation under
  a cap moved stock for free and left split SKUs with leftover units. Deciding
  at arrival cut service time at load 0.3 by 43% against fixed storage (25%
  with relocation), with the same fixed baseline, and its put-away is shorter
  than fixed storage's. Matches the dynamic SLAP as Waubert de Puiseau et al.
  (2022) define it. Adopted by the author on 2026-10-18
  (`thesis-progress/decisions/done/arrival_storage_plan.md`).
- **Open.** The values of epsilon, x_min and Delta (`tab:storageparams`, TBD).
  `fig:dkr` was redrawn on 2026-10-18 with D and K only, the bars labelled
  fixed storage and adaptive rule (`storage_update_example.py`).
  `fig:storageexample` was redrawn on 2026-10-18 as `arrival_storage.png`
  (`arrival_storage.py`): fixed storage sends arriving tea to its far home
  shelf, an adaptive rule to the nearest shelf with room, the old tea stays,
  and an order walks 3 edges against 1. The sentences before the figure and
  before `fig:dkr` were reworded to match. Replaces the proposals
  `[A38]` to `[A40]` of `stock_template_2026-10-17.md`, which were never
  applied.
- **Code.** PR G to J of `arrival_storage_plan.md`, uncommitted, acceptance
  passed.

### [A39] Orders take a unit from the nearest shelf, or wait for stock (Design change, thesis text edited 2026-10-18, uncommitted)

- **Where.** `2.Introduction.tex`, `sec:pf:tasks` (the stock condition and
  the new `eq:pickuprule` paragraph, replacing the "placement template"
  sentence), `sec:pf:measures` (the backlog and one sentence in the
  service-time split). `4.Implementation.tex`, `sec:impl:instances` (how an
  order is drawn). Tagged `% [A39]`.
- **What the edit says.** An order takes one unit from the vertex holding its
  SKU that is nearest its delivery vertex, ties by vertex index. With no unit
  anywhere it waits and becomes a task once stock arrives, keeping its release
  time, so the wait for stock counts in its service time and in the wait
  before assignment. The stock condition holds at the step the unit is taken.
  The backlog counts waiting orders, `B_t = |Q_t| + |B_t| + |Z^wait_t|`. The SKU
  is drawn without looking at stock. New symbol: `Z^wait_t(k)`.
- **Why.** Units must run out for the nearest-shelf pickup to make sense, or
  one unit near each delivery vertex would serve every order. The arrival
  probe attributes about 2 timesteps of the 8 extra gain at load 0.3 to the
  pickup rule.
- **Code.** PR H and J.

### [A33] The commons question folded into RQ4 (Design change, thesis text edited 2026-10-19, uncommitted)

- **Where.** `2.Introduction.tex`, the factors paragraph after `eq:rqformal`.
  `5.Experiments.tex`, "Mapping questions to comparisons". Tagged `% [A33]`.
- **What the edit says.** On the fleet sweep of RQ4, throughput per agent,
  `Lambda_T / m`, shows whether each agent finishes fewer tasks as the fleet
  grows, and whether that loss is faster when one decision covers fewer
  agents.
- **Why.** The author reinstated the commons question on 2026-10-16
  (proposed as RQ6 in `thesis-progress/archive/workspace/ROADMAP.md`). It uses the same runs and the same
  measure as RQ4, so a sixth question would only split the reader's
  attention. Agreed 2026-10-19 (`research_goals_2026-10-18.md`, change 7).
- **Code.** None. `Lambda_T` and `m` are already logged.

### [A41] Research questions built around the main result (Design change, thesis text edited 2026-10-19, uncommitted)

- **Where.** `2.Introduction.tex`, the factor list and the sentence after it,
  RQ1, RQ2, RQ4, a new paragraph after the RQ list, and one sentence in the
  factors paragraph after `eq:rqformal`. Tagged `% [A41]`.
- **What the edit says.** The first factor is the storage rule (fixed,
  demand-only or congestion-aware). Storage rule and controller carry the
  main result, and the other factors bound it. RQ1 asks for the gain at a
  load where the fleet keeps up. RQ2 asks how the gain of RQ1 differs between
  controllers. RQ4 asks at what load the gain stops holding and at what load
  each controller stops keeping up. A new paragraph names the main result,
  the paired service time gain per controller with its interval and its
  split, answered by RQ1 and RQ2 together. The gain is read with its split,
  because a fleet near its limit turns the same travel saving into a larger
  cut in the wait for an agent.
- **Why.** The author agreed one main result on 2026-10-18
  (`short_run_2026-10-18.md`) and applied changes 1, 3, 4, 6 and 9 of
  `research_goals_2026-10-18.md` on 2026-10-19.
- **Not applied.** Change 2 (the main question), change 5 (RQ3 for storage
  only), change 10 (the formal factors) and change 11 (made obsolete by the
  arrival model of [A38]). The third item of the factor list stays as it is
  until change 5 is decided.
- **Code.** None.

### [A42] RQ3 asks about congestion-aware storage only (Design change, thesis text edited 2026-10-19, uncommitted)

- **Where.** `2.Introduction.tex`, the factor list (item 3 removed), the
  sentence after it and the one after that, RQ3, the main-result paragraph,
  the sentence on `d_obs` after `eq:localsubgraph`, the paragraph before
  `eq:congestion` and the one closing that subsection, and the second factor
  after `eq:rqformal`. `5.Experiments.tex`, "Factors", `tab:expfactors` (row
  removed), "Mapping questions to comparisons", the RQ3 results paragraph,
  `fig:exp:rq3` and "The price of avoiding congestion". Tagged `% [A42]`.
- **What the edit says.** RQ3 asks whether congestion-aware storage reduces
  crowding and blocked time beyond demand-only storage, and whether the
  travel it adds costs more service time than it saves. Congestion
  sensitivity is no longer a factor of its own. It is a level of the storage
  rule. Every controller still receives the crowding signal, and its weight
  `n_cng` in the reward is the same for every controller and not varied
  between runs.
- **Why.** Varying the routing half would mean training every arm twice, and
  it is a question about the controller, not about the coupling. The
  storage half needs evaluation only (`research_goals_2026-10-18.md`, change
  5, agreed 2026-10-19).
- **Open.** The value of `n_cng` is still TBD (`tab:rlparams`).
- **Code.** None. The routing toggle can stay in the code unused.

### [A43] Edge cost and step costs from van Knippenberg et al. (2021) (Design change, thesis text edited 2026-10-19, uncommitted)

- **Where.** `4.Implementation.tex`, `sec:impl:instances` (one sentence on edge
  cost), `eq:reward` (a move term), a new paragraph after the `[A30]`
  paragraph, and `tab:rlparams` (two rows). `2.Notation.tex`, the `c` header
  and a `c_move` row. Tagged `% [A43]`.
- **What the edit says.** Every edge of a generated instance costs 1, as on
  the benchmark maps of van Knippenberg et al. A move takes one timestep, so
  distance and time share a unit. The reward charges `c_move` = 0.1 for every
  move and `c_wait` = 0.2 for a standing-still step, the move and wait values
  of their Table 1. With the shaping term a step towards the target is worth
  about +0.9, a wait −0.2 and a step away −1.1, so moving on is best and
  yielding stays cheaper than a detour (`[A30]` still holds).
- **Why.** The author asked on 2026-10-19 that cost values come from an
  existing source rather than be chosen. Unit edges also make put-away
  (edge cost) and travel (timesteps) directly comparable, and make Token
  Passing's timestep minimisation the same as cost minimisation.
- **Not taken.** Their collision penalty (−2). The override penalty stays.
- **Code.** `random_edge_costs: false` in every config, `wait_cost: 0.2`, a
  `move_cost` argument and a sixth logged term in
  `environment/reward_function.py`. Not done yet. Needs retraining, which the
  long run does anyway.

### [A44] The main result is adaptive storage, and the loop is closed in RQ3 (Design change, thesis text edited 2026-10-19, uncommitted)

- **Where.** `2.Introduction.tex`, the opening paragraph of the project
  description, the main question, RQ1, RQ2, RQ3, the main-result paragraph,
  and a new paragraph with `eq:relgain` after `eq:rqformal`. `2.Notation.tex`,
  the travel row. `styles/eqnames.tex`, `eq:relgain`. `5.Experiments.tex`, the
  mapping paragraph. Tagged `% [A44]`.
- **What the edit says.** The demand-only rule reads only the order stream,
  so the main result is the gain of adaptive storage, not of a closed loop.
  The loop is closed only when storage also reads the traffic, which RQ3
  asks about. Between controllers the gain is compared as a share of route
  time (travel plus blocked under fixed storage), `eq:relgain`.
- **Why.** Under the arrival model the demand rule's placement and put-away
  were identical for every router, so no traffic reached storage. The arms
  that gained most in timesteps had the longest routes under fixed storage,
  and each arm saved about the same share
  (`arrival_short_2026-10-18.md`). Agreed 2026-10-19. This also settles
  change 2 of `research_goals_2026-10-18.md`.
- **Code.** The evaluation summary should report the relative gain. Small.

### [A45] Keep-up against released tasks, a backlog slope, and stalls (Design change, thesis text edited 2026-10-19, uncommitted)

- **Where.** `2.Introduction.tex`, the dependent variables, the "Keeping up"
  paragraph (`eq:throughput` rewritten) and `tab:measures`.
  `4.Implementation.tex`, `sec:impl:logging` and `tab:evalparams` (two rows).
  `2.Notation.tex`, the `f_up`, `chi` and `Lambda_T` rows. Tagged `% [A45]`.
- **What the edit says.** A run keeps up if it finishes at least `f_up` of
  the tasks released in that run and the least-squares slope `chi_T` of
  `B_t` over the second half is at most `chi_max`. A jam that the fleet
  recovers from passes, and is counted as a stall per controller. Throughput
  `Lambda_T` is the result for a run that does not keep up.
- **Why.** The old check compared throughput with the nominal rate. A
  decentralised run that jammed (336 of 378 orders, service time 273) passed
  it, and centralised and Token Passing runs at load 0.3 whose backlog grew
  all run also passed. Replaying nine episodes (2026-10-19, `thesis_plan.md`
  section 2.1) showed the two problems need two tools. Agreed 2026-10-19.
- **Open.** `chi_max` (from the Token Passing load sweep) and the stall
  length. `[A28]`'s stall item is now this one.
- **Code.** `evaluation/evaluator.py` reads `env.log.backlog_by_t` for the
  slope and the released count, and logs stalls. Not done yet.

### [A46] Orders with several lines and amounts (Design change, thesis text edited 2026-10-19, uncommitted)

- **Where.** `2.Introduction.tex`, the dependent variables, `sec:pf:tasks` (the
  task-generation rule, `eq:task` gains `q_j`, the stock condition, the pickup
  rule rewritten), `eq:estimates` (lines), the arrivals paragraph and
  `eq:arrivals` (units), a new "Order completion" paragraph with
  `eq:ordercompletion`, `tab:measures`, and two scope items.
  `4.Implementation.tex`, the demand model, the starting stock, `tab:evalparams`
  (two rows) and `sec:impl:logging`. `2.Notation.tex` and `styles/eqnames.tex`.
  Tagged `% [A46]`.
- **What the edit says.** An order is several order lines, each a SKU and a
  quantity (the problem formulation already allowed this). A line is served
  by trips, one per shelf it takes units from, nearest the delivery vertex
  first, the goods-to-person setting of Krnjaic et al. (2022). Every line of
  an order shares its release time and delivery vertex. Units no shelf holds
  wait for stock. `rho_hat` counts lines (placement), a new
  `rho_hat^unit` counts units (arrivals), and waiting lines add their units.
  Order completion time, the longest service time among an order's tasks, is
  reported. 5 lines per order on average (Krnjaic et al.), 1 to 5 units per
  line, uniform. `lambda_task` is order lines per timestep.
- **Why.** The author asked for it on 2026-10-19, before the long run. A line
  may take from several shelves, at the author's request, because a SKU can
  sit on several shelves under the arrival model.
- **Consequence.** A split line makes more tasks, so the number of tasks can
  differ between storage rules under the same seed. The order stream, and so
  the orders and lines, stay identical, and the gain test pairs per seed, not
  per task, so it still holds. A rule that splits stock pays for it in extra
  trips. The number of tasks per line is logged.
- **Open.** The distribution of lines per order (mean 5). The letter `q` is
  also the current target `q_i(t)`, a clash that predates this change.
- **Code.** Order generator, task model (quantity, order and line id), pickup
  rule, arrivals in units, waiting lines, the starting stock, and the metrics
  (order completion, tasks per line). Gated step G1 of
  `code_changes_plan_2026-10-19.md`, to be written out.

### [A47] Robots carry the put-away (Design change, thesis text draft 2026-10-19)

- **Where.** `2.Introduction.tex`, `sec:introduction` (coupling paragraph),
  `sec:pd-aim-and-scope` (aim and scope, dependent variables, main question,
  RQ1, main-result paragraph). `sec:pf:storage` (receiving vertices,
  `eq:storageupdate` and paragraph after tea example, fixed storage, access
  cost description, fig:dkr sentence, last sentence). `sec:pf:tasks`
  (task definition, stock condition and pickup rule). `sec:pf:measures`
  (opening, keeping up paragraph, service time paragraph with `eq:totalservice`,
  where the time goes, reported measures and `eq:putaway`, `tab:measures`,
  decision problem, gain, relative gain). `sec:pf:scope` (abstract put-away
  item, closing paragraph). `4.Implementation.tex`, `sec:method:storage`
  (storage rules and `eq:tripdistance`, instances receiving vertices).
  `sec:impl:logging` (per-task record). `2.Notation.tex` (notation table
  additions). `styles/eqnames.tex` (equation names for new equations).
  Figures `fig:storageexample`, `fig:dkr`, `fig:taskroute` need redrawing
  to show receiving side and put-away leg.
- **What the edit says.** Arriving stock is no longer placed on its shelf
  instantly and free. Instead, every placement is a put-away task, from a
  receiving vertex on one side of the warehouse to the shelf, served like a
  pick. Receiving vertices are a distinct role; storage, delivery and
  parking vertices stay random. Shelf space is reserved when the put-away is
  created, but units count as on the shelf only once the put-away is
  delivered, using a new variable `x^in_t` for units in transit. The
  storage rules judge a shelf by the whole trip of a unit (receiving to
  shelf to delivery), with no new weight. The result becomes total service
  time over all tasks (including tasks still open at the horizon), reported
  as `zeta^tot_T`, because the two storage rules make different put-aways
  and a mean over different tasks is not a paired comparison. Mean pick
  service time is reported alongside it. Stock arrives every Δ = 100 steps
  in bursts, and one queue serves both picks and put-aways, oldest first.
- **Why.** The change answers an open question: what does adaptive storage
  cost in robot time (the same unit as the result)? It gives RQ3 a
  mechanism, since storage now creates traffic directly. It also removes the
  "abstract put-away" limitation. Revises [A40] (put-away distance is no
  longer reported as a cost) and [A44] (the result measure changes from mean
  to total service time). The design decisions 1 and 2 that the draft
  identifies (stock only counts on shelf once delivered, and total service
  time counts unfinished work) were agreed 2026-10-19.
- **Open.** Two design choices that were not discussed in detail, marked in
  the draft. Confirm them before applying.
  1. Stock counts on the shelf only once it is delivered. The capacity
     constraint counts both `x_t` and `x^in_t`, so room is reserved.
  2. Total service time counts unfinished work up to the horizon. A task
     still open at T adds the time spent so far. When no line waits for
     stock this is the area under the backlog.
- **Arrivals count stock on its way (2026-10-19).** `eq:arrivals` subtracts
  `x_t^- + x^{in,-}_t`, not the shelf stock alone. Without it, units whose
  put-away is still open at the next epoch are ordered again, and so are the
  units lines wait for while those units are on their way, so an overloaded
  run fills its shelves with reserved room. Counting them also keeps the
  arrivals the same under every rule, since shelf stock plus stock on its way,
  less the units lines wait for, is arrived minus ordered. Under instant
  put-away nothing is on its way, so the template and instant runs are
  unchanged.
- **Code.** About four PRs before the Token Passing load sweep and retrain.
  Storage rules, task creation and completion, shelf capacity tracking,
  metrics (total service time, mean pick service time), and the arrival
  model (Δ = 100, one queue). Not yet started.

---

### [A48] The storage rule is a dynamic SLAP, solved with rules (Design change, thesis text edited 2026-10-20, uncommitted)

- **Where.** `3.Background.tex`, `sec:bg:storage` and the opening of
  `sec:rw:storage`. `6.Conclusion.tex`, `sec:future`.
- **What the edit says.** The Background defines DSLAP as deciding where
  goods are stored as they arrive (Waubert de Puiseau et al. 2022) and says
  the storage rule solves it for arriving stock, with fixed rules rather than
  a learned policy. The description of the three storage papers is left to
  Related Work only, so they are no longer introduced twice. The sentence
  that the rule "updates storage dynamically as demand shifts" is gone,
  since stock on a shelf never moves after [A38]. Future work gains a
  paragraph on a learned storage policy trained in turns with one router,
  and the Transformer subsection of Related Work becomes two sentences there.
- **Why.** The old wording described relocation, which the arrival model
  replaced. Saying the rules are fixed answers the obvious question of why
  the storage side does not learn, and the idea itself is kept in
  `decisions/ideas/learned_storage_policy.md`. Removing the doubled papers
  and the Transformer subsection also saves about a page.

### [A49] Keep-up is throughput against the release rate (Design change, thesis text edited 2026-10-20, uncommitted)

- **Where.** `sec:pf:measures` (`eq:throughput`), `sec:pd-aim-and-scope`, `tab:measures`,
  `tab:evalparams` (Appendix H), the notation table.
- **What the edit says.** A run keeps up when its throughput is at least
  `f_up` times the rate tasks were actually released, `Lambda_T >= f_up (|C_T| + B_T) / T`.
  The backlog slope `chi_T` and its threshold `chi_max` are gone. The stall count stays.
- **Why.** The author asked for fewer new concepts. Throughput against arrivals
  is the lifelong MAPD measure (Li et al. 2021) and the stability condition of a
  queue, so it needs a citation, not an argument, and drops a TBD threshold.
- **Revises.** [A45] (the two-part check).

### [A50] The result is the mean service time of picks (Design change, thesis text edited 2026-10-20, uncommitted)

- **Where.** `sec:introduction`, `sec:pd-aim-and-scope`, `sec:pd-rq`, `sec:pf:measures`
  (`eq:meanservice`, `eq:split`), Appendix F, `5.Experiments.tex`, `tab:measures`.
- **What the edit says.** The result is Ma et al.'s mean service time, over the
  completed picks. Put-aways count in the keep-up check and their mean service
  time is reported next to the result. Total service time (`eq:totalservice`)
  and the put-away distance (`eq:putaway`, `nu_T`) are removed.
- **Why.** The measure of the literature, used unchanged, is easier to compare
  and to validate. The risk [A47] named, that a rule could gain by leaving
  work unfinished, is covered by the keep-up check, which a run must pass
  before it is compared.
- **Open.** A line split over two shelves gives two picks, so the number of
  picks can differ between rules on one seed. Worth one sentence in the
  threats to validity once the results are in.
- **Revises.** [A47] (total service time as the result) and [A40] (put-away distance).

### [A51] The gain between controllers is a percentage of fixed-storage service time (Design change, thesis text edited 2026-10-20, uncommitted)

- **Where.** `sec:pd-rq` (RQ2 and the main result), `eq:relgain`, `5.Experiments.tex`.
- **What the edit says.** RQ2 compares `100 * gain_n / zeta_bar(F_fix, pi)` between
  controllers instead of the gain as a share of route time.
- **Why.** Storage studies report gains as a percentage over the baseline
  (Waubert de Puiseau et al. 2022), so the number reads the same way as theirs.
- **Revises.** [A44] (share of route time).

### [A52] Borrowed concepts and fewer equations (Clarity, thesis text edited 2026-10-20, uncommitted)

- **What the edit says.** Concepts the thesis defined itself are named and
  cited as the known versions. The move, vertex and swap rules are the MAPF
  definitions of Stern et al. (2019). The arrivals are an order-up-to policy
  (Axsater 2015). The demand rule and the starting stock are class-based
  storage by the cube-per-order index (Heskett 1963, de Koster et al. 2007).
  The claim mask is a one-step reservation table of prioritised planning
  (Silver 2005). Choosing in turn is a sequential policy (Wen et al. 2022,
  Fu et al. 2022). The distance label is van Knippenberg's distance feature,
  and its bound moves to Appendix K. The split is the queue split between
  waiting and being served. 25 definitions move to Appendix M, "Definitions
  in full", each kept in words in the main text, and 4 small displays become
  inline. The move, vertex and swap rules follow, written in words with
  `fig:conflicts`. The main text goes from 51 displayed equations to 20.
- **Why.** The author found the maths heavier than in comparable papers, and
  a system with fewer new ideas is easier to validate. What stays new is the
  coupling of storage to live traffic and the comparison of controllers by how
  many agents one decision covers.
- **Check.** The seven new references in `references.bib` were added from
  memory and must be checked against the sources before submission.

### [A53] Conflict resolution also protects the vertex of an agent still to be processed (Correctness, thesis text edited 2026-10-20, uncommitted)

- **Where.** `sec:method:resolution`, step 2 and the feasibility argument.
- **What the edit says.** A proposed move is also refused when it enters the
  current vertex of an agent not yet processed, the claim mask rule applied
  after the fact. The feasibility argument is replaced by the short
  induction, with the two-agent counterexample. The rule is cautious, so
  some safe follow moves become waits.
- **Why.** An external review (2026-10-20) showed the old argument fails: a
  higher-priority agent accepted onto the vertex of a lower one that then
  waits gives a vertex conflict. The code already had the fix since issue #7
  (`resolution/conflict_resolution.py`, `move_blocked`), and
  `test_swap_conflict_forces_both_agents_to_wait` covers the case. Only the
  text lagged.
- **Code.** No change.

### [A54] Pick units are reserved at release and leave the shelf at pickup (Design change, thesis text edited 2026-10-20, uncommitted)

- **Where.** `sec:pf:tasks` (`eq:coupling`, the pickup rule paragraph), `eq:pickuprule`
  (Appendix M), `eq:arrivals` (Appendix G), the arrivals paragraph, the notation table.
- **What the edit says.** New quantity `r_t(k,v)`, the units promised to picks not yet
  picked up. The stock condition is checked at release against `x_t - r_t`. The units
  stay in `x_t` and take up room until pickup. The pickup rule and the arrivals read
  `x_t - r_t`.
- **Why.** The external review (2026-10-20) found the text inconsistent. Stock fell at
  release but the stock condition was stated at the step the units are taken. The code
  also freed shelf room at release, so a put-away could be sent into room still holding
  units. Option (b) of the review chosen by the author, since capacity is one of the
  four correctness checks.
- **Code.** `feat/stock-reservation` (worktree `~/worktrees/feat-stock-reservation`),
  stacked on #190, commits `13e858e` and `98d70a1`. Changes `_release_orders`,
  `_arrive` and `_advance_task_lifecycle`. The age of a picked unit is now measured at
  pickup. Results can change only through room on shelves, because the pickup rule and
  the arrival amounts read the same numbers as before.
- **Open.** `r_t` belongs in the state tuple (review point on the state, step 3).

### [A55] Claims narrowed after the external review (Clarity, thesis text edited 2026-10-20, uncommitted)

- **What the edit says.**
  - Paired seeds give the same customer orders, not the same tasks. Where a line
    is picked and how it splits depend on storage, and that is part of the gain.
  - The first part of the service-time split is "the wait before assignment",
    since it also holds the wait for stock (`eq:split`, `5.Experiments.tex`).
  - `W_T` (`eq:waiting`) averages over completed picks, like `eq:meanservice`.
  - Edge cost is distance, not travel time. Every edge takes one step, and
    every instance has unit costs (all 28 configs, `default_edge_cost: 1.0`).
  - The controllers are compared as configurations. They differ in what a
    decision sees, knowledge of earlier moves and reward credit, not only in
    how many agents one decision covers.
  - Pham et al. (2024) does not isolate communication. The sentence now says
    what their experiment shows.
    **Revised by [A101] (2026-11-18).** This was wrong. Their ablation (Table II)
    switches messages off. See [A101].
  - Appendix K. The distance-label bound limits how much one step shortens
    `eta_i`, not how much it lengthens it. The "worst case is bounded" claim
    is removed.
  - The keep-up check is a finite-horizon check, so the backlog over the run is
    shown for the main-result conditions.
  - The trip distance's delivery leg (`eq:tripdistance`) is named a stand-in,
    since delivery vertices are drawn at random.
  - `fig:loop` redrawn (`thesis-progress/scripts/images/loop.tex`). Arrivals,
    put-aways, reservations and the five-part task. Fixed storage sends
    arrivals home rather than holding `x_t` fixed.
- **Why.** External review, 2026-10-20.
- **Code.** None. The backlog per step is already logged (`log.backlog_by_t`).

### [A56] The two training regimes answer different questions, and order throughput is reported (Design change, thesis text edited 2026-10-20, uncommitted)

- **Where.** `sec:method:training`, the training paragraph of `5.Experiments.tex`,
  the order completion paragraph of `sec:pf:measures`.
- **What the edit says.** Training on `F_fix` only is the main result, because one
  frozen policy meets every storage rule, so the gain is the storage rule's.
  Matched training compares whole systems, and part of its gain can come from
  training. Training and evaluation seeds are counted apart. Orders completed
  per timestep are reported next to task throughput.
- **Why.** External review, 2026-10-20. Split lines and put-aways change the task
  count without changing the customers served.
- **Open.** Closed by [A114] (2026-11-23): the author chose matched training only, F_fix-only training is dropped.
  The seed counts are still the open mockup.
- **Code.** None. `num_completed_orders` is already in `RunMetrics`.

### [A57] Warehouse size and role counts follow the fleet, and the generator checks only well-formedness (Design change, thesis text edited 2026-10-21, uncommitted)

- **Where.** `sec:impl:instances`, `app:wellformed` (the endpoint set),
  `app:instances` (the four warehouses and the generator check).
- **What the edit says.** |V| = 16 m, so 128, 256, 512 and 1024 vertices for
  8, 16, 32 and 64 agents. |V_ep| = m, |V_str| = m/2, |V_del| = |V_rcv| =
  m/2, two agents per dock at every size. Every edge is two-way in the experiments, and one-way edges stay
  a feature of the model. The receiving vertices are endpoints of the
  well-formedness check, as the code already had it. The sentence crediting
  random role placement to Ma et al. is dropped, because they draw tasks at
  random from fixed endpoints.
- **Why.** The graph size was drawn at random per seed (86 to 131 vertices at
  m = 8) and the role counts had been tuned until generation passed (64 agents
  had fewer shelves than 32). The 16 m sizes match van Knippenberg et al.
  (2021), Tables 4 and 5. m/2 shelves make agents share shelves (author,
  2026-10-21). The generator's extra condition, that the plain vertices stay
  strongly connected, rejected well-formed placements. The fleet warehouses drop it
  (`role_backbone: false`), and older configs keep it, so they give the same instances.
  The fleet size alone sets the warehouse (`fleet_defaults`). A config with an `instance`
  section builds that warehouse as written.
- **Open.** The reason given for two-way edges is a proposal, for the author to
  confirm. vertex_capacity of the 8-agent configs is raised from 200 to 300,
  since 4 shelves hold up to 240 units at the start.
- **Code.** Worktree `~/worktrees/fix-warehouse-scaling` (branch
  `fix/warehouse-scaling`, uncommitted). `generator.py` (`fleet_defaults`,
  `role_backbone`), `spec.py` (`instance_params`), the `validation.py` docstrings,
  `configs/fleet_*` (no instance section), and
  `scripts/instance_report.py`. Earlier fleet runs do not reproduce. Every other
  config is unchanged.
- **Appendix.** Handoff for writing `app:instances`:
  `decisions/done/graph_appendix_handoff.md`.

## Still open

- [ ] **Gap: an order's workstation is random, so the storage rules have no
      target.** Decided 2026-10-29, option (a), D29 in `model_revision/README.md`.
      Code and thesis text still to do. Found 2026-10-29 in the step 12 sweep, raised by the author.
      Since `[A70]` the delivery vertices are random rack faces, and every
      order still draws one at random, while the second leg of
      `eq:tripdistance` (Appendix C, line 637) is the distance to the
      nearest delivery vertex. `4.Implementation.tex`, line 65 (`[A55]`),
      justifies that leg as ranking a shelf by how close it sits to "the
      delivery side", which no longer exists. On 5 step 12 warehouses per
      fleet the rule's best fifth of shelves is about 3 steps from its
      nearest delivery vertex but 11, 16, 24 and 34 steps from the one an
      order uses (an average shelf 12.5, 17, 25 and 35). `[A70]` took the
      mean over the docks for the same reason. Proposed, not agreed: each
      delivery vertex keeps needing the same SKUs, fixed or changing
      slowly. The options and the open points are in
      `model_revision/README.md`, "Still open". It changes the demand model
      and the second leg of the trip, so it gets its own `[Axx]` entry once
      agreed, and it comes before the SKU count and Q (D25).
- [x] **Code for [A75] and [A76].** Done 2026-10-31 with `[A77]`, slap-mapd-coupling `18fefda`.
- [ ] **Token Passing checks the values, it does not settle them for the other systems** (author,
      2026-11-02). The updated Token Passing run (2026-10-31, `results/E_load`, `F_demand`,
      `G_storage`, `app:load:runs` in Appendix E) found two things that hold for Token Passing only.
      Look at both again under the learned arms (centralised, section-based, decentralised) once
      they are trained.
      - *Congestion weight.* Weights 0 to 4 change the pick service time by at most 2 %, because
        Token Passing's waiting happens before a robot takes the task, on no edge the weight sees.
        The learned arms may block each other more, so the storage half of RQ3 is read there.
      - *Stock waits.* 0.1 to 0.3 % of lines wait for stock, against an aim of about 1 %. A slower
        arm finishes put-aways later, so stock reaches the shelf later and more lines may wait.
        Report the share per arm. The safety stock stays as it is until then.
      - *Main load.* The main load is 0.6 of Token Passing's capacity, and every arm and both
        storage rules run at it, so the comparison stays paired. Kept as it is (author,
        2026-11-02). An arm that beats Token Passing runs further below its own limit, so its waits
        are shorter and its gain may look a little smaller. Say this in one sentence in the threats
        to validity when the results are written. RQ4, which varies the load, shows the rest.
- [x] **Text and code for the step 12 sizing.** Replaced by `[A77]` (2026-10-31): the SKU count is
      2.5 per agent, not 250 x main load, and Q = 10. Text done as [A75] (2026-10-30). Decided 2026-10-29 ("D25,
      sized" and "D25, safety stock" in `model_revision/README.md`): Q = 12
      at every fleet, n = 250 x main load rounded to a multiple of 20, 5
      lines per order, and every SKU's safety stock sized at rank 0. The
      starting stock text (`4.Implementation.tex`, the refill rule and
      `tab:evalparams`) and `refill_starting_stock` still say the SKU's
      rank at t = 0. One `[Axx]` entry when the text is written.
- [ ] **Code for [A49] to [A51].** Four drift points posted to #103 on
      2026-10-20 (group "measures"): the two-part keep-up check, the mean
      service time over all tasks instead of picks, the put-away distance
      still computed, and the relative gain over route time. One fix PR from
      `main` (https://github.com/BjarkeKarlsen/slap-mapd-coupling/issues/103#issuecomment-6291490025).
- [ ] **Open point of [A50].** A line split over two shelves gives two picks,
      so the number of picks can differ between rules on one seed. Decide
      whether that needs handling, or one sentence in the threats to validity.
- [ ] **References for [A52].** Check the eight entries added from memory
      (Li 2021, Silver 2005, Wen 2022, Fu 2022, Heskett 1963, de Koster 2007,
      Axsater 2015, Stern 2019) against the sources.

- [ ] **Values for [A38].** epsilon (probe value 1), x_min (8 in the
      configs), Delta (100), the receiving vertices, and beta under the
      arrival model (1 in `configs/medium_arrival`).

- [ ] **Validator for [A28].** `check_well_formedness` in
      `slap-mapd-coupling` counts non-task endpoints against $m$, as the
      text now says. Today it counts all endpoints, and an instance with
      fewer than $m$ vertices in $V_{\mathrm{ep}}$ passes it and then
      fails when the environment places the agents.
- [ ] **Stall rate for [A28].** After a realistic training run, also take
      the longest whole-fleet still run over the healthy episodes, which
      sets N for the training truncation. Then count the
      evaluation episodes in which an agent holding a task stops moving for
      a quarter of the episode, per arm. Then pick between the instance rule
      and the assignment rule. The real centralised and section-based arms
      are built ([A32]), so measure all three arms after the first retrain.
- [ ] **Code for [A28].** Episode trace, training progress metrics and the
      Token Passing baseline in `slap-mapd-coupling`. Specs B15 to B20 in
      `fix_prs_plan.md`.
- [ ] `3.Background.tex`, "Congestion and emergence", still frames the
      commons for the system as a whole. [A32] dropped the commons
      question, and the author reinstated it later on 2026-10-16 (proposed
      RQ6 in `thesis-progress/archive/workspace/ROADMAP.md` at the workspace root, not yet in the thesis).
      Align this paragraph with the RQ once its wording is approved.
      The question is now part of RQ4 ([A33], 2026-10-19), so this paragraph
      can be aligned.
- [ ] Write the sentence in `sec:pf:controllers` that says how the zones of
      the zone partition are drawn (blocks of consecutive aisles, [A29]), and
      decide the number of zones `p`. Higher priority since [A32], because
      the section-based arm only differs from the centralised arm when
      `p > 1`.
- [ ] **Code for [A17].** Per-edge policy head in `slap-mapd-coupling`,
      with the message of the agent on each neighbour vertex as an input.
- [ ] **Code for [A15].** Sort each vertex's outgoing neighbours by vertex
      number in `slap-mapd-coupling` (`graph.py` `legal_actions`), so
      `move_k` means the same as in the thesis.
- [ ] **Code for [A14].** `slap-mapd-coupling` message builder and the
      decentralised forward pass (all agents of a timestep together) must
      follow `eq:message`.
- [ ] **Code for [A20].** `slap-mapd-coupling` `evaluation/metrics.py` and
      `evaluator.py` still compute entropy, concentration and movement
      cost. They should compute the keep-up check, the three parts of
      service time, crowding and relocations per update, and the paired
      per-seed gain of `eq:rqformal`.
- [ ] **Values for [A20].** `f_up` (0.8), the evaluation horizon (630) and
      the load levels are set, see [A31]. The number of evaluation seeds in
      `tab:evalparams` is still TBD.
- [ ] **Code for [A30] and [A31].** The `c_wait` reward term (0.1) and
      `keep_up_threshold` = 0.8 in `slap-mapd-coupling`, then retrain. Code
      done on `main` (`reward_function.py`, `wait_cost: 0.1` and
      `keep_up_threshold: 0.8` in every `configs/*.yaml`), checked
      2026-10-16. The retrain is still to do.
- [ ] Confirm the delivery date (about 12 January 2027) and that the new
      arms match the thesis contract wording.
- [ ] **Code for [A22].** `slap-mapd-coupling` `communication_neighbours`
      takes `communication_radius`; the thesis uses `d_obs` for it.
- [ ] **Citation for [A23].** A source for the POSG definition.
- [ ] **Code for [A21].** `slap-mapd-coupling` bounds the field of view and
      communication with the cost distance `graph.distance`. It should use
      a hop distance (breadth-first search) for those, as `eq:localsubgraph`,
      `eq:commgraph` and `eq:halo` now say.
- [ ] **Gap: pickup vertex in proportion to units.** The pickup vertex is
      drawn uniformly among the vertices holding the SKU
      (`4.Implementation.tex:732`, `multi_agent_env.py:520`), so a leftover
      unit at an old vertex keeps half of the SKU's orders there. That matters
      because ν binds at every update. Proposal: draw in proportion to
      `x_t(k,v)`, mapping the same `u_pickup` through cumulative units so the
      order stream stays paired. Also name the pickup choice next to
      `eq:coupling` as where storage enters routing. Changes every
      adaptive-storage result, so it is to be decided before the long run.
      Issue drafted, not yet opened.
- [ ] **Gap: a storage update keeps each SKU's units.** The set of storage
      rules (`2.Introduction.tex:504-511`) allows a rule that drops a SKU, which
      could then never be ordered again. The code keeps totals only when the
      cap binds (`storage/relocation.py:28-30, 71`), and the greedy target can
      leave units unplaced (`storage/demand.py:17`). This never happens on the
      8-agent instance (928 of 2000 capacity). Proposal: say so in the thesis,
      and check totals after every update in the code. Issue drafted, not yet
      opened.
- [ ] **Check: the instant switch.** Optional. Evaluate the adaptive rules
      with every update applied one epoch late, with no retraining, to see
      how much of the gain the instant switch carries.

### [A58] The main load comes from fixed storage, and capacity is the highest rate that keeps up (Design change, thesis text edited 2026-10-21, uncommitted)

- **Where.** `app:load:method` (Appendix D).
- **What the edit says.** The Token Passing load sweep runs fixed storage only. The
  capacity of a warehouse is the highest arrival rate at which fixed storage, and every
  lower rate, keeps up on every seed (`eq:throughput`). The main load is 0.6 of it, and
  every storage rule and controller of that fleet runs at this one rate. Each fleet size is
  swept on its own warehouse, on a grid of 0.0125 m to 0.1 m in eight steps, refined
  between the last passing and the first failing rate.
- **Why.** The gain test pairs fixed and adaptive storage on one order stream, so they need
  one rate. Fixed storage is the baseline, and the other systems' results are read from
  their own runs. The earlier reading, the highest mean throughput over the rates, kept
  rising past the point the fleet fell behind, because throughput counts put-aways, which
  grow with the rate. It also drops `chi_max`, which `[A49]` removed.
- **Revises.** The capacity reading of `thesis_plan.md` section 4.3 ("the most tasks per
  timestep Token Passing sustains").
- **Code.** Worktree `~/worktrees/fix-measures` (branch `fix/measures-a49-a51`,
  uncommitted), `scripts/load_sweep.py`, `scripts/run_fleet_sweeps.sh`,
  `scripts/extract_sweep_parameters.py`. The sweeps in `slap-mapd-coupling/DIR/` predate
  the graph fix of `[A57]` and are run again.

### [A59] The keep-up check is applied to picks and put-aways separately (Design change, thesis text edited 2026-10-23, uncommitted)

- **Where.** `sec:pf:measures` (`eq:throughput`), the notation table (`f_up`, and a new row for
  `C^put_T`, `B^pick_T`, `B^put_T`).
- **What the edit says.** A run keeps up only if its picks and its put-aways each pass the check,
  each against its own release rate, with the same `f_up`. The orders still waiting for stock
  count in the pick backlog. Throughput as the result of a run that does not keep up stays the
  total over both kinds.
- **Why.** The Token Passing parameter sweep of 2026-10-22 showed that the combined check misses
  put-aways falling behind. At 32 agents demand storage passed on 20 of 20 seeds while it
  finished 301 of 450 put-aways (67 %), because the picks carried the combined share above 0.8.
  A rule that leaves put-aways waiting can shorten the picks and still pass. See
  `notes/parameter_sweep_2026-10-23.md` and `notes/measures_catalogue.md`.
- **Revises.** [A50], whose "Why" said the keep-up check covers a rule that gains by leaving work
  unfinished. With one combined check it did not. [A47] (put-aways count as tasks in the check).
- **Code.** `evaluation/metrics.py` (`keeps_up`, and the per-kind backlog), the load sweep's
  capacity reading. Planned in `active/measures_plan.md`. The capacities and main loads of
  `[A58]` are read again with the new check.

### [A60] A checkpoint is chosen on validation seeds by pick service time among those that keep up (Design change, thesis text edited 2026-10-23, uncommitted)

- **Where.** `app:cal:checkpoint` (Appendix G), which was a TODO.
- **What the edit says.** Every saved checkpoint plays the validation seeds. Among those that pass
  the keep-up check on every validation seed, the one with the shortest mean pick service time is
  evaluated on the test seeds. If none passes, the one with the highest throughput is taken and
  the arm is reported by its throughput. The training return is not used.
- **Why.** It is the rule of `eq:decisionproblem` applied to checkpoints, so checkpoint choice and
  the result use one measure. The training return is dominated by the shaping term and does not
  track service time (`thesis_plan.md` section 5).
- **Open.** The number of validation seeds and the checkpoint frequency. The configs have 2 seeds
  and every 3 iterations.
- **Code.** `choose_checkpoint` in `training/evaluate_run.py`, branch `feat/evaluate-horizon`
  (2026-11-02). It replaced the most completed tasks, which follows how many orders arrived. The
  configs' `score_attribute: episode_return_mean` only names Tune's best checkpoint, which
  `evaluate` does not use.

### [A61] The horizon is 2000 or more, and the load sweep states its seeds and covers the largest fleet (Design change, thesis text edited 2026-10-23, uncommitted)

- **Where.** `tab:evalparams` (Appendix B, `T`), the TODO of `app:cal:horizon` (Appendix H),
  `app:load:method` (Appendix D).
- **What the edit says.** `T` is 2000 or more, still open for the calibration of
  `app:cal:horizon`, which may raise it but not lower it. The load sweep runs 20 seeds per
  rate, as many as the compute allowed, to show how much the numbers vary between order
  streams on each generated warehouse, and it gives an overview of the settings that work per
  fleet, not a tuned optimum. Where the lowest grid rate already fails, rates below it are
  added the same way as between the last passing and the first failing rate.
- **Why.** The author set the floor of the horizon: long enough for the demand estimate to
  settle, for several demand drifts (period 200) and storage periods (Δ = 100), and for a
  learned storage rule to make enough choices (about 200 per episode at 8 agents). 630 was a
  value from the three-agent pilot of `[A31]`, and every config already uses 2000. The author
  does not argue for the number of seeds, only states it and what it is for. At 64 agents the
  lowest grid rate (0.8) failed on the rerun of 2026-10-23, so "one grid covers every fleet"
  no longer held.
- **Revises.** `[A31]` (`T` = 630), `[A58]` (the grid).

### [A62] Graph v2, every endpoint a leaf off the aisles, a one-way loop and a U-shaped flow (Design change, thesis text edited 2026-10-26, uncommitted)

- **Where.** `sec:impl:instances` (Chapter 4), `app:instances` (Appendix D: summary, setting,
  `app:instances:method`, results, `tab:instances`, conclusion and `app:cal:roles`).
- **What the edit says.** Every storage, delivery, receiving and parking vertex is a leaf with
  one edge to the aisle beside it, so every warehouse is well-formed by construction and none
  is discarded. Aisles run from a front lane to a back lane, and two one-way rows in opposite
  directions cross the rack area and form a loop with no leaf on it. Every other edge is
  two-way. Some aisles stop short of the back lane, and one link per pair of neighbouring
  aisles in each block joins them at a row drawn from the seed. Delivery vertices on the
  front wall, receiving vertices from one front corner, parking from the opposite back corner,
  a U-shaped flow. 16 m walkable vertices with the leaves on top. The shelf count follows from
  the rack faces (58, 230, 575 and 1356), and a shelf may hold several SKUs.
- **Why.** The queue of 2026-10-23 showed that storage could hardly change trip length, and
  that a robot serving a shelf blocked the aisle (`notes/queue_findings_2026-10-26.md`,
  sections 2 and 3). Model revision decisions D1 to D6
  (`active/model_revision/README.md`, `02_graph.md`). Van Knippenberg et al. (2021),
  Section 4 and Figure 4, checked in the paper: start and goal nodes have one or two
  neighbours, and the two uni-directional central lanes carry none except at their ends.
- **Result.** Test A (`results/tests/A_graph_v2/`): 50 of 50 seeds well-formed at every fleet,
  each from the first layout. Trip distance 6 to 37 at 8 agents, 5 to 131 at 64. At 8 agents
  and load 0.12, demand storage beats fixed by 14 % on pick service time, random beats fixed
  by 18 %, and demand is 4.5 % behind random. Travel per pick drops by under one step.
- **Open.** A source for the U-shaped flow (Bartholdi and Hackman, to check, TODO in both
  places). Closed for the chapter by `[A70]`, which ends the U-shaped flow (Appendix D still says U). `warehouses.png` still shows the old layout (step 09). The text mentions no earlier
  layout (author, 2026-10-26). The thesis is not committed.
- **Code.** PR #193 (`feat/graph-v2`), with the random put-away rule of test A in PR #194.
- **Revises.** `[A57]` (roles drawn at random on the aisles, m/2 storage vertices, every edge
  two-way, layouts discarded until well-formed).

### [A68] Shipping to a dock, and the order service time as the result (Design change, thesis text edited 2026-10-27)

- **Where.** `sec:pf:tasks` (order lines, the three task kinds, the task definition, the stock
  condition), the roles paragraph of `sec:pf:env`, the scope list (D13's item "Nothing after the
  delivery vertex" replaced by "No packing"), `sec:pf:measures` (the result, the service time
  paragraph with `eq:ordercompletion` and `eq:meanservice`, the split, the keep-up check,
  `tab:measures`), `app:measures` (Appendix C, the old order completion paragraph removed) and the
  notation table.
- **What the edit says.** The delivery vertex holds an order's units until its last line is
  there, then a shipment carries the whole order to a receiving vertex, where it leaves. A
  shipment is a third kind of task, released when the order's last pick is delivered, served
  like a pick or a put-away. The receiving vertex of every shipment and put-away is drawn at
  random. The result $\bar\zeta_T$ keeps its symbol and its place in `eq:rqformal`, and is now the
  mean order service time, from an order's release until it leaves at a dock. The per-task
  service time stays, to explain the result and for the reproduction of Ma et al. Shipments count
  with the picks in the keep-up check.
- **Why.** The order is what the customer waits for, and the trip out loads the docks that inbound
  stock also uses, so leaving it out (D13) hid crowding the storage rule causes. Model revision
  D21 (`active/model_revision/12_flow_and_start.md`), and choice 1 of `12_thesis_drafts.md`,
  agreed by the author 2026-10-27. A random dock because which dock a truck uses does not depend on
  where the stock goes.
- **Rejected.** Keep the mean service time of picks as the result, which leaves the docks out of it.
- **Code.** Branch `feat/flow-and-start` (`e0090d0`): `shipping` and `dock_choice` in the arrival
  settings, ship tasks in `environment/multi_agent_env.py`, `order_metrics` ending at the dock.
  Still to change: the summary of `training/evaluate_run.py` leads with the gain in pick service
  time, it must lead with the order service time.
- **Revises.** D13 and `[A50]` (the mean service time of picks as the result), and `[A46]` (order
  completion as the longest service time among an order's tasks, reported only).

### [A69] One random start for every rule, class-based homes for fixed storage (Design change, thesis text edited 2026-10-27)

- **Where.** `sec:impl:instances` (the start paragraph), `sec:pf:storage` (the home shelf of
  $F_{\mathrm{fix}}$), `app:horizon:setting` (Appendix H, the warm-up).
- **What the edit says.** Every rule starts from the same $x_0$, each SKU alone on a shelf drawn at
  random for the seed with one refill plus its safety stock. Half the shelves start empty. The home
  shelves of $F_{\mathrm{fix}}$ are chosen once from the popularity at $t = 0$, the most popular SKUs
  nearest the delivery vertices, and are not the shelves of $x_0$. Training and evaluation start the
  same way, and evaluation measures after a warm-up (length TBD) in which the storage rule's refills
  replace the start.
- **Why.** The old start put the popular SKUs nearest the delivery vertices for every rule, so the
  start decided most of where stock was and the rules made few decisions of their own (watching a
  run, 2026-10-26). Model revision D22, and choice 2 of `12_thesis_drafts.md`, agreed 2026-10-27.
  Homes that followed a random start would make fixed storage random dedicated storage, a weak
  baseline for the main result.
- **Rejected.** An empty start (every slot placed by the rule, but the first thousands of steps are
  filling), and homes that follow the random start.
- **Code.** `initial_placement: random_slots` on `feat/flow-and-start`. Fixed storage's homes from the
  class-based placement: commit `b44db09` (`fixed_homes`). The step 12 sweep started 2026-10-27
  12:12 ran before that change, so its fixed storage had random homes.
- **Revises.** D19 (start fill 0.4, the SKU count derived from it) and `[A35]`/`[A38]` (the start
  as the class-based placement applied once, homes as the shelves of $x_0$).

### [A70] Delivery vertices on random rack faces, receiving vertices along the left wall, the put-away leg over every dock (Design change, thesis text edited 2026-10-27)

- **Where.** `sec:impl:instances` (the paragraph that was the U-shaped flow, its TODO removed),
  `sec:method:storage` (the trip distance in words, twice), `eq:tripdistance` (Appendix C).
- **What the edit says.** The delivery vertices take rack faces drawn at random for each seed. The
  receiving vertices are spread evenly along the whole left wall. Stock comes in and orders leave
  there, so work runs from the left wall to a shelf, to a delivery vertex and back. The first leg of
  $d^{\mathrm{trip}}(v)$ is the mean distance over the receiving vertices, since a refill's dock is
  drawn at random. At 8 agents $d^{\mathrm{trip}}$ runs from about 11 to 34 steps, the means over 50
  seeds of the smallest and largest (`results/D_warehouses/step12/summary.md`).
- **Why.** Fixed delivery vertices on the front wall made every run's traffic meet at the same
  vertices, and the docks in one corner sent every refill to the same dock (dock 132, watching a run on
  2026-10-26). With random docks, the nearest dock is not where a refill comes from, so the mean is the
  trip the rules should weigh. Model revision D24, the author's note on the docks (2026-10-27).
- **Rejected.** Random places along the front wall only, which keeps "near the front is good" true in
  every layout. The nearest dock in `eq:tripdistance`, which favours shelves near one dock that only
  some refills use.
- **Check.** Every seed at 8, 16, 32 and 64 agents is well-formed at the first layout drawn (instance
  report, 50 seeds per fleet).
- **Code.** `station_placement: rack_faces` and `dock_placement: left_wall` in graph v2 (`e0090d0`),
  `DrawnDocks` for the mean over the docks (`2817ca7`). The step 12 sweep started 2026-10-27 12:12 ran
  before `2817ca7`, so its rules weighed the nearest dock.
- **Revises.** `[A62]` (delivery vertices on the front wall, receiving vertices at one front corner, a
  U-shaped flow) and `[A47]` (the first leg from the nearest receiving vertex).

### [A71] Two shelves per SKU, the other rack faces parking (Design change, thesis text edited 2026-10-27)

- **Where.** `sec:impl:instances` (the shelves, and the counts of parking vertices and SKUs).
- **What the edit says.** After the delivery vertices are drawn, $2|\mathcal{K}|$ shelves are spread
  evenly over the rack faces left, and the remaining faces become parking vertices, so
  $|V_{\mathrm{ep}}| \ge m$. The number of SKUs per fleet is TBD, set so that a SKU of middle popularity
  is refilled about four times per demand cycle.
- **Why.** With a shelf on every rack face there were 58 shelves for 60 SKUs at 8 agents and about 30
  shelves near each delivery vertex, so every rule placed stock next to one and the rules hardly
  differed. Van Knippenberg et al. have no storage, so the count had no value of its own (Appendix D).
  Two per SKU is the fewest that leaves a second place while a refill is under way. Spread evenly rather
  than at random, so a seed does not cluster its shelves. Model revision D25.
- **Rejected.** A shelf on every rack face.
- **Provisional counts** (instance report, 50 seeds, `results/D_warehouses/step12/`): 40 shelves and 21
  parking vertices at 8 agents, 640 and 742 at 64, with 20 and 320 SKUs. Final counts after the sizing.
- **Code.** `num_storage_vertices` for graph v2 (`e0090d0`).
- **Revises.** `[A62]` (the shelves follow from the rack faces, 58 to 1356, $|V_{\mathrm{ep}}| = m$).

### [A72] An idle robot moves to an endpoint only when it is in the way (Design change, thesis text edited 2026-10-27)

- **Where.** The roles paragraph of `sec:pf:env`, `sec:pf:observations` (a paragraph after the
  distance label), `eq:currenttarget` (Appendix C, two more cases), `sec:method:rl` (the reward of an
  idle agent), the notation table ($q_i(t)$, new $y_i(t)$).
- **What the edit says.** A robot without a task keeps its own vertex as its target. When it stands on
  the pickup or delivery vertex of an unfinished task, or another robot was stopped from moving onto its
  vertex, its target becomes the nearest free endpoint $y_i(t)$ until it arrives or gets a task. The
  shaping term rewards it for getting closer, with no wait cost.
- **Why.** A learned robot with no task targeted its own vertex, so it stayed where its last task ended,
  often on a delivery or receiving vertex, and "an idle robot waits at an endpoint, where it blocks no
  one" held for Token Passing only (README "Still open", 2026-10-26). Token Passing's own rule covers
  only the delivery vertex of an unassigned task, because its task rule never hands out a task whose
  ends are taken. Model revision D26, refined by the author 2026-10-27.
- **Rejected.** Sending every idle robot to an endpoint at once, which adds trips and differs from Token
  Passing. Copying Token Passing's trigger word for word, which leaves a pickup blocked.
- **Code.** `idle_parking` in the experiment section (`e0090d0`), on in `configs/step12/`.

### [A73] A new warehouse every episode (Design change, thesis text edited 2026-10-27)

- **Where.** `sec:impl:instances` (the seed sentence), Appendix J (the seed split).
- **What the edit says.** Every episode plays the warehouse of its own seed. Training sees one warehouse
  per episode of the budget, 250 at 500 000 steps of 2000-step episodes, and the validation and test seeds
  play warehouses no run trained on. Every controller and storage rule plays the same warehouse on the same
  seed, so the comparison stays paired. Each training seed is its own warehouse, and the window tables of
  every warehouse are built before training.
- **Why.** The code fixed one warehouse per fleet (seed 42), while Appendix D's seed split read as one per
  seed. The generator exists to give a family of irregular warehouses, so the claim is about that family,
  and a test on unseen layouts shows whether the router learned to route rather than one map. One per
  episode is the most layouts a fixed budget shows. Model revision D27, agreed 2026-10-27.
- **Rejected.** One warehouse per fleet. A smaller pool seen several times, kept as the fallback if
  training does not settle.
- **Code.** `warehouse_per_seed`, `training/warehouses.py`, `StoredWindowLookup` (`e0090d0`),
  `prepare-warehouses` (later on the same branch).
- **Revises.** The fixed instance seed of `[A57]`/`[A62]`.

### [A74] Stacked rack blocks of four rows, irregular aisles in every block (Design change, thesis text edited 2026-10-27)

- **Where.** `sec:impl:instances` (the layout paragraph, the shapes per fleet). Appendix D still to follow.
- **What the edit says.** The rack area is blocks of four rack rows, a two-way cross lane between
  neighbouring blocks and the one-way loop at the centre. A larger warehouse gets more blocks and aisles,
  not deeper ones, so a shelf is within four steps of a lane at every fleet size. In each block the outer
  aisles run lane to lane and every inner aisle hangs from the lane on the side of the loop at a length
  drawn from the seed. 6 aisles and 2 blocks at 8 agents, 7 and 4 at 16, 10 and 6 at 32, 15 and 8 at 64.
- **Why.** The old growth deepened two blocks around one loop (4 rack rows at 8 agents, 24 at 64), so
  congestion grew with the fleet partly because of the layout, which muddies any comparison across fleet
  sizes. The lower block was full in every seed, so the bottom half looked the same everywhere (the author,
  watching the layout, 2026-10-27). Model revision D28.
- **Rejected.** Deeper blocks around one loop. More one-way pairs, which complicate routing for little
  gain. Shelves along the central pair, which would block the loop (D3).
- **Code.** `e1f6c2c` (irregular lower block), `9bc3bc4` (`num_blocks`, `v2_stacked_shape`). The old layouts
  build bit for bit as before (27 instances compared).
- **Revises.** `[A62]` (two blocks around one pair, the lower block full).

### [A75] The SKU count, the refill size and the safety stock (Design change, thesis text edited 2026-10-30)

- **Where.** `sec:impl:instances` (the SKU count, the drift as a share, the start stock),
  `tab:evalparams` (Appendix B), `tab:notation` (Q), Appendices E, F and G (the step 12 sweep).
- **What the edit says.** Q = 12 units at every fleet. The SKU count is 250 x the main load, rounded to a
  multiple of 20, so every SKU is refilled about four times per demand cycle and the 5 % drift is a whole
  number of SKUs (the ranking goes round in exactly 4000 steps). Every SKU starts with one refill plus the
  safety stock of the most popular rank.
- **Why.** The step 12 sweep (`results/G_storage/README.md`). The refills follow from the orders,
  12000 x load / (n Q) per cycle, matched by the sweep within 0.2. One Q keeps put-aways the same share of
  trips at every fleet. With 30 and 50 SKUs the ranking went round in 3000 and 5000 steps. The safety stock
  sized at each SKU's starting rank left 6 to 14 % of orders waiting at Q = 15, and sizing it at the top rank
  brought fleet 8 to 0.0 % with picks 14 % faster. Model revision "D25, sized" and "D25, safety stock".
- **Rejected.** A Q per fleet (put-away share 9 to 17 % by fleet). Large Q to hide the waits, which leaves
  under one refill per cycle.
- **Code.** Not yet: `refill_starting_stock` (top rank), the configs.

### [A76] Each SKU belongs to one delivery vertex (Design change, thesis text edited 2026-10-30)

- **Where.** `sec:method:storage` (the trip distance and its reason, replacing the stand-in of `[A55]`),
  `sec:impl:instances` (the delivery vertex count, how an order picks its delivery vertex, the
  fixed homes), the scope item "SKUs ordered independently" in `2.Introduction.tex`, `eq:tripdistance`
  (Appendix C, now $d^{\mathrm{trip}}_t(k,v)$ with $\hat h_t(k)$), Appendix D (the shelf-only trip relabelled
  `eq:shelftrip`), `tab:notation` ($h(k)$), `tab:evalparams`, Appendix F.
- **What the edit says.** Each seed splits the SKUs at random over the delivery vertices, 10 each, so there
  are |K| / 10 delivery vertices, each with its own section, fixed for the run. An order picks its delivery
  vertex at random and draws its lines from that vertex's SKUs by popularity. The demand rules read the
  SKU's delivery vertex from the last storage period's lines. Fixed storage places its homes near h(k)
  and never moves them. Kept simple by the author (2026-10-30), no swaps, model revision "D29, simplified".
- **Why.** With a random delivery vertex per order the rule's best shelves were only 3 to 10 % closer in
  practice than an average shelf, so storage had no place to aim for (step 12 sweep). Model revision D29.
- **Rejected.** The mean over the delivery vertices, as `[A70]` does for the docks, which leaves storage
  little to gain. A soft link, or fewer lines per order, which with m/2 delivery vertices leave 2 to 5 SKUs
  per vertex.
- **Code.** Not yet.
- **Revises.** `[A55]` (the second leg as a stand-in), `[A70]` (m/2 delivery vertices, the nearest one).

### [A77] The warehouse scales with the fleet, and each section has four workstations (Design change, thesis text edited 2026-10-31)

- **Where.** `sec:impl:instances` (shelves and workstations, the SKU count, the sections, Q in the
  starting stock, the homes of F_fix), `sec:method:storage` and `eq:tripdistance` in Appendix C (the
  second leg), the Token Passing paragraph of `sec:method:controllers`, the orders text and a new
  scope item in `2.Introduction.tex`, `tab:notation` (h(k)), `tab:evalparams` (Appendix B).
- **What the edit says.** Everything grows with the fleet. Per agent 16 walkable vertices, 5 shelves,
  2.5 SKUs, half a workstation, half a dock and one parking vertex, so 20, 40, 80, 160 SKUs and 40,
  80, 160, 320 shelves at 8, 16, 32, 64 agents, two shelves per SKU. Each SKU belongs to a section of
  20 SKUs, a random split per seed, and each section is served by 4 workstations on neighbouring
  rack faces. An order picks one workstation at random, draws its lines from that workstation's
  section, and every line goes there. h(k) is now the section's workstations, and the second leg
  of the trip is the mean distance to them. Q = 10, so put-aways are a fifth of the trips. Token
  Passing's rule lets one agent head for a workstation at a time, so an order's lines queue there.
  This is kept and stated as a limitation, since the router is not what the thesis tests.
- **Why.** With 10 SKUs per section and 5 lines per order, demand was nearly flat: the top fifth of
  SKUs took 33 % of the lines, against 46 % with sections of 20 and 64 % for one-line orders over
  every SKU (a simulation of the order drawing, 2026-10-30). One rule, everything per agent, keeps
  every warehouse equally full and is easy to state. On the queue: a scratch run at fleet 8 (6
  seeds, load 0.1, Token Passing) gave picks of 212 steps, 187 of them waiting for the workstation,
  with one vertex per workstation, against 36 steps with four entry points per workstation.
- **Rejected.** The SKU count from the load (250 x load in `[A75]`), which keeps the refills per SKU
  equal across fleets but not how full the warehouse is. A shelf on every rack face, which makes a
  large warehouse nearly empty (about 5 shelves per SKU at 64 agents). Several entry points per
  workstation, which removes the queue but changes the warehouse for one router.
- **Cost.** A SKU is refilled less often in a large warehouse, since the load grows more slowly than
  the fleet. The step 12 sweep of 2026-10-31 measures by how much.
- **Code.** slap-mapd-coupling `18fefda` on main (`workstations_per_section`, `Vertex.section`,
  configs/step12).
- **Revises.** `[A75]` (the SKU count from the load, Q = 12), `[A76]` (10 SKUs per workstation, one
  workstation per section, the second leg to one vertex), `[A71]` (two shelves per SKU, now 5 per
  agent over 2.5 SKUs per agent).

### [A78] The network reads distance as a difference from the robot's own vertex (Design change, thesis text edited 2026-11-02)

- **Where.** `sec:method:model` ("What the network reads" and a new paragraph "Distance as a
  difference", new `eq:relativeeta`), `eq:features` in Appendix C, `tab:notation`. Same day, from the
  same review of the network: a "No memory" paragraph at the end of `sec:method:model`, one line on
  the pooled mean in `sec:method:controllers`, "close to the target" in `sec:method:rl` with the
  1 - gamma note, and L = 0 to 5 in Appendix J (`app:training:method`, `tab:app:rounds`).
- **What the edit says.** Each vertex gets its distance to the target minus the robot's own
  distance, capped at plus or minus d_obs. The reward's potential still uses the distance itself.
- **Why.** The distance is to the target, not to the robot, so it is large on every vertex in view
  (about 30 in fleet 8, over 50 in fleet 64), next to features that are 0 or 1. The move only
  depends on the difference, which was hidden in two large numbers. Small numbers centred on zero
  train better with PPO. The cap gives the feature the same range under every controller, as the
  crowding number has, since the centralised window is the whole warehouse.
- **Rejected.** Dividing the distance by d_obs, which shrinks the numbers but still hides the
  difference. No cap, which leaves values as large as the warehouse in the centralised window.
- **Cost.** The robot sees which way is closer but no longer how far it is from its target in
  total, so the value head cannot tell 2 steps left from 40. The author keeps it so (2026-11-02):
  the move only needs the direction. Rejected with it: the robot's own distance as one extra scaled
  number next to the crowding number. Memory and speed are unchanged. The policy can still take a
  step back for a bigger gain later.
- **Code.** Not written yet. `environment/observation.py` (the feature) and the tests that check its
  values. Do it before the step 5 training runs.

### [A79] The shaping potential at t+1 is read after assignment and parking (Correction, thesis text edited 2026-11-04)

- **Where.** `sec:method:rl`, the paragraph after `eq:reward`, and one new paragraph after it.
- **What the edit says.** Phi_i(t+1) is the potential the robot sees at t+1, after new tasks and
  parking vertices are handed out. A free robot's target is its own vertex, or its parking vertex
  when it stands in another robot's way (D26).
- **Why.** The code computed the reward before assignment and parking, so the jump in the
  potential when a robot got a new target was never charged. The shaping then no longer cancelled,
  which Devlin and Kudenko's guarantee needs. Each task carried a free bonus of about its distance
  to the shelf. With D26 an idle robot could earn it again and again by standing in the way, a loop
  the policy can learn. A fleet 8 check with a robot that always steps towards its goal (2000 steps)
  found 12 jumps the reward never charged, adding up to -95.
- **Rejected.** Leaving free robots out of the shaping, which removes the parking loop but not the
  free bonus of every task.
- **Cost.** A robot pays a one-off amount when it gets a task. It does not choose its tasks, so no
  best behaviour changes, but the value head has to learn the drop.
- **Code.** `environment/multi_agent_env.py::step`: the rewards move after `_release_and_assign`
  and `_update_parking`, and the parking target is read before and after the step, not once. A test
  checks that the potentials match from one step to the next.

### [A80] Raising the move cost above the wait cost (Rejected 2026-11-10, thesis text removed)

- **What was tried.** c_move = 0.25 against c_wait = 0.2 (edited 2026-11-04), so that a blocked
  robot waits instead of stepping away and back. With c_move = 0.1 stepping away and back costs 0.2
  over two steps against 0.4 for two waits, and the fleet 32 decentralised runs of 2026-11-04 did
  that before they collapsed (tasks done 113 at iteration 4, 1 at 16).
- **Why rejected.** It froze the robots instead. Fleet 8 decentralised fixed_only, 25 iterations
  each, one seed (`~/thesis_runs/training_fixes_test/ablation/`): with the reward order of `[A79]`
  alone the run reached 155 tasks done per episode at iterations 21 to 25 and 33 % standing still.
  Adding c_move = 0.25 gave 4 tasks and 79 % standing still. The run without any fix (main
  `514624c`) gave 182 tasks and 37 %.
- **Now.** c_move stays 0.1 and `[A43]` stands. The stepping back and forth is left to the
  following rule of `[A81]`, which removes many of the blocks behind it. To check again on fleet
  32, where the collapse happened.

### [A81] Conflict resolution lets a robot follow a robot that leaves (Design change, thesis text edited 2026-11-04)

- **Where.** `sec:method:resolution`, the rule and the two paragraphs after it.
- **What the edit says.** A robot that moves onto another robot's vertex is handled after that
  robot. Of the robots that are ready, the priority order decides. Robots whose chain of wants
  closes into a circle (a swap is the shortest) wait. The claim mask is unchanged and stricter, so
  the centralised and section-based joint actions are accepted whole.
- **Why.** Under `[A53]` a robot could not move onto the vertex of a robot later in the order even
  when that robot left, so following another robot in an aisle cost a wait and the override
  penalty. The robot cannot see its priority, so the penalty looked random to the policy. The
  decentralised arm had a 10 to 20 % override rate against about 0 % for the others, and blocked
  moves towards the target fed the stepping back and forth seen in the fleet 32 runs (`[A80]`).
- **Rejected.** Leaving it and naming it as a limitation.
- **Cost.** A robot ahead in a chain is handled before robots earlier in the order, so it can win
  an empty vertex against them. Circles of three or more robots still wait.
- **Code.** `resolution/conflict_resolution.py::resolve_conflicts` (`move_blocked` stays the claim
  mask), tests in `tests/unit/test_conflict_resolution.py`.
- **Revises.** `[A53]` (the rule, the claim-mask wording).

### [A82] The network also reads the distance to the target, scaled (Design change, thesis text edited 2026-11-04)

- **Where.** `sec:method:model` (a paragraph "How far the target is" and the scaled label after
  `eq:relativeeta`), `eq:features` in Appendix C.
- **What the edit says.** Each vertex also gets eta_i(v,t) / 50, as in van Knippenberg et al.
  (2021), next to the relative label of `[A78]`. The same 50 in every warehouse.
- **Why.** With the relative label alone the robot cannot tell 2 steps from 40, so the value head
  cannot see a value that grows with the distance (the cost noted in `[A78]`). Dividing by one
  fixed number keeps the feature near 0 to 1 next to the 0/1 features, which `[A78]` was about.
- **Rejected.** Raw distances (the scale problem of `[A78]` again). Dropping the relative label.
- **Cost.** One more feature (9 per vertex). Old checkpoints no longer load.
- **Code.** `environment/observation.py` (`DISTANCE_SCALE`), `models/gnn_encoder.py`
  (`NODE_FEATURE_DIM` 9), `models/local_subgraph_encoding.py`, `models/window_tables.py` (the
  compact "eta" holds both labels).
- **Revises.** `[A78]` (its rejected option).

### [A83] Readability pass on the introduction, and the research questions on hold (Design change, thesis text edited 2026-11-10, uncommitted)

- **Where.** `2.Introduction.tex`, the whole introduction and project description. Tagged `% [A83]`.
- **What the edit says.** One name per idea: "demand storage" (not adaptive or demand-only),
  "congestion-aware storage" closes the loop. The link between the layers is told with a concrete
  example. Orders are told first, then the pick task they create. Each measure is tied to the
  question it answers. Decision time, put-away service time and orders finished leave the
  introduction. The contribution paragraph is cut, and its one sentence opens the expected outcome,
  which now lists the three deliverables (model, simulator, measured gain). The main-result
  paragraph keeps the percentage gain and drops the 95% interval (already in the Experiments
  chapter and `eq:rqformal`), the reference sentence and random storage. Nothing is added to the
  Experiments chapter (author, 2026-11-10).
- **Load.** Appendix E builds the warehouse. It uses Token Passing to choose the main load and does
  not answer a research question. The load question is answered by evaluating each trained
  controller at several arrival rates, with no new training. Fleet size stays in the load, for the
  fleet sizes that are trained. The load is given as a share of what the fleet can serve.
- **Research questions, on hold.** New list in the chapter, old list commented out next to it:
  old RQ1 and RQ2 merged into RQ1, old RQ3 and RQ4 become RQ2 and RQ3, old RQ5 becomes RQ4 and is
  no longer conditional. To be revisited once the results are in. Until then the other chapters
  and Appendix E keep the old numbering.
- **Why.** The author's review (`Thesis _comments.pdf`, 2026-11-09). The section used several names
  for the same thing and did not say clearly what the main result is. RQ2 read as a repeat of RQ1.
- **Open, settled in `[A84]`.** The author asks whether a main result on demand storage, which does not close the loop,
  carries the thesis idea of coupling MAPD and SLAP. See `[A44]`.
- **Code.** None.

### [A84] Coupling is tested two ways, and the loop also at a higher load (Design change, thesis text edited 2026-11-10, uncommitted)

- **Where.** `2.Introduction.tex`, the two coupling paragraphs and the new RQ2. `3.ProblemFormulation.tex`,
  `sec:pf:coupling`. `5.Experiments.tex`, the mapping paragraph and `tab:expfactors` (new row).
  Tagged `% [A84]`.
- **What the edit says.** Coupling is tested two ways. One way: demand storage changes where the
  robots drive, and the main result asks whether its gain depends on the controller. Both ways:
  congestion-aware storage reads the traffic and closes the loop. The loop is tested at the main
  load and at a higher load where every controller still keeps up but the aisles are crowded.
  `sec:pf:coupling` no longer says adaptive storage adds the backward path. Only congestion-aware
  storage does.
- **Why.** The thesis idea is the coupling of MAPD and SLAP, but demand storage only works one way,
  and in the step 12 sweep the congestion weight changed nothing (within 2 %) at the main load.
  Avoiding crowded aisles can only help where the aisles are crowded, which the main load may not
  give. A little-effect answer is still a result, and fits the expected outcome.
- **Rejected.** Making the closed loop the main result, given the 2 % finding.
- **Gap.** The higher load is TBD. Choose it from the load test (old RQ4, new RQ3) as the highest
  load where every trained controller still keeps up, not from the Token Passing sweep.
  **Settled by [A146] (2026-11-24, then tagged [A131]):** this rule has no answer, since the learned controllers fall
  behind at the main load. The higher load is 0.9 of Token Passing's capacity.
- **Cost.** Evaluation only. The main setup runs one frozen policy, trained under fixed storage,
  under every storage rule, so no new training.
- **Revises.** `[A44]` (adds the one-way reading and the higher load). Settles the open point of `[A83]`.
- **Code.** The evaluation scripts need the higher load as one more condition for demand and
  congestion-aware storage. Small.

### [A85] Random storage is dropped (Design change, thesis text edited 2026-11-10, uncommitted)

- **Where.** `G.StorageValues.tex`: the subsection `app:cal:random` with its figure
  `fig:app:stockmoments` removed, the refill-size sweep sentence and the conclusion no longer mention
  random storage. `2.Introduction.tex` already dropped it (`[A83]`). Tagged `% [A85]`.
- **What the edit says.** Random storage is not part of the thesis. Fixed storage is the only
  reference the gain is measured against.
- **Why.** The author does not want it, and the thesis should stay as short as it can. Its one job
  was to check that the gain of demand storage comes from knowing demand, not from spreading stock.
  The step 12 sweep answered that clearly (random 48 to 210 % slower than fixed, on every seed), so
  it adds length without supporting a research question.
- **Rejected.** Keeping the stock moments figure with only fixed and demand storage. Its text was
  built around random storage.
- **Code.** `scripts/sweep/parameter_sweep.bash` no longer runs the refill-size sweep under
  `random` (the only run that used it, uncommitted on `main`). The evaluation in `bedtime.bash`
  never ran it. The mode itself and `scripts/images/stock_moments.py` stay, unused by the thesis.
- **Revises.** `[A83]` (random storage was to move to the Experiments chapter).

### [A86] Readability pass on the environment, docks, no V_mov, agent from the Problem Formulation on (Design change, thesis text edited 2026-11-10, uncommitted)

- **Where.** `3.ProblemFormulation.tex`: the chapter opening and `sec:pf:env`, the uses of V_mov and
  "receiving vertex" further on. `4.Implementation.tex`, `5.Experiments.tex`: "robot" becomes "agent"
  in the text (comments untouched), V_mov and "receiving vertex" removed. `A.Notation.tex`: the V_mov
  row removed, V_rcv renamed V_dock ("docks"), the role sets, N+(v), d_G, the zones, the location
  and the end vertex now over V. `C.ModelDetails.tex`: V_dock in the trip distance, `eq:onestepcost`
  moved from the `sec:pf:env` group to a new `sec:method:rl` group. `G.StorageValues.tex`: docks.
  Figures `instance_simple`, `instance`, `observation` (legend V_dock, plain vertices "aisle") and
  `conflicts` (agents a_1 and a_2, no formulas, "a_2 waits"), redrawn from
  `scripts/images/m8.py` and `conflicts.py`. Tagged `% [A86]`.
- **What the edit says.** The chapter opens with one sentence and says once that a robot is called an
  agent. The environment is told in words first, then as a graph. Every edge costs 1, so the two
  directions never cost differently and that sentence is gone. The wait-or-move action model is
  only in `sec:pf:agents`. The wait cost is left to the reward. The receiving vertices are called
  docks everywhere, V_dock. V_mov is dropped, because every vertex is a place an agent can stand,
  so the role sets are subsets of V. The Figure 1 caption names the two middle aisles as one-way,
  as the picture shows.
- **Why.** The author's review, 2026-11-10. The opening repeated the introduction, the environment
  had the action model twice, introduced the wait cost before its use and used two names for the
  docks. Figure 2 repeated equations 3 and 4 just above it. "Robot" and "agent" were the same word.
- **Rejected.** Keeping V_mov for a later warehouse with positions agents cannot enter. It can come
  back when such a warehouse exists.
- **Not changed.** The introduction and project description keep "robot". `2.Notation.tex`,
  `tmp1.tex` and `C.ModelDetailsV1.tex` (old versions) keep the old symbols.
- **Code.** None. The code may keep its own names for these sets.

### [A87] Readability pass on where the items are, and the storage update places at most what arrived (Correction and design change, thesis text edited 2026-11-10, uncommitted)

- **Where.** `3.ProblemFormulation.tex`: the chapter opening and `sec:pf:storage`. Figure
  `arrival_storage` (`fig:storageexample`) redrawn from `scripts/images/arrival_storage.py`.
  Tagged `% [A87]`.
- **What the edit says.** The opening is the short picture of the warehouse again, and says once that
  a robot is called an agent. The subsection is told in words first. The storage state stays a
  counting function. Room on a shelf is explained before eq:feasiblestorage. How stock changes is
  three steps (arrives at a dock, the rule picks the shelf, an agent carries it). x^in is explained
  as units on their way ("in" for inbound). The three estimates come before the storage update and
  say who uses them: demand storage the orders, congestion-aware storage also the crossings and
  waits, which come from how the agents moved. The storage update states its three conditions in
  words, then as equations, without "subject to". Each condition has a short name beside it
  (labels `eq:upd:room`, `eq:upd:keep`, `eq:upd:arrived`), and an example on the stock of
  Table I shows all three, including units left unplaced. The objective no longer names a separate x*, it
  is written on x^in. The "simpler map" paragraph, the bullet list and the separate timing paragraph
  are gone. The example follows Figure 3 and is told with demand storage. Figure 3 draws the tea on
  shelves, labels the square as the workstation only and calls panel (b) demand storage.
- **Correction.** The third condition of the storage update was "=", so every arriving unit had to
  get a shelf. The Implementation chapter leaves what fits nowhere unplaced, so it is now "<=", as
  an older draft had it.
- **Kept.** w_hat, explained in one line (the author chose to keep it over using waits or crossings
  alone, 2026-11-10). Equations 7 to 10 stay in the main text, because the storage update is the
  core of the storage side of the model.
- **Why.** The author's review (`Thesis _comments.pdf`). The subsection was abstract, gave
  symbols before their meaning and did not say who uses the estimates.
- **Code.** None for the text. Check that the code also leaves unplaced what fits nowhere.

### [A91] Agents can lock at a workstation on a one-lane aisle, kept as a limitation (Design decision 2026-11-11 and 2026-11-12, thesis text edited 2026-11-12)

- **What happens.** A workstation hangs off an aisle by a single edge ([A62]). When that aisle is one
  lane wide, agents bringing lines to the workstation queue on the aisle. The agent at the
  workstation then wants the aisle vertex the first agent in the queue stands on, and that agent
  wants the workstation. That is a swap, the shortest circle of `sec:method:resolution`, so both
  wait. The queue behind blocks the only way out, so nothing breaks the circle unless an agent
  chooses to back out. The section around that workstation stops, and the rest of the fleet keeps
  working. Seen in the traces of 2026-11-11 (`~/thesis_runs/training_fixes_test/`, fleet 8 and
  fleet 32, [A90] reward), for example test seed 200000.
- **How often the layout occurs.** Over the 258 warehouse seeds of each fleet, a section with all
  four of its workstations off a one-lane aisle vertex (degree 3 or less) occurs in 35 seeds at
  fleet 8 (14 %) and 70 at fleet 32 (27 %). Of the six test seeds, 200000 and 200005 have it at
  both fleet sizes.
- **Token Passing is not affected.** Its paths keep a vertex from one step before arrival to one
  step after leaving, and every warehouse is well-formed ([A28], `app:wellformed`), so it does not
  lock. The limitation is one of the learned controllers on this family of layouts.
- **Rejected: a cap on tasks per workstation.** A rule that gives a workstation at most k open
  tasks at a time (k = 1 and k = 4 were discussed) was coded in `~/worktrees/workstation-cap`
  and stopped before it ran in full. It changes the assignment rule that every controller shares,
  and it fights the order model, where all lines of an order go to the same workstation. van
  Knippenberg et al. (2021) have no such rule either. Not used.
- **Rejected: rebuilding the layout.** Making the aisles two lanes, or the workstations not hang
  off one-lane aisles, would remove the lock but means a new warehouse sweep with Token Passing.
- **Decision (author, 2026-11-11).** Keep the layout and the rules. Train the controllers as they
  are, so that whether they learn to back out is part of what is measured. State it as a
  limitation, and report it in the results.
- **What is reported.** The number of locked test seeds per controller and storage rule, next to
  the keep-up check. Under RQ4, whether messages make it rarer. A two-seed test at fleet 8 with
  congestion-aware storage (`fleet8_congestion` and `fleet8_congestion_comm`) is all there is so
  far, three seeds. By the rule below, two of three seeds lock without messages and none with them,
  and with messages the fleet finished more tasks (91 against 43, 155 against 107, 201 against
  143). An earlier version said messages did not prevent the lock. It used a looser test (one agent
  standing still for 50 steps) and is corrected. Numbers and commands in
  `results/limitations/workstation_lock/README.md`.
- **Decided (author, 2026-11-12).** A seed is locked when at least two agents each hold the same
  task for 500 steps or more at the same time. A locked seed counts as not keeping up. The
  evaluation uses 20 test seeds (5 of them have the layout at fleet 8), which needs an option in
  the code, since the trained runs store 6. The mechanism and the figure `workstation_lock` go in
  the Implementation chapter beside conflict resolution. Review PDF
  `active/readability_review/review_workstation_lock.pdf`, approved 2026-11-12.
- **Where.** `4.Implementation.tex`, `sec:method:resolution`: the paragraph on a lasting circle,
  figure `fig:workstationlock` (`Images/workstation_lock.png`, from
  `scripts/images/workstation_lock.py`) and the paragraph that walks through it.
  `5.Experiments.tex`: the keeping-up and communication mockups and a threat to validity. All
  tagged `% [A91]`.
- **Why the decentralised controller does not back out (added 2026-11-12, author).** It is
  credited with its own reward only, so backing out for another agent gains it nothing, while
  the section-based and centralised controllers share the reward of the agents that choose
  together. The congestion term charges crowding, the same whether an agent waits or backs out,
  and the override penalty falls on the agent that wants to leave, not on the one that blocks it.
  So messages (RQ4) are its only way to learn it. Rejected for now: a larger congestion weight
  (does not point to the move that helps) and a penalty on the blocking agent (a new reward of the
  thesis's own, and every run would restart). A shared reward for the decentralised controller
  is named as future work in the threats to validity.
- **Code.** None. The cap branch `feat/workstation-cap` is not merged.

### [A93] Congestion is measured as the time picks stand still at each shelf (Design change 2026-11-13, thesis text edited 2026-11-13)

- **Why the old signal went.** Congestion-aware storage read, for each edge, crossings times waits
  per step (`\hat\mu_t(e)\,\hat w_t(e)`). That number is about 1e-4 per edge against a trip of about
  29 steps, so it never moved a shelf. Only 18 to 34 of 782 edges see a wait in a storage period, so
  the shelf order it gives changes almost completely each period. Under Token Passing a pick stands
  still 1 to 2.5 steps, and most of its time is the wait for an agent, on no edge. Waits per
  crossing, crossings alone, workstation pressure and their mix did no better than demand storage
  with Token Passing (fleet 8, 10 seeds).
- **What replaces it.** `\hat\omega_t(v)`: each finished pick counts the steps its agent stood still
  (the blocked part of `eq:split`) and notes them on the shelf it came from. A period's reading is
  the mean over the shelf's picks, and `\hat\omega_t(v)` is the plain average of the shelf's last
  five readings (author chose this over keeping one fifth of each new reading, which works about
  the same but is harder to explain). One period alone has about eight picks per shelf at 8 agents.
- **Where it acts.** The score becomes `\hat\rho_t(k) (d^trip + \beta \hat\omega_t(v))`, `\beta = 1`,
  and `K = \sum \hat\rho_t(k) \hat\omega_t(v) x^new`. Both terms count steps. Under
  congestion-aware storage a line also picks from the shelf with the least distance plus
  `\hat\omega_t(v)`, so the loop closes on every order line and not only every `\Delta` steps.
- **Demand stays on the nearest shelf (author, 2026-11-13).** Demand storage knows only the orders.
  Picking by standing still would make it read congestion too, and the gap to congestion-aware
  storage would no longer show what reading congestion adds. The nearest shelf is the plain rule
  without traffic knowledge. This also keeps every fixed and demand run valid.
- **Not averaged: the demand estimate.** With Token Passing, averaging `\hat\rho_t` over periods
  made no difference (+0.2 against -0.2 percent, fleet 8, 20 seeds), so congestion-aware storage
  reads the same `\hat\rho_t` as demand storage.
- **Evidence.** Policies trained under demand storage, best checkpoint by training tasks, 5 seeds,
  4000 steps with 1000 left out. With the signal in storage and picking, standing still per pick
  fell on every seed: fleet 8 decentralised (ck24) 21.0 to 17.3, tasks equal, service 294 to 244;
  fleet 16 section (ck25) 32.5 to 29.1, tasks 361 to 384. Fleet 16 decentralised (ck23) and fleet 32
  decentralised (ck2) jam over long runs and cannot be read (author: fleet 16 decentralised needs
  messages). Rows and scripts in `results/G_storage/a93_first_look/`.
- **Thesis text.** `3.ProblemFormulation.tex` (what the rule knows, `eq:storageupdate`, K, the
  pickup rule under congestion-aware storage and why demand keeps the nearest shelf, the loop),
  `3.Background.tex`, `4.Implementation.tex` (`eq:storagegreedy`, the estimate paragraph, the [A36]
  paragraph removed), `C.ModelDetails.tex` (`eq:estimates`, the pick order, the measures note),
  `G.StorageValues.tex` (`app:cal:beta`), notation and parameters. Tagged `% [A93]`. Review:
  `active/readability_review/review_shelf_blocking.pdf`. Open in the text: the Token Passing and
  learned numbers of `app:cal:beta` (TODO comments).
- **The loop figure and the names (author, 2026-11-13).** `fig:loop` is now `shelf_loop.png`
  (`scripts/images/shelf_loop.py`), the tea example of `fig:storageexample` one period later: picks
  queue at shelf A, so the next line takes C and the new tea goes to the quiet aisle. It replaces
  the box diagram of `loop.tex`, which repeated the Introduction and `fig:methodloop` and never
  showed standing still. `K` is renamed the *blocking cost*, because since [A93] it charges blocking,
  not crowding (it was the crowding cost, and the congestion term in the Background). `\delta_i(t)`
  is the *crowding feature* everywhere (it was also the congestion feature and the crowding number),
  and the reward's last term, which charges it, is the *crowding term* (was the congestion term).
  Its weight is `n_{\mathrm{crowd}}` (was `n_{\mathrm{cng}}`, which looked like `F_{\mathrm{cng}}`). The
  code keeps its own name for the weight.
  Storage reads standing still and not the crowding feature, because a crowd that keeps moving costs
  no time. A storage rule on `\delta` itself was not run. Review:
  `active/readability_review/review_loop_figure.pdf` (v3).
- **RQ2 and the Introduction (author, 2026-11-13).** The goal is unchanged, but closing the loop now
  acts in two places. RQ2 reads "storage also avoids shelves where robots get blocked" (was "avoids
  crowded aisles"), and the Introduction says the rule steers both new stock and picks away from
  those shelves. RQ2 measures both parts together (option a). This is said in the RQ2 results and
  listed as a threat to validity. Splitting them (Token Passing with only the placement or only the
  pick part, Appendix G) was option b, left for when the `app:cal:beta` reruns happen.
- **Implementation check (author, 2026-11-13).** The same kinds of error fixed in
  `4.Implementation.tex`: arriving units go in whole refills of Q onto the first shelf with room
  (the code's `rule: refill`, `_put_away` with `whole`), not "as many as fit"; the loop's step 1 and
  one sentence in "Where arriving stock goes" now name the pickup rule under congestion-aware
  storage; "crowding number", "adaptive storage" and Token Passing's "delivery" renamed; Token
  Passing also runs under demand storage (was "fixed storage" only); the storage score is used at
  each storage update, the pickup rule every timestep. Open: the workstation lock figure uses runs
  trained under the old signal.
- **Refills in the Problem Formulation and the figures (author, 2026-11-13).** "How stock changes"
  says stock comes in refills of Q, each whole onto one shelf as one put-away. The storage update
  example uses three refills of 3 tea (6 of 9 placed) with `storage_update.png` beside it
  (`fig:storageupdate`). Stage 1 of `methodloop.pdf` names the pickup rule. An Overleaf tab opened
  before a push reverted `app:cal:beta` (`76033fe`); the merge kept the new text.
- **Figures and names (author, 2026-11-13).** "Adaptive storage" replaced in the main chapters by
  demand storage, both rules by name, or the rule F in the formal research question. Figures (review
  `active/readability_review/review_figures.pdf`): `controllers_window.png` merges
  `controllers_example.png` and `congestion_mini.png` (`fig:controllers-example`, `fig:congestion`
  gone); `architecture_compact.pdf` moved to Appendix C (`app:controllers:sources`); the tea example
  `arrival_storage.png` redrawn with a dock and slot-box shelves by `shelf_loop.py` (`arrival_storage.py`
  removed), and `shelf_loop.png` with the dock on the left, because with the dock on the right the
  empty shelf of the right aisle was the shortest trip and demand storage would not have chosen A.
  `observation.png`: the aisle vertices are v and w (were B and C, which name shelves).
  `instance.png`: shelves B and C carry Table I's stock, the legend says "route of a_2 while tau_1 is
  active" (was "Active set B_t", with the task missing its units).
- **Appendix check (author, 2026-11-13).** Appendix C "The arrivals" and `eq:arrivals` now follow the
  refill rule the runs use (`rule: refill`, `refill_amounts`): one refill of Q for every Q units
  ordered since the last refill, the rest carries over, the (R, nQ) policy of Axsater (2015) with the
  reorder point one refill below the starting stock (citation not checked against the book). It was
  the top-up rule (margin epsilon, floor x_min), which the code keeps but the thesis runs do not use.
  Notation: `y^ord_t(k)` added, epsilon, x_min, rho^unit and q^wait removed. Appendix G: the
  congestion-aware rule described by standing still (was the edge waiting), the weight checked at
  beta = 1 against demand storage (was a sweep 0 to 4), refills in "Shelf capacity", conclusion
  updated. "Adaptive" and "demand-only" replaced in A, C, E, F, G; "robot" is "agent" in C, E, G, H,
  J, L. Review: `active/readability_review/review_arrivals.pdf`. `C.ModelDetailsV1.tex` (unused draft
  with another outline) left for the author.
- **Code.** `slap-mapd-coupling` branch `feat/a93-shelf-standing-still`: `ShelfStandingStill` and the
  per-shelf reading in `environment/storage_estimates.py`, the reading per finished pick and the
  pick rule in `environment/multi_agent_env.py`, the score in `storage/arrival.py`
  (`putaway_congestion`). The instant put-away path still reads the edge estimates and is not part
  of the thesis model. The edge counting itself is still recorded but no longer read on the robot
  put-away paths.
- **To rerun.** Listed in SESSION_CONTEXT.md: the Token Passing `app:cal:beta` and the congestion
  rows of `app:cal:period`, the congestion-regime training at fleets 8, 16 and 32, and decentralised
  with messages at 16. Fixed and demand runs stay valid.

### [A95] Runtime is measured on one machine, the learned controllers on the GPU and Token Passing on the CPU (Design change 2026-11-15, thesis text edited 2026-11-15)

- **Where.** `4.Implementation.tex`, `sec:impl:cost`. `5.Experiments.tex`, the compute environment
  paragraph. Tagged `% [A95]`.
- **What the edit says.** The time per decision is logged on the same machine for every controller.
  The learned controllers run their policy on its GPU. Token Passing runs on the CPU, the hardware it
  is built for, so each method is timed on its own hardware. Token Passing's planning time per
  decision is still what the learned routers' decision time is compared with.
- **Why.** The learned controllers are a GPU workload and were trained and tested with the policy on
  the GPU. Token Passing cannot use a GPU. Timing each on its own hardware still shows whether the
  learned routers decide faster.
- **Rejected.** kappa_T on the CPU for every controller (the author's choice of 2026-11-13). It holds
  the learned controllers to hardware they are not built for.
- **Code.** None. `evaluate --gpu` with 3 test seeds, one policy at a time with nothing else heavy on
  the PC (unit `rt16-gpu`, `~/thesis_runs/runtime_gpu_2026-11-15_fleet16/`, into `runtime_gpu/`).
- **Open.** Token Passing's own time per decision must come from this PC too. Fill the
  "runtime measurement" row of `tab:exp:compute` (RTX 2070 SUPER) once the run is done.

### [A96] The keep-up check counts the work served in the window (Design change 2026-11-16, thesis text edited 2026-11-16)

- **Where.** `3.ProblemFormulation.tex`, "Keeping up" (a new paragraph, eq:throughput and its
  sentence, the measures table). `E.Load.tex`, the check and how a failing run is reported. Notation
  rows in `A.Notation.tex` and `2.Notation.tex`. Tagged `% [A96]`. Review:
  `decisions/active/readability_review/review_served_share.pdf`.
- **What the edit says.** The check compares the tasks finished in the measured window, whenever
  they were released, with the tasks released in it, for picks (with ship tasks) and put-aways apart
  ([A59]). Each share must be at least f_up. New sets R^pick_T, D^pick_T and the same for put-aways
  (D, since calligraphic F is the storage rule class). A failing run is reported by its served share.
  C^put_T is no longer used and left the notation table. f_up stays 0.8 (the author's yes of
  2026-11-16, read as keeping it).
- **Why.** Since [A66] the old check counted only tasks released in the window. A fleet that fell
  behind in the warm-up works through its older tasks in the window, so the old share was near 0
  however much it served. Every learned fleet 16 run read "0 of 20" and the arms could not be told
  apart, although centralised fixed never went more than about 68 steps without finishing a task.
  The served share asks what the check is for, whether the queue grows or holds.
- **Rejected.** Reporting the share next to the old check. The old check fails every run that fell
  behind early, however much it serves later.
- **Code.** Branch `feat/served-share` (worktree `~/worktrees/served-share`), uncommitted:
  `served_counts`, `served_keep_up_parts`, `RunMetrics.served_share` and its pick and put-away parts,
  `row_keeps_up` reads the shares when a row has them. Tests in `test_evaluator.py`,
  `test_horizon.py`.
- **Open.** (1) Appendix E's capacities and so every fleet's main load were found with the old check.
  Token Passing keeps up with almost no backlog at the main load, so its rows pass either way, but at
  the capacity edge the two checks can differ. Its rows hold no served counts, so checking needs the
  load sweep near the capacity played again. Queued 2026-11-16 (unit `load-served`,
  `~/thesis_runs/load_served_2026-11-16/`, rows in `results/E_load/fleet_<m>/served_check/`). One fleet
  8 seed at 0.15 reproduced the old row exactly, served share 0.99 picks, 0.97 put-aways. (2) The fleet 16 tests are replayed with the new counts
  (`~/thesis_runs/replay_served_2026-11-16/`). Until then `fleet16_results.py` draws an estimate from
  the backlog slope. (3) Fleets 8 and 32 tests have no served counts either.
- **Revised 2026-11-17 (author's yes, review `readability_review/review_served_share_lines.pdf` v4).**
  (1) An order line released in the window that still waits for stock at T counts as one released
  pick. A pick task is made only once its stock is on a shelf, so a fleet whose put-aways fail
  released almost no picks and its pick share read high (fleet 16 decentralised fixed 4.8, 835 lines
  waiting). Option chosen: one per line (a line is 1.03 to 1.18 tasks). Rejected: counting by order
  line, cleaner but new code and every run played again for no change in any verdict, and counting
  only lines released in the window, which brings back what [A96] fixed. Checked on the replay rows:
  no keep-up verdict changes, the pick share lands on the put-away share. (2) Lambda_T counts every
  task finished in the window, whenever released, per step after the warm-up (said in words, no
  warm-up symbol). It counted only tasks released in the window, centralised fixed 0.036 against
  0.143. C_T left the formula and the notation rows. Changes the Regime 1 claim in Appendix L about
  the policy with messages. Thesis: `3.ProblemFormulation.tex` "Keeping up", `A.Notation.tex`,
  `2.Notation.tex`. Code: branch `fix/served-share-lines` (worktree `~/worktrees/served-lines`),
  uncommitted. Old rows are updated from their counts (`num_finished_in_window`,
  `num_waiting_orders`), not replayed. Checkpoints already chosen stay, since validation rows are
  read back.


### [A97] The model's definitions come back from Appendix C, and the idle target is in the Problem Formulation again (Clarity and catch-up, thesis text edited 2026-11-17, uncommitted)

- **Where.** `3.ProblemFormulation.tex`, tagged `% [A97]`: the environment (graph, not grid, vertex
  numbers break ties, reachability against van Knippenberg), agents and collisions (why not a reward
  penalty), where the items are (eq:arrivals, the starting stock, eq:estimates, the rule set
  F and the three rules), orders and tasks (eq:pickuprule), who decides (eq:partition,
  eq:sectionpolicy), what a decentralised agent sees (the idle target, the two forms the policy reads,
  eq:congestion, eq:commgraph), the learning problem (tab:posg, the action list), how a run is scored
  (eq:runtime, eq:decisionproblem), scope (docks without limit, what deadlines and re-tasking would
  change). `C.ModelDetails.tex`: the arrivals, starting stock, the game table and action list, the
  reported measures, the decision problem, "What the model leaves out" and the moved "Definitions in
  full" are removed. The q_i(t) row in `A.Notation.tex` and `2.Notation.tex`. Review:
  `decisions/active/readability_review/review_pf_content.pdf`.
- **What the edit says.** Each definition is in words first, then the equation, with an example on
  numbers the chapter already has. The idle target is in words only: an agent with no task targets its
  own vertex, or the nearest free endpoint while it is in the way. The free-agent condition stays in
  words, without its display.
- **Why.** The chapter had shrunk from about 13,500 words (19 October) to 9,330, and it used symbols
  it defined only in Appendix C (kappa_T, the section-based policy, F_fix and F, the communication
  graph). The author's rule of 2026-10-23 says the model's formal definitions stay in the thesis. The
  idle target of [A72] was lost from the thesis while every config has `idle_parking: true`. The
  author asked that the text not become too complex, so the short forms of the review were taken.
- **Cost.** Against [A52], displayed equations go from 34 to 43, and the chapter to about 10,600
  words.
- **Code.** None. Checked against `origin/main`: `storage/arrival.py` (refills),
  `storage_estimates.py` (last five readings), `observation.py` (crowding denominator, the two
  distance forms), `reward_function.py::current_target`, `idle_parking: true` in every config.
- **Open.** Docks without limit was a TODO in Appendix C and is now stated. Well-formed warehouses
  stay out of the chapter.
- **Revises.** [A52] (definitions moved out), catches up [A72].

### [A98] The Problem Formulation opens with the problem, and the expected outcome names the coupling

**Where.** `3.ProblemFormulation.tex`, opening of Section `sec:problem`. `2.Introduction.tex`, Subsection "Expected outcome".

**What.** The Problem Formulation now opens by naming the three decisions it couples (storage assignment, task assignment, path finding), then states in plain words what is decided, the three limits (room, no collisions, pick only stock on the shelf) and the score (order time, among pairs that keep up). It points forward to `eq:decisionproblem` in `sec:pf:measures`. The expected outcome now says the thesis delivers a coupling of the three problems, and lists the measured answer each research question gives.

**Why.** The formal statement needs symbols built over the whole chapter, so it stays at the end. A reader still needs to know from the first lines what the chapter builds towards. Asked by the author 2026-11-17.

Later the same day the expected outcome also got the predictions per research question, written before the results are read. The centralised controller gaining most comes from `5.Experiments.tex` ("What deciding together changes"). Keeping up and coming close to Token Passing is the author's aim. The RQ2 balance comes from the introduction. The decentralised controller stopping first (RQ3) and messages helping where routes cross (RQ4) follow from the controllers' design.

**Model change.** None. Wording only.

### [A99] Results and Discussion for 8 and 16 agents, served share first

**Where.** `5.Experiments.tex`, Results and Discussion. `L.Results.tex`, 16-agent block and the new `tab:app:locks`.

**What.** Review `review_results_discussion_fleet16.pdf` v5, approved 2026-11-17. Results report 8 and 16 agents side by side, with a 32-agent column left TBD. The learned controllers are compared by served share, because even seeds that pass the keep-up check leave work behind and their orders take 300 to 3200 steps against 150 to 280 under Token Passing. Service time and its gain are reported for Token Passing only, as the order time (the result of the Problem Formulation) with the pick time beside it. New tables `tab:exp:served`, `tab:exp:locks`, `tab:exp:time`, and `tab:exp:rq1` rewritten per fleet. Discussion fills "What was expected" ([A98]) and adds "The load" and "What could have been done differently" (longer training episodes, more training, a way out of locks, imitation of Token Passing).

**Decisions by the author (2026-11-17).** f_up stays 0.8, every result uses it. The main loads stay, because every run used them, and the Discussion says they assumed every controller would keep up. Order time is the headline. Fleet 32 gets its own column. Token Passing at 8 agents is replayed on the test seeds (`~/thesis_runs/tp_testseeds8_2026-11-17`).

**Open.** Token Passing fleet 8 rows still play seeds 0 to 19 until the replay is home (TODO in `5.Experiments.tex`). Fleet 8 centralised fixed (Kaggle). The section-based Regime 1 row in `tab:app:regime1:16` (rerun20). Fleet 32 tests. `fleet16_served.png` to redraw from the revised counts.

### [A100] RQ4 drops its second part, on where routes cross

**Where.** `2.Introduction.tex`, RQ4 in Subsection "Research question". Tagged `% [A100]`.

**What.** RQ4 now asks only whether local communication makes the decentralised controller route better than what a robot sees on its own. The second part, whether that depends on robots close on the graph being the ones whose routes cross, is dropped.

**Why.** Nothing in the thesis measures whether close agents are the ones whose routes cross, and no experiment varies it, so that part could not be answered. Raised in the review `readability_review/review_project_description.pdf` v2, decided by the author 2026-11-17.

**Closed by [A102] (2026-11-18).** The prediction and the Conclusion sentence are reworded there.

**Was open.** The RQ4 prediction in the Expected outcome ("messages should help most where agents close on the graph are also the ones whose routes cross") and the Conclusion sentence in `5.Experiments.tex` ("Messages helped only under fixed storage, not where routes cross in general") still use the idea. Their wording waits for the author.

**Model change.** None. Wording only.

### [A101] Background and Related Work rewritten, Pham and Bera corrected

**Where.** `3.Background.tex`, all of it. `references.bib`, five new entries. Tagged `% [A101]`.

**What.** Review `readability_review/review_background_related_v2.pdf`, approved 2026-11-18. The Background explains ideas only. It has no sentences about this thesis and no forward references. Subsection "Multi-Agent Reinforcement Learning" is now "Reinforcement learning", with many agents in its last paragraphs. Each paper is described once, in the Related Work, with what it found and what it leaves fixed. Wang (2009) is dropped. The weak sources are replaced: Reyes et al. (2019) for the company blog, Ma (2022) for the teaching handout and for NP-hardness (both costs), Hardin (1968) for the CoMSES page. The knapsack textbook and Y. Li et al. (2023) are gone. New entries are Q. Li et al. (2020), Q. Li et al. (2021, MAGAT) and Z. Ma et al. (2021, DHC). Their text follows their arXiv abstracts. The bib data comes from Crossref.

**Pham and Bera, correcting [A55].** [A55] said they never test their policy without messages. Their ablation (Fig. 5, Table II) does. In an 80 x 80 world with 4 agents, success falls from 85% to 79% without messages and to 75% without the crowd reward. The fair criticism is one test setting and baselines copied from earlier papers. The thesis's on/off test of messages (RQ4) is still a clean comparison, but not the first one.

**Open.** Two TODOs in the chapter. Weidinger et al. and Merschformann et al. need one sentence of result each, and their abstracts must confirm that traffic is not fed back into storage. The last paragraph of the research gap was done in [A102].

**Model change.** None. Wording and sources only.

### [A102] Project Description and the end of the research gap rewritten, RQ4 no longer conditional

**Where.** `2.Introduction.tex` (Project Description, and "drive" in the Introduction), `3.Background.tex` (last paragraphs of `sec:rw:gap`), `3.ProblemFormulation.tex` (two sentences on RQ4), `5.Experiments.tex` (factors paragraph, factor table, Discussion). Tagged `% [A102]`.

**What.** Review `readability_review/review_project_description_v3.pdf`, approved 2026-11-18.
- Scope. The main load is one where every controller *should* keep up. Congestion-aware storage runs at the main load and a higher load, and a sweep of rising loads shows when the gain of demand storage disappears.
- Measures. Order times are compared only when both runs keep up. Otherwise the served share is compared, and it also answers RQ4.
- Questions. The main question drops "graph-based warehouse". RQ2 asks whether closing the loop makes orders faster than demand storage, and whether a fleet that falls behind serves more. RQ3 asks whether the gain grows, shrinks or disappears. The paragraph after the questions keeps only the reason for the percentage. The communication paragraph is cut, its reason moved to the list of factors.
- Expected outcome. Shorter, keeps "coupling" ([A98]). The RQ4 prediction is now that messages help the decentralised controller clear crowding near it and finish more tasks.
- Research gap. Names two results, the controlled comparison of fixed and demand storage first, closing the loop with congestion-aware storage (the thesis's own rule) second.
- RQ4 is no longer called conditional anywhere. The Discussion drops "not where routes cross in general".

**Decisions by the author (2026-11-18).** Keep the main question. The served share in the measures is enough for RQ1 with learned controllers. RQ3 wording fine. Order of the two results as above.

**Model change.** None. Wording only.


### [A103] Problem Formulation up to "Orders and tasks" made readable, pallets, contributions in one place

**Where.** `3.ProblemFormulation.tex` (opening, `sec:pf:env`, `sec:pf:agents`, `sec:pf:storage`, one phrase in `sec:pf:measures`, "Docks without limit"), `4.Implementation.tex` (`sec:method:storage`, `sec:method:resolution`), `2.Introduction.tex` (new `sec:pd-contributions`), `3.Background.tex` (end of `sec:rw:gap`), `5.Experiments.tex`, `A.Notation.tex`, `2.Notation.tex`, `B.Parameters.tex`, `C.ModelDetails.tex`, `E.Load.tex`, `G.StorageValues.tex`, `H.Horizon.tex`, `styles/eqnames.tex`, figures `arrival_storage.png`, `storage_update.png`, `shelf_loop.png`. Tagged `% [A103]`.

**What.** Review `readability_review/review_pf_env_storage.pdf` v4, approved 2026-11-18.
- Contributions are listed once, in a new subsection after the research questions. The expected outcome keeps only the expectations. The research gap ends by pointing to the contributions.
- The Problem Formulation names what it borrows and points back to the Background by number and name ("Section III-A, Storage assignment"). No forward references are added.
- Reachability now says what the code builds. Every warehouse (layout v2, `instances/generator.py`) is well-formed, and so strongly connected. The old sentence said the model asks for less than van Knippenberg's condition.
- The move equation `eq:transition` goes. The action model is said in words, with its name and citation. The penalty argument moves to `sec:method:resolution`.
- `sec:pf:storage` gets a new order: storage state and room, how stock changes, the storage rule and the three rules with the tea example, what the rule reads, the storage update with its example. SKU and room are explained in words. The symbols for stock on its way, `x_0`, `y^ord` and the equations `eq:upd:*` go. `eq:storageupdate` is a signature written mostly in words. `eq:estimates` keeps only the order estimate.
- `D`, `K` and `D + beta K` (`eq:storageobjective`) and the five-period formula of `omega_hat` (new `eq:standstill`) move to `sec:method:storage`.
- "Pallet" replaces "refill" as the name of a batch of new stock, in every chapter and appendix. The verb "refilled" and the labels stay. The code keeps `refill_units`.
- The three tea figures are redrawn in the look of the pygame viewer ([A104]), with short panel titles and a one-line legend.

**Decisions by the author (2026-11-18).** Keep `c(v,w)`. Keep `rho_hat` as a display, since the next equation uses it. Pallet is the only name. The two tea figures may swap numbers. The text follows the code from now on, because the results are run.

**Model change.** None. Wording, order and notation only.

### [A104] The style every thesis figure follows: the pygame viewer decides (Figure style, decided 2026-11-18)

**Where.** All figures drawn by `thesis-progress/scripts/images/`, copied to `thesis/Images/`. First applied to `arrival_storage.png`, `storage_update.png` and `shelf_loop.png` ([A103]).

**The rule.** The pygame viewer of `slap-mapd-coupling` decides how the warehouse looks. Its values are in `viz/theme.py` (`ROLE_STYLES`) and `viz/pygame_renderer.py` (`_PHASE_COLOURS`, `_RANK_STOPS`, `_draw_slots`, `_marker`). They are copied into `base.py` as `PG`, `RANK_STOPS` and `rank_colour()`, so `thesis-progress` does not import the other repo. If the viewer changes, `base.py` follows it.

**The style.**
- **Base.** Every script imports `base.py`: serif text, math in the LaTeX font (`mathtext.fontset = "cm"`).
- **Marks, as in the viewer.** An aisle position is a small white circle with a grey rim (`aisle_node`). A shelf is a square slot, white with a blue rim (`shelf_slot`). A workstation is an orange-filled square (`work_mark`). A dock is a purple triangle (`dock_mark`). A parking endpoint is a green diamond. A shelf and a workstation are both squares, and they are told apart by the fill, white with a blue rim against orange.
- **Stock on a shelf.** The slot fills from the bottom, one band per SKU, the most popular lowest, in the viewer's popularity colours (dark red, then orange, light blue, pale blue). New stock on its way is striped in the put-away colour on top. A slot a put-away reached gets a purple rim.
- **Agents and trips.** An agent has the viewer's colour for what it does: grey when idle, orange on its way to a pick, red on its way to a workstation, purple on a put-away, green when shipping. A trip is a thin line in that colour along the aisles it uses, just beside the edges. A put-away is dashed. When two trips use the same edge they run on opposite sides. No free curved arrows. Named agents are $a_1$, $a_2$, ...
- **Text.** One dark grey for all labels and notes. Panel titles are short names, "(a) Fixed storage", not sentences. The figure carries only the numbers the text uses ("6 edges", "stood still 5 steps", "20/20"). No aisle labels, and nothing the caption already says.
- **Legend.** One line under the figure, plain words (shelf, workstation, dock, aisle), then the SKUs, the fills and the lines the figure uses.

**Why.** The author decided the viewer sets the look, so a figure and a screen of the viewer show the same warehouse. Earlier figures looked machine-made (sentence titles with colons, notes in several colours, curved arrows, legends of eight to ten entries), and the shelf marks differed from figure to figure.

**Redrawn (2026-11-18).** Every thesis figure that draws a warehouse now uses these marks: `arrival_storage.png`, `storage_update.png`, `shelf_loop.png`, `instance_simple.png` (Fig. 1), `instance.png`, `observation.png`, `warehouses.png`, `warehouses_seeds.png` and `workstation_lock.png`. `base.py` `ROLE_MARK` holds the role marks for whole-warehouse drawings, which `m8.py`, `warehouses.py` and `workstation_lock.py` share. One-way edges are blue arrows, as in the viewer. A route takes the phase colour of each leg (orange to the pickup, red to the workstation), and agents in `workstation_lock.png` take their traced phase. `conflicts.png` and `wellformed.png` draw only aisle circles and parking diamonds, which already match.

**How.** Change the script, run it, look at the PNG, then copy it to `thesis/Images/`. Never edit a PNG in `thesis/Images/` directly.

### [A105] "Orders and tasks" and "A task's life" made readable, the stock condition at creation, the standing-still measure explained

**Where.** `3.ProblemFormulation.tex` (`sec:pf:storage` four paragraphs, `sec:pf:tasks` and `sec:pf:lifecycle` rewritten, sigma(j) defined in "Direction to the target", one phrase in `sec:pf:scope`), `4.Implementation.tex` (`sec:method:storage`, the tie rule), `5.Experiments.tex` (Discussion, new paragraph "What the congestion measure misses" and a threats item), `6.Conclusion.tex` (Future work, learned storage), `2.Notation.tex` and `A.Notation.tex` (rows of tau_j, s_j, q_i(t)), figures `pickup_rule.png` (new, `pickup_rule.py`) and `lifecycle.png` (redrawn in the viewer style, [A104]). Tagged `% [A105]`.

**What.** From the author's red comments on the PDF of 2026-11-18, through a review PDF approved and applied the same day and then deleted.
- `sec:pf:tasks` tells one story: orders, sections, from order to tasks, three kinds of task (new `tab:taskkinds`), the task, promised stock, the pickup rule with `fig:pickuprule`, the stock condition, congestion-aware storage (new `tab:rules`), running out.
- Reasons added for drifting popularity, sections (logic only, the step 12 sweep stays in its appendix), one workstation per order, reservation, and an agent carrying any amount.
- "Pickup vertex" is dropped. s_j is "where the task picks up", a shelf, dock or workstation by kind. The notation table says "pickup place", the word of the Background.
- Ma et al. (2017) cited for the task (s_j, g_j), and for the service time. Release time, SKU and amount are the thesis's own.
- The tie rule (lower vertex number first) moves to the Implementation chapter.
- The online shop sentence and "tally" go. "Storage layer" goes.
- `sec:pf:lifecycle`: the reason for three stages first, the description list merged into `eq:lifecycle` with names, sigma(j) moved to where it is used, the repeated service time paragraph cut.
- Discussion: congestion-aware storage cannot see detours (only stated, no claim about the learned controllers). Threats: no storage rule is learned. Future work: storage is not learned because of training cost and because two learners make the source of a result unclear.

**Model change.** None. Two places now say what the code does ([code decides], 2026-11-18): the stock condition holds when the pick is created, not at `t_j^released`, since a pick keeps its order's release time when its line waited for stock. A line short of stock takes what there is and only the rest waits. `hat omega` counts every step a pick stands still, whatever the reason.

**Follow-up the same day (author asked to check flow and the appendices).** Wording only. Two repeats cut (popularity said twice in the order paragraphs, the wait-for-an-agent reason said twice in `sec:pf:lifecycle`). `q` named before `eq:pickuprule`. The goods-to-person sentence moved before the order's path. "The same number" in the congestion-aware bullet named. "Has to stand still" became "stands still", to match "whatever the reason". Appendices: `F.Demand.tex` (a line gives one pick or more, "storage layer" gone), `D.Warehouses.tex` (the flow paragraph told in order, without "First, Second", and a short line takes the rest from the next storage vertex), both notation tables (`V_str` "shelves", `g_j` "delivery place", the release time of a pick that waited). `D.Warehouses.tex` keeps "storage vertex", since it builds the graph.

### [A106] "Who decides" made readable, the full-view setting removed, one name "controller"

**Where.** `3.ProblemFormulation.tex` (`sec:pf:controllers` rewritten, conflict resolution named in `sec:pf:agents`, `fig:crowding` new in "How crowded the neighbourhood is", the state in `sec:pf:game` points back, one sentence on `pi_theta` after `eq:objective`, `sec:pf:coupling`, `sec:pf:measures`), `4.Implementation.tex` (opening, `fig:methodloop` caption, `eq:credit` paragraph, `sec:method:reference` now "A reference point"), `5.Experiments.tex`, `6.Conclusion.tex`, `2.Notation.tex` and `A.Notation.tex`, `B.Parameters.tex`, `J.Training.tex`, `L.Results.tex`, `styles/eqnames.tex`, figures `controllers_window.png` (redrawn without delta, short titles) and `crowding.png` (new, `crowding.py`). Tagged `% [A106]`.

**What.** From the author's red comments on the PDF of 2026-11-18, through a review PDF approved and applied the same day and then deleted.
- `sec:pf:controllers` in one order: what a controller decides, what the three share (one assignment rule, conflict resolution, the kind of network, the budget), the state `s_t` defined before use, then centralised, section-based and decentralised once each, with short paragraph headings, and the table and figure last as a summary. The Assignment column of `tab:information` goes.
- Forward references to `sec:method:resolution`, `sec:method:controllers`, `sec:method:training` and "the next section" go. "Trained the same way" and "trained only on what it can see" go (method, and the reason is in `sec:method:training`).
- The centralised controller gets the sentence on why it is still central. The collision rule keeps only what differs from `sec:pf:agents`. The claim mask details stay in `sec:method:controllers`.
- The decentralised policy is `pi^dec_theta`, new `eq:decentralisedpolicy`. `pi_theta` in `eq:objective` stays generic, with one sentence naming the three policies.
- Conflict resolution is named in `sec:pf:agents`, "one of the agents waits instead". The order stays in `sec:method:resolution`.
- delta leaves `fig:controllers-example` and gets `fig:crowding` in V-G3. `sec:pf:coupling` and `sec:pf:measures` point to it.
- The full-view setting goes from the thesis, because it was not run. The code keeps `configs/full_view.yaml`.
- "controller" replaces "arm" (33 lines, Experiments and appendices B, J, L, RQ4) and "architecture" where it meant a controller. "Architecture" stays where it means the network.
- The overview before Scope is aligned: `lambda_task` counts order lines (as the code and the notation table), the storage objective and `K` are no longer named in the Problem Formulation, the seeding sentence points back to `sec:pf:tasks`.

**Model change.** None.

### [A107] Small text-to-code fixes in "Choosing together" and "When moves still clash"

**Where.** `4.Implementation.tex`, `sec:method:controllers` and `sec:method:resolution`, `fig:workstationlock` caption. Tagged `% [A107]`.

**What.** From `readability_review/method_controllers_comments.md` (A1, A3, A4, C1 in part) and `method_resolution_comments.md` (A1, A4, B1, C1), applied 2026-11-20 on the author's word to fix small known mistakes. The text now follows the code (rule of 2026-11-18).
- The centralised network runs on every vertex an agent can stand on, not "all vertices" (`arm_windows`).
- The one shared pass is named as Knippenberg's single-agent setup (his Section 6.2).
- The zones are blocks of neighbouring aisles (`zones_by_aisle`). Whether a zone and a SKU section get different names is still open (C1).
- Halo vertices carry every feature and no agent on them chooses in the zone. The old text said they show only role and occupancy and get no move scores. The halo's range keeps a border agent's whole field of view in its window. The old reason, that it keeps the crowding feature the same, did not hold, because crowding is always counted over the field of view.
- "Handled after that agent" cites Knippenberg (Section 4.2).
- "The order priority" and "successor vertex" in the conflict resolution steps become "the priority order" and "the vertex it asks for".
- Only a centralised joint action is always accepted whole. A section-based one can be changed at a zone border.
- The caption of `fig:workstationlock` names the decentralised controller without messages and an earlier run, instead of "test seed 200000".

**Model change.** None. The readability points and the open questions stay in `review_controllers.pdf` and `method_resolution_comments.md`.

### [A108] Small known mistakes fixed by the section and appendix review subagents

**Where.** `4.Implementation.tex` (`sec:method:training`, `sec:method:reference`, `sec:implementation`), Appendices A to L, `styles/eqnames.tex`. Tagged `% [A108]`.

**What.** On 2026-11-20 the author asked for the rest of the Method chapter and every appendix to be reviewed by one subagent each (`readability_review/SUBAGENT_BRIEF.md`), with small known mistakes fixed directly. Each fix makes a sentence, caption, table cell or reference agree with the code, the cited paper or the thesis. The full list, with the evidence for each fix, is under "Fixed ([A108])" in each comments file (`method_training`, `method_reference`, `implementation`, `appendix_A` to `appendix_L` in `readability_review/`). In short:
- Method: "router" becomes "controller"; the critic "sees the same window as its own policy"; a broken `\nref` sentence on the coupling; Token Passing runs under every storage rule and its vertex rule is stricter than Ma et al.'s; the correctness checks run in the test suite and, for conflicts and capacity, at every training step, not "on every experiment"; doubled equation names; a shipment is a task kind.
- A: c_wait is from van Knippenberg; two unused rows removed; the backlog counts order lines; W_T is per pick; omega_i(t) and the waiting-line rule added; `eq:relativeeta` gets a name in `eqnames.tex`.
- B: tables made to fit; gamma 0.99 and the three PPO values cited from Schulman et al.; d_obs 5 from van Knippenberg; 20 test seeds; the main loads 0.09, 0.18, 0.3, 0.6 replace the 3-agent pilot of [A31]; "drift period".
- C: eleven fixes, among them the random docks, the mean over neighbours, the CRAMP feature index, v named in the two masks, Table C.1 matched to Fig. 9.
- D: the shelf count, parking placement, Table D.1 and the Results numbers rerun on the current generator ([A77]).
- E, F, G, H, I, J, K, L: wording that contradicted the served check ([A96]), the pick gain named as pick, references to the right sections, seed and fleet details, typos, column headers that called pick service time zeta-bar.

**Model change.** None.

### [A109] The worst text-to-code mistakes fixed without the author

**Where.** `3.ProblemFormulation.tex`, `4.Implementation.tex`, `5.Experiments.tex`, Appendices A, B, C, F, H, I, J, K, `2.Notation.tex`, `styles/eqnames.tex`. Tagged `% [A109]`.

**What.** On 2026-11-20 the author asked for the worst mistakes to be fixed without them (`readability_review/FIX_BRIEF.md`). The code decides (rule of 2026-11-18). Choices stay with the author and are listed in `method_review_queue.md`.
- **Reward ([A89], [A90]).** The reward text now matches the code. [A89] and [A90] were adopted in the code (`reward_function.py`, on `main`) after the RL review of 2026-11-10, but had no GAPS entry. [A89] makes the potential minus the distance left in the whole task, before pickup the distance to the pickup plus the trip on to the delivery, after pickup the distance to the delivery (new `eq:taskpotential`), so it does not jump at pickup. The observation's distance label is unchanged. [A90] counts progress only within the task served at t. The finishing step ends at potential 0, a new task is never charged, and an idle agent gets no shaping. This replaces [A79]'s "charge once" rule, which made fleet 32 agents stop just before the workstation. Ng's guarantee now holds only within a task. Also corrected: over a route a detour of k steps costs k c_move against k c_wait for waiting, so "yielding is cheaper than a detour" was false, and the section now says who pays the override term under each controller. Places: `sec:method:rl`, one sentence in `sec:method:model`, the Phi row of `A.Notation.tex` and `2.Notation.tex`, `I.Reward.tex`. Left: the code docstring of `reward_function.py` still describes [A79], and `3.Background.tex:109` presents Devlin and Kudenko for a potential that changes over time.
- **Problem Formulation, Experiments, Appendices C and F, facts.** No model change. Every network reads only its own agent's crowding delta_i (PF V-G and C.2.2 had said a zone or the centralised controller reads all its agents' values). The transition kernel also draws the dock of each shipment and put-away at random (PF V-H and the scope item). The backlog counts order lines waiting for stock, not orders. The Zipf weight 1/(r+1) applies within the section of the drawn workstation, so a SKU's overall share is only roughly 1/(r+1) (Experiments, Appendix F). The drift rotates the ranking, so the top SKUs drop to the bottom in one step. The fleet is calligraphic A at PF line 87. `sec:impl:instances` moved from a paragraph to its subsection, so it prints VIII-A, not VIII-A0c. Appendix C cites `eq:standstill` for omega-hat.
- **The lock and Token Passing (`sec:method:resolution`, `sec:method:reference`).** The lock of Fig. 15 is told as it happens in the trace, not as a circle the rule forces. Agents in front of the workstation often choose to wait, and the rule refuses moves onto an agent that stays. When both ask at once they swap and both wait. In the trace both happen (295 of 843 steps contain a circle, 748 refused moves are onto an agent that chose to wait). Who pays, from `reward_function.py`: a refused move costs c_wait + n_blocked, a chosen wait c_wait, and in a circle every agent pays. Messages do not change the credit. The rejected rule is named as the [A91] cap on tasks per workstation, and no back-out rule is added so that learning to back out stays part of what is measured. Why Token Passing never locks (the vertex hold and well-formed warehouses, [A91]) is said once in `sec:method:reference`. The randomness of P includes the random docks. Model and code unchanged.
- **Stall and horizon.** No model change, the code decides. The thesis said a stall is one agent holding a task that stands still too long. The code (`evaluator.py`, D18) flags a run as stalled when the whole fleet goes longer than the stall length after the warm-up without finishing a task. The per-agent stand-still is only a diagnostic, because under Token Passing an agent's waits are often planned. The PF, Appendices H and K and Table B.5 now say this. The stall length stays TBD because no config sets it, so no reported run counts stalls. The evaluation horizon was "2000 or more, open". Every reported test run plays T = 10000 and leaves the first 5000 out (D22), and training episodes are 2000 steps. Appendix H, the Experiments and Table B.5 now give these values. H's figures are not redrawn, their captions say they come from the earlier graph runs of 24 October.
- **Main session.** The Experiments say that m of the rack faces left over become parking and the rest are not built (`generator.py` `_v2_stations_and_slots`, D25), not every leftover face and wall cell. The trip of a shelf at 8 agents is 17 to 38 steps (`eq:shelftrip`, rerun in `results/D_warehouses/instance_report_2026-11-20`), not 11 to 34. Shelf ties in `sec:method:storage` are broken by the plain trip and then by index (`storage/arrival.py` `_refill_scores`), not by index alone. `styles/eqnames.tex` gains names for `eq:relativeeta` and `eq:taskpotential`.
- **Training values.** Code decides. The text called the training values TBD or planned to sweep them, but every trained run uses the same ones: L = 2, hidden and head width 32, minibatch 128, 5 epochs, entropy 0.02, value-loss weight 1.0, one episode per runner, seeds 250/5/20, 500 000 steps on 2000-step episodes, reward weights 10/0.5/0.1, 3 zones. Appendices B and J give these values, "set" where ours by choice and "open, not tuned" for the model and PPO values. No sweep of L, width or PPO values was run, so J's planned sweep tables are removed. J says the loss is RLlib 2.57's PPO loss, which adds an adaptive KL penalty (0.2, target 0.01) and a value-loss clip of 10. Validation uses 5 seeds at the training episode length. Lines per order is 1 + Poisson(4). Safety stock per fleet is 16/18/17/16 from G. The further training of the 16-agent runs (warm start, 2 000 000 steps on 16 000-step episodes) is stated as a fact, not as the policies the results use. `sec:method:training` drops the unused fallback. Not a model change.

**Model change.** In the text only. [A89] and [A90] (the reward) and D18 (the fleet-level stall) and D22 (10000 steps with 5000 left out) were already in the code and are now in the thesis. The code is unchanged.

### [A110] The learned controllers compared on served share, seed by seed, and the chapter reports 16 agents (author approved 2026-11-23, review_seed_spread.pdf v4)

**Where.** `5.Experiments.tex` (Scoring a condition, the results opening, Keeping up, new "Why the count does not follow the mean", `tab:exp:served`, `tab:exp:locks`, RQ1 the controller, RQ2, RQ4, What was expected, Why the learned controllers fall behind, What could have been done differently), new `fig:exp:seeds` (`Images/fleet16_seeds.png` from `thesis-progress/scripts/images/fleet16_seeds.py`), `L.Results.tex` (8 agents opening). Tagged `% [A110]`.

**What.**
- Service time is compared only when both runs keep up on every seed (unchanged). Every other pair is compared on served share, with the paired difference over the same 20 seeds and a 95 % interval. The count of seeds that keep up is a gate and does not rank, because it follows the spread of the seeds, not the mean. Hard seeds are shared by every controller (correlation between runs 0.57 to 0.93) and locks drop single seeds far down. Under congestion-aware storage the three learned controllers cannot be told apart (centralised minus section-based 0.020 [-0.033, 0.073], minus decentralised 0.013 [-0.022, 0.048]).
- Rejected: comparing service time on the seeds where both runs pass, because it keeps only the easy seeds.
- The chapter reports 16 agents. The 8-agent learned results move to Appendix L, because those policies trained only the first budget (500 000 steps on 2000-step episodes, checkpoint chosen on 2000-step runs), while the 16-agent policies were trained again for 2 000 000 steps on 16 000-step episodes. Side by side the two fleets would mix fleet size with training length. Token Passing's 8-agent gain stays in RQ1, since it needs no training (author). The 32-agent columns leave the chapter tables for the same reason (author).
- `tab:exp:served` holds served share and seeds that keep up in two blocks, no brackets.
- The Discussion no longer says the policies trained on 2000-step episodes. It says what the long training did (decentralised congestion-aware 0.66 to 0.80, section-based fixed 0.63 to 0.76), and longer episodes are no longer offered as untried.
- Open: the cells of centralised fixed and demand, section-based demand and with messages under demand and congestion-aware storage are first-run numbers until their long runs are evaluated (`% TODO [A110]`).

**Model change.** None.

### [A111] The keep-up threshold f_up from 0.8 to 0.9 (author approved 2026-11-23, review_seed_spread.pdf v4)

**Where.** `3.ProblemFormulation.tex` after `eq:throughput`, `E.Load.tex` (`app:cal:load`, conclusion), `B.Parameters.tex`, `5.Experiments.tex` (Keeping up, The load). Tagged `% [A111]`. Code: `keep_up_threshold` in the configs (author's PR), `served_counts.py` `F_UP`.

**Why.** 0.8 came from the 630-step pilot of [A31], where the tasks under way at the end were a large part of the run. Under the [A96] count the tasks under way at the start and at the end roughly cancel, and a steady fleet serves about 1.0. Token Passing on the test seeds: lowest seed 0.947 at 8 agents, 0.954 at 16, all 120 runs pass 0.9. At 0.8 the learned seeds that pass still grow their queue by 38 to 101 tasks over the measured steps (orders 1200 to 1700 steps), so "passing means steady" was false for them. At 0.9 their passing seeds stay within -28 to +14 tasks. With the served count, 0.9 gives back Appendix E's capacities (0.15, 0.3, 0.5, 1.0, served_check rows), so the main loads stay at 0.6 of capacity, and the Discussion's "about 0.5 of capacity" goes. 0.95 is too tight (Token Passing's put-aways reach 0.954).

**No rerun.** Every row stores the pick and put-away shares, so keep-up is recounted. The checkpoint choice ([A60]) recomputed at 0.9 from the validation rows picks the same checkpoint for all seven evaluated long runs. The calculation was checked: `served_counts` matches `eq:throughput`, and arriving minus finished work matches the measured queue growth (correlation 0.986 over 140 long-run seeds).

**Open.** Capacity also needs every lower tested rate to pass at 0.9. Played again on Kaggle (`slap-load-sweep-low`, 2026-11-23), `% TODO [A111]` in Appendix E. Appendix L's keep-up columns are recounted when its tables are rebuilt with the long runs.

**Model change.** The value only.

### [A112] Shipments are created only when their order is complete, a known limit (author approved 2026-11-23)

**Where.** `5.Experiments.tex`, Threats to validity. Tagged `% [A112]`.

**What.** A ship task is created when the order's last unit reaches the workstation (`_ship`, `multi_agent_env.py`). A fleet that falls behind owes shipments that are not counted yet, so its served share reads high, the same fault [A96] fixed for lines waiting for stock. Estimated from the rows at about 0.01 for the best learned runs and 0.05 for the weakest. Measured on 2026-11-23 by a replay of the order stream alone (`~/thesis_runs/shipment_range_2026-11-23/replay.py`, merged code, one row per test seed in `runs11/rows.jsonl`, `comm_cng_ckpt2_rows.jsonl`, `token_passing_rows.jsonl`). The estimate was low. The learned runs at 16 agents lose 0.04 to 0.08 of their pick share, and a run keeps up on at most two fewer of its 20 test seeds (section fixed and congestion-aware 6 to 4, comm congestion at checkpoint_000002 6 to 6). The ranking per storage rule stays, except that centralised and section become equal under fixed storage (0.709 each). Token Passing loses under 0.01 and keeps up on 20 of 20 at both ends in every regime. Centralised demand follows once it is evaluated. Counting one shipment per arrived order is not applied to the finished runs, so all runs keep one count. It is the fix for later work.

**Model change.** None.

### [A113] No controller sees orders, and deadlines on orders as future work (author 2026-11-23)

**Where.** `5.Experiments.tex`, new paragraph "Orders are not seen" and an item in "What could have been done differently". Tagged `% [A113]`.

**What.** Checked in the code. The assignment rule hands out the oldest waiting task to the nearest free agent (`controllers/assignment.py`), the network chooses only moves and sees no order or task age (`environment/observation.py`), the reward pays every finished task alike (`reward_function.py`), and Token Passing takes the task nearest to its agent (`planners/token_passing.py`). So no controller favours finishing an order, while the result is order service time. A first step needs no deadline, an assignment rule that finishes started orders first (author). Future work after van Knippenberg et al. (2021, Section 4.1, Table 1, checked): a deadline per order, an earlier deadline per task derived from it, assignment by least time to spare, the time left as an agent feature, a cost per late step.

**Model change.** None now. The scope already excludes deadlines.

### [A114] One training setup, each storage rule with its own policy (author approved 2026-11-23, review_training_setup.pdf v3)

**Where.** `sec:method:training` (`4.Implementation.tex`), `5.Experiments.tex` (Training paragraph and its mockup, Run plan, training results mockup and `fig:exp:learning`, RQ2, the training-time row), `J.Training.tex`, `L.Results.tex` (`app:results:regime1` and `tab:app:regime1:16` removed). Tagged `% [A114]`.

**What.** Replaces [A56] on the training setups. The thesis reports only policies trained under the rule they are tested with, and does not mention the other setup. The fixed-trained test (Regime 1) is dropped. Its rows and the removed text are kept in `thesis-progress/results/dropped/regime1_fixed_trained/`. The RQ2 claim that the gain comes with training, not the rule alone, rested on that test and is cut.

**Why.** The results already used this setup. The Regime 1 rows came from the old 500 000-step policies, the research questions do not need them, and one training run per rule could not separate rule from training anyway. Rejected: rerunning Regime 1 on the long policies.

**Model change.** None.

### [A115] Names: SKU category, W_1, h(k) without hat, v*_i(t), N_t, v_(i) (author approved 2026-11-23)

**Where.** `thesis/Chapters/3.ProblemFormulation.tex`, `thesis/Chapters/4.Implementation.tex`, `thesis/Chapters/5.Experiments.tex`, `thesis/Chapters/2.Notation.tex`, `thesis/Appendices/A.Notation.tex`, `thesis/Appendices/B.Parameters.tex`, `thesis/Appendices/C.ModelDetails.tex`, `thesis/Appendices/D.Warehouses.tex`, `thesis/Appendices/E.Load.tex`, `thesis/Appendices/F.Demand.tex` (rename words only), `thesis/Appendices/G.StorageValues.tex`, `thesis/Appendices/K.Checks.tex`. Tagged `% [A115]`.

**What.** Seven naming points.
1. The group of SKUs served by four workstations is a *category*, not a section, in prose, captions, tables and the notation table. The section-based controller, $\pi^{\mathrm{sec}}$, zones $Y_q$, document sections and all labels keep their names.
2. The workstation of `fig:workstationlock` is $W_1$, as in the Problem Formulation examples. The image still prints $w$ and is redrawn later.
3. A SKU's category is $h(k)$, and the hat $\hat h_t(k)$ is dropped. An order draws its workstation first and takes lines only from that workstation's category, and a refill only follows a line, so the demand rules' estimate always equals $h(k)$ when used (`multi_agent_env.py`). The text says the demand rules learn $h(k)$ from the SKU's first order line. `eq:tripdistance` uses $h(k)$ for every rule.
4. The current target `eq:currenttarget` is $v^{\star}_i(t)$, so $\eta_i(v,t) = d_G(v, v^{\star}_i(t))$. $q$, $q_j$, $q^{(i)}$ and the zone index $q$ are unchanged.
5. The backlog is $N_t$, split at the horizon into $N^{\mathrm{pick}}_T$ and $N^{\mathrm{put}}_T$. The sets $\mathcal{Q}_t$, $\mathcal{B}_t$, $\mathcal{C}_t$ and $N^{+}(v)$ are unchanged.
6. The pickup rule lists the shelves as $v_{(1)}, v_{(2)}, \dots$, and $V = \{v_1, \dots, v_{|V|}\}$ keeps its numbering.
7. $s$ is unchanged.

**Why.** A SKU "section" was confused with zones, with the section-based controller and with document sections. $w$ was both the vertex a move leads to and the workstation of Fig. 15, a page apart. The hat warned of a guess that is never wrong in the runs. $q_i(t)$ was a place among $q$ letters meaning units. $B_t$ and $\mathcal{B}_t$ met in one formula. $v_1$ meant both the first vertex of $V$ and the nearest shelf.

**Model change.** None, names only. The code keeps its identifiers (`sku_sections` etc.).

### [A116] Appendix F rewritten: order gain beside pick gain, the three runs in order (author approved 2026-11-23, review_appendix_F.pdf v2)

**Where.** `Appendices/F.Demand.tex` (whole appendix), `Images/app_demand_sweep.png` (from `thesis-progress/scripts/images/appendix_load.py`, `demand_sweep()`). Tagged `% [A116]` at the top and in the Summary, Setting and Conclusion.

**What.** The order gain, the thesis result, is reported beside the pick gain (new `tab:app:demandgain`: 14.1, 17.5, 17.7, 14.6 percent against 10.9, 13.9, 13.2, 10.2 at 8 to 64 agents). The pilot, the initial run, what changed and the updated run are told once each, in order (new labels `app:demand:first`, `app:demand:changes`; `app:demand:sweep` now on the updated run). The Setting says what demand is with categories (1, 2, 4, 8 categories; at 8 agents one category served by every workstation), states the test length and what it means for a drift period of 400. The Zipf law, its exponent and the drift are stated as the thesis's own, with Silva et al. (2020) as an example of class-based skew. Uniform demand is "expected to gain little, not run". The keep-up of these pre-[A96] rows is argued, not rerun: the earlier count is never above the served share (apart from at most 0.35 percent waiting lines) and the lowest seed is 0.92. Numbers recomputed per seed (eq:relgain): initial run 32 agents 6 not 5 percent, put-away cost 9, 12, 13, 14. The figure shows order gain, pick gain and put-away cost in percent, no keep-up row. The 8-agent single category does not explain a smaller gain (travel cut 21.8 percent, as large as at 16 and 32), and the text says the runs do not say why. The sentence that an order gains more because its lines come one after another was dropped (not measured).

**Why.** Review of 2026-11-20 (`appendix_F_demand_comments.md`): F read the pick while the thesis result is the order, mixed the runs and repeated the pilot. Pilot rows restored from the Trash to `thesis-progress/results/F_demand/pilot_2026-10-17/`.

**Model change.** None.

### [A117] Appendix G: the 32 and 64 agent rows of the [A93] rerun merged (author approved 2026-11-23)

**Where.** `Appendices/G.StorageValues.tex` (`app:cal:period` congestion sentence, `app:cal:beta` sentence and `tab:app:beta`), `thesis-progress/results/G_storage/fleet_{32,64}/storage_rule.{congestion_weight,epoch_length}/`. Tagged `% [A117]`.

**What.** The tp-a93 rerun (finished 2026-11-14) is merged for fleets 32 and 64 the same way as 8 and 16: `congestion_weight` replaced, `epoch_length` congestion rows replaced with `merge_a93_period_rows.py`, fixed and demand rows kept. Checks: demand rows match the period-100 demand rows on all 20 seeds, period-100 congestion rows match beta 1 on all 20 seeds, the computation reproduces the 8 and 16 rows exactly. Table G.2 gains 32 (2.1, -5.1 ± 2.8, +1.3 ± 0.9, +0.2 ± 2.4, +0.5 ± 2.3) and 64 (2.4, -5.3 ± 2.6, +1.0 ± 0.6, +0.1 ± 1.6, +1.5 ± 1.7). Two sentences change: a pick stands still 1 to 2.5 steps (not under 2), and the cut in standing still by period is 3 to 6 percent up to 200 steps and 1 to 3 at 400 from 16 agents on, with no pattern at 8. The conclusion holds at every fleet: congestion-aware storage is no faster than demand storage under Token Passing.

**Model change.** None. The previous rows stay in the git history of thesis-progress.

### [A118] The stall length: 36 order lines' worth of arrivals at the main load (author approved 2026-11-23)

**Where.** `3.ProblemFormulation.tex` (stall paragraph of the measures), `B.Parameters.tex` (`tab:evalparams` stall row), `H.Horizon.tex` (Summary, Method, `app:cal:stall`, Conclusion, new `fig:app:standstill`), TODO in `L.Results.tex`. Code: branch `fix/stall-length` (worktree `~/worktrees/stall-length`, from origin/main 2cce82e, uncommitted): `stall_length` in every `configs/fleet_<m>/*.yaml`, passed through `training/spec.py` to `ExperimentConfig`, comment in `core/experiment_config.py` fixed, test in `tests/unit/test_training_spec.py`. Tagged `% [A118]`.

**What.** A stall is a stretch after the warm-up in which no agent finishes a task (model revision D18, `longest_completion_gap`) longer than the stall length. The stall length is 36 / lambda_task steps: 400, 200, 120 and 60 at 8, 16, 32 and 64 agents.

**Why.** The author kept the stall at 200 steps. Checked against Appendix H's rule (above the longest stretch of a healthy Token Passing run at the main load): Token Passing reaches 316, 114, 53 and 12 steps (F_demand demand.skew rows at skew 1, 40 runs per fleet), so 200 would call 12 of 40 healthy 8-agent runs stalled. A light load leaves longer quiet stretches, so the length is counted in arriving work. 36 lines gives 200 at 16 agents and clears every fleet. At 16 agents 33 of 220 learned test runs stall, none of which keeps up. Rejected: one length in steps for every fleet. Stalls are counted from the stored rows, no rerun.

**Model change.** A value only (was TBD). No run changes; `RunMetrics.stalled` was None in every row.

### [A119] Claim mask swap clause, the halo's source, the reading of the priority sign, Fig. claim mask (author approved 2026-11-23, review_controllers.pdf questions)

**Where.** `4.Implementation.tex` (`sec:method:controllers`, the claim mask and section-based paragraphs, new `fig:claimmask` from `thesis-progress/scripts/images/claim_mask.py`), `3.ProblemFormulation.tex` (where u_{\prec i}(t) is introduced), `references.bib` (`zheng2020distdgl`). Tagged `% [A119]`.

**What.** The claim mask keeps its three conditions, as the code does (`environment/spaces.py` `claim_mask` calls `move_blocked`), and the text adds that a swap never arises inside one decision, because the earlier agent could not move onto an agent that had not chosen yet; the swap rule works in conflict resolution. The figure shows zone Y_2 with its halo and the two cases that can fire. The halo is cited to the HALO vertices of DistDGL (Zheng et al. 2020, Section III-B, checked in the arXiv PDF, now in `papers/`), with the width as the thesis's own (the field of view). The sign of the priority order is read once as "comes before" instead of renaming it.

**Why.** Questions 1 to 6 of `review_controllers.pdf`: zones and categories settled by [A115], d_obs = 5 already cited to van Knippenberg et al. Table 5, the mean's reasons kept, the halo needed a source ([A6] called it standard with none), the figure asked for, border overrides kept as a cost of deciding in zones (Discussion list).

**Model change.** None.

### [A120] "Choosing together" reworded from review_controllers.pdf (author approved 2026-11-23)

**Where.** `4.Implementation.tex`, `sec:method:controllers`. Tagged `% [A120]` with the point of `method_controllers_comments.md` it answers.

**What.** Text about the text dropped (D4). The override sentence of the claim mask paragraph now lives only in `sec:method:rl` (D1). "Seeing the whole window" becomes "What the larger window adds": what the mean covers per controller, that it is the readout of Gilmer et al. (2017) in its simplest form, why a mean (same size for any window, no dependence on numbering), and that a centralised agent sees its neighbours in detail and the rest only as an average, so what sets it apart is the earlier choices near it, the claim mask and the shared credit (B1, B2). Zones are blocks of neighbouring aisles as equal as the aisles allow, not a SKU category (C1). The sentences on entering the next zone and on p = 1 are cut (D2). A section-based agent can be overridden at a zone border, a cost of deciding in zones that the comparison keeps (B4). The closing paragraph names the credit as a difference between the controllers (D3). "All vertices" stays, since every vertex can be stood on (author).

**Model change.** None.

### [A121] Experiments: how the tested checkpoint is chosen (author 2026-11-23)

**Where.** `5.Experiments.tex`, Training paragraph. Tagged `% [A121]`.

**What.** Two mockups ("levelled off, judged by criterion" and "which checkpoint is evaluated") replaced by the rule already in Appendix J (`app:cal:checkpoint`, [A60]): a checkpoint every three iterations, each on 5 validation seeds, the shortest mean pick service time among those that keep up on every validation seed, else the highest throughput, only that one tested. The training return is not used. From `review_evaluation_setup.pdf` 2.1, the rest of which is out of date (moved to done/).

**Model change.** None.

### [A122] The two legs of a shelf's trip are weighted by how often they are walked (author approved 2026-11-23, review_trip_legs.pdf v3)

**Where.** `4.Implementation.tex` (`sec:method:storage`: the trip paragraph with the tea example, `eq:storageobjective`, fixed, demand and congestion-aware storage, `eq:storagegreedy`), `C.ModelDetails.tex` (`eq:tripdistance` now the two legs, overflow sentence), `A.Notation.tex` (rows for the pallet rate and the two legs), `styles/eqnames.tex` (name "the two legs"). Tagged `% [A122]`.

**What.** The text follows the code (`storage/arrival.py`, `_refill_scores`, `leg_weighted_distance`). The workstation leg d^work(k,v) is weighted by the lines of the SKU per step, the dock leg d^dock(v) by its pallets per step (units ordered per step over Q), and congestion-aware storage adds beta times the standing still to the workstation leg. The unweighted trip distance d^trip(k,v) is gone; Appendix D keeps its plain trip d^trip(v), which breaks ties. Fixed storage sends a pallet that misses its home shelf by the same weighted legs; the ratio of the weights is about Q over units per line for every SKU, so fixed storage still favours no SKU. Overflow at 16 agents: about 8 percent of arriving units under Token Passing, 40 to 60 percent under the learned controllers. The sentence that a SKU is put away about as often as it is picked is removed (a SKU is picked about three times as often). The "SKU with no line yet" case is left out, since it never happens in the runs.

**Why.** Review of 2026-11-20 (`method_storage_comments.md` A1): text and code differed, and from 2026-11-18 the code decides because every run used it.

**Model change.** None, text only. Follow-up: draw the tea example on `fig:storageexample`.

### [A123] Method opening, storage and assignment reworded, lost pallets reported (author approved 2026-11-24, review_method_storage.pdf v4)

**Where.** `4.Implementation.tex` (opening of `sec:method`, `fig:methodloop` caption, `sec:method:storage`, `sec:method:assignment`, the halo sentences of `sec:method:controllers`), `3.ProblemFormulation.tex` (`sec:pf:storage`: the arrival-only reason, fixed-storage overflow, "greedy" removed, the lost pallet, `tab:rules`), both notation tables (epoch to update), `5.Experiments.tex` (Results "Keeping up", Discussion "What could have been done differently", mock-up "storage periods"), `E.Load.tex` (`app:load:validity`), `L.Results.tex` (new `app:results:lost`, `tab:app:lost:16`). Figure `scripts/images/methodloop.tex` redrawn in greys. Tagged `% [A123]`.

**What.** Two comment sets in one go (the pasted ten points and `method_assignment_comments.pdf`). The six-step list becomes prose and the figure stays; Token Passing chooses its own tasks is said in the loop. What the Problem Formulation already says is not repeated in the Method (only the controller differs, the three rules, stock stays, few picks per period, the pickup rule, arrivals the same, the K reason). "Order" of a rule becomes "ranking". beta is explained after `eq:storageobjective`, and D + beta K moves from the display into the sentence. "Greedy" is said once, in the Method. Five readings are a practical smoothing choice, not tuned. Ties in one place. The arrival-only reason and the pilot numbers move to the Problem Formulation. Assignment is held fixed on purpose and out of scope, "nearest" is to where the task picks up, an example on Table I, and the put-away priority goes to the Discussion. With p = 1 the section-based controller is the centralised one (undoes the cut of [A120] D2, at the reviewer's request). A pallet that fits on no shelf is lost, its units are not ordered again (code: `_put_away`, `refill_amounts`). A SKU's category is always known by its first pallet, since a pallet needs Q ordered units.

**Lost pallets.** Token Passing loses none at the main load (460 storage-sweep runs at 16 agents). The long 16-agent learned runs lose up to 15 percent of arriving units (decentralised, fixed). Rows and script in `thesis-progress/results/L_results/lost_units/`. Appendix E's rule (zero failed placements at the main load) was checked with Token Passing only, and now says learned losses are reported, not used to drop a setting.

**Model change.** None, text only. Open: centralised demand in `tab:app:lost:16` and the Results sentence once it is evaluated.

### [A124] "How an agent chooses its move" reworded, three figures redrawn (author approved 2026-11-24, review_method_model.pdf v3)

**Where.** `4.Implementation.tex` (`sec:method:model`, `fig:architecture`, new `fig:distancedifference`, `fig:edgescore`), `5.Experiments.tex` (two threats to validity), `6.Conclusion.tex` (future work, memory), `D.Warehouses.tex` (trip lengths at 16 agents), both notation tables (row of the vertex message removed, SCORE row reworded). Figures `scripts/images/architecture.tex`, `edgescore.tex`, new `distance_difference.py`. Tagged `% [A124]`.

**What.** Part B of `method_model_comments.md`. Message passing over graph convolution gets its reason in one clause (a vertex weighs a neighbour by what is on it, Appendix C). Messages have no layer of their own, the thesis's own choice: CRAMP needs a separate network because its agent state comes from an image network, here the agent vector already comes from message passing, so a message is one more round along the communication graph, the mean collects and the move score learns ("adds no power" removed). Vertices hear neighbours, agents send messages. AGG is written as mean, the vertex message symbol is replaced by xi_j of the agent on w (zero when empty). The relative label display moves to "Distance as a difference", with a new figure of the two numbers. The 50 is the thesis's own round number (van Knippenberg et al. give the raw distance, checked in the paper); at 16 agents the longest trip is about 48 steps (instance report 2026-11-20), the label is one leg so stays below 1. No memory: training cost and the network is not the focus; that it may favour controllers that see more goes to threats, memory (LSTM) to future work. Slot order explained. Figure 13 keeps both halves in greys with the words of the text; Figure 14 in words, agents in viewer colours; Appendix C keeps its compact figure whole.

**Model change.** None, text only. The review PDF quoted 41 and 75 steps from the older step-12 instance report; the thesis uses 48 and 86 from the 2026-11-20 report that Appendix D already follows.

### [A125] "Choosing together" trimmed to what the Problem Formulation does not say (author approved 2026-11-24, review_method_controllers.pdf)

**Where.** `4.Implementation.tex` (`sec:method:controllers`), `5.Experiments.tex` (Discussion, "What was expected"). Tagged `% [A125]`.

**What.** The rest of `method_controllers_comments.md` (B2, B3, B4, C1, E1 were done in [A119] and [A120]). D4: one run per agent is said in the PF, the Method keeps only that runtime grows with the fleet. D1: the three claim-mask cases are the PF rule, so the mask is only named and introduced. D2: the section-based paragraph splits into the zone with its halo and "At the border"; the p = 1 sentence, re-added in [A123], goes again since the PF says it. D3: the closing paragraph is dropped, the PF's "What the controllers share" says it. B1: the Discussion gives a possible reason the centralised controller did not gain the most (detail near the agent, the rest as an average, so it differs mainly by the claim mask and the shared credit). The controller table keeps "the whole warehouse", since it states what the controller may see.

**Model change.** None, text only.

### [A126] "When moves still clash" trimmed, the rule told once (author approved 2026-11-24, review_method_resolution.pdf)

**Where.** `4.Implementation.tex` (`sec:method:resolution`), `scripts/images/workstation_lock.py` (legend). Tagged `% [A126]`.

**What.** The rest of `method_resolution_comments.md` (A3, C1, C2 and the dock draw of C3 were done in [A107] and [A109]). D1: the opening names who can still clash (decentralised agents, agents of two zones at a border) instead of "the masks make each move possible". D2: the list is the rule; the prose keeps only why a fixed rule is needed and that the agent in front is handled first (van Knippenberg et al.); the priority order drawn once per episode is in the PF. D3: an agent whose chain of waiting runs into a circle is never ready (code: `conflict_resolution.py`). C3: "the warehouse is random" instead of P, and the paired-seeds sentence in plain words. C4: "counts towards the mean blocked time" (the doubled equation name). Figure 15 gets parking in its legend; nothing else in the figure changed.

**Model change.** None, text only.

### [A127] "What an agent is rewarded for": reasons and sources per term, n_override, a table of terms (author approved 2026-11-24, review_method_reward.pdf)

**Where.** `4.Implementation.tex` (`sec:method:rl`, new `tab:rewardterms`, one word in `sec:method:resolution`), both notation tables, `B.Parameters.tex`, `I.Reward.tex`. Tagged `% [A127]`.

**What.** The rest of `method_reward_comments.md` (A4 and per-task shaping were [A109]). Opening in words, the numbers +0.9, -0.2, -1.1 moved to the step-cost paragraph with gamma = 0.99 (D1). A table of the six terms with value and source (E). Why shaping: the bonus is far and the target usually out of view; van Knippenberg et al. have none (B1). Delivery bonus: their "complete episode" +10, paid per task here (B2). No collision penalty: collisions cannot happen here; the override term (the thesis's own) stops a refused move from costing the same as a chosen wait (B3). n_blocked renamed n_override (code: override_penalty), omega_i(t) replaced by an indicator in words (C1, C3). Crowding: charged by how full the field of view is, read when the move is chosen, the thesis's own, seeing a crowd does not make it costly (A5, B4). A worked example of a 12-step task (D3). Appendix I: override 0.1 and 0 at fleet 32 did not change the collapse (rl_review_2026-11-10).

**Model change.** None. Names only (n_override), values and terms unchanged.

### [A128] "How the controllers learn": two training stages told as done, the credit group, one critic reason (author approved 2026-11-24, review_method_training.pdf v3)

**Where.** `4.Implementation.tex` (`sec:method:training`, one sentence in `sec:method:resolution`), `J.Training.tex` (training budget), `5.Experiments.tex` ("What could have been done differently"), both notation tables (row `eq:credit`), `references.bib` (`{{Ray Team}}`). Tagged `% [A128]`.

**What.** The rest of `method_training_comments.md`. One shared policy cited to the Background, not RLlib (B2). Seeds split three ways, training, validation, test (C3). Runtime told once (D3). The critic explanation cut (D2). The critic keeps one reason, the window limit holds in learning too; the crowding reason was wrong there (the credit hides the cost, not the critic) and is cut, since the Problem Formulation already says it (A3, D1). The rejected critic named, centralised training with decentralised execution (Lowe et al.) (B3). The credit: "credit group" (the code's word, symbol A_i(t) kept, C2); the joint reward is borrowed from PRIMAL (agents within one field of view, their "no noticeable difference" not quoted); here the group is the agents that chose together; the group is fixed at the start of t (`_start_timestep`); a mean so the credit keeps one agent's reward scale and all controllers share the PPO values (B1). "Training ... is also harder" dropped, no result shows it (B4). "When moves still clash" and the Experiments say "credit", not "reward" (D1).

Training told as it was done, at 16 agents: a first run of 500,000 steps on 2000-step episodes, then a second run from its tested checkpoint of 2,000,000 steps on 16,000-step episodes, the same for every controller and rule. The Method gives reasons from the design only (saves time; episodes longer than the 10,000-step evaluation run). Appendix J gives the outcomes: first-stage policies fell behind; the pilot (decentralised with messages, fixed) broke down within 10k to 20k steps over 100k-step runs and kept learning in the second stage (0.079 to 0.184 tasks per step in training, iterations 1 to 18; test 0.091 to 0.156, served 0.37 to 0.56; checkpoint chosen on 2 validation seeds; budget and episode length changed together). New Discussion item: training from random weights on long episodes, since a weak first run could hold its long run back. The list count "Four more" corrected to "Six more".

**Left out on purpose (author, 2026-11-24).** Five second-stage runs (section fixed, demand, congestion-aware; centralised fixed, demand) restarted on Colab after 144,000 steps from their own checkpoint because of the `resume --gpu` bug, with fresh optimiser state (lr and entropy constant), budget 1,856,000, so 2,000,000 in all. The weights carried over, so "every run is trained the same way" holds. Some second-stage runs are evaluated on 2026-11-25; the text is written as done.

**Model change.** None, text only.

### [A129] Introduction, Project Description, Background and Related Work: each part tells the design once (author approved 2026-11-24, review_intro_background.pdf v1)

**Where.** `2.Introduction.tex` (Introduction, Aim and scope, Research question, Contributions), `3.Background.tex` (MAPF, RL, GNN sections, Related Work `sec:rw:comm-decentral`). Tagged `% [A129]`.

**What.** From `readability_review/Checklist.md`, sections 3 and 4, as corrected on 2026-11-24. Each part gets one job: the Introduction gives the problem, the coupling and what is compared; Aim and scope the factors and the scope; the RQs only the questions; Expected outcome only predictions. The two Introduction paragraphs with the same popular-SKU example merged. "Whole fleet, one zone or one robot" now told once, in the Introduction. The higher-load detail left to RQ2. New Introduction paragraph on messages, so RQ4 is motivated. Aim and scope loses the order and task explanation (Problem Formulation defines them) and the measures paragraph (Experiments sets them out), and keeps what "keeps up" means. A scope paragraph was proposed and then cut (author): `sec:pf:scope` already says homogeneous agents, no humans, no physical model and stored stock never moves. RQ4 reworded to what is tested (author, option 1): "Do learned messages between nearby robots let the decentralised controller serve more of the arriving work, and does that change with the storage rule?" It was "route better than what a robot sees on its own", but the Experiments compare served share with and without messages under each storage rule. The percentage-gain paragraph after the RQs cut, it is nearly word for word the one beside `eq:relgain`. Contributions lose the lead-in (repeats the Problem Formulation opening and `sec:rw:gap`) and item 4 ("results"). Background: CBS in one sentence (nothing later uses it), Deep Q-learning kept as one defining sentence (Related Work uses it twice), CTDE removed (the Method explains it where it is rejected, [A128]), the Tien and Lischka paragraph cut (not cited later, Tien link broken). Related Work: the 47% of MAGAT cut. Kept on purpose: the tragedy of the commons (returns in the Discussion), the 6.3%, the 1024 agents and Pham's switch-off test.

**Open.** Deep Q-learning stays uncited as before. `sec:pf:scope` still says "If RQ4 is not reached", for the Problem Formulation pass.

**Model change.** None, text only.

### [A131] Future work: embedding feedback between storage and routers (author approved 2026-11-24)

**Where.** `6.Conclusion.tex` (`sec:future`, end of the storage paragraph). Tagged `% [A131]`.

**What.** Three sentences after the learned storage policy: storage could read the agents' own embeddings ($\xi_j(t)$, `eq:message`), averaged per shelf over a storage period, as shelf features beside $\hat\omega_t(v)$, and hand the routers a short vector per shelf (stock on its way, room reserved). Modelled out in `ideas/learned_storage_policy.md`, section "Variant: embedding feedback between storage and routers", from `ideas/slap_mapd_embedding_feedback_handoff.md`. Not planned (author). Deadlines from the same conversation left out.

**Model change.** None, text only.

### [A130] Introduction and Project Description, second pass: storage told as the arrival model, Token Passing's role, one name per idea (author approved 2026-11-24, review_introduction.pdf v1)

**Where.** `2.Introduction.tex` (Introduction, Aim and scope, RQ3, Contributions, Expected outcome), `E.Load.tex` (`app:load:method`, the reason for 0.6). Tagged `% [A130]`.

**What.** From the red comments `readability_review/intro_comments.pdf`. "Move stock as demand changes" was a leftover from before [A38]; it now says "place arriving stock by demand", that stock on a shelf stays there, and one sentence each on fixed and demand storage (code: `storage/arrival.py`). The measure moves into that paragraph and is named service time. "Differ only in how much one decision covers" becomes "differ in how much one decision covers", and what each robot sees and whose reward judges it follow from that ([A128]). Token Passing gets its reason: from the paper that defines MAPD, and it needs no training, so it sets the main load. Congestion-aware storage is named in the Introduction; "blocked" is the one name for its signal. "Learned messages", not "short". Aim and scope: "the coupling" and "how fast orders are served"; the main load and why it sits below capacity (from Appendix E); the served share defined again (lost in [A129]). RQ3 "learned" for "trained". Contributions name the three problems, explain the classic score in words with Heskett, say "robots", and limit the pairing to one fleet size. Expected outcome loses its sentence about the text, says service time and robots, and gains the author's RQ4 expectation (messages help under every storage rule). SLAP cited to Reyes et al.

**Why 0.6 (author, 2026-11-24).** It comes from an early Token Passing run that found where the fleet falls behind (the pilot of [A31], 2026-10-14, 3 agents, 6 seeds). At about 0.6 of that point the fleet kept up with room to spare and its agents seldom waited for a task. Written into Appendix E.

**Open.** A sentence on why warehouses and robot fleets matter, before the first paragraph, was offered and not answered.

**Model change.** None, text only.

### [A146] The higher load of the loop test is 0.9 of Token Passing's capacity (Design change, author approved 2026-11-24, review_introduction.pdf question 3a; tagged [A131] until 2026-11-26, renumbered because [A131] also names the embedding-feedback entry; revised by [A148])

**Where.** `E.Load.tex` (`app:load:method`, new display `lambda_high`), `5.Experiments.tex` (`tab:expfactors`, row "load for the loop"). Tagged `% [A131]`, renumbered `% [A146]` on 2026-11-26.

**What.** RQ2 runs congestion-aware and demand storage at the main load and at lambda_high = 0.9 lambda_capacity, for every controller. The learned controllers are judged there by served share.

**Why.** The rule of [A84], the highest load where every trained controller still keeps up, has no answer: the learned controllers already fall behind at the main load (Experiments, "Keeping up"). So Token Passing sets this rate too. 0.9 sits close to the limit, where the aisles should be fuller, and Token Passing should still keep up because every tested rate below its capacity passes.

**Rejected.** Dropping the higher load (RQ2 at the main load only), and running it for Token Passing alone.

**Revises.** [A84] (its Gap: the higher load).

**Open.** The runs at 0.9 of capacity are not done. The evaluation needs the higher load as one more condition for demand and congestion-aware storage under every controller and Token Passing. The Results then need RQ2 at this load.

**Closed by [A148] (2026-11-26).** The higher load is dropped, RQ2 runs at the main load only. Nothing is left to run.

### [A132] Introduction opens on why picking matters; the scope sentence on RQ4 not being reached is cut (author approved 2026-11-24)

**Where.** `2.Introduction.tex` (new first paragraph), `3.ProblemFormulation.tex` (`sec:pf:scope`). Tagged `% [A132]`.

**What.** Two sentences of motivation before the two decisions: order picking is the most labour-intensive and costly warehouse activity, up to 55% of operating cost (de Koster et al. 2007, abstract checked on Semantic Scholar 2026-11-24), and in warehouses where mobile robots fetch the goods, such as Kiva systems (Weidinger et al. 2018), how fast orders are picked depends on where the stock sits and how the robots move. The scope sentence "If RQ4 is not reached, the results say nothing about communication" is cut, since RQ4 is answered.

**Open.** The Merschformann et al. abstract could not be fetched, so it is not cited here.

**Model change.** None, text only.

### [A133] Problem Formulation: the model kept, method and evaluation detail cut or moved (author approved 2026-11-25, review_problem_formulation.pdf v1 and v2)

**Where.** `3.ProblemFormulation.tex` (all sections), `5.Experiments.tex` (new paragraph "The gain test" before "Mapping questions to comparisons", one clause in "Scoring a condition"), `2.Introduction.tex` (demand storage sentence), both notation tables (row of $\mathcal{F}$). Tagged `% [A133]`.

**What.** From `readability_review/Checklist.md` sections 5 and 6, checked against the text, plus a second list from the author. P1: the Background named in full once, later "described in the Background". P2: the DSLAP is named first, the pilot numbers (43 %, 25 %) leave the chapter and stay in Appendix G (`app:cal:arrival`), partly undoing [A123]. P3: the capacity example in words, matrix product dropped. P4 option a (checklist 6.3): a storage rule places arriving stock and ranks the shelves a line takes from; $F$ means both parts and $\mathcal{F}$ holds both ("and nothing else" cut); the congestion-aware listing now writes $v_{(i)}$ as in the pickup rule. P5: busy and free said once; what an idle agent does moved from "Direction to the target" to "A task's life", the target section keeps one sentence. P6 and P12: two sentences swallowed by mid-line `%` tags restored ("The centralised policy is", "It looks at the whole fleet and not at one"). P7: forward pointers cut where the Method already holds the content (two forms of the distance label, the crowding weight paragraph, masked moves, the scoring opening); kept only for $R_i$, $\gamma$ and "the reward is given in", which the chapter leaves open on purpose. P8 and N6: the 2/5 crowding example cut, `fig:crowding` carries it. N5: $\zeta_1 = 14-5 = 9$ cut, `fig:lifecycle` shows it. N4: the storage update example in one sentence. P9: subsection "Putting the pieces together" removed, `eq:observation` closes the crowding subsection. N7: crowding subsection titled "for every controller". P10 (checklist 6.1 and 6.2): the prose inventory, the policy/kernel explanation and the sequential-draw repeat cut; the learned policy is the routing rule of a controller, assignment sits in $P$; "only the observation changes" replaced by the three differences of Who decides. P11: the $\Delta$ paragraph trimmed to the trade-off (learning and the sweep table cut). N1: "storage epochs" to "storage updates". P13: full stop after `eq:split`. N2: "queue split" to "service-time split" in `tab:measures`. P14: the gain test, `eq:rqformal`, `eq:relgain` and the 95 % reporting line moved to the Experiments (labels unchanged); the factor paragraph cut (third copy after Aim and scope and `tab:expfactors`); the Experiments' "paired t-test" clause now points to the gain test. P15: scope keeps the boundary only (how to add deadlines or re-tasking cut). P16: about 200 lines of commented-out old text removed (in git). N3: Introduction, demand storage puts stock "on the free shelves with the shortest trips" (code ranks by the dock, shelf, workstation trip [A122]).

**Kept on purpose.** Pickup rule and controller definitions stay in the Problem Formulation ([A123], [A125]); the task-route figure stays (tea task $\tau_1$ reused); the storage-update figure stays (only place a lost pallet is shown); the count examples of the keep-up check stay.

**Model change.** None, text only.

### [A134] Problem Formulation round 2: design reasons to the Method, reporting to the Experiments and Appendix C (author approved 2026-11-25, review_problem_formulation_v3.pdf)

**Where.** `3.ProblemFormulation.tex`, `4.Implementation.tex` (`sec:method:storage`, `sec:method:model`, `sec:method:training`), `5.Experiments.tex` ("Scoring a condition", new paragraph "Stalls"), `C.ModelDetails.tex` (new `app:measures:keepup`). Tagged `% [A134]`.

**What.** R1: action numbering cut from the learning problem (the Method already has it), the four-exit example moved to "Only moves that exist". R2: why messages are learned (a hand-picked message cannot say where the sender heads) moved to the Method's "Messages"; the Problem Formulation keeps that a message is part of the policy. R3: why the field of view is small moved to the Method's model opening; the limit stays. R4: "sharing one policy suits agents that are all alike" cut (the Method's training section gives it). R5: what $\theta$ stands for per controller moved to "How the controllers learn"; the credit difference stays. R6: why every controller reads the crowding feature, the CRAMP source and the appendix pointer moved to "What the network reads"; the chapter keeps that every controller reads only the agent's own value. R7: smoothing of $\hat\omega$ (few picks per period, a shelf with no pick yet reads 0) moved to the Method beside `eq:standstill`. R8: stalls moved unchanged to the Experiments. R9: "the backlog over the run is shown" moved to "Scoring a condition"; the finite-horizon limit stays. R10: the reasons of the keep-up counting and both count examples (900/600, 800/10) moved to Appendix C, `app:measures:keepup`; the chapter keeps each rule in one sentence.

**Model change.** None, text only.

### [A135] Problem Formulation round 3: seams after the cuts, smaller figures (author approved 2026-11-25, review_problem_formulation_v4.pdf)

**Where.** `3.ProblemFormulation.tex`, `4.Implementation.tex` (`sec:method:storage`, `sec:method:model`). Tagged `% [A135]`.

**What.** S1: the storage update now says what a valid placement is, and $\mathcal{F}$ is defined once, in Orders and tasks (placement and ranking, [A133] P4a). S2: `eq:estimates` moved up beside the words on $\hat\rho$. S3: the field of view's limit joined its paragraph (the one-line paragraph under `fig:observation` removed). S4: "so $a_2$ can take its next task once $\tau_1$ is delivered" replaces a "So" that did not follow. S5: the Method's crowding sentences ([A134] R6) get their own paragraph "Crowding" after the vertex features. S6: the reason for smoothing $\hat\omega$ comes before the choice of five readings. G1 to G9: figure widths only (instance 0.6, observation 0.7, storage update 0.6, pickup rule 0.6, crowding 0.45, loop 0.8, arriving tea 0.7, lifecycle 0.85, conflicts 0.85). The chapter ends one page earlier (PDF pages 20 to 42). G10 (removing a figure) declined.

**Model change.** None, text and figure sizes only.

### [A137] Token Passing section: how it works stays in the Method, its role moves to the Experiments (author approved 2026-11-25, review_method_reference.pdf v2)

**Where.** `4.Implementation.tex` (Method opening, `sec:method:reference` renamed "Token Passing", label kept), `5.Experiments.tex` ("Factors", the #84 mockup filled). Tagged `% [A137]`.

**What.** A3: the loop says a learned agent chooses a move and a Token Passing agent takes the next step of its path. A4: the role told by design in Factors (measured against, runs under every storage rule at the main load, sets the load in Appendix E and the storage period and pallet size in Appendix G, gain read with the workstation wait in mind). B1: Token Passing rather than TPTS, because with task swaps an agent can lose its task while a learned agent keeps its task (the "less computation" clause dropped as the weaker reason). B3: index order, which Ma et al. leave open. B4: the A*, ICBS, ICTS sentence dropped. C1: $s_j$, $g_j$. C2: "planner". C3: space-time A* in plain words. C4: well-formed is enough, not needed. C5: no "drives". D1: the token pointed back to the Background. D2: split into a task paragraph and a path paragraph. D4: the workstation wait in one sentence, pointing back to the scope item. Review tweaks: "chooses its own tasks" said once in the section, "no shelf or delivery point" cut (the endpoint definition covers it). E1: no figure.

**Open.** "What is logged" still says the load comes from a Token Passing pilot, which Factors now says too. Handled in the next Method review.

**Model change.** None, text only.

### [A138] Method parts that are not method moved out (author approved 2026-11-25, review_method_moves.pdf parts 2 to 7)

**Where.** `4.Implementation.tex` (`sec:method:assignment`, `sec:method:resolution`, `sec:method:rl`, `sec:method:training`, `sec:impl:logging`, `sec:impl:cost`, `sec:impl:validation`), `5.Experiments.tex` ("Training", "Scoring a condition", "Compute environment"), `I.Reward.tex` (`app:reward:method`), `K.Checks.tex` (`app:repro:ma`). Tagged `% [A138]`.

**What.** Part 2: the fleet 32 story (charge of a new task's distance, agents stop before the workstation) moved to Appendix I; the reward keeps the reason in words. Part 3 (author's correction): the Method's training paragraph on seeds and the two stages moved **unchanged** to the Experiments "Training", because the reasons make the numbers understandable; the proposed condensed rewrite was rejected. Part 4: `tab:evalparams` and the load source left "What is logged"; $f_{\mathrm{up}}$ now pointed to in "Scoring a condition". Part 5: "Computational cost" keeps how runtime is timed; why it is reported and what it is compared with moved to "Scoring a condition"; "Compute environment" points back for the hardware. Part 6: the put-away priority guess left the assignment section (the Discussion has it). Part 7: "accepted whole" dropped from `sec:method:resolution`; Ma et al. match now "8% shorter on average" in the Method and Appendix K.

**Open.** Part 1 (lock example to the Results) goes in with [A136].

**Model change.** None, text only.

### [A139] Implementation chapter matches the code; kappa_T named "decision time" everywhere (author approved 2026-11-25, review_implementation.pdf)

**Where.** `4.Implementation.tex` (`sec:impl:simulator`, `sec:impl:logging`, `sec:impl:cost`, `sec:impl:validation`), `5.Experiments.tex` ("Scoring a condition", "Compute environment"), `3.ProblemFormulation.tex` (reported measures), `styles/eqnames.tex`, both notation tables, `K.Checks.tex` (`app:repro`), `L.Results.tex` (two table headers). Tagged `% [A139]`.

**What.** A6: agents move at the same time but choose in turns under the centralised and section-based controllers; PettingZoo dropped (not used in code). A2: what each measure needs is logged while the run goes. A3: blocked is a count per task plus its longest stretch. C2: "trace" replaced by "log" or plain words. A5: kappa_T is the sum of assignment and routing; routing holds building each agent's input for a learned controller; the reported value comes from the separate timing runs. A8: the checks show the hard rules hold. C1: one name, "decision time" (eq:runtime is now "mean decision time"), matching the Results. Settled earlier: A4 ([A111]), A7, B2, D1, D2 ([A138]); E1 dropped; B1 kept in "Choosing together".

**Model change.** None, text only.

### [A140] The workstation lock figure leaves the Method (author approved 2026-11-25)

**Where.** `4.Implementation.tex` (`sec:method:resolution`, `sec:method:reference`). Tagged `% [A140]`.

**What.** `fig:workstationlock` (an 8-agent earlier run under the old hold measure) and the paragraph telling that run removed. The Method explains the lock in words. Replaces part 1 of review_method_moves.pdf (move to the Results). With [A136] the Results show locks per controller at each fleet size, as the RQ3 scaling does; a new picture, if any, is drawn from a seed that locks in the current replays.

**Model change.** None, text only.

### [A141] Halo instead of "boundary protocol" (author approved 2026-11-25)

**Where.** Both notation tables (`2.Notation.tex`, `A.Notation.tex`, rows $H_q$ and $s^{(q)}_t$), `C.ModelDetails.tex` (the paragraph on the section-based field of view). Tagged `% [A141]`.

**What.** The chapters call the strip outside a zone its halo ([A119]), so the tables and Appendix C now say halo, not "boundary protocol". The Appendix C paragraph is also shortened ("One detail needs stating explicitly" cut).

**Model change.** None, text only.

### [A142] RQ3 asks about scale, the red text of the Experiments chapter written, appendix TODOs closed (author approved 2026-11-25, review_results_red_text.pdf v1 to v3)

**Where.** `2.Introduction.tex` (fourth factor, RQ3, expected outcome of RQ3), `5.Experiments.tex` (factors, gain test, mapping, training, warm-up and pairs, run plan, compute, Results opening, training figure, RQ1, RQ3, costs, Discussion, earlier work, threats), Appendices B, D, E, G, H, I, K, L. Tagged `% [A142]`.

**What.**
- RQ3 asks about scale, not load: as the warehouse and its fleet grow, does the gain of RQ1 hold, and does a controller trained on 16 robots still keep up in a larger warehouse? The arrival rate was never varied, and training at every size did not fit the time and compute. The 16-agent policies played at 8, 32 and 64 agents (128 for decision time) are the test of scale. The old prediction that the decentralised controller stops keeping up first is kept.
- Token Passing is compared on the test seeds at every fleet. At 8 agents its gain becomes 18.4 % [13.1, 23.7] (was 14.1 % on seeds 0 to 19). 32 and 64 agents are queued on the Lenovo (`~/thesis_runs/tp_testseeds3264_2026-11-25`), red TBD until then. Filled 2026-11-25: 32 agents 18.0 % [14.3, 21.6] demand, 16.8 % [13.4, 20.2] congestion-aware, fixed 305.2; 64 agents 14.4 % [11.5, 17.4], 13.4 % [10.3, 16.6], fixed 382.0. Every seed faster under both rules.
- The served share at 32 and 64 agents is recounted with `served_counts.py` (the perf rows on bdfda94 left out lines waiting for stock). No learned policy keeps up there (0.28 to 0.63).
- Appendix L at 8 agents comes from the test of scale (16-agent congestion-aware policies, Token Passing all rules), per the decision of 2026-11-23, not from the earlier runs trained at 8 agents.
- Removed: the mapping-table mock-up, the multiple-tests mock-up (no correction named), the backlog trace and crowding scatter figures, the split figure (now panel (b) of the RQ3 figure), the reward sweeps of Appendix I (never run; the fleet reward test is separate), the size test of Appendix D, the check table and timing figure of Appendix K, the full congestion test TODO of Appendix G (first test stands).
- Added: training curves as tasks per step (`fleet16_training.py`), training time, compute table per machine, threats on stock that never moves, the two effects of congestion-aware storage, one generator, features without vertex identity, training budget, untested weights, the two ratios, training at 16 only.

**Model change.** None. RQ3 is reworded, the design is what was run.

### [A136] The lock test: two neighbouring agents stand still for 200 steps, and how an episode ends (author approved 2026-11-25, review_lock_test.pdf v1 to v3)

**Where.** `5.Experiments.tex` (Setup "Training", RQ1 lock definition and `tab:exp:locks`, the paragraph on locks spreading the seeds removed, `fig:exp:seeds` caption, RQ3 scale, RQ4 communication, Discussion "Why the learned controllers fall behind", "What could have been done differently", earlier work, threats), `4.Implementation.tex` (`sec:method:training`, how an episode ends), Appendix L (lock paragraph, `tab:app:locks`). Figure `fleet16_seeds.png` redrawn. Tagged `% [A136]`.

**What.**
- A lock is two agents on neighbouring vertices that both stand still, each holding its task, for 200 steps in a row (`longest_pair_stand_still`, slap-mapd-coupling PR #216). The old count (`longest_two_agent_hold` >= 500) took any two slow tasks anywhere and grew with the fleet without a jam. The threshold is set from Token Passing, whose longest single wait is at most 74 steps on the test seeds, and was fixed before the learned runs were counted. No other threshold was run (author: no time). The text states the limits instead: a lock is a symptom with several causes, and shorter stops go to the blocked time.
- Counts from replays of every episode that could reach 200 steps (70 episodes, each matched its original row), `~/thesis_runs/locks_replay/`, `thesis-progress/results/L_results/scaling/perf/locks_README.md`. At 16 agents only the decentralised controllers lock (fixed 9, demand 1; with messages fixed 2, congestion-aware 1). Locked seeds serve no less (0.34 against 0.24 under fixed storage), so the claim that the learned controllers fall behind through locks is dropped. Decentralised agents stand still alone for long (median longest stand-still 80 to 321 steps against 9 to 16 for centralised). Why was not traced (option (a), author).
- RQ4 turns around on locks: messages make them rarer (9 to 2 under fixed storage).
- Scale: the congestion-aware policies lock on no seed at 8 and 16 agents. At 64 agents decentralised 7, with messages 7, section-based 3, centralised 0. Token Passing 0 at 32 and 64.
- How an episode ends (code: truncated, not terminated, so PPO bootstraps the last value). Method gets one sentence, Setup gets the reason no run is stopped on a jam (from the stall rule, recoveries from 94 and 223 steps), threats get the missing cost on work left open at the cut.
- Appendix L: 8 agents congestion-aware only (test of scale, [A142]), counts at 200 and 500 steps, the 1250 column dropped.

**Still red.** Centralised demand at 16 agents (eval-pc still testing; check its candidates, hold >= 200 and stand-still >= 200, through `locks_replay/one.sh`). Where the locks sit (position trace, `~/thesis_runs/locks_trace/`, analyse.py).

**Model change.** None. A measure and its reading change.

### [A143] Appendix C keeps only what the thesis points to (author approved 2026-11-25, review_appendix_C.pdf v1)

**Where.** `C.ModelDetails.tex` (rewritten), `4.Implementation.tex` (ties paragraph of `sec:method:storage`, opening of `sec:method:model`, mask paragraph "Only moves that exist"), `A.Notation.tex` (row $\hat c$ removed), `styles/eqnames.tex`, `Appendices/overview.tex` (row C). Tagged `% [A143]`.

**What.** From `readability_review/appendix_C_modeldetails_comments.md`. Cut because nothing pointed to them or they repeated the chapters: the opening sentences, C.1 storage and its ties subsection (the tie order is in the Method), the example state of C.2.1, the first paragraph of the congestion subsection (the Method's "Crowding" paragraph says it), the example table, the distance-label bound and its equation (every edge costs 1), the C.3 opening, the blocked time against the shelf estimate, the one-step cost (the reward table gives c_move and c_wait), and Figure C.1 (the same blocks as the Method's architecture figure, in symbols). The overflow shares under the trip legs (run results, 8 percent Token Passing, 40 to 60 percent learned, no rows found) are removed; Token Passing's share stays in `app:load:validity`. Fixed: Kipf's layer is "the same shape", not a special case, and van Knippenberg's layer also reads edge costs (their Section 2.3); crowding is used in three places (input, reward, reported mean), not only averaged; the mask is credited to PRIMAL (their III-B), also in the Method. Order: sources, keep-up count, formal statements in the Method's order, the halo paragraph under the halo. The keep-up count stays in C (author). Labels the chapters use are kept; `app:measures` now sits on the CRAMP paragraph and `app:controllers` on the controllers definitions.

**Model change.** None, text only.

### [A144] Centralised demand at 16 agents in, the served table rebuilt on the long runs (author approved 2026-11-25, in chat, no review PDF)

**Where.** `5.Experiments.tex` ("Keeping up", `tab:exp:served`, RQ1 the controller, RQ4 communication, `tab:exp:locks`), Appendix L (`tab:app:locks`). Figure `fleet16_seeds.png` redrawn. Tagged `% [A144]` (the lock cells keep their `% [A136]` tag).

**What.**
- Centralised demand (`demand_long_part2`) evaluated on the PC 2026-11-25 15:36: checkpoint_000011 (iteration 36), the same at f_up 0.9 (no checkpoint keeps up on every validation seed, so the highest throughput wins). Test, recounted with `served_counts.py`: served 0.68, 0.193 tasks per step, 0 of 20 keep up. Locks 0: the longest stand-still is 32 steps, so no seed is a candidate and nothing was replayed.
- `tab:exp:served` holds every long run now (the TODO [A110] first-run numbers are gone): centralised 0.78 (4), 0.68 (0), 0.81 (5); section-based 0.76 (6), 0.74 (1), 0.79 (6); decentralised unchanged; with messages 0.63 (3), 0.69 (5), 0.78 (7). The author asked for an overview: one single-column table, share with the seeds that keep up in brackets, the best learned share per rule in bold, instead of eight columns side by side.
- RQ4 turns around: messages raise the share under fixed (0.29 to 0.63) and demand storage (0.53 to 0.69), and leave it about the same under congestion-aware storage (0.80 against 0.78). It said messages lower it under both.
- RQ1 the controller: the red text is replaced by the fixed and demand numbers. The centralised controller is never clearly first, so "deciding for the whole fleet at once did not pay" stands.
- "Keeping up": all four learned controllers serve about 0.8 under congestion-aware storage and keep up on 5 to 7 seeds.

- Lost stock: centralised demand loses 0.4 percent of the arriving units (4 of 20 seeds). The chapter's "the centralised one none" is corrected, `tab:app:lost:16` filled (TODO [A123] closed).
- Appendix L at 16 agents rebuilt on the long runs (author: "do both", then "yes do the appendix text and figures"). The learned rows of `tab:app:check:16`, `tab:app:result:16`, `tab:app:cost:16`, `tab:app:backlog:16`, `tab:app:stock:16` come from `thesis-progress/results/L_results/long_runs_16/tables.py`. The stall column is counted for the first time ([A118], no task finished for over 36 / 0.18 = 200 steps): Token Passing and centralised 0, section-based 3, 2, 1, decentralised 9, 3, 0, with messages 5, 7, 3. Learned decision times are n/a in the cost table (8 episodes at once on the CPU), pointing to `app:results:scaling`. The opening text is rewritten on the long runs. The figures `fleet16_served.png` (same as `fig:exp:seeds`), `fleet16_val_vs_test.png` (validation is no longer shorter than the test) and `fleet16_runtime.png` (first-run times, 110 and 73 ms) are dropped with their paragraphs.

**Model change.** None, results only.

### [A145] The Problem Formulation says that shelves, workstations, docks and endpoints are dead ends (author approved 2026-11-26, in chat, no review PDF)

**Where.** `3.ProblemFormulation.tex`, the paragraph on positions with a special role, two sentences tagged `% [A145]`.

**What.** "Each of them is a dead end next to an aisle. An agent comes in from the aisle position beside it and leaves the same way." Until now only Appendix D said it (every storage, workstation, dock and parking vertex is a leaf with one edge each way to the aisle vertex beside it, `instances/generator.py`). The Discussion will argue that this layout makes blocking harder than on the MAPF benchmark grids, where a task cell lies in a corridor and can be reached from several sides, so the reader must meet the fact where the warehouse is defined. The comparison itself goes to a new section of Appendix D (figure of our warehouses and benchmark maps as grids, share of task positions with one neighbour), next.

**Model change.** None, text only. The layout was always built this way.

### [A147] Threats, contribution 3 and the stall told apart from the lock (author approved 2026-11-26, rq_alignment.pdf T5)

**Where.** `5.Experiments.tex` (Setup "Stalls", the lock definition in Results, Threats: checkpoint item, one-training-run item, lock item), `2.Introduction.tex` (contribution 3), `L.Results.tex` (16 agents, stall paragraph and one sentence on a 100-step lock threshold), `H.Horizon.tex` (`app:cal:stall`, the stall count). Tagged `% [A147]`.

**What.**
- Threat on the checkpoint: it said validation ran 2000 steps, true only of the first stage. Now: 5 validation seeds of 16,000 steps with no warm-up, against 20 test seeds of 10,000 steps with 5000 left out, and every chosen policy served 0.06 to 0.26 more in validation (draft said 0.25; the exact largest gap is 0.256, with messages under demand storage). Two possible reasons, stated with "may".
- Threat on one training run: "Playing one policy under every rule separates the two, and there the rule alone made no difference" deleted. It pointed at the dropped Regime 1 test ([A114]). Now "Several training runs per rule would be needed to tell the two apart." Regime 1 stays out of the thesis.
- Contribution 3: the clean storage comparison is Token Passing's. A learned controller is trained under each rule on its own, so its difference may also come from the training run.
- Stalls: "jam for a stretch and then catch up" rewritten (none of the stalled test runs keeps up). The stall length is named, 200 steps at 16 agents. "Jam" names the stall, "stuck" agents in a lock.
- A lock is not a stall (Results and Appendix L): a stall stops the whole fleet, a lock holds two neighbouring agents. The two mark different seeds (decentralised, fixed: stalls on 9, locks on 9, 3 do both). One sentence in Appendix L on 100 steps (`locks_README.md` step 2c, `thresholds.py`): decentralised 13, 7, 2, centralised and section-based none.
- Appendix H: 31 of the 240 learned test runs stall, none keeps up (was 33 of 220; 240 = all 12 long runs, 31 with messages under congestion-aware storage at checkpoint_000002, [A149]). The recount TODO is closed.

**Rejected.** Widening `tab:app:locks` to four thresholds; Regime 1 back as a footnote.

**Revises.** The [A99] threat item, the one-run threat of [A142], contribution 3 of [A130], the stall paragraph of [A134].

**Code.** `rq_alignment_2026-11-26/apply/x1.py` (validation against test, stall counts).

**Model change.** None, text only.

### [A148] RQ2 at the main load only, the higher load dropped (Design change, author approved 2026-11-26, rq_alignment.pdf T2)

**Where.** `2.Introduction.tex` (coupling paragraph, RQ2, Expected outcome), `3.ProblemFormulation.tex` (`sec:pf:coupling`, last sentence of the two-paths paragraph), `5.Experiments.tex` (`tab:expfactors` row "load for the loop" removed, mapping paragraph, RQ2 results, `tab:exp:rq1` new column, Discussion "What was expected" and "The price of avoiding congestion", one Threats item), `E.Load.tex` (`app:load:method`, the display $\lambda_{\mathrm{high}}$ removed). Tagged `% [A148]`.

**What.** RQ2 compares congestion-aware with demand storage at the main load only, paired by seed. Token Passing: the gain over demand storage as a percentage of service time under fixed storage (same base as `eq:relgain`, so it is the difference of the two gain columns of `tab:exp:rq1`). At 8 agents the other base (demand storage) gives a small loss, 2.9 % [0.2, 5.5], said in one sentence. Learned controllers: the difference in served share. Mean crowding read alongside. The Expected-outcome sentence on the higher load is deleted, not reworded (it would be changed after the results).

**Why.** Token Passing is the reference the load is built from, and at the main load it keeps up on every seed. The learned controllers already fall behind at the main load. The time left did not allow the runs (Appendix E says so).

**Numbers (20 test seeds).** Token Passing, congestion-aware over demand: 8 agents -2.0 % [-3.9, 0.1] (6 seeds faster), 16 -0.1 % [-2.7, 2.4] (13), 32 -1.2 % [-3.1, 0.7] (8), 64 -1.0 % [-2.6, 0.6] (12). Blocked time per pick at 16 agents 2.03 to 1.89, -0.14 [-0.28, -0.01]. Served share, congestion-aware minus demand: centralised +0.136 [0.119, 0.152], section-based +0.060 [0.036, 0.084], decentralised +0.267 [0.239, 0.295], with messages +0.097 [0.050, 0.145] at checkpoint_000002 (16 seeds; the draft's +0.094 was checkpoint_000003). Crowding with messages 0.198 to 0.157.

**Rejected.** Running the higher load after all; citing Regime 1 as a hint that the learned rise comes from training ([A114] stands).

**Revises.** [A146] (was the second [A131]): closed. The Gap of [A84].

**Open.** What blocked time is made of (chosen waits against overridden moves) waits for the T7 replay.

**Code.** `rq_alignment_2026-11-26/t2/tp.py`, `apply/tp_blocked.py`, `apply/x1.py`.

**Model change.** None, text only. No notation row held $\lambda_{\mathrm{high}}$.

### [A149] RQ1 and RQ4 answered on paired served share; with messages under congestion-aware storage at its chosen checkpoint (author approved 2026-11-26, rq_alignment.pdf T3 and X1)

**Where.** `5.Experiments.tex` (Results opening, "Keeping up", lost stock, the served-share paragraph, `tab:exp:served`, lock text and `tab:exp:locks`, RQ1 storage adaptation, RQ1 the controller, RQ4, Discussion "What was expected", Costs), `L.Results.tex` (16-agent opening, `tab:app:check:16`, `tab:app:result:16`, `tab:app:cost:16`, `tab:app:backlog:16`, `tab:app:stock:16`, `tab:app:lost:16`, `tab:app:locks`, new `tab:app:paired:16`). Tagged `% [A149]`.

**What.**
- X1: the policy with messages under congestion-aware storage is reported at checkpoint_000002, the [A60] choice at f_up 0.9 ([A111]), as the test of scale already plays it. `tab:exp:served` 0.78 (6), "keep up on 5 to 6 seeds", stalls 1 (was 3), lost stock 0.6 % on 3 seeds (was 2.6 %). Appendix L rows regenerated: `long_runs_16/tables.py` and `lost_units/lost_units.py` now read the `_f09_checkpoint_000002` folder for that run.
- The learned half of RQ1: the reason is stated once in the Results opening (no condition keeps up on all 20 seeds, so the gain test cannot be applied), then "cannot be measured". Served share is said to measure how much work is finished, not how fast.
- Paired differences in served share, 95 % t-intervals over 20 seeds, in a new Appendix L table (26 intervals). Chapter 8 keeps only the numbers its text uses. One sentence that the demand-storage interval of centralised against section-based, [0.006, 0.107], only just clears zero and the 26 intervals carry no correction.
- Bold removed for centralised under fixed storage in `tab:exp:served` (0.78 against 0.76, paired 0.017 [-0.051, 0.085]).
- RQ4 as differences between two checkpoints: fixed +0.342 [0.247, 0.437], demand +0.152 [0.077, 0.227], congestion-aware -0.018 [-0.058, 0.022].
- Discussion: whether the centralised controller gains the most could not be tested.
- Costs: the long stage took 25 to 55 hours per run (lead's correction 2026-11-26, from result.json time_this_iter_s with Colab CPU first parts; total about 518 h).

**Still red.** The lock count of with messages under congestion-aware storage at checkpoint_000002 (`tab:exp:locks`, `tab:app:locks`, the lock sentence in Results). Seeds 200000, 200006 and 200012 reach 200 steps of single stand-still and of two-agent hold, and were never replayed, so it is 0 to 3. Checkpoint_000003 gave 1. Needs three replays (`locks_replay/one.sh`). The figure `fleet16_seeds.png` still reads checkpoint_000003 for that run and its lock crosses come from the checkpoint_000003 replays, so it is redrawn after the replays.

**Rejected.** The paired table in Chapter 8; treating the just-clear demand interval as "cannot be told apart".

**Code.** `rq_alignment_2026-11-26/t3/paired.py`, `t3/ck2.py`, `apply/paired_table.py`, `apply/x1.py`.

**Model change.** None, results and text only.

### [A150] RQ3 says what was run: Token Passing's gain at every size, the 16-agent congestion-aware policies played without new training (author approved 2026-11-26, rq_alignment.pdf T1)

**Where.** `2.Introduction.tex` (fourth factor, new motivation paragraph in Aim and scope, RQ3, Expected outcome of RQ3), `5.Experiments.tex` (`tab:expfactors`, mapping paragraph, Training, RQ3 results, Discussion opening, "What was expected", the carrying-over paragraph), `L.Results.tex` (new subsection `app:results:tests:scale`, `tab:app:scale:share`). Tagged `% [A150]`.

**What.**
- RQ3: "When the fleet, its warehouse and the order rate grow together from 8 to 64 robots, each size at its own main load, does the gain of demand storage over fixed storage under Token Passing hold? When the learned controllers trained on 16 robots under congestion-aware storage play the other sizes without new training, how much of the arriving work does each serve, and does it keep up?" Throughput per agent dropped from RQ3. Decision time is a cost beside RQ3.
- Why congestion-aware policies are carried to the other sizes (author): that rule closes the loop, the coupling the thesis studies.
- The mapping paragraph of 8.1 is one paragraph for T1, T2 and T3: one factor per comparison, the gain test where both keep up, served share where a fleet falls behind.
- "Does not scale" and "tied to the size they trained at" replaced: the share falls as the fleet grows, for these checkpoints. Centralised serves the most at 32 and 64 agents, every paired interval above zero. The prediction that the decentralised controller falls behind first is kept and checked (holds in part). "Might be expected to carry over best" removed. The "share follows the size of the fleet" sentence left out (author). Discussion opening "14 to 20 %".

**Numbers.** Scale rows (`scaling/perf/rows`, served_counts.py): 32 agents centralised 0.63 [0.60, 0.67], section-based 0.51, decentralised 0.53, with messages 0.28; 64 agents 0.45, 0.35, 0.32, 0.28; no seed keeps up. Centralised minus section-based, decentralised, with messages: 32 agents 0.12 [0.06, 0.18], 0.11 [0.03, 0.19], 0.36 [0.24, 0.47]; 64 agents 0.10 [0.04, 0.15] (draft [0.05, 0.15], exact lower bound 0.0446), 0.13 [0.05, 0.21], 0.17 [0.08, 0.25]. Token Passing 1.00, 20 of 20.

**Revises.** RQ3 of [A142].

**Code.** `rq_alignment_2026-11-26/apply/scale_share.py`.

**Model change.** None, text only.

### [A151] Training appendix filled from the finished 16-agent runs (author approved 2026-11-26, rq_alignment T8)

**Where.** `Appendices/J.Training.tex`, Results. Tagged `% [A151]`. Script `thesis-progress/scripts/images/appendix_training.py` (prints both tables, draws the three PNGs, copied to `thesis/Images`).

**What.**
- Table J.1 (`tab:app:checkpoint`): only the twelve 16-agent policies. Chosen checkpoint, long-stage steps at it, served share and seeds kept up on validation (of 5) and test (of 20). Mean service time dropped, since only 3 policies keep up on every validation seed.
- New Figure J.1 (`fig:app:trainingstages`): tasks finished per step in the first and the long stage, rings at the warm-start checkpoint.
- Figure J.2 (`fig:app:trainingcurves`): keep-up recounted and checkpoint rule at f_up 0.9; with messages under congestion-aware storage now rings checkpoint 2.
- Figure J.3 (`fig:app:traininghealth`): PPO health redrawn for the 12 long 16-agent runs. One infinite KL (section-based, congestion-aware, long iteration 30) left out and said so.
- New Table J.2 (`tab:app:hours`): training hours and machine per run. Long stage 25 to 55 h per run, about 518 h in all; 8.2 "Costs" corrected to "25 to 55" (applied with [A149]).

**Why.** No policy is trained at 8 or 32 agents any more ([A142]), so those rows and the 8-agent health figure described nothing. Table J.1 was all TBD though the runs are finished. The checkpoint figure still ringed the 0.8 choice for with messages under congestion-aware storage, while the thesis tests the 0.9 choice ([A111]).

**Found.** `progress.csv` rows written after a restore are in another column order than the header (fake loss jumps), so health and hours are read from RLlib's `result.json`. Checkpoints of the first part of a split run were never validated, so they could not be chosen (true before this change too). Test serves less than validation for every policy, by 0.06 to 0.26.

**Revises.** [A108] and [A109] (the TBD checkpoint table and the 8-agent health figure), [A111] (ring of Figure J.2).

**Model change.** None, text, tables and figures only.

### [A152] Discussion: messages, van Knippenberg et al., Pham and Bera (author approved 2026-11-26, rq_alignment.pdf T4)

**Where.** `5.Experiments.tex`, Discussion ("What was expected", "Relation to earlier work"). Tagged `% [A152]`. ([A151] is the training appendix.)

**What.**
- Messages helped under fixed and demand storage (the demand interval clears zero, [A149]), not under every rule as predicted, and a difference also holds the luck of the training runs. No guessed reason added.
- Van Knippenberg et al.: the step costs here are theirs (move 0.1, wait 0.2). The one difference named is that a collision costs 2 and ends their episode, while here conflict resolution turns it into a wait. Dropped: "share part of the reward" (the paper does not say who gets the +10) and "here waiting is the cheaper choice". Over a route a detour is cheaper than the same delay spent waiting, the Method's view, used everywhere.
- Pham and Bera: reward as in their Eq. 8 (team reward, crowd term), blocking as an extra training target (Eq. 5, 6). Without the crowd reward success drops at every size (32 agents 18 to 9 %, 64 agents 9 to 3 %), and without the GNN too. They trained with at most 8 agents and name this as the reason.
- "Why the agents wait this long was not traced." stays until the T7 replay.

**Rejected.** The wait-split mock-up (waits for T7); a reason sentence for messages doing nothing under congestion-aware storage.

**Model change.** None, text only.

### [A153] Passing-seed order times, RQ3 load in Appendix E, no bold under congestion-aware storage (author approved 2026-11-26)

**Where.** `5.Experiments.tex` (Results, "Keeping up", and `tab:exp:served`), `E.Load.tex` (opening, main load, Conclusion). Tagged `% [A153]`.

**What.**
- Order service time on the learned controllers' passing seeds at 16 agents is now 700 to 1710 steps, against 215 to 280 under Token Passing (was 850 to 1250 against 210 to 260). One mean per controller and rule over its passing seeds, keep-up at f_up 0.9, with messages under congestion-aware storage at checkpoint_000002.
- Appendix E no longer says RQ3 varies the load or uses additional rates. RQ3 plays each fleet at its own main load ([A150]).
- `tab:exp:served` drops the bold on the centralised controller under congestion-aware storage. Its lead over section-based is not real by the paired interval, 0.020 [-0.033, 0.073] (`tab:app:paired:16`), as already done for fixed storage ([A149]).

**Numbers.** Learned cells with passing seeds: centralised fixed 1242 (4 seeds), congestion 999 (5); section-based fixed 1172 (6), demand 1711 (1), congestion 1243 (6); decentralised congestion 1194 (6); with messages fixed 844 (3), demand 1380 (5), congestion 703 (6). Token Passing 279 fixed, 218 demand, 217 congestion, 20 of 20 each.

**Code.** `rq_alignment_2026-11-26/apply/passing_order_range.py`.

**Model change.** None, text only.

### [A154] RQ3 asks whether a policy carries over to other sizes, with no sizes and no Token Passing in the question (author approved 2026-11-27, rq_alignment.pdf T1)

**Where.** `2.Introduction.tex` (RQ3, the scale paragraph in Aim and scope, Expected outcome of RQ3, Contributions item 3), `5.Experiments.tex` (mapping paragraph). Tagged `% [A154]`.

**What.**
- RQ3: "When a controller is trained at one warehouse size, can it be used at other sizes, with the fleet and the orders growing in step, and does it still keep up there?" The sizes (8 to 64), the training size (16) and Token Passing are design choices for the Experiments chapter, not part of the question.
- Token Passing sets the load at each size and shows each larger warehouse can be served. Its gain at every size stays in the results and the Discussion as that check, and is no longer an answer to RQ3. The expected-outcome sentence says so.
- Training at 8 agents was considered and cut: the 8-agent runs are the shorter earlier runs, so training length would be mixed with size. The 16-agent policies stay, as for RQ1, RQ2 and RQ4.
- The graph is a contribution, a sentence in contribution 3 (the simulator): the warehouse graph is built at several sizes. Not an aim and not a research question.
- The benchmark on Ma et al.'s large map (100 to 500 agents) is a validation result of the controllers, not a research goal or a contribution. Not yet written into the thesis.
- The sentence that the share follows the size of the fleet stays out ([A150]).

**Revises.** RQ3 of [A150]. The results, tables and Appendix L of [A150] are unchanged.

**Model change.** None, text only.

### [A155] Expected outcome of RQ2 predicts the served share too (author approved 2026-11-27, rq_alignment.pdf T2 question 3)

**Where.** `2.Introduction.tex`, Expected outcome, RQ2. Tagged `% [A155]`.

**What.** The second part of RQ2, whether the fleet serves more of the arriving work when the loop is closed, now has its prediction, stated without a condition on which fleets fall behind (author, 2026-11-27, since that would give the result away): it should serve more, because less time is lost to blocked robots, though longer trips may eat part of it. The higher-load sentence of [A148] stays removed. The prediction is the one behind the second RQ2 sentence, written down after the results, and the Discussion says the rise cannot be put down to the rule alone.

**Model change.** None, text only.

### [A156] RQ2 asks for sooner or more, and the storage rules are compared one step at a time (author approved 2026-11-27, rq_alignment.pdf T2)

**Where.** `2.Introduction.tex`, Research question (lead-in to the four questions and RQ2). Tagged `% [A156]`.

**What.**
- RQ2: "Does closing the loop, so that storage also avoids shelves where robots get blocked, let the fleet finish its orders sooner or serve more of them than demand storage does, at the main load?" The second sentence, "Where a fleet falls behind, does it let the fleet serve more?", is dropped because it assumed the result.
- One sentence before the list: the three rules are compared one step at a time, RQ1 demand with fixed, RQ2 congestion-aware with demand.
- Why not fixed against congestion-aware as a question: it mixes the two steps, so a gain could not be traced to the traffic feedback. It stays a reported column of `tab:exp:rq1`.
- Known limits of RQ2, already in the Discussion and Threats: each learned rule has its own training run, and the main load gives Token Passing little blocking to avoid.

**Revises.** RQ2 of [A148]. The prediction of [A155] stays.

**Model change.** None, text only.

### [A157] The Implementation chapter gains the generator, training, evaluation, and code and data, and loses its repeats (author approved 2026-11-27, implementation_chapter.pdf version 2)

**Where.** `4.Implementation.tex` (chapter opening, 7.1 to 7.4, new 7.5 to 7.8), `5.Experiments.tex` (the warehouses and Training paragraphs of the setup, Costs, the compute table), `D.Warehouses.tex` (D.4). Tagged `% [A157]`.

**What.**
- 7.5 The warehouse generator, moved from Appendix D with its wording. D keeps a four-sentence summary, the trip distance and the seed paragraph. The aisle-count paragraph of D is dropped, since the warehouse table already gives it.
- 7.6 Training, with PPO, the runners, checkpoints, the warm start (new in the text, as an implementation choice) and the software (Python 3.10, PyTorch 2.13 with CUDA 12.6, Ray RLlib 2.57). Table of machines moves here from the setup, with the rows for software, code, parallelism and decision time removed. The GPU cell reads Kaggle GPU or none, Colab L4 or T4 or none.
- 7.7 Evaluation: the split of seeds is stated once in the setup, 7.7 points back. Validation after training, the 10\,000-step test, sampling from the policy, and the shipments replay.
- 7.8 Code and data: `slap-mapd-coupling` is the code, `thesis-progress` only the scripts. The archive holds the last commit, the chosen checkpoints, settings, rows and scripts, not every checkpoint, traces or the warehouse tables.
- 7.3 takes the reasons for how decision time grows from 8.2, which keeps the measured numbers. 7.4 leads with replay and says that the layout and orders are the same for every rule and controller.

**Why.** The explanations of how the simulator works belonged in the chapter about it, and the setup should hold only the experimental choices. The author cut what the reader does not need: the list of four checks, the profile numbers, resume and machine moves, the session limits, the software row.

**Not done yet.** The replay paragraph (locks and wait split T7) waits for the T7 replay. A measure found by a second pass is to be merged into the original row. The wait-split sentence in 7.2 waits for it too. The 16-agent warehouse figure in 7.5 is a red placeholder. The hand-in archive and a thesis appendix folder are not built. Training hours (500 or 520, GPU and CPU) is open. The checkpoint interval of three was not tuned.

**Model change.** None, text only.

### [A158] The distance label moves from the Problem Formulation to the Method (author approved 2026-11-27, implementation_chapter.pdf Part 3)

**Where.** `3.ProblemFormulation.tex` (the section on what a decentralised agent sees, the subsection now called "The current target", the observation equation), `4.Implementation.tex` (the distance label paragraph before "Distance as a difference"). Tagged `% [A158]`.

**What.** The label $\eta_i(v,t)=d_G(v,v^\star_i(t))$ with its example and the source (van Knippenberg et al.) is now in the Method, keeping `eq:potential`. The Problem Formulation keeps the current target and says the map is known, so $o_i(t)$ holds $v^\star_i(t)$ in place of $\eta_i(\cdot,t)$.

**Why.** The label is a choice of input for the network, not something the problem fixes. The information is the same, because with the map known the target gives the distance of every vertex in view.

**Model change.** None. The code passes the same columns.

### [A159] Appendix K gains the large warehouse of Ma et al., with Token Passing and the two decentralised controllers (author approved 2026-11-27)

**Where.** `K.Checks.tex`, new section "The large warehouse" (`app:repro:large`, `tab:app:ma2017large`) before Results. Tagged `% [A159]`.

**What.** The large map is rebuilt from the paper's figure (81 by 101 cells, 3200 task endpoints, 632 start cells), 1000 tasks, 50 a step, 5 seeds, 10\,000 steps, 100 to 500 agents. Token Passing finishes all tasks and is 20 to 42 % shorter than the published curve. The gap grows with the fleet and is only partly explained by the start cells (up to about 35 of 90 steps at 100 agents). Start cells cannot explain a gap that grows with the fleet (500 agents start on 500 of 632 cells). A rough count from the map (mean shortest path between task endpoints 58 steps, about 3 paths per task at 500 agents) gives about 170 steps, against 166 here and 284 in the paper, which would need paths of about 95. The cause is not found, the map size (text 81 x 81, figure 81 x 101) or the paper's counting are the candidates. So the map is not a check of Token Passing, and the learned controllers are compared with our Token Passing. Neither learned controller finishes 1000 tasks in 10\,000 steps. The decentralised one takes about 3 times Token Passing's service time, with messages 11 to 14 times, and messages slow it 3 to 4 times at every size. The cause was not traced.

**Rows.** `thesis-progress/results/K_checks/ma2017_large/` (75 rows from Kaggle and the PC).

**Open.** Section-based and centralised at 100 and 200 agents are still running on the Lenovo (bench-large) and join the table afterwards. The red placeholder in the section marks it. The T6 draft (rq_alignment) treats the large map as separate, so it is not in that draft.

**Model change.** None.

### [A160] Section 8.3 says each point once, Future work is shortened, the Conclusion answers the four research questions, the abstract is drafted as a comment (author approved 2026-11-29, cuts_and_conclusion.pdf version 2)

**Where.** `5.Experiments.tex` (Discussion, "Why the learned controllers fall behind", "What could have been done differently", "Threats to validity"), `6.Conclusion.tex` (new section "Answers to the research questions", Future work shortened), `1.Abstract.tex` (draft kept as a comment). Tagged `% [A160]`.

**What.** The bullets "More training seeds", "Training from random weights", "Where agents wait" and "Deadlines on orders" leave the list. The first two fold into the one threat on training, the third into one sentence after "was not traced", the fourth into Future work. The threats on a learned storage rule, on the two changes of congestion-aware storage and on decision times are removed, since Future work, "The price of avoiding congestion" and "Costs" say them. The threat on locks keeps the layout facts and where the locks sit, and the shared reward goes to Future work. The Conclusion gives one paragraph per research question with the numbers of Chapter 8. It is not final. The abstract names Token Passing as the reference and the learned controllers as the goal, and carries their served shares.

**Why.** A point stood in two or three places. The Conclusion was missing, so no section answered the research questions.

**Model change.** None.

### [A161] The Problem Formulation is cut by about three pages, formal statements go to Appendix C and design reasons to the Method (author approved 2026-11-29, cuts_and_conclusion.pdf Part 5)

**Where.** `3.ProblemFormulation.tex` (opening, the storage rules, the storage update, the pickup rule, the stock condition, Who decides, the learning problem, the loop, how a run is scored, scope), `4.Implementation.tex` (where arriving stock goes, choosing together, how the controllers learn, Token Passing, the loop paragraph), `C.ModelDetails.tex` (new subsections under Definitions in full). Tagged `% [A161]`.

**What moved to Appendix C, unchanged.** The storage update `eq:storageupdate`, the pickup rule `eq:pickuprule` with its numbers, the zone partition `eq:partition`, the section-based policy `eq:sectionpolicy`, the tuple `eq:posg` with `tab:posg`, the transition probability, the observation function `eq:obsfunction`, the mean blocked time `eq:waiting`, the mean decision time `eq:runtime`, and the credit for older tasks and the backlog split (into How the keep-up check counts). The Problem Formulation keeps the words and points to Appendix C.

**What moved to the Method, unchanged.** "The rules are made by hand" and why standing still is the sign of crowding (Where arriving stock goes), the paragraph on why the storage period matters (same section), the comparison with the reservation table of prioritised planning (the claim mask), the citations for running the network once per agent (Centralised), the objective `eq:objective` with what $\pi_\theta$ and $R_i(t)$ stand for (How the controllers learn), and the sentence on several drop points per workstation (Token Passing). "One agent per workstation at a time" was already said in the Token Passing section, so the scope list keeps one clause, several drop points per workstation are not modelled.

**What was cut.** The last sentence of the opening, the two sentences "Weight and load are not modelled. Nothing happens at either end of a trip..." (the scope list says them), the mugs example, "where storage and routing meet", the table of what each controller sees (`tab:information`, the figure of the three windows says it, the Method cites the figure), the fixed action list (the Method says it under Only moves that exist), the three ways the controllers differ (said in Who decides), the forward reference to the reward, and the sentence on the crowding an agent sees in the loop section.

**Not done, already done.** The distance label and $o_i(t)$ were moved by [A158], and $o_i(t)$ holds the target and not the label, so nothing moves with it. The reward, the keep-up check and the crowding equation are unchanged.

**Model change.** None, text only.

### [A162] Results are worded as "not detected", not "no effect", and the RQ1 and RQ3 answers name what was tested (author approved 2026-11-29, after the rubric read of the PDF)

**Where.** `5.Experiments.tex` (RQ2 paragraph, the validation threat), `6.Conclusion.tex` (opening, RQ1, RQ2, RQ3), `1.Abstract.tex` (draft comment). Tagged `% [A162]`.

**What.** "Congestion-aware storage makes orders no faster" becomes "the experiment did not detect that it makes them faster", since an interval that holds zero does not show equivalence. The RQ1 answer says that with one training run per condition no advantage of either controller is established. The RQ3 answer says the policies serve less in the larger warehouses and none keeps up on any test seed at 32 or 64 agents. The validation threat says the seeds and the scored window both differ. The abstract says the learned controllers are compared on served share, which says how much gets done and not how fast.

**Why.** The evidence supports statements about these checkpoints and this load, and the wording now says so.

**Model change.** None.

### [A163] Background and Related Work rewritten to the style guide, the research gap section removed (author approved 2026-11-30, review_background_related_v2_2026-11-30.pdf)

**Where.** `3.Background.tex`, both chapters. Tagged `% [A163]`.

**What.** Both chapters open with what they cover and close by pointing on. Paragraphs lead with their point. Each paper is described in depth once (van Knippenberg and Pham only in Related Work). LNS-PBS, RHCR, MAGAT and DHC are named. A sentence says why Token Passing is the baseline and that stronger planners exist. The section-based controller is named as the Krnjaic zones without a learned manager. The two robotic warehouse papers have result sentences, read from their abstracts only. The section "Research gap and positioning" and the comparison table are removed.

**Why.** The author found the rewrite better and asked for the gap section to go. The Introduction states the gap briefly.

**Not done.** The bibliography style (`authoryear-ibid` to `authoryear` in `styles/preamble.tex`) is unchanged, and `GAIDeclaration.tex` is still empty. The `sec:rw:gap` label in `styles/xref/` comes from the last sync and is stale until `tools/sync_xrefs.py --build` runs.

**Model change.** None, text only.

### [A164] The Introduction is cut back, Project Description is removed, hypotheses and the load go to the Experiments setup (author approved 2026-11-30, review_introduction_v2_2026-11-30.pdf)

**Where.** `2.Introduction.tex` (rewritten, no chapter Project Description), `3.ProblemFormulation.tex` (opening cut, "Scope and assumptions" retitled "Limits of the model"), `5.Experiments.tex` (new paragraphs "The load and the keep-up check" and "Hypotheses", the Discussion refers to the hypotheses of the setup), `6.Conclusion.tex` (Limitations paragraph), `Frontmatter/03terms.tex` (new terminology page, included in `main.tex` after the list of tables). Tagged `% [A164]`.

**What.** The Introduction holds the motivation, the gap ("to our knowledge"), one aim paragraph, the questions without conditions, three contributions without a citation and a short scope. Token Passing, training, messages and the arrival rate are not named there. The hypotheses keep the old predictions and add a reason to each. The old Expected outcome and Aim and scope are removed. Labels `sec:project-description`, `sec:pd-aim-and-scope` and `sec:pd-expected-outcome` are gone, `sec:pd-rq` and `sec:pd-contributions` stay.

**Why.** The Project Description retold the Introduction, and the design of the study was met before the reader had the ideas for it.

**Follow-up, same day.** The model limits gain the items "Fixed fleet", "No deadlines" and "Permanent assignment" (the last two were loose paragraphs after the list). The threats to validity are sorted into three groups (scoring, controllers and training, what the experiments cover). "Stored stock never moves" is dropped from the Conclusion limitations, where it added nothing to the model list and the threats. The distance label threat is unchanged, the code still divides by 50 without a cap.

Then merged and cut: "Docks without limit" folded into "No handling, packing or dock limit", "No physical model" folded into "Homogeneous agents", "No deadlines" cut to one sentence (the contrast with van Knippenberg is gone). Two threats merged (memory with neighbours known only by features, one generator with the two ratios). The model limits are now 9 items and the threats 12.

**Model change.** None, text only.

### [A165] Citations use the AU template's ieee style, so "ibid." is gone (author, 2026-11-30)

**Where.** `au-thesis.cls`, the biblatex option `style=authoryear-ibid` becomes `style=ieee`, as in the AU template (`au-latex-thesis`). `natbib=true` stays, so `\citet` and `\citep` still work.

**What.** Citations print as numbers, "Ma et al. [4]" for `\citet`. The 12 "ibid." of the author-year style are gone.

**Why.** The author asked to follow the template. One style throughout, as the style guide asks. To go back, set the option to `authoryear` in `au-thesis.cls`.

**Model change.** None.

### [A166] A threat is added, Token Passing chooses its own tasks (author, 2026-11-30)

**Where.** `5.Experiments.tex`, Threats to validity, group "What the experiments cover". Tagged `% [A166]`.

**What.** One item. Token Passing takes the waiting task closest to it, the learned controllers get tasks from the shared assignment rule, so a gap between them mixes routing with task choice.

**Why.** The Method says it, the threats list did not. The comparison with Token Passing is read with this in mind.

**Model change.** None.

### [A167] "Main load" becomes "load", and the result sentences name Token Passing (author, 2026-11-30)

**Where.** All chapters and appendices (about 80 places), `Frontmatter/03terms.tex`, `5.Experiments.tex` (setup paragraph on the load, Discussion opening), `6.Conclusion.tex` (answer opening). Tagged `% [A167]` where the wording changed more than the term.

**What.** "Main load" is now "load". The setup says the load is the rate at which order lines arrive and that the experiments use 0.6 of the highest rate Token Passing keeps up at, as the load of each fleet from here on. The terminology page defines only the load, the rate is in Appendix E. "RQ2 is tested at one load only." The Problem Formulation no longer names the load (the clause is cut). The Discussion and the Conclusion open with "Under Token Passing, the only controller that keeps up on every seed, demand storage makes orders 14 to 20 % faster", and say Token Passing needs no training, so on the new warehouses it is the reference that shows storage has something to win.

**Why.** "Main" suggested the biggest or most important load. The rate is an appendix matter, and the result belongs to the controller that keeps up.

**Model change.** None, wording only.

### [A168] Problem Formulation opens and closes with a pointer, the first picture is the corner of the examples, a list of acronyms is added (author approved 2026-11-30, review_problem_formulation_v3_2026-11-30.pdf and temp_problem_formulation_changes_2026-11-30.pdf)

**Where.** `3.ProblemFormulation.tex`, `5.Experiments.tex` (setup, "keeps up" clause), `Frontmatter/listofacronyms.tex` (new), `main.tex` (front matter order), `thesis/Images/instance_corner.png` (new, script `thesis-progress/scripts/images/instance_corner.py`). Tagged `% [A168]`.

**What.** The chapter opens with what it covers and closes with a pointer to the Method. The sentence "a pair only counts if its fleet keeps up" is cut from the opening. The first figure is the plain corner of the warehouse that every example uses, after the paragraph that names the roles, and the full warehouse picture (`instance_simple.png`) is no longer used, Appendix D shows complete warehouses. The two-clocks paragraph in the loop section is one sentence. "The thesis's own" is reworded. The Experiments define "keeps up" in one clause and point back. The front matter reads contents, acronyms, terminology, figures, tables.

**Kept after a critical pass.** The well-formed sentence, "the three views fit inside each other", the table of the storage rules and the place of "How the two layers close the loop", because the reader would lose something without them.

**Why.** The first picture showed five symbol kinds before the text named them, and was not the warehouse the examples use.

**Model change.** None.

### [A169] Problem Formulation: twelve checks, the decision problem restated, keep-up counts move to the Experiments (author approved 2026-11-30, problem_formulation_checks.pdf)

**Where.** `3.ProblemFormulation.tex`, `5.Experiments.tex` (The load and the keep-up check, The gain test, Scoring a condition), `4.Implementation.tex` (where arriving stock goes), `Appendices/A.Notation.tex`. Tagged `% [A169]`.

**What.**
- The opening says what is decided and what it costs, not that the thesis compares pairs. $\Pi$ is the three controllers, Token Passing is not in it. The decision problem no longer has the keep-up check among its conditions, a run that does not keep up is reported by its served share.
- The keep-up counts, the served share, the threshold and `eq:throughput` move unchanged to the Experiments. The Problem Formulation keeps the idea and the backlog. "The thesis does not search for the best pair" moves to The gain test.
- The warm-up $T_{\mathrm{warm}}$ and the measured window are defined once, and $\mathcal{Z}^{\mathrm{done}}_T$ is the orders released in the window (code: `evaluator.py`, [A66]).
- $P_{\mathrm{ord},t}$ depends on $t$ in which SKUs are popular, and the average number of orders per step is the load.
- A decentralised agent's action is judged by the credit group, stated once with the aim of the team reward (matches `eq:credit`).
- The field of view carries who stands where (the Method's vertex feature).
- Traffic reaches stock under every rule (slow put-aways, full shelves), only the path through the rule's choice of shelf is the one congestion-aware storage adds.
- A pick counts as waiting from the step it is created, so the backlog never counts it twice. The task stages are those of the tasks that exist at $t$.
- Chosen and forced waits both count as blocked time, with the reason, and the mean blocked time is reported split into the two (code: PR #219).
- The Method says what a shelf's standing still measures, the whole trip of the pick.
- The arrival rule is "a periodic-review rule that orders whole batches of $Q$", the label (R,nQ) is gone until Axsäter is checked.

**Checked, no change.** M6: arrivals depend only on the orders, and a lost pallet changes no later arrival (`refill_amounts`).

**Why.** The review of the Problem Formulation (problem_formulation.md) found twelve points, checked against the chapters and the code in problem_formulation_checks.pdf.

**Model change.** The measured window in `eq:meanservice` is stated (the code already did it). Nothing else changes the model.

### [A170] Problem Formulation is rebuilt in five parts, and the formal definitions of Appendix C come back (author approved 2026-12-01, review_pf_environment_storage.pdf version 4)

**Where.** `3.ProblemFormulation.tex`, `C.ModelDetails.tex`, `03terms.tex`, and one-line reference fixes in `4.Implementation.tex`, `5.Experiments.tex`, appendices D, F, G and L. Figure `arrival_storage.png` and `shelf_loop.png` redrawn (`shelf_loop.py`). Tagged `% [A170]`.

**New order.** The environment and Agents and collisions, Items and orders (new, `sec:pf:orders`), Stock on the shelves (`sec:pf:stock`, was Where the items are), Tasks (`sec:pf:tasks`, the second half of Orders and tasks) and A task's life, Who decides (the storage rule first, `sec:pf:storagerule`, then the controller). The old label `sec:pf:storage` is gone. The reason is that the old sections needed each other, and the storage rule was told in three places.

**Moved.** The order stream and the SKU and unit definitions to Items and orders. The three rules, what they read, the storage update, the congestion-aware pickup ranking and the table of rules to The storage rule. "Stock stays until picked" stays with the stock.

**Partly reverses [A161].** These return from Appendix C, unchanged in their equations: `eq:storageupdate`, `eq:pickuprule` with its numbers, `eq:partition`, `eq:sectionpolicy`, `eq:posg` with `tab:posg`, the transition probability and `eq:obsfunction`. `eq:waiting`, `eq:runtime` and the keep-up examples stay in Appendix C.

**Wording.** Lattice for grid, $n=|V|$, $u_i(t)\in\mathcal{U}(\ell_i(t))$ defined in a sentence, reasons added for the edge cost, well-formed, the storage period, room taken, the reorder rule, the last period, standing still and the lost pallet, "popular" replaced by "most ordered", every bare "line" is "order line", terminology page extended. Two forward references remain, both to The storage rule.

**Equations in symbols (added 2026-12-01).** The three equations that held words are rewritten with symbols. The order estimate `eq:estimates` sums $\nu^{\mathrm{line}}_s(k)$ over the last period. The arrivals `eq:arrivals` follow from the new count `eq:counted`, $\chi_t(k)$. The storage update `eq:storageupdate` returns $\varphi_t(k,v)$ and its first two conditions are `eq:updateroom` and `eq:updatearrived`, with $x^{\mathrm{in}}_t$ for stock on its way. New rows in the Notation table. The observation space is $\Omega_i$. $P_{\mathrm{ord},t}$ is dropped.

**Model change.** None, text only.

### [A171] Tasks section rewritten for readability (author approved 2026-12-02, review_tasks_v3.pdf)

**Where.** `3.ProblemFormulation.tex`, the Tasks section, the paragraph on stock on its way in Stock on the shelves, one symbol change in The storage rule, and the item "Goods to person only" in the limits. Tagged `% [A171]`.

**Changed.** The warehouse is defined once (the part of the model that holds orders and stock and applies the fixed rules) and creates every task. "Goods" and "units" are stated together once. The task table says a pallet, units of one SKU and all units of one order. The pickup rule is told in words first and its equation uses $w_i$ and $v_i$ in place of $q^{(i)}$ and $v_{(i)}$, with the label `eq:pickuprule` kept. The sentence that a storage rule may rank the shelves differently is gone from the pickup rule, and The storage rule says it where it gives the congestion-aware ranking. The put-away paragraph and the backlog sentence in Running out are cut. Running out says the warehouse keeps the waiting order line, retries every step, and serves the oldest first (what `multi_agent_env.py` does). Stock on its way is defined. The multi-stop limit is in the limits.

**Model change.** None, text only.

### [A172] A task's life rewritten for readability (author approved 2026-12-02, review_life_v2.pdf)

**Where.** `3.ProblemFormulation.tex`, the section A task's life and the subsection The current target. Figure `lifecycle.png` redrawn (`lifecycle.py`). Tagged `% [A172]`.

**Changed.** The opening sentence with the times 5, 9 and 14 is cut, because the figure shows them. The three times are told in words, then named once before the stage equation, which keeps its $j$ and $t$. The pickup time points to the task definition and stays, since the target and the reward use it. The long names of the time stamps stay. The figure names the stages in words only (the sets are in `eq:lifecycle`), takes yellow for waiting, green for active (one bar from assignment to delivery) and grey for done, and "done" has its own bar. The paragraph on a free agent in the way moves to The current target, where it sets the idle agent's target. It defines an endpoint and a free one (no agent on it or sent to it, no unfinished task needs it, as `multi_agent_env.py` does with `idle_parking`) and says Token Passing parks by its own rule.

**Model change.** None, text only.

### [A173] Who decides, the storage rule, rewritten for readability (author approved 2026-12-02, review_decides_v3.pdf, with critical fixes)

**Where.** `3.ProblemFormulation.tex` (Who decides, The storage rule), both Notation tables, the limits of the model. Figure `arrival_storage.png` redrawn (`shelf_loop.py`, panel (c) gets the pick route to B). Tagged `% [A173]`.

**Changed.** The controller is introduced before the table of decisions. The table has capitals, a line between the rows and a two-sentence "decides" cell. The reason for having a rule that reacts is stated (the most ordered SKUs shift with the season, fast sellers belong where a trip is short). A storage rule is the pair $F=(F^{\mathrm{place}},F^{\mathrm{rank}})$, defined at its first mention, and $F^{\mathrm{place}}$ is the map of `eq:storageupdate`. The order count is $\lambda_s(k)$ (was $\nu^{\mathrm{line}}_s(k)$, too close to the vertex $v$), with a note in the Notation row that it is the count behind the load $\lambda_{\mathrm{task}}$. Who reads what comes first in "What a storage rule reads". $\hat\omega$ says which trips count (assignment to delivery, a workstation queue included). The storage update names its five inputs and says what the arrow and $\varphi_t$ are. There are two conditions, not three, because the third followed from the others. The equations and their labels are unchanged. The claim "shows only what reading congestion adds" is replaced by the fact that placement and ranking change together, and the limits say so. The rules table has three short columns. Demand storage's queueing in the same aisles is worded as the thought behind the next rule, not as a fact, because the Discussion finds no sign that adaptation crowds the aisles.

**Model change.** None, text only. $F$ in `eq:storageupdate` is written $F^{\mathrm{place}}$.

### [A174] The Discussion of the congestion-aware rule (author approved 2026-12-02, review_discussion_cng_v2.pdf)

**Where.** `5.Experiments.tex`, the Discussion. The two paragraphs "The price of avoiding congestion" and "What the congestion measure misses" become five, tagged `% [A174]`.

**Changed.** The group starts from the intuition behind the rule (demand storage crowds a few aisles) and says that the test did not show that crowding for Token Passing. The rise of the learned controllers is open, and three numbered reasons say why it is not proof (own training run, placement and ranking change together, a signal that holds chosen waits and overridden moves). The measure paragraph adds how a trip is charged to the shelf (the whole trip, a workstation queue included) and that the reading may be out of date. A new paragraph names four better tests, none run, and a last paragraph, "Why the rule matters", says that it closes the loop the main question asks about and that its policies carry the scale test. Every number is from the Results already in the thesis.

**Model change.** None, text only. No new run.

### [A175] Items and orders, Stock on the shelves and the new Replenishment (author approved 2026-12-02, review_stock.pdf)

**Where.** `3.ProblemFormulation.tex`, the Terminology page, and the word "room" in the Method, the Experiments and Appendices A, B, E, G, K and the Background. New label `sec:pf:replenish`. Tagged `% [A175]`.

**Changed.** An order is a multiset of order lines with $k_i$ the SKU and $q_i$ the number of units. The reason for categories is said where they are introduced, and the storage rule's paragraph keeps one sentence. An agent must move to a shelf, so stock decides how far agents travel. "Capacity" replaces "room" for the space of a shelf, and the size of a unit $b_k$ replaces "the room one unit takes". Where "room" meant slack (Appendix E lines 106 and 109, Experiments line 107, Appendix G lines 127 and 347) it stays. Stock on the shelves splits in two, and everything from "How stock changes" on is the new section Replenishment. A pallet takes $Q\,b_k$ of capacity. Counting a pallet only on arrival is named as the alternative to counting it on its way. The reorder gets its reason, and a fixed amount per period is named with its fault. $\chi_t(k)$ is the value of a counter of the units ordered since the last pallet. "The same stock arrives" is "the same pallets arrive", because a lost pallet makes the placed stock differ between rules. The two references to `sec:pf:stock` for the storage period and the put-away point to `sec:pf:replenish`.

**Later the same day.** "Item" is gone where it meant a unit or stock: a unit is one piece of a SKU, workstations gather the units of an order, the state says where every unit is stored, and the travel sentence in the scoring says stock. The Terminology page says piece and product. A pick takes units from one shelf because a task has one pickup place and the warehouse decides what to take and from where. **Not done.** The update equation for $\chi$ (the words and the example give it).

**Model change.** None, text only.

### [A176] Controller as routing only, notation, and what the Problem Formulation holds (author approved 2026-12-02, review_controller_storage_notation.pdf)

**Where.** `3.ProblemFormulation.tex`, `4.Implementation.tex`, `5.Experiments.tex`, Appendix A (notation), Appendix I (three references), the Terminology page. New figure `zones_split.png`. Tagged `% [A176]`.

**Changed.** The Problem Formulation holds definitions only. A controller is its routing rule, so assignment is a fixed part of the warehouse step, and `\Pi`, `\mathcal{F}` and the pair `(\pi^{assign}, \pi^{route})` are gone. The storage rule is `F = (F_place, F_rank)`, and the three rules are named in words (no `F_fix`, `F_dem`, `F_cng`). The joint action and its example are defined in Agents and collisions. "Product" is the units of all order lines of one order, collected, and a shipment carries it. The three views of the controllers are said in words, with no `s^{(q)}` or `o_i` in the Problem Formulation.

**Moved (wording unchanged except cuts).** To the Method: the three policy equations and the priority order (new section Choosing the joint action), the field of view, current target, crowding feature and messages (new section What an agent reads), the learning problem with `\Omega_i` and `O_i` as two rows, and How the two layers close the loop. To the Experiments setup: the keep-up definition and the extra measures (where the time goes, orders finished, crowding, put-away time, `\kappa_T`, the table of measures). What a run costs keeps the measured window, the order service time and the decision problem, which ranges over the three rules and the three controllers. `\kappa(t)` is the time the decision of the step takes, tasks and moves together.

**Trimmed.** Repeats in the Method between the moved text and the existing text, listed in the review PDF part D.

**Later the same day.** The labels of the two sections that moved to the Method are renamed `sec:method:game` and `sec:method:coupling`. "Product" now only means the order's product, so the SKU is "one kind of item" in the Terminology page and in Items and orders. **Later the same day, second pass.** Choosing the joint action and Choosing together are one section, Choosing the joint action (label `sec:method:controllers`), with the policy definitions first under each controller and the network details after them. The Method opening lists the sections in their new order. The caption of the observation figure says its target is defined below. The priority order reference in Who takes which task points to the merged section. The keep-up paragraph moved to the Experiments no longer says twice that a run that does not keep up is reported by its served share. Terms: the measured quantity is the order service time, so "score" and "scored" are used only for the shelf score and the move scores, and the run is "measured" (section How a run is measured, paragraph Measuring a condition, the table of measures). "Objective" is left to the training objective and the storage objective. The reward section says the reward is a training signal and not the result of the thesis, and that its terms need not add up to the service time.

**Not done.** "How an agent chooses its move" stays in the Method, the author thinks it is Implementation.

**Model change.** None, text and notation only. No new run.

### [A177] Blocked indicator defined in the Problem Formulation, validation fixes (2026-12-02, validation_2026-12-02.md)

**Where.** `3.ProblemFormulation.tex` (A task's life, new `eq:blocked`, warm-up sentence), `4.Implementation.tex` (opening, shelf reading, reward, one pointer), `5.Experiments.tex` (service-time split), Appendix A row for `\omega_j`, Appendices C, D and H pointers. Tagged `% [A177]`.

**Why.** The Method used the blocked indicator `\omega_j(t)` for the storage rule's shelf reading and for the idle penalty, but it was only defined in the Experiments, later in the thesis. It now sits in the Problem Formulation, in the task's life, as a plain definition of when a serving agent stands still. The service-time split stays in the Experiments and uses it.

**Also.** The sentence "Tasks released in the same timestep go in order of task index" had been cut by a comment written mid-line (since 2026-11-12). The Method opening now says that the three controllers are learned and Token Passing is the reference. "Not scored" for the warm-up is "not measured". Appendix pointers to `sec:pf:measures` for measures that moved now point to `sec:exp:setup`.

**Not done.** Splitting or reordering the Experiments setup, left to the author (suggestion V5 in the validation file).

**Model change.** None. A definition moved earlier. No new run.

### [A178] No "the thesis's own" label (author decision 2026-12-02)

**Where.** `4.Implementation.tex` (blocking cost, scaled distance label, messages, reward table, override and crowding terms), `5.Experiments.tex` (service-time split), Appendix C and Appendix F. Tagged by this entry only, wording changes in place.

**Why.** The author asked to drop the label and use normal terms. It now says "new", "added here", "set here" or "a choice made here", with the reason where it was already given. The workspace style note that said to write "the thesis's own" is superseded.

**Model change.** None, wording only.

### [A179] Repetition cuts (author answers 2026-12-03, review_repetition.pdf v3)

**Where.** `2.Introduction.tex`, `3.Background.tex`, `3.ProblemFormulation.tex`, `4.Implementation.tex`, `5.Experiments.tex`, `6.Conclusion.tex`, Appendices D, E, F, G, H, I, K and L. Tagged `% [A179]`. Items A1 to A3, B1 to B3, C1 to C4, D1 to D5, E1 to E5, F1 to F7, G1 to G13, H1 to H17 (H4 in the Discussion), I1 to I16, J1 to J17, K1 to K11, L1 to L13 of the review.

**What.** Where a thing is said twice, it stays in its home and the copy is cut. The well-formed definition goes from the Problem Formulation (pointer to Appendix D stays). Equal training budget is cut from the Method and kept in the Experiments. Every saved checkpoint plays the validation seeds, one every third iteration (wrong sentence cut). Conclusion numbers cut. Appendices keep one pointer sentence where a paragraph went.

**Not applied.** I5 (RQ3 restructure with a separate Token Passing paragraph) was reverted at the author's request, RQ3 reads as before in the Results and the Conclusion. The Token Passing numbers in it therefore stay, which the author may still want to settle against "RQ3 is about the learned controllers".

**Small fixes found on the way.** `6.Conclusion.tex` opening, a `%` hid "How the gain differs between the learned controllers". `K.Checks.tex` What is logged, a `%` hid the word "A". "In Pham et al." added before the reward sentence, so "Every agent" keeps its subject. "The training, validation and test seeds" replaces "The three sets". Backup of the files before the cuts: scratchpad `bak_pre_A179`.

**A179, later the same day.** `3.ProblemFormulation.tex`: the three storage rules and the three controllers are now the same labelled list (`description`). The state $s_t$ is no longer defined in The controller, it is defined at the start of Choosing the joint action in `4.Implementation.tex`. $\pi$ stays in the Problem Formulation because the decision problem uses it. How a breach of the two collision rules is handled is no longer told in Agents and collisions, a pointer to When moves still clash stays. "Token Passing" is no longer named in the environment section, it says "some methods for MAPD".

**A179, split of How a run is measured.** `3.ProblemFormulation.tex`: the section is now "What a run is judged on" (label `sec:pf:measures` kept). It keeps the window, the cost, the order service time equations and the decision problem. The sentence "The measure follows lifelong MAPD", the reason for using orders and the link to Ma et al. (with the Appendix `app:repro:ma` pointer) moved unchanged to `5.Experiments.tex`, new paragraph "The result" in the setup. The reason for the warm-up is no longer in the Problem Formulation, Warm-up and pairs gives it.

**A179, What a run is judged on and Limits of the model.** `3.ProblemFormulation.tex`: the section order is now judged on the whole warehouse, service time in words, the two equations with the measured window sentence just before the mean, then the decision problem. The shelf score and reward sentence and the conflict resolution sentence are cut. The symbol is $\zeta^{\mathrm{order}}_z$ everywhere (also `A.Notation.tex`, `2.Notation.tex`). Limits of the model: the opening meta sentence, the closing "in particular" sentence and the pointer to the Method are cut, the items Placement and ranking change together and Crowding read at the shelf are cut (the Discussion says both), and Homogeneous agents, No handling, Goods to person only, Stored stock never moves and Permanent assignment are shortened.

**A179, last reorder of What a run is judged on.** `3.ProblemFormulation.tex`: the section now opens with the decision problem in words (the rule and the controller that give the shortest order service time, with the three conditions), then Service time, then the closing "Formally, the problem is to find" equation. The paragraph heading "The decision problem" is gone. Limits of the model: Homogeneous agents again says "carry one task at a time", because the Introduction names it and points to the list as complete.

**A179, Method alignment.** `4.Implementation.tex`: When moves still clash now opens with how a breach of the two rules is handled (moved from Agents and collisions). Choosing the joint action now says the decentralised controller was built above. The Token Passing section says it is one of the methods that promise to finish every task on well-formed warehouses (the Problem Formulation no longer names Token Passing). Headings renamed: What a decentralised agent reads, How a decentralised agent chooses its move, The centralised and section-based controllers (labels unchanged). The loop section no longer uses the symbol for standing still before it is defined, and a paragraph break was added before "The demand rules are not told a SKU's category".

**A179, rest of the Method.** `4.Implementation.tex`: the Decentralised paragraph with `eq:decentralisedpolicy` moved from the end of The centralised and section-based controllers to the end of How a decentralised agent chooses its move (now "The decentralised policy"). The definition of the state $s_t$ also holds the priority order of the agents, and the pointer in When moves still clash goes to `sec:method:controllers`. "so their values" in the crowding paragraph became "so the crowding of those agents".

**A179, new Implementation section "The network".** `4.Implementation.tex`, label `sec:impl:network`, first section of the Implementation chapter. It gives the layers as built (nine numbers per vertex, two rounds of $\phi_r$ and $\psi_r$ of width 32, the readout, three heads of width 32, RLlib) and a table of the width of $z_i$ and the weights per controller (10 499, 14 595, 13 571, counted from `models/gnn_encoder.py` and `models/base_model.py` with $L=2$ and width 32). New figure `architecture_network.pdf`, source `thesis-progress/scripts/images/architecture_network.tex`, copied to `thesis/Images`. The old `architecture_detail.tex` said 8 features, the code has 9 ([A82]). The Method points to the section.

**A179, network figure redrawn.** `architecture_network.pdf` is now a plain row of layer boxes (Linear, ReLU, and so on) with no explanations in the picture, the text of The network carries them. Source `thesis-progress/scripts/images/architecture_network.tex`.

**A179, network figure as a block diagram.** `architecture_network.pdf` now shows tensor sizes on the arrows, Linear in blue, ReLU in green, the mean over neighbours in orange, the two rounds in one bracket marked ×2 and the join as a circle. A backup version drawn as layers of neurons is `thesis-progress/scripts/images/architecture_network_neurons.tex`, not used in the thesis.

**A179, two paragraphs added to The network.** `4.Implementation.tex`: "Padding and batching" (cap, mask, one pass for receivers and senders, no message dropped, checked in `models/local_subgraph_encoding.py` and the run configs) and "The outputs" (d_max + 1 scores, wait first, masks).

### [A180] Reviewer follow-ups, controllers heading and storage paragraph (author decision 2026-12-03)

**Where.** `3.ProblemFormulation.tex` (subsection "The controllers", storage rule), `4.Implementation.tex` (Where arriving stock goes, move score). Tagged `% [A180]`.

**Why.** "The controller" named one thing while the subsection covers three, so it is now "The controllers". The paragraph saying congestion-aware storage differs from demand storage in two ways at once is a reason for the design, so it moved unchanged from the Problem Formulation to the Method. In the move score, "message" now reads "message representation" at first use, so it is not taken for an observation feature.

**Model change.** None, wording and placement only.

### [A181] Problem Formulation pass on the review of the compiled PDF (author decision 2026-12-03, readability_review/problemformulation.md)

**Where.** `3.ProblemFormulation.tex`, with one pointer in `4.Implementation.tex` (The current target) and one in `5.Experiments.tex` (The starting stock). Not tagged line by line.

**What.** The review was worked from its last comment to its first, against the current source and not the PDF it was written on, so several items no longer applied.
- *Replenishment* now follows the pallet. Pallets and arrivals (Q, Delta, storage update, storage period are defined first, no mention of the storage rule), how many pallets arrive (the counter also shrinks by the units of a pallet that is lost, as `refill_amounts` does), from dock to shelf (all put-aways of an update are created at that update, as in `multi_agent_env.py`), stock on its way. The reorder paragraph no longer says the shelves only lose stock between updates, which was wrong.
- *Tasks.* The warehouse layer and the pickup and delivery layer are named at the start. The pickup rule is one paragraph, one equation and one worked example. The stock condition is shown to follow from the rule. The wrapped figure of the task route is an ordinary float. A pick from a waiting order line keeps its order's release time, so it waits from then (the review said from its creation, the code says release time).
- *A task's life.* One paragraph on the active period. The blocked indicator moved to the standing-still estimate, where it is used. $t_j^{\mathrm{pickup}}$ is defined in the Method, next to the current target, the only place that uses it.
- *Who decides.* Opens with the two decisions. The assignment rule is stated in the controllers subsection (oldest waiting task to the nearest free agent, the reason as in the Method). The rules table sits right after the three rule descriptions. The storage rule reads "Inputs of a storage rule" (the two estimates named first), then the storage update with its two conditions.
- *What a run is judged on.* The task service time is told apart from the order service time. The decision problem says "among the nine pairs".
- *Limits.* Stored stock never moves now holds its reason (moved from Replenishment). The capacity sentence moved to Homogeneous agents. The edge cost is 1, so turning and speeding up are not counted in it (the old entry said they were). The randomness list now includes where the starting stock sits.
- *Elsewhere.* "Every run starts with the same stock" moved to The starting stock in the Experiments. The figure of the zones is removed, the text says what a zone is. Words fixed: "free agent" before its definition, "zone" in the decisions table, "conflict resolution" in the decentralised description, "arrival" for the dock only, the broken "Every generated warehouse is (Appendix D)".

**Not applied, with the reason.** Eq. 4.16 unit error (the current equation is already in pallets). The rename of $t^{\mathrm{finish}}$ and of $\mathcal Q_t,\mathcal B_t,\mathcal C_t$ (used in the Method, Experiments, Appendix K and the notation table, and $\mathcal A$ is taken). Zone and section stay as decided. The review's claim that the pick waits from its creation. The $(R,nQ)$ name for the reorder rule (not checked against the source). "Overflow is backwards" (it was not).

**Open.** The figure conventions paragraph (#10). Whether Figure 4.1 is the corner of every example (its caption no longer says so). The PDF was read at low resolution only.

**Model change.** None. The two edits that follow the code (pick release time, edge cost 1) bring the text to the code, as decided on 2026-11-18.

**A181, found reading the pages at full size.** `3.ProblemFormulation.tex`, Items and orders: the sentence "The orders of each timestep" sat after a `%` on the same line, so the compiled page read "of that order line. are drawn at random." The comment is now at the end of the line and the sentence prints. This was the stray fragment the review listed under other issues. Pages 9 to 22 were read and nothing else was wrong. Blank space at the foot of three pages comes from the `[H]` figures and was left.

### [A182] Method review, mistakes fixed and open points (author decision 2026-12-03, readability_review/method_review_2026-12-03.md)

**Where.** `4.Implementation.tex` (the Method chapter), `3.ProblemFormulation.tex` (controllers), `5.Experiments.tex` (one word). The clauses for comments 10 and 38 are tagged `% [A182]`.

**What.**
- *Comment 51.* Token Passing: "every generated warehouse is well-formed (Appendix D)". The word was missing, as it had been in the Problem Formulation.
- *Comment 52.* "one router" became "one planner" in the Method and "the router learns" became "the controller learns" in the Experiments (setup, training and evaluation).
- *Comment 45.* The learning problem says the moves of earlier agents and the messages are inputs of the policy and not part of the observation function. Before, it said they were not part of what an agent sees, which the centralised policy contradicts.
- *Comment 43.* When moves still clash: the warehouse is random through the orders, the dock of each shipment and put-away, and at the start where the stock sits. The learning problem sentence about $P$ is unchanged, because the start is not a transition.
- *Comment 15.* The assignment rule belongs to the Method (a choice with its reason, formula and example). The Problem Formulation says only that one fixed rule, the same for every controller, pairs tasks with agents. The sentence "oldest waiting task to the nearest free agent" and the out-of-scope reason are cut there.
- *Comment 38.* The Method says the trained runs use three zones and the number was not tuned (Appendix B). No reason for three was found, the code splits the aisles as evenly as it can into $p$ blocks (`environment/zones.py`), so the size of a zone follows the warehouse.
- *Comment 10.* One clause after the congestion-aware score: a pick ranks shelves by the distance to its workstation plus the same standing still, weight 1, which is $\beta=1$ as in every run (`congestion_weight: 1.0`, Appendix B and G).

**Open, for the author to revalidate.**
- Comment 10: whether the pick ranking should carry $\beta$ as a parameter, or stay at weight 1 and be said so. The code and every run use 1. The clause is a first version.
- Comment 28, DONE later the same day: the Method no longer says the scaled distance label "means the same in each" warehouse. It says it stays below 1 in the 16-agent warehouse, that a larger one can push it past 1, a range the learned controllers never met in training, with a pointer to Appendix K (`app:repro:large:cap`). The Discussion (Relation to earlier work) gets three sentences: the distance input reaches 4 on the large warehouse against under 0.8 in training, the agents wait on 28 to 46 percent of their turns, and capping that one input at its training maximum removed most of the waiting while the controllers stayed slower than Token Passing. The cap stays an evaluation setting, not part of the model (decision 2026-11-30).
- Comments 9, 46 and the rest of the review stay as written in the review file.

**Model change.** None, wording and placement only.

**A182, found reading the Method pages at full size.** The indicator in the reward (`eq:reward`, `4.Implementation.tex`) and the two in the vertex features (Appendix C) were typeset with `\mathbb{1}`, which prints as a broken turnstile glyph in this font. They are now `\mathbf{1}`. Pages 23 to 42 were read, the rest of the text prints as written. Left as it is: Table 5.2 lists $\gamma$ in the weight column (comment 46), half of page 28 is blank because Figure 5.4 moved to the next page.

**A182, comments 47, 46 and 49.** `4.Implementation.tex`: "The reason is that" became "This matters because" (the restart of the progress count). Table of the reward terms: the progress row now has weight 1 and value 0.99 (discount $\gamma$), since $\gamma$ is not a weight. The critic paragraph says it gives up the better value estimate of a critic over the whole warehouse. `5.Experiments.tex`, What could have been done differently: a third item, a critic over the whole warehouse, with the reason that the decentralised agent's missing sense of the delay it causes follows from its credit and not from its critic. Comments 48 and 37 of the review stay in the Method on a second look, they are arithmetic from the reward values and a design argument, not run results. Comment 44 (the learning problem scaffolding) is open.

**A182, comment 44.** `4.Implementation.tex`, The learning problem: the table of each element and where it was defined (`tab:posg`) is removed. The sentence on why a partially observable stochastic game stays, the tuple stays, and one sentence says the agents, states and actions are the ones defined so far. The reward table is now Table 5.1.

**A182, comment 9.** `4.Implementation.tex`, Where arriving stock goes: "The rules aim to keep $D+\beta K$ small" is now "The cost is $D+\beta K$", and "Neither rule searches for the smallest value" says the score is the part of $D+\beta K$ that one unit placed at a shelf adds, and that a rule places one pallet at a time at the lowest score, so it does not search for the smallest cost. `A.Notation.tex`: the $D, K$ row says the demand rules can be read as keeping them small. The label `eq:storageobjective` is unchanged, its printed name is "slotting costs".

**A182, comments 42, 41, 35, 34 and 33.** `4.Implementation.tex`: (42) When moves still clash, the sentences repeating the reward costs are cut and one sentence points to the reward and the credit. (41) A three-agent example sits before the formal list, rule 4 is merged into the paragraph on circles ("with their override flag set"), the list has three items. (35) The centralised paragraph says an agent late in the order only gets what the earlier agents left. `5.Experiments.tex`: new Discussion paragraph "Choosing one at a time" (not a joint optimum, late agents step aside, the order is drawn each episode). (34) The section opening says the other two controllers run the same network on a larger window, and "once per agent in priority order" is cut from the long paragraph. (33) The paragraph and equation `eq:decentralisedpolicy` moved unchanged to the start of How a decentralised agent chooses its move. Comment 32 (memory in the Discussion) not applied, a hypothesis the author did not want.

**A182, comments 30, 29, 27, 26, 24, 22, 21 and 20.** `4.Implementation.tex`: (30) the "Messages." paragraph no longer says again that what a message says is learned (5.4.4 says it) and is split in two, the second starts at "A message goes one round only". (29) one sentence on why the mean (same size for any number of senders, independent of their order). (27) "Every network reads only the crowding of its own agent, also under the centralised and section-based controllers" replaces the sentence about what could be worked out. (26) The fifth vertex feature is told in words (whether an earlier agent has chosen the vertex, always no for a decentralised agent), the sentence defining $\mathcal V_{\prec i}$ is cut, the symbol stays in Appendix C. (24) The caption of the network figure says "the value estimate, a second output". (22) The crowding feature is defined once. (21) The heading is "How full the neighbourhood is" and one sentence says it counts agents in view, not agents standing still. (20) The two "in the way" conditions of the idle target are a list. Not applied: 28 (three forms of the distance, each has its reason) and 23 (no move of 5.4.4).

**A182, comments 19, 18, 17, 16, 13, 12, 8, 7, 5, 3, 2, 1 and C1.** `4.Implementation.tex`: (C1) the Method opens with two sentences on what it covers, and closes with a pointer to the next chapter, the Appendix B sentence moved into the opening. (1) The opening paragraph keeps only what Figure 5.1 does not show (Token Passing selects its own tasks and follows its path, the learned controllers use the assignment rule, conflict resolution). (2) "The rule reads how long picks stand still, not how many agents are near". (3) The loop is closed only under congestion-aware storage, the case of RQ2. (5) The placement order is "order", "rank" is only the pick job. (7) Where arriving stock goes is four subsections: How a shelf is judged, The three rules, How standing still is read, Ties and the storage period. (8) The Method says "the category", $h(k)$ stays in Appendix C and the notation table. (12) The standing-still caveat keeps the detour point and the five-period point, the rest is in the Problem Formulation. (13) "The plain trip of the shelf, the two legs added with no weight". (16) The priority order is pointed to Section 5.6. (17) The Hungarian method named. (18) Figure 5.3 caption no longer says "defined below". (19) $\sigma(j)$ cut from the Method and from `A.Notation.tex`.

**A182, Figure 5.2 moved.** `4.Implementation.tex`: the figure `fig:loop` (the tea example a period later) moved from How the two layers close the loop to the subsection The three rules, after the congestion-aware score and the pick ranking clause, with one sentence introducing it ("shows what this does to the tea example one storage period later"). Section 5.1 now points to it ("Figure 5.2, in Section 5.2"). The figure was before the rule it shows was explained and repeated the tea example of Figure 4.6 away from its text.

### [A183] Method chapter, headlines and order (author decision 2026-12-03, after reading the pages at full size)

**Where.** `4.Implementation.tex`, the chapter "Method". Tagged `% [A183]`. Moved text keeps its wording.

**What.**
- Figure 5.8 (`fig:claimmask`) moved from the end of the section-based paragraph to after equation `eq:sectionpolicy`, so it lands in the section it belongs to and no longer sits between the lead-in of conflict resolution and its list.
- The section "How a decentralised agent chooses its move" is now "How a learned agent chooses its move" (label `sec:method:model` kept), because every learned controller uses the network. It has three subsections instead of run-in headings: What the network reads, How it passes information, How it scores a move. "this subsection" in its opening became "this section".
- The sections "The learning problem" and "What an agent is rewarded for" swapped places. The reward is now Section 5.8 and the learning problem 5.9, since the learning problem names the reward.
- In The three rules, Fixed storage now comes first, then the cost reading with $D$ and $K$, then Demand and Congestion-aware storage.
- "Token Passing" is now "Token Passing, the reference planner" (label kept).

**Model change.** None, headings and order only. Backup of the file before the change: scratchpad `4.Implementation.bak_pre_structure.tex`.

**A183, four small wording fixes from the second review.** `4.Implementation.tex`: the closed-loop claim says "through the rule's choice of shelf"; the demand rules "read" the category from the first order line, not "learn" it; "so scoring every joint action at once is out of reach for a fleet of any real size" replaces "no policy can learn them all"; the optimal matching could replace the assignment rule "without changing the rest of the method". Points of that review not applied: the symbols it names ($\alpha$, $\iota_i$) are not in the current text, Eq. 5.2 does hold the standing-still term, zone and section stay ([A115]).

### [A184] Restructure of the Problem Formulation, Method and appendices (author decision 2026-12-03, brief "Restructure a master's thesis ...", worked in a copy and moved into `thesis/` the same day)

**Where.** `3.ProblemFormulation.tex`, `4.Implementation.tex` (Method and Implementation), `5.Experiments.tex`, `6.Conclusion.tex`, `Frontmatter/03terms.tex`, the appendices and `styles/xref/`. Tagged `% [A184]`. Moved text keeps its wording unless said below. Backup of `thesis/` before the move: scratchpad `thesis_backup_2026-12-03.tgz`.

**What moved.**
- Conflict resolution moved from the Method (was "When moves still clash") to the Problem Formulation as 4.2.1, label `sec:conflict-resolution`. The determinism paragraph and the override-flag sentence went with it. One sentence defining the priority order was added there. The credit and backing-out text stayed in the Method as 5.7 "Reward and credit" (`sec:reward`).
- "How the layers interact" is new 4.8.3 (`sec:layer-interaction`), from the feedback text of the old Method 5.1. The Method opens with "Overview of the method" (label `sec:method:coupling` kept) and keeps the loop figure, now cited from the text.
- 4.9 is "Objective and evaluation measure" (labels `sec:pf:measures` kept, `sec:objective` added). The 4.10 closing sentence is replaced. 7.1 opens with a bridge sentence. Terminology table has Warehouse and Environment, and "learned storage policy" in the Conclusion is "storage rule".
- The shelf score left the Method. 5.2.1 is "Choosing a shelf for a pallet", two short paragraphs. The score `eq:shelfscore`, the tea example (Table E.1), the congestion-aware score `eq:storagegreedy` (label kept), $\beta$, the weight 1 of the pick ranking and the category note are in Appendix E.3. The cost block with $D$ and $K$ is gone, with the borrowed (classic slotting) and new (standing still) attribution kept in two sentences. 5.2.2 is "How each rule places and ranks" (`sec:method:rules`) and no longer repeats the rules of 4.8.1.
- "How standing still is read" and "Ties and the storage period" moved from the Method to the Implementation chapter as 6.3 "Storage rule details" (`sec:impl:storage`).
- Appendix D is "Warehouse design" (letter and label `app:instances` kept). It holds the old D, the old E (load and capacity, D.3), the old F (demand drift, D.4) with their headings one level lower, and the old Evaluation table of B (`tab:evalparams`, D.5). B keeps the method values. Letters shifted: G to E, H to F, I to G, J to H, K to I, L to J, files renamed, `styles/xref/K.tex` and `L.tex` removed.
- Appendix B is named at its first reference in the Method (Parameters and where each value comes from), together with Appendix D for the warehouse and evaluation values.

**Differences from the brief.**
- Already as wanted in the source, no edit: 4.5 had no scoring text, 4.9 had no seed, interval or plot text (moved to the Experiments in [A179]), $D$ and $K$ and the score formulas were already in the three rules.
- The sentence on Token Passing as a reference "for designing the warehouse from trial runs" is not in the source. The explanation of why a stronger classic planner exists is not in the Token Passing section either (it is in the Experiments setup and the Background).
- Test seeds, pairing and aggregation stay in the Experiments, not the Evaluation section of the Implementation.
- Brief text changed: the colon in the 5.2.1 opening is two sentences, "every controller" shares the other stages became "every learned controller" and then the sentence was cut (Token Passing selects its own tasks), the 5.2 opening keeps the SKU order as a second thing the rules differ in.
- The symbol for the pallet rate: $\hat\rho^{\mathrm{pal}}_t$ is now $\hat\rho^{\mathrm{pallet}}_t$ (the author asked for "pallet", $Q^{\mathrm{pallet}}$ was not used because $Q$ is the pallet size). The shelf score is written $\mathrm{score}(k,v)$, since $s$ is the state and the pickup place. `A.Notation.tex`: the $D, K$ row is removed, a score row added, $\beta$ reworded.

**Open.**
- Forward references in 4.2.1 removed 2026-12-03 (author agreed). "Defined under The controllers" is now two plain sentences, the pointers to Reward and credit and to the logging section are gone, and the reward equation pointer is now "the override term in the reward of a learned agent". Still to check: the sentence on the priority order, the state, and that the Background introduces the reward before 4.2.1. The blocked time equation sits in Appendix C and is kept.
- 5.7 "Reward and credit" comes before the reward terms (5.8) and the credit equation (5.10) and points forward to both.
- New sentences to check against the code: "so an agent pays for a move that was refused" (5.7), the override-flag log sentence (6.4). The "matters / main alternative" lines for the three rules, asked for in the brief, were cut again because they repeat 4.8.1.
- The sentence in Fixed storage that "Nearest" weighs the trip to the workstations about three times as much has no pointer to Appendix E.3 where the weights are defined.
- `Chapters/2.Notation.tex` (not in `main.tex`) still lists $D$ and $K$. `LATEX.md`, `LATEX-GUIDE.md` and the `thesis-progress` scripts still name the old appendix letters.
- The Method intro, the loop figure placement (`[t]`) and the three-level headings of D are to be read at full size.

**Model change.** None. Order, headings, where the text sits, one symbol renamed and the cost block $D$, $K$ dropped from the text (the rule itself, the score per pallet, is unchanged).

### [A185] Method storage section, headline and score back in the Method (author decision 2026-12-04)

**Where.** `4.Implementation.tex` section 5.2, `Appendices/E.StorageValues.tex` section E.3. Tagged `% [A185]`. Moved text keeps its wording.

**What changed.**
- "Where arriving stock goes" is now "Storage rules, placing and picking" (label `sec:method:storage` kept). The opening names the two jobs of a rule, placing stock and ranking the shelves a line picks from.
- The shelf score `eq:shelfscore`, its tea example `tab:shelfscore` and the congestion-aware score `eq:storagegreedy` moved back from Appendix E into the Method. This reverses the part of [A184] that took the score out. Reason: the score is design, and the Method should say how a rule ranks shelves. Appendix E keeps the values ($\beta$, $\Delta$, calibration) and a short pointer in E.3.
- The subsections "Choosing a shelf for a pallet" and "How each rule places and ranks" are gone (labels `sec:shelf-score`, `sec:method:rules` were not used). The section has two run-in headings, "The shelf score" and "What each rule does".
- One new sentence in congestion-aware storage says what standing still means (the blocked indicator of `sec:pf:storagerule`).

**Open.** The Method order of the other sections is restructured next, flow first (see the session notes of 2026-12-04). The Problem Formulation is left as it is.

**Model change.** None.

### [A186] Method, how an agent chooses its move, observation and network sections regrouped (author decision 2026-12-04)

**Where.** `4.Implementation.tex`, the Method, sections 5.3 to 5.3.5 (old "What a decentralised agent reads" and "How a learned agent chooses its move"). Tagged `% [A186]`. Moved text keeps its wording.

**What changed.**
- One group, "How an agent chooses its move" (label `sec:method:model` kept), holds five subsections. The opening says the learned controllers share one network and differ in how much of the warehouse it reads and in whether agents choose together.
- New 5.3.1 "What the learned controllers share" tells the three windows in words, and carries Figure `fig:architecture` and the pointer to the source. Title chosen by the author over "One network, three windows".
- 5.3.2 "What a decentralised agent sees" (label `sec:method:reads` kept) keeps the field of view, the target and the crowding feature (now sub-subsections), "Who it hears" (the communication graph, was "Messages from nearby agents") and "The decentralised policy" (was a paragraph of the old network section).
- "What a message says is learned" moved to 5.3.4 after the readout. The borrowed-network paragraph moved to the end of 5.3.5 under the new run-in "What is borrowed".
- 5.3.3 to 5.3.5 are renamed "How the network reads what it sees", "...passes information", "...scores a move".
- The state $s_t$ stays in the centralised section, not moved.

**Centralised and section-based (same day).** "The centralised and section-based controllers" is now 5.4 "How agents choose together" (label `sec:method:controllers` kept), the last subsection of the group, titled by the author. What the two controllers share is told once, then the two windows.
- 5.4.1 "Choosing one agent after another" (the state $s_t$, why not a joint action, the priority order, the three-agent example, $u_{\prec i}(t)$, the network run per agent). Only wording change in moved text: "It does not pick the joint action in one go" is now "These controllers do not pick...", and "Formally, write" is split so the centralised policy sentence starts with "Formally, the centralised policy is".
- 5.4.2 "The claim mask". 5.4.3 "What a wider window adds" (the mean and `eq:pooledreadout`).
- 5.4.4 "The centralised controller" (`eq:centralisedpolicy`, the large-warehouse paragraph, split off the pooled-readout paragraph). 5.4.5 "The section-based controller" (zones, halo, border).
- New opening of 5.4 replaces "The decentralised controller was built above."

**Learning group (same day).** The four sections "Reward and credit", "What an agent is rewarded for", "The learning problem" and "How the controllers learn" are one group, 6 "How the controllers learn" (new label `sec:method:learning`). Order and headings only, the text keeps its wording.
- 6.1 "The learning problem" (`sec:method:game`). Its last paragraph, "the three controllers do not learn the same thing", moved to 6.3 Credit, with its pointer to 6.3 cut.
- 6.2 "What an agent is rewarded for" (`sec:method:rl`), five sub-subsections cut at paragraph breaks without reordering: the reward terms, progress through a task, standing still and being overridden, moving and what one step is worth, crowding.
- 6.3 "Credit and training" (`sec:method:training`), four sub-subsections: the training objective, credit, the value estimate, one policy per storage rule.
- 6.4 "What each controller gains from backing out" (`sec:reward`), the old "Reward and credit", now last. Only its second opening sentence changed ("This section explains how such an override enters the reward and how credit is shared" is now "The reward and the credit above decide what each controller gains from backing out").
- New opening of 6 in four sentences, written for it.

**Reference planner moved whole to the Implementation (same day, after a first split).** The Method section on Token Passing is gone, because the Background, the Experiments setup and Appendix D already say what it is, that it is the comparison, that it never locks and how its wait was measured. The text, in its original order, is one Implementation section, "The reference planner" (`sec:impl:reference`, after "The network"), with the Task Swaps reason, the token and task rules, the path planning with the lock sentence, and the workstation wait. The label `sec:method:reference` is renamed `sec:impl:reference` in the Experiments and Appendix D. The Background pointer, "says what that means for the comparison", now points to `sec:exp:setup`. The Method overview names Token Passing once and points to the Implementation. Tagged `% [A187]` in the text, logged here under A186 (tag to be unified).

**Implementation chapter regrouped (same day).** Order and headings only, the text keeps its wording. The chapter is now six sections.
- 6.1 "The simulator" (new opening, label `sec:impl:simulator`). Three subsections, "Parts and order of a step" (was Simulator, new label `sec:impl:steps`), "Correctness and reproducibility" (`sec:impl:validation`) and "What is logged" (`sec:impl:logging`).
- 6.2 "The warehouse generator" (`sec:impl:generator`), unchanged.
- 6.3 "The controllers as built" (new opening, label `sec:impl:controllers`). Four subsections in the order of the Method, "The storage rules" (was Storage rule details, `sec:impl:storage`, its two subsections are now sub-subsections), "The network", "The reference planner" and "Computational cost" (`sec:impl:cost`).
- 6.4 "Training", 6.5 "Evaluation", 6.6 "Code and data", unchanged.

**Second pass on the Implementation (same day, author approved).**
- "The network": the readout paragraph now gives the width of each part (32, 32, 32 and 1) so the widths of the size table follow. "The outputs" is cut to what the Method does not say (the wait comes first, both masks apply before the softmax, one action is drawn) and points to the Method for the slots. In "The heads" the clause on the action mask is cut.
- "Evaluation": the last paragraph on owed shipments is reworded, the replay of the order stream without agents serves all storage rules and controllers.
- The chapter intro no longer says the simulator "adds no modelling choices of its own" (author: not natural). It names the orders and warehouse sizes as the setup, and says how a warehouse is generated is given below.

**Validator pass on the two chapters (same day).** Style rules, term order, old titles and the build were clean. Two fixes, author approved. The warehouse figure `fig:impl:warehouse` is now referred to in "The warehouse generator". The subsections "How the network passes information" and "How the network scores a move" got labels `sec:method:passing` and `sec:method:scoring`, and Appendix C points to them for the message round and the action mask instead of the whole group. Three captions at 26 to 30 words were left (under the limit of 45).

**Storage section split into placing and picking (same day, author approved after an outside review of the old and new file).** 5.2 now has three subsections. "The shelf score" covers placing only, with one new bridge sentence before the symbols (the trip from a dock weighted by how often pallets arrive, the trip to a workstation weighted by how often the SKU is picked). "The three rules" keeps the rules, the figure and the comparability sentence. "Choosing a shelf for a pick" is new and holds the pick rule that was inside the score paragraph, now saying "under congestion-aware storage". Its new reason, a pick does not weigh the dock trip because the stock is already there, matches `environment/multi_agent_env.py` (holders sorted by distance to the delivery vertex plus standing still, no dock leg). The Method overview gets one sentence on Token Passing (closest waiting task, path around the paths in a shared token) with a pointer to `sec:impl:reference`. Not applied from the review: moving the tea table to an appendix, and moving Token Passing back to the Method.

**Read-through fixes, wording only (same day, author asked for them).** Seven breaks from the regrouping or old gaps: the centralised policy sentence now comes before its equation and says "the pooled mean"; the section-based opening no longer says "does the same inside each zone"; "plain trip" is explained at its first use; "the pickup rule" is "the choice of a shelf for a pick"; "the two clocks" names the slow storage clock and the fast clock of the moves; "keep taking the nearest shelf" now says picks are ranked by distance alone; "as for every rule" is "as in the shelf score" (A122: fixed overflow uses the same weighted legs). Eleven vague references named: the swap rule, the assignment rule, the override term, the Problem Formulation, which gain, the three sources, the second paper, usable slots, "set separately" (zones and categories, the author to check the meaning), "keeps that cost", and the two trips of the shelf score. The word "weights" in the demand paragraph ("the weights differ per SKU") and A122's "the ratio is about the same for every SKU" need the author's reading.

**Read-through fixes, hard passages and "here" labels (same day, author asked for them).** The "Messages." paragraph is rewritten in plainer words in four short paragraphs (a message is the sender's own vector, how it is passed, how it is trained, why one round), with the same reasons and citations and without "a choice made here". The halo sentence says what $L=2$ means (a vertex learns from at most two edges away). The simulator sentence on the reward says why it is worked out last (the progress term must know if the agent serves a new task at the next step). "What each controller gains from backing out" opens with the lock at a workstation and who backs out, taken from the conflict resolution text. The reward intro says what the order service time is. Cut as labels: "new here" (now "Classic slotting has no traffic, so it has no standing-still term"), "It is added here" twice. Left: the source column of the reward table says "set here" for the override and crowding weights, which is a source entry, the author to decide.

**Open.** Check the Method and Implementation pages at full size.

**Model change.** None.

### [A187] Experiments chapter, read-through fixes (author decision 2026-12-04)

**Where.** `5.Experiments.tex`. Wording only, no tag in the text. Five mistakes and ten vague references fixed. The quoted Method title is now "What a wider window adds". "Training episodes are shorter, 2000 steps" now says first stage. "Twelve policies" says the decentralised controller is trained with and without messages. The gain test no longer says RQ3 is a gain, it says RQ3 is read on the served share. "This subsection" is "This section also". Named: the three differences (window, order of choosing, credit), same floor space per agent, the first run's weights, overridden and chosen waits, finished over released, f_up at 0.9, a first step in the orders paragraph, "The longest stand-still of one agent", SePar with its citation, a pointer from Token Passing's workstation wait to the reference planner section.

**Structure and style (same day, author approved).** The three sections now have subsections. Text keeps its wording, paragraphs move and keep their run-in headings where a subsection holds several.
- Setup: "Factors and design", "The warehouses and the orders" (warehouses, orders, starting stock), "The load", "How the controllers are trained", "What is measured" (result, what else, where the time goes, orders finished, crowding, reported measures), "How a condition is judged" (keep-up check, gain test, mapping questions, measuring a condition, stalls, warm-up and pairs, run plan), "What was expected" (hypotheses). The paragraph "The load and the keep-up check" is split in two at "A fleet keeps up when...", the load part has one new clause, "as the keep-up check below counts it".
- Results: "The learned controllers at 16 agents" (training, keeping up, why the count does not follow the mean), then one subsection each for RQ1 storage adaptation, RQ1 the controller, RQ2, RQ3, RQ4 and Costs.
- Discussion: "What was expected and what was found" (expected, the load, why adaptation helps), "Why the learned controllers fall behind" (with orders are not seen and choosing one at a time), "What could have been done differently", "The congestion-aware rule" (five paragraphs), "Relation to earlier work", "Threats to validity".
- Style: "robot" is "agent" in the hypotheses, "drive" is "move to" in the warehouse table, "new here" is "this thesis" in the measures table, "our" and "we" in the earlier-work paragraph are the thesis in the third person.

**Numbers checked against the result files (same day).** The Results numbers were recomputed from the evaluation rows, the Token Passing test-seed rows, the lock replays and the step-time table. All match except three text fixes made: "under 2" blocked time for Token Passing is "about 2" (1.70 to 2.03 at 16 agents), the RQ3 lock sentence now says one seed locks at 16 agents (with messages, as the table shows), and the RQ2 blocked-time sentences say "At 16 agents". Two numbers did not reproduce and the text now has the recomputed values (author approved): the correlation between controllers on the same seeds is 0.52 to 0.94 (was 0.57 to 0.93), and the learned blocked time is 10 to 24 steps per pick (was 13 to 26, recomputed 9.9 to 24.2). `lost_units.md` is out of date (2.6 % for with messages, congestion-aware), the script and the thesis say 0.6 %.

**Open.** Check the Experiments pages at full size, especially that the measures now come before the gain test.

### [A188] Introduction and Conclusion, read-through fixes (author decision 2026-12-04)

**Where.** `2.Introduction.tex` (the transport layer sentence, the outline), `6.Conclusion.tex` (the opening sentence). Wording only, no model change.

**What.**
- Introduction: "The three controllers differ in how many robots one decision covers" is now "The transport layer is run by a controller, and the thesis compares three. They differ in how many robots one decision covers." The word controller was never linked to the transport layer.
- Introduction outline: the Implementation chapter "describes how the simulator and the controllers were built and run", and one sentence says the appendices, each a paper of its own, give the values the Method uses and the experiments that set them. Token Passing is not named in the Introduction on purpose, the author says the comparison is decided later.
- Conclusion: "Under Token Passing, the one controller that keeps up" is now "Token Passing is the planner the warehouses and loads were set for, so it keeps up, and under it demand storage makes orders 14 to 20 % faster." Token Passing keeps up by design, since the loads come from its load sweep, so only the learned controllers failing to keep up is a finding. The 14 to 20 % matches `tab:exp:rq1` (14.4 to 20.0).

**Left as it is, author decision.** "To our knowledge" in the Introduction (point 4 "fine"). The research questions: a learned controller failing to keep up is a result, RQ2 already says "or serve more of them".

**Background and Terminology (same day, author approved).**
- Background: "Each idea is defined once here" is now "explained once here" (the Introduction and the Method also gloss some terms). The Krnjaic sentence now says robots that share one learned policy "can run into each other and deadlock", as the paper says ("can lead to delays incurred due to frequent collisions or deadlocks"). Left: robots and agents mixed in the Background.
- Terminology table (`Frontmatter/03terms.tex`): one term per row, so the paired rows (capacity and size, pallet and refill, storage period and update, reserved and free stock, order and order line, pick and put-away, dock and workstation) are split. 19 words added: agent, fleet, fixed storage, home shelf, demand storage, congestion-aware storage, closing the loop, centralised, section-based and decentralised controller, field of view, window, crowding, blocked time, conflict resolution, override, policy, reward, credit. Lock, stall and warm-up were dropped by the author, they only matter in the Experiments. The table is now a longtable (it ran over one page), the term column is 4.6 cm and ragged. The "Storage rule", "Controller" and "Zone" meanings lost their lists of variants, which now have their own rows.

**Related Work read and fixed (same day, author approved).** Four changes. The grammar of "Some solves ... One learns ... The last studies" is "The first solves ... The second learns ... The last studies". In the Lau paragraph "each new item to fetch" is "each new pickup place". The Experiments setup says what a stronger classic planner means ("A stronger classic planner exists, so Token Passing is the reference the learned controllers are compared with, not the best a classic planner can do"), which the Background pointer had promised. The Experiments Hypotheses no longer say "the one earlier test, with 4 agents" for Pham et al., whose Table II (80 x 80, density 0.1) switches off the GNN at 4, 8, 16, 32 and 64 agents, success 79, 65, 50, 12, 5 against 85, 76, 57, 18, 9, so now "fell by 4 to 11 points". Checked against the papers in `thesis-progress/papers`: Pham et al. (all ablation numbers, trained with at most eight agents), Krnjaic et al. (manager assigns a target zone, identical policies give collisions and deadlocks), van Knippenberg (strongly connected graphs, start time and deadline), Silva et al. (General Variable Neighborhood Search). Not verified: Waubert de Puiseau 6.3 %, Weidinger, Merschformann, MAGAT, DHC, Li 2020, SePar, LNS-PBS, RHCR, Krnjaic "up to 24 workers", PRIMAL 1024 agents.

**Abstract written (same day, author approved).** The commented draft, version 3, is live text in `1.Abstract.tex`, one paragraph of about 270 words, with four changes: SKU where it said product (product is a defined term now), "Three learned controllers are compared with it" for "Three controllers are the goal", "over demand storage" after the rise of 0.06 to 0.27, and the messages result under congestion-aware storage ("but not under congestion-aware storage"). Every number was checked against the recomputed rows (14 to 20 %, 0.78, 0.76, 0.29, 0.06 to 0.27, 0.29 to 0.63, 0.96 to 0.99, 0.28 to 0.45). The abstract is plain text, no cites, no symbols.

**Open.** The Problem Formulation was not read in this round (the author said to skip it).

### [A190] Discussion as a chapter, Problem Formulation read-through fixes (author decision 2026-12-04)

**Where.** `5.Discussion.tex` (new), `5.Experiments.tex`, `main.tex`, `3.ProblemFormulation.tex`, `4.Implementation.tex`, `2.Introduction.tex`, `6.Conclusion.tex`, `Frontmatter/03terms.tex`, `Appendices/A.Notation.tex`. Tagged `% [A190]`.

**What.**
- The Discussion was a section of the Experiments chapter. It is the chapter "Discussion" (`5.Discussion.tex`, label `sec:exp:discussion` kept, included after the Experiments in `main.tex`), its subsections are sections 8.1 to 8.6, the text is unchanged. The Introduction outline names it and the Conclusion points to it for the threats to validity. The author wants it to cover the whole thesis, the new sections are proposed in chat and not written.
- Problem Formulation: the load is "the average number of order lines they bring per step" (it said new orders, the notation table, the Terminology and the Experiments say order lines). "Items" is gone: "Robots carry goods", "each ordered unit", "many kinds of goods", and Items and orders is now a section with the subsections SKUs and orders (`sec:pf:skus`, new), Stock on the shelves and Replenishment, with a two sentence opening. The Terminology SKU row and the notation rows say "kind of goods" and "SKUs, orders and storage". The forward pointer from Replenishment to The storage rule is cut. "We deliberately keep" is "The model is deliberately narrower", "how an agent drives" is "of how an agent moves".
- One name for the rule that picks the shelf of a pick: the pickup rule of the Problem Formulation. The Implementation says "the pickup rule" again and the Method says "The Problem Formulation calls this the pickup rule".

**Left, author to decide.** The conflict resolution subsection still mentions the reward, learned policies and the assignment rule that every controller shares, which the Method defines later. The subsection is long (about 75 lines) and a short numbered example of the three steps would help.

**New Discussion sections written (same day, author approved the skeleton).** 8.5 "What the model leaves out" (label `sec:disc:model`): one drop point per workstation, permanent assignment, stored stock never moves (points to the threats), SKUs ordered independently, handling, packing, docks and failed moves. 8.6 "Choices that shape the results" (`sec:disc:design`): the storage rules made by hand, the fixed assignment rule, the warehouses and the load set from Token Passing (so it keeps up by design), the zones fixed in advance, one policy per storage rule. Every claim is taken from the Problem Formulation limits, the Method, the Implementation and the Experiments, no new result. The sections 8.7 Relation to earlier work and 8.8 Threats to validity got labels `sec:disc:related` and `sec:disc:threats`. The Conclusion's Limitations paragraph keeps the training-luck sentence and points to the Discussion chapter, the 16-agent, one generator and one load sentences are cut because the threats to validity say them.

**Not done.** The short numbered example for the conflict resolution subsection, the prose example of the three agents in a row already walks through both cases, a numbered list would repeat it.

**Open.** Check the Discussion chapter at full size.

### [A191] The environment is the simulation, the warehouse is what it simulates (author decision 2026-12-07)

**Where.** `3.ProblemFormulation.tex` (section title), `Frontmatter/03terms.tex`, `4.Method_new.tex` (the rewrite of the Method opening, in progress, see `decisions/active/method_rewrite/`). Tagged `% [A191]`.
**What.**
- The Problem Formulation section "The environment" is now "The warehouse", label `sec:pf:env` kept. Its text describes the warehouse. The environment is the simulation that evolves it, as the section's own opening says.
- The environment has two slots, the storage rule (stage 6) and the controller (stage 3). Task assignment is the environment's own stage 2, and Token Passing replaces it. The code agrees, a controller swap touches only stage 3 and a storage-rule swap only stage 6 (`multi_agent_env.py`).
- Terminology: a row "Simulator", the program that implements the environment. Both words stay, one is the concept and the other the program.
- Token Passing is a reference planner, not a controller. One line in `5.Experiments.tex` said controller and now says planner.
**Left.** The docstring of `multi_agent_env.py` cites the cut label `sec:method:overview`. Fix it in a `slap-mapd-coupling` PR after the Method rewrite.

**[A191] addition (2026-12-07).** `2.Introduction.tex`, the paragraph on the controllers: one sentence, "The controllers learn their moves from experience." RQ3 and RQ4 already assume learned controllers and the Introduction never said so. The Method opening repeats it flatly, with no reference back.

**[A191] addition (2026-12-07, Method rewrite).** The paragraph that pointed to Appendices B and D and said how the values were set is out of the Method opening. The Method states how things are designed and the Experiments state the numbers. It is now two sentences at the start of the Experiments setup (`5.Experiments.tex`, after "Motivation and Setup"). The Token Passing origin of the load and storage values is already told in "The load" and "Training" there, so it was not added again. From here on the rewritten Method has no value and no appendix pointer for a value.

**[A191] addition (2026-12-07, Method rewrite).** `main.tex` now builds `4.Method_new.tex` (`\methodversion` is `new`), `4.Method_old.tex` is kept read-only. The informal game (one policy, a graph neural network, a probability for each legal move, training raises the reward) is told once in the Method opening. The first section only says how the controllers differ, the window and whether agents choose together or in turns. Terminology: Window now says the controller's policy reads, not network.

### [A192] The window is defined in the Problem Formulation (author decision 2026-12-07)

**Where.** `3.ProblemFormulation.tex` (controllers subsection), `4.Method_new.tex`. Tagged `% [A192]`.
**What.**
- One sentence in the controllers subsection: what one decision sees is the *window* of the controller. Figure `controllers-example` (the three windows on one small graph) moved there from the Method.
- The Method has no section on windows. The reader meets the controllers in the order of the Introduction and the Problem Formulation, storage rules, task assignment, network, controllers, reward and training. How the agents choose (one after another or at the same time) and the priority order go to the opening of the controllers section.
- "Window" now also names the measured window of the Problem Formulation. The author wants both words kept, the context keeps them apart.
**Left.** If `\methodversion` is set back to `old`, `fig:controllers-example` is defined twice.

### [A193] The two trips of a shelf are named by the kind of task (author decision 2026-12-07)

**Where.** `4.Method_new.tex` (shelf score), `Appendices/A.Notation.tex` (the score row and the trip row), `Appendices/C.ModelDetails.tex` (`eq:tripdistance`). Tagged `% [A193]`.
**What.**
- $d^{\mathrm{dock}}(v)$ is now $d^{\mathrm{put}}(v)$, the mean distance of the put-away trip, and $d^{\mathrm{work}}(k,v)$ is now $d^{\mathrm{pick}}(k,v)$, the mean distance of the pick trip. The superscript is the kind of task of the Problem Formulation. Upright lowercase superscript, as the other labels ($x^{\mathrm{in}}$, $t^{\mathrm{pickup}}$, $\zeta^{\mathrm{order}}$), the subscript stays for time and the graph ($\hat\rho_t$, $d_G$). No meaning changes. The code does not use the symbols.
- The shelf score section says why only demand and congestion-aware storage have a score, fixed storage reads no orders and so has no weights.
**Left.** $\hat\rho^{\mathrm{pallet}}_t$ keeps its name. The old Method (`4.Method_old.tex`, read-only) still uses the old symbols.

**[A193] addition (2026-12-07).** (1) $\hat\rho^{\mathrm{pallet}}_t$ is now $\hat\rho^{\mathrm{put}}_t$, the put-away rate, in `4.Method_new.tex` and `A.Notation.tex`, the same kind-of-task superscript as $d^{\mathrm{put}}$. (2) The congestion-aware score is written as the shelf score plus a standing-still term, $\mathrm{score}^{\mathrm{ca}} = \mathrm{score} + \beta\hat\rho_t\hat\omega_t$, the same value as before. (3) Text against the code: all three rules rank shelves by the shelf score, fixed storage only for the pallets that do not fit on the home shelf (`storage/arrival.py`, the leg-weighted score with each SKU's estimates). The old Method said "nearest, both legs" and the Problem Formulation says fixed storage "reads neither" estimate. They agree only in the sense of [A122], the weights are about the same for every SKU. **Left, author to decide:** whether the Problem Formulation sentence "Fixed storage reads neither" should change.

### [A194] The storage rules stated formally, the three kinds of task described (author decision 2026-12-07)

**Where.** `4.Method_new.tex` (Placement and ranking in the three rules), `Appendices/A.Notation.tex`, `3.ProblemFormulation.tex` (caption of the table of the three kinds of task). Tagged `% [A194]`.
**What.**
- The placement key $\mathrm{key}_{\mathrm{place}}(k,v)$ and the ranking key $\mathrm{key}_{\mathrm{rank}}(v,g)$ of each rule are written as equations (`eq:placekey`, `eq:rankkey`). They realise $F_{\mathrm{place}}$ and $F_{\mathrm{rank}}$ of the Problem Formulation. Fixed storage ranks the home shelf $v^{\mathrm{home}}_k$ first and then by the shelf score. $\kappa$ was taken (runtime), so the keys are written $\mathrm{key}$ like $\mathrm{score}$.
- The caption of the Problem Formulation table says what each kind of task does, a put-away brings stock in, a pick fills an order line, a shipment sends a finished order out.
**Done the same day, after the author said yes to all four.**
- The table "What each storage rule does" (`tab:rules`) is cut from the Problem Formulation, the description list says the same and the Method gives the keys.
- $\hat\rho_t$ is now $\hat\rho^{\mathrm{pick}}_t$ (the order estimate, order lines per step), so the shelf score reads rate times trip for each kind of task, $\hat\rho^{\mathrm{pick}}d^{\mathrm{pick}}+\hat\rho^{\mathrm{put}}d^{\mathrm{put}}$. Changed in `3.ProblemFormulation.tex`, `4.Method_new.tex`, `4.Implementation.tex` (one bare $\hat\rho$) and `A.Notation.tex`. The code docstrings keep `rho_hat_t`.
- The Problem Formulation no longer says fixed storage reads neither estimate. It reads the order estimate only to rank the shelves for pallets that do not fit on the home shelf, as the code does. The fixed storage description says such a pallet goes to the shelf with the shortest trip that has capacity (it said the nearest shelf).
- Figure `shelf_loop.png` redrawn (`scripts/images/shelf_loop.py`): the same notes beside A and C, the ranking key written out as moves plus steps stood still, 4 + 5 = 9 at A and 6 + 1 = 7 at C, no faded route, the routes lie on the aisles. The caption says what happens in each panel.

**[A194] addition (2026-12-07, later).** (1) The subsection is named "Placement and ranking in fixed, demand and congestion-aware storage". (2) The keys are written $\mathrm{key}^{\mathrm{place}}$ and $\mathrm{key}^{\mathrm{rank}}$, the label is a superscript like $d^{\mathrm{put}}$ and $\mathrm{score}^{\mathrm{ca}}$. (3) `shelf_loop.png` is one picture, the state one storage period later, with red agents $a_1$ to $a_4$ (the agent colour of `base.C`, a white rim shows it on the red tea), $a_4$ at the workstation, no routes. The text says how demand and congestion-aware storage move differently and says congestion-aware storage takes the waiting time into account. The figure guideline in `CLAUDE.md` says agents take the viewer's colour (orange to a pick), the Problem Formulation figures use red. The red agent is used here, for one colour of agent across the thesis. **Done after the author said yes.** The shelf score is the *shelf cost*, $\mathrm{cost}(k,v)$ and $\mathrm{cost}^{\mathrm{ca}}(k,v)$, because it is lower is better, "score" is the network's move score and $d_G$ is the travel cost already. Changed in `4.Method_new.tex`, `A.Notation.tex` and `E.StorageValues.tex` (the labels `eq:shelfscore`, `tab:shelfscore`, `app:shelfscore` keep their names). The two key equations are a table of how each rule ranks the shelves (`tab:rulerank`), the $\mathrm{key}$ symbols are gone. The figure `shelf_loop.png` has no numbers in it, the moves and the steps stood still are in the text, and the workstation is as big as a shelf.

**[A194] addition (2026-12-07, readability pass of the storage rules).** `4.Method_new.tex`: a goal sentence (fixed is the baseline, demand follows the orders for RQ1, congestion-aware also the traffic and closes the loop for RQ2), each trip paired with its rate, the example table of the shelf cost cut (it repeated the prose and its numbers did not match the figure, so `tab:shelfscore` is gone and `E.StorageValues.tex` no longer points to it), "ca" defined, the "per step" sentence cut, the congestion-aware paragraph opens with the waiting time. Text against the code: the weights of the cost are not about the same for every SKU, only their ratio is, and the ranking depends only on the ratio (it said the weights). The sentence "the weights differ per SKU, so each SKU has its own ranking" is cut for demand storage, it did not fit the ratio. "Placement and ranking change together" is moved to the Discussion (`sec:disc:design`), old wording kept. `eqnames.tex`: congestion-aware cost, the two trips. **Left, author to decide:** why placement has the free weight beta and a pick has weight 1, the text says a pick adds the steps stood still as they are.

**[A194] addition (2026-12-07, β and layout).** (1) The weight β is the switch of congestion-aware storage, β = 0 does not use the steps stood still (the rule is then demand storage) and β = 1 uses them in full. That the best value is not studied and others could tune it is in the Discussion ("The congestion weight is not tuned"), not in the Method. β = 1 "to keep it simple" and its place in the Experiments is still a receiving box. (2) `tab:rulerank` and the figure of the example are pinned with `[H]`. (3) The rule text is cut. Demand and congestion-aware storage share a paragraph, the tea example is its own "Example." paragraph after the rules.

### [A195] The three storage rules are named in the Problem Formulation and built in the Method (author decision 2026-12-07)

**Where.** `3.ProblemFormulation.tex` (the storage rule subsection), `4.Method_new.tex` (Storage rules). Tagged `% [A195]`.
**Why.** [A176] says the Problem Formulation holds definitions only. The longer description of each rule, the tea example with its figure and the ranking example are about how a rule works, so they are design. Both chapters described the rules, so the Method repeated the Problem Formulation.
**What.**
- Problem Formulation: the description list of the three rules is now three short sentences, one line each. The example paragraph and its figure `arrival_storage.png` (label `fig:storageexample`) moved to the Method, wording and caption unchanged. The paragraph "How a storage rule ranks the shelves" says only that the pickup rule lists the shelves nearest first and that a storage rule may list them in another order, which is $F_{\mathrm{rank}}$. What stays in the Problem Formulation: the two jobs, the inputs and the estimates, the storage update with its two conditions, the lost pallets, and the feedback between the layers.
- Method: the example paragraph holds both figures, new tea under the three rules and the same warehouse one storage period later. Two sentences of the old description list are kept there, fixed storage is the dedicated storage of the Background, and used alone demand storage can send many agents down the same few aisles, the crowding example of the Introduction.
**Not done.** The orders of the three rules in the Problem Formulation's pickup rule (`eq:pickuprule`) still say nearest first, which is the default. No review PDF was written, the author asked for the move directly.

### [A196] No F_place and F_rank, the order estimate is built in the Method (author decision 2026-12-07)

**Where.** `3.ProblemFormulation.tex` (the storage rule subsection), `4.Method_new.tex` (Storage rules), `Appendices/A.Notation.tex`. Tagged `% [A196]`.
**Why.** $F_{\mathrm{rank}}$ was never in an equation and $F_{\mathrm{place}}$ in one equation that reads the same without it. The tuple $F=(F_{\mathrm{place}},F_{\mathrm{rank}})$ promised a structure the thesis does not use, and the Method never used the symbols, so the two chapters did not connect. The Problem Formulation also gave the formula of the order estimate before any rule used it. This overrides the part of [A176] that kept the tuple.
**What.**
- Problem Formulation: "A storage rule, written $F$, has two jobs", place arriving stock and rank the shelves an order line takes from. The storage update says "the placement is $\varphi_t = F(x_t, x^{\mathrm{in}}_t, y_t, \hat\rho^{\mathrm{pick}}_t, \hat\omega_t)$". The order estimate stays in words. The formula `eq:estimates` and the tea example 30 in 100 steps moved to the Method, wording unchanged, the label went with it.
- Method: the section opens with what the rule does at a storage update (stage 6 of the timestep) and the placement $\varphi_t$. The procedure paragraph builds $\varphi_t$ one SKU at a time and meets `eq:updateroom` and `eq:updatearrived`, a pallet that fits nowhere is lost. The table columns are "placement of a pallet of SKU $k$" and "ranking for a pick for workstation $g$".
- Notation: the row $F_{\mathrm{place}}, F_{\mathrm{rank}}$ is the row $F$, a storage rule. The two "input to $F_{\mathrm{place}}$" now say the storage rule $F$.
**Not done.** The other parts of the Problem Formulation are not checked for early math. `Chapters/2.Notation.tex` (not in `main.tex`) still has the old row.

### [A197] Fixed storage alone and no subsection headings, the loop figure cut, β in the Experiments (author decision 2026-12-07)

**Where.** `4.Method_new.tex`, `5.Experiments.tex` (Factors), `4.Implementation.tex` (the parts of a step), `5.Discussion.tex`. Tagged `% [A197]`.
**What.**
- The Storage rules section has no subsections. The heading naming all three rules did not fit a text that treats fixed storage alone and demand and congestion-aware storage together.
- `shelf_loop.png` (`fig:loop`) is cut. `arrival_storage.png` shows the same warehouse, the same tea and the same numbers (4 and 6 edges, 5 and 1 steps stood still). The pick example stays as text under it. The script `shelf_loop.py` stays in `scripts/images`.
- Experiments, Factors: the weight β of congestion-aware storage is 1 "to keep it simple" and not tuned.
- Implementation: "stage 5 also writes the log", the log left the figure.
**Text against the code.** The code adds the steps stood still to a pick without the weight β (`multi_agent_env.py`, distance plus standing still). So β = 0 removes standing still from the placement only, a pick under congestion-aware storage still adds it. The Method and the Discussion now say so. **Left, author to decide:** whether the pick should use β too (a code change), and how "the most ordered SKUs" is known when the home shelves are set at the start.

**[A197] addition (2026-12-07).** The storage rules section has no headings. I added four and the author said no, the point was that one group of rules is combined in a paragraph and the other is not, which feels wrong. The four headings are removed. The paragraphs of the three rules are to be made parallel, waiting for the author's approval. The header row of the ranking table is bold, as in the table of the two decisions, and its caption is one sentence. The pick weight against β is logged for later in `active/method_rewrite/LATER_method.md`, no decision.

**[A197] addition (2026-12-07, later).** The columns of the ranking table are named by the kind of task, "put-away of SKU $k$" and "pick for workstation $g$", and the sentence before the table says "for a put-away of SKU $k$ and for a pick for workstation $g$". The bold lead-ins of the rule paragraphs are gone and the paragraphs stay as they are (the author said no more is needed).

**[A197] addition (2026-12-07, last).** The header row of the ranking table is "rule", "put-away", "pick". $k$ and $g$ are introduced in the sentence before the table.

**[A197] addition (2026-12-07, table).** The ranking table has a full rule between the rows. The fixed storage cell is "$v^{\mathrm{home}}_k$, then $\mathrm{cost}(k,v)$". The two identical pick cells of fixed and demand stay, a full rule cannot cross a merged cell.

### [A198] The ratio claim of [A122] is withdrawn, the two orders of the SKUs are told apart (author decision 2026-12-07)

**Where.** `4.Method_new.tex` (Storage rules, fixed storage). Tagged `% [A198]`.
**What.** [A122] said the weights of the shelf cost "are about the same for every SKU", so the overflow shelf of fixed storage does not depend on how often a SKU is ordered and fixed storage favours no SKU. The author says this is not true, a pallet comes in whole while picks happen all the time. The claim is gone. Fixed storage ranks the shelves for a pallet that does not fit on the home shelf by the shelf cost with the SKU's own rates, as the code does (`storage/arrival.py`, `putaway_fixed`) and as the Problem Formulation says (it reads the order estimate for the overflow).
The home shelves are set at the start. The SKUs are taken in their order at the start, most ordered first, and each gets the free shelf nearest the workstations of its category (`_section_homes`, `multi_agent_env.py`). Pallets that arrive later are placed with the SKUs in index order. The Method text had mixed the two orders.
**Not done.** The words "most ordered at the start" are not tied to the demand model of the Experiments (the order stream at t = 0).

**[A198] addition (2026-12-07, validation of the Problem Formulation against the Method).** Checked after the storage rules were written, five small fixes.
- One name for $\hat\rho^{\mathrm{pick}}$, "the order estimate", in both chapters (the Method said "pick rate" once). The Method no longer repeats the Problem Formulation's sentence on what it is, it gives the formula and the tea example. $\hat\rho^{\mathrm{put}}$ is "the put-away rate".
- The reason standing still is used ("a shelf where it is high is one whose picks lose time on the way, so stock that is ordered often is better placed elsewhere") moved to the Method, the congestion-aware paragraph, wording kept (the sentence now follows the sentence that names the standing-still estimate, so "it" still refers to it). The limit ("only a rough sign of how much agents get in each other's way at the shelf itself") moved to the Discussion, "What the congestion measure misses".
- The blocked indicator `eq:blocked` is back in A task's life (end of the section), the storage rule subsection points to it.
- "A pallet that fits on no shelf is lost" is only in the Problem Formulation.
- The pickup rule in Tasks says "Nearest first is the order unless the storage rule ranks the shelves otherwise".
**Not done.** The Terminology rows (order estimate, shelf cost, put-away trip, pick trip, placement), the final check.

### [A199] The storage rule's ranking job is said once in the Problem Formulation (author decision 2026-12-07)

**Where.** `3.ProblemFormulation.tex` (the storage rule subsection, the table of the two decisions). Tagged `% [A199]`.
**What.** The paragraph "How a storage rule ranks the shelves" is cut, it said what the two-jobs sentence, the table of the two decisions and the pickup rule in Tasks already say. The two-jobs sentence now ends "and the pickup rule follows this ranking". The table cell reads "A shelf for each pallet, and the order of the shelves an order line takes from" (it said "Under congestion-aware storage, also the order…", but all three rules rank picks, fixed and demand storage by distance).
**Not done.** The Terminology rows, the final check.

**[A199] addition (2026-12-07, final validation of the storage sections).** One word in the Problem Formulation inputs paragraph, fixed storage reads the order estimate "to choose the shelf for pallets that do not fit on the home shelf" (it said rank, rank is kept for the pick job). A comment I put mid-line had hidden "Demand storage reads it for every pallet, and congestion-aware", found while proofreading the PDF and fixed. Notation: a row for $\mathrm{cost}^{\mathrm{ca}}$. Stale TODO about "environment" removed from the Method opening. **Not done:** the Terminology rows (shelf cost, order estimate, standing-still estimate, placement, put-away trip, pick trip), waiting for the author's wording.

### [A200] Terminology rows for the storage terms (author approved 2026-12-07)

**Where.** `Frontmatter/03terms.tex`. Tagged `% [A200]`.
**What.** Six rows: order estimate, standing-still estimate, shelf cost (after Congestion-aware storage), placement (after Storage update), pick trip (after Pick), put-away trip (after Put-away). The wording follows the Problem Formulation and the Method. This was the last open item of the storage sections.

### [A201] Task assignment written in the Method, the Hungarian remark in the Discussion (author decision 2026-12-07)

**Where.** `4.Method_new.tex` (Task assignment), `5.Discussion.tex` ("The assignment rule is fixed"). Tagged `% [A201]`.
**What.** The Method gives the assignment rule the Problem Formulation leaves open: each waiting task, oldest first, goes to the nearest free agent (`eq:assignmentrule`), ties between tasks by task index and between agents by the priority order, the environment's stage 2, the same for every learned controller. "Released" is kept, it is the Problem Formulation word (the outline said "created"). New sentence, a consequence of the rule and not a result: picks and put-aways share one queue, so a long queue delays the put-aways and with them the arriving stock. Token Passing, the reference planner, picks its own tasks (one sentence, pointer to `sec:impl:reference`, cut from the chapter opening on purpose). The tea example is cut. The Hungarian remark is in the Discussion, wording kept. Code checked: `controllers/assignment.py` (oldest first by release time then task index, nearest free agent by `d_G`, ties by the priority order, greedy and not Hungarian).
**A slip found and fixed.** When the loop figure was cut ([A197]) my edit replaced everything up to `\end{document}` and deleted the block of TODO comments at the end of `4.Method_new.tex` that lists the moved items waiting for the network, controllers and reward sections. Found when this section was added, the block is restored (without the assignment part).
**Not done.** The author's "I talked about the description" (checklist 4.2) is still unclear.

### [A202] Task assignment is the third decision of the Problem Formulation, fixed (author decision 2026-12-07, amends [A176])

**Where.** `3.ProblemFormulation.tex` (Who decides, the table of the decisions, the controllers subsection), `4.Method_new.tex` (Task assignment). Tagged `% [A202]`.
**Why.** The opening of the Problem Formulation names three decisions (storage assignment, task assignment, path finding), but "Who decides" said "Two decisions are made" and its table had two rows. Assignment is a decision that is held fixed, so the interface belongs in the Problem Formulation and the rule that decides in the Method. Not an environment mechanism like conflict resolution, which enforces constraints and makes no choice. The code agrees, the assignment is an `Assigner` slot that Token Passing replaces.
**What.**
- Problem Formulation: "Three decisions are made", with the sentence "Task assignment gives each waiting task to a free agent, by one fixed rule, the same in every run. It is not compared." The table is "The three decisions of the model" with a row Task assignment (acts each step, sees the waiting tasks and where the free agents stand, decides which free agent takes each waiting task, fixed). The controllers subsection no longer repeats "one fixed rule, the same for every controller".
- Method: the section opens "Task assignment is the second decision of the Problem Formulation. It is held fixed so that…" and says tasks are handed out in stage 2 by the same rule for every learned controller. "The environment hands out tasks" is gone.
**Not done.** The decision problem still ranges over the three rules and the three controllers only, as in [A176].

### [A203] Task assignment opens with the goal, Token Passing leaves the Method section (author decision 2026-12-07)

**Where.** `4.Method_new.tex` (Task assignment). Tagged `% [A203]`.
**What.** The section opened "Task assignment is the second decision of the Problem Formulation", which leans on a number the reader must look up. It now opens "Every task waits for a free agent. One fixed rule hands it out, the same in every run, so that differences between results come from storage and move selection." The Token Passing paragraph is cut, the Problem Formulation never mentions it and the Method designs the storage rules and the controllers. The reference planner stays in `sec:impl:reference`. If the Method says anything about it, it is one sentence at the end of the chapter, decided then. Amends [A201]. The informal game in the chapter opening stays as it is.

### [A204] The network section, part 1: opening and overview figure (author decision 2026-12-07)

**Where.** `4.Method_new.tex` (`sec:method:model`, "The network"), `scripts/images/network_overview.tex`, `thesis/Images/network_overview.pdf`. Tagged `% [A204]`.
**Plan of the section (agreed with the author).** Five parts: the opening with the overview figure, what an agent sees, what each vertex is told, how information passes, how a move gets a score. The section names no controller in the first part. The network reads a field of view for every controller (crowding and the distance cap use it), and what each window adds is told in the controllers section. The controllers section goes centralised, then section-based, then decentralised (answers D2, matches the Problem Formulation).
**What.** Part 1 is two short paragraphs. Every learned controller scores the moves with the same network. The walk from left to right: facts about each vertex, every vertex learns about its neighbours, each move gets a score that becomes a probability, and the value estimate is used only in training. The figure is the first diagram of `diagram.tex` redrawn with the symbols of the notation table ($f(v,t)$, $h_v^{(L)}$, $z_i$, not $x_v$, which is the stock) and without sizes (no values in the Method). The word is "value estimate", as in the notation and the training section, not "the value". `fig:architecture` is replaced by `fig:network`.
**Not done.** Parts 2 to 5. The sizes (features, hidden width, MLP structure) go to the Implementation, whose `sec:impl:network` figure overlaps the new one. The author has not said what stays there.

**[A204] addition (2026-12-07, parts 1 and 2).** (1) Part 1 now opens with a bridge to the chapter opening, "Every learned controller chooses moves with a policy, and the policy is this network", and gives the reason for a graph network in one sentence (the warehouse is a graph, windows differ in size, one set of weights serves every vertex and agent). The author said the section felt as if it stood alone. The formal game stays at the end of the controllers section, it needs the windows and the reward. (2) Part 2, "What an agent sees" (`sec:method:reads`, kept), written: the field of view with the D5 sentence (a section-based agent reads its zone and a strip as wide as the field of view, from Appendix C), the current target with t^pickup defined here and the reason for the in-the-way rule, the crowding feature, the observation, one closing sentence. Checked against the code (`observation.py`, `reward_function.py`, `_update_parking`): the idle target is the nearest free endpoint, ties by vertex id, no difference found. Cut: the Token Passing sentence, the list of the two ways of being in the way (now a sentence), the sentence on standing still in the crowding paragraph, the appendix pointer. The communication graph and the decentralised policy go to the controllers section. Terminology: a row Current target. **Left, author to decide in part 3:** the Pham et al. reason for the crowding feature (L066), dropped from part 2 for now, and the closing sentence on crowding under the other controllers.

### [A205] New layout of the Method, seven sections, part 3 written (author decision 2026-12-07)

**Where.** `4.Method_new.tex`, `Frontmatter/03terms.tex`, `scripts/images/network_overview.tex`, review PDF `decisions/active/readability_review/method_layout_2026-12-07.pdf`. Tagged `% [A205]`.
**Why.** The network section was 340 lines in the old text, the longest of the chapter, with the figure first and its symbols undefined, and the formal game at the end of the controllers section pointed forward to the reward.
**What.**
- Seven sections: storage rules, task assignment, what an agent reads, the network, the controllers, the reward, learning. Thread: the three decisions of the Problem Formulation in the order a task meets them, then one agent's choice as a chain of questions. Bridge sentences end a section and raise the question of the next (2 to 3 and 3 to 4 are written, 4 to 5, 5 to 6 and 6 to 7 wait in the TODO block). The size of the group that chooses together (whole fleet, one zone, one agent) ties the sections on what is seen, how agents choose and the credit.
- "What an agent reads" (`sec:method:reads`, the old part 2) has two subsections, "What an agent sees" and "What each vertex is told". The bridge to the game ("Every learned controller chooses moves with a policy") moved here from the network opening.
- "What each vertex is told" is new: five facts about each vertex in words (the equation `eq:features` stays in Appendix C), the distance label, the relative distance label, the scaled distance in one fixed number. `eq:potential`, `eq:relativeeta` and `fig:distancedifference` are back from the old text. The 48-step example matches the figure.
- "The network" (`sec:method:model`) opens with the policy, the reason for a graph network and the overview figure, now words only on the arrows ("vertex facts", "vertex summaries", "agent summary") and the readout named in the text.
- The formal game opens section 7. This overrides D1 ("formal at the end of the controllers section"), the tuple holds the reward.
- Terminology: rows for vertex features, distance label and relative distance label.
**Held back.** The value of the divisor and its history leave the Method (no value there). The old text is in the TODO block word for word, the Experiments placement is not decided. The Pham reason for crowding, the closing sentence on the other controllers and the communication graph are parked (`LATER_method.md`). Three word fixes to match the Problem Formulation wait for the author's yes (see the handover).

### [A206] Reader fixes of sections 3 and 4, the free-agent rule is in the Problem Formulation again (author decision 2026-12-07)

**Where.** `4.Method_new.tex` (What an agent reads, The network), `3.ProblemFormulation.tex` (A task's life), `Frontmatter/03terms.tex`. Tagged `% [A206]`.
**Why.** Read as a reader with the Problem Formulation open, section 3 had three words for one idea (reads, sees, window), a redefinition of the field of view in the middle of a paragraph, a figure caption that named a target before it was introduced, a target paragraph that retold the task's life and gave the idle rule last, and five vertex facts hidden in two sentences with three distance names for two facts.
**What.**
- Method: the opening says "their window". The field of view is defined with its marks in one sentence, the sentence "In what follows, G means the subgraph together with these marks" is cut. The caption says "heading for workstation $W_1$". The section-based strip is its own paragraph after the figure. The target: one sentence for a task, `eq:currenttarget` ends in a full stop (it ended in a comma), a free agent's target is its endpoint or its own vertex. The clause on travel cost in the crowding paragraph is cut. The closing sentence is two sentences naming the centralised and the section-based controller. The five vertex facts are a list, the distance label is said not to be a fact itself, the guess about the trained policy is cut, the scaled distance label leads with its idea and is a term of its own. The network opening says graph neural network once, then the network, and says what the value estimate is.
- Problem Formulation, A task's life: the paragraph on a free agent in the way is back (it had been moved to the Method in [A172]). It is a rule of the warehouse and the same for every controller, so by the split of [A176] it belongs there. The three word fixes are in it: "a waiting or active task", "refused", "free agent". In the code the rule is the setting `idle_parking`, default off, on in the run configs (`configs/*/*.yaml`), so the model has it on.
- Terminology: a row for the scaled distance label.

### [A207] How information passes written, the Implementation network is cut to sizes after part 5 (author decision 2026-12-07)

**Where.** `4.Method_new.tex` (The network, How information passes), `scripts/images/network_round.tex`, `thesis/Images/network_round.pdf`. Tagged `% [A207]`.
**What.**
- The network section has its fourth part: a plain walk through one round (every vertex hears its neighbours and updates itself, after $L$ rounds it knows the vertices up to $L$ steps away), the equations `eq:msgpass` and the update, $L=0$ keeps the raw facts, `fig:round` (diagram 2a of `diagram.tex` with no sizes). The reason for the mean (same size for any number of neighbours, no dependence on their order) is one sentence. The number of rounds and the appendix pointer are cut, they are values. Old rows: L076 and the first two equations of L077. The message and readout equation and the messages (L078 to L083) go with part 5.
- **Mistake found.** The same network was described in the Method and in the Implementation (`sec:impl:network`: the encoder, the readout, the heads and a figure of the same boxes). I had asked about it twice as a side question and kept writing. The author agreed the line: the Method says what each part does and why with no sizes, the Implementation holds sizes and engineering (nine numbers, widths, rounds, weights, padding, batching, slots, RLlib). After part 5 the Implementation's descriptive prose becomes a pointer to the Method, its figure is cut and its content becomes a table of sizes per module. **Not done yet.**

### [A208] How agents pass information and how a move gets a score written, the network section is done (author decision 2026-12-07)

**Where.** `4.Method_new.tex` (The network), `scripts/images/network_heads.tex`, `thesis/Images/network_heads.pdf`, `Appendices/A.Notation.tex`, `Frontmatter/03terms.tex`. Tagged `% [A208]`.
**What.**
- Part 4b, "How agents pass information": the communication graph (`eq:commgraph`, who hears whom), what a message is (the sender's own final vector, `eq:message`, the mean at the receiver), learned with the rest, one round only, and why the other two controllers use none. This settles the parked item on where the communication graph goes (the score equation reads the message, so it had to come before). Old rows L058 to L062 and L078 to L083.
- Part 5, "How a move gets a score": the readout with a generic mean term (`eq:readout`, the mean of messages, or the mean over the vertices the controller owns, or none), the move score and the wait score (`eq:edgescore`, the pointer mechanism of Vinyals), `fig:heads` (diagram 2b, no sizes) in place of `fig:edgescore`, the slots and the action mask, no memory, and the sources in a few clauses with the pointer to the appendix. No bold lead-ins. The four-exit example is cut. The bridge to the controllers ends it, "two of them may score the same vertex highest".
- Notation: the row for $\bar h_i$ now says it is the mean term of the readout (messages, or the pooled mean). Terminology: message, communication graph, readout, move score, action mask, value estimate.
**Not done.** The cut of `sec:impl:network` in the Implementation (agreed in [A207]). The Pham reason for crowding (L066) is still parked, the readout is where crowding enters, so it fits there. The pooled mean is told in the controllers section.

### [A209] The Implementation network is cut to sizes and engineering (author decision 2026-12-07, agreed in [A207])

**Where.** `4.Implementation.tex` (`sec:impl:network`). Tagged `% [A209]`.
**What.** The section no longer describes the encoder, the readout and the heads, and its figure of the same boxes is gone (`fig:impl:network`, nothing else referred to it). The Method has the design (`fig:network`, `fig:round`, `fig:heads`). The Implementation says the network is that of the Method, gives a table of sizes per part (nine facts per vertex, two rounds of two small networks 32 wide, the agent vector 32 + 32 + 1, three heads of width 32 that share nothing) and keeps the padding and batching, the outputs and the table of weights unchanged. The RLlib sentence and the critic sentence are kept. The old text is in the scratchpad backup `Impl_before_A209.tex`, the figure source `architecture_network.tex` and its PDF stay in `scripts/images`.
**Check.** The sizes are the ones of the old text, which [A179] checked against `models/gnn_encoder.py` and `models/base_model.py`. I did not read the code again.
**Not done.** The table of sizes is new and the author has not read it.

### [A210] The controllers section written, five terms added (author decision 2026-12-07)

**Where.** `4.Method_new.tex` (The controllers), `Frontmatter/03terms.tex`. Tagged `% [A210]`.
**What.**
- Section 5 of the layout of [A205]. The opening defines the group that chooses together ($\mathcal{A}_i(t)$, the whole fleet, one zone or one agent), which the credit uses later. Four subsections in the order the author set, centralised first: choosing one after another (the state, the priority order, the example, the claim mask with its reason), the centralised controller (the pooled readout told purpose first, then the policy), the section-based controller (partition, policy, the figure of the claim mask, halo, border), the decentralised controller (the policy, no claim mask, conflict resolution settles clashes). The bridge "Moves are chosen. What makes a move a good one?" ends it.
- `eq:pooledreadout` is now only the mean, the join into $z_i$ is `eq:readout` in the network section. The sentence on three zones not tuned moves to the Experiments and the L = 2 halo detail moves to the appendix, both word for word in the TODO block of `4.Method_new.tex`, the places are not decided. "A zone is not a category of SKUs" and the appendix pointer for the zone count are cut. No bold lead-ins.
- Terminology: group, priority order, claim mask, pooled readout, halo.
**Code check.** The priority order is drawn at reset and held for the episode (`multi_agent_env.py`). The other statements are the old text, checked in earlier sessions ([A119], [A120]).
**Not done.** The formal game opens section 7, with the reward in section 6.

### [A211] The reward section written, the moved texts are placed by what they are (author decision 2026-12-07)

**Where.** `4.Method_new.tex` (The reward), `Frontmatter/03terms.tex`. Tagged `% [A211]`.
**What.**
- Section 6 of the layout of [A205]. The opening names the six terms in words. "Progress and finishing": why progress is counted at every step, the progress potential (`eq:taskpotential`), the paid change of it, the boundary of the first term, why a new task's distance is not charged, the shaping guarantee within a task. "What a step costs": moving, standing still, being overridden (in that order), why there is no collision penalty, which controller pays the override term, the detour against waiting with symbols, crowding in three sentences. The reward equation (`eq:reward`) is at the end, with the indicator defined. Label `sec:method:rl` kept. No value in the Method, the weights are symbols.
- **Placement, changed by the author's question.** The checklist said the shaping-guarantee paragraphs and the 12-step arithmetic go to the appendix (Appendix G). The author asked whether they should not be part of the thesis. By the rule that the thesis keeps the argument and the appendices set values, the two texts are sorted by what they are: the limit of the guarantee (across tasks it is not exact, the restart rewards finishing more tasks) is a limit, so it goes to the Discussion, and the one-step values and the 12-step example are numbers, so they go with the table of values in the Experiments. Appendix G is not touched, it already holds the restart reason, the earlier collapse and the step costs. All three wait word for word in the TODO block of `4.Method_new.tex`, the places are not decided.
- The table of the terms (`tab:rewardterms`) moves to the Experiments (D4). Nothing referred to it. The values and sources are in the TODO block.
- Terminology: progress potential.
**Not done.** The one-line pointer from the reward equation to the table of values, added when the table lands.

### [A212] The learning section written, final check of the chapter (author decision 2026-12-07)

**Where.** `4.Method_new.tex` (Learning), `4.Implementation.tex` (Training), `Frontmatter/03terms.tex`. Tagged `% [A212]`.
**What.**
- Section 7 of the layout of [A205]. It opens with "The game" (`sec:method:game`, the formal game, `eq:posg`, the transition rule, `eq:obsfunction`, now after the reward and the controllers so it points back). Then "What is learned and from whose reward" (`sec:method:training`: the objective `eq:objective`, the credit `eq:credit` with the group of the controllers section, the value estimate with one plain sentence on what it is, one policy per storage rule). Then "What each controller gains from backing out" (`sec:reward`), a short walkthrough of the lock that points back to the Problem Formulation instead of repeating it. Labels `sec:method:learning`, `sec:method:game`, `sec:method:training`, `sec:reward` kept.
- Moved to the Implementation, Training, wording kept: the paragraph that a training episode is cut at its length and not ended, and the sentences that one environment step is one timestep and the centralised controller pays in time. Cut: the pointer for the PPO values (a value), "what each controller gains follows from the reward and the credit" (repeats), "The next chapter describes how these parts were built and run" (meta). Note that the Implementation now says "never cut into pieces" and "cut at its length" two paragraphs apart, they mean different things (the episode in pieces, the horizon).
- Terminology: observation.
**Final check.** Every old label of the old Method is in the ledger (kept, moved or cut). No unresolved reference, no multiply defined label, the thesis builds (90 pages). 157 of 158 ledger rows have a decision, L066 (the Pham reason for the crowding feature) is parked for the author. Not checked: the full-size layout of the new pages and a read of the whole chapter as one text.
**Left for the author.** L066, the places for the moved texts (TODO block at the end of `4.Method_new.tex`), the pick weight against beta.

### [A213] The halo is part of the thesis, four connection fixes, the Pham reason at the readout (author decision 2026-12-07)

**Where.** `4.Method_new.tex`, `3.ProblemFormulation.tex` (opening), `Appendices/C.ModelDetails.tex`, `styles/xref/` (regenerated). Tagged `% [A213]`.
**What.**
- **The Pham reason** of L066 is two sentences at the readout (crowding enters once for the agent, the argument for routing around a crowd). The ledger is complete, 158 of 158.
- **The halo.** The sentence that the network passes information over $L$ rounds and the halo is wider than that, so a zone never reads past its halo, is back in the Method without the value $L=2$. It is an argument, and only the number is a value. I had moved it to the appendix because the old checklist said so, the same mistake as the shaping guarantee ([A211]). `eq:halo` (the halo's definition) is now in the Method, Appendix C says where it is defined. The claim mask equation stays in Appendix C, the figure of the section-based controller shows its cases. The halo item is dropped from the TODO block.
- **Chapter opening.** It names the three decisions of the Problem Formulation and the route sentence carries the thread: the decisions in the order a task meets them, the learned third decision built as one agent's choice from what it reads to the reward and the training.
- **Problem Formulation opening.** "between updates a controller assigns tasks and moves the agents" is now "tasks are assigned and a controller moves the agents", assignment is fixed and not part of the controller ([A202]).
- **Pointer** after "the mean over the vertices the controller owns" in the network section. **Reward:** one sentence that what counts in the end is the time of an order, and an agent that finishes quickly and without waiting makes it short.
- **Labels.** `eq:halo` moved from Appendix C to the main text, so `python3 tools/sync_xrefs.py --build` was run, the generated `styles/xref/*.tex` changed, and the log has no multiply defined label.
**Read-through finding, not changed.** The chapter reads as one thread now. The author has not read it as one text.

### [A214] One letter for each kind of position (author decision 2026-12-08)

**Where.** `3.ProblemFormulation.tex` (storage state, capacity, stock on its way, reserved stock, pickup rule, standing still, placement), `4.Method_new.tex` (the two trips, the shelf cost, the congestion-aware cost, the table of rankings), `Appendices/A.Notation.tex`, `B.Parameters.tex`, `D.Warehouses.tex`, `E.StorageValues.tex`, `styles/xref/` (regenerated). Tagged `% [A214]`. Review PDF: `decisions/active/readability_review/review_vertex_letters.pdf`.
**What.**
- A shelf is written $v_{\mathrm{str}}\in V_{\mathrm{str}}$, a workstation $v_{\mathrm{work}}\in V_{\mathrm{work}}$ and a dock $v_{\mathrm{dock}}\in V_{\mathrm{dock}}$, after the names of the three sets. Any position stays $v,w\in V$.
- Three clashes are gone. $g$ was a dock in the trip equation and a workstation in the pickup rule and the table of rankings. $w$ was a neighbouring position, a workstation and the units taken in the pickup rule. $v$ was any position and a shelf.
- The units the pickup rule takes from the $i$-th nearest shelf are $n_i$ (was $w_i$). The $i$-th nearest shelf is $v_{\mathrm{str}}^{i}$ (was $v_i$).
- Kept: the task places $s_j$ and $g_j$ (any kind of position), the home shelf $v^{\mathrm{home}}_k$, the set $h(k)$, and every formula of the graph and network parts.
**Assumptions taken from the review PDF** (the author said "yes do this" without answering the five questions): the subscript is in every formula of the storage part, $v_{\mathrm{work}}$ replaces $g$ for a workstation, $n_i$ is the letter for the units taken, the $i$-th shelf is a superscript, and $s_j$, $g_j$ stay.
**Not done.** The code docstrings that quote a formula (`storage/arrival.py`, `demand.py`, `congestion.py`) and the Implementation chapter if it uses the old letters. Appendix C and the older chapter files were not searched for $g$ and $w$.
**Addendum 2026-12-08.** The set $h(k)$ is renamed $V_{\mathrm{work}}(k)$, because $h$ is already the vertex vector of the network. It keeps one row in `A.Notation.tex`, and the pick trip (`eq:tripdistance`) is a mean over it, written as a sum in the same form as the put-away trip.
**Addendum 2026-12-08, the put rate.** The units of SKU $k$ ordered at step $s$ are $\lambda^{\mathrm{unit}}_s(k)$, not $u_s(k)$, because $u$ is the action. It pairs with $\lambda_s(k)$, the order lines, in `eq:putrate` (`4.Method_new.tex`). `A.Notation.tex` has a row for it, the put-rate row points to `eq:putrate`, and `styles/eqnames.tex` has the name "put rate".

### [A215] The category is stated, not implied (author decision 2026-12-08)

**Where.** `3.ProblemFormulation.tex` (the category paragraph of the orders section), `4.Method_new.tex` (the pick trip), `Appendices/A.Notation.tex` (row of $V_{\mathrm{work}}(k)$). Tagged `% [A215]` in the Problem Formulation.
**What.** The Problem Formulation says a category is like a department of the warehouse, with tea and phone as the examples, and that it is a group of workstations that no other category shares. The Method names $V_{\mathrm{work}}(k)$ as the workstations of the category of SKU $k$ where it first uses the symbol. The notation row no longer says "four workstations".
**Checked against the code.** A category is a "section" in `multi_agent_env.py` and `generator.py`. Each workstation names one section, so the groups do not overlap. An order draws a workstation first and then lines from that workstation's section only. The group size is `workstations_per_section` (4 in the scaled warehouse, 1 by default), so no chapter fixes "four".

### [A216] Names of the two shelf costs and a proofread of the storage rules (author decision 2026-12-08)

**Where.** `4.Method_new.tex` (Storage rules, the shelf cost to the table of rankings), `Appendices/A.Notation.tex`, `Appendices/E.StorageValues.tex` (one phrase), `styles/eqnames.tex`.
**What.**
- The shelf cost is $\mathrm{cost}^{\mathrm{trip}}(k,v_{\mathrm{str}})$ (was $\mathrm{cost}$), so the congestion-aware cost reads as the shelf cost plus one term. The congestion-aware cost is named the congestion-aware shelf cost. The bare word "cost" is "shelf cost" everywhere in the storage rules.
- The shelf cost is no longer called the classic slotting cost. It follows classic slotting (Heskett, de Koster), which counts the pick trip only. The put-away trip and the two weights are added because a pallet is put away. The two papers are not in `papers/`, so this rests on the Background's description of them.
- A category is stated in the Problem Formulation ([A215]) and the Method says $V_{\mathrm{work}}(k)$ is the workstations of the category of SKU $k$.
- $\Delta$ is named the storage period where the put rate and pick rate are defined. The tea example is three sentences with the divisions written out, and says the 60 units are 6 pallets of $Q=10$.
- "Used alone, demand storage can send many agents down the same few aisles" is replaced by how demand storage takes the SKUs and why the shelf cost alone crowds the aisles.
- The standing-still paragraph says what standing still is, why a crowded aisle makes a short trip long, and that the estimate belongs to the pick trip because it is measured on the picks of a shelf. The weighting by the pick rate is said once, before the congestion-aware equation, with its reason (every pick from the shelf meets the standing still, code: `pick_extra`, `storage/arrival.py`).
- Cut: "With $\beta=0$ it vanishes ... as in demand storage", because a pick adds the steps stood still without $\beta$ ([A197]), so $\beta=0$ does not give demand storage for the pick ranking. The accurate remark is in the Discussion (the congestion weight is not tuned). Cut: "Classic slotting has no traffic, so it has no standing-still term", because the paragraph already says the shelf cost cannot see traffic.
- Repetition cut in Storage rules (review `active/readability_review/review_storage_repetition.pdf`, approved 2026-12-08 except cut 1): "each trip is weighted by how often it is walked" before the distances, "the put-away trip is walked once for every pallet", "A lower shelf cost is a better shelf", "lowest first" in the table caption, the cost of each rule after the order of the SKUs, and the retelling of the outcome beside the figure. The sentence that fixed storage uses the shelf cost for overflow stays in the opening paragraph, because nothing above it says so. The example now says the new tea goes to B because B is as close to the workstation as A (4 edges in the figure) and no pick stood still there.
**Open.** The docstrings of `storage/arrival.py`, `demand.py` and `congestion.py` still use the old cost name.

### [A217] The priority order is introduced where it is first needed (author decision 2026-12-08)

**Where.** `3.ProblemFormulation.tex` (conflict resolution), `4.Method_new.tex` (task assignment, the state, the start of the controllers). Review PDF: `decisions/active/readability_review/review_priority_order.pdf`.
**What.** Conflict resolution now opens with the case (two agents ask for the same vertex, the other waits) and then defines the priority order, a ranking of the agents drawn at random once per run so that no agent is always favoured and a run repeats exactly. "Episode" is gone from the Problem Formulation, it says "run". The Method points back in words ("the priority order of conflict resolution") in task assignment, in the state and where the agents choose one at a time. The forward pointer "which the next paragraphs explain" is removed. This reverses the placement of [A184], which defined the order in the Method first.
**Checked against the code.** One order for all three jobs. `controllers/assignment.py` breaks a tie between equally near agents by "the episode's priority order of the conflict resolution operator", and `resolution/conflict_resolution.py` takes the order as one input fixed for the episode.
Also in the same session: task assignment now says the waiting tasks form a FIFO queue (footnote), counted from the moment the order came in, with a fixed rule for ties, and fixed storage takes the SKUs "in a fixed order" (the code sorts them by id).

### [A219] The scaled distance label gets an equation, the distance figure uses the text's names (author decision 2026-12-08)

**Where.** `4.Method_new.tex` (What each vertex is told), `Appendices/A.Notation.tex`, `scripts/images/distance_difference.py` and `thesis/Images/distance_difference.png`. Tagged `% [A219]` in the notation table.
**What.**
- The fifth feature, the scaled distance label, now has `eq:scaledeta`, $\eta^{\mathrm{scaled}}_i(v,t)=\eta_i(v,t)/d_{\mathrm{scale}}$, like the fourth feature has `eq:relativeeta`. The fixed number is $d_{\mathrm{scale}}$ (new symbol, new notation row). Its value stays in the Experiments, none in the Method.
- The paragraph names the fifth feature once, not twice, and gives the reason for the divisor in the same sentence.
- The figure's panel titles are "distance label" and "relative distance label", the names of the text. The caption is "The distance label and the relative label on each vertex in view. Only the relative label tells the way at a glance."
- The crowding sentence is cut from the vertex features paragraph (the readout paragraph says how it enters), and "facts" is renamed "features" everywhere in the Method.
**Note.** `[A218]` is tagged in `4.Method_new.tex` but has no entry in this file yet.

### [A220] How information passes is rewritten, the message and update networks are MSG and UPD (author decision 2026-12-08)

**Where.** `4.Method_new.tex` (*How information passes*), `Appendices/A.Notation.tex` (two rows), `4.Implementation.tex` (Passing row), `Appendices/B.Parameters.tex`, `Appendices/C.ModelDetails.tex` (three sentences), `scripts/images/network_round.tex` and `thesis/Images/network_round.pdf`, `styles/xref/` (regenerated). Tagged `% [A220]`.
**What.**
- The subsection starts with why vertices pass information (a vertex only knows its own features, for example $v$ between $a_1$ and $a_2$ in `fig:observation`), then one round in plain words, then what one, two and $L$ rounds give, then the equation. The example is the figure of the field of view.
- The equation now matches the figure and the code: the message network reads a vertex with each neighbour, the messages are averaged, the update network gives the new list (`eq:msgpass`). Before, the mean sat inside the message function and was not visible. `models/gnn_encoder.py` takes `phi_r(pairwise).mean(dim=0)`.
- $\phi_r,\psi_r$ are renamed $\mathrm{MSG}_r,\mathrm{UPD}_r$, because $\phi_r$ looked like the storage placement $\varphi_t$. New symbol $\mathcal{N}_i(v)$ (neighbours in the field of view, either direction), with a notation row.
**Left for the author.** The figure still says "vector" and the text says "list of numbers" (N5 of the move list). The code and `architecture_*.tex` sources not included in the thesis still say `phi`/$\phi_r$.
**Addendum 2026-12-08, second rewrite.** The first rewrite was still hard to follow, so *How information passes* now has a toy example with numbers (new figure `fig:passing`, source `scripts/images/passing_rounds.py`, copied to `thesis/Images`): each vertex holds one number, adds the average of its neighbours' numbers each round, and the presence of $a_2$ reaches the vertex of $a_1$ after two rounds (0.5 at $v$ after round 1, 0.25 at $a_1$ after round 2). The equation is one line, $m_v^{(r)}$ is gone (also from `network_round`), and the message network is $\mathrm{NBR}_r$ (neighbour network), because "message" is kept for what agents send each other. `A.Notation.tex`, the Implementation table, Appendices B and C and `network_round.tex` follow. The toy rule is not the learned rule and the text says so.


### [A221] Appendix C is emptied, its content is in the Method and the Experiments (author decision 2026-12-08)

**Where.** `4.Method_new.tex`, `5.Experiments.tex`, `Appendices/C.ModelDetails.tex` (now one line), `Appendices/overview.tex`, `3.Background.tex`, `5.Discussion.tex`, `styles/xref/` (regenerated). Tagged `% [A221]`. Plan: the table of the move in the chat of 2026-12-08, same wording kept for every block.
**What moved.**
- Into the Method: message passing against Gilmer and graph convolution against Kipf and van Knippenberg (end of *How information passes*), messages between agents against Pham (end of *How agents pass information*), crowding against CRAMP (after the crowding feature), the other differences from van Knippenberg (end of *The network*), the vertex features equation `eq:features` (*What an agent sees*), the action mask `eq:mask` (*How a move gets a score*), the claim mask `eq:claimmask` (*How agents choose*), the halo paragraph (*The section-based controller*), the workstations that serve a SKU (*Storage rules*).
- Into the Experiments: `eq:waiting`, `eq:runtime`, and the three paragraphs of *How the keep-up check counts*.
- New labels `sec:method:centralised` and `sec:method:sectionbased`, the three references to `sec:method:controllers` that meant one controller point to them.
**Changes of wording, all small.** The bold lead-ins are gone. Pham block: the pointer to `sec:method:messages` is cut (same subsection now). CRAMP block: `eq:crowding` (the measure in the Experiments) is `eq:congestion` (the feature), because the sentence is about the feature. Other differences: "In other ways the network differs from van Knippenberg" opens it, the pointer to the scoring section and the step costs 0.1 and 0.2 are cut (no value in the Method). Features equation: the order of the five features follows the text, and the last entry is $\eta^{\mathrm{scaled}}$ (was $\eta/50$). Storage: "the four" is cut.
**Repeats to look at.** The Pham block repeats part of the paragraph before it (the image network). The halo paragraph repeats the sentence "an agent at the zone edge still sees its whole field of view". The first paragraph of the keep-up check repeats the paragraph above it in the Experiments. All three are moved unchanged, to be cut by the author.
**Appendix C** stays as a one-line note so the letters of the other appendices do not change. `app:controllers:sources`, `app:measures`, `app:measures:keepup`, `app:defs` and `app:controllers` are gone, nothing pointed to them any more.

### [A218] The Method is restructured, the third decision is one section with five parts (author decision 2026-12-08)

**Where.** `4.Method_new.tex` (headings, openings and bridges), `Frontmatter/03terms.tex`, the figure `network_overview` (redrawn earlier the same day), `styles/xref/` (regenerated). Tagged `% [A218]`. Plan: `readability_review/review_method_restructure.pdf`, move list `method_rewrite/MOVE_LIST_2026-12-08.md`.
**What.** The layout of [A205] (seven peer sections) is replaced. The chapter has five sections: *Storage rules*, *Task assignment*, *The controllers*, *The reward*, *Learning*. *The controllers* holds *The policy*, *What an agent sees* (the two parts merged), *The network* (three subsubsections), *How agents choose* and *The three controllers* (three subsubsections).
**Why.** The reader did not know why the inputs came first. The third decision now opens with what it decides and the policy that makes it, then what the policy reads, how it computes, and how agents choose together.
**New texts.** The opening of *The controllers* (N2), *The policy* (N3), the opening of *What an agent sees* (N4), the end of *Task assignment* (N1), the start of *The network* (N5, the first use of "vector"), the route sentence of the chapter opening (N6, no longer says "choose together").
**Labels.** New: `sec:method:policy`, `sec:method:choosing`, `sec:method:centralised`, `sec:method:sectionbased`. `sec:method:controllers` now means the whole section, so the three references that meant one controller were re-pointed. `sec:method:reads`, `sec:method:model`, `sec:method:messages` and `sec:method:scoring` kept. No label lost, no label duplicated (checked against `labels_before.txt`).
**Checked.** The whole thesis and ten appendices build with 0 undefined references and no multiply defined label (93 pages). The six pointers to `sec:method:model` and `sec:method:reads` (Discussion, Implementation, Appendices G and H, overview) still read well when the target is a subsection.
**Left.** The four `REF` copies at the bottom of the file stay until the author has read the texts. "Facts" is still in the figure `network_overview` (redraw), and the pick weight against beta is still open.

### [A222] Figures of the controllers section, the loop, the agent and one per controller (author decision 2026-12-09)
**Where.** `4.Method.tex`, section *The controllers*: the opening (`fig:controllerloop`), *The policy* (`fig:network`, now `agent_policy`), and the three subsubsections of *The three controllers* (`fig:controllercen`, `fig:controllersec`, `fig:controllerdec`). Sources in `thesis-progress/scripts/images`: `controller_loop.tex`, `agent_policy.tex`, `controller_central.tex`, `controller_section.tex`, `controller_decentral.tex`. The PDFs are copied to `thesis/Images` and `thesis-progress/scripts/Images`. The figures stay PDFs, they are not inline TikZ, as every other figure. Tagged `% [A222]`.
**Why.** `architecture_compact.pdf` left the thesis when Appendix C was emptied ([A221]), and the Method had no picture of the loop around the choice. Its zoom from the loop into the inside of one box is what the reader needed. It could not come back as it was, because it drew m agents with their own views, which is only the decentralised controller. So the picture is now in four steps. The loop shows controller, conflict resolution and the Graph environment. The agent figure opens the controller box for one choice. Each controller has a figure with the same layout as the loop and a zoom to what that controller does inside.
**What the figures show.**
- *Loop.* Controller, conflict resolution and Graph environment. The view goes up the side, the moves go straight down into conflict resolution. Conflict resolution is its own box on the path before the environment changes, as in `architecture_compact`, not inside the environment.
- *Agent.* One agent in a patch of the warehouse, the outlined part is what it sees, then the policy: pass information, readout, score the moves, probability of each move. It replaces `network_overview` and keeps its labels (vertex features, vertex vectors, agent vector) and its legend. The reader sees the agent and where the view comes from, which `network_overview` did not show.
- *Centralised.* One controller. The zoom is the chain "choose for agent 1, agent 2, ..., agent m" with "earlier moves".
- *Section-based.* One controller per zone. The view runs up the outer sides ("zone and halo"). The zoom is the chain of the first zone. The halo is only a word here and is drawn in `claim_mask.png`, which follows.
- *Decentralised.* One controller per agent, a dashed line "messages" between neighbours, and $o_1, R_1$ and $o_m, R_m$ on the outer arrows as in `architecture_compact`. The zoom is one "Policy" box with $o_1$ and messages in and the move out. There is no order to show, because the agents choose at the same time.
**Style.** Pale fills and a legend as in `network_round` and `network_heads`. Blue is a learned step. Orange is a fixed rule in the four controller figures (conflict resolution), and "no weights" in the agent figure (the readout). The Graph environment box stays white. The author wanted the Graph environment as a box and not the graph, because the figure of the loop must give the overview and the graph adds nothing there.
**Text changes.** The opening says the reward is not read by the policy, it is what training uses, and the decentralised text says the same for $R_i$. *The policy* says "a vector" where the figure uses the word. The sentence under the section-based figure names the halo and points to `fig:claimmask`. The decentralised text says the dashed line stands for messages and that an agent hears only the agents in its field of view, so a message can go one way (eq. `eq:commgraph`). Each controller subsubsection opens with one sentence that points to its figure.
**Checked.** The thesis builds with no errors and no undefined references. I looked at the pages of the loop, the agent, the section-based and the decentralised figures. Not looked at after the last change, the centralised figure on the page and Figures `fig:round`, `fig:heads` and `claim_mask.png` at print size.
**Left, for the author.**
- The figures say "Graph environment" and the text says "warehouse" (the agent figure too). One name per idea is the rule, so say "the warehouse, the graph environment" once or rename.
- *What an agent sees* says the observation $o_i(t)$ is built the same way for every controller. The observation function (`eq:obsfunction`) and the notation table give $o_i(t)$ for the decentralised controller only, $(s_t, i)$ and $(s^{(q)}_t, i)$ for the other two. The figures use $o_i$ only for the decentralised controller. GAPS was not read on this, the newest entry settles it.
- The reward is shown on the arrows of the loop and the decentralised figure, not in the centralised and section-based ones, though they train on the group mean (section *What is learned and from whose reward*).
- The decentralised text now says twice that agents get messages from near agents (before and after the figure). *The network* says "a list of numbers, a vector" after *The policy* already does.
- The eleven pages between the loop and the three controller figures. A small comparison at the start of *The three controllers* (decides for, sees, order) is proposed, not written.
- `architecture_compact` and the earlier plain drafts of the controller figures stay in `scripts/images` as history.

### [A223] Proofread of The controllers (Method 5.3), findings 1 to 20 applied (author decision 2026-12-09)
**Where.** `4.Method.tex`, section *The controllers* and the last sentence of *Task assignment*, and `styles/eqnames.tex`. Tagged `% [A223]`. Review: `active/readability_review/review_controllers_2026-12-09.pdf` (source `.tex` beside it), written to `proofread_method_prompt.md`, read as a first-time reader.
**Applied.**
- *Opening.* The weights are named where they first appear: "a policy, a rule with many numbers in it, its weights. Training sets the weights." The loop sentences name $R_i$ and $u_i$.
- *Pointers.* The six pointers by number to the Problem Formulation in this section are in words ("as the Problem Formulation sets it out", "conflict resolution of the Problem Formulation"), or dropped where the sentence already names conflict resolution. Only this section, the rest of the Method is open (question 4 of the review).
- *The policy.* The end of *Task assignment* said the policy chooses "from what the agent can see, and from nothing more". With messages on that is false (a message is part of the policy, not of the observation), so it now adds "when messages are on, from what its neighbours send". The vector paragraph says what a feature is, and "It has nothing to learn" follows the readout, for the legend "no weights".
- *What an agent sees.* The field of view is "the simplest window", used by the decentralised controller, the other two windows are "described with them". The two sentences on the strip past a zone are cut here, the halo paragraph of the section-based controller says it once. $\mathcal{V}_{\prec i}(t)$ is defined before the feature row (it was only in the notation table). The crowding feature has one name, the equation name in `eqnames.tex` was "congestion feature", next to the storage rule "congestion-aware storage".
- *The network.* The passing step of the vertices is called "the passing step", and "message" is kept for what agents send each other (equation name in `eqnames.tex`, and the Kipf comparison). Gilmer et al.'s own term stays where it is quoted. "The vertices it owns" is "the vertices of its window that it decides for" at first use. A sentence names the third head: it is used only in training and estimates how much reward the agent can still expect.
- *How agents choose.* The size of a group and the order of choosing are said in the opening of the section only (it has the reason), so they are cut here. "Write $s_t$ for the state" is "the state $s_t$ of the Problem Formulation". The network runs "on every vertex of its window", it said "every vertex it can stand on", which has two readings.
**Not applied.** Finding 4 (Graph environment against warehouse, question 1) and finding 12 (what $o_i(t)$ is for the centralised and section-based controllers, question 2), both wait for the author. Finding 16 (the Gilmer and Kipf equations, question 3), settled 2026-12-09: they stay in the Method, next to the sentences that compare them with the passing step. The review `review_gilmer_kipf_move_2026-12-09.pdf` proposed moving them to the Background and is not applied. The author's reasons: the equations are needed to show what the thesis builds on and what it changes (the passing step is an instance of Gilmer's round, and the learned $\mathrm{NBR}_r$ and $\mathrm{UPD}_r$ replace Kipf's layer in the network of Knippenberg et al.), the Background has no displayed equations, and the cut at the sentence would have separated each formula from its comparison. No sentence is added before the two paragraphs. Finding 17 (four comparison paragraphs in one, taste, no wording proposed). Findings 21 to 24 of the review (the comparison table at the start of *The three controllers*, "these controllers", the centralised figure sentence, the repeated messages sentence) are not applied, the author asked for 1 to 20 first.
**Checked.** The thesis builds with no errors and no undefined references. Phrases confirmed in the built text, the section was not read again from the first page. Code: `DISTANCE_SCALE = 50`, the relative label capped at the observation depth, the vertex row (five role flags and four columns, counted as five features), the mean over neighbours in either direction in the passing step, and that conflict resolution never overrides a centralised agent all match. Not checked against the code: one round of messages only, no memory, how a zone treats occupied halo vertices, no claim mask for the decentralised controller.
**Left.** Other chapters may still say "message-passing step". (Corrected: the live notation table, `Appendices/A.Notation.tex`, has had $\mathrm{NBR}_r$ and $\mathrm{UPD}_r$ since [A220]. The stale file `Chapters/2.Notation.tex`, which `main.tex` does not include, still had $\phi_r, \psi_r$, fixed in [A226]. This line was first written from the stale file.) The backups of the Method and `eqnames.tex` before the edits are in the scratchpad of the session, not in the repo.

### [A224] Errors found in the controllers section after [A222] and [A223] (author decision 2026-12-09)
**Where.** `4.Method.tex`, section *The controllers* and the end of *Task assignment*. Tagged `% [A224]`. Source of the findings: an outside read of the built PDF (95 pages), checked point by point against the chapter and, for the pooling, against `gnn_encoder.py`. Of the claims I could check about 10 held, 2 were right but already open, 2 partly right, 3 wrong or unsupported. Four of the errors were made by the edits of [A222] and [A223].
**Fixed.**
- *The mean term (5.3.3).* "A controller without messages uses the mean over the vertices it owns" was false for the decentralised controller, which has no mean term (in the code pooling is its own setting, off for that controller). It now says the centralised and section-based controllers have no messages and use the mean over the vertices they decide for, and a decentralised controller without messages has no mean term. The sentence was rewritten in [A223] without this being caught.
- *Zone policy.* "Each zone has its own policy" contradicted "the weights are shared" a page later and the section on training. Now "Each zone runs the same policy for its own agents, in turn". Written in [A222].
- *"These controllers do not pick the joint action in one go"* pointed at the state sentence after the cuts of [A223]. Now "The centralised and section-based controllers".
- *End of Task assignment.* "when messages are on" named messages before the reader has met them. The sentence is "The policy chooses each move from what the agent can see." The claim that it reads nothing more is gone, because it was not true with messages on.
- *"Its zone with the strip" (5.3.2)* names the strip before the halo. Now "its zone and a strip past its edge, the halo".
- *Zone edge said twice in the section-based part.* The first sentence ("So an agent at the zone edge still sees its whole field of view") is cut and what it added about the features is kept. The paragraph with the reason stays.
- *Pham and Bera paragraph.* It stood after the bridge "The agent still needs a score for each move", so the bridge led into a comparison. The paragraph moved before the bridge, wording unchanged.
**Not changed, and why.** The reviewer wanted "always 0" for the third vertex fact. [A206] cut the 1 and 0 on purpose as a coding detail, so it stays "always no". The reviewer said the Problem Formulation states the unit edge cost, the pointer to the Experiments in 5.3.3 stays, no such sentence found. "The reason for a graph network is gone", could not be checked against the earlier draft, the source comment says the reason was checked against the code. The swap case of the claim mask, the logic of the reviewer holds (a later agent cannot meet an earlier one that has chosen its vertex), not checked against the code, it is a safeguard, left in.
**Still open, for the author.** The four questions of `review_controllers_2026-12-09.pdf`. No reason for zones in the Problem Formulation or the Method. (The notation row for the passing step was already right in the live table, see [A223].) $o_i$ "built the same way for every controller" (finding 12). Findings 21 to 24 of the review.

### [A225] The Environment box, and the observation is the same for every controller (author decision 2026-12-09)
**Where.** `4.Method.tex` (opening of *The controllers*, *What an agent sees*, the two policy equations, *What is learned*), `2.Notation.tex` and `Appendices/A.Notation.tex`, `Frontmatter/03terms.tex`, the four controller figures (`controller_loop`, `controller_central`, `controller_section`, `controller_decentral`). Tagged `% [A225]`.
**Environment.** The Problem Formulation says the warehouse is the modelled physical system and the environment is the simulation that evolves it ([A191]). The boxes said "Graph environment" and the loop sentences said "the warehouse gives the controller what each agent sees". The loop sentences and the caption now say "the environment". The boxes were renamed "Environment" and then put back to "Graph environment", see below. "Warehouse" stays where the figure shows the layout (the dashed frame of the agent figure, "the part of the warehouse the agent sees"). The Problem Formulation never says "graph environment", only "environment".
**The observation.** The code builds one observation for every controller (`observation.py`, `window_features`): the vertices of the window with their features, the target and the crowding. Only the window changes, the field of view, every movable vertex (centralised) or the zone with its halo (section-based). The crowding stays on the field of view. The text of *What an agent sees* already said this. The observation function and the notation table said $o_i(t)$ was the decentralised observation and gave $(s_t, i)$ and $(s^{(q)}_t, i)$ for the other two. Now:
- $\mathcal{W}_i(t)$ is the graph of the window of agent $a_i$ (new symbol, free in the notation table), and $o_i(t) = (\mathcal{W}_i(t), v^\star_i(t), \delta_i(t))$ for every controller (`eq:observation`).
- The observation function is $O_i(s_t) = o_i(t)$ (`eq:obsfunction`). The three cases are gone.
- The centralised and section-based policies condition on $o_i(t)$ and the earlier moves, not on $s_t$ and $s^{(q)}_t$, so they are policies of the observation, as the learning problem needs. The symbol $s^{(q)}_t$ is gone from the Method and from both notation tables.
- The notation tables describe $o_i(t)$ and $O_i$ for every controller, add $\mathcal{W}_i(t)$ and drop the zone-local state. The term "Observation" in `03terms.tex` says "what a policy reads for an agent".
**The agent figure (same day).** The caption of `fig:network` said "The outlined part of the warehouse is what the agent sees", which is only true for the decentralised controller, the other two windows are larger. It now reads "Inside the controller box, one choice for one agent. The outlined part is what this agent sees, here its field of view." The returning arrow of `agent_policy` went straight to the warehouse and skipped conflict resolution, which the loop figure has on that path. Its label is now "one move is drawn, then conflict resolution". The frame of the figure keeps the word "warehouse", it shows the layout the agent stands in, the box of the loop figure is "Environment". The author asked whether the box was not "Graph environment" and I had kept "Environment" without an answer, so the boxes of the four controller figures are "Graph environment" again (Knippenberg's name, as in `architecture_compact`). The loop sentences and the caption of `fig:controllerloop` still say "the environment", the Problem Formulation's word, so the text and the box differ by one word. Settled the same day: the opening says once "The environment, the graph environment of the figure, gives the controller what each agent sees."
**Not done.** The state sentence of *How agents choose* ("The state $s_t$ of the Problem Formulation holds ...") is no longer used by the sentence after it, which now says "from its observation". It was left, ask the author. The figures show "view" and not $o_i$ for the centralised and section-based controllers, $o_1, R_1$ only for the decentralised one, which is still correct. `Appendices/C.ModelDetailsV1.tex` and `4.Method_new.tex` keep the old definition, they are history. The rest of the Method keeps pointing to the Problem Formulation by number (question 4 of the review, the author said to leave it).
**Checked.** The thesis builds with no errors and no undefined references, and the notation appendix builds. The pages of the loop figure and the new definitions were looked at only in the first part, the section-based and decentralised pages were not looked at again.

### [A226] The stale notation file is brought in line (2026-12-09)
`Chapters/2.Notation.tex` is not included by `main.tex`, `Appendices/A.Notation.tex` is the live table and decides which letter means what. It still gave $\phi_r, \psi_r$ for the passing step. It now has $\mathrm{NBR}_r, \mathrm{UPD}_r$ as the live table has since [A220]. No other chapter, appendix or the terms list uses $\phi_r$ or $\psi_r$ (the old appendix `ModelDetailsV1.tex` and `4.Method_new.tex` aside, they are history). My earlier note that the notation table was out of line was wrong about the live table, it came from reading the stale file. The edits of [A225] to the notation went into both files. Open for the author: whether `Chapters/2.Notation.tex` should be deleted, it is a second copy that drifts. Not deleted.

### [A227] Implementation rewrite set up, nothing changed in the chapter yet (2026-12-09)
The author said the Implementation chapter is built wrongly after the Method, holds the wrong things and states the logging without a reason, and asked for the process of the Method rewrite. Folder `active/implementation_rewrite/`: a read-only copy `implementation_old.tex`, `implementation.tex` (a link to `4.Implementation.tex`), `LEDGER_implementation.md` (70 rows from `ledger_extract_impl.py`, a copy of the Method script with the prefix I), `CHECKLIST_implementation.md` (rules, the six things the chapter must give, decisions D1 to D9, items per section), `LATER_implementation.md` (what [A157] left open) and `HANDOVER_2026-12-09.md`. The reading and two outlines are in `readability_review/review_implementation_outline_2026-12-09.pdf`. Finding: the kinds of content fit an Implementation chapter and the position is usual, but about half is experimental design that [A157] and [A183] placed here on purpose, the seed split and the shape of the warehouses are said twice, "What is logged" is too thin for a part of its own (its one claim, that the tables come from the rows alone, belongs with reproducibility), and the opening does not say what the chapter gives. Outline (b), as now regrouped with the repeats cut, is recommended, outline (a), engineering only, moves four sections out. No decision yet. `thesis/Chapters/4.Implementation.tex` is unchanged.
**Decided later the same day (author).** Outline (a), engineering only, with a small adjustment so that the warehouse generator stays in the chapter. Out of the chapter: Token Passing, the growth of decision time, the evaluation protocol, PPO and the warm start, and "How standing still is read". Where each goes is D3 to D6 of the checklist, still open. The chapter is not changed yet.

### [A228] Implementation rewrite, session 1, the opening and The simulator (2026-12-09)
**Decided by the author.** Outline (a) with the warehouse generator kept, and "yes to all" for D3 to D9 of `implementation_rewrite/CHECKLIST_implementation.md`. Token Passing, the reasons for the growth of decision time and the evaluation protocol go to the Experiments, PPO and the warm start to the end of the Method, "How standing still is read" to the Storage rules. Logging is folded into correctness and reproducibility. The author asked if Token Passing is part of how the warehouses were made. Partly. The generator builds warehouses that meet the structural conditions of its guarantee (Appendix D) and a Token Passing sweep sets the load (Appendix E), the rules of the planner do not shape the warehouse. So the well-formedness sentence stays in the generator part when Token Passing moves.
**Done in `4.Implementation.tex`.** The opening says what the chapter gives, in the order of the sections. In *Parts and order of a step* conflict resolution is pointed to in words. "What is logged" is not a subsection any more, its text is at the end of *Correctness and reproducibility* with the wording kept, the label `sec:impl:logging` sits on that subsection (four references use it). Two text defects from before are fixed: the tail of a wrapped comment showed as "nothing else." at the end of the sentence on the parts of a step, and "replay.The backlog" had no space. `tools/sync_xrefs.py --build` was run, the thesis builds with no errors and no undefined references.
**Checked against the code.** The turns of a timestep (`training/env.py`), the streams of the orders, docks and put-away and the per-agent draw (`multi_agent_env.py`, `training/policy.py`). Not checked yet: the starting stock and warehouse streams, the hard-rule checks, the stage numbers against the loop figure.
**Open for the author.** The backlog sentence and the override flag sentence (checklist 1.4). Whether the reading of D2 is right (the generator stays, the sizes are said only in the setup).
**Not started.** 6.2 to 6.6 and the moves into the Experiments and the Method.
**Order of the chapter (same day, author said to use the best order).** I first left the sections in the old order and said so when asked. The order is now 6.1 The warehouse generator, 6.2 The simulator, 6.3 The controllers as built, 6.4 Training, 6.5 Evaluation, 6.6 Code and data. The simulator part names the warehouse streams and "once per warehouse" before a warehouse is made, so the generator, where it is first made, comes first. The opening names the parts in this order. `sync_xrefs.py --build` was run, the build has no errors and no undefined references. The distance table is said in the generator and in the parts of a step, one of them is to go in session 2.

### [A229] Implementation rewrite, session 2, the warehouse generator (2026-12-09)
**Where.** `4.Implementation.tex`, section 6.1 *The warehouse generator* and one clause in 6.2. Tagged `% [A229]`. Rows L015 to L025 of `implementation_rewrite/LEDGER_implementation.md`.
**Checked against** `instances/generator.py` (`_build_v2`, `v2_stacked_shape`, `_v2_stations_and_slots`, `fleet_defaults`) and `configs/fleet_16`. Matches: four rack rows a block and more blocks for a bigger fleet, the two-way cross lanes, the one-way main pair joined by the outer aisles, inner aisles stopping at lengths drawn from the seed, the links between aisles never next to a lane, every endpoint a leaf, $m$ parking leaves spread evenly over the rack faces left, the rest not built, one role a vertex. Four differences, fixed:
- *The loop.* The text said no leaf hangs from "this loop", but the loop was defined with the outer aisles and the leaves of docks and slots hang from them. Only the two one-way lanes (the main pair) carry no leaf. It now says the two lanes, and "every edge outside the two lanes is two-way".
- *Workstations.* The fleet configs have `workstations_per_section: 4`, groups of four neighbouring rack faces around a face drawn from the seed. The text said single faces drawn from the seed. The groups are what Appendix D calls a category of four workstations.
- *Docks.* The text said "does not always use one corner", the fleet configs use `dock_placement: left_wall`, the docks are spread along the left wall.
- *Size.* A sentence says the size follows from the number of agents and is given in the setup, so no value stands in the part (D2).
**Added (D3).** The sentence of the reference planner part that Token Passing promises to finish every task when the warehouse is well-formed and every generated warehouse is well-formed (Appendix D), wording kept, after the sentence that the generator checks well-formedness. This is the link between the generator and the planner that stays when the planner moves to the Experiments.
**One repeat cut.** The distance table was said in the generator part and in the parts of a step. 6.2 now says "the shortest distances built with the warehouse serve the whole run".
**A slip of mine, fixed.** A comment I added to the docks sentence swallowed the next sentence on the same line ("The parking vertices are rack faces too. Once the ...") until the build showed it. The comment is on its own line now.
**Not checked.** That every rack face is within four steps of a lane. The default `fleet_defaults` shape (two blocks, deeper with the fleet) is not the one the text describes, the thesis warehouses use the stacked shape through the `instance` sections of the configs, as the text says. The text does not say that two shapes exist. The build has no errors and no undefined references.

### [A230] Method 5.3.2, window and field of view, and the window figure (2026-12-11)
Chapter 5 revision brief (`~/Downloads/thesis_ch5_revision_brief.md`), item D1, discussed one point at a time with the author.
**Decided.** The Problem Formulation says only what a window covers (the part of the warehouse a decision covers) and never uses "field of view". The Method (5.3.2) defines the field of view first (every vertex within $d_{\mathrm{obs}}$ moves, Eq. `localsubgraph`), then the window as the area the controller decides for together with the field of view past its edge. For the decentralised controller the window is the field of view, for the section-based one the zone and the strip past its edge, for the centralised one the whole warehouse. They are not synonyms. The code computes the crowding over the field of view under every controller (`build_observation`, `occupancy_fraction(fleet, field_of_view, ...)`) and the network reads the window (`visible`), so the two differ for the other two controllers. The Method points back to the controllers subsection of the Problem Formulation and to `fig:controllers-example`.
**Also.** "The three views fit inside each other" is now "windows" in the Problem Formulation. The figure `controllers_window.png` ([A192]) is redrawn: (b) is the controller of the left zone, its zone solid and the strip past the zone edge hatched, the rest faded as in (c), and a fourth agent $a_4$ stands in the top right corner. The caption says "hatched strip", not "halo", since the halo is defined in the Method. Source `scripts/images/controllers_window.py`.
**D2 and E1 (same day).** 5.3 opening now says the environment gives the controller "the observation of each agent" (pointer to 5.3.2). 5.3.1 *The policy* is cut to what goes in and what comes out (observation in, a probability for each legal move out, a graph neural network, pointers to Figure `fig:network` and *The network*). The walk-through of vector, features, neighbour update and readout moved to the opening of 5.3.3 *The network*, which now defines "vector" at first use. The readout sentence said "joins all the lists", it now says it joins the vector of the agent's own vertex, a mean term and the crowding, as Eq. `readout` does. Built with no undefined references.
**#7 and #8 (same day).** The paragraph before Eq. `observation` now opens "The observation $o_i(t)$ of agent $a_i$ has three parts: its window, its target and its crowding", says only the window changes with the controller, and ties $\mathcal{W}_i(t)=\mathcal{G}^{(d_{\mathrm{obs}})}_i(t)$ for the decentralised controller. The per-controller list, the word halo and the crowding clause are cut there (D1 says them). Also dropped in the 5.3 opening: "a rule with many numbers in it, its weights. Training sets the weights." (author: it did not make sense). Built, no undefined references.
**#5b, #5c, #5d (same day).** The field of view is "every vertex within $d_{\mathrm{obs}}$ moves of the agent" (every edge costs 1), the sentence on open moves is replaced by "It also shows which of those vertices another agent stands on" (the view holds vertices and marks, not legal moves). Eq. `currenttarget` has four cases, serving before pickup, serving after pickup, free with an endpoint $v^{\mathrm{ep}}_i(t)$, otherwise the agent's own vertex, and the loose sentence is gone. The brief said three cases, there are four. Checked against `reward_function.current_target` (task goal, else the parking leaf if it has one, else its own vertex). $v^{\mathrm{ep}}_i(t)$ is local to the sentence, no notation row.
**5.3 structure and repeats (same day, author).** The heading *The three controllers* is gone, the three controllers are subsections 5.3.5 to 5.3.7. The opening of 5.3 no longer tells the order of choosing and is one paragraph ending in the pointer to the loop figure, the loop sentences say "graph environment" (figure box, caption). Third vertex feature: "whether the vertex has been claimed, that is, whether an agent that chose before this one will stand on it at the end of the step", and the decentralised text says no vertex is ever claimed so the feature is always no. 5.3.4 *How agents choose*: the group paragraph and the state sentence are cut, the group $\mathcal{A}_i(t)$ is defined in *What is learned*, where the credit uses it. Caption of the centralised figure left as it was. Open: the section-based and decentralised texts not yet read for repeats, the reason for zones.
**The policy and its figure (same day, author).** *The policy* stays its own subsection and is the overview. The policy is the whole rule (pass information, readout, score the moves, draw one move), the network is its learned part (the two blue steps), the readout has no weights. Figure `fig:network` stays in 5.3.1 with a walk-through in the words of the figure (vertex features, vertex vector, readout, agent vector), told once. The opening of *The network* is a roadmap only, the earlier walk-through there is cut. `agent_policy.tex` has a crowding arrow into the readout (eq. `readout`), the policy label moved to the left corner. The messages are not drawn. Environment and graph environment are kept as synonyms, "graph environment" is van Knippenberg et al.'s wording for an environment whose world is a graph ("arbitrarily large graph environments", checked in `papers/knippenberg21a.pdf`), the Problem Formulation defines the warehouse as the modelled physical system and the environment as the simulation that evolves it. Open: whether the Problem Formulation should say once that the environment is a graph environment.
**The opening of 5.3.2 and the window symbol (same day, author).** *What an agent sees* now opens with the observation and its three parts, says where each enters the policy of Figure `fig:network` (window and target as vertex features, crowding at the readout), and gives Eq. `observation` there, moved up from after the crowding. Both $\mathcal{W}_i(t)$ and $\mathcal{G}^{(d_{\mathrm{obs}})}_i(t)$ stay: $\mathcal{W}_i(t)$ is the window graph, equal to the field of view for the decentralised controller and containing it for the other two, one sentence after Eq. `localsubgraph` says so. History: at the last commit (`d1548a8`) the equation used $\mathcal{G}^{(d_{\mathrm{obs}})}_i(t)$ with the hedge "written for the field of view", which was true for the decentralised controller only, [A225] added $\mathcal{W}_i(t)$. The current target equation has four short cases (author chose the complete definition over the two-case version): serving before pickup, serving after pickup, free with an endpoint $v^{\mathrm{ep}}_i(t)$, free without.
**The window as a formula, one line per controller (same day, author).** The old Problem Formulation (commit `e7d68dc`) had the observation function $O_i(s_t)$ in three cases and "the three views fit inside each other", `[A225]` made the observation one object and left the windows in words only. Now: the sentence in 5.3.2 ties $\mathcal{W}_i(t)$ to the window of the Problem Formulation, and each controller states its window, centralised $\mathcal{W}_i(t)=G$, section-based $G[Y_q\cup H_q]$ (after Eq. `halo`), decentralised $\mathcal{G}^{(d_{\mathrm{obs}})}_i(t)$. The three-case observation function is not restored.
**5.3.1, 5.3.2 and the policy figure, final form of the day (author approved both).** The figure `agent_policy`: red agent, first arrow "window and target (vertex features)", crowding arrow into the readout, policy label top right, small arrow labels one size smaller and lifted, legend "fixed step" (also in `network_round` and `network_heads`). 5.3.1 gives each vector its role where it is introduced and says "The readout is fixed. It only joins vectors." 5.3.2 opens with the observation, three parts, Eq. `observation`, the mapping to the figure in one sentence, and the window paragraph is cut to the field of view, the window as the decided area plus the field of view past its edge (Figure 4.7), Eq. `localsubgraph` and the sentence on $\mathcal{W}_i(t)$. The per-controller sentences, the crowding clause and the first marks sentence are cut, the controller subsections give each window as a formula.
**5.3.2 reread and the crowding (same day, author).** Fixes: "five features" (my "five numbers" was wrong, the first feature is a one-hot), "moves" instead of "travel cost" in the Figure 5.5 text and caption, the claim set $\mathcal{V}_{\prec i}(t)$ defined at the third feature, the pickup time moved to the reward where the potential uses it. The window: pointer to Figure 4.7 in 5.3.1, 5.3.2 gives the symbol and "the smallest window is the field of view" before the field of view, which now leads straight into the target. The opening, the window and the field of view are one paragraph, the target and the features are one paragraph each, $v^{\mathrm{ep}}_i(t)$ is named before the equation. "The network works on numbers" is dropped. The crowding is one paragraph, the restated definition, the guard sentence and the comparison with CRAMP are cut, the reward and the Experiments already refer back to Eq. `congestion`. "Crowding feature" is now "crowding" in the Method, the Experiments, the Implementation, both notation files, Appendices G and I (the crowding is not one of the five vertex features). The maximum with 1 stays in the equation (the code has it).
**The vertex features as their own subsection, and the policy figure with a Write as features box (same day, author).** 5.3.3 *The vertex features* (new, label `sec:method:features`) sits between *What an agent sees* and *The network*, in three paragraphs: the first three features and the distance label (Knippenberg credited once), the relative label with its cap, the scaled label and the collected $f(v,t)$. Feature 3 (claimed vertices, $\mathcal{V}_{\prec i}(t)$ defined there) points to *How agents choose*. The vertex features are made from the window and the target (and the claim), they are not the window and the target. The figure `agent_policy`: entry arrow "observation", new fixed box Write as features inside the policy, "vertex features" on the arrow after it, Pass information renamed Update from neighbours. 5.3.1 follows the boxes, 5.3.2 opens with "What an agent sees is its observation". Not done, still to decide: the subsubsection title *How information passes* is left, the Figure 5.4 caption is left as the author said.
**5.3.3 *The vertex features*, reader pass (same day, author).** The subsection opens "The observation reaches the network as a row for each vertex of the window, its vertex features $f(v,t)$, made of five features". The three vertex-level features have short names where they are explained, *kind* (five numbers that are 0 or 1), *occupied*, *claimed*, and Eq. `features` only lists the names with the two labels, $f(v,t)=(\mathrm{kind}(v),\mathrm{occupied}_i,\mathrm{claimed}_i,\tilde\eta_i,\eta^{\mathrm{scaled}}_i)$. The "fourth" and "fifth" feature became "the first of the two" and "the second" (the first three are named, not numbered), the "nine numbers" sentence is cut (an implementation detail), the symbol $\mathcal{V}_{\prec i}(t)$ is defined at the claim mask in *How agents choose*, the orphan sentence on Figure 5.5 is folded into the distance label, "the three features describe the vertex itself" is now "the vertex and what stands or is planned on it". Left on purpose: the pointer to *How agents choose* for the claim, the unstated limit of the scaled label (#11, the Discussion has it), the eq. `features` stays because the notation tables name it.
**Still open in the brief (2026-12-11).** #9 to #12 (the five features, their two blocks, the scaled distance label, a table for f(v,t)), #6 (crowding and CRAMP), #1 (the opening recap of 5.3), the Terminology table entries (features, vertex vector, agent vector, readout, window).

### [A231] Method reader check, credit and zones (2026-12-13)
Reader check of Method 5.3.5 to the end, review `readability_review/review_credit_and_zones_2026-12-13.pdf`, groups 1 and 2 approved and applied (author). Tagged `% [A231]` in `4.Method.tex`.
**Learning, 1.1 to 1.6.** The objective is "what training aims for", the credit is what an agent trains on. The group is named per controller (whole fleet, the zone at the start of the step, the agent alone), checked against `training/env.py` (`team_mean`, `_groups`). A sentence says the credit is the team average only for the centralised controller, which removes the contradiction between "same objective" and "do not learn the same thing". The critic is introduced once, without the dead "So".
**Section-based controller, 2.1 to 2.7.** Reason for zones in the opening (author: a centralised window and its cost grow with the warehouse, a zone keeps them to one part when zones are added, agents in a zone still choose together). The halo is told once with `eq:halo` before the window and the policy equation (`eq:sectionpolicy` now after the window). The paragraph "not cut at the edge" is one sentence after the window. The halo is at least L wide as long as d_obs is at least L (stated, no values). "the comparison" is "the experiments".
**Notation.** The rows for the group and the credit say the whole fleet, the zone or the agent alone. "router" is "controller" in the two pooled readout rows (`2.Notation.tex`, `A.Notation.tex`).
**Open.** Items 3 to 6 of the check (dead "This", "first term" and shaping in the reward, the game and its tuple, the ending and "the lock", a table of the three controllers). Next free tag **A232**.

### [A232] Method reader check, round two: reward, game, ending, table of the controllers (2026-12-13)
Review `readability_review/review_reward_game_ending_2026-12-13.pdf`, approved by the author (with the table changes below) and applied after a check against the earlier Method. Tagged `% [A232]` in `4.Method.tex`. Backup before: scratchpad `4.Method.before_A232.tex`.
**Reward, 3.1 to 3.6.** Shaping is named at the first paragraph and the sentence on the reward of van Knippenberg is cut (it only said what the other work lacks). The progress term is named, the reason for the restart at each task comes before the rule, the dead "This" and "first term" are gone. `n_deliver`, `n_override`, `n_crowd` are named where first used. The van Knippenberg step costs sentence follows both costs. The detour argument is told as a delay of k steps, "rather than making an agent yield" is "It does not tell an agent to give way". The blocked indicator pointer to eq:blocked is words.
**Game, 4.1 to 4.4.** The eight parts are told in words, the tuple `eq:posg` comes last. The observation space is explained, the observation points to What an agent sees by its section. The stages of the transition rule are named. Each pair of controller and storage rule has a policy of its own.
**Ending, 5.1 to 5.3.** "A lock can form", RQ4 in words, a closing line (Implementation, then Experiments, the order of `main.tex`).
**Table `tab:controllers`, 6.1 (author).** Seven rows, bold first column with a rule after it, thick top and head rules, thin row rules, footnotesize. The row "Earlier moves as input" is not called "sees", because the moves of earlier agents are an input of the policy and not part of the observation (said in the game). The row "Window of the observation" ties the table to What an agent sees.
**Table rules (author, same day).** The vertical rule after the first column runs from the top rule to the bottom rule. Booktabs rules leave a gap in a vertical line at every row, so the table uses `\Xhline{1.2pt}` for the thick rules and `\hline` for the thin ones (makecell and array are in the preamble).
**Small wordings, 7.x.** "priority order", "The mean does not say", the pooled readout is named as the mean term of the readout, "always 0", "turns a clashing move into a wait".
**A slip found and fixed.** In the decentralised controller an `[A230]` comment sat in front of "Once the moves are chosen, the question", so those words were swallowed in the PDF and the sentence began "is what makes a move a good one". The bridge sentence is whole again.
**Open.** The Gilmer sentence in the centralised paragraph is kept (author not asked yet). The opening of the decentralised controller still starts with the arrows of the figure. ### [A235] Implementation 6.2, backlog and override sentences leave Correctness and reproducibility (2026-12-14)
Checklist item 1.4. Both sentences are measures, not reproducibility. The backlog sentence is cut because `app:repro:logged` already says the backlog is logged every timestep. The override sentence is added to `app:repro:logged` as "each time conflict resolution replaces an agent's move, the environment counts one override for that agent, and the episode row holds the override rate", checked against `overrides_by_agent` and `override_rate` in `multi_agent_env.py` and `training/callbacks.py`. The author said to apply it in the appendix.
### [A236] Implementation 6.2, the stream list and the hard rules are cut (2026-12-14)
Checklist item 1.5, after reading the Method. The hard rules cannot happen under the model (Problem Formulation: the rule always ends with no collision, Method: a swap never arises, a centralised agent is never overridden), so 6.2 no longer states them. The list of streams repeated the Problem Formulation (where the randomness is) and the Experiments (same seed, same warehouse, orders independent of stock). What stays is the per-agent action draw, seeded from episode seed, timestep and agent, and one sentence that the other draws have their own streams. "On any machine" is dropped, only replay on one machine is tested. `app:repro:checks` now says conflict resolution stops on a vertex clash and the storage state refuses an over-full shelf, and a swap is only tested.
### [A237] Discussion, new paragraph "The network was set once" (2026-12-14)
In "Choices that shape the results", after "The zones are fixed in advance". It says the network was set once and not searched, that its parts come from earlier work and that a wider network or another aggregation could change how far the learned controllers fall behind. It cites `you2020designspace` for the choices that fix a graph network. The author asked for it. The comparison with that paper stays in `thesis-progress/notes/network_vs_gnn_design_space.md` and is not in the thesis.
### [A238] Implementation 6.3, the network figure collapsed (2026-12-14)
The block diagram of [A179] repeated the three network figures of the Method and was too dense (the author, 2026-12-14). `scripts/images/architecture_network.tex` is now two levels like `fig:networkstack`. The top row has the three steps of the policy figure (Update from neighbours with 2 rounds, Readout, Score the moves with the heads on one line) with the sizes on the arrows. One round is opened below it (Read neighbour NBR, mean, Update UPD, each learned step Linear and ReLU, widths 9 then 32 in, 32 out). The old full diagram is kept as `architecture_network_full.tex`. Checked against `gnn_encoder.py` and `base_model.py`: nine numbers per vertex, two rounds of width 32, agent vector 33 or 65, every head Linear 32, ReLU, Linear 1, the own vector round the mean into UPD, the vertex vectors also reaching the move head. **Not drawn:** the message of the agent on the target ($\xi_w$), which the move head reads only with communication. The PDF is in `scripts/Images/` only, not in `thesis/Images/` and not in the chapter, waiting for the author.
**A238, later the same day.** The author found the collapsed two-level figure worse than the layers-of-neurons figure `architecture_network_neurons.tex` (the 9 inputs, two rounds of 32, the vertex vector, the readout of 33 or 65, three heads of 32 and one output each). That one is the candidate for the Implementation. Its labels are renamed to the Method's names, NBR and UPD (were phi and psi). It shows sizes only. The neighbour mean and the own vector into UPD are a label and not arrows, the Method figures carry the wiring. The collapsed version stays as `architecture_network.tex`, not used. Not yet in the chapter or in `thesis/Images/`.
### [A239] Implementation 6.3, two network figures with separate jobs (2026-12-14)
The author asked for the block diagram cut down, to sit beside the neuron figure. Picture 1, `architecture_network_neurons` (renamed NBR and UPD): how wide each part is, no wiring. Picture 2, new `scripts/images/architecture_network_inside.tex`: one round of Update from neighbours with what NBR reads ($2d$, own and neighbour's vector joined) and what UPD reads ($d+32$, with the own vector drawn round the mean), and the move head on one line (input $z_i \Vert h^{(L)}_w \Vert \xi_j$, Linear 32, ReLU, Linear 1). The wait and value heads are the same two layers on $z_i$ alone, said in the caption. Cut from the old diagram: the encoder and readout boxes and the three head rows. Checked against `gnn_encoder.py` and `base_model.py`: matches. The caption must say $d$ is 9 in round 1 and 32 in round 2, and that the message part exists only with communication. PDFs are in `scripts/Images/` only, not in `thesis/Images/` and not in the chapter, waiting for the author.
### [A240] The policy has a graph network and a feed-forward network, and the two-frame figure (2026-12-14)
**Method, three edits** (author, 2026-12-14). The opening of the chapter said "The policy is a graph neural network", and the policy paragraph said the policy "works on it with a graph neural network". Only Update from neighbours is a graph network. Score the moves is a small feed-forward network and the readout between them is fixed. Now: the policy has two learned parts, a graph neural network and a small feed-forward network (opening). The first learned part is a graph neural network (policy paragraph). At the end of the policy paragraph: Update from neighbours is the graph neural network, Score the moves is a small feed-forward network, and PPO trains the two together. Update from neighbours was already right (message passing after Gilmer, not the GCN of Kipf). "GCN" is not used for our network in any chapter, only in the project shorthand of `AGENTS.md`.
**Figure.** `scripts/images/architecture_network_two.tex`, output `scripts/Images/architecture_network_two.pdf`. Two frames, one level (every box a layer). Top, Update from neighbours (graph neural network, run at every vertex in view): features 9, Linear 2d to 32, ReLU, mean over neighbours, Linear d+32 to 32, ReLU, times 2, the own vector round the mean, vertex vectors 32. Between, the fixed readout with the crowding. Bottom, Score the moves (feed-forward network, run once for each move): $z_i$ (33 or 65), $h^{(L)}_w$ (32, straight from the vertex vectors) and the dashed $\xi_j$ (32, only with communication) joined, Linear 32, ReLU, Linear 1, move score. Checked against `gnn_encoder.py` and `base_model.py`: matches. The caption must say: $d$ is 9 in round 1 and 32 in round 2, $2d$ is the own and a neighbour's vector joined, the wait and value heads are the same two layers on $z_i$ alone, the dashed box exists only with communication. The two earlier figures `architecture_network_inside` and `architecture_network_neurons` are not used. Not yet in `thesis/Images/` or the chapter.
**A240, redrawn the same day** after the author's questions. The bottom frame now has all three heads, as in the Method's `fig:heads` (move head, wait head, value head, each one box Linear 32, ReLU, Linear 1), because Score the moves holds all three and the first drawing showed only the move head. The symbols $\xi_j$, $h_w$ and $z_i$ are replaced by the Method figure's words (agent vector, vertex vector of the target, message of the agent there). The action mask and softmax are not drawn, `fig:heads` shows them. PPO is not in the picture (it is the training method, the value head is its critic). Caption to add: the value estimate is used in training only, the move head runs once for each move and the wait and value heads once for each agent, the message box is dashed because it exists only with communication.
### [A241] Implementation 6.3, the network part is a table, no figure (2026-12-14)
After three rounds (the author's point that published network diagrams do not carry sizes): a figure shows structure and the Method's three figures already do, so a new one would copy them, and the new facts here are layers and sizes. `tab:impl:parts` is now four columns, part, layers, reads and gives (vertex features 9, NBR 18 then 64 to 32, UPD 41 then 64 to 32, agent vector 33 or 65, move head, wait and value head). The opening says NBR and UPD run at every vertex with shared weights, a head once for each agent and the move head once for each move, and that the widths and rounds were set once and not tuned (Appendix B). Sizes recomputed from `gnn_encoder.py` and `base_model.py`. None of the drawings of this part is in the chapter (`architecture_network_*` in `scripts/images`). Still open in this part: the sentence that no message is dropped (cap one less than the fleet) was not checked against the code.
### [A242] Implementation 6.3, the table is replaced by two figures without numbers (2026-12-14)
The author found the table of [A241] too much information and wanted pictures. Two figures, one for each learned part, in the style of the Method figures (blue learned, orange fixed), no numbers in them. `architecture_update` (NBR with Linear and ReLU, mean, UPD with Linear and ReLU, the own vector round the mean, times 2, `fig:impl:update`) and `architecture_heads` (move, wait and value head, each Linear, ReLU, Linear, the message input dashed, `fig:impl:heads`). Sources in `scripts/images`, PDFs in `scripts/Images` and copied to `thesis/Images`. The sizes are one sentence in the text (every layer 32 wide, features 9 numbers, each head ends in one number). Checked against `gnn_encoder.py` and `base_model.py`. The five earlier drawings and the table are not used. Still open: the sentence in the padding paragraph that no message is dropped.
Next free tag **A243**.

### [A233] Method network flow: figures, head names, summary (2026-12-14)
Review `readability_review/review_network_flow_2026-12-11.pdf` (version 5) was replaced by a tmp copy of the Method that the author read and changed, `Chapters/4.Method_tmp.tex`. It was merged onto the current Method (the tmp copy was older than the `[A232]` edits, so from The centralised controller on the text of `4.Method.tex` was kept and only the wording of the summary was applied again), then applied. Tagged `% [A233]` in `4.Method.tex`. Backups before: scratchpad `4.Method.before_A233.tex`, `A.Notation.before_A233.tex`, `4.Implementation.before_A233.tex`.
**Rule for the figures of the network (author).** Steps are boxes and the data passed between them are arrow labels. The vertex features are data, not a step.
**1.1 The policy paragraph.** The policy starts by writing the observation as vertex features and then has three steps (update, readout, score). The paragraph is split in two and the clause on the extra summary is left to the readout.
**1.2 The network.** The opening says what goes in and out of the two steps. The faded copy of the policy figure is not used.
**1.3 Figures of the network.** Figure `fig:network` has no Vertex features box. The observation arrow stops at the policy frame and a new arrow, vertex features, goes on to Update from neighbours (the author's idea). `fig:networkstack` (new) opens the box Update from neighbours into rounds and one round into Read neighbour (NBR), mean and Update (UPD). The idea of a dashed zoom from one layer of a stack is credited to You, Ying and Leskovec (2020), `you2020designspace` in `references.bib`. It replaces the round figure and the toy figure. `fig:messages` (new) shows a message from the vertex vector of the sender to the summary of the receiver. `fig:heads` is redrawn as the box Score the moves opened. The figures `network_round`, `network_heads`, `network_focus` and `network_update_io` are not used any more.
**1.4 Comparisons with other work.** The formula by formula paragraphs of Gilmer, Kipf and Pham are two short paragraphs on what is borrowed and why it differs (mean instead of sum, no edge features, both directions, learned weights, one round of messages). The old text is kept as comments.
**1.5 Words.** "Summary" replaces "mean term" everywhere (policy, readout, the three controllers, the row in `tab:controllers`, the Implementation table, `tab:notation`). This replaces the A232 7.x wording "the pooled readout is named as the mean term". The move head, the wait head and the value head are named in the text (the `SCORE` equation is unchanged). The subscript r is explained, the new vector of one round is the own vector of the next, after the first round the row of features has become a vector. "Switched on" is "Only the decentralised controller uses messages".
**1.6 Priority order.** One sentence says why a_2 chooses first, the order is the random ranking of the Problem Formulation.
**1.7 Claim mask.** `claim_mask_cases.png` is one scene for a_1 choosing after a_2 and before a_3, the order of the example. It replaces the three panels of `claim_mask.png` in the Method. The zones and the halo are in the Problem Formulation figure of the three controllers, and the halo sentence points there. `controller_section` and `controller_decentral` have their labels moved off the arrows.
**1.8 Housekeeping.** The nine PDFs in `scripts/images` are deleted (outputs live in `scripts/Images`, approved figures in `thesis/Images`). `claim_mask.py cases` writes only the new image. Environment for the figure scripts is `~/.venvs/rl`.
**Open.** The paragraph on the claim mask could lose the sentence that repeats the equation. The three unused figures `network_round.pdf`, `network_heads.pdf` and `claim_mask.png` are deleted from `thesis/Images` (2026-12-14, still in git). ### [A235] Implementation 6.2, backlog and override sentences leave Correctness and reproducibility (2026-12-14)
Checklist item 1.4. Both sentences are measures, not reproducibility. The backlog sentence is cut because `app:repro:logged` already says the backlog is logged every timestep. The override sentence is added to `app:repro:logged` as "each time conflict resolution replaces an agent's move, the environment counts one override for that agent, and the episode row holds the override rate", checked against `overrides_by_agent` and `override_rate` in `multi_agent_env.py` and `training/callbacks.py`. The author said to apply it in the appendix.
### [A236] Implementation 6.2, the stream list and the hard rules are cut (2026-12-14)
Checklist item 1.5, after reading the Method. The hard rules cannot happen under the model (Problem Formulation: the rule always ends with no collision, Method: a swap never arises, a centralised agent is never overridden), so 6.2 no longer states them. The list of streams repeated the Problem Formulation (where the randomness is) and the Experiments (same seed, same warehouse, orders independent of stock). What stays is the per-agent action draw, seeded from episode seed, timestep and agent, and one sentence that the other draws have their own streams. "On any machine" is dropped, only replay on one machine is tested. `app:repro:checks` now says conflict resolution stops on a vertex clash and the storage state refuses an over-full shelf, and a swap is only tested.
### [A237] Discussion, new paragraph "The network was set once" (2026-12-14)
In "Choices that shape the results", after "The zones are fixed in advance". It says the network was set once and not searched, that its parts come from earlier work and that a wider network or another aggregation could change how far the learned controllers fall behind. It cites `you2020designspace` for the choices that fix a graph network. The author asked for it. The comparison with that paper stays in `thesis-progress/notes/network_vs_gnn_design_space.md` and is not in the thesis.
### [A238] Implementation 6.3, the network figure: the own-vector arrow (2026-12-14)
`scripts/images/architecture_network.tex` (the block diagram of [A179], cut from the chapter in [A209]) did not draw the vertex's own vector going into UPD, though UPD reads $d+32$ numbers. An arrow from before the first Linear to UPD is added. Checked against `gnn_encoder.py` and `base_model.py`: widths 9, 32, the readout (own vertex, message mean and pooled mean dashed because they are switched, crowding), the three heads of width 32 and the softmax over the wait and move scores. **Still open in the figure:** the move head's input $h_w$ and $\xi_w$ are named but have no arrow from the vertex vectors and the message mean. The new PDF is in `scripts/Images/` only. It is not in `thesis/Images/` and not in the chapter, waiting for the author.
**A238, later the same day.** The author found the collapsed two-level figure worse than the layers-of-neurons figure `architecture_network_neurons.tex` (the 9 inputs, two rounds of 32, the vertex vector, the readout of 33 or 65, three heads of 32 and one output each). That one is the candidate for the Implementation. Its labels are renamed to the Method's names, NBR and UPD (were phi and psi). It shows sizes only. The neighbour mean and the own vector into UPD are a label and not arrows, the Method figures carry the wiring. The collapsed version stays as `architecture_network.tex`, not used. Not yet in the chapter or in `thesis/Images/`.
### [A239] Implementation 6.3, two network figures with separate jobs (2026-12-14)
The author asked for the block diagram cut down, to sit beside the neuron figure. Picture 1, `architecture_network_neurons` (renamed NBR and UPD): how wide each part is, no wiring. Picture 2, new `scripts/images/architecture_network_inside.tex`: one round of Update from neighbours with what NBR reads ($2d$, own and neighbour's vector joined) and what UPD reads ($d+32$, with the own vector drawn round the mean), and the move head on one line (input $z_i \Vert h^{(L)}_w \Vert \xi_j$, Linear 32, ReLU, Linear 1). The wait and value heads are the same two layers on $z_i$ alone, said in the caption. Cut from the old diagram: the encoder and readout boxes and the three head rows. Checked against `gnn_encoder.py` and `base_model.py`: matches. The caption must say $d$ is 9 in round 1 and 32 in round 2, and that the message part exists only with communication. PDFs are in `scripts/Images/` only, not in `thesis/Images/` and not in the chapter, waiting for the author.
### [A240] The policy has a graph network and a feed-forward network, and the two-frame figure (2026-12-14)
**Method, three edits** (author, 2026-12-14). The opening of the chapter said "The policy is a graph neural network", and the policy paragraph said the policy "works on it with a graph neural network". Only Update from neighbours is a graph network. Score the moves is a small feed-forward network and the readout between them is fixed. Now: the policy has two learned parts, a graph neural network and a small feed-forward network (opening). The first learned part is a graph neural network (policy paragraph). At the end of the policy paragraph: Update from neighbours is the graph neural network, Score the moves is a small feed-forward network, and PPO trains the two together. Update from neighbours was already right (message passing after Gilmer, not the GCN of Kipf). "GCN" is not used for our network in any chapter, only in the project shorthand of `AGENTS.md`.
**Figure.** `scripts/images/architecture_network_two.tex`, output `scripts/Images/architecture_network_two.pdf`. Two frames, one level (every box a layer). Top, Update from neighbours (graph neural network, run at every vertex in view): features 9, Linear 2d to 32, ReLU, mean over neighbours, Linear d+32 to 32, ReLU, times 2, the own vector round the mean, vertex vectors 32. Between, the fixed readout with the crowding. Bottom, Score the moves (feed-forward network, run once for each move): $z_i$ (33 or 65), $h^{(L)}_w$ (32, straight from the vertex vectors) and the dashed $\xi_j$ (32, only with communication) joined, Linear 32, ReLU, Linear 1, move score. Checked against `gnn_encoder.py` and `base_model.py`: matches. The caption must say: $d$ is 9 in round 1 and 32 in round 2, $2d$ is the own and a neighbour's vector joined, the wait and value heads are the same two layers on $z_i$ alone, the dashed box exists only with communication. The two earlier figures `architecture_network_inside` and `architecture_network_neurons` are not used. Not yet in `thesis/Images/` or the chapter.
**A240, redrawn the same day** after the author's questions. The bottom frame now has all three heads, as in the Method's `fig:heads` (move head, wait head, value head, each one box Linear 32, ReLU, Linear 1), because Score the moves holds all three and the first drawing showed only the move head. The symbols $\xi_j$, $h_w$ and $z_i$ are replaced by the Method figure's words (agent vector, vertex vector of the target, message of the agent there). The action mask and softmax are not drawn, `fig:heads` shows them. PPO is not in the picture (it is the training method, the value head is its critic). Caption to add: the value estimate is used in training only, the move head runs once for each move and the wait and value heads once for each agent, the message box is dashed because it exists only with communication.
### [A241] Implementation 6.3, the network part is a table, no figure (2026-12-14)
After three rounds (the author's point that published network diagrams do not carry sizes): a figure shows structure and the Method's three figures already do, so a new one would copy them, and the new facts here are layers and sizes. `tab:impl:parts` is now four columns, part, layers, reads and gives (vertex features 9, NBR 18 then 64 to 32, UPD 41 then 64 to 32, agent vector 33 or 65, move head, wait and value head). The opening says NBR and UPD run at every vertex with shared weights, a head once for each agent and the move head once for each move, and that the widths and rounds were set once and not tuned (Appendix B). Sizes recomputed from `gnn_encoder.py` and `base_model.py`. None of the drawings of this part is in the chapter (`architecture_network_*` in `scripts/images`). Still open in this part: the sentence that no message is dropped (cap one less than the fleet) was not checked against the code.
### [A242] Implementation 6.3, the table is replaced by two figures without numbers (2026-12-14)
The author found the table of [A241] too much information and wanted pictures. Two figures, one for each learned part, in the style of the Method figures (blue learned, orange fixed), no numbers in them. `architecture_update` (NBR with Linear and ReLU, mean, UPD with Linear and ReLU, the own vector round the mean, times 2, `fig:impl:update`) and `architecture_heads` (move, wait and value head, each Linear, ReLU, Linear, the message input dashed, `fig:impl:heads`). Sources in `scripts/images`, PDFs in `scripts/Images` and copied to `thesis/Images`. The sizes are one sentence in the text (every layer 32 wide, features 9 numbers, each head ends in one number). Checked against `gnn_encoder.py` and `base_model.py`. The five earlier drawings and the table are not used. Still open: the sentence in the padding paragraph that no message is dropped.
Next free tag **A243**.

### [A234] Method, What a step costs: a table of the four charges (2026-12-14)
The subsection was heavy, four definitions and three arguments before the reward equation. A table, `tab:stepcosts`, now gives each charge (move, wait, override, crowding) with its weight, when it is charged, who can pay it and what it teaches. Symbols only, the values stay in the Experiments. The paragraphs keep every reason and the wording: van Knippenberg and the blocked time, why there is no collision penalty and why a centralised agent never pays the override, the detour argument, the crowding charge. The two opening paragraphs that defined the move and wait costs and the sentence on who pays the override are in the table. Tagged `% [A234]` in `4.Method.tex`. Backup before: scratchpad `4.Method.before_A234.tex`.
**A slip fixed.** The `[A232] 3.6` comment sat in the middle of the last sentence of the crowding paragraph, so the PDF read "the charge of the next step. best, and that is accepted". The tag is at the end of the sentence.
### [A235] Implementation 6.2, backlog and override sentences leave Correctness and reproducibility (2026-12-14)
Checklist item 1.4. Both sentences are measures, not reproducibility. The backlog sentence is cut because `app:repro:logged` already says the backlog is logged every timestep. The override sentence is added to `app:repro:logged` as "each time conflict resolution replaces an agent's move, the environment counts one override for that agent, and the episode row holds the override rate", checked against `overrides_by_agent` and `override_rate` in `multi_agent_env.py` and `training/callbacks.py`. The author said to apply it in the appendix.
### [A236] Implementation 6.2, the stream list and the hard rules are cut (2026-12-14)
Checklist item 1.5, after reading the Method. The hard rules cannot happen under the model (Problem Formulation: the rule always ends with no collision, Method: a swap never arises, a centralised agent is never overridden), so 6.2 no longer states them. The list of streams repeated the Problem Formulation (where the randomness is) and the Experiments (same seed, same warehouse, orders independent of stock). What stays is the per-agent action draw, seeded from episode seed, timestep and agent, and one sentence that the other draws have their own streams. "On any machine" is dropped, only replay on one machine is tested. `app:repro:checks` now says conflict resolution stops on a vertex clash and the storage state refuses an over-full shelf, and a swap is only tested.
### [A237] Discussion, new paragraph "The network was set once" (2026-12-14)
In "Choices that shape the results", after "The zones are fixed in advance". It says the network was set once and not searched, that its parts come from earlier work and that a wider network or another aggregation could change how far the learned controllers fall behind. It cites `you2020designspace` for the choices that fix a graph network. The author asked for it. The comparison with that paper stays in `thesis-progress/notes/network_vs_gnn_design_space.md` and is not in the thesis.
### [A238] Implementation 6.3, the network figure: the own-vector arrow (2026-12-14)
`scripts/images/architecture_network.tex` (the block diagram of [A179], cut from the chapter in [A209]) did not draw the vertex's own vector going into UPD, though UPD reads $d+32$ numbers. An arrow from before the first Linear to UPD is added. Checked against `gnn_encoder.py` and `base_model.py`: widths 9, 32, the readout (own vertex, message mean and pooled mean dashed because they are switched, crowding), the three heads of width 32 and the softmax over the wait and move scores. **Still open in the figure:** the move head's input $h_w$ and $\xi_w$ are named but have no arrow from the vertex vectors and the message mean. The new PDF is in `scripts/Images/` only. It is not in `thesis/Images/` and not in the chapter, waiting for the author.
**A238, later the same day.** The author found the collapsed two-level figure worse than the layers-of-neurons figure `architecture_network_neurons.tex` (the 9 inputs, two rounds of 32, the vertex vector, the readout of 33 or 65, three heads of 32 and one output each). That one is the candidate for the Implementation. Its labels are renamed to the Method's names, NBR and UPD (were phi and psi). It shows sizes only. The neighbour mean and the own vector into UPD are a label and not arrows, the Method figures carry the wiring. The collapsed version stays as `architecture_network.tex`, not used. Not yet in the chapter or in `thesis/Images/`.
### [A239] Implementation 6.3, two network figures with separate jobs (2026-12-14)
The author asked for the block diagram cut down, to sit beside the neuron figure. Picture 1, `architecture_network_neurons` (renamed NBR and UPD): how wide each part is, no wiring. Picture 2, new `scripts/images/architecture_network_inside.tex`: one round of Update from neighbours with what NBR reads ($2d$, own and neighbour's vector joined) and what UPD reads ($d+32$, with the own vector drawn round the mean), and the move head on one line (input $z_i \Vert h^{(L)}_w \Vert \xi_j$, Linear 32, ReLU, Linear 1). The wait and value heads are the same two layers on $z_i$ alone, said in the caption. Cut from the old diagram: the encoder and readout boxes and the three head rows. Checked against `gnn_encoder.py` and `base_model.py`: matches. The caption must say $d$ is 9 in round 1 and 32 in round 2, and that the message part exists only with communication. PDFs are in `scripts/Images/` only, not in `thesis/Images/` and not in the chapter, waiting for the author.
### [A240] The policy has a graph network and a feed-forward network, and the two-frame figure (2026-12-14)
**Method, three edits** (author, 2026-12-14). The opening of the chapter said "The policy is a graph neural network", and the policy paragraph said the policy "works on it with a graph neural network". Only Update from neighbours is a graph network. Score the moves is a small feed-forward network and the readout between them is fixed. Now: the policy has two learned parts, a graph neural network and a small feed-forward network (opening). The first learned part is a graph neural network (policy paragraph). At the end of the policy paragraph: Update from neighbours is the graph neural network, Score the moves is a small feed-forward network, and PPO trains the two together. Update from neighbours was already right (message passing after Gilmer, not the GCN of Kipf). "GCN" is not used for our network in any chapter, only in the project shorthand of `AGENTS.md`.
**Figure.** `scripts/images/architecture_network_two.tex`, output `scripts/Images/architecture_network_two.pdf`. Two frames, one level (every box a layer). Top, Update from neighbours (graph neural network, run at every vertex in view): features 9, Linear 2d to 32, ReLU, mean over neighbours, Linear d+32 to 32, ReLU, times 2, the own vector round the mean, vertex vectors 32. Between, the fixed readout with the crowding. Bottom, Score the moves (feed-forward network, run once for each move): $z_i$ (33 or 65), $h^{(L)}_w$ (32, straight from the vertex vectors) and the dashed $\xi_j$ (32, only with communication) joined, Linear 32, ReLU, Linear 1, move score. Checked against `gnn_encoder.py` and `base_model.py`: matches. The caption must say: $d$ is 9 in round 1 and 32 in round 2, $2d$ is the own and a neighbour's vector joined, the wait and value heads are the same two layers on $z_i$ alone, the dashed box exists only with communication. The two earlier figures `architecture_network_inside` and `architecture_network_neurons` are not used. Not yet in `thesis/Images/` or the chapter.
**A240, redrawn the same day** after the author's questions. The bottom frame now has all three heads, as in the Method's `fig:heads` (move head, wait head, value head, each one box Linear 32, ReLU, Linear 1), because Score the moves holds all three and the first drawing showed only the move head. The symbols $\xi_j$, $h_w$ and $z_i$ are replaced by the Method figure's words (agent vector, vertex vector of the target, message of the agent there). The action mask and softmax are not drawn, `fig:heads` shows them. PPO is not in the picture (it is the training method, the value head is its critic). Caption to add: the value estimate is used in training only, the move head runs once for each move and the wait and value heads once for each agent, the message box is dashed because it exists only with communication.
### [A241] Implementation 6.3, the network part is a table, no figure (2026-12-14)
After three rounds (the author's point that published network diagrams do not carry sizes): a figure shows structure and the Method's three figures already do, so a new one would copy them, and the new facts here are layers and sizes. `tab:impl:parts` is now four columns, part, layers, reads and gives (vertex features 9, NBR 18 then 64 to 32, UPD 41 then 64 to 32, agent vector 33 or 65, move head, wait and value head). The opening says NBR and UPD run at every vertex with shared weights, a head once for each agent and the move head once for each move, and that the widths and rounds were set once and not tuned (Appendix B). Sizes recomputed from `gnn_encoder.py` and `base_model.py`. None of the drawings of this part is in the chapter (`architecture_network_*` in `scripts/images`). Still open in this part: the sentence that no message is dropped (cap one less than the fleet) was not checked against the code.
### [A242] Implementation 6.3, the table is replaced by two figures without numbers (2026-12-14)
The author found the table of [A241] too much information and wanted pictures. Two figures, one for each learned part, in the style of the Method figures (blue learned, orange fixed), no numbers in them. `architecture_update` (NBR with Linear and ReLU, mean, UPD with Linear and ReLU, the own vector round the mean, times 2, `fig:impl:update`) and `architecture_heads` (move, wait and value head, each Linear, ReLU, Linear, the message input dashed, `fig:impl:heads`). Sources in `scripts/images`, PDFs in `scripts/Images` and copied to `thesis/Images`. The sizes are one sentence in the text (every layer 32 wide, features 9 numbers, each head ends in one number). Checked against `gnn_encoder.py` and `base_model.py`. The five earlier drawings and the table are not used. Still open: the sentence in the padding paragraph that no message is dropped.
### [A243] Introduction, new MAPD and SLAP paragraphs, the coupling paragraph and the research questions (2026-12-14)
From the red-comment review "Notes from ll" (an older PDF build, so its section numbers and most of its structure table are stale and were not applied). Five changes in `2.Introduction.tex`, all proposed line for line in chat and approved by the author.
**1. The overclaim.** "In practice every robot now goes to the same few aisles ... So neither layer can be planned well on its own" read as a result. The Discussion says demand storage did shorten orders through shorter trips, so the example was not what was found. It is now a question ("But every robot may then go ...", "Whether this happens is what the study asks").
**2. Two new paragraphs.** The transport layer as a MAPD problem and the storage layer as a SLAP, each with what it decides, that it is NP-hard, and that it has mostly been tested alone. The NP-hard claim for MAPF cites `ma2022graph_based_mapf_review`, as the Background does. **The SLAP NP-hard claim has no citation yet.** The author says every SLAP article states it, the source still has to be chosen and a `\citep` added.
**3. The coupling paragraph.** After "Earlier work", it says the link between the layers is the new part and why the joint problem is harder.
**4. The research questions** are open ("how much", "how") and each names the measure its results use. RQ1 and RQ2 ask about service time. RQ3 asks how the served share of a learned controller changes when it moves to a larger or smaller warehouse than it trained at (was "Can ... be used"). RQ4 asks about the served share with and without messages. One sentence under the list says service time is compared where a fleet keeps up and the served share where it falls behind. This was needed because the learned controllers fall behind at 16 agents, so the gain test only works for Token Passing.
**5. Rejected from the review.** The RQ3 rewrite about the ranking of controllers and storage rules, "completed orders" in RQ2, defining "serve more" in the Problem Formulation (the Experiments define the served share, [A96], on purpose, [A179]), and moving the conflict-resolution algorithm out of the Problem Formulation (would undo [A184]).
**Open, for the next agent.** (a) Revalidate all of this and say whether you agree. (b) The author asked whether RQ4 should also cover blocked time $W_T$ (behaviour). Not done, because the RQ4 results, hypothesis and Conclusion use served share only, so it needs a check that $W_T$ was recorded with and without messages and a new results paragraph. (c) The Experiments hypotheses, "Mapping questions to comparisons" and the Conclusion were not reread against the new wording. (d) Still open from the review: Background example and the fixed and demand term mapping, the notation block in Agents and collisions, a read-only duplication audit.
### [A244] Problem Formulation, positions are called vertices where a symbol follows (2026-12-14)
The author (a teacher's point): the Warehouse section never said that the positions are the vertices of $G$, and Agents and collisions kept saying "position" for $\ell_i(t)$, $v$ and $N^{+}(v)$, so the reader had no explicit link to the graph. The Warehouse section now says "Its vertices $V$ are the positions, and an edge $(v,w)$ is a move from vertex $v$ to vertex $w$". In Agents and collisions "position" became "vertex" in six places (stands on one vertex, the vertex of agent $a_i$, an agent at vertex $v$, the vertices one move away, end a step on the same vertex). "Position" stays as the plain word where no symbol follows (aisle position, positions in the Warehouse section).
**Open, found while checking.** The conflict resolution also stops circles of three or more agents, which break neither the vertex rule nor the swap rule. The text says "a swap is the shortest such circle" but never states the circle as a limit. Proposed: one sentence after the swap rule. Not applied, and not compared with the code.

### [A245] Experiments reader check (2026-12-14)
Review `readability_review/review_experiments_v2_2026-12-14.pdf` (its text says A244, the tag was taken meanwhile by the Problem Formulation entry), approved by the author and applied. Tagged `% [A245]` at the end of the line in `5.Experiments.tex` and two lines of `5.Discussion.tex`. Backups before: scratchpad `5.Experiments.before_A244.tex`, `5.Discussion.before_A244.tex`, `3.ProblemFormulation.before_A244.tex`.
**Opening and factors (1.x, 8.1).** One bridge sentence, the claim "every value has a source" is cut (it was said three times). The Token Passing paragraph is split in two, the dead "Its" has its owner, the table of the controllers is cited. The factor table says "its load (set below)". The opening says how much, in the words of the new RQs.
**Setup (2.x).** Forward pointer to the gain test gone. The workstation-per-line sentence is plain. The warm-up and the 10 000 steps are said once, at the warm-up paragraph. The load factor 0.6 is named so it is not confused with 0.6 order lines per step. The 46-line training paragraph is five short paragraphs with headings. The early-run sentence (stops of 94 and 223 steps, no source) is cut (author), the reason that a stop makes a jam cheaper stays.
**Measures (3.x).** The dead "It", "Both" and "therefore" are fixed, the overridden and chosen split follows the equation of $W_T$, the crowding example is cut, the decision-time text says which steps are timed (last 1000 of 3000) so it agrees with `eq:runtime`. A new paragraph defines lost units in the setup. `tab:measures` has rows for throughput and orders per step, the backlog, and lost units, stalls and locks. "This thesis" is gone from it. The source of $\bar\zeta_T$ is the order form of the service time of Ma et al. with orders as in Krnjaic et al.
**Judging (4.x, 8.2, 8.3).** The keep-up check is told once (the two repeated paragraphs and the third "credited with older tasks" sentence are cut, the worked examples stay). The gain test opens with what is done, the reason (the networks are simple and were set once, author) is one sentence. Stalls point to Appendix J (`app:results:tests`) and the lock paragraphs moved unchanged from the Results to the setup, after Stalls. The mapping uses the wording of [A243] for RQ1, RQ3 and RQ4.
**Results (5.x, 6.x).** New first subsection Token Passing (the Token Passing paragraphs of RQ1 and RQ2, Table `tab:exp:rq1` with a shorter caption, `tp_fleet.png` now cited, label `fig:exp:tp`, was `fig:exp:rq4`). The 2.9 per cent at 8 agents (read against the demand-storage time) is replaced by "4.6 steps slower". The table has one number, checked with `t2/tp.py`: -1.95 per cent [-3.94, 0.05] of the fixed time, -4.6 steps [-9.4, 0.1]. Locks get their own heading and "rare" says "except for the decentralised controller under fixed storage". The lost units paragraph in the Results no longer defines the measure. Training time gives the hours of Appendix H. The GPU and CPU caveat is in the text, the reason for 128 agents is said (largest fleet whose decision time could be measured in reasonable time), the chapter ends with a bridge to the Discussion. The hypotheses for RQ3 and RQ4 use the served share.
**Discussion (7.1, 7.2).** "The network was set once" says a network that is too simple may be why messages help only a little (a possible reason, not tested). "Why adaptation helps" says an order gains more than a pick because it also waits for its last line and its shipment (not measured, the reason comes from the definition of the order service time).
**Not applied, open.** (a) The Problem Formulation still poses the `argmin` over the nine pairs (`eq:decisionproblem`), and Appendix H (`app:cal:checkpoint`) cites that equation as the rule that picks the best pair. Changing the equation also needs a new sentence there. Waits for the author. The Experiments now say the pairs are not ranked. (b) `5.Discussion.tex:54` says why the agents wait was "not traced" but the Results show the position traces. Needs the author's wording. (c) The traces paragraph in RQ3 has no conclusion and no pointer to where the traces are recorded. (d) RQ4 and blocked time (A243 open item b). (e) The idea of timing one episode with a CRAMP-size network is not in the text. (f) The Conclusion was not reread against the new RQs.
**Later the same day, the argmin is gone (author).** The `argmin` display `eq:decisionproblem` and its sentence "Formally, the problem is to find, among the nine pairs…" are deleted from the Problem Formulation (nothing added). The dangling "The expectation is over the order stream and the seeds" is deleted with it. Appendix H (`app:cal:checkpoint`) no longer says the checkpoint is chosen by "the rule that picks the best pair". Its next sentences already give the real rule. The label `eq:decisionproblem` no longer exists (only the old `C.ModelDetailsV1` appendix file still defines one, not used). Open item (a) above is closed. Tagged `% [A245]`, backup `3.ProblemFormulation.before_A244.tex` in the scratchpad.

### [A246] The network section is shorter and reads in one line, the comparisons and the engineering moved out (author, 2026-12-15)
Review `notes/network_readout_decisions_2026-12-15.md` (the full log, sections 1 to 18) and `notes/gnn_primer_node_edge_graph.md`. Worked in tmp copies and applied to the chapters the same day, the old files are in `thesis-progress/archive/temp/before_A246_2026-12-15/`. The tmp copies are deleted.

**Why.** The section from The network to How agents choose was about 1 960 words and told the parts three times. It mixed reasons, formulas, engineering, comparisons and training, and it used more than twenty names close together. It also called the join of the own vertex and the crowding a readout, which in Gilmer's and the Distill sense reduces all vertices to one vector.

**What changed.**
- **Opening** of The network is one paragraph (about 1 590 words in the section now). PPO is left to Learning, the sentence on how the error reaches a message's sender moved there with its wording.
- **Terms.** The step Agent vector forms the agent vector $z_i$. "Readout" is kept for the pooled mean only. The three means are named, neighbour mean, message mean and pooled mean. "Layer" replaces "round" for message passing (Method, Background, Implementation, notation tables, Appendix B and H). The word "reach" is new, the number of steps an embedding can still change, and a window can be larger than the reach. The layer equation says "in the window", it said "in the field of view".
- **Reasons added.** Why the own vertex is read (every move leaves from it, and the features do not mark which vertex is the agent's own because `occupied` means another agent). Why a move is scored from its own vertex (one vector for the whole window is the same whatever order the exits are in). The pooled mean says that a part is busy and not where. The value head reads the same agent vector so the critic sees only what the policy sees (A13).
- **New heading** The agent vector, so the sections follow the three boxes of the policy figure. New figure `fig:reach` (`scripts/images/update_reach.py`) for the example of Update from neighbours, it replaces two pointers to the observation figure.
- **Comparisons moved to the Discussion**, Relation to earlier work, wording kept. The network against van Knippenberg et al. (DQN against PPO, penalised wait against the mask, one output layer against a score per move, collisions, step costs, and the graph convolution of Kipf) and the messages against Pham et al. The comparison with the mask is said once in the Method (the mask follows PRIMAL).
- **Engineering moved to the Implementation.** The slots, their order and the minus infinity. The Method now defines $\mathcal{U}_i$ and $d_{\max}$ where eq:mask uses them, they were only in the notation table. One sentence on the form of the small networks (one linear layer and a ReLU, heads with one hidden layer of 32). The two Implementation figures of the network are cut, they redrew the Method figures (`fig:networkstack`, `fig:heads`), and the text points to those.
- **Credit** to van Knippenberg et al. and PRIMAL is the last sentence of the opening, and now says the local view keeps the input the same size for the decentralised controller only.
- **Figures** `agent_policy.pdf` (box Agent vector, embeddings, learned part and fixed part), `network_stack.pdf` (Layer) and `update_reach.png` copied to `thesis/Images`.

**Decisions.** The mask stays in the Method, the rule belongs to the model and only the mechanism is engineering. Messages keep their place between Update from neighbours and the agent vector. "Update from neighbours" keeps its name, "message passing" would clash with the messages between agents. The rename of Related Work to Background and Related Work was not made.

**Open.**
(a) Why $L = 2$ has no reason in the thesis (Appendix H, TODO B2). The pilot with $L = 4$ came out worse, one run, the result is not in Appendix H yet.
(b) Done later on 2026-12-15. The Discussion paragraph "What the network can use of what it sees" (window against reach, the pooled mean has no place) is in `5.Discussion.tex` after "What the controllers know of each other's moves", without the sentence on the pilot with four layers.
(c) "Relation to earlier work" is one long paragraph, each paper could have its own heading. The Pham comparisons left in Messages and the memory paragraph are candidates to move.
(d) A van Knippenberg claim that they pool the graph cannot be confirmed from the paper, so it is not in the text.
(e) The `gnn_encoder.py` docstring (pooling TBD, readout), the config name `num_rounds`, and the box names in `scripts/images/agent_policy.tex` still use the old words in the code and the sources.

### [A247] Descriptions of other work moved to Related Work, Background and Related Work is one chapter (author, 2026-12-15)
Scan of the chapters and appendices for passages that describe or compare other work (note `notes/network_readout_decisions_2026-12-15.md`, section 20). Rule used: a credit stays where the idea is used, a description of what a paper did goes to Related Work, a difference between a paper and the thesis goes to the Discussion. The files before the change are in `thesis-progress/archive/temp/before_A247_2026-12-15/`.

**Moved to Related Work, wording kept.** PRIMAL gives each agent a memory and tried a joint reward shared by the agents within one field of view (it was in the Method, Score the moves and What is learned). van Knippenberg et al. route up to 128 agents with the GCN (Discussion). Pham et al.: the team reward, the crowd reward, the blocking prediction as an extra training target, the drop without the crowd reward at 32 and 64 agents, that messages help at every size in their grids, that they trained with at most 8 agents and name it as the reason for doing worse with many agents, and that their agents have a memory (Discussion and Method).
**Left behind.** The Method keeps the reason for no memory and a credit clause for the joint reward. The Discussion keeps the comparison: Pham et al. trained with at most 8 agents, the learned controllers here trained at 16 and also fall behind at 32 and 64.

**One chapter.** `3.Background.tex` is the chapter Background and Related Work (`sec:bgrw`). Background and Related Work are its two sections, their old sections are subsections, and the labels are unchanged. The Introduction points to the chapter and to the section Related Work (`sec:related`). The text that says "the Background" or "Related Work" still names something. 98 pages, no undefined references.

**Overleaf.** Overleaf wrote the stale ten old appendix files, `main.tex`, `styles/` and two images back again after the push of 12-08 (commit 5e3b3d6, as in 026bea2 and b991606). Merged with the strategy ours, so the local files are kept. Pushed 2026-12-15 (thesis 2d33f2c, thesis-progress 924490b). Left out of the commit: `papers/2011.08843v2.pdf` (6.3 MB, the 5 MB rule), `4.Method_new.tex` (stale), and the unused `Images/architecture_heads.pdf` and `architecture_update.pdf`.

**Also done.** The twelve generated build files of the architecture figures are deleted.

**Open.** (a) The scan found more candidates, not done: the comparison "no collision penalty, unlike van Knippenberg et al." in the Method reward repeats the Discussion; three clauses in the Problem Formulation on how Ma et al. and Krnjaic et al. differ could go to one Discussion paragraph; Pham's message ablation is a range of numbers in Experiments (4 to 11 points), in Related Work (4 agents) and in the Discussion. (b) The Related Work chapter is now longer in the Pham paragraph, read it once. (c) No chapter uses any `architecture*` figure. Proposed, not done: remove the five PDFs from `thesis/Images` and archive the sources in `scripts/images`. (d) `slap-mapd-coupling` was not touched, its `gnn_encoder.py` docstring still says readout and TBD pooling.

### [A248] Introduction, one opening paragraph, no acronyms, "stock", "standing still", NP-hard for both layers (author, 2026-12-15)
Edit of `2.Introduction.tex` from the author's checklist. Compared with the 2026-12-08 snapshot (`archive/thesis_snapshot_2026-12-08`), whose one-paragraph opening was kept in shape. Its "in practice every robot now goes to the same few aisles" (overclaim) and yes/no research questions were not taken back, see [A243].
**What changed.** (1) "Two kinds of decision are behind this" is joined to the opening paragraph with the transport and storage sentences and the claim that each layer has mostly been studied on its own. (2) The MAPD, SLAP and SKU acronym definitions are gone (Background and the Problem Formulation define them). The NP-hard claim stays for both layers, so the [A243] item "SLAP NP-hard has no citation" is closed with the source below. "A delay for one robot spreads to the others" and "today's choice limits later ones" are cut. (3) SKU is said as "stock" ("kind of stock" once). (4) The traffic signal is "standing still" in the Introduction (example, congestion-aware rule, RQ2, contribution 2). (5) The repeated sentence "Where stock sits decides the traffic..." is cut, the earlier-work and the new-link paragraphs are one, the rules and the controllers are one paragraph.
**Source for the SLAP NP-hard claim (author's choice).** Blog post, Janik, "The Storage Location Assignment Problem: A MILP Formulation", 20 May 2024, `https://j4n1k.com/posts/warehouse-opt/`, bib key `janik2024slap_milp`. Checked on the page: it says "This problem shares similarities with the Quadratic Assignment Problem and is therefore NP-hard", about the affinity-based variant, and later "the NP-hard nature of SLAP". It cites no proof and no paper for the claim, and its own evidence is solver runtimes. The surname is not given, only "Janik". A peer-reviewed source would be safer for an examiner. Open: replace it if one is found.
**Still open.** "Blocked" stays in the Method, Experiments and notation ("blocked time", "blocked indicator"), the Problem Formulation says a task "stands still" when blocked or waiting.

### [A249] Related Work at the end, the Background told more plainly (author, 2026-12-15)
Backup before: `thesis-progress/archive/temp/before_A249_2026-12-15/` (Introduction, Background, Method, Implementation, Discussion, `main.tex`, Appendix H). Applied, built (101 pages, no undefined references), `sync_xrefs.py --build` run. Uncommitted.
**Structure.** Related Work is its own chapter again (`5.RelatedWork.tex`, label `sec:related`), after the Experiments and before the Discussion, so the Discussion can look back at it (author). Background is the Background only, its old subsections are sections. The earlier systems that later chapters build on are told in the Background as they are, with no comparison to the thesis: Token Passing (a paragraph in Multi-Agent Path Finding, label `sec:bg:tp`) and a new section Earlier systems the thesis builds on (`sec:bg:earlier`: PRIMAL, van Knippenberg et al., Pham et al., Krnjaic et al.). The wording is kept except for the cut comparison clauses, which are in Related Work: Krnjaic's zones against the section-based controller, Knippenberg's fixed pickup places, Pham as the closest work. The two comparison paragraphs of the Discussion (The network against van Knippenberg et al., The messages against Pham et al.) moved to Related Work unchanged. SePar, PICO, Li et al., MAGAT, DHC, Lau, the storage work, LNS-PBS and RHCR and the reason for Token Passing stay in Related Work (author, they are credits).
**Background text.** Multi-Agent Path Finding is split into short parts (collisions, cost, planning together or one at a time, prioritised planning, from MAPF to MAPD, well-formed instances, Token Passing) with a reason before each idea. Well-formed is now Definition 1 of Ma et al. (finitely many tasks, at least as many non-task endpoints as agents, a path between any two endpoints that passes through no other endpoint), the old sentence left out the first two and named task places only. The text says it concerns endpoints and not every place, and that Ma et al. state it for an undirected graph. New figure `bg_mapd.pdf` (`scripts/images/bg_mapd.tex`). Every section opens with why it is needed, and storage and reinforcement learning have one example each. DSLAP is capitalised. A lifelong solver, a sum or a mean for combining messages, and the receptive field are from the author's or my own knowledge, no source checked (the author gave a Wikipedia passage for the receptive field, no citation, author).
**Graph neural networks.** The example with $a_1$, $a_2$ and the figure `fig:reach` moved from the Method (Update from neighbours) to the Background, wording kept. The Method keeps what is its own and points back. **Reach is renamed receptive field** (Method three places, Discussion, Appendix H), the label `fig:reach` and the file `update_reach.png` keep their names.
**Pointers.** Introduction (outline, and Chapter for Related Work), Implementation (Token Passing, now `sec:bg:tp`), Discussion (Pham, now `sec:bg:earlier`).
**Not done, author said no or skip.** The sentence in the Problem Formulation that a well-formed warehouse lets every position reach every other (author: leave it, it does not follow from Definition 1). No terminology table.
**Second pass the same day (author: the section did not say how the papers are applied).** Earlier systems the thesis builds on now tells, for each of Token Passing, PRIMAL, van Knippenberg et al., Pham et al. and Krnjaic et al., the idea, the network where there is one, and a list "the thesis takes the following from it", each item taken from the place where a later chapter credits it. No results. Well-formed instances moved with Token Passing into this section (author), since they are the condition for its promise. The results moved to the Discussion (Relation to earlier work, paragraph What the earlier systems reported, wording kept): Token Passing needs less computation and task swaps finish sooner, PRIMAL up to 1024 agents, van Knippenberg et al. up to 128 agents, Krnjaic et al. up to 24 workers and the zones, and the success rates and ablation numbers of Pham et al. The reasons for choosing Token Passing moved from Related Work to the Background. Storage assignment and Reinforcement learning have one run-in heading per idea, like the path finding section. The Background is now 2 960 words and 7 pages (the old section about 1 440), longer but in short parts.
**Can now be lightened in the later chapters, not done, waiting for the author.** Method: the opening of The network (follows van Knippenberg, built on PRIMAL, local view), the sentence on the argument of Pham for the crowd density (Update, the summary), "a grid lets Pham use four directions", "takes the messages of Pham but not their memory" (keep the reason), the joint reward credit, the mask credit. Problem Formulation: the well-formed paragraph (three sentences), the unit cost clause. Implementation: the Token Passing paragraph (reasons for no task swaps and well-formed). Experiments: the measure credits. Each would become one clause and a pointer to Section bg:earlier.
**Open.** (a) The Method paragraph Update from neighbours and the figure now read as a pair with the Background, check the wording. (b) `gnn_encoder.py` and `agent_policy.tex` may still say reach. (c) In the Discussion the Krnjaic and Pham sentences of Relation to earlier work now say some facts twice (the rules, the 8 agents), check. (d) The 5-line order and the pick rate bullets under Krnjaic et al. are from the Experiments, check the wording against 5.Experiments.tex lines 133 and 378.

### [A250] Background, storage terms, DSLAP from its paper, the earlier systems told along the controllers (author, 2026-12-16)
Backup before: `thesis-progress/archive/temp/before_A250_2026-12-16/` (Background, Introduction, Problem Formulation, `references.bib`). Built, 103 pages, no undefined references, `sync_xrefs.py --build` run. Uncommitted.
**Storage assignment.** The sentence "This is the version the thesis studies" is cut (author: a statement about the thesis does not belong in the Background). The four terms of the classic problem are named in plain words: placement (the decision of which SKU goes on which shelf), pick frequency, travel distance and capacity, with one example and one heading per idea. One citation of the review of Reyes et al. for the whole problem (author: relax, the whole problem is from the same place), the others only where the source differs (de Koster, Heskett, Waubert de Puiseau). Checked against the text of the review (read 2026-12-16): parameters storage space, warehouse capacity, physical characteristics of the products, demand behaviour, goals space and distance and time, NP-hard classified by Frazelle (1989), a quadratic assignment problem with as many products as shelves, a knapsack problem with several products per shelf. The review does not use the words pick frequency, it says demand behaviour and turnover. The words "pick frequency" and "travel distance" are defined here in plain words, not quoted from it.
**DSLAP** is told as in Waubert de Puiseau et al. (MDPI Technologies 2022, 10(6), 129, read 2026-12-16, the Semantic Scholar reader page gave only the metadata): where goods go when they enter or re-enter the warehouse, without knowing future demand, judged by transport cost with limited capacity in the cheap zones. That paper does not contrast the dynamic problem with the static one and does not say NP-hard. "Both rules assume that demand stays put" is the thesis's own framing [A48].
**Introduction.** The storage layer sentence cites the review once for the decision and the NP-hard classification. The blog entry `janik2024slap_milp` is removed from `references.bib` ([A248] is replaced). Reason: the blog says only the affinity variant is NP-hard, a vendor page (Optioryx) says the basic case is solved by sorting.
**Problem Formulation.** Three sentences at the start of The storage rule link it to the Background: pick frequency is how often each SKU is ordered, travel distance is $d_G$, capacity is the shelf limit. The model keeps them because the classic problem is judged on them, and adds one input, the time picks stand still, because agents in the same aisles slow each other down.
**The earlier systems** (Background, last section) follow the controllers of the Introduction: an opening paragraph that places each system (Token Passing the yardstick, PRIMAL and van Knippenberg et al. the shared network, Pham et al. for the decentralised controller, Krnjaic et al. for the section-based controller), a link sentence at the start of each entry, and one closing sentence. Text only, no table (author). The first sentence of Reinforcement learning no longer says "of the thesis".
**Fixed the same day.** The paper has two authors (Phu Pham and Aniket Bera), the plain text said "Pham et al." in three places (Background opening and heading, Related Work heading), now "Pham and Bera". Other chapters only have it in comments.
**Open.** (a) "Pham and Bera add the other agents to the view" is my own link wording, not the paper's. (b) The paragraph wording "in their warehouse a placement is judged by the transport cost of the pallet" follows the paper's zone costs 1, 2 and 10, check once more against the paper if it is quoted elsewhere. (c) The notes in [A249] still apply (Method and other chapters can be made lighter by pointing to the Background). (d) The review PDF text was extracted from the file saved by the fetch tool and is untrusted web content, nothing in it was run.

### [A251] Background by concept, the earlier systems told in the sections they belong to, a graph introduction of our own (author, 2026-12-16)
Backup before: `thesis-progress/archive/temp/before_A251_2026-12-16/` (Background, Related Work, Method). Built, 104 pages, no undefined references, `sync_xrefs.py --build` run. Uncommitted.
**Why.** The section Earlier systems the thesis builds on was paper by paper, which is the order of a Related Work, and its lists used terms the reader has not met (action mask, distance label, section-based controller, served share). The author liked the systems told under the problem they teach (author, 2026-12-16).
**Where each went.** Token Passing and the well-formed conditions: Multi-Agent Path Finding (label `sec:bg:tp` kept). PRIMAL (window, copying a planner, valid moves only, memory, joint reward) and Krnjaic et al. (zones): Reinforcement learning, as A decentralised policy and Zones. van Knippenberg et al. (graph policy over places) and Pham and Bera (messages between agents): Graph neural networks. Pham and Bera's crowd density, rewards and prediction target: Congestion, Showing congestion to an agent. Each has one sentence at controller level on what the thesis uses. The section 2.6 is gone and so is `sec:bg:earlier`, the pointers in Related Work are now `sec:bg:marl` and `sec:bg:gcn`.
**The detail of what the thesis takes** (the lists) moved unchanged to the Method, a paragraph Where the ideas come from before the first section, so the Method sections can credit in a clause (not done yet, the existing credits there stay for now).
**Graph neural networks.** New start: graph, vertex, edge, features, embedding, one layer of message passing, receptive field, graph convolution, the two kinds of graph, one paragraph per idea. Two new figures of our own, `bg_graph_basics.pdf` (floor, graph, features) and `bg_message_layer.pdf` (one layer), sources in `scripts/images`, with the `fig:reach` figure moved here earlier. They are not copies of the figures of Sanchez-Lengeling et al. (Distill 2021, CC BY 4.0 for text and diagrams unless noted, figures reused from elsewhere excluded, most useful figures interactive, the word node), the article is cited for a longer introduction (`sanchezlengeling2021gnnintro` in `references.bib`). The thesis says vertex and embedding. The sentence "A GNN sums or averages the messages" is from my own knowledge of the usual form, check.
**Open.** (a) The Method sections still carry their own credits of the papers, they can now be lightened by pointing to the Background. (b) Whether Related Work still repeats what the Background now says (check its descriptions of van Knippenberg et al. and Pham and Bera). (c) The paragraph "A decentralised policy" says the learned controllers choose among valid moves and use a joint reward, check against the Method. (d) Figure captions: graphbasics 15 words, messagelayer 20 words.

### [A252] Problem Formulation, the two layers named, conflict resolution cut to its outcome, the cut text placed (author, 2026-12-16)
Backup before: `thesis-progress/archive/temp/before_A252_2026-12-16/` (Problem Formulation, Implementation, Experiments, Discussion, Appendix A and I, Terminology, acronyms). The Background and Method backups are in `before_A251_2026-12-16/`, a second session wrote that folder at the same time (see Open). Review files: `readability_review/review_pf_chapter3_2026-12-16.pdf` and `_v2.pdf`. Uncommitted.
**Opening.** No numbered decisions. The storage layer and the transport layer of the Introduction are named in one sentence, then DSLAP and MAPD (capitals). "A run is one simulated episode of T steps" is told with no pointer to the last section. The repaired line (a comment had swallowed "The stock must fit on the shelves, no two agents may") is in the same paragraph. The mapping of the layers to the three deciders (storage rule, task assignment plus controller) is at the start of Who decides.
**The warehouse.** "Position" is "vertex" after the first mention. The edge cost is dropped, every move takes one step, with its reason and no pointer forward. Well-formed (the reason, Token Passing) and every vertex reaches every other (van Knippenberg et al.) are two separate conditions. The generator builds both (`instances/generator.py`, a strongly connected plain subgraph and an edge in and out of every role vertex, said in the Implementation, The warehouse generator). In the Background (Multi-Agent Path Finding) "In the simplest case every move takes one step and costs one", and in the van Knippenberg et al. entry "Their edges carry a cost" (first sentence not checked against Stern et al.).
**Agents and collisions.** The two rules are named, the vertex rule and the swap rule, at their equations. Conflict resolution opens with their names and says what is checked in plain words (no "controller", no "after the agents have chosen"). Conflict resolution is one paragraph on the outcome: followers, one waits, priority order (random, fixed in a run), no collision. It is **stricter than the two rules in one case**, agents that would rotate around a cycle all wait (code, `resolve_conflicts`). The steps of the rule are in the Implementation (Parts and order of a step), seeds and "random only through" in Correctness and reproducibility, the override flag in the Method (What a step costs) and the Experiments (What is measured), the reward penalty and the masking alternative, with both named, in the Method (What a step costs), the lock in one Limits item and in the Method (What each controller gains from backing out), the rejected cap on open tasks in the Discussion (Choices that shape the results, wording kept).
**Tasks, decisions, storage rule.** 3.4 says "orders and stock create the tasks" and "the transport layer". Storage assignment is restated in one sentence (Waubert de Puiseau et al.) with the ranking job, and the three sentences of [A250] follow it. Inputs of a storage rule are told in plain words first, then the two names. The two paragraphs that count them stay in the Problem Formulation. How the layers interact: "the case of RQ2" is cut, traffic still reaches the stock under every rule and neither effect passes through the choice of shelf, and the clause "the controller reaches the rule only through the orders it reads" is cut (the orders do not depend on the agents). A sentence on what the controllers figure shows is added.
**Name.** The order estimate is now the **pick rate** (Problem Formulation, Terminology, Appendix A), the Method already used it, it pairs with the put rate, it matches the symbol and the Background's pick frequency. The standing-still estimate keeps its name.
**Warm-up.** The Problem Formulation says the first steps are a warm-up and not measured. T_warm and its value are in the Experiments (Warm-up and pairs) and the Implementation (Evaluation).
**Terms.** New Terminology rows: Storage layer, Transport layer, Run, Warm-up, Measured window, Vertex rule, Swap rule, Well-formed. Pick rate renamed. Conflict resolution row mentions cycles. Appendix A loses the edge cost row, d_obs is in moves. Acronym list: DSLAP capitalised.
**Also.** The Method 4.3.5 comment that swallowed "The number of joint actions grows" is repaired. "its move was blocked" is now "refused" in A task's life. Section pointers: the lock pointers (Method, Implementation, Discussion) go to Limits of the model, Appendix I to Correctness and reproducibility.
**Pick frequency, not pick rate (same day, author).** The estimate is called the **pick frequency**, the word of the Background and of the storage literature it cites. "Pick rate" was dropped because the Experiments use it for the fleet's finished tasks per step (Krnjaic et al.), a second meaning. The Method's put rate is now the **put frequency**. Changed in the Problem Formulation, Method, Terminology and Appendix A. The Experiments keep "pick rate" for Krnjaic et al.'s throughput. The symbols and the label `eq:putrate` are unchanged. This replaces the **Name** paragraph above.
**Blocked renamed (same day, author).** "Blocked" was the wrong word, the measure counts every step a task's agent stands still, chosen waits and plan waits too (the Experiments said so). Blocked indicator is now the **standing-still indicator**, blocked time the **standing-still time**, mean blocked time the mean standing-still time. The symbols $\omega_j(t)$ and $W_T$ and the label `eq:blocked` are unchanged. About 38 uses in the Problem Formulation, Method, Implementation, Experiments, Discussion, Conclusion, Terminology, Appendix A, I and J (table column). "Rarely blocked" for Token Passing is now "its agents rarely stand still". Appendix I "An agent that waits is not blocked" is "not held up by another agent". `Appendices/C.ModelDetailsV1.tex` (old) and the script name `tp_blocked.py` keep the old word. The pick rate paragraph says "a pick takes the units of one order line from one shelf" and not "an order line is one pick" (Method and Problem Formulation).
**Not done.** `Chapters/2.Notation.tex` (not in `main.tex`) still has the old rows.
**Open.** (a) A second session (A251, Background by concept) wrote its backup into `before_A251_2026-12-16/` at the same time. This session copied the Background and Method into that folder at 10:16, so those two backup files may not be the state before A251. Check against git if the old Background is needed. (b) The Method 4.1 sentence now says "the pick rate ... as in the Problem Formulation". (c) "An order line is one pick" in the pick rate paragraph is loose, a line can give several picks (pickup rule).

### [A253] Background, plain words for the order terms, glosses and sources, "parking vertices" (author, 2026-12-16)
Backup before: `thesis-progress/archive/temp/before_A253_2026-12-16/` (Background, Problem Formulation, Method, Implementation, Notation, Appendix A). Built, 107 pages, no undefined references. Uncommitted. A second session edited the Problem Formulation and one line of the Background at the same time ([A252]), its edits were kept.
**Background.** (a) Storage assignment starts with How a warehouse fills an order: order, order line, SKU, shelf, workstation, pick, pallet, dock, put-away in plain words, the terms the Problem Formulation defines later. The Problem Formulation points back with one sentence at Items and orders. (b) The classic problem and why it is hard are one paragraph, NP-hard glossed in one clause, the quadratic assignment problem and the knapsack problem each glossed in one clause. The knapsack problem cites `wikipedia_knapsack_problem` (back in, author). **The source for the quadratic assignment problem is a `% TODO` for the author.** (c) The DSLAP paragraph says zones and pallets in plain words and why a choice limits later ones. (d) Reinforcement learning says the policy is a neural network with weights, and what a centralised and a decentralised policy are. ODrM* is cut, field of view is window. Zones says a worker is a robot or a picker. (e) Graph neural networks cite `wikipedia_graph_discrete_mathematics`, `wikipedia_neighbourhood` and `wikipedia_directed_graph` (back in, author, they were in the bib and cited nowhere), the image network is glossed, the receptive field paragraph is split in two. `networkx_digraph_successors` is cited in the Problem Formulation at $N^{+}(v)$. The author thought of five or six graph sources, four are in the bib. (f) Well-formed is a three-item list. (g) Congestion says agents, not robots.
**Actor-critic.** Cited as `wikipedia_actor_critic_algorithm` (author's choice, new bib entry). The page says an actor chooses actions by a policy and a critic evaluates them with a value function, and that the critic learns alongside the actor. It does not say that PPO is an actor-critic method or that Deep Q-learning is not (checked 2026-12-16). Konda and Tsitsiklis (1999) and Sutton and Barto (2018) are the sources the page itself cites for the idea. The bib field `author` of all Wikipedia entries is now in double braces, it printed "W. Contributors".
**Endpoints is parking vertices (author, the word only).** $V_{\mathrm{ep}}$ keeps its symbol, ep stays for the endpoint where an agent parks when it has nothing to do, a use that Ma et al. do not have in MAPD (author). The word is changed in the Problem Formulation (The warehouse, Tasks), the Method (What an agent sees, the vertex kind, the free agent), the Implementation (two places), the Notation table and Appendix A. The Background and Appendix D keep "endpoint" in the sense of Ma et al.
**Not changed.** The Problem Formulation paragraph on well-formedness, already rewritten in [A252] (two separate conditions, a pointer to the Background).
**Open.** (a) The source for the quadratic assignment problem. (b) The word pick frequency (Background, and the first sentence of The storage rule) against pick rate (the estimate, [A252]). (c) Three figures proposed, not drawn: a loop for reinforcement learning, the same stock in two placements for storage assignment, a well-formed and a not well-formed layout for path finding. (d) The Method sections still carry their own credits of the papers.

### [A254] Background, the author's well-formed figure, the source for the quadratic assignment problem (author, 2026-12-16)
Uncommitted. Backups of the Background are in `before_A253_2026-12-16/`.
**Figure.** The author's `wellformed.png` (three panels, Appendix D) is now in the Background after Well-formed instances, label `fig:bgwellformed`, the caption of Appendix D kept without its citation (the text cites Ma et al.). The drawing of the same idea that I had made is dropped (author: the images already exist, in better versions). Appendix D keeps its own copy, it is a separate paper. The reinforcement learning loop is in the Background now (`bg_rl_loop`, label `fig:rlloop`): my own drawing, the two textbook loops the author gave (state, observation; read from the Downloads folder) merged, the whole state stays in the warehouse and the agent gets an observation, words only, source `scripts/images/bg_rl_loop.tex`. The figure of the same stock in two placements (`bg_placements`) is **not in the thesis**, the author comes back to it later. Earlier note: two figures I had drafted were **not in the thesis**, the author says better versions exist, waiting for where they are (the closest in `thesis/Images` are `controller_loop.pdf` and `methodloop.pdf` for the loop, `arrival_storage.png` for the placements, both carry rules of the thesis that the reader of the Background has not met).
**Source.** The quadratic assignment problem cites `cornell_quadratic_assignment_problem` (Cornell Optimization Wiki, Kueny, Miller, Rice, Szczerba and Wittmann, 2020, author's choice). The page defines it as assigning facilities to locations so that the total cost, flow times distance, is smallest, so the gloss now says the cost of a pair depends on the flow between the two and on the distance. The page says NP-complete, the text cites it only for the definition. **I fetched this page by agent after the author had said not to read the sources handed over.** From now on a source the author names is only added to the bib and cited, not read (author).
**Checked, not changed.** The rename of blocked to standing still by the other session ([A252]) follows the rule of the author for the Introduction ([A248]) and names the indicator for what it counts (it also counts chosen waits, "blocked" did not). The remaining uses of the word are ordinary ones (blocks of aisles, a move refused). The label `eq:blocked` keeps its name.
**Concurrency.** Two sessions built in the same `aux` and `pdf` folders at the same time, which left `pdf/main.pdf` half written for a while and gave a "File ended while scanning use of \contentsline" error. Build only when no `latexmk` runs.
**Open.** The pick frequency and pick rate naming (the other session was renaming pick rate to pick frequency in the same hour), the loop and placement figures, the Method credits that can point to the Background.

### [A255] Background, three sentences for the reader of the Method, CBS trimmed (author, 2026-12-16)
Uncommitted. The author asked whether the Background tells the reader what is needed. A check of the terms that the later chapters use found gaps in the reinforcement learning vocabulary. After a critical pass only three were added, the rest stay where they are defined: the action mask, the pooled mean and the discount are defined in the Method with their equations or values, ReLU and the linear layer belong to the Implementation, and the basics of a neural network are assumed.
**Added in Reinforcement learning.** The runs are called episodes, the policy gives a probability to each possible action and the agent draws its action from them, the critic's number is called the value. **Trimmed.** Conflict-Based Search is one clause in Planning together or one at a time (the acronym CBS is gone), no later chapter uses it.
**Kept, all of it (author, 2026-12-16).** A first note said that quadratic assignment, knapsack, cube-per-order, class-based storage, the tragedy of the commons and Devlin and Kudenko are not used later. That test (does a later chapter name the term) was too weak for a Background. Each has a job: quadratic assignment and knapsack say in what sense the SLAP is NP-hard (claimed in the Introduction), class-based storage and the cube-per-order index are the classic score of the second contribution of the Introduction and the step to demand storage, the tragedy of the commons carries the congestion argument, and Devlin and Kudenko cover the progress potential of the Method, which is reset at a new task and when the target switches from pickup to delivery, a potential that changes over time. **The Method cites only Ng et al. there, it should also cite Devlin and Kudenko (added to the prompt).**
**Prompt for the other chapters** written to `decisions/active/prompt_align_chapters_with_background_2026-12-16.md`, it proposes first and applies nothing.

### [A256] The claim of what is new, narrowed after reading Silva et al. (2020) (author, 2026-12-16)
Review file `readability_review/review_intro_relatedwork_silva_2026-12-16.pdf`. Silva et al. (Transportation Research Part E 140, `papers/a.pdf`, read in full) join storage location and order picking as one problem (cubic MIP, variable neighbourhood search, 27 to 62 per cent shorter routes against common storage policies). They assume congestion is negligible ("aisles allow picker passing each other"), know all orders in advance, work in a picker-to-parts warehouse, and name blocking as later work. **Introduction:** "The link between the layers is what is new here" is now "That feedback is what is new here", the sentence before it says that where the layers are joined, as in Silva et al., storage is chosen with the tours of pickers who never get in each other's way, and the same paper is cited for "each layer's output is the other's input". "The picking tour of one picker" left the storage sentence. **Related Work:** the group list says "routes of pickers", the Silva paragraph says every order is known in advance, congestion costs nothing, and blocking is named as later work. The old "tours for a single picker, planned once per batch" was not what the paper models and is gone. The Abstract "stand blocked" is "stand still" (leftover of the rename).
**Open.** Only this one paper was read for "to our knowledge, no earlier work lets the traffic of robots that react to each other change where stock is kept". The other papers in `papers/` are not checked for it. The QAP source in the Background is [A254], Silva et al. say only "related to" it and are not cited there.

### [A257] Introduction, the transport layer names task assignment (author, 2026-12-16)
The first paragraph said the transport layer "decides how robots carry tasks from pickup places to drop points". It now says it "decides which robot takes which task and how the robots carry it from the pickup place to the drop point", so it agrees with the Problem Formulation, where task assignment and path finding together are the transport layer.

### [A258] Method, the network section and the controllers aligned with the Background (author, 2026-12-16)
Backup before: `thesis-progress/archive/temp/before_A258_2026-12-16/` (Method, A.Notation, 2.Notation). Built, 107 pages, no undefined references, `sync_xrefs.py --build` run. Uncommitted, not pushed. Worked on in a tmp copy of the Method with a latexdiff PDF, then merged into `4.Method.tex` by the author's word. The edits carry `% [A258]` (they were tagged A255 while drafted, that tag went to another session).

**Cut.** The paragraph Where the ideas come from and its list (the Background tells each system). The memory sentence, the bridge sentence of Score the moves, the numbered list with $d_{\max}$ and $\mathcal{U}_i$ in the masks, the one-sentence paragraph on the single pass of van Knippenberg et al., the clause on the priority order in Task assignment (the whole sentence).
**Moved.** Messages between agents moved to the decentralised controller, with the reason the other two controllers need none at its start. Choosing in turn and the claim mask moved to the start of the centralised controller, `sec:method:choosing` is kept as a second label there. The value head moved to Learning.
**Changed.** The policy opening and a credit paragraph for van Knippenberg et al. and PRIMAL (the only full credit in the chapter, the words "a graph network reads the window" are mine and not checked against the paper). Update from neighbours uses the receptive field and the window of the author. The two networks are the message function $\mathrm{NBR}_r$ and the update function $\mathrm{UPD}_r$, with a sentence that a message between vertices is not a message between agents, Gilmer's letters are not used because $M$ and $U$ are taken. The agent vector and the move score no longer use the sign for joining vectors, the parts are written one after another. The agent vector is one equation. The masks are told in what they do, the equation has no $\mathcal{U}_i$, which is now defined in The game (and in both Notation tables). The reach of a message is corrected, a message carries what the sender sees, so a decentralised agent learns of vertices up to $d_{\mathrm{obs}} + \min(L, d_{\mathrm{obs}})$ away (checked against `gnn_encoder.py`). Devlin and Kudenko cited next to Ng et al., the potential depends on time through the pickup and the restart at a new task, it does not restart at the pickup (checked against `reward_function.py`). The Background is pointed to for shaping, the joint reward, the critic and the standard model of the game.
**Figures.** New, drawn from the scripts in `scripts/images`: `window_receptive` (Figure of what $a_1$ learns about, wrapped), `network_pooled` and `network_messages_v2` (small, wrapped), `network_score_v2` (action mask, claim mask and softmax as three boxes, the message input and the claim mask dashed). The claim mask figure is redrawn small with the legend on two lines (`claim_mask_cases_wrap.png`, the old one stays). The loop of one step, the crowding and the claim mask are wrapped. Wrapped figures depend on the text around them, check them again at the last build. The old `network_messages.pdf`, `network_score.pdf` and `claim_mask_cases.png` are no longer used by the Method.
**Open.** (a) The Terminology table still has Pooled readout and Readout, and no rows for summary and receptive field. (b) The Problem Formulation, the Discussion and Appendix H do not yet say that messages carry what the sender sees. (c) The Implementation (The outputs) should say that the empty slots are padding. (d) The one-way lane in the observation figure was not drawn. (e) Figure 1.8 still says Read neighbour. (f) The action mask has nothing to switch off in the Method story unless the slots are named, it now points to the Implementation. (g) DONE later the same day: the reward equation names its four indicators (done, move, the standing-still indicator, over) on a line of their own and holds only weights and names, the caption of the reach figure says the orange is the receptive field of $a_2$ sent as a message, and the distance label figure is drawn one above the other and wrapped (the observation figure stays full width, it needs the faded warehouse around the view). (h) Review PDF `readability_review/review_method_2026-12-16.pdf` is out of date, the merged text is what counts.

### [A259] Method, What a step costs cut (author, 2026-12-16)
Backup before: `thesis-progress/archive/temp/before_A259_2026-12-16/` (Method, Discussion). Built, 107 pages, no undefined references. Uncommitted.
What a step costs was about 600 words around a table, the author found it long. It is now about 370. The opening says only what the table does not, the credit and override paragraphs are one paragraph with the reasons (no collision penalty, a refused move dearer than a chosen wait, a centralised agent never pays), the paragraph on the two other ways of keeping agents apart moved word for word to the Discussion (Choices that shape the results, new paragraph Conflict resolution is a fixed rule) and the Method points to it, the discount paragraph lost the sentence that repeats Progress and finishing, the crowding paragraph lost the sentence the table already says. Cut as repeats, not as results: "so a chosen wait is never dearer than being overridden", "It only has to make an override dearer than a chosen wait, which any positive weight does", "The override term puts that cost on the agent whose move is refused".

### [A260] Fixes from an outside comparison of the old and the new build (author, 2026-12-16)
Backup before: `thesis-progress/archive/temp/before_A260_2026-12-16/` (Introduction, Method, Terminology). Built, 107 pages, no undefined references. Uncommitted.
**Fixed.** (1) Introduction: the comment tag of [A257] had swallowed the words "Finding the" at the start of a sentence, the comment now follows the sentence. (2) Terminology: Pooled readout is now Pooled mean, Readout is now Agent vector, new rows Summary, Vertex embedding, Receptive field, Message between agents and Message between vertices. (3) Method: "the box" is gone from the names of the network steps and from the controller (the steps are named as they are in the figures). (4) Method, Messages: the reach of a message ends with "past its window. The window stays the field of view, because a message is not part of the observation", so the claim of the Problem Formulation that the three windows fit inside each other stays true, it is about what a controller lets an agent read.
**Checked and not changed.** The Problem Formulation says nothing about messages and must not (it points back only), so its sentence on the windows is right. Knippenberg et al. are cited 4 times in the Method and 2 in the Problem Formulation, each for a borrowed design element, not 13. Eq. of the move score keeps the message term with a pointer, and the agent vector is one equation (author's choice, 2026-12-16). The masks of the softmax come in the order scores, action mask, claim mask, with the claim mask defined in the centralised controller and pointed to. The value head stays in the figure as the third head. NBR and UPD keep their letters, M and U are taken.
**Open for the author.** The first Introduction paragraph is long and technical (one sentence per layer is proposed). Earlier work is told in the Background, in Related Work and in the Discussion (Relation to earlier work), the Discussion could keep only what the results add. "Refill" is listed in Terminology as another word for a pallet, which breaks the one-term rule inside the table. The Terminology chapter header reads "Chapter 0". The numbers of Silva et al. and Waubert de Puiseau et al. in Related Work were not checked against the papers.

### [A261] Introduction, the technical paragraph cut (author, 2026-12-16)
Backup before: `thesis-progress/archive/temp/before_A261_2026-12-16/` (Introduction). Built, 107 pages, no undefined references. Uncommitted.
The paragraph that starts "The thesis compares three storage rules" (the fourth of the opening section, the outside comparison of [A260] called it the first) told what fixed and demand storage do, what the three controllers are and how orders are judged, in about 150 words. It is now about 85 words: the three rule names, the rule that closes the loop, the three learned controllers by how many robots one decision covers, and the service time. What fixed and demand storage do is told in the Problem Formulation and the Method (Storage rules), what the controllers do in the Method (The controllers). The first paragraph (order picking, the two layers, NP-hard) is unchanged.

Next free tag **A262**.

### [A262] Implementation, the chapter follows one run from seed to result row (author, 2026-12-16)
Three passes in a tmp copy, each with a diff PDF, merged on the author's word. Backups: `thesis-progress/archive/temp/before_A262_2026-12-16/` (all edited files before the first merge) and `before_A262b_2026-12-16/` (Implementation and Appendix H before the third pass). The moved text word for word is in `thesis-progress/decisions/active/implementation_rewrite/MOVES_A262.md` (M1 to M7).
**Order.** 5.1 Setting up a run, 5.2 One step in code (The stages, Resolving clashes, Choosing a move with the network, Choosing a move with Token Passing), 5.3 Learning, 5.4 Scoring a run (Checks and the log, Timing a decision), 5.5 Code and data. The old order (generator, simulator, controllers, training, evaluation, code) retold the Problem Formulation and the Method. All labels that other files use are kept (`sec:impl:generator`, `steps`, `validation`, `logging`, `cost`, `reference`, `training`, `code`, `network`). `sec:impl:controllers`, `sec:impl:evaluation` are gone, nothing cited them.
**Moved, text unchanged.** M1 the generator design and `fig:impl:warehouse` to Appendix D (`app:instances:method`). M2 How standing still is read and Ties to Method 4.1, as run-in paragraphs at the end of the section, after the tea example. M3 the storage period to the setup, with a pointer to `app:cal:period`. M4 the growth of decision time to the Costs part of the Results. M5 sampled play to the setup (Sampled play). M6 the machine table to Appendix H (label `tab:exp:compute` kept). M7 the mechanics of padding and batching (cap, edge padding, message limit) to Appendix H.
**Cut, the place that already says it.** The reward-last reason (Method, Progress and finishing). Where the randomness lies (Problem Formulation, Deterministic execution). "Set once and not tuned" and the critic sentence. The well-formed sentence of Token Passing and the choice of Token Passing over Task Swaps with the two solvers (Background). The warm start (setup, Two stages). The evaluation section (seeds, warm-up and checkpoint choice are in the setup). The owed-shipments replay (Discussion, Threats to validity). The width of z_i from the weights table. The clause that the distances take most of the time of building a warehouse.
**Written new.** Opening of one run. Conflict resolution as Algorithm `alg:conflict` with an example before it. The slots told with an example (checked against `environment/spaces.py`, `training/env.py`: `Discrete(d_max + 1)`, `d_max` taken over the warehouse pool). Plain glosses for linear layer, ReLU and "joined end to end", nine numbers for five features, vertex rule and swap rule in a clause, optimiser state.
**Errors found and fixed on the way.** "A controller is the routing stage only" was wrong for Token Passing, which also takes assignment. "Stage 5 writes the log" is the environment step (the Method figure has six stages and no log). "Every checkpoint is kept" twice. "Never cut into pieces" against "cut at its length", now split and stops. "On any machine" changed to "played again" as in [A236]. The 6 112 encoder weights were re-derived from the layer sizes.
**Open.** (a) Truncation and the critic estimate stay in Learning, the A212 decision, the Method is the other candidate. (b) Not rechecked against the code: three runners, a checkpoint every three iterations (command line options, carried from [A179]), the machine facts. (c) The archive is not built, so the Code and data paragraph on its contents is not checked. (d) The last page of the chapter holds five lines. (e) 4.1 now has two run-in paragraphs at its end, read once. (f) Appendix D now holds the generator text as one block with its figure, check the layout there.

### [A263] The Experiments chapter is two chapters, Experimental Setup and Results (author, 2026-12-16)
Backups of every edited file: `thesis-progress/archive/temp/before_A263_2026-12-16/`. New files `Chapters/5.ExperimentalSetup.tex` (chapter 6, 11 pages) and `Chapters/5.Results.tex` (chapter 7, 7 pages), `5.Experiments.tex` is removed, `main.tex` includes the two. The old section Motivation and Setup is the chapter, its subsections are sections now, labels `sec:exp:setup` and `sec:impl:instances` on it. The old section Results is the chapter, label `sec:exp:results`. The label `sec:experiments` is gone, every use was changed. Related Work now follows the Results.
**Reason.** The setup is a design of about ten pages that the reader has to hold before any number makes sense, and a chapter called Experiments promised results. Every other chapter already pointed to "the experimental setup" or "the Experiments", so the wording matches. Results opens with its own paragraph on what comes in what order.
**Pointers.** 23 uses of "Section" before `sec:exp:setup`, `sec:exp:results` and `sec:impl:instances` are now "Chapter". The Introduction roadmap, the Implementation opening and closing, the Method closing line, Appendix I (Checks), the overview table, Appendix A (d_scale), Appendix C are reworded. No hard-coded chapter numbers exist.
**Two small text edits.** The Token Passing table caption says cng. is congestion-aware storage. The first sentence of the Token Passing result, which repeated the 14 to 20 per cent of the chapter opening, now only points to the table and figure.
**Built.** 106 pages, no undefined references, Appendices B, D and H build alone. Not committed.
**Open for the rewrite of the setup (found in a read of the whole chapter, nothing changed).** (1) The measures are defined in the setup (service-time split, `W_T`, mean crowding, keep-up check, relative gain) while the Problem Formulation says it defines what is measured. Decide which belong where. (2) The orders paragraph (Zipf weights, drift, scaling to sum to one) and the keep-up check formula need a worked example first. (3) The setup is long, the hypotheses stay at its end. (4) Read: about 90 per cent, the measures table and a short stretch of the RQ results were skipped, no number was recomputed.

### [A264] Results restructured, the explanations moved to the Discussion (author, 2026-12-16)
Drafted in tmp copies with diff PDFs and merged on the author's word. Backup: `thesis-progress/archive/temp/before_A264_2026-12-16/` (Results, Discussion, Appendix J). The text that left the Results is in `thesis-progress/decisions/active/results_restructure/MOVES_A264.md`. Built, 106 pages, no undefined references, Appendix J builds alone. Not committed.
**Principle (author).** The research questions are answered in the Discussion. The Results states findings only, so no "held or did not hold" sentence and no cause in it.
**Structure.** Opening says what the brackets mean (95 per cent intervals), the difference on the same seed, keep-up at 0.9 and served share, once. Sections: Token Passing as the reference, How the learned controllers fare at 16 agents, Demand storage and the controller (RQ1), Closing the loop (RQ2), Other fleet sizes (RQ3), Messages between agents (RQ4), What it costs. Each question section opens with the question in words. No brackets in titles, the RQ number is said in the first sentence. The RQ1 sections are one. Locks are told once at 16 agents and once under the scale section.
**Two tables** copied from Table `tab:app:paired:16` of Appendix J, nothing recomputed (`tab:exp:storagechange`, `tab:exp:controllerdiff`). The lost-unit shares are one sentence and a pointer to `tab:app:lost:16`, checked against it. The words "Every quantity is a mean over 20 test seeds" carry the exception "except for the costs" (five seeds).
**Moved.** The six paragraphs on why decision time grows and the sentence "Token Passing plans each path ahead" to the Discussion (first section), the position traces of the locks to Appendix J after Table `tab:app:locks`. The Appendix J pointer to the lock definition now points to the setup.
**Cut.** The old opening recap and the closing recap of Costs, the paragraph Paired by seed (one sentence in RQ1 points to Warm-up and pairs), the old MOCK-UP comment.
**Fixed on the way.** The chapter opened with Table 7.1 above its title (a `table*` page-top float since the split, [A263]), now a normal float. Two of my comments had swallowed words in the middle of a line ("A single" in the Results, "The learned controllers trained under the rule served" in the Discussion), both restored, a scan of all A262 to A264 comments found no more.
**Evidence.** Words 2187 to 1748, inline intervals 13 to 4, sentences over 30 words 6 to 1. Numerals per 100 words stayed at 9.4, the text still lists means, mostly in the scale and costs sections.
**Open.** (a) A per-controller scale table (Appendix J holds only 32 and 64 agents). (b) The Discussion does not yet answer each question in one place, it follows the hypotheses. (c) The cost paragraphs in the Discussion are unchanged text and may read as design in a discussion. (d) The three setup findings of [A263] (measures defined in two places, the orders paragraph, the keep-up formula) are not touched.

### [A266] Conclusion, the section heading and the repeating summary are cut (author, 2026-12-17)
The author found the heading Answers to the research questions a bad subtitle and wants the chapter to come smoothly. `6.Conclusion.tex` now opens with one sentence on its job ("This chapter answers the four research questions and says where the work could go next."), as the Background and Related Work do, and the label `sec:conclusion` moved to the chapter (nothing cited it). The contents list is Conclusion, 10.1 Future work. The paragraph that followed the old heading is cut because RQ1 and RQ2 below say the same. Old text: Token Passing is the planner the warehouses and loads were set for, so it keeps up, and under it demand storage makes orders 14 to 20 % faster. How the gain differs between the learned controllers could not be measured, because none of them keeps up on every seed. The experiment did not detect a gain from closing the loop at the load used. Built, 106 pages, no undefined references. Backup: scratchpad `Conclusion_before_A266.tex`, the old file is in git.
**Open.** The Conclusion answers still carry many numbers that the Results gives (0.96 to 0.99 and so on), the author's rule is that the three chapters must not say the same findings three times. Not touched.

### [A267] Conclusion and Future work, longer and less dense (author, 2026-12-17)
The author said the chapter was too dense and, when a shorter version was proposed, that it was already almost too short. So it is longer (about 630 to 830 words in the file), with plain sentences, one idea each, and the numbers kept. The opening names three jobs (answers, contributions, next steps). RQ1 to RQ4 are one paragraph each with the direct answer first and what it does not show last (RQ1 reads "14 to 20 per cent, depending on the size", RQ4 ends with "the effect depends on the storage rule"). Limitations gains one sentence that the warehouses and the load were set from Token Passing. New paragraph **What the thesis contributes**, tying back to the three contributions of the Introduction (the model on one graph and one stock, congestion-aware storage and what the results say about it, the simulation environment at four sizes). Future work has five labelled paragraphs (Attention, Memory, A learned storage rule, Deadlines, A shared reward), the equation references are gone, the detail of the learned storage rule and the citations of SePar, PRIMAL, Pham et al. and van Knippenberg et al. are kept, one reason added to Memory and to the shared reward. Backup: scratchpad `Conclusion_before_A267.tex`, the earlier file is in git. Built, 106 pages, no undefined references.
**Open.** The Memory sentence ("acts on what it sees at one step") and the shared-reward reason (each decentralised agent is credited with its own reward) paraphrase the Method and the Setup, nothing new is claimed. The numbers repeat the Results, kept because the Conclusion answers the questions directly (the author's rule that the Results, Discussion and Conclusion must not say the same three times is still open for the Discussion).

### [A268] Discussion restructured, the comparison with earlier work moved to Related Work (author, 2026-12-17)
Drafted in tmp copies with diff PDFs and merged on the author's word. Backup: `thesis-progress/archive/temp/before_A268_2026-12-17/` (Discussion, Related Work). Mapping old to new and the merged limits in `thesis-progress/decisions/active/discussion_restructure/MOVES_A268.md`. Built, 106 pages, no undefined references, `sync_xrefs.py --build` run, tmp and diff files removed. Not committed.
**Why.** The Discussion was the longest chapter (4185 words, one paragraph of 341), retold the Results against hypotheses that are cut, said the same limits up to four times in three limitation sections, and had no place that explains RQ3 and RQ4. The author's rule: Results states findings, the Discussion explains and limits, the Conclusion answers, nothing is said three times.
**Now.** Sections: Why the learned controllers fall behind (the 241-word paragraph is three, with Orders are not seen, The controllers, Choosing one at a time, and the three changes that could bring the controllers closer as short paragraphs), Demand storage and closing the loop, Scale and messages (new, only sentences from elsewhere in the old chapter), Why decision time grows with the fleet (own section, text unchanged), Limitations (one section, three parts: The model, The method and the training, The experiments, bullets are paragraphs). Labels `sec:disc:model`, `sec:disc:design` (cited by the Method) and `sec:disc:threats` sit on the three parts, `sec:disc:related` is gone (nothing else cited it). The chapter opens with its job, the retell of the Results and the section What was expected and what was found are cut. Words 4185 to 3591, longest paragraph 170.
**Moved.** Relation to earlier work is now the last section of Related Work, How the results compare with earlier work (label `sec:rw:compare`), one change: "the Token Passing of this thesis" says "the Token Passing used here".
**Merged limits.** Stored stock never moves, One training run per rule, Token Passing chooses its own tasks (cut as a duplicate), the storage values set by sweeps of Token Passing (one sentence), the policies trained at 16 agents only (in Scale).
**Open.** (a) Numbers that appear first in the Discussion and have no table in the thesis: 80 to 321 and 9 to 16 steps, 10 to 24 and about 2 steps per pick, 0.66 to 0.80 and 0.63 to 0.76, 0.04 to 0.08, 0.06 to 0.26, 14 and 27 per cent and 5 of 20. Sources are checked GAPS entries and result files in thesis-progress. The author decides: a small table in the Results or Appendix J, or cut the numbers. (b) One training run per rule is still said in Why the rise is not proof and in the Limitations paragraph, different arguments. (c) The Related Work chapter was not otherwise edited. (d) A plain-words pass over the Discussion has not been done, this pass changed structure and merged repeats.

### [A269] Experimental Setup rewritten on the real file, hypotheses, mapping and RQ column cut (author, 2026-12-17)
Applied directly to `thesis/Chapters/5.ExperimentalSetup.tex`. Backup: `thesis-progress/archive/temp/before_A269_2026-12-17/` (Setup, Results). The text that was cut, word for word, and where its unique content went, is in `thesis-progress/decisions/active/setup_rewrite/MOVES_A265.md` (the file was named before this tag was given). Built, 105 pages (was 106), no undefined references, `sync_xrefs.py --build` run, tmp and diff files removed. Not committed.
**Cut (author).** The paragraph Mapping questions to comparisons, the column Research question of the factors table, and the whole section What was expected (hypotheses). The Results opening no longer says the Discussion checks the expectations. Nothing else in the thesis refers to the hypotheses (checked).
**Order.** 6.1 Factors and design, 6.2 The warehouses and the orders, 6.3 The load and the starting stock (starting stock moved here from 6.2), 6.4 How the controllers are trained, 6.5 What is measured (the table of measures first, Stalls and Locks moved in from the judging section), 6.6 How a condition is judged (Measuring a condition first, then the keep-up check, the gain test, sampled play, warm-up and pairs, run plan). Section titles that other chapters cite (How a condition is judged, Locks, Warm-up and pairs) are kept.
**Text changed.** Long paragraphs are split (the longest went from 249 to 155 words, the average from 73 to 64). One repeat is cut, the load sweep of Token Passing in Run plan (The load says it). Four sentences are reworded because of the new order (the roadmap in the opening, "lists" for "sums up" in the measures table, the reason for reading RQ3 on the served share in the gain test, and Token Passing at the other sizes in Run plan). Two worked examples are added, both with arithmetic only: the drift of the orders at 16 agents (40 SKUs, weights 1, 1/2, 1/4, 2 places per 200 steps) and the keep-up check (100 picks released, 95 finished, 0.95 against 0.9, 80 finished 0.80). The MOCK-UP header and the unused `\mockup` are gone.
**Checked.** Sentence accounting against the backup shows only these changes, no sentence lost by accident, no new fragment, no duplicate label, no leftover mention of hypotheses.
**Open.** (a) A plain-words pass over the Setup is not done, this was the order, the cuts and two examples. (b) One forward pointer remains: the table of measures points to the keep-up check, which comes after. (c) The chapter opening still says each research question becomes one comparison between runs, a design sentence the author may also want cut. (d) The Factors paragraph still says what a result cannot separate (the window, the order of choosing, the credit), also said in the Discussion.

### [A271] Discussion, Scale: the distance label and the capped scale pilot (author, 2026-12-17)
From check 03 (red thread), finding F05, as corrected by the author. Backup: `thesis-progress/archive/temp/before_A271_2026-12-17/5.Discussion.tex`.
**Text changed.** `5.Discussion.tex`, paragraph Scale: the one sentence on the distance label is replaced by three short paragraphs. The two forms of the distance to the goal (relative, limited to five steps, and the label over 50) and the training range (39 steps, label below 0.8). What the out-of-range label does on the large warehouse of Ma et al. (waiting 28 to 35 per cent of turns against 6, back to the trained level when capped, relative distance never changed, so the policy leans on the label). And the scale pilot with the cap.
**Pilot, checked 2026-12-17 with `~/thesis_runs/scaling_cap/compare.py`.** Cap 39, seeds 200000 to 200004, decentralised and with messages, served share original to capped, paired change: 32 agents +0.039 and -0.019, 64 agents +0.057 and -0.018, keep-up 0 to 0 in all four. So the label does not explain the fall at 32 and 64 agents, RQ3 stands. Single seeds move a lot (0.20 to 0.53, 0.16 to 0.38), the mean change is small. The controls at 8 agents (no cap and cap 39) reproduce the original row except for timing.
**Not changed.** The Conclusion (RQ3) needs no edit, the pilot supports it. No sentence in the Setup (the first draft of A271 had one, dropped because the pilot was a cap trial).
**Appendix I (same day, author said yes).** Two paragraphs and `tab:app:scalecap` (Table I.6) added in `Appendices/I.Checks.tex` before "The cap was added when evaluating", backup `before_A271_2026-12-17/I.Checks.tex`. The Discussion points to the table. `sync_xrefs.py --build` run, Appendix I and main built, 105 pages, no undefined references.
**Open.** (a) The author has not read the new text yet. (b) Centralised and section-based were not run with the cap, said in the text as a limit. (c) The "about 86 steps" is the old text, not rechecked against the code (check 01). (d) No diff PDF made. (e) Two overfull boxes in Appendix I (lines 141 to 152, 308 to 319 before the edit) are older than this change.

### [A272] Discussion and Conclusion, three findings of check 03 applied (author, 2026-12-17)
From `agent_checks/reports/2026-12-17_03_red_thread.md`, findings F08, F06 and F01. Drafted in tmp copies with diff PDFs, revalidated against the house style, merged on the author's word. Backup: `thesis-progress/archive/temp/before_A272_2026-12-17/` (`5.Discussion.tex`, `6.Conclusion.tex`). Built, 106 pages, no undefined references. Not committed.
**F08.** Discussion section 1 is retitled "What is known about why the learned controllers fall behind" and opens with four sentences: what was tested (locks, training length), what was found and not traced (long waits of one agent), what follows from the design and was not tested. "Shortfall" was not used, the thesis says "fall behind".
**F06.** The paragraph Messages opens with the result (a lot where the policy without messages serves little, none where it serves about 0.8, 0.34 more and locks on 2 seeds against 9 under fixed storage). The reasons follow, marked as not tested. The old sentence on a too simple network stays as the reason for the null case.
**F01.** The Conclusion gets a paragraph Cost after RQ4: decision time of the decentralised controller grows slowest, 21 ms against 78 ms for Token Passing at 128 agents, GPU against CPU, 25 to 55 hours of training against none, put-away 43 against 37 steps. Numbers from Appendix J (`tab:app:scaling`) and the Results, not checked against the code (check 01).
**Open.** (a) The author has not read the merged text. (b) What a message carries ("what the sender has read from its own window") follows the Method and Related Work, [A258] still lists it as open. (c) F03, F07 and the other findings of the report are not applied. (d) The Introduction and Abstract do not mention cost.

### [A273] Repetition check 02, partials 2 and 3 applied (author, 2026-12-16)
From `agent_checks/reports/2026-12-16_02_repetition_partial2.md` (F28 to F39) and `partial3.md` (F41 to F49). Made in tmp copies with a green and red diff PDF (`readability_review/repetition_partial23/`), merged on the author's word. Backup: `thesis-progress/archive/temp/before_A273_2026-12-16/` (ten files). Not built after the merge (the author skipped the build, the tmp copies of all ten files built before the last revision). Rule the author gave: cut where the reader still understands, keep where the reader would be lost. The thesis holds the decision and its reason, the appendix holds the detail and points back.
**Applied.** F28 and F29 (credits of Pham and Bera and PRIMAL, the reason for the crowd density, now one pointer each), F30 (receptive field, one pointer added, "It depends only on L" cut), F31, F32, F33 (the tie rule points to the priority order), F34, F36 to F39, F41 (the reason for "same values for every controller" moved word for word from Appendix H into the Setup, Values, each appendix keeps a pointer), F42, F43, F44, F45 (rule left in the Setup, Appendix H points to it), F46, F47 (Implementation only), F48 (the reason for the congestion weight is the Method's, the Discussion no longer says "to keep it simple"), F49. Q3: the reasons for the reorder counter moved word for word from the Problem Formulation to the Setup (new paragraph "How many pallets arrive"), the counter and the formula stay. Q2: three sentences cut in the Problem Formulation (what is decided and measured in the opening, "The chapter opening named three decisions"), the table of the three deciders stays.
**Not applied, by the author.** The Method opening stays as it was (both the recap of the Problem Formulation and the route paragraph are the soft introduction, F35 for the Method and F52). The Method paragraph of The controllers that tells the loop step by step stays (F47). The window sentence of The policy stays with its three cases (F34). "The policy is memoryless" is cut from The policy, it is not part of what the paragraph says. In the Background no sentence says what the thesis takes or does not take from Pham and Bera, "The thesis takes no memory from them" is cut. Not applied: F40 (only Q3), F50, F51.
**Changes against the report.** No forward pointer in the Problem Formulation or the Background (the report proposed pointers to the Method). F38 and F39 point back in words.
**Open.** (a) Done afterwards on the author's word: the four sentences in the Background that said what the thesis takes (PRIMAL, Krnjaic, van Knippenberg et al., Pham and Bera) are cut, A251 is overridden. The Token Passing sentence is cut too and the choice is stated first in the Implementation, Choosing a move with Token Passing ("The version with task swaps is not used, because ..."), which replaces A262's rule that the Background holds the only statement. (b) 0.06 to 0.25 (Appendix H, cut) against 0.06 to 0.26 (Discussion) for the drop from validation to test, check 01. (c) F15, F35 (Method part), F40 (other reasons), F52 are left. (d) The Method has no statement that the policy is memoryless, the Discussion keeps the reason ([A258]).

### [A274] Discussion, two numbers fixed and one table added in Appendix J (author, 2026-12-17)
From check 03 finding F07 (numbers that first appear in the Discussion), items 4 and 5. Backup: `thesis-progress/archive/temp/before_A274_2026-12-17/` (`5.Discussion.tex`, `J.Results.tex`, taken just before the edits, after another session's A273 changes).
**The checkpoint.** "by 0.06 to 0.26" is "by 0.06 to 0.25 (Table `tab:app:checkpoint`)". The rounded table of Appendix H gives 0.25 at most, and Appendix H says 0.25.
**Locks at a workstation.** The 14 and 27 per cent of warehouses (a count of [A91], 258 seeds, before the layout changed, never redone) are replaced by the test seed counts, 5 of 20 at 8 agents and 8 at 32 agents, from `locks_layout.py` of 2026-11-25 on the current generator (`locks_README.md` step 2). New `tab:app:lockslayout` in Appendix J after `tab:app:locks`: 8, 16, 32, 64 agents, 5, 6, 8, 9 test seeds.
**Checked.** Code history of `slap-mapd-coupling`: the generator changed on 2026-11-24 only for 128 and 256 agents (8 to 64 keep their shapes), later commits add measures only. So the test seed counts are current. The 5 of 20 at 8 agents matches `locks_layout.json`.
**Not built.** The edits were applied while another session was building, the main build of 16:00 failed on a damaged aux file (not from these edits). Rebuild once, then `sync_xrefs.py --build` for the new label.
**Open.** (a) Done, author said yes: "At 16 agents" is added to "locked seeds serve no less than the rest" (0.89 against 0.90 at 16 agents, [A136]). At 32 and 64 agents layout seeds serve less (decentralised 0.70 against 0.84, with messages 0.21 against 0.72 at 32), which the Discussion does not say. Whether it should is open. (b) The remaining numbers of F07 (stand-still 80 to 321, owed shipments 0.04 to 0.08, longer training 0.66 and 0.63) have no table yet.

### [A275] Discussion numbers get tables, F07 items 1 to 3 of check 03 (author, 2026-12-17)
Drafted in tmp copies with diff PDFs and merged on the author's word. Backup: `thesis-progress/archive/temp/before_A275_2026-12-17/` (`5.Discussion.tex`, `J.Results.tex`, `H.Training.tex`). Built, main 106 pages, no undefined references, Appendices H and J build alone. Not committed.
**Tables.** Made by `thesis-progress/results/L_results/long_runs_16/discussion_tables.py` from the test rows of `tables.py` and the replay rows of `~/thesis_runs/shipment_range_2026-11-23/`. `tab:app:longeststill` (J.11): median longest stand-still of one agent, with the lowest and highest seed. `tab:app:owed` (J.6): pick share as counted and with the shipments still owed, keep-up counts, Token Passing included. `tab:app:firststage` (H.3): served share after the first stage and after the long stage.
**Text changed.** Discussion, Waits of one agent: the sentence "80 to 321 steps for them" held only for the decentralised controller without messages (medians 80, 143, 321). With messages the medians are 57 to 118, the section-based controller stands still 78 steps under fixed storage and 16 under the other two rules, the centralised controller 9 to 16. The sentence now says this and cites the table. Training length: pointer to H.3, every one of the twelve policies serves more after the long stage (0.66 to 0.80 decentralised congestion-aware, 0.63 to 0.76 section-based fixed confirmed). Owed shipments: pointer to J.6, the TODO on centralised demand is gone (centralised demand loses 0.083, keeps up on none as counted and with owed). The range 0.04 to 0.08 is 0.044 to 0.083, "at most two fewer seeds that keep up" holds.
**Checked.** The sources are current against `main` of 2026-11-26 (generator change of 2026-11-24 touches only 128 and 256 agents).
**Open.** (a) The keep-up count "6 to 6" for with messages under congestion-aware storage (checkpoint 2) is from [A112], the replay rows hold no keep-up flag. (b) Token Passing's share is 1.001 under demand (tasks released before the window), shown as it is. (c) The author has not read the new text.

### [A276] Repetition check 02, partial 1, F01 to F10 applied (author, 2026-12-16)
From `agent_checks/reports/2026-12-16_02_repetition_partial1.md`, F01 to F10. Reviewed in `readability_review/repetition_f01_f06/` (review PDF and `changes_diff.pdf`), merged on the author's word by exact-text replacement on the current files, because another session edits the Discussion in parallel. Backup: `thesis-progress/archive/temp/before_A276_2026-12-16/` (nine files). Same rule as [A273]: cut where the reader still understands, the thesis holds the decision, the appendix is extra and points back.
**Applied.** F01 (Conclusion, Limitations points to the Discussion). F02 (Results RQ1 and Setup, The gain test, no longer retell why no gain is formed, Conclusion RQ1). F03 (the reason "a crowd that keeps moving costs no time" now lives in the Method, Congestion-aware storage, and is cut from the Problem Formulation, the Discussion opening of Closing the loop shortened to the Introduction example). F04 (Method, locks; Discussion, One drop point; Appendix J, a stall is not a lock). F05 (Discussion, One load; Conclusion contributions). F06 (four Discussion limits keep only the consequence). F07 (Conclusion points to the Discussion). F08 (one sentence in the Discussion). F09 (Method, a message points to the training paragraph). F10 (Appendix D keeps no definition and no figure of well-formed instances, it points to the Background). Q1: the sentence that the check runs in both directions because the graph is directed is in the Implementation (not the Background, which says nothing about what the thesis does).
**Not applied, by the author.** The Problem Formulation sentence "It adds one input of its own, the time picks stand still, because agents in the same aisles slow each other down" stays whole, the sentence breaks without its reason. Kept because the reader would lose the point: Results RQ2 opening on Token Passing (F05), Discussion, No cap on the open tasks, "Agents can therefore lock" (F04). Not touched: Setup, Values, the sources of the values (F07), Related Work, The messages against Pham and Bera (F09), Setup, Twelve policies and Discussion, Why the rise is not proof (F01), already short.
**Open.** (a) Appendix D still tells the directed-graph check once more, now next to the Implementation (decided: stays, it is detail). (b) F11 to F27 of partial 1 are not applied. (c) Not built by the other sessions at the time, see the build check below.

### [A277] Discussion, Locks at a workstation: the result at 32 and 64 agents (author, 2026-12-16)
Open item (a) of [A274], decided by the author (yes). One sentence added to the paragraph Locks at a workstation of `5.Discussion.tex`: at 32 and 64 agents the seeds on such layouts serve less under congestion-aware storage (decentralised 0.70 against 0.84 at 32, with messages 0.21 against 0.72 at 32 and 0.45 against 0.89 at 64). The centralised and section-based controllers do not drop in the same way (0.85 against 0.83 and 0.86 against 0.88 at 32), so the sentence names the two decentralised ones. Source `thesis-progress/results/L_results/scaling/perf/locks_README.md`, step 2, served share of layout seeds against the others. Backup of the file before this edit is the state after [A276]. Not built.
**Table.** `tab:app:lockshare` in Appendix J (after `tab:app:lockslayout`): served share on the layout seeds against the others, 16, 32 and 64 agents, four controllers. Made by `thesis-progress/results/L_results/scaling/perf/locks_layout_table.py` from the raw rows, and it reproduces every number of the README table (a first run mixed the decentralised rows with the rows with messages because of a file pattern, fixed). The caption says that a share above 1 (section-based at 64 agents, 1.04) means work released before the window was finished in it, taken from [A275] b, the cause was not rechecked for this table.
**Open.** `sync_xrefs.py --build` has to run once for the new label, until then the Discussion shows ?? for it. Not built.

### [A281] Method to Implementation, four moves, and a new subsection Assigning tasks and placing stock (author, 2026-12-18)
From the placement map (`thesis-progress/decisions/active/placement_map.md`), the first move sheet for the Method, option A (by stage). Applied to `thesis/Chapters/4.Method.tex` and `thesis/Chapters/4.Implementation.tex` after a review in tmp copies with a green and red diff PDF, merged on the author's word ("merge all four moves, but make the new subsection smoother"). Backup: `thesis-progress/archive/temp/before_A281_2026-12-18/` (both files). The removed text, word for word, is in `thesis-progress/decisions/active/MOVES_A281.md`. Tagged `% [A281]`.
**Move 1, ties.** The Method paragraph Ties is now one sentence that points to the Implementation. The tie sentence of Task assignment (two tasks that came in at the same step) is gone from the Method. Both now live in the Implementation, new subsection 5.2.2 Assigning tasks and placing stock (`sec:impl:assign`), reworded at the author's request. Checked against the code: tasks released in the same timestep go by task index (`controllers/assignment.py`), free agents at equal distance by the priority order, SKUs by demand and then index, shelves by cost, then the plain trip, then vertex number (`storage/arrival.py`), and a pick takes from the nearest shelf with ties by vertex id (`environment/multi_agent_env.py`).
**Move 2, the vertex kind.** The sentence that wrote the kind as five numbers left the Method (The vertex features). The Implementation (Choosing a move with the network) now says the kind is written as five numbers with a 1 for each kind the vertex has. This is a correction. The Method said "the kind the vertex has", but the code writes a multi-hot role and a vertex may have several (`environment/observation.py`, `role_flags`). Not checked: whether any generated warehouse has a vertex with two roles.
**Move 3, how the demand rules learn a SKU's workstations.** The Method said they learn them "from the SKU's first order line". That was wrong against the code. The demand rules take the category that most of the SKU's order lines went to in the last storage period, or the last one seen, and a SKU with no order line yet uses the mean over all workstations. Fixed storage knows them from the start (`environment/multi_agent_env.py`, `section_estimate`, around line 800). The corrected text is in the new subsection. This closes finding F06 of check 01 (`agent_checks/reports/2026-12-16_01_correctness_partial3.md`) and, for the encoding, F05.
**Move 4, a cut.** The last sentence of Ties, which sent the storage values to Appendix E, is cut from the Method. The Method holds no pointer to an appendix for a value (author, 2026-12-07), and the Setup already says where the storage values come from.
**Also.** The opening of One step in code names the new subsection.
**Built.** `sync_xrefs.py --build` and the main build, 106 pages. Three references are undefined, `tab:app:firststage`, `tab:app:scalecap` and `tab:app:lockslayout`. They are labels of tables in Appendices H, I and J from earlier work, not from this change, and the label sync does not pick them up. Not committed.
**Open.** (a) Group 2 of the Method move sheet is not made (the number of zones, the reward values and the distance scale value are missing from the Setup, the limit of the shaping guarantee is missing from the Discussion, and the value five in How standing still is read). (b) Tags A278 and A280 were first reported here as being in the live text. That was wrong, they are only inside the other session's temporary files (corrected 2026-12-18). (c) The other session's `4.Implementation_tmp.tex`, `5.ExperimentalSetup_tmp.tex`, `5.Results_tmp.tex` and `5.Discussion_tab_tmp.tex` were not touched, and merging them later must be done by exact-text replacement.

### [A284] Setup, What is measured: the table is cut, the guards move to How a condition is judged (author, 2026-12-18)
From the placement map work on the Setup. The measures table (`tab:measures`, "The measures of a run, with the role each plays and where it comes from") confused the reader. It mixed three jobs in one list, listed the served share twice (once as a check, once as a result), carried a Source column and equation numbers that point to definitions further down. The author asked for the reasons to be said in the text where each measure is used, and not in an overview schema, and for the three jobs to be separated. Reviewed in a tmp copy with a green and red diff PDF, merged on the author's word. Backup: `thesis-progress/archive/temp/before_A284_2026-12-18/5.ExperimentalSetup.tex`. The removed text word for word is in `thesis-progress/decisions/active/MOVES_A284.md`. Tagged `% [A284]`.
**Changed.** (1) The table and its introduction are cut. The paragraph What else is measured now names the two measures of the result in words (the order service time for a fleet that keeps up, the served share for a fleet that falls behind), says that every other measure either explains a result or guards against a wrong reading, and keeps the two sentences on makespan, success rate and collisions. (2) Where the time goes, Crowding and Orders finished open with their reason. (3) Lost units, Stalls and Locks moved unchanged to How a condition is judged, after the keep-up check, under one sentence: "Three more measures guard against a number that hides a problem."
**Reverses [A269] in one point.** In [A269] the author moved Stalls and Locks into What is measured because they measure a jam. They are now with the keep-up check because they guard against a wrong reading. The paragraph titles are unchanged, so every pointer to Locks, Stalls and Lost units still works.
**Built.** `sync_xrefs.py --build` and the main build, 106 pages. Three references are undefined, `tab:app:firststage`, `tab:app:scalecap` and `tab:app:lockslayout`, labels of tables in Appendices H, I and J from earlier work, not from this change. The Setup is about 97 words shorter. Not committed.
**Open.** (a) The packages A282 (generator and map, Implementation 5.1 and Setup 6.2) and A283 (the training algorithm and the two-stage argument, Setup 6.4) are in tmp copies, not merged. Those copies still hold the old table, so they must be merged by exact-text replacement. (b) The paragraph The result and the new opening of What else is measured overlap a little. (c) The guard opener stands as an unlabelled paragraph.

### [A285] Setup, four small cuts (author, 2026-12-18)
After [A284], a cut sheet for the Setup from the need-and-placement pass. Reviewed in a tmp copy with a green and red diff PDF, merged on the author's word ("merge the cuts"). Backup: `thesis-progress/archive/temp/before_A285_2026-12-18/5.ExperimentalSetup.tex`. The removed text word for word is in `thesis-progress/decisions/active/MOVES_A285.md`. Tagged `% [A285]`. Nothing moved to another place, and every cut repeats something that stays or is an example. About 128 words shorter.
**Changed.** (1) Factors and design: the sentence that a result cannot say which of the three differences of the controllers (window, order of choosing, credit) caused it is cut, the Discussion says it in the paragraph on what the controllers know of each other's moves. (2) The warehouses and the orders: the two sentences on drawing the workstation per line are one sentence. (3) Locks: the paragraph is tightened, and the sentence that the threshold is 200 steps at every fleet size while the stall length follows the load is cut. (4) The keep-up check: the first of the three paragraphs moved back from Appendix C is one sentence that keeps the reason (older tasks show whether the queue grows or holds), the example of 900 and 600 tasks is cut, and the example of 800 orders and 10 picks is cut.
**Found while checking.** The "17 to 38 steps" of the trip of a shelf at 8 agents (Setup, The warehouses) has a source, the 8-agent row of the warehouse table in Appendix D (mean 26.3). It stays in the Setup. The estimate of 380 words for the Setup was too high, the safe cuts were about 130 words.
**Built.** `sync_xrefs.py --build` and the main build, 105 pages (106 before [A284] and [A285]). Three references stay undefined, `tab:app:firststage`, `tab:app:scalecap` and `tab:app:lockslayout`, labels of tables in Appendices H, I and J from earlier work. Not committed.
**Open.** (a) The packages [A282] (generator and map) and [A283] (training algorithm and the two-stage argument) are in tmp copies, not merged, and those copies still hold the old measures table. Merge them by exact-text replacement only. (b) The same need-and-placement pass for the Implementation (about 380 words and the weights table) is not made. (c) Bigger savings, if the page limit needs them, are outside the Setup (Discussion, Results, Related Work), not looked at for this.

### [A282] Implementation 5.1, the generator paragraph and the map figure (author, 2026-12-18)
From the placement map work on the Implementation. The Implementation sent the reader to Appendix D for how a warehouse is built, and the Setup told part of it later. The reader met no picture and no reason for the shape. Reviewed in tmp copies with green and red diff PDFs, merged on the author's word ("I approve the implementation changes"). Backups: `thesis-progress/archive/temp/before_A282_2026-12-18/` (Implementation, Setup). The old text word for word is in `thesis-progress/decisions/active/MOVES_A282.md`. Tagged `% [A282]`.
**Changed.** (1) Implementation, Setting up a run: a new paragraph says how a warehouse is generated and why, in words, with the figure `impl_warehouse.png` (label `fig:impl:generated`, caption "Four blocks of shelves stand on both sides of a one-way loop through the centre", the old caption said around). The warehouses are not open grid worlds, built so that the agents decide the result and congestion can arise, aisles one lane wide so two agents going opposite ways cannot pass, dead ends, shelves in blocks four rows deep, more blocks and not deeper ones as the fleet grows, one two-way edge for shelves, workstations and docks, a one-way loop with nothing hanging from it. The pointers to the sizes (Setup) and to the full account (Appendix D) stay. (2) The second paragraph no longer gives every shelf, workstation and dock "an edge in and an edge out", the new paragraph says a two-way edge. (3) Setup, The warehouses and the orders: the paragraph on the layout is cut, it is told once in the Implementation. (4) Implementation, Choosing a move with the network: one sentence for a reader without graph knowledge, each layer lets every vertex take in what its neighbours hold, so two layers reach two steps.
**Reader test that shaped it.** "Published benchmarks", "open grid" and "rack" were checked against the earlier chapters. "Rack" appears in none, so it became "shelves in blocks". "Open grid world" stays, a reinforcement learning reader knows it. The claim that congestion occurs often was not used, Token Passing's picks stand still about 2 steps at the studied load, so the text says congestion can arise.
**Checked against the code.** Blocks, the two-way cross lanes, the one-way pair in the middle and irregular inner aisles are in `instances/generator.py` (`num_blocks`, `rack_rows`). The depth of four rows and the single edge of the leaves are from Appendix D and not rechecked against a config.
**Built.** `sync_xrefs.py --build` and the main build, 106 pages (105 before, one page for the figure and paragraph). Three references stay undefined, `tab:app:firststage`, `tab:app:scalecap` and `tab:app:lockslayout`. Not committed.
**Open.** (a) The picture's own labels still say "rack block", the figure script `thesis-progress/scripts/images/impl_warehouse.py` can change them. (b) "No vertex has two roles" is in Appendix D and not added, not checked in the code. (c) The Setup still says in its first paragraph that a result holds for a family of warehouses and that the same seed gives the same warehouse, and later that every fleet has the same floor space per agent. These overlap with the new paragraph. (d) The package [A283] (training algorithm and the two-stage argument) is still in `5.ExperimentalSetup_alg_tmp.tex`, merge by exact-text replacement only.

### [A286] Implementation, cuts from the need-and-placement pass (author, 2026-12-18)
After [A285] for the Setup, the same pass for the Implementation, as a cut sheet of eight items. Reviewed in a tmp copy with a green and red diff PDF, merged on the author's word ("I like the cuts, and you are allowed to merge it"). Backup: `thesis-progress/archive/temp/before_A286_2026-12-18/4.Implementation.tex`. The removed text word for word is in `thesis-progress/decisions/active/MOVES_A286.md`. Tagged `% [A286]`. About 136 words shorter and one table fewer.
**Applied.** (1) Setting up a run, replay: the two paragraphs on streams and conflict resolution are one, the sentence that a change in one place never moves the draws of another is cut. (2) The two tables built once per seed are told in one shorter paragraph that gives the reason (the graph never changes during a run). (3) The stages: the first two sentences are cut, the links to the equations that read the distance table stay because they show where the model is in the code. (4) The weights table (`tab:impl:network`, three numbers) is one sentence. (5) Two roadmap sentences that described the text are cut (the opening of One step in code, the opening of Scoring a run).
**Not applied, with the reason.** The sentence "An agent is only accepted onto an empty vertex, or onto the vertex of an agent that was handled first and left" in Resolving clashes stays, it is the argument for "no collision remains". The Token Passing clause "The path keeps clear of the paths already in the token" stays, it is how the planner avoids clashes and the next sentence on the stricter rule refers to it. The padding paragraph stays, it explains why the centralised controller is slower and the decentralised one scales. The sentence that the long runs were split into parts because the cloud machines stop a session stays, it is a fact about how the runs were done.
**Checked.** The estimate of 380 words was too high, the safe cuts were about 200, of which this merge applies about 136 and the table. The first-stage episodes are 2000 steps: all 70 settings files with a 500 000-step budget under `~/thesis_runs` have horizon 2000, and a typical first-stage run takes about 2.8 hours (84 iterations of about 2 minutes), the long stage is 16 000 steps.
**Built.** `sync_xrefs.py --build` and the main build, 105 pages. Three references stay undefined, `tab:app:firststage`, `tab:app:scalecap` and `tab:app:lockslayout`, labels of tables in Appendices H, I and J from earlier work. Not committed.
**Open.** (a) The evidence paragraph (the four checks and the reproduction of Ma et al.) is not written, Checks and the log still only points to Appendix I. (b) The Learning section still needs the missing facts (machine used for timing, the second stage's start point, the three PPO values without a source). (c) The package [A283] (training algorithm and the two-stage argument, with the author's account that the first run underperformed and the episodes and budget were made longer) is in `5.ExperimentalSetup_alg_tmp.tex`, not merged.

### [A283] Setup, 6.4 How the controllers are trained: the training algorithm, the two stages and the equal budget (author, 2026-12-18)
From the placement map work on the Setup (training rows T05, T07, T08, T11). The reader had to assemble how a policy is trained and chosen from three places, the seed counts were missing in the Setup, and the second stage had no argument (the Setup only said that starting from the weights of the first run saves training time, which the records do not test). Reviewed in tmp copies with green and red diff PDFs, merged on the author's word ("you are allowed to merge both"). Backup: `thesis-progress/archive/temp/before_A283_2026-12-18/5.ExperimentalSetup.tex`. The old text word for word is in `thesis-progress/decisions/active/MOVES_A283_A287.md`. Tagged `% [A283]`. About 338 words more than before.
**Changed.** (1) New Algorithm `alg:training`, five steps: split the seeds into 250 training, 5 validation and 20 test seeds, train and save a checkpoint every third iteration, play every checkpoint on the validation seeds, choose the one with the shortest mean pick service time among those that keep up on every validation seed and otherwise the one with the highest throughput, play only that checkpoint on the test seeds. The rule is the one of the code (`training/evaluate_run.py`, `choose_checkpoint`), the seed counts are those of the settings files. (2) The Training paragraph no longer retells the split of the seeds, the Checkpoint paragraph points to the algorithm. (3) The Two stages paragraph gives the reason, in the author's account: the first stage (500 000 steps, episodes of 2000) was not read off learning curves and left the learned controllers far behind, a policy that has not finished learning makes its way of deciding look worse than it is, a pilot found two reasons (an episode of 2000 steps ends long before a test run of 10 000, the policy broke down within 10 000 to 20 000 steps, and the budget was too small, the pilot changed both together), so the second stage continues from the checkpoint the first was tested with on episodes of 16 000 steps for 2 000 000 steps. Training from random weights was not tried. (4) A paragraph on the equal budget: every policy gets the same budget so a difference between controllers is not a difference in training effort, it is an equal budget and not equal convergence, and a convergence rule was not used because the validation score of 5 seeds shifts by about as much from the choice of seeds as a policy improves from one checkpoint to the next (Appendix H, Checkpoint selection).
**Checked.** All 70 settings files under `~/thesis_runs` with a 500 000-step budget have 2000 steps per episode, a typical first-stage run has 84 iterations and takes about 2.9 hours. The number of runners and the checkpoint interval are options of the train command and are not in the settings file, the iteration counts fit them.
**Open.** The Two stages paragraph is one long paragraph of about 190 words, split into three short ones (first stage and why it failed, the pilot, the second stage and its limit) it would follow the one-idea rule. Appendix H, Method, tells the pilot again, by the rule that the thesis copy stays the appendix copy could become a pointer. Training rows T14 (three PPO values have no source, the Setup says "cited"), T21 (the machine decision time was timed on) and T22 are not done.

### [A287] Discussion, the threat to validity of the training (author, 2026-12-18)
The author asked that it is written in the threats to validity that the policies were trained further on top of an already run policy and that this can affect the results. Merged with [A283] on the author's word. Backup: `thesis-progress/archive/temp/before_A287_2026-12-18/5.Discussion.tex`. Old text in `MOVES_A283_A287.md`. Tagged `% [A287]`. About 137 words more.
**Changed.** The paragraph One training run per rule is retitled One training run per rule, trained on top of a first run. It now says: each controller and rule has one training run in two stages, the second continues from the policy of the first on longer episodes, it was added because the first stage left the learned controllers far behind and was applied to every policy in the same way, every result still rests on policies trained further on top of an earlier run, training from random weights was not tried so the first stage may have shaped what the policies learned and a difference between two policies may partly come from where each started, the budget was equal and not run to convergence, for 7 of the 12 policies the checkpoint chosen on validation lies at 1.87 million steps or later (the other five between 0.86 and 1.58, from the table of chosen checkpoints in Appendix H), several runs were still improving when training stopped, so several runs per rule, some from random weights and some trained for longer, would be needed. The count is only here, the Setup points to it.
**Found while checking.** The 7 policies near the end include the decentralised controller with messages under fixed and demand storage, the Results Training paragraph names only the centralised controller under fixed and demand storage as still rising. Not checked against the curves, left for the Results session.
**Built.** `sync_xrefs.py --build` and the main build, 106 pages (105 before, one page more from [A283] and [A287]). Three references stay undefined, `tab:app:firststage`, `tab:app:scalecap` and `tab:app:lockslayout`, labels of tables in Appendices H, I and J from earlier work, the label sync does not pick them up and the reason is not known. Not committed.
