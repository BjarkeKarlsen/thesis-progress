# MOVES_A285, text cut or tightened in the Setup, word for word

2026-12-18. Log entry: `GAPS.md` [A285]. Backup of the Setup before the merge: `thesis-progress/archive/temp/before_A285_2026-12-18/5.ExperimentalSetup.tex`.
Reviewed in a temporary copy with a green and red comparison, merged on the author's word ("merge the cuts"). Nothing was moved to another place. Every cut either repeats a sentence that stays in the thesis or is an example.

## 1. Factors and design, one sentence cut (the Discussion says it)
```latex
A result compares the controllers as
a whole, so it cannot say which of their three differences caused it, the window, the
order of choosing or the credit (Table~\ref{tab:controllers}). % [A245]
```
Where it is said: `5.Discussion.tex`, the paragraph What the controllers know of each other's moves ("The comparison of the controllers therefore mixes three things ... The thesis does not separate them").

## 2. The warehouses and the orders, two sentences made one
```latex
Drawing the workstation for each line instead would have spread an order over several categories. % [A39] [A46]
The shelves that demand storage ranks best would then be hardly closer to a workstation than an average shelf
(Appendix~\ref{app:demand:workstation}). % [A245]
```

## 3. Locks, the paragraph tightened
Old text:
```latex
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
Cut: the sentence "The lock threshold is 200 steps at every fleet size, while the stall length follows the load." The first sentence of the paragraph and the Stalls paragraph say the same.

## 4. The keep-up check, one paragraph made one sentence and one example cut
Old first paragraph (the one the old comment said repeats the paragraph above):
```latex
The check \eqref{eq:throughput} counts every task the fleet finishes in the % [A96] [A134] moved from sec:pf:measures
measured steps, also one released before them. A fleet that fell behind
earlier still works through its older tasks, and that work is what shows
whether the queue grows or holds. With 900 tasks released in the measured
steps and 600 tasks finished in them, the share is two thirds and the queue
grows by 300.
```
Old last sentence of the next paragraph (an example):
```latex
Such a fleet with 800 orders waiting
for stock and 10 picks finished serves about one pick in eighty.
```
