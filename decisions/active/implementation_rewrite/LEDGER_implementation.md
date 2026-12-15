| ID | old section | type | labels | first words | decision | new location / reason |
|---|---|---|---|---|---|---|
| L001 | I0 | chapter | sec:implementation | \chapter{Implementation} \label{sec:implementation} | KEPT | heading and label kept |
| L002 | I0 | text |  | The simulator runs the model of the Problem Formulation and the Method as written. The orders it plays and the sizes of  | KEPT | replaced by the new opening, what the chapter gives, in the order of the sections ([A228]). The sentence that the orders and warehouse sizes are set in the setup is kept in it |
| L003 | I1 The simulator | text | sec:impl:simulator | \label{sec:impl:simulator} | KEPT | heading kept, label kept |
| L004 | I1 The simulator | text |  | The simulator is the program that plays one episode of the warehouse. It runs the stages of a step in order, it can be r | KEPT | opening of The simulator, unchanged |
| L005 | I1.1 Parts and order of a step | text | sec:impl:steps | \label{sec:impl:steps} | KEPT | label kept |
| L006 | I1.1 Parts and order of a step | text |  | The simulator is split into parts that each do one job. These are making tasks, assignment, routing, conflict resolution | KEPT | the pointer to conflict resolution is in words (as the Problem Formulation sets it out), the rest unchanged. The stray "nothing else." from a wrapped comment is removed |
| L007 | I1.1 Parts and order of a step | text |  | All agents move at the same time. Under the centralised and section-based controllers the agents of a timestep choose in | KEPT | unchanged, CHECK against training/env.py done (one turn per agent for the centralised router, turn k of every zone for the section router) |
| L008 | I1.1 Parts and order of a step | text |  | The parts run in the order of Figure~\ref{fig:methodloop}, and stage 5 also writes the log. The new tasks of a timestep  | KEPT | unchanged. CHECK of the stage numbers against fig:methodloop still open |
| L009 | I1.2 Correctness and reproducibility | text | sec:impl:validation | \label{sec:impl:validation} | KEPT | label kept |
| L010 | I1.2 Correctness and reproducibility | text |  | A run replays exactly, because every random draw has its own stream, seeded from the episode seed. The orders, the docks | KEPT | unchanged. CHECK against the code: order, dock and put-away streams and the per-agent draw (episode_seed, t, agent) confirmed, the starting stock and the warehouse streams not checked |
| L011 | I1.2 Correctness and reproducibility | text |  | The simulator also checks the hard rules of the model. No two agents stand on one vertex or swap, and no shelf holds mor | KEPT | unchanged, CHECK of the rule checks open (item 1.5) |
| L012 | I1.3 What is logged | text | sec:impl:logging | \label{sec:impl:logging} | MOVED | the heading What is logged is cut, its label sec:impl:logging is kept on Correctness and reproducibility (four references use it) |
| L013 | I1.3 What is logged | text |  | What each measure needs is logged while the run goes, so nothing is worked out again from a replay. The backlog is logge | MOVED | folded into Correctness and reproducibility, wording kept, a space added after "replay.", the appendix sentence joined to the one of L011 ("The same appendix lists what is logged") |
| L014 | I1.3 What is logged | text |  | Each run writes one row per episode, a line of the run's row file with every measure of the episode. The tables and figu | MOVED | folded into Correctness and reproducibility, wording kept. The override flag sentence waits for the author (item 1.4) |
| L015 | I2 The warehouse generator | text | sec:impl:generator | \label{sec:impl:generator} | KEPT | label kept, the generator is now 6.1 (first section) |
| L016 | I2 The warehouse generator | text |  | Every warehouse is generated from a seed. | KEPT | kept, two sentences added after it: the size follows from the number of agents and is given in the setup, this part gives the shape ([A229]) |
| L017 | I2 The warehouse generator | text |  | A warehouse is built from aisles, not drawn by hand. The rack area is divided into blocks, and every block is four rack  | KEPT | unchanged, matches _build_v2 and the fleet configs (rack_rows 4, num_blocks). "Within four steps of a lane" not checked in the code |
| L018 | I2 The warehouse generator | figure |  | \myfig[htbp]{impl_warehouse.png}{A generated warehouse at 16 agents, with four rack blocks around a one-way loop.}{impl: | KEPT | figure and caption kept, the caption (16 agents, four blocks) matches configs/fleet_16 |
| L019 | I2 The warehouse generator | text |  | A pair of one-way lanes crosses the centre of the rack area. The lanes run in opposite directions, and the two outer ais | KEPT | changed to the two lanes: "hangs from the two lanes", "travel along the lanes", "outside the two lanes". The leaves hang from the outer aisles and the walls, only the main pair carries none |
| L020 | I2 The warehouse generator | text |  | The idea of a generated graph with unit costs that is not a lattice comes from \citet{vanKnippenberg2021}. Generating th | KEPT | unchanged |
| L021 | I2 The warehouse generator | text |  | The shape is irregular inside each block. The two outer aisles connect the lanes on both sides of the block. The inner a | KEPT | unchanged, matches _build_v2 |
| L022 | I2 The warehouse generator | text |  | Every storage, workstation, dock and parking vertex is a leaf, a vertex with one edge to the walkable vertex beside it.  | KEPT | workstations come in groups of four neighbouring faces, each group around a face drawn from the seed (workstations_per_section 4 in the fleet configs). The rest unchanged |
| L023 | I2 The warehouse generator | text |  | A dock used by a put-away or a shipment is drawn from the docks, so inbound and outbound work does not always use one co | KEPT | the docks are spread along the left wall (was "one corner", the fleet configs use dock_placement left_wall) |
| L024 | I2 The warehouse generator | text |  | The generator still checks well-formedness for every warehouse before it is used. | KEPT | kept, and the Token Passing sentence of the reference planner part (old file L287 to L289, wording kept) is added after it, the link between the generator and the planner stays here (D3) |
| L025 | I2 The warehouse generator | text |  | Once a warehouse is built, the simulator computes the distance between every pair of vertices, which takes most of the t | KEPT | kept, it is the one place that says the distances are built with the warehouse. 6.2 says "built with the warehouse serve the whole run" |
| L026 | I3 The controllers as built | text | sec:impl:controllers | \label{sec:impl:controllers} | | |
| L027 | I3 The controllers as built | text |  | The storage rules, the network of the learned controllers and the reference planner are built as described below. The la | | |
| L028 | I3.1 The storage rules | text | sec:impl:storage | \label{sec:impl:storage} | | |
| L029 | I3.1 The storage rules | text |  | The storage rules of Section~\ref{sec:method:storage} need two more things when they are built. These are how the standi | | |
| L030 | I3.1.1 How standing still is read | text |  | This is the concrete form of the standing-still estimate $\hat\omega_t(v)$ defined in Section~\ref{sec:pf:storagerule},  | | |
| L031 | I3.1.1 How standing still is read | equation | eq:standstill | \begin{equation} \hat\omega_t(v) = \frac{1}{/S_t(v)/}\sum_{s \in S_t(v)} \bar W_s(v) . \label{eq:standstill} \end{equati | | |
| L032 | I3.1.1 How standing still is read | text |  | Standing still is the simplest sign of crowding. It is counted at the agent, and it needs no knowledge of the route. A p | | |
| L033 | I3.1.2 Ties and the storage period | text |  | Ties between SKUs go by index. Ties between shelves go by vertex index, both when stock is placed and when a line picks. | | |
| L034 | I3.1.2 Ties and the storage period | text |  | The slow clock of storage and the fast clock of the agents' moves make the storage period $\Delta$ (Section~\ref{sec:pf: | | |
| L035 | I3.2 The network | text | sec:impl:network | \label{sec:impl:network} | | |
| L036 | I3.2 The network | text |  | Every learned controller runs the network of Section~\ref{sec:method:model}. This part gives the sizes of its parts and  | | |
| L037 | I3.2 The network | table | tab:impl:parts | \begin{table}[H] \centering \small \caption{The sizes of the parts of the network.} \label{tab:impl:parts} \begin{tabula | | |
| L038 | I3.2 The network | text |  | \textbf{Padding and batching.} Windows differ in size, so every window is padded to the same number of vertices, the cap | | |
| L039 | I3.2 The network | text |  | \textbf{The outputs.} The heads give one score for waiting, which comes first, and one for each of the $d_{\max}$ move s | | |
| L040 | I3.2 The network | text |  | \textbf{Size.} The width of $z_i$ depends on the controller, and so does the number of weights (Table~\ref{tab:impl:netw | | |
| L041 | I3.2 The network | table | tab:impl:network | \begin{table}[htbp] \centering \small \caption{The width of $z_i$ and the number of weights of the network.} \label{tab: | | |
| L042 | I3.3 The reference planner | text | sec:impl:reference | \label{sec:impl:reference} | | |
| L043 | I3.3 The reference planner | text |  | Token Passing \citep{ma2017lifelong_mapf} is the non-learning reference planner against which the learned controllers ar | | |
| L044 | I3.3 The reference planner | text |  | An agent whose path has ended asks for the shared token, and the agents ask one at a time in order of index, an order \c | | |
| L045 | I3.3 The reference planner | text |  | The agent then plans the shortest path, in steps, to $s_j$ and on to $g_j$, keeping clear of the paths already in the to | | |
| L046 | I3.3 The reference planner | text |  | Only one Token Passing agent heads for a workstation at a time, because its path ends there and no other task may then d | | |
| L047 | I3.4 Computational cost | text | sec:impl:cost | \label{sec:impl:cost} | | |
| L048 | I3.4 Computational cost | text |  | Decision time $\kappa_T$ is timed in the simulator. Assignment and routing are timed apart in the log, and $\kappa_T$ is | | |
| L049 | I3.4 Computational cost | text |  | How fast decision time grows with the fleet follows from how often a controller runs its network in a step and how much  | | |
| L050 | I3.4 Computational cost | text |  | The decentralised controller runs its network once per step for all agents together, and each agent reads only its own w | | |
| L051 | I3.4 Computational cost | text |  | The centralised controller runs its network once for each agent, one after another, and each run reads the whole warehou | | |
| L052 | I3.4 Computational cost | text |  | The section-based controller runs the same chain inside each zone, with the zones side by side. Its number of zones grow | | |
| L053 | I3.4 Computational cost | text |  | In Token Passing an agent that takes a task plans its path around the paths of all the others. So each assignment costs  | | |
| L054 | I3.4 Computational cost | text |  | Most of a step goes into building the input, not into the network. Building it means looking up, for every vertex, the d | | |
| L055 | I4 Training | text | sec:impl:training | \label{sec:impl:training} | | |
| L056 | I4 Training | text |  | Training uses PPO from RLlib \citep{rllibmultiagent} on its programming interface, with one policy shared by every agent | | |
| L057 | I4 Training | text |  | Each runner starts at its own place in the list of 250 training seeds and works through it. The runners play side by sid | | |
| L058 | I4 Training | text |  | A training episode is cut at its length, not ended. The critic's estimate for the last state stands in for everything af | | |
| L059 | I4 Training | text |  | Training saves a checkpoint every three iterations, and every checkpoint is kept. A checkpoint holds the weights, the st | | |
| L060 | I4 Training | text |  | The second stage of training at 16 agents is a warm start. It begins from the weights the first stage ended with and tak | | |
| L061 | I4 Training | text |  | The code runs on Python 3.10 with PyTorch 2.13 built for CUDA 12.6, and on Ray RLlib 2.57. The long runs were split into | | |
| L062 | I4 Training | table | tab:exp:compute | \begin{table}[htpb] \centering \caption{Machines used for training and evaluation.} \label{tab:exp:compute} \small \begi | | |
| L063 | I5 Evaluation | text | sec:impl:evaluation | \label{sec:impl:evaluation} | | |
| L064 | I5 Evaluation | text |  | The training, validation and test seeds are fixed ranges that never meet. | | |
| L065 | I5 Evaluation | text |  | Validation ran once a run had all its checkpoints. Every checkpoint is kept, so the choice is the same as if each had be | | |
| L066 | I5 Evaluation | text |  | In the test the policy draws each move from its scores, as it did in training, because that is the policy PPO trained. T | | |
| L067 | I5 Evaluation | text |  | The shipments still owed at the end of a test seed, counted under the threats to validity in the Experiments chapter, co | | |
| L068 | I6 Code and data | text | sec:impl:code | \label{sec:impl:code} | | |
| L069 | I6 Code and data | text |  | The code is the repository \texttt{slap-mapd-coupling}. It holds the simulator, the warehouse generator, the storage rul | | |
| L070 | I6 Code and data | text |  | The important data of the runs is handed in with the thesis as one archive. It holds the code of \texttt{slap-mapd-coupl | | |
