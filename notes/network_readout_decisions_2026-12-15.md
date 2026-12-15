# The network readout: terms, what to state, what the code holds that the thesis does not

Note for the author, 2026-12-15. Not thesis text. It answers
`decisions/active/readability_review/review_network_readout.tex` and pairs with
`notes/gnn_primer_node_edge_graph.md`, which explains the ideas. Nothing below is applied to the thesis.

## 1. The argument for the design, in four sentences

1. The decision is a choice among the exits of one vertex, so each move needs its own score.
2. A pooled vector is the same whatever the order of the exits, so it cannot give two exits different scores.
   Each exit is therefore scored from the vector of the vertex it leads to.
3. A score means "from here, to there", and the features do not mark which vertex is "here", because
   `occupied` means another agent. The network is told by reading the vertex the agent stands on.
4. A pooled mean is an optional extra for what lies beyond the reach of the rounds. It has no place in it, so it
   can say a region is busy but not where.

The review's reason list had no entry for this. These four are the entry. The primer note shows them with numbers.

## 2. What to state in the thesis (proposals, not applied)

**Where the agent stands (Method, "Score the moves", next to the first mention of the vertex read).**

> The features do not mark the vertex the agent stands on, because a vertex counts as occupied only by another
> agent. The network knows where the agent stands because the agent vector is built from the vector of that vertex.

**Why each move is scored from its own vertex (Method, "Score the moves", after "a move has no name of its own").**

> A vector that sums up the whole window is the same whatever order the exits are listed in. It cannot give two
> exits different scores. Each move is therefore scored from the vector of the vertex it leads to. Khalil et al.
> and Kool et al. score a candidate node the same way, from its own vector joined with a mean or sum of all
> vectors.

Check the two citations before use. I read the relevant passages in the PDFs this session. They are not in the
`papers/` folder yet and are not in the bibliography.

**The mean has no place (Method, centralised subsection, after `eq:pooledreadout`).** One sentence. The text
there already says the mean does not say which agent chose which vertex, and that one earlier choice changes it
very little. Add only: "The mean says that a region is busy and not where."

**What not to state.** Do not state the rule "the mean is added where the window is wider than the rounds
reach". It is false for the decentralised arm (section 4). State what the code does. An arm that owns a region
takes the mean of that region. The decentralised arm owns none and gets nothing, or the mean of its messages.

## 3. The words, and what to call them

| Word | In the literature | In the thesis now | Proposal |
|---|---|---|---|
| Embedding or vertex vector | A vector for one node (van Knippenberg, Pham, You et al.) | $h^{(L)}_v$, "vertex vector" | Keep |
| Round or layer | You et al.: "message passing layer". Gilmer: time step | "round" | Keep "round", say once it is a layer |
| Readout | Gilmer: reduces all node states to one graph-level output. Distill calls it pooling | Used for the join, and for the pooled mean | **Keep it for the mean only** |
| Join of own vector, summary and crowding | Not standard. Kool et al. build a similar "context" vector | "readout", "agent vector" $z_i$ | Call the step "Agent vector" |
| Pooled mean | Pooling, global mean pool | "pooled readout" | "Pooled mean". Say once it is a readout in Gilmer's sense |

Why. A readout in Gilmer's sense reads all vertices. The join reads one vertex, the own one, which is a
node-level read. Using one word for both is what made the review ask whether the thesis pools. It pools only
where it adds the mean.

Places that change if the join is renamed. Labels such as `eq:readout` stay, since they are internal and shared
through `styles/xref/`.

* `4.Method.tex` lines 284, 394, 523, 570, 721, 726, 727, 794, 817, 848
* The box in `scripts/images/agent_policy.tex`, and the same word in `network_messages.tex`,
  `network_overview.tex`
* `2.Notation.tex` rows at lines 140 and 141, `A.Notation.tex` lines 149 and 150, `B.Parameters.tex` line 71,
  `6.Conclusion.tex` line 57
* The `gnn_encoder.py` docstring, which also still says pooling is TBD

`C.ModelDetailsV1.tex` is the old appendix and is left alone.

## 4. Corrections to the review paper

1. "A pooled mean only where the window is wider than the rounds reach" is wrong. The decentralised window is
   5 steps and the reach 2 to 3, and that arm has no mean.
2. The table says a window beyond $L$ hops is "seen through the mean". Better "felt as an average". A
   mean over 200 vertices changes by little when six agents stand ten steps away, and it changes in the same way
   wherever they stand.
3. The claim that van Knippenberg et al. pool the graph cannot be confirmed (section 5).
4. The list of reasons lacked the equivariance reason and the "which vertex is me" reason.
5. Design B ("own vertex, fixed moves") has no evidence and no use. Drop it from the table.

## 5. What van Knippenberg et al. say

Read in `papers/knippenberg21a.pdf` this session.

* Section 2.3. "a graph can be completely embedded into a latent space... This embedding can then be further
  processed by other neural components."
* Section 3. "processed by a GCN component to produce an embedding of the local observation. This embedding is
  further processed by a series of fully connected layers ... determine the next action ... softmax". Their
  action set is "defined in terms of local movement options".
* Figure 3 is a block diagram of the agents and the environment. It draws the FC box below the GCN box with
  arrows pointing up, which is the opposite order to the text, so it settles nothing.
* No "pool", "mean", "sum" or "readout" anywhere in the paper. They use DGL.

So the paper suggests one vector for the whole local graph and never says how it is made. Write "they build one
embedding of the local observation" and do not write "they pool". Their code, if public, would settle it. I have
not looked for it.

## 6. The math that only the code holds

**Correction, 2026-12-15 (later).** The first version of this section said the sizes are only in the code.
That was wrong. `4.Implementation.tex`, "The network", already gives the width of $z_i$ (33 and 65), the number
of weights (`tab:impl:network`), the layer widths (32), the nine features, and two figures of the layers. What the
thesis does not say is only the **form** of each small network (one linear layer and a ReLU on the joined vectors,
and one hidden layer in each head). That is engineering, so by the line of [A207] and [A209] it belongs in the
**Implementation** and not in the Method. The Method keeps "a small network".

So the "network in full" display I first proposed is dropped. One sentence in the Implementation is enough, for
example "Each small network is a linear layer followed by a ReLU, and each head has one hidden layer of 32."
Not applied.

Still only in the code (details, not the form):

* NBR and UPD are one linear layer and a ReLU on the joined vectors. Width 32. Round 1 goes from 9 numbers to 32.
* SCORE, the wait head and the value head are each one hidden layer of 32 with ReLU, then one number.
* The move head takes $z_i$, $h_w$ and, with messages, $\xi_j$, so 65, 97 or 129 numbers. The value head reads $z_i$ alone.
* The mean over neighbours is over the window's vertices only. A vertex with no neighbour gets a zero message.
  The mean over vertices never counts padding.
* `eq:readout` writes three cases as one line, and the pooled mean sits in another subsection. A reader builds
  $z_i$ from three places.

(The earlier proposal of a long display in the Method is dropped, see the correction above.)

## 7. The rounds, and the window

The window of every controller is $d_{\mathrm{obs}} = 5$ steps at the main size, and $L = 2$. The agent vector holds
up to 2 steps and a move score up to 3.

The pilot with $L = 4$ came out worse than $L = 2$. Decentralised, demand storage, 16 agents, 500k steps, one run
each. It started higher and fell behind. Averages over the last 10 of 84 iterations:

| | tasks per episode | episode return |
|---|---|---|
| $L = 2$ | 164.5 | 8 730 |
| $L = 4$ | 130.8 | 5 256 |

Source: `~/thesis_runs/training/pilot_rounds_l4/` and `fleet_16/decentralised/demand/`, `*_training_progress.jsonl`.

Two things follow. First, "more rounds" is not a cheap way to widen the reach, which is one more reason for the
pooled mean. Second, the thesis has still no reason for $L = 2$. The TODO in Appendix H (B2) stays open. Possible
reasons are cost, harder training and over-smoothing. These are guesses and none was measured. Do not write them
as findings.

The result goes in Appendix H, replacing the last sentence of the rounds paragraph, as `SESSION_CONTEXT.md`
says. It is not there yet.

## 8. Draft for the Discussion

Placement. After "What the controllers know of each other's moves", since it is the same kind of limit on the
controller comparison, and before "The zones are fixed in advance". It needs the result of the $L = 4$ pilot in
Appendix H first, because it points there.

```latex
\paragraph{What the network can use of what it sees.} % [Axx] draft 2026-12-15
The controllers differ in how much of the warehouse they may read, but the network does not use all of it.
Two rounds of message passing let a vertex hold what lies up to two steps away, and a move score reaches one
step further. The window is five steps. What lies beyond three steps reaches a decentralised agent only
through the crowding. The centralised and the section-based controllers add a mean over the vertices they own.
A mean says that a region is busy and not where, so these controllers use their larger window only as an
average. If the decentralised and the centralised controller come out close, the thesis cannot tell whether
the extra information does not help or the network cannot use it. More rounds are not a simple cure. A pilot
run with four rounds did worse than two (Appendix~\ref{app:cal:rounds}). A way of pooling that keeps the place
of a vertex, for example by weighing the vertices by their distance from the agent, was not tried.
```

It follows the style rules (no dashes, no colons joining clauses, "window"). "The thesis cannot tell" is the one
phrase to check against "no 'this thesis'" (memory). It reads "the thesis", not "this thesis".

Add a pointer to it in the Threats to validity section only if that section lists the controller comparison.
Not checked.

## 9. Open for the author

1. Apply the draft of section 8 to `5.Discussion.tex`. One yes needed.
2. Apply the three Method sentences of section 2. One yes needed.
3. The rename of the join (section 3). Decide the name. My proposal is "Agent vector".
4. One sentence on the form of the small networks in the Implementation (section 6).
5. Copy the three arXiv PDFs into `papers/` and add them to the bibliography if they are cited.
6. Fix the stale `gnn_encoder.py` docstring (pooling TBD). That is a code change for a small PR, listed in #103.

## 10. Applied to `4.Method_tmp.tex` on 2026-12-15 (tag A246, not yet in GAPS.md)

The tmp copy only. `4.Method.tex` is untouched. Built with `bash build.sh Chapters/4.Method_tmp.tex`, 23 pages,
the 8 undefined references are other chapters (standalone build).

1. The policy. The three sentences that told the network again are cut (feed-forward, PPO, Agent vector fixed).
2. The network opening. "learned part" is defined in the first paragraph. The three sentences that named the parts
   ("It is named for what it does") are cut. The own-vertex reason is added (every move leaves from it, and the
   features do not mark which vertex is the agent's own).
3. Update from neighbours. The reach is named and the window is set apart from it. The neighbour mean is named.
   The layer equation now says "in the window" and not "in the field of view".
4. Messages. The message mean is named.
5. New heading "The agent vector" before "Score the moves", so the sections follow the three boxes. The summary is
   named for each controller (pooled mean, message mean, empty).
6. Score the moves. The reason for a score per move (a vector for the whole window is the same whatever the order
   of the exits).
7. Centralised and section-based. The pooled mean is named. The reach is used. One sentence says the mean says that
   a part is busy and not where.

Not applied, for the author to decide.

* **Score the moves is the dense part.** 12 citations in about 585 words, against under 1 per 100 words elsewhere.
  The paragraphs "The network follows van Knippenberg ... keeps their local view", "In other ways the network
  differs from van Knippenberg" and the PRIMAL sentences are reading notes. They belong to "Relation to earlier
  work" in the Discussion or one short paragraph on what is borrowed. This is "group 4" of `SESSION_CONTEXT.md`.
* The notation tables still say "pooled readout" (`2.Notation.tex`, `A.Notation.tex`) and `B.Parameters.tex`,
  `H.Training.tex` still say "rounds".
* The figure box of `agent_policy.tex` and the docstring of `gnn_encoder.py`.

## 11. Second round on 2026-12-15 (tmp copies only)

Applied.

8. The paragraph "In other ways the network differs from van Knippenberg et al." moved out of Score the moves in
   `4.Method_tmp.tex` to the Discussion, Relation to earlier work, as `\paragraph{The network against van
   Knippenberg et al.}` in the new copy `5.Discussion_tmp.tex`. The wording is kept. Only the opening sentence and the
   words "here" and "their" changed, so that it stands in a new chapter. `5.Discussion.tex` is untouched.
9. In the slots paragraph the two sentences that compared the mask with PRIMAL and with the penalised wait are cut,
   because the moved paragraph says the same. One credit stays: "The mask follows PRIMAL".
10. The value head. The network opening now says why it reads the agent vector: "It reads the same agent vector as the
    move head, so the critic sees only what the policy sees." The longer reason is where it was, in "What is learned and
    from whose reward" (A13): what a controller may see is set by the agents it decides for, and that limit should hold in
    learning too. A13 also gives a second reason, that a wider critic would teach a decentralised agent the cost of
    congestion outside its window and blur the contrast. Its history line says that framing is no longer a research
    question, so it is **not** added. The author may decide.

Built with `bash build.sh Chapters/4.Method_tmp.tex Chapters/5.Discussion_tmp.tex`, no errors. The undefined references
are other chapters.

Tags. The tmp copy uses A246 (A244 and A245 are taken in `GAPS.md`, and the tmp opening still carries an older `[A244]` comment from before). A246 has no GAPS entry yet.

## 12. Structure: Related Work, Background and the Discussion

Today there are three places that talk about earlier work.

* `3.Background.tex` holds two chapters. "Background" (concepts) and "Related Work" (what each paper did and left fixed).
* The Method credits sources inline and, until now, also compared with them.
* The Discussion, "Relation to earlier work", compares the results with Krnjaic, Ma, van Knippenberg and Pham.

My view on the proposal.

* **Rename to "Background and Related Work": not worth it.** The two chapters already sit next to each other in one
  file, so a reader meets them as one block. Merging would give one chapter of nine sections and change the section
  numbers the text cites. The name is not what makes the Method long.
* **A later section for the thesis against their papers: yes.** That is the Discussion section above. It should hold the
  design differences as well as the result comparison.
* **The rule that keeps the Method short.** Related Work says what a paper did, neutrally. The Method gives the credit
  in a clause ("follows", "as in") and the reason for the choice. The Discussion holds every comparison.
* **Next candidates to move**, not done. The Pham comparisons in "Messages between agents" ("where theirs weighs agents by
  distance", the sentence on the image network if it comes back) and the memory paragraph in Score the moves.
* **Readability of the target.** "Relation to earlier work" is one paragraph of about 30 lines with no headings. Give each
  paper its own `\paragraph`. Not done.

## 13. The slots and the mask (A246, tmp copies)

The reader found "With $d_{\max}$ ... there are $d_{\max}+1$ slots. At a vertex with fewer exits, the empty slots get
$-\infty$ before the softmax" heavy. Found while checking it: `\mathcal{U}_i` and `d_{\max}` were used in `eq:mask`
and in the game tuple but defined only in the notation table, so the text never introduced them.

Done in `4.Method_tmp.tex`. One short paragraph in plain words defines the list of choices (wait and $d_{\max}$ numbered
moves, called $\mathcal{U}_i$), says that numbers with no exit are not moves, and says the action mask switches them off.
The lead-in of the equation is shorter and says the claim mask is added the same way.

Done in `4.Implementation_tmp.tex` ("The outputs"). The slot detail, moved with its wording kept. Slots filled in increasing
vertex number as in van Knippenberg et al., the order does not change what the policy learns, $d_{\max}+1$ slots, empty
slots get $-\infty$ before the softmax.

Open. `eq:mask` still holds both masks in one display, so the claim mask appears before its section. Option, not done:
show only the action mask here and let "How agents choose" add the claim mask.

## 14. Why the network section feels heavy (review of the tmp copy, 2026-12-15, nothing applied)

Size today. About 1 960 words, 6 numbered equations and 3 figures between "The network" and "How agents choose".
35 paragraphs. The opening (paragraphs before the first subheading) is about 470 words.

Causes.

1. **Told three times.** The policy overview, then the opening of The network, then each subsection. The opening
   describes the parts, and each subsection describes them again.
2. **Four levels in one stream.** Idea and reason, formula, engineering (the numbered list and the mask, the form of the
   heads), comparison with other papers, and training (PPO, actor and critic, how the error reaches a sender).
3. **Too many new names close together.** More than twenty. Update from neighbours, Agent vector (box and result),
   Score the moves, embedding, layer, reach, window, field of view, neighbour mean, message mean, pooled mean, summary,
   move head, wait head, value head, action mask, claim mask, communication graph, message, pointer.
4. **Words used before they are defined.** Pooled mean (reach paragraph), PPO and actor and critic (opening), claim mask
   (equation lead-in), messages (opening).
5. **An optional part in the middle of the main path.** Messages (about 400 words) sit between Update from neighbours
   and the agent vector, and only the decentralised controller uses them.
6. **One overloaded paragraph.** The first paragraph of Score the moves is 202 words with six ideas.

What the reader has at this point. The Problem Formulation (agents, controllers, windows, legal moves), the Background
(message passing, GCN, PPO basics) and "What an agent sees" (observation, features, crowding).

| What the reader needs here | Verdict |
|---|---|
| The shape: features, embeddings, one vector for the agent, a score per move, probabilities | Needed. Already in The policy, so the opening of The network need not repeat it |
| What one layer does, the reach, and the window being larger than the reach | Needed. Keep as is |
| Why a graph network, the mean, no edge features, both directions | Needed, with the reasons. Keep |
| How the agent vector is formed and what each controller adds | Needed. Keep, short |
| Why each move is scored from its own vertex | Needed. Keep |
| That only legal moves get a probability | One sentence. The equation and the list belong with the claim mask in How agents choose |
| Actor and critic, PPO, the form of the heads | Not yet. Learning section and Implementation |
| How the error reaches the sender of a message | Not yet. Learning section |
| Comparison with Kipf, van Knippenberg, Pham | Not needed. Discussion |

Implementation check. Moved already: slots, their order, minus infinity, padding, sizes, widths, RLlib. Left in the Method
that is engineering or later content: "a feed-forward network, a stack of fully connected layers" and "three small
feed-forward networks, called heads"; PPO and actor and critic in the opening; the sentence on how the error reaches the
sender; the list and mask mechanics ($\mathcal{U}_i$, $d_{\max}$, eq:mask). No numbers (widths, 9, 32, L=2) are left in
the section.

Proposed, in order of benefit. About a third of the words go.

A. Cut the opening to one short paragraph. The parts are told in The policy and in the subsections.
B. Put the heads and the actor and critic wording next to Figure heads in Score the moves.
C. Drop the PPO sentence from the opening. Keep "all agents share one network".
D. Update from neighbours. Keep the Gilmer credit and the three design reasons. Move the Kipf and van Knippenberg sentence to
   the Discussion paragraph.
E. Messages. Keep the place. Cut the pointer to RQ4, the learning sentence, and the Pham sentence (to the Discussion).
F. Masks. One sentence in Score the moves. The list ($\mathcal{U}_i$, $d_{\max}$) and eq:mask move to How agents choose, next to
   the claim mask, which already says "on top of the action mask".
G. Split the first paragraph of Score the moves, reason, then formula, then the messages variant.
H. Say "round" or "layer" once. The Background says round, the Method says layer.

Decisions for the author. (1) Move the mask equation to How agents choose, yes or no. (2) Keep messages in the middle of
the path, or after Score the moves with a forward pointer from the two equations.

## 15. Flow pass applied to the tmp copies (A246, 2026-12-15, later)

Decisions of the author. The mask stays in the Method, because the rule is part of the model and only the mechanism is
engineering (already in the Implementation). Messages keep their place. "Update from neighbours" keeps its title, for two
reasons. It says what the step does, and the plainer "message passing" would clash with the messages between agents.

PPO is the Method (Learning). RLlib is the Implementation. So the network section only points to Learning.

Applied to `4.Method_tmp.tex`. The section is about 1 590 words, down from about 1 960, and the Method is 22 pages.

* The opening is one paragraph. It ends with the credit to van Knippenberg et al. and PRIMAL, and says the local view keeps the
  input the same size for the decentralised controller only (it said "any warehouse", which is wrong for the centralised window).
* The reasons for reading the own vertex are in "The agent vector", with the crowding.
* The heads, the actor and critic wording and the reason for the shared agent vector are in "Score the moves", next to the figure.
* The PPO sentence is gone from the opening.
* The sentence on how the error reaches a message's sender is in Learning, wording kept.
* "Update from neighbours" starts with the pointer to the graph neural network of the Background.
* The reason for the mean is said once. The sentence on learned functions no longer needs the Kipf comparison.
* The softmax sentence links the scores to the probabilities, then the mask paragraphs.

Moved to `5.Discussion_tmp.tex`, Relation to earlier work: the Kipf sentence (joined to the van Knippenberg paragraph) and
a new paragraph "The messages against Pham et al.".

`3.Background_tmp.tex`: round is now layer in the graph network section, so the Background and the Method use the same word.
Appendix B and H still say rounds, and the notation tables still say pooled readout.

Open. One sentence in the Implementation on the form of the small networks. The tag A246 has no GAPS entry. The
`gnn_encoder.py` docstring and the figure box names are not touched.

## 16. The form of the small networks (A246, `4.Implementation_tmp.tex`)

Added to "The network" of the Implementation, after the sizes: "NBR and UPD are each one linear layer followed by a ReLU,
applied to their two inputs joined end to end. Each head is one hidden layer of 32 with a ReLU, followed by a linear layer that
gives one number." Checked against `GNNEncoder.__init__` (`Linear` plus `ReLU` on the concatenation, for both) and
`_network` in `base_model.py` (`Linear`, `ReLU`, `Linear` to one output). Built, no errors.

Still open. The Implementation says "rounds" in this paragraph and in the figure caption, the Method and Background tmp say
"layer". The Implementation also uses "layer" for a layer of weights ("Every layer is 32 wide"), so a swap needs a decision.

## 17. "Layer" in the Implementation too (A246, `4.Implementation_tmp.tex`)

Message passing "rounds" are now "layers" in "The network" of the Implementation: the two layers in the first paragraph, "the
number of message passing layers" in the sentence on tuning, and the caption of the update figure. "Every layer is 32 wide" is
now "All embeddings are 32 wide", so "layer" has one meaning there. The two "rounds" in Computational cost (zones choosing in
turn) are a different thing and stay. The update figure source `architecture_update.tex` only says "round" in comments, so the
figure needs no redraw.

Still saying "rounds" for message passing. `B.Parameters.tex` (the row for L), `H.Training.tex` (the rounds paragraph and its label
`app:cal:rounds`), the notation tables, and the `gnn_encoder.py` docstrings and `num_rounds` config name.

## 18. A figure for the reach example, and "layer" and "pooled mean" in the appendices (A246, tmp copies)

**Figure.** `fig:reach`, source `thesis-progress/scripts/images/update_reach.py`, output `thesis-progress/scripts/Images/update_reach.png`
(run from the workspace root with `PYTHONPATH=thesis-progress/scripts/images ~/.venvs/rl/bin/python ...`). It replaces both pointers to
the observation figure in "Update from neighbours". Three rows, the vertex features and after layer 1 and layer 2, on a stretch of aisle
with $a_2$, $v$, $a_1$ and the vertex after $a_1$ (vertices 86, 87, 88, 89 of the observation figure). A vertex is shaded when it holds
something about $a_2$. The script asserts the rule, a vertex at distance d from $a_2$ is shaded after r layers if d is at most r, which
is the reach of `eq:msgpass` and matches the check on the real encoder (exactly 0 beyond L, Appendix H). Viewer style from `base.py`
(white aisle circle, agent in the agent colour), no text except three short row titles and the vertex names. The caption gives the
reason for the shading. Not copied to `thesis/Images`, the tmp Method reads it from `scripts/Images`.
Earlier toy figures were rejected on 2026-12-13, so the author should look at this one before it goes into `4.Method.tex`.

**Words.** New tmp copies, none of them included by `main.tex`: `A.Notation_tmp.tex`, `2.Notation_tmp.tex` (rounds to layers, the agent
vector for $z_i$, the message mean and the pooled mean for $\bar h_i$), `B.Parameters_tmp.tex` (the row for L, and "pooled mean"),
`H.Training_tmp.tex` (rounds to layers throughout, "the reach of the network", agent vector, embedding, pooled mean; the heading and the
text of the layers paragraph, the label `app:cal:rounds` is kept so the references hold). All build with no errors.

Left as it was. "communication rounds" in `B.Parameters.tex` (hops a message travels, a different thing), the L=4 pilot comment in H,
`gnn_encoder.py` docstrings and the config name `num_rounds`.

## 19. Applied to the chapters (A246, 2026-12-15, later)

The author asked for the tmp copies to go into the real files. Done for the Method and for the seven files that carry moved or
re-worded text, so nothing was lost: `5.Discussion.tex` (the moved comparisons), `4.Implementation.tex` (the moved slots and the form
sentence), `3.Background.tex`, `2.Notation.tex`, `A.Notation.tex`, `B.Parameters.tex`, `H.Training.tex` (layer and pooled mean).

* Old versions saved to `thesis-progress/archive/temp/before_A246_2026-12-15/` (ten files, the two old figures included). The real files had
  uncommitted work, so git alone would not have held them.
* The Method keeps `\graphicspath{{\subfix{../Images/}}}`. Three figures copied to `thesis/Images`.
* The tmp files and their build outputs are deleted after checking they equal the real files (the Method differed only by the graphics path).
* Full `bash build.sh`, 98 pages, no errors, no undefined references, no duplicate labels. The moved paragraphs and the new figure are in `main.pdf`.
* `GAPS.md` has the entry A246 and `SESSION_CONTEXT.md` a short section at the top.

The Implementation figures. `architecture_update.pdf` and `architecture_heads.pdf` redrew the Method figures (`network_stack`, `network_score`).
They only added "Linear, ReLU" and "x2", which the sentence on the form of the small networks says. The two figures are commented out in
`4.Implementation.tex` (old lines kept as comments), and the text now points to `fig:networkstack` and `fig:heads`. The files stay in
`thesis/Images` and `scripts/images`, unused. The Implementation keeps its table of sizes (`tab:impl:network`). Option, not done: a table of
sizes per module (NBR and UPD per layer, the three heads with the input of each), which would give the Implementation something the Method
does not show. A242 asked for no numbers in figures, a table is another matter.

## 20. Window against reach in the Discussion, the architecture files, and other work outside Related Work (2026-12-15, later)

**Discussion.** `\paragraph{What the network can use of what it sees.}` is in `5.Discussion.tex` after "What the controllers know of each other's
moves", as drafted in section 8 but without the sentence on the pilot with four layers, and with "reach" as the Method now defines it. The pointer to
Appendix H (`app:cal:rounds`) sits on the sentence with the reach and the five steps. Chapter builds with no errors. Add the L = 4 sentence when the
pilot is in Appendix H.

**Architecture files.** No chapter or appendix uses any `architecture*` figure now. In `thesis/Images`: `architecture.pdf`, `architecture_compact.pdf`,
`architecture_network.pdf`, `architecture_update.pdf`, `architecture_heads.pdf`. In `thesis-progress/scripts/images`: ten `.tex` sources, `architecture_simple.py`
(called by `figure.py` and mentioned by `flow.py`), and twelve build files (`.aux`, `.log`, `.fls`, `.fdb_latexmk`). In `scripts/Images`: eight outputs.
Proposal, nothing deleted. (1) Delete the twelve build files, they are generated. (2) Remove the five PDFs from `thesis/Images`, the Overleaf folder, the sources stay.
(3) Move the ten sources and the eight outputs to an archive folder in `thesis-progress/archive/`, keep `architecture_simple.py` until `figure.py` and `flow.py` are checked.

**Other work outside Related Work.** Scan of the chapters and appendices (all cited sentences read). Most citations are credits, one clause ("as in", "the measure of"),
and belong where they are. Candidates that describe or compare other work:

| Where | What | Proposal |
|---|---|---|
| Discussion, Relation to earlier work, the Pham part | How Pham et al. reward (team reward, crowd reward, the blocking target), their ablation at 32 and 64 agents, their training size | Facts to Related Work (Pham paragraph, which has only 4 agents). The Discussion keeps the comparison with the thesis results |
| Discussion, same paragraph, the van Knippenberg part | "route with a GCN up to 128 agents" | One clause to Related Work |
| Pham's message ablation | Stated in Related Work (4 agents), Experiments (4 to 64 agents, 4 to 11 points) and Discussion (every size) | State once in Related Work with the full range, a pointer elsewhere |
| Method, Learning | "Sartoretti et al. tried one for the agents within one field of view" | The fact to Related Work (PRIMAL), a credit clause stays |
| Method, Score the moves | "PRIMAL and Pham et al. both give their agents a memory" | The reason for no memory stays, the description goes to Related Work |
| Method, reward | "no collision penalty, unlike van Knippenberg et al. There a collision happens and ends the episode..." | Duplicates the Discussion paragraph. Keep the reason, cut the comparison |
| Problem Formulation | Three clauses on how Ma et al. and Krnjaic et al. differ (task waits until the shelf is reached, whole order on one tour, re-tasking) | PF should hold definitions only (A176). Gather them in one Discussion paragraph on how the model differs from theirs |
| Appendices G, H, I, D | Parameter sources and the reproduction of Token Passing | Stay. Appendices justify values and checks |

Rule used. A credit stays where the idea is used. A description of what a paper did goes to Related Work. A difference between a paper and the thesis goes to the
Discussion. Nothing is moved yet.
