# MOVES_A284, text changed or moved in the Setup (What is measured), word for word

2026-12-18. Log entry: `GAPS.md` [A284]. Backup of the Setup before the merge: `thesis-progress/archive/temp/before_A284_2026-12-18/5.ExperimentalSetup.tex`.
Reviewed in a temporary copy with a green and red comparison, merged on the author's word ("this looks like an improvement, you are allowed to put this in").

WARNING for any later merge. The temporary copies `5.ExperimentalSetup_gen_tmp.tex`, `5.ExperimentalSetup_alg_tmp.tex` and the other session's `5.ExperimentalSetup_tmp.tex` were copied before this merge and still hold the old table `tab:measures`. Never copy them over the live Setup. Merge them by exact-text replacement of their own changes only.

## 1. The measures table and its introduction (cut)

```latex
\paragraph{What else is measured.} Next to the order service time, a run reports the measures % [A176]
below. They explain the result and show what it costs.


% [A269] the table of the measures moved up from the end of the section, so that the reader meets the list first
Table~\ref{tab:measures} lists the measures. Makespan and success rate,
common in MAPF \citep{sartoretti2019primal,li2022pico}, are not used,
because a lifelong run has no moment at which every task is done. Collision
counts are not used either, since conflict resolution prevents every
collision by construction. % [A133] reporting line moved to 5.Experiments

\begin{table}[htpb]
  \centering
  \caption{The measures of a run, with the role each plays and
  where it comes from.}
  \label{tab:measures}
  \small
  \begin{tabularx}{\linewidth}{>{\raggedright\arraybackslash}X>{\raggedright\arraybackslash}p{0.25\linewidth}>{\raggedright\arraybackslash}X}
    \toprule
    Quantity & Role & Source \\
    \midrule
    served share \eqref{eq:throughput} & check & \citet{ma2017lifelong_mapf}, \citet{li2021lifelong} \\ % [A49] [A96]
    served share & result when a run does not keep up &  \citet{krnjaic2022warehouse_marl} \\
    $\bar\zeta_T$ \eqref{eq:meanservice} & result & order form of the service time of \citet{ma2017lifelong_mapf}, orders as in \citet{krnjaic2022warehouse_marl} \\ % [A68] [A245]
    mean service time of picks, $\zeta_j$ \eqref{eq:servicetime} & explains the result & \citet{ma2017lifelong_mapf} \\
    three parts of $\zeta_j$, $W_T$ \eqref{eq:split}, \eqref{eq:waiting} & explains the result & own split of the service time \\ % [A133] [A179] [A245]
    $\bar\delta_T$ \eqref{eq:crowding} & congestion & after \citet{pham2024optimizingcrowdawaremultiagentpath} \\
    mean service time of put-aways & reported cost & \citet{ma2017lifelong_mapf} \\ % [A50]
    $\kappa_T$ \eqref{eq:runtime} & reported cost & \citet{ma2017lifelong_mapf} \\
    orders and tasks finished per step, $\Lambda_T$ & reported next to the result & \citet{li2021lifelong}, \citet{krnjaic2022warehouse_marl} \\
    backlog $N_t$ & shows whether the queue grows & \citet{ma2017lifelong_mapf} \\
    lost units, stalls, locks & show a jam or lost stock & own measures \\ % [A245]
    \bottomrule
  \end{tabularx}
\end{table}
```

Where the content went: the two sentences on makespan, success rate and collisions stay in the new paragraph What else is measured. The roles of the table rows are said in the text, each measure where it is used. The Source column is gone, the citations are in the paragraphs that define each measure (Ma et al. for the service time, decision time and backlog, Li et al. and Krnjaic et al. for the throughput).

## 2. Orders finished (reordered, same content)

```latex
\paragraph{Orders finished.} The number of orders finished per timestep is % [A56]
reported next to the number of tasks finished per timestep, the throughput $\Lambda_T$ of the keep-up check. Tasks are not orders, % [A169]
and a storage rule that splits more order lines over several shelves
finishes more tasks without serving more customers.
```

## 3. Crowding, first sentence (an opening sentence added before it)

```latex
\paragraph{Crowding.} Congestion is measured by how crowded the space
around the agents was.
```

## 4. Lost units, Stalls and Locks (moved to How a condition is judged, after the keep-up check, wording unchanged)

Lost units:

```latex
\paragraph{Lost units.} A fleet that falls behind can lose stock. Stock keeps arriving for the orders, but it is picked late, so the shelves fill up and some pallets fit on no shelf. Such a pallet is lost (Section~\ref{sec:pf:storagerule}), and a line that waited for it waits for a later one. The share of the arriving units that is lost is reported next to the served share. % [A245]
```

Stalls and Locks, with the comment that stood above them:

```latex
% [A269] Stalls and Locks moved here from How a condition is judged, they are measures of a jam. They point to the keep-up check, which comes after
\paragraph{Stalls.} A fleet can also jam, so that for a stretch no agent % [A134] moved from sec:pf:measures [A147]
finishes a task. The keep-up check looks only at the whole measured % [A147]
window, so the jam is counted on its own as a stall. A stall is a % [A109] [A147]
stretch after the warm-up in which no agent finishes a task for longer than
a set length (Appendix~\ref{app:cal:stall}). It looks % [A147] [A118] [A179]
at the whole fleet and not at one agent, because one agent often waits by
plan, as under Token Passing, while a healthy fleet finishes tasks all the
time. It is counted because it says something about the controller rather
than about the load. The numbers of stalled runs are in Appendix~\ref{app:results:tests}. % [A147] [A118] [A179]

\paragraph{Locks.} A seed locks when two agents on neighbouring vertices both stand still, % [A136]
each holding its task, for 200 steps in a row. The threshold is set high on % [A136]
purpose. The measure only watches and never stops a run, so two agents that % [A136]
wait and then clear the way themselves do not count as a lock. It is set % [A136]
from Token Passing, which never deadlocks in these warehouses. Its agents % [A136]
wait at most 74 steps, at any fleet size, so that is how long normal waiting % [A136]
lasts. The threshold is almost three times as long and was fixed before the % [A136]
learned runs were counted. % [A136]
A lock is not a stall. A stall needs the whole fleet to stop finishing % [A147]
tasks, while a lock needs only two agents side by side, and the rest of the % [A147]
fleet may keep working. The lock threshold is 200 steps at every fleet % [A147]
size, while the stall length follows the load. % [A147]

A lock is a symptom with several causes. The layout, a controller's choice % [A136]
to wait and the queue behind the two agents all add to it, and the count % [A136]
cannot tell them apart. Stops shorter than 200 steps are not counted as % [A136]
locks and show up in the standing-still time instead. % [A136] [A245]


```
