# MOVES_A283_A287, training text in the Setup and the threat to validity in the Discussion, old text word for word

2026-12-18. Log entries: `GAPS.md` [A283] and [A287]. Backups before the merge: `thesis-progress/archive/temp/before_A283_2026-12-18/5.ExperimentalSetup.tex` and `thesis-progress/archive/temp/before_A287_2026-12-18/5.Discussion.tex`.
Reviewed in temporary copies with green and red comparison PDFs, merged on the author's word ("you are allowed to merge both"). Both files were replaced by the reviewed copies, the live files were unchanged since the copies were made.

## Setup, 6.4 How the controllers are trained, the Training paragraph (the split of the seeds became the first line of the algorithm)
```latex
Each seed is its own warehouse. Before any run starts the seeds are split % [A128] [A138] moved from sec:method:training
three ways. Training seeds are played in training, validation seeds choose % [A128]
the checkpoint and test seeds give the results. % [A128]
% [A157] [A179]
```

## Setup, Two stages (rewritten with the reason for the second stage, the author's account, and the equal-budget reasoning)
```latex
A first run plays 500\,000 steps on episodes of 2000. A second run starts % [A128]
from the weights of the first and plays 2\,000\,000 steps on episodes of % [A128]
16\,000. Starting from the weights of the first run saves training time. The episodes of the second % [A128]
run are longer than an evaluation run, 10\,000 steps, so a fleet that falls % [A128]
behind over an evaluation run also falls behind in training and in the % [A128]
validation that chooses the checkpoint. How the two stages were chosen is % [A128]
in Appendix~\ref{app:training}. % [A128]
```
Cut: "Starting from the weights of the first run saves training time." No test of it exists in the records.

## Setup, The checkpoint (the rule moved into the algorithm, the paragraph points to it)
```latex
\paragraph{The checkpoint.} Every saved checkpoint, one every third iteration, plays 5 validation % [A121] [A157] [A179] [A245]
seeds, warehouses no run trains or is tested on. Of the checkpoints that % [A121]
keep up on every validation seed, the one with the shortest mean pick % [A121]
service time is tested. If none keeps up, the one with the highest % [A121]
throughput is tested. Only that checkpoint plays the test seeds, so the % [A121]
reported numbers choose nothing (Appendix~\ref{app:cal:checkpoint}). The % [A121]
training return is not used, because the shaping term of the reward % [A121]
dominates it. % [A121]
```

## Discussion, the threat to validity (retitled One training run per rule, trained on top of a first run)
```latex
\paragraph{One training run per rule.} Each storage rule has its own trained
policy (Section~\ref{sec:method:training}). The gain of a rule therefore compares
two whole systems, the rule with its policy, and part of it can come from
training. Each controller and rule has one training run, started from the
policy of its first run, and several runs were still improving when
training stopped (Figure~\ref{fig:exp:learning}). So a rule whose policy
does better may only have had a better run, and several runs per rule,
some from random weights, would be needed to tell the two apart.
```
