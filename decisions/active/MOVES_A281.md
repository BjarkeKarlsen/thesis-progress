# MOVES_A281, text that left the Method, word for word

2026-12-18. Log entry: `GAPS.md` [A281]. Backup of both files before the merge: `thesis-progress/archive/temp/before_A281_2026-12-18/`.
All of this text is gone from `thesis/Chapters/4.Method.tex`. The new text in `4.Implementation.tex` is in the subsection Assigning tasks and placing stock (`sec:impl:assign`) and in Choosing a move with the network.

## Move 1, ties (Method, Storage rules, paragraph Ties)

Old text, word for word (the margin tags of the old text were [A105] [A109] [A123] [A143]):

> Ties between SKUs go by index. Ties between shelves go by vertex index, both when stock is placed and when a line picks. When stock is placed, the plain trip of the shelf, the two legs added with no weight, is compared first. So each rule gives exactly one placement. The storage period, the congestion weight and the other storage values are set in Appendix~\ref{app:storagecal}.

What the Method says now: "A fixed rule breaks every tie, so each storage rule gives exactly one placement (Chapter~\ref{sec:implementation}, Assigning tasks and placing stock)."
Where the content went: the first four sentences to the Implementation, reworded for smoothness at the author's request. The last sentence (the pointer to the storage appendix) is cut, see Move 4.

## Move 1, same-step tie of tasks (Method, Task assignment)

> If two tasks came in at the same step, a fixed rule chooses between them, so that a run can be repeated exactly.

Where it went: the Implementation, paragraph Assigning tasks, reworded and made exact: "Two tasks that came in at the same step go by task index."

## Move 2, the vertex kind (Method, The vertex features)

> It is written as five numbers, each 0 or 1, with a 1 for the kind the vertex has.

Where it went: the Implementation, Choosing a move with the network: "The kind is written as five numbers, each 0 or 1, with a 1 for each kind the vertex has, and the other four features are one number each." Corrected, because the code allows a vertex several kinds.

## Move 3, how the demand rules learn a SKU's workstations (Method, Storage rules)

Old text, which was wrong against the code:

> The demand rules learn them from the SKU's first order line, which always goes to a workstation of that category.

Where it went: replaced by a paragraph in the Implementation, Where a SKU's picks go. Fixed storage knows the workstations from the start. The demand rules take the category that most of the SKU's order lines went to in the last storage period, or the last one seen if none came in. A SKU with no order line yet has none, and its pick trip is the mean over all workstations.

## Move 4, a cut with no new place

The sentence "The storage period, the congestion weight and the other storage values are set in Appendix~\ref{app:storagecal}." Reason: the Method holds no pointer to an appendix for a value (author, 2026-12-07), and the Setup says where the storage values come from.
