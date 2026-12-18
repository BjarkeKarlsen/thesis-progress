# MOVES_A282, the generator paragraph and the map figure, old text word for word

2026-12-18. Log entry: `GAPS.md` [A282]. Backups before the merge: `thesis-progress/archive/temp/before_A282_2026-12-18/` (the Implementation and the Setup).
Reviewed in temporary copies with green and red comparison PDFs, merged on the author's word ("I approve the implementation changes"). The Implementation file was replaced by the reviewed copy (the live file was unchanged since [A281]). The Setup edit was made by exact-text replacement.

## Setup, The warehouses and the orders: the paragraph on the layout (cut, it is told once in the Implementation)
```latex
The layout is built so that the agents, not the building, decide the
result. Shelves, workstations, docks and parking spots each hang off an % [A62]
aisle by a single edge, so an agent standing at one never blocks the aisle
and no route passes through it. Appendix~\ref{app:instances:method} gives how a % [A57] [A43] [A157] [A179]
warehouse is built.
```

## Implementation, Setting up a run: the first paragraph (the last sentence replaced by the generator paragraph and the figure)
```latex
The seed decides everything random in a run. It gives the warehouse, the orders, the docks and the starting stock. The same seed always gives the same warehouse. Appendix~\ref{app:instances:method} tells how the generator builds it, and the sizes are in the experimental setup (Chapter~\ref{sec:exp:setup}).
```
New paragraph, figure and caption are in `thesis/Chapters/4.Implementation.tex` (label `fig:impl:generated`, the picture `impl_warehouse.png` of Appendix D with a new caption, "Four blocks of shelves stand on both sides of a one-way loop through the centre", the old caption said "around").

## Implementation, Setting up a run: the second paragraph (shortened, the edge in and edge out clause is cut because the new paragraph says a two-way edge)
```latex
The generator builds the aisles strongly connected and gives every shelf, workstation and dock an % [A252] code: instances/generator.py, the constructive condition
edge in and an edge out. So every vertex can reach every other, as the model requires. 
```

## Implementation, Choosing a move with the network: one orienting sentence added for a reader without graph knowledge
Old first paragraph:
```latex
Every learned controller runs the network of Section~\ref{sec:method:model}. It has two learned parts. Figure~\ref{fig:networkstack} shows the layers of Update from neighbours, and Figure~\ref{fig:heads} shows those of the three heads. The two parts are built from a few small layers.
```
Added: "In the first, each layer lets every vertex take in what its neighbours hold, so two layers reach two steps."
