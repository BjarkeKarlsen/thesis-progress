# Moves of A262, text that leaves the Implementation chapter

Nothing here is applied. Each block is the text word for word, with its destination. Pointers to repair at the merge are listed at the end.

## M1 The generator design

To: Appendix D, subsection How a warehouse is generated (`app:instances:method`), in place of the line that points back here. The figure `fig:impl:warehouse` (`impl_warehouse.png`) is either moved with it or cut, because `fig:warehouses` in the same appendix shows the same warehouses. Your call.. Original lines 26 to 67 of `4.Implementation.tex` (2026-12-16).

```latex
A warehouse is built from aisles, not drawn by hand. The rack area is divided into blocks, and % [A179]
every block is four rack rows deep. Two-way cross lanes stand between
neighbouring blocks. A larger warehouse gets more blocks and more aisles, but
the blocks do not become deeper. This keeps every rack face within four steps
of a lane at every fleet size. Figure~\ref{fig:impl:warehouse} shows a generated
warehouse. % [A186] new sentence, the figure was not referred to

\myfig[htbp]{impl_warehouse.png}{A generated warehouse at 16 agents, with four rack blocks around a one-way loop.}{impl:warehouse}[0.95\linewidth] % [A157] thesis-progress/scripts/images/impl_warehouse.py [A179]

A pair of one-way lanes crosses the centre of the rack area. The lanes run in
opposite directions, and the two outer aisles join their ends, so together
they form a loop. No storage vertex, workstation, dock or parking vertex hangs
from the two lanes. Traffic can therefore travel along the lanes without waiting
behind an agent that is stopped at a parking vertex. Every edge outside the two lanes is
two-way. % [A229] checked against _build_v2, the leaves hang from the outer aisles and the walls, only the two lanes carry none

The idea of a generated graph with unit costs that is not a lattice comes from
\citet{vanKnippenberg2021}. Generating the graphs, rather than drawing them,
is what backs the claim that the model does not assume a lattice.

The shape is irregular inside each block. The two outer aisles connect the
lanes on both sides of the block. The inner aisles start at the lane on the
side of the block nearest the central loop and stop at lengths drawn from the
seed. Some of them are therefore dead ends. The cross lanes connect the blocks
and give routes between neighbouring aisles. A few links join neighbouring
aisles at rows drawn from the seed, never next to a lane or the loop.

Every storage, workstation, dock and parking vertex is a leaf, a vertex with
one edge to the walkable vertex beside it. Every storage vertex is a rack face
attached to the aisle beside it. A storage vertex may hold several SKUs, as
long as \nref{eq:feasiblestorage} holds. Workstations take rack faces and are also attached as leaves. They come in groups of
four neighbouring faces, each group around a rack face selected from the seed.
Placing the groups at different rack faces spreads the destinations of customer
orders through the warehouse rather than putting every order at the same wall. % [A229] groups of four, workstations_per_section in the fleet configs

The docks are spread along the left wall. A dock used by a put-away or % [A179]
a shipment is drawn from them, so inbound and outbound work is spread along the
wall and does not always use one place. The parking vertices are rack faces too. Once the
% [A229] was one corner, the fleet configs use dock_placement left_wall
workstations and storage vertices are placed, $m$ of the rack faces left are
spread evenly as parking vertices, so an idle agent always finds one nearby, and the rest are not built. No vertex has % [A179]
two roles.
```

## M2 How standing still is read, and the ties

To: Method 4.1 Storage rules, after the table of rankings (`tab:rulerank`), wording unchanged (agreed as D3 on 2026-12-09). The Method already says that shelf ties go to the lower vertex number, so the tie paragraph adds the SKU ties and the plain trip rule. The last sentence of the second block points to Appendix E.. Original lines 180 to 213 of `4.Implementation.tex` (2026-12-16).

```latex
\subsubsection{How standing still is read} % [A182] [A184] moved from the Method, text kept
% [A93] replaces the edge estimates of [A36]. [A123] what sec:pf:storage says is not repeated
This is the concrete form of the standing-still estimate $\hat\omega_t(v)$ defined in
Section~\ref{sec:pf:storagerule}, The storage rule, and used as the feedback of
Section~\ref{sec:layer-interaction}. % [A184]
A shelf's reading for one period is the mean steps stood still by the picks
from it that finished in the period, the standing-still part of their service
time, counted by the standing-still indicator~\eqref{eq:blocked}. A shelf sees only a few picks in one period, so one % [A123] [A134] [A135]
reading jumps up and down by chance. $\hat\omega_t(v)$ is the plain average
of the shelf's last five readings. Five is a practical smoothing choice. It
evens out one noisy period and still follows recent congestion, and the
number was not tuned. A shelf with no pick in a period keeps its average,
and a shelf with no pick yet reads 0. Formally, write $\bar W_s(v)$ for the mean % [A103] moved from sec:pf:storage
steps stood still by the picks from $v$ that finished in period $s$, and
$S_t(v)$ for the last five periods in which $v$ had such a pick. Then
\begin{equation}
  \hat\omega_t(v) = \frac{1}{|S_t(v)|}\sum_{s \in S_t(v)} \bar W_s(v) .
  \label{eq:standstill}
\end{equation}
Standing still is the simplest sign of crowding. It is % [A161] moved unchanged from sec:pf:storage [A182]
counted at the agent, and it needs no knowledge of the route. A pick that
goes round a crowded aisle does not stand still, so the time its detour
takes is not counted. The cost the rule wants to avoid is the time picks lose
on the way, and the average of five periods keeps one queue from deciding the
placement.

% [A38] [A123] the pickup paragraph is in sec:pf:tasks, the arrival-only reason in sec:pf:storage
\subsubsection{Ties and the storage period} % [A182] [A184] moved from the Method, text kept
Ties between SKUs go by index. Ties between shelves go by vertex index, both % [A105] [A109] [A123]
when stock is placed and when a line picks. When stock is placed, the plain
trip of the shelf, the two legs added with no weight, is compared first. So each rule gives
exactly one placement. The storage period, % [A143]
the congestion weight and the other storage values are set in
Appendix~\ref{app:storagecal}.
```

## M3 The storage period

To: Experiments 6.1, as the reason for the parameter $\Delta$ (beside Values), with a pointer to Appendix E (`app:cal:period`).. Original lines 215 to 219 of `4.Implementation.tex` (2026-12-16).

```latex
The slow clock of storage and the fast clock of the agents' moves make the storage period $\Delta$ (Section~\ref{sec:pf:replenish}) a parameter of the study. % [A161] moved unchanged from sec:pf:coupling [A184] pointer back to where it is defined
The storage rule sees only the average traffic of the period just ended. If
$\Delta$ is too short, the traffic has not settled before the next update,
so $F$ reacts to noise. If $\Delta$ is too long, $\hat\rho^{\mathrm{pick}}$ and
$\hat\omega$ are out of date by the time they are used.
```

## M4 How decision time grows

To: Experiments 6.2.8 Costs, in place of the sentence 'Decision time grows at the rates Section impl:cost explains', and before the measured values. Reword that sentence at the merge.. Original lines 342 to 372 of `4.Implementation.tex` (2026-12-16).

```latex
How fast decision time grows with the fleet follows from how often a % [A157]
controller runs its network in a step and how much of the warehouse each run
reads.

The decentralised controller runs its network once per step for all agents % [A157] moved from sec:exp:costs
together, and each agent reads only its own window. The window has the same
size at every fleet size, so the work grows only with the number of agents.

The centralised controller runs its network once for each agent, one after % [A157] moved from sec:exp:costs
another, and each run reads the whole warehouse
(Section~\ref{sec:method:choosing}). The warehouse grows with the fleet, so
doubling the fleet adds both runs and work in each run. % [A179]

The section-based controller runs the same chain inside each zone, with the % [A157] moved from sec:exp:costs
zones side by side. Its number of zones grows with the fleet, so up to 64
agents a zone keeps about five agents on average and each run reads only its
zone. Its time follows the busiest zone, not the average one. In each round
every zone chooses for one of its agents, so a step takes as many rounds as
the busiest zone has agents. A seed whose agents crowd into one zone
therefore takes longer.

In Token Passing an agent that takes a task plans its path around the paths % [A157] moved from sec:exp:costs
of all the others. So each assignment costs more as the fleet grows, and
there are more of them.

Most of a step goes into building the input, not into the network. Building % [A157] copied from app:results:scaling
it means looking up, for every vertex, the distance to the agent's goal, once
per agent. This work grows with the number of agents times the size of the
warehouse, the same as the runs of the network. A faster implementation of
the input would lower every time in Figure~\ref{fig:exp:time} but leave the
growth unchanged.
```

## M5 Sampled play and the order replay

To: Experiments 6.1, How a condition is judged, beside Measuring a condition. The second sentence says 'under the threats to validity in the Experiments chapter', so it needs rewording where it lands.. Original lines 449 to 456 of `4.Implementation.tex` (2026-12-16).

```latex
In the test the policy draws each move from its scores, as it did in training,
because that is the policy PPO trained. Taking the move with the highest score
would test a different controller.

The shipments still owed at the end of a test seed, counted under the threats
to validity in the Experiments chapter, come from a replay of the order stream
alone, without agents. The orders do not depend on the storage rule or the
controller, so one replay serves all of them. % [A186] reworded, it was a sentence that named the threats as its subject
```

## M6 The machine table

To: Appendix H (Training), a short paragraph on machines, label `tab:exp:compute` kept. The Implementation keeps one sentence with the key facts of the PC.. Original lines 415 to 431 of `4.Implementation.tex` (2026-12-16).

```latex
\begin{table}[htpb]
  \centering
  \caption{Machines used for training and evaluation.}
  \label{tab:exp:compute}
  \small
  \begin{tabularx}{\linewidth}{l>{\raggedright\arraybackslash}X>{\raggedright\arraybackslash}X>{\raggedright\arraybackslash}X}
    \toprule
    & PC & Lenovo & Kaggle, Colab \\
    \midrule
    use & training, evaluation, decision time & evaluation & training \\
    CPU & Intel i7-9700K, 8 cores & Intel i5-9500T, 6 cores & as provided \\
    memory & 32 GB & 12 GB & as provided \\
    GPU & NVIDIA RTX 2070 Super, 8 GB & none & Kaggle GPU or none, Colab NVIDIA L4 or T4, or none \\
    system & Linux 7.2 (Garuda) & Debian 13 & as provided \\
    \bottomrule
  \end{tabularx}
\end{table}
```

## Cut, not moved

The reason is the place that already says it.

- Lines 21 to 24, generator opening: replaced by two sentences.
- Lines 117 to 123, the reason the reward is worked out last: Method, Progress and finishing says a task handed out at the same step starts counting at the next.
- Lines 148 to 151, where the randomness lies: Problem Formulation, Limits of the model, Deterministic execution.
- Lines 230, 232 to 240: widths not tuned (Appendix B), critic sentence (Method), commented figures.
- Lines 295 to 297: well-formedness of Token Passing (the generator part says it).
- Lines 321 to 328: the drop-point and lock sentences (Discussion, One drop point per workstation).
- Lines 404 to 407: the warm start (Experiments, Two stages).
- Lines 437 to 441: seeds that never meet and the warm-up (Experiments, Training, and Warm-up and pairs).
- Line 470 to 478: the list of what each part of the archive holds, shortened.

## Pointers to repair at the merge

- `sec:impl:storage` in `B.Parameters.tex` line 33 points to the Method storage section once M2 lands.
- `sec:impl:cost` in `5.Experiments.tex` line 823: the sentence changes with M4. The label stays on Timing a decision.
- `sec:impl:generator` in `5.Experiments.tex` line 85 and `D.Warehouses.tex` lines 40 and 141: point to `app:instances:method` once M1 lands, and line 141 of D is replaced by the text.
- `sec:impl:reference` is kept (Token Passing as built), so its nine pointers hold. `sec:impl:validation`, `sec:impl:logging`, `sec:impl:training`, `sec:impl:code` and `sec:impl:controllers` are kept. `sec:impl:evaluation` is gone, nothing else cites it.
- Run `python3 thesis/tools/sync_xrefs.py --build` after the merge.

## Status 2026-12-16

M1 to M6 are applied to Method, Experiments, Appendix D, Appendix H and Appendix B (the Implementation merge). The owed-shipments replay paragraph (M5, second part) was cut, not moved, because the Discussion, Threats to validity, says it.

## M7 The mechanics of padding and batching (second pass, not applied)

To: Appendix H (Training), as a short paragraph on the network input, wording unchanged. The Implementation keeps three plain sentences on the size of the blocks, because the Costs part relies on them. The cap, the padding of the edges, the mask and the limit on messages are for rebuilding only.

```latex
\textbf{Padding and batching.} Windows differ in size, so every window is
padded to the same number of vertices, the cap. The cap is the largest window
among the warehouses in use, so nothing is cut, and a window above the cap is
an error. The edges are padded to the cap times the largest number of exits of
a vertex. A mask marks the real vertices and edges, and the padded ones carry
no weight in any mean. With communication on, a receiver and all the agents it
hears go through the encoder in one pass, because a message is the sender's own
vector from its own window. The limit on messages per receiver is one less than
the fleet, so no message is dropped. For the centralised controller the window
is the whole warehouse, so the padded input is much larger.
```
