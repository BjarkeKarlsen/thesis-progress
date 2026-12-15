We are continuing the Implementation chapter rewrite (6.3, the network part). Read SESSION_CONTEXT.md first, then
thesis-progress/decisions/active/implementation_rewrite/HANDOVER_2026-12-09.md. SESSION_CONTEXT.md and the handover
were not updated for 14 Dec. GAPS.md entries A235 to A242 are the record of that day. Next free tag is A243.

Read this first:
thesis-progress/decisions/active/implementation_rewrite/network_figure_attempts.pdf
It shows the eight ways tried on 14 Dec to show the network, each with a "Works" and "Does not work", the lessons and
four questions for my advisor. The figures are in network_figures/ next to it.

Where the chapter stands (thesis/Chapters/4.Implementation.tex, section "The network" of "The controllers as built"):
- It holds version 7, two small figures without numbers (fig:impl:update and fig:impl:heads, sources
  architecture_update.tex and architecture_heads.tex in thesis-progress/scripts/images), and one sentence that gives
  the sizes (every layer 32 wide, features 9 numbers, each head ends in one number, set once and not tuned).
- The padding, outputs and weight-count parts are kept.
- 6.2 The simulator is done and applied (A235, A236): the backlog and override sentences moved to app:repro:logged,
  the stream list and hard-rule sentences cut.
- The Method now says the policy has a graph neural network and a small feed-forward network, and that PPO trains
  both together (A240). The Discussion has a new paragraph "The network was set once" (A237).
- thesis-progress/notes/network_vs_gnn_design_space.md compares our network with You, Ying and Leskovec
  (thesis-progress/papers/2011.08843v2.pdf). It is for me only, nothing from it is in the thesis text.

What I want to do in this session:
1. Go through network_figure_attempts.pdf with me and settle the four questions at its end, so the network part is
   decided once. Do not draw any new figure before we agree what its job is. Give one recommendation and stand by it.
2. Check the one sentence still unchecked, in the padding paragraph: "The limit on messages per receiver is one less
   than the fleet, so no message is dropped". Compare it with models/local_subgraph_encoding.py (a receiver keeps its
   max_messages closest senders).
3. Then continue 6.3 with the moves we agreed: "How standing still is read" goes to the Method (Storage rules),
   Token Passing and the cost reasons go to the Experiments, PPO, the seeds and the warm start go to the end of the
   Method. One at a time, and run tools/sync_xrefs.py --build after every move because other files cite the labels
   (sec:impl:reference 8 places, sec:impl:storage 1, sec:impl:cost 1).

Rules for this session: propose and wait for my yes before changing the chapter. Explain each change in plain words
first. Text must match the code. Follow the thesis writing style in CLAUDE.md (short sentences, no dashes, no colons or
semicolons joining clauses, UK spelling). Update the ledger, the checklist and GAPS.md after each step, and update
SESSION_CONTEXT.md and the handover at the end. Nothing is committed and I open the pull requests myself.