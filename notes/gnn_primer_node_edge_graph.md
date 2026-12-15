# GNN primer for the network section: node, edge and graph, pooling, and why we read our own vertex

Note for the author, 2026-12-15. Not thesis text. Written to read up on the parts of graph networks that the
Method section "The network" relies on. The companion note `network_readout_decisions_2026-12-15.md` holds
the decisions, the terms and the draft for the Discussion.

Status marks. **Checked** means I read it in a paper or in our code in this session. **Memory** means I
believe it but have not looked it up, so check it before it goes into the thesis.

---

## 1. What a graph network gives you: one vector per vertex

A graph network does not give one answer for a graph. It gives **one vector for every vertex**. That vector is
called the vertex's *embedding*. It is a list of numbers, here 32, that summarises the vertex and its surroundings.

Everything after that is a choice about what to do with those vectors. You can read one of them, read two of
them together, or combine all of them into one. These three choices are the three "levels" in section 3.

In our code the vectors are `h` in `models/gnn_encoder.py`, and the thesis calls the final ones $h^{(L)}_v$.
Checked.

## 2. Rounds, and how far a vertex "knows"

A vertex starts with its own row of numbers (our nine vertex features). In each *round*, every vertex looks at
its neighbours and updates what it holds. The words "round", "layer" and "message passing step" mean the same
thing. You et al. say "message passing layer". Checked.

A small picture. Five vertices in a line, `A - B - C - D - E`. Only `E` has an agent on it.

* Round 0. Only `E` knows about the agent.
* After round 1. `D` knows too, because `D` heard from its neighbour `E`.
* After round 2. `C` knows.
* `A` and `B` still know nothing.

After $L$ rounds a vertex has heard from vertices at most $L$ steps away. This distance is the vertex's
*receptive field*. Information cannot jump further than one step per round.

In our model $L = 2$, and the agent can see $d_{\mathrm{obs}} = 5$ steps. So the window is 5 steps, but a
vertex's vector only reflects 2 steps around it. The move score also reads the vector of the vertex the move
leads to, which reaches one step further, so 3. This is checked on the encoder (Appendix H, rounds paragraph).

## 3. Three kinds of task: node, edge, graph

The Distill introduction to graph networks names these three levels. Checked.

| Level | The question | What you read |
|---|---|---|
| Node | What is true of this vertex? | The embedding of that vertex |
| Edge | What is true of the link between two vertices? | The two end embeddings, joined |
| Graph | What is true of the whole graph? | One vector that sums up all vertices (a pooled vector) |

Our decision is node level and edge level, not graph level.

* "Where am I and what is round me" is a node question. We read the embedding of the vertex the agent stands on.
* "How good is the move from here to there" is an edge question. We join the embedding of here with the
  embedding of there and score the pair.

Joining the two end embeddings and putting them through a small network is the usual head for edge
prediction. Memory.

## 4. Pooling and readout: one vector for the whole graph

To get a graph-level answer you must **pool** all the vertex vectors into one. The usual ways are the mean, the
sum and the max. In Gilmer et al. 2017 this step is called the *readout*. In the Distill article it is called
*pooling*. Gilmer is Memory, Distill is Checked.

What pooling gives you.

* The result has the same size for a graph of any size.
* It does not depend on the order in which the vertices are listed.

What pooling costs you.

* It forgets **which vertex** each part came from. The result says "the graph is somewhat busy", not "the busy
  part is on the left".

Our code pools only in the centralised and section-based arms. It takes the mean of $h^{(L)}$ over the
vertices the controller owns (`_readout` in `gnn_encoder.py`).

## 5. Invariant and equivariant, with numbers

This is the idea behind the argument for our design. Two words.

* **Invariant.** If you shuffle the input, the output does not change. A pooled vector is invariant to the
  order of the vertices.
* **Equivariant.** If you shuffle the input, the output shuffles in the same way. The score of each exit
  should be equivariant. If you swap the order in which two exits are listed, their two scores should swap and
  nothing else should change.

A worked example. An agent stands at a junction with two exits, north and east. North leads towards the
target. Say the network has made these vertex vectors (tiny, two numbers each, made up):

* north vertex: $(1, 0)$
* east vertex: $(0, 1)$

**Design A, pool, then output one number per slot.** The mean of the two vectors is $(0.5, 0.5)$. That is
the same whichever exit is listed first. A network that reads only this and outputs "slot 1, slot 2" cannot
know whether slot 1 is north or east. It cannot prefer north on purpose. The pooled vector has lost the
information that matters.

**Design C, ours.** Score each exit from its own vector. $\mathrm{score}(1,0)$ and $\mathrm{score}(0,1)$ are two
numbers, and each stays attached to its exit whatever the listing order. After training, $\mathrm{score}(1,0)$
can be high. This is why the thesis says the numbering of the exits "does not affect what the policy learns".

So the score of each move has to come from something that belongs to that move. A pooled vector alone cannot
do it. This is a property of the task, not a taste.

## 6. Why we also read the agent's own vertex

An exit is good or bad *from where the agent stands*. The network needs to know which vertex is "me".

Our vertex features do not say. The feature `occupied` means "**another** agent stands here", and the agent's
own vertex is left out (thesis, "The vertex features", and `environment/observation.py`, where the occupied set
excludes the agent itself). So the agent's own vertex looks like any empty vertex.

We tell the network who "me" is by **where we read**. The agent vector is built from the embedding of the vertex
the agent stands on. A pooled vector could not do this, because pooling forgets which vertex was which.

This is fine as it is. The network knows the agent's place through the read, not through a feature.

## 7. Scoring each candidate: the pointer pattern, and who else does it

Score every candidate with the same small network, then softmax over the scores. Illegal candidates get
minus infinity first (our action mask).

Checked in this session, from the PDFs:

* **Khalil et al. 2017 (S2V-DQN, arXiv 1704.01665).** The score of a candidate node is a function of the
  *pooled embedding over the entire graph* joined with *the embedding of that node*, equation 4 of the
  paper. This is our pattern exactly, a pooled part plus a per-candidate part.
* **Kool et al. 2019 (attention model, arXiv 1803.08475).** "The graph embedding is computed as the mean of
  the final node embeddings", and both the node embeddings and the graph embedding go into the decoder, which
  scores the nodes. The context also holds the embeddings of the first and last node, which is their version
  of "where I am".
* **Gasse et al. 2019 (branching, arXiv 1906.01629).** "applying a final 2-layer perceptron on variable
  nodes, combined with a masked softmax" over the candidate variables. Per-candidate scores with a mask and
  no pooling at all.
* **Vinyals et al. 2015 (pointer networks).** Memory. The thesis already cites it for scoring each input
  position and taking a softmax over the scores.

None of these are MAPF papers. They show that "per-candidate score, optional pooled context" is a normal
pattern for choosing a node. They are not evidence that it works for our warehouse.

## 8. Mean, sum and max inside the rounds

Inside each round a vertex has to combine its neighbours' messages. We take the **mean**. Consequences.

* A vertex with two neighbours and a vertex with four give an input of the same size.
* The mean **cannot count**. Two busy neighbours out of two look like four out of four. The crowding number
  $\delta_i$ partly makes up for this.
* You et al. 2020 find that the sum is best on their tasks (`notes/network_vs_gnn_design_space.md`). Checked.
  Their tasks are supervised and not ours, so this is a hint only.

## 9. More rounds is not a free fix

If a vertex only knows 2 steps, one might think "use 5 rounds, so it knows the whole window". Three reasons it
is not that simple. The first two are Memory and general knowledge about graph networks, not measured here.

* A deeper network is harder to train, and PPO is already noisy.
* With the mean, many rounds make neighbouring vertices' vectors more and more alike (*over-smoothing*), so
  the vertex vectors of the different exits become harder to tell apart. This is exactly what the move score
  needs.
* Cost. Every round is run for every agent on every step.

Our own evidence is one run. In the pilot (decentralised, demand storage, 16 agents, 500k steps) $L = 4$ started
better than $L = 2$ and ended worse. Over the last ten training iterations, $L = 2$ finished about 165 tasks per
episode and $L = 4$ about 131. The episode return was 8 730 against 5 256. One run each, so a direction and
nothing more.

## 10. Where each piece sits

| Idea | Thesis | Code |
|---|---|---|
| Rounds, vertex vectors | `eq:msgpass` in "Update from neighbours" | `_embed_padded` in `models/gnn_encoder.py` |
| Own vertex read, mean of messages, pooled mean, crowding | `eq:readout`, `eq:message`, `eq:pooledreadout` | `encode_padded`, `_readout` |
| Score of each move | `eq:edgescore` | `PolicyValueHead.policy` in `models/base_model.py` |
| Action mask | `eq:mask` | in the RL module |

## 11. Reading list, with status

1. Distill, "A Gentle Introduction to Graph Neural Networks". Checked for the three levels and the word pooling.
2. You et al. 2020, `papers/2011.08843v2.pdf`. In the folder.
3. Khalil et al. 2017, arXiv 1704.01665. Read the passage of equation 4. **Not in the papers folder.**
4. Kool et al. 2019, arXiv 1803.08475, the encoder and decoder context. **Not in the papers folder.**
5. Gasse et al. 2019, arXiv 1906.01629, the policy part of section 4. **Not in the papers folder.**
6. Gilmer et al. 2017 (MPNN), the readout function. **Not in the papers folder.**
7. Xu et al. 2019, "How powerful are graph neural networks" (GIN), for sum against mean. Memory, not read.

The three arXiv PDFs of 3 to 5 are in the session scratchpad only, not saved. Copy them into `papers/` if you
want them next to the others.
