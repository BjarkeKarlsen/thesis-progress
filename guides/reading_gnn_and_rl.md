# Reading guide, graph networks and reinforcement learning

A note for the author, not for the thesis. The thesis says only what a reader needs to follow the policy
(Method, The controllers). This note lists what to understand behind it, so that the text can stay short
without the author guessing. Written 2026-12-13. The links come from a web search. The papers marked
"background knowledge" were named from memory and are not checked against a source.

## What to understand but not write

Each point is one the Method uses. Read until you can explain it in a minute without notes.
- *Readout.* How all vertex vectors become one vector. It must give the same answer whatever order the
  vertices come in. The thesis reads the vector of the agent's own vertex, so it does not need a pooling
  rule, but the centralised mean term does.
- *Sum or mean over neighbours.* A sum grows with the number of neighbours, a mean does not. The thesis uses
  the mean so the vector has the same scale at every vertex.
- *Why $L$ rounds reach $L$ steps.* Each round only looks one edge away. This is the reason the field of
  view and $L$ go together.
- *Message passing and the graph convolution.* Gilmer et al. is the general form, Kipf and Welling is the
  special case with fixed weights from the degrees. The thesis learns the weights instead.
- *Pointer scoring.* One small network scores every move, so the number of exits does not matter. Compare
  with a fixed output layer.
- *Masking and PPO.* Why a $-\infty$ score before the softmax keeps the move out, and why the value head is
  only used in training.

## Track A, graph neural networks

Level 1, intuition
- [A Gentle Introduction to Graph Neural Networks (Distill)](https://distill.pub/2021/gnn-intro/). The best
  visual start. Pooling is gathering node embeddings and then aggregating them, usually by summing.
- [A Practical Tutorial on Graph Neural Networks (arXiv 2010.05234)](https://arxiv.org/html/2010.05234).
  Assumes no prior knowledge. Motivation, the maths and the main variants.

Level 2, readout and pooling
- Readout turns all node embeddings into one graph vector, $h_G = \mathrm{READOUT}(\{h_v\})$. It must be
  permutation invariant, for example mean, sum, max or attention pooling.
- [Graph Pooling and Readout Functions (apxml)](https://apxml.com/courses/graph-neural-networks-gnns/chapter-4-advanced-gnn-tasks-techniques/graph-pooling-readout).
  Sum, mean, attention and Set2Set. Readout is the final aggregation, pooling is intermediate coarsening.
- [Pooling in GNNs, part 1 (Filippo Bianchi)](https://filippomb.github.io/blogs/gnn-pool-1/). A gentle
  overview of the families of pooling methods.
- Terminology differs between papers. In the MPNN formulation of the practical tutorial, "readout" even
  names the per-node update. Check each paper's definition.

Level 3, theory
- [Hamilton, Graph Representation Learning](https://www.cs.mcgill.ca/~wlh/grl_book/files/GRL_Book.pdf).
  Free. A technical synthesis of the GNN formalism.
- Battaglia et al., "Relational inductive biases, deep learning, and graph networks". The general graph
  network framework, cited in Hamilton.
- "The logical expressiveness of graph neural networks" (ICLR 2020), also cited there.

## Track B, reinforcement learning

Foundations
- Sutton and Barto, *Reinforcement Learning: An Introduction*, 2nd edition. Free PDFs
  [at Stanford](https://web.stanford.edu/class/psych209/Readings/SuttonBartoIPRLBook2ndEd.pdf) and
  [at CMU](https://www.andrew.cmu.edu/course/10-703/textbook/BartoSutton.pdf).
- Chapters 1 to 6 first (MDPs, dynamic programming, Monte Carlo, TD learning), then 9 to 13 (function
  approximation and policy gradients).
- The DeepMind x UCL Introduction to RL lectures (2015) as a video companion.

Deep RL and PPO
- OpenAI Spinning Up. A short curriculum to read beside running code, with VPG, TRPO, PPO, DDPG, TD3 and SAC.
- Then the original papers, from background knowledge: TRPO, PPO (Schulman et al.) and GAE.

Multi-agent RL (background knowledge)
- The MARL book by Albrecht, Christianos and Schafer, then the MAPPO and QMIX papers.

## Bridge, graph networks in RL

The usual pattern is a graph encoder that gives node embeddings per agent or per graph, then a readout, then a
policy or value head. A graph-level critic needs a permutation-invariant readout. A per-agent actor can use
the node embeddings directly, which is what the thesis does.

Suggested order
1. Finish Distill and the apxml readout page.
2. Sutton and Barto up to policy gradients.
3. Spinning Up, the PPO part.
4. Hamilton's GNN chapters.
5. Papers on GNN-based MARL (search "graph neural network multi-agent reinforcement learning survey").
