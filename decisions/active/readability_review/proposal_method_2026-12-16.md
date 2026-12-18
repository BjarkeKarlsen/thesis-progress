# Proposal: Method (4.Method.tex), brief 2 and the Method part of brief 1

Status: proposal only. Nothing in `thesis/` is changed. Line numbers are those of `thesis/Chapters/4.Method.tex` on 2026-12-16 (1178 lines) and move after each edit. Next free tag A255.

## Checks done first (against the code)

1. Messages reach beyond the field of view. `gnn_encoder.py` (module docstring, `forward_padded`): a message is the sender's final-layer embedding at its own vertex, computed from the sender's own field of view with the shared weights. The receiver hears senders within d_obs. The sender's embedding reaches min(L, d_obs) edges from the sender. So the receiver learns about vertices up to d_obs + min(L, d_obs) edges away, by the triangle inequality. The claim holds. At L = 2, d_obs = 5 that is 7, not 5.
2. The sentence "passing it on would widen the window past d_obs" in the Method (line 556) is therefore wrong as it stands, since one message already does. The corrected text is item 12.
3. Problem Formulation, line 646: "The three windows fit inside each other" is about the windows (what is read), and that stays true. The decentralised bullet (line about "It sees only the part near it") is true for the window but not for information once messages are on. Proposal for the Problem Formulation (later, with brief 1): add "its window, not what it learns from messages", one clause. Needs your decision.
4. Devlin and Kudenko. `reward_function.py` header already cites Devlin and Kudenko (2012) for "a potential that changes whenever the current target switches". But the brief's wording is not exact. The potential does not reset when the target switches from pickup to delivery. Eq. `taskpotential` is continuous there (the two branches agree at the pickup, the code says "does not jump"). It is reset to 0 only at a new task (`phi_next = 0` when the task changes). The potential is time dependent because the branch changes at the pickup time and because of the reset. So the citation is true, and the text should say: "the potential depends on time, through the pickup and through the restart at a new task, which Devlin and Kudenko cover". I do not say "reset at the pickup".
5. Task 13 of brief 2 is already done. The reward-penalty argument and the override flag are in 4.5.3 (`sec:reward`, lines 1108 onwards, [A252]) and the lock decision is there too. Nothing to add. I only check that the sentence "A lock can form at a workstation" has its pointer.
6. Task 3 (windows nest) and the "reach" rename are already done ([A246], [A249]). I only check wording.
7. Stale words found: Terminology (`03terms.tex`) still has "Pooled readout" (line 73) and "Readout" (line 77). Brief 2 forbids "readout". These go in item 17.

## Structure

Brief 2 uses an older numbering. Current headings: 4.3 The controllers, subsections The policy, What an agent sees, The vertex features, The network (Update from neighbours, Messages, The agent vector, Score the moves), How agents choose, The centralised, section-based and decentralised controllers. Items below use these names.

## Items

### 1. Task assignment, line 265
Before: "It is the priority order of the Problem Formulation, which also settles two agents that ask for the same vertex."
After: "It is the priority order of the Problem Formulation."
Reason: the clause belongs to conflict resolution.

### 2. The policy, lines 307 to 312
Before: first paragraph (controller box, Figure, "The window is a graph, so the first learned part ... a graph neural network") and the paragraph "The policy starts by writing the observation as vertex features ...".
After:
"The policy chooses one agent's move from that agent's observation. The observation holds the window, the target and the crowding. The window is the part of the warehouse the controller lets the agent read: the whole graph, one zone with a strip past its edge, or the field of view around the agent (the three cases of Figure~\ref{fig:controllers-example}). The policy is memoryless.
It has three parts. Update from neighbours turns the vertex features (Section~\ref{sec:method:features}) into vertex embeddings. Agent vector joins the embedding of the agent's own vertex with its crowding. Score the moves gives each legal move a score. The two learned parts and the fixed one between them form the network (Section~\ref{sec:method:model}). The scores become the probability of each move and one move is drawn."
Reason: says what the 4.3 intro does not, removes the repeat. Keeps the figure.
Note: the second paragraph ("Agent vector takes the embedding ... joins it with the crowding") is cut, it is told again in The agent vector.

### 3. Credit of van Knippenberg et al. and PRIMAL
The list at the top of the chapter (lines 64 to 90, "Where the ideas come from") already credits them once. Brief 1 wants it shortened to a clause and a pointer, brief 2 wants one paragraph in the policy subsection. I propose one place only.
After (in The policy, one short paragraph after the figure):
"The design follows \citet{vanKnippenberg2021}, who built on PRIMAL \citep{sartoretti2019primal}. The distance feature, the local view of the decentralised controller and the rule that an agent may follow another are theirs. What changes is that a graph network replaces their convolution on a lattice, and that the three controllers share one policy form."
Then the top list keeps Token Passing and Krnjaic as they are (they have no other place) and shrinks the van Knippenberg, PRIMAL and Pham items to one clause each and a pointer: "(Section~\ref{sec:method:policy})".
Remove the other credits of van Knippenberg: "It follows the network of van Knippenberg ..." (line 422, The network opening), "as in the single-agent setup of van Knippenberg" (How agents choose, see item 14), "the distance label is their feature" (kept in the vertex features only if the equation is theirs, verify).
Verify: "a graph network replaces their convolution" against the Background (Kipf) text. I have not read the paper and will not. This sentence is drafted from the Method's own old comment (Kipf layer) and must be checked by you.
Open question for you: where should the credit sit, top list or policy subsection?

### 4. Memory
Line ~648 "The network decides from what it sees now and does not remember earlier steps. The thesis takes the messages of Pham and Bera but not their memory, because memory makes training much heavier and the network is not what the thesis studies."
After: cut the paragraph here (the sentence "The policy is memoryless" is in item 2). The reason goes to Discussion, section "What could have been done differently" (the brief's 7.6). Insert (wording kept): "The thesis takes the messages of Pham and Bera but not their memory, because memory makes training much heavier and the network is not what the thesis studies." The Discussion already has a memory bullet (line 313) that says the same in part. I merge them there.

### 5. Update from neighbours, lines 443 to 512
Before: two paragraphs on layers and receptive field (lines 447 and 449), the equation text with NBR and UPD, the Gilmer paragraph at the end (the translation of NBR and UPD).
After, text before the equation:
"Each layer lets information travel one edge. In layer $r$ a vertex runs a small network on itself and each neighbour, the message function, and takes the mean of the results. It passes its own embedding and that mean through a second small network, the update function (layer sizes in Section~\ref{sec:impl:network}). Each layer has its own weights."
Equation stays (rename NBR to $M_r$, UPD to $U_r$ if you agree, that is Gilmer's letters, so the translation sentence goes).
Replace "reach" paragraph (449) with your text:
"Each layer lets information travel one edge, so after $L$ layers a vertex has heard from vertices up to $L$ edges away. This distance is the receptive field of the network. It depends only on $L$. The controller decides something different, the window. For the decentralised controller the window is the field of view of radius $d_{\mathrm{obs}}$. For the centralised controller it is the whole warehouse, which is larger than the receptive field. What lies beyond the receptive field reaches the agent only through the crowding and a mean over all vertices (the pooled mean), or through messages where the controller has them."
Keep: "mean aggregator, one-way edges are heard both ways, no edge features" (the Gilmer paragraph, shortened to these three facts).
Verify: the label `sec:impl:network` for "layer sizes" (brief says Section 5.3.2). I will look it up when applying.
Add: "Figure~\ref{fig:reach} shows what the layers do to a stretch of aisle" is already in the first paragraph. The brief says Figure 4.8, which is `fig:reach` in the Background. No wrapfigure (the layout does not allow it, the figure is in another chapter).

### 6. New figure (TikZ): window against receptive field
Three rows, one small graph, one row per controller (centralised, section-based, decentralised). In each row: the window in light grey, the receptive field of $L$ edges around one agent as a darker disk, and the rest of the window labelled "only through pooled mean or messages". The decentralised row has one extra label for the message path. Source `thesis-progress/scripts/images/window_receptive.tex`, output `thesis/Images/window_receptive.pdf`, copy per the rule in AGENTS.md. No text in the picture besides the three row labels (your rule, "no text in the picture"), so the legend goes in the caption: "The window of each controller (grey) against the receptive field of one agent (dark)". Placement: after the paragraph in item 5. I propose to draw it in the style of `base.py` (A104).
Open question: it should sit next to `fig:reach` (in the Background, the stretch of aisle) and not replace it.

### 7. Messages: move to the decentralised controller, lines 514 to 577
Move the whole subsection (definition, equations `commgraph` and `message`, Figure `messages`) to the decentralised controller subsection, after Eq. `decentralisedpolicy`. Heading: "Messages" (no "(optional)").
Before: "Agents can also pass information to each other. Only the decentralised controller uses these messages, and they are optional. Whether they help is research question RQ4."
After: "Only the decentralised controller uses messages, and the experiments switch them on or off (Section~\ref{sec:exp:...})." (label to look up, brief says 6.1.1)
Before: "Because $G$ is directed, hearing goes one way."
After: "Because aisles can be one-way, hearing can be one-sided: $a_i$ can hear $a_j$ without $a_j$ hearing $a_i$." Add a one-way lane to the example figure (a change of `network_messages` source script, verify which script).
Add after the mean: "A mean loses which neighbour sent what. A sum or an attention-weighted mean would keep more, at the price of a size that depends on the number of senders. The crowding partly recovers the number of nearby agents." (The attention alternative is a sentence from your brief, no citation added.)

### 8. Message reach, line 556 (the corrected claim)
Before: "A message goes once and is not passed on. Passing it on would carry what agents beyond the field of view send, and so widen the decentralised window past $d_{\mathrm{obs}}$. The centralised and section-based controllers need none, ..."
After: "A message goes once and is not passed on. Passing it on would let information travel further with each hop and remove the limit on what a decentralised agent can know. Even one message carries what the sender sees, so the decentralised agent learns about vertices up to $d_{\mathrm{obs}} + \min(L, d_{\mathrm{obs}})$ edges away."
The last sentence of the old paragraph (centralised and section-based need none, zone edge) stays.
Verified in item "Checks" above. Not verified: that a Discussion or Appendix H sentence does not say the field of view bounds all information (I will grep before applying).

### 9. Network base without messages (Eq. `readout`)
Eq. `readout` (z_i = own embedding joined with $\bar h_i$ joined with crowding) stays as the base. Brief asks to write the base without the message term and to give the variant in the decentralised section. In the current text the summary $\bar h_i$ is the pooled mean or the message mean, so the equation already covers both. Proposal: keep the one equation, say in the agent vector that the summary is the pooled mean (centralised, section-based) or the message mean (decentralised, only with messages). Do not split the equation.
Reason: two equations for one vector is a repeat, and the summary is already defined once. Challenge to the brief, your decision.
Fix the figure label "message summary" to "message mean" and drop the second "Readout" in the figure `network_messages` (source script to find, verify). Rename "Pooled readout" and "Readout" in the Terminology (item 17).

### 10. The agent vector, lines 582 to 597
Before: four paragraphs.
After (the brief's text, with the symbol defined once):
"The agent vector $z_i$ is built from the vertex embeddings and is the input to the move scores. It joins three things: the embedding of the vertex the agent stands on, a summary of the rest of the window, and the crowding. Nothing in this step is learned.
The first part is the embedding of the agent's own vertex. Every move starts at that vertex, so a move can be scored by comparing the vertex it leaves with the vertex it enters. No feature marks the agent's own vertex, because occupied counts other agents only, so taking that embedding is what tells the network where the agent is."
Then one paragraph for the summary (what it is under each controller, kept from the old text) and the crowding (Pham and Bera reason, one clause). "Formally, with $\bar h_i(t)$ the summary and $\Vert$ joining vectors end to end," stays, and $\Vert$ is defined once here and used only in formulas.
Reason: the old text says the same, the new text orders it as the brief asks.

### 11. Score the moves, lines 598 to 620
Before: opens with the grid comparison.
After (brief): "Score the moves gives each legal move one score. On a graph a move has no name such as north: the only thing that identifies a move is the vertex it leads to. So each move is scored from its own vertex, with one network shared by all moves. A single output vector with one slot per direction, as Pham and Bera use on a grid, would need slot 3 to mean the same move everywhere, which it cannot on a graph."
Add after the equation: "The agent vector tells the head where the agent is, the embedding of the destination vertex says where the move leads, and (with messages) the message says what an agent on that vertex may do next."
Check: "what an agent on that vertex may do next" is a loose reading, the message carries the sender's embedding, which holds its window and its target distance label, not its intention. I propose "what an agent on that vertex sees" and ask you.

### 12. Heads, lines 619 to 626
Show Figure `heads` before the explanation. State why the wait head is separate: "Waiting has no destination vertex, so it cannot be scored from one." Name the alternative (waiting as a self-edge) and put its discussion in the Discussion (7.6). Move the value head to Learning (What is learned and from whose reward, line ~1099, where the critic is already described in three sentences). One sentence stays: "A third head, used only in training, is described in Section~\ref{sec:method:training}." In Learning add: "It estimates the discounted reward the agent can still collect, and whose reward it is follows the credit above." Verify wording against the credit paragraph.

### 13. Softmax and masks, lines 628 to 640
Cut the numbered-list sentences, $d_{\max}$ and $\mathcal{U}_i$. Eq. `mask` uses $\mathcal{U}(v)$ and $\mathcal{U}_i$, so it is rewritten: mask $M(v,\cdot)$ is 0 for a move that exists at $v$ and $-\infty$ otherwise (no set $\mathcal{U}_i$). Notation table lines for $\mathcal{U}_i$ and $d_{\max}$ are removed or kept in the Implementation, to check in `2.Notation.tex` (A.Notation).
After: "The scores of the legal choices go through a softmax, which gives the probability of each move, and one move is drawn. The action mask switches off the scores of moves that do not exist at this vertex. The claim mask (centralised and section-based only, Section~\ref{sec:method:centralised}) switches off moves another agent has claimed. The pipeline, in order, is scores, action mask, claim mask, softmax."
State the final probability once, after the claim mask, with decentralised agents using only the action mask. Move $d_{\max}$ and padding to the Implementation (already at line 254 to 258, I only add the explanation of padding there).
Note: the new Eq. `mask` changes a labelled equation. After this change run `sync_xrefs.py --build`.

### 14. Delete the repeated bridge
Cut "The network scores the moves of one agent, but agents share the floor, and two of them may score the same vertex highest." (line ~654). The brief's "intro" repeat and the start of the next subsection tell it.

### 15. How agents choose, lines 655 to 702
Rename the subsection to "Choosing in turn" (or cut the heading and put the text at the start of the centralised controller, as the brief says). My proposal: move the text to the start of The centralised controller. The section-based controller refers back, the decentralised controller says in one sentence that agents choose at the same time and conflict resolution of the Problem Formulation handles clashes (the sentence is already there, line ~822 and 830).
Repair the broken sentence (line 660): "The centralised and section-based controllers do not pick the joint action in one go. The number of joint actions grows exponentially with the number of agents, so ..." Reading it, the full stop and the sentence after it are in fact already correct. The brief's "broken sentence" was in an older text. I check the compiled PDF page before touching it.
Cut the paragraph "Each agent runs the network on every vertex ... as in the single-agent setup of van Knippenberg ... would be cheaper" (it describes their decentralised network, and brief 2 says drop it).
Merge the one-line figure stub in the centralised controller ("Figure~\ref{fig:controllercen} shows the order of the choices.") into the first paragraph that explains the figure.
Labels `sec:method:choosing` are used elsewhere (Eq. `mask` text and others). I will keep the label on the moved text or update all pointers, to check with the references auditor.

### 16. Glosses (brief 1) at first use
Add one clause at the first use of: feed-forward network (in The network, "a few fully connected layers in a row" is already in the heads paragraph, move it to the first use), softmax (item 13 does it), discount (already glossed in Progress and finishing: "the discount that weighs later rewards less"), value head (item 12), pooled mean (defined in the centralised controller, but used first in The policy and Update from neighbours, so a clause is added at the first use). Check "feed-forward" first appears before the heads in the Method.

### 17. Terminology (`Frontmatter/03terms.tex`)
Replace "Pooled readout" by "Pooled mean", "Readout" by "Agent vector" (names the step, no "readout"). Add rows: Summary, Receptive field, Window already there, Field of view already there. The rows listed in brief 1 task 9 (placement, pick frequency, ...) are part of the later chapters pass.

### 18. Progress and finishing: Devlin and Kudenko
Before (line 912): "Within a task the progress term is potential-based shaping \citep{ng1999policy}, so there it does not change which behaviour is best."
After: "Within a task the progress term is potential-based shaping \citep{ng1999policy}, so there it does not change which behaviour is best. The potential depends on time, through the pickup and through the restart at a new task, and the same guarantee holds for such a potential \citep{devlin2012dynamic}."
Key `devlin2012dynamic` exists in `references.bib` (the Background uses it, line 211). Checked against the code header, see "Checks" item 4. Whether the guarantee covers the restart at a new task I do not check against the paper (you named the source, I do not read it), so the sentence says "for such a potential" as the Background does. The guarantee across tasks is already stated as not exact in the TODO[Discussion] comment at the end of the file, that note stays.

### 19. Layout
Remove blank lines after display equations and figures where the next text continues the sentence (the pages you listed: printed 23, 26, 31, 33, 34, 35, 39). I find them by reading the PDF pages after the text edits, because the pages move. Use `\noindent` only for true new paragraphs. Remove blank lines that make tiny paragraphs.

### 20. Last read
After all edits I read the three controller subsections and remove what is repeated from the shared sections (pooled mean said in the centralised controller and again in The agent vector, "zone edge" messages).

## Texts for other chapters (brief 2 output list)

Implementation 5.3.2 (the outputs, line ~254): "The move head and the wait head share a list of $d_{\max}+1$ slots ... At a vertex with fewer exits the extra slots are padding and the action mask switches them off." Moved from item 13. Wording kept from lines 254 to 258, I will read the section before the move.
Discussion 7.6: (a) the memory reason of item 4, (b) "Waiting has no destination vertex. Treating waiting as a self-edge would give it one, at the price of a vertex that is its own neighbour in the messages and the mask. The separate head is simpler." My draft, needs your approval. (c) "A mean in the messages loses which neighbour sent what" is in item 7 already and does not go here.
Learning 4.5.2: item 12.

## What I could not verify or do
- The paper contents behind "van Knippenberg replaces ... on a lattice" (item 3), "attention-weighted mean", and the Pham and Bera slot claim (item 11) are taken from the brief and the existing text. I do not read papers you name.
- I have not drawn the figure or run a build. No file in `thesis/` or `slap-mapd-coupling/` has been changed.
- Brief 1 chapters 3 to 10 (Problem Formulation, Implementation, Experiments, Related Work, Discussion, Introduction and Conclusion, appendices, terms, global terms) are not yet proposed. They come after you answer the questions below, each chapter as its own proposal.

## Answers so far (author, 2026-12-16)
1. Credit: put where it belongs. Decision: the van Knippenberg and PRIMAL paragraph goes in The policy (what is taken, what changes). The top list keeps one clause and a pointer.
2. Agent vector (item 9): one equation, the message mean is part of it, and the text states where the controllers differ. No second equation.
3 to 6: open.

## Questions for you
1. Credits: one paragraph in The policy (item 3), or the top list only? I recommend the policy paragraph and a one-clause list at the top.
2. Item 9: one equation for the agent vector (my recommendation), or two as the brief says?
3. Item 11: "what an agent on that vertex may do next" or "sees"?
4. Item 15: move the choosing-in-turn text into the centralised controller (brief), or keep a short subsection "Choosing in turn" that the other two point to? The second keeps one place for the claim mask.
5. Item 8 adds a statement that changes how far a decentralised agent can know. Do you also want the Problem Formulation bullet (window against what messages carry) and Appendix H (L = 2, d_obs = 5, so 7 edges with messages) to say it?
6. The figure of item 6: draw it now, or wait until the text is approved?
