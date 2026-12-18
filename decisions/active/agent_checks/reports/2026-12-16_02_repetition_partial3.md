# 02_repetition, partial report 3, 2026-12-16
Scope read in this part (chunk 3): `4.Method.tex` lines 1 to 137, 240 to 310, 310 to 663 (all of The controllers up to the claim mask and the pooled mean), 660 to 690, 770 to 1037 (messages, the table of the controllers, the reward, the game, What is learned), `4.Implementation.tex` lines 40 to 195, `5.ExperimentalSetup.tex` lines 200 to 262 (How the controllers are trained), `H.Training.tex` lines 1 to 270 and 335 to 365, `G.Reward.tex` lines 1 to 60 and the lines the keyword searches hit, `B.Parameters.tex` lines 8 to 24 and the hits. The Method lines 138 to 240 and 660 to 770 were read by partial 1 and 2 against clusters only, they were not read again except the pooled mean and the controllers table.
Method: `python3 -I` near-duplicate script (comments, maths, citations and commands stripped, sentences of 7 words or more, word 4-grams, overlap 0.3 or more, pairs within 6 lines dropped) on `4.Method`, `4.Implementation`, `5.ExperimentalSetup`, `B`, `G`, `H` (1102 sentences, 84 pairs, all read). Then reading each place, keyword searches with `grep -n` for each cluster (receptive field, pooled mean, "same for every", own policy, checkpoint, congestion weight) and `GAPS.md` entries already named in partials 1 and 2 (A246, A258, A259, A262 settled). No build, nothing edited.
Counts in this part: blocker 0, major 1, minor 8, nit 3 (F41 to F52). Together with partials 1 and 2 (F01 to F40): blocker 0, major 11, minor 29, nit 12, total 52. At most 40 can be kept in the merged report, so 12 or more must go (see "For the final merge" below).

## Clusters found in this part, with their number of places
These are for the final table (update it there).

| Cluster | Places | Finding |
|---|---|---|
| Every controller trains with the same values, no value tuned for one controller | 10 | F41 |
| The network reaches L edges, the window is larger, the rest comes through crowding, mean or messages | 9 | F42 |
| All agents of a controller share one policy, each storage rule has its own | 7 | F44 |
| Checkpoint rule, 5 validation seeds, every third iteration, the drop from validation to test | 6 | F45 |
| The congestion weight is 1 because a step stood still is a step of travel | 6 | F48 |
| The four charges of a step, and that a centralised agent is never overridden | 5 and 4 | F43 |

Extensions of earlier findings, found while reading (add these places when the final merge updates the counts):
- F01 (one training run per rule, 9 places) also has `4.Method.tex:959-964` ("The gain of one storage rule over another then compares two whole systems ... part of it can come from training") and `H.Training.tex:52-53`. That makes 11 places. The Method clause is a design reason and can stay as the one statement of why each rule has its own policy.
- F28 (credits of earlier systems, 17 places) also has `H.Training.tex:38-40` ("The model descends from PRIMAL through the graph encoder of van Knippenberg et al."), `H.Training.tex:102-104`, `G.Reward.tex:21` and `:82` (the step costs from Table 1 of van Knippenberg et al.) against `4.Method.tex:920`. That makes 21 places.
- F29 (reason for the crowd density, 3 places) also has `4.Method.tex:915` (table row, "to avoid a crowd before it is stuck in one") and `:930-931` ("a direct signal to avoid crowds"). That makes 5 places.
- F15 (appendix papers, G says the reward weights are untested four times) is the in-paper part of F41. The depth "about 27 vertices at every fleet size" is also told four times in G (`G.Reward.tex:28`, the Results around `:102`, the table at `:119` and `:150`).
- F21 and F49 below both tell the two training stages.

## Settled by the author, not reported again (read in GAPS.md for this part)
- A246 and A258: the Method sentence at line 513 ("The update is one layer of Gilmer et al. ...") is what is left after the comparison moved to the Discussion. Not reported.
- A262: the truncation paragraph and the machine table moved out of the Implementation. F46 only reports what stayed behind in a different wording.
- A258: the claim mask in Score the moves (line 579) and in the centralised controller (lines 629 to 650) are the definition and the use, each with a pointer. Kept.
- A259: Conflict resolution as a fixed rule, the two other ways told in the Discussion. Not reported.
- Checked and not found: the Method holds no run outcome and no tuned value. The only value-like text is the worked tea example (30 lines, 100 steps, Q = 10), which is an illustration, and one pointer to an appendix for the storage values (line 246), see "Belongs to another check".

---

### F41 "Every controller trains with the same values, and no value is tuned for one controller" is said in ten places
- Severity: major
- Where: 5.ExperimentalSetup.tex:219 and :252-257; B.Parameters.tex:20; G.Reward.tex:22-23, :28-30, :54, :136-137 and :150-154; H.Training.tex:23-24, :50-52, :55-58 and :356-357
- Quote: "Every value in Tables ... was set once, before any learned controller was trained, and every controller trains with the same values." (Setup :252-255). "The delivery reward, the override penalty and the crowding weight are set without a test, and every controller trains with the same values." (G :153-154)
- Problem: The design fact (nothing is tuned for one controller, so a difference between controllers is not a difference in training) is in the Setup (Values). Appendix B says it again in its opening ("Every trained run uses the values given here"). Appendix G says it in the Summary twice (the second time is eight lines after the first), in Setting (:54), in Results (:136-137) and in the Conclusion (:153-154). Appendix H says it in the Summary (:23-24), in Setting (:50-52), as the closing reason of Setting (:55-58, "Holding every value the same for every controller keeps a difference between them from being a difference in training") and in the Conclusion (:356-357, "were not tuned either"). The reason sentence of H (:55-58) is the only place that gives the reason, the Setup gives none.
- Why it matters: The reader meets the same sentence in four papers. F15 reports the in-paper part (G and H each tell it four times). This is the cross-paper part and the choice of home.
- Fix: Home is Setup, Values (line 252-257). Move the reason from H :55-58 into it, as one sentence: "so that a difference between controllers is not a difference in training". Then each appendix Summary keeps one clause with a pointer ("every controller trains with the same values (Chapter Setup, Values)"). Cut G :28-30 (the Summary says it at :22-23), G :54, G :136-137 or :153-154 (keep one), H :55-58 (moved), H :50-52 second half ("and it is the same for every learned controller") and H :356-357 "either". Cut Setup :219 "the same for every controller and storage rule" only if the next paragraph says it, it does not, so keep :219.
- Kind: author decision (each appendix is its own paper, see F15)
- Status: applied (A273)

### F42 The reach of the network against the window is told in nine places
- Severity: minor
- Where: 3.Background.tex:282-286; 4.Method.tex:452, :656-657 and :806; 5.Discussion.tex:274; H.Training.tex:47-49, :97-101 and :201-204
- Quote: "What lies beyond the receptive field reaches the agent only through the crowding and a mean over all vertices (the pooled mean), or through messages where the controller has them." (4.Method.tex:452). "Vertices further out reach the policy only through the crowding, and through the pooled mean or the messages where the controller has them." (H.Training.tex:204)
- Problem: The same three facts (L layers reach L edges, the window is larger, what lies beyond comes only through the crowding, the pooled mean or the messages) are told in the Background (the definition, see F30), the Method (line 452 in full and line 656 again for the centralised controller), the message section (line 806 gives the new number, d_obs plus min(L, d_obs)), the Discussion (line 274) and Appendix H three times. H :47-49 ("Each layer of message passing lets a vertex take in one more hop, so after L layers an embedding reflects the vertices within L edges") is the Background definition word for word in other words. H :97-101 and :201-204 both say that with L = 2 and a field of view of 5 the agent vector holds vertices within 2 edges, in the same section pair.
- Why it matters: The Method sentence at line 452 and the H sentence at :204 are the same sentence. F30 reports only the Background and Method definition.
- Fix: Homes are the Background (the receptive field, F30), Method line 452 (the window against the receptive field and what lies beyond, one statement) and Method line 806 (what one message adds). In the Method at line 656-657 replace "A larger window alone adds little, because the receptive field of the network is only $L$ edges. The network therefore adds the pooled mean" by "The window is larger than the receptive field, so the network adds the pooled mean". In H cut :47-49 to a pointer ("Section Update from neighbours"), cut :99-101 ("With L = 2 the agent's vector takes in ... reaches 5 steps") because :201-203 gives the same with the move score's third step, and keep :204 as the check result. Keep the Discussion line 274 (it draws the consequence).
- Kind: apply
- Status: applied (A273)

### F43 The four charges of a step, and who pays, are said three times in the Method's reward
- Severity: minor
- Where: 4.Method.tex:849-852 (opening), :896-897 (What a step costs), :903-918 (Table of the four charges), :922, :933; also :638-639 and :834
- Quote: "A move costs a little, and so does standing still with a task. Being overridden costs extra, and so does a crowded neighbourhood." (:851-852). "A move costs. Standing still with a task costs. A move that conflict resolution refuses costs extra. A crowded field of view costs." (:896-897)
- Problem: The list of charges is in the opening of The reward, again at the start of What a step costs (A259 says the opening no longer retells the table, it still does) and again as the table. Two more repeats sit inside it. "Whether it chose to wait or was overridden" is in the table row Wait (:911) and in the sentence on the standing-still indicator (:933), and also at PF :500 and in F36. That a centralised agent is never overridden is in the controller section (:638-639, "Conflict resolution therefore never overrides a centralised agent"), in the controllers table (:834, "never"), in the charges table (:913, "never a centralised agent") and in the paragraph under it (:922, "A centralised agent never pays it, because the claim mask keeps its moves apart").
- Why it matters: Said four times in 280 lines, once in a table that was drawn to replace the sentences.
- Fix: Home is the table (:903-918). At :849-852 keep the first two sentences of the opening ("It pays an agent for progress through its task and charges it for time lost. A step closer to done pays and a step away costs. Finishing a task pays a bonus.") and cut the sentence "A move costs a little ... crowded neighbourhood costs". At :896-897 cut the four short sentences to "Table says when each charge applies, who pays it and what it teaches." In :922 cut the last sentence (:638-639 gives the reason, the table says who). In :933 cut ", whether it chose to wait or was overridden" (the table and the Problem Formulation say it).
- Kind: apply
- Status: applied (A273)

### F44 "All agents of a controller share one policy, and each storage rule has its own" is said in seven places
- Severity: minor
- Where: 4.Method.tex:427, :958-964 and :1011-1013; 4.Implementation.tex:130; 5.ExperimentalSetup.tex:228; H.Training.tex:40-42 and :52-53
- Quote: "All agents of a controller use the same network, with the same weights." (4.Method.tex:427). "Each learned controller trains one policy, shared by all the agents it decides for." (:958). "All agents of a controller share one policy, the common recipe of Section bg:marl." (:1011-1012). "one policy is shared by every agent" (4.Implementation.tex:130)
- Problem: The Learning section opens with the shared policy at :958 and says it again at :1011, 55 lines later. The network section says it at :427, the Implementation at :130, and Appendix H twice in Setting (:40-42 and :52-53, "Each storage rule has its own policy, trained and tested under that rule", which is also the second sentence of Method :959).
- Why it matters: Small each, but it is the sentence that sets up the one-training-run caveat of F01 and is repeated with it.
- Fix: Home is Method :958-964 (it holds the reason). Cut :1011-1012 to "(Section bg:marl)" after "Every learned controller is trained with PPO". Keep :427 as the one clause the network section needs. Cut Implementation :130 ", and one policy is shared by every agent". In H cut :40-42 from "with one policy shared by every agent" and :52-53.
- Kind: apply
- Status: applied (A273)

### F45 The checkpoint rule and the drop from validation to test are told in five places
- Severity: minor
- Where: 5.ExperimentalSetup.tex:243-250; 4.Implementation.tex:140-143; H.Training.tex:159-169, :171, :233-235 and :264-266; 5.Discussion.tex:356-362
- Quote: "Of the checkpoints that keep up on every validation seed, the one with the shortest mean pick service time is tested." (Setup :244-246). "Among the checkpoints that pass the keep-up check on every validation seed, the one with the shortest mean service time of picks is evaluated on the test seeds." (H :161-164)
- Problem: The rule (keep-up on every validation seed, then the shortest service time, else the highest throughput) is in the Setup and again in H Checkpoint selection with the same two outcomes. The remark that the training return is not used because the shaping term dominates it is in the Setup (:249-250), in H (:167-169) and in H Training budget (:233-235). The values 5 validation seeds and a checkpoint every third iteration are in the Setup (:243), the Implementation (:140), H (:171) and the Discussion (:356). The size of the drop from validation to test ("0.06 to 0.25", H :265-266, and "0.06 to 0.26", Discussion :358) is told in H and in the Discussion.
- Why it matters: The appendix is meant to give what the experiment adds (why every third iteration, the numbers of the spacing check), not the rule again.
- Fix: Home for the rule is Setup :243-250. In H cut :159-169 to "The rule is in Chapter Setup (The checkpoint)." and keep :171-186 (why every third iteration), which is new. Cut H :233-235 from "The checkpoint rule reads only the second." on. In the Implementation keep :140 (what a checkpoint holds) and cut the second half of :143 if the Setup says it. Keep the Discussion (it is the limit and gives the consequence). Say the drop once, in the Discussion, and give H the table only.
- Kind: apply
- Status: applied (A273)

### F46 The Implementation still carries text that Appendix H holds after A262
- Severity: minor
- Where: 4.Implementation.tex:85, :132 and :148 against H.Training.tex:61-91 and :222
- Quote: "Every window is therefore filled up with blank vertices to the size of the largest window in use, so no window is cut. A mask tells the network which vertices are real, so the blanks count for nothing." (4.Implementation.tex:85). "Windows differ in size, so every window is padded to the same number of vertices, the cap. The cap is the largest window among the warehouses in use, so nothing is cut" (H :82-85)
- Problem: A262 says the padding mechanics and the machine table moved to Appendix H. The Implementation keeps the padding in other words (the same two facts, no window is cut and a mask marks the real vertices) and still gives the machine specification of the PC in a sentence (line 148, an Intel i7-9700K of 8 cores, 32 GB of memory and an NVIDIA RTX 2070 Super with 8 GB") that is the first column of the H table (:73-75). "One iteration is one whole episode from each runner" (Implementation :132) is H :221-222 ("Each update gathers one whole episode from each runner").
- Why it matters: The three facts are told in a chapter and in the appendix it points to, within five pages.
- Fix: Implementation :85 keep the sentence on block size and the cost (the Costs part needs it) and cut the first two sentences to "Windows of different size are padded to one block (Appendix H)". Implementation :148 replace the specification by "Training and evaluation ran mainly on one PC (Table exp:compute)" and keep "Decision time was timed there". Keep :132 and cut H :221-222 to a pointer.
- Kind: apply
- Status: applied (A273)

### F47 The Method retells its figures in the text beside them
- Severity: minor
- Where: 4.Method.tex:48-50 and :258 against the caption at :55; :299 against :302-306; :573 against 4.Implementation.tex:80; :771 against :806; :673 against :657-658
- Quote: "The controller chooses the move of every agent in stage 3. The storage rule places the stock that has arrived in stage 6." (:49-50). Caption of the loop figure: "The controller chooses the moves, conflict resolution removes clashes, and the graph environment carries them out." (:299)
- Problem: The wrapped figure `controller_loop` has a caption with three steps, and the paragraph beside it says the same three steps in four sentences (:303-306: "The graph environment gives the controller the observation of each agent ... The controller chooses a move for every agent. Conflict resolution ... then removes the moves that would clash, and the graph environment carries out the rest"). The caption of `methodloop` says stage 3 is the only stage that differs and the text at :48-50 says stage 3 and stage 6 again, and :258 says stage 2. The caption of the heads figure (":573, The move head runs once for each move") is word for word the Implementation sentence at :80. The message figure caption "A message goes once" is the first clause of :806. The caption of `network_pooled` ("Every vertex of the window ... adds its embedding to one mean, the summary") is the sentence at :657-658.
- Why it matters: The author's rule is to point to a figure and not restate it.
- Fix: At :303-306 cut to "The graph environment gives each agent its observation (Section reads), and conflict resolution removes the moves that would clash." and let the figure show the rest. At :48-50 keep one sentence ("Figure shows one timestep. The controller chooses the moves in stage 3 and the storage rule places new stock in stage 6.") and cut nothing else. Implementation :80 cut "The move head runs once for each move. The wait and value heads run once for each agent." because the caption of Figure heads says it. Method :806 keep the sentence and cut the caption to "Messages between agents, from a_2 and a_3 to a_1."
- Kind: apply
- Status: applied in part (A273), the Implementation cut is made, the Method loop paragraph stays, as the author asked

### F48 The congestion weight is 1 because a step stood still is a step of travel, told in six places
- Severity: minor
- Where: 4.Method.tex:184-185; 5.ExperimentalSetup.tex:45-47; B.Parameters.tex:32; E.StorageValues.tex:189 and :352; 5.Discussion.tex:246
- Quote: "A congestion-aware pick adds the steps stood still as they are, so that a step stood still counts as a step of travel." (Method :184-185). "The weight in the shelf score of congestion-aware storage is 1, so that a step stood still counts as a step of travel. It is not tuned." (Setup :45-47)
- Problem: The reason is in the Method (the design), in the Setup (the value, with the same reason), in the parameter table (the source column), in Appendix E twice and, in different words ("set to 1 to keep it simple"), in the Discussion.
- Why it matters: A reason told in six places that is the same each time except the Discussion, where it differs (a check for 01).
- Fix: Home for the reason is Method :184-185, and for the value Appendix B. Setup :45-47 replace by "The weight is 1 (Section storage, Congestion-aware storage) and is not tuned." Keep B :32 (it is the source column). In E cut :189 to "The congestion weight is 1" and keep :352 as the Conclusion's one clause. In the Discussion keep the limit paragraph (:246) but use the Method's reason.
- Kind: apply
- Status: applied (A273)

### F49 The two training stages, told in the Setup and in Appendix H almost word for word
- Severity: minor
- Where: 5.ExperimentalSetup.tex:218-226 against H.Training.tex:128-151, :237-243 and :357-359
- Quote: "A second run starts from the weights of the first and plays 2 000 000 steps on episodes of 16 000. Starting from the weights of the first run saves training time." (Setup :220-222). "The second stage starts from the first rather than from random weights to save time." (H :149-150)
- Problem: H :146-151 repeats the Setup paragraph (the same stage, the same numbers, the same reason for the warm start) before it adds 125 episodes over 250 warehouses and 42 iterations. H :237-239 repeats it again as the start of the training budget ("The long stage did not start from its end. It started from the checkpoint the first run was tested with"), and H :357-359 tells it in the Conclusion.
- Why it matters: The reader of the appendix reads the stages three times. F21 reports the Discussion's copy.
- Fix: Home is Setup :218-226. In H cut :146-150 to the new facts "One second-stage run is about 42 iterations of 48 000 steps, 125 episodes over the 250 training warehouses." and cut ":128-131 That is about one episode on each of the 250 training warehouses" (said at :43-44). In the Conclusion keep one clause.
- Kind: apply
- Status: applied (A273)

### F50 The three parts of the policy are told in four places in the Method and the Implementation
- Severity: nit
- Where: 4.Method.tex:32-34, :316 and :427; 4.Implementation.tex:78
- Quote: "The policy has two learned parts, a graph neural network and a small feed-forward network, the same for all three." (:32-33). "The two learned parts and the fixed one between them form the network" (:316). "It has two learned parts, Update from neighbours and Score the moves, and between them a fixed part, Agent vector" (:427). "It has two learned parts." (Implementation :78)
- Problem: The structure (two learned parts and one fixed part between them) opens the chapter, The policy, The network and the Implementation. The figure `agent_policy` also shows it.
- Why it matters: Small, but the Method opening, The policy and The network each introduce the same boxes.
- Fix: Home is The policy (:316). Cut :32-34 to "The policy has a graph neural network and a feed-forward network, the same for all three." (the opening needs only that) and :427 first two sentences to "The network is the learned part of the policy." Implementation :78 keep.
- Kind: apply
- Status: open

### F51 The reason for taking a mean is given three times
- Severity: nit
- Where: 4.Method.tex:454, :660-661 and :790-791
- Quote: "the neighbour mean, which has the same size whatever the number of neighbours" (:454). "A mean has the same size for a window of any size, and the numbering of the vertices does not change it." (:660-661). "A mean has the same size for any number of senders and does not depend on their order." (:790-791)
- Problem: The reason for choosing a mean (a size that does not depend on how many things are averaged, and an order that does not matter) is given for the neighbour mean, the pooled mean and the message mean in the same words.
- Why it matters: A reader of the second and third reads a reason already given.
- Fix: Keep :454 and :790-791 (each adds the point that is new, the loss of which neighbour sent what). Cut :660-661 to "A mean has the same size for a window of any size (as in the neighbour mean)". 
- Kind: apply
- Status: open

### F52 The Method opening tells the aim, the route and the loop figure in three paragraphs
- Severity: nit
- Where: 4.Method.tex:20-23, :28-34, :38-43 and :48-50
- Quote: "The aim is to design the storage rules and the controllers so that the research questions can be answered." (:28-29). "The chapter follows the three decisions in the order a task meets them." (:38)
- Problem: The first four sentences retell the Problem Formulation (see F35), the aim paragraph retells the Introduction's aim and the coupling (storage rules from fixed to congestion-aware, "which closes the loop between the two layers"), and the route paragraph lists the section headings that follow. :41-43 also repeats :32-34 (the policy, what an agent sees, the network).
- Why it matters: Four paragraphs before the first design content, each a summary.
- Fix: Keep :28-31 (the aim and the rules) as one paragraph and cut :38-43 to "The chapter follows the three decisions in the order a task meets them, then the reward and the training." The sentences on the policy at :41-43 are in :32-34. F35 gives the cut of :20-23.
- Kind: author decision
- Status: rejected, the author keeps the route paragraph of the Method opening (A273)

---

## Checked and kept (not repetition), chunk 3
- Method :392, :579, :629-650 and Implementation :45 (the claim mask and choosing in turn): definition, use and pointer, each with one clause. Kept.
- The controllers table (Method :816-837) against the paragraphs of the three controllers. A table that compares three things side by side is its own role (A232). Two rows (summary and credit group) are also said in sentences (:545, :656-665 and :1034-1036). Advice is to keep both, the paragraph defines and the table compares.
- Method :258 and :274 (the tie rule in the assignment): F33 settles it.
- Method :920 and G.Reward.tex:82 (the step costs are those of van Knippenberg et al., taken as published): a credit in the section that uses the value and a credit in the paper that tests values. Kept, only counted in F28.
- Method :928-931 (the crowding charge) against :381 and G :51: the sentence "seeing a crowd does not make it costly, and the term does" is new in the reward. Kept.
- Implementation :53-73 (conflict resolution, steps, example, algorithm) against PF: A252 and A262, outcome in the PF and steps in the Implementation.
- Implementation :117-123 (Token Passing task rule): F12 covers the one-agent-per-workstation sentence.
- Setup :203-204 ("Training and evaluation start the same way"): one clause.

## Not checked
- `4.Method.tex` lines 138 to 239 (storage rules, read by partial 1 against clusters only), 690 to 770 (the section-based and decentralised subsections, only through the script and keyword searches) and 1090 to 1132 (no one has read the tail, it may only hold comments).
- `G.Reward.tex` lines 60 to 135 (Method and Results, only the keyword hits and the table), `B.Parameters.tex` lines 25 to 101 (the tables, only the keyword hits), `H.Training.tex` lines 270 to 335 (the tables of chosen checkpoints and hours).
- Chunk 4 in full: Appendices `I.Checks`, `J.Results` (partial 1 only saw the lines quoted), `D.Warehouses` and `E.StorageValues` outside the lines quoted, and the script run of the appendices against `5.ExperimentalSetup.tex` and `5.Results.tex` at 0.3. `H.Training` is now read except 270 to 335.

## Belongs to another check
- Correctness (01): `4.Method.tex:316` says "Agent vector joins the embedding of the agent's own vertex with its crowding", and `:541-549` says the agent vector joins three things, the embedding, the summary and the crowding (equation readout has three entries). One of them is incomplete.
- Correctness (01): "0.06 to 0.25" (`H.Training.tex:265-266`) against "0.06 to 0.26" (`5.Discussion.tex:358`) for the same drop from validation to test.
- Correctness or language (01, 08): `5.Discussion.tex:246` gives "set to 1 to keep it simple" as the reason for the congestion weight, `4.Method.tex:184-185` and B give "a step stood still counts as a step of travel".
- Red thread or design (03, 04): `4.Method.tex:245-246` points to Appendix `app:storagecal` for the storage values, while the comment at `:59-60` says no value and no pointer to an appendix for a value stays in the Method.
- Language (08): `4.Method.tex:20-23` and `:38-43` are roadmaps. `H.Training.tex:29` and `:205` still hold the TODO comments and the draft note on the L = 4 pilot ("replace the last sentence with its result").

## For the final merge
- Partial 1 (27), partial 2 (13) and partial 3 (12) give 52 findings. At most 40 may stay. Suggested merges and drops, on top of those in the NEXT prompt: F41 absorbs F15's G and H parts (keep F15 for I, F and E), F42 absorbs F30, F44 is merged into F01 as places 10 and 11 (keep F44 only for the Method, Implementation and H clauses), F50, F51 and F52 are nits and can be dropped first (F52 is partly F35), F47 is a minor and can be dropped after them, F49 can merge into F21 (the same two stages, Setup against the Discussion and against H).
