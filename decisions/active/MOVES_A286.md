# MOVES_A286, text cut or tightened in the Implementation, word for word

2026-12-18. Log entry: `GAPS.md` [A286]. Backup of the Implementation before the merge: `thesis-progress/archive/temp/before_A286_2026-12-18/4.Implementation.tex`.
Reviewed in a temporary copy with a green and red comparison, merged on the author's word ("I like the cuts, and you are allowed to merge it"). Two items of the cut sheet were not applied: the sentence "An agent is only accepted onto an empty vertex ..." in Resolving clashes (it is the argument for "no collision remains") and the Token Passing clause "The path keeps clear of the paths already in the token ..." (it is how the planner avoids clashes).

## 1. Setting up a run, replay (two paragraphs made one, one sentence cut)
```latex
A run can be replayed exactly under the same seed. The policy draws one action for each agent, and each agent's draw has its own stream. The stream is seeded from the episode seed, the timestep and the agent. So one agent's draw never shifts another's. The orders, the docks and the starting stock each have a stream of their own too. A change in one place never moves the draws of another.

Conflict resolution adds no randomness. It is a fixed function of the state, which includes the priority order. The priority order is drawn once per run from the episode seed. So two runs with the same seed and the same moves make the same decisions, which is what a comparison on the same seeds needs.
```
Cut: "A change in one place never moves the draws of another." The rest is in the new single paragraph.

## 2. Setting up a run, the two tables
```latex
Two tables are worked out once a warehouse is built. The first holds the distance between every pair of vertices. The second is for the learned controllers. It holds the window of every vertex, which means the vertices an agent there would read and the moves it would have. Both depend only on the code, the settings and the seed. So they are built once for every seed before training starts and kept on disk. A machine that trains or tests a policy reads them, or builds them itself.
```

## 3. The stages, the first two sentences of the paragraph (the reason is now in item 2)
```latex
The graph never changes during a run. The shortest distances built with the warehouse therefore serve the whole run. Both \nref{eq:potential} and the pickup rule use them every timestep, and \nref{eq:storagegreedy} uses them at every storage update.
```

## 4. Choosing a move with the network, the size sentence and the weights table
```latex
\textbf{Size.} The number of weights depends on the controller (Table~\ref{tab:impl:network}). The encoder has 6\,112
weights in every case and the heads make up the rest.
% [A262] the width of z_i is cut from the table, it follows from what the Method puts into the vector

\begin{table}[htbp]
  \centering
  \small
  \caption{The number of weights of the network.}
  \label{tab:impl:network}
  \begin{tabular}{lr}
    \toprule
    Controller & Weights \\
    \midrule
    Decentralised, no messages & 10\,499 \\
    Decentralised, with messages & 14\,595 \\
    Centralised and section-based & 13\,571 \\
    \bottomrule
  \end{tabular}
\end{table}
```
The three numbers are in the new sentence: 10 499, 14 595 and 13 571 weights, and 6 112 for the encoder.

## 5. Two roadmap sentences (cut, they described the text)
```latex
This section says what the code does in a step, how tasks are assigned and stock is placed, how clashes are resolved, and how each kind of controller chooses a move.
```
```latex
This part says how the code is checked, what a run writes down, and how the time of a decision is taken.
```
