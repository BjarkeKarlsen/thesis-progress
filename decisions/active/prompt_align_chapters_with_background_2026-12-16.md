# Prompt: align the other chapters with the new Background (2026-12-16)

Use this prompt for a session that edits the chapters other than the Background. It proposes first and applies nothing until the author approves.

```text
ROLE
You are editing a master's thesis in LaTeX (workspace /home/bjarkek/Documents/thesis, document in thesis/). The Background chapter (thesis/Chapters/3.Background.tex) was rewritten on 2026-12-15 and 16 (GAPS.md entries A249 to A254). Align the other chapters with it. Do not apply anything until the author approves a written proposal.

FIRST READ
SESSION_CONTEXT.md, CLAUDE.md and AGENTS.md at the workspace root, thesis-progress/decisions/GAPS.md (entries A249 to A254 and A252), and thesis/Chapters/3.Background.tex in full. Another session may edit the same files, so re-read a file before every edit and keep the other session's changes.

RULES
- Propose first. For each change give: file and line, before, after, reason. Wait for approval, then apply in small steps.
- Describe each concept once. When the Background already tells an idea, the later chapter keeps one clause and a pointer (Section~\ref{...}). A moved paragraph keeps its wording and its reasons.
- Thesis style (CLAUDE.md): UK spelling, short paragraphs, no dashes, no colons or semicolons joining clauses, words before equations, no meta-commentary, no "this thesis", one name per idea (vertex, agent, parking vertex, standing still, receptive field, embedding, window).
- Never fetch or read a source the author names. Only add it to references.bib and cite it.
- Back up every file first in thesis-progress/archive/temp/before_A<N>_<date>/. Log in GAPS.md with the next free tag. Tag edits with % [A<N>].
- Build only when no latexmk runs (pgrep -x pdflatex; pgrep -x biber). Build: bash thesis/build.sh. After label changes: python3 thesis/tools/sync_xrefs.py --build. Report page count and undefined references.

WHAT THE BACKGROUND NOW SAYS (do not repeat it elsewhere)
- Storage (sec:bg:storage): how an order is filled (order, order line, SKU, shelf, workstation, pick, pallet, dock, put-away), placement, pick frequency, travel distance, capacity, SLAP and NP-hard (Reyes), quadratic assignment, knapsack, dedicated and class-based storage, cube-per-order index, DSLAP (Waubert de Puiseau).
- Path finding (sec:bg:mapf): graph, vertex and swap conflict, cost, coupled and decoupled, CBS, prioritised planning, MAPD, lifelong, well-formed instances (three properties, endpoints, non-task endpoints, figure bgwellformed), Token Passing and task swaps (label sec:bg:tp) and why the reference planner is Token Passing.
- Reinforcement learning (sec:bg:marl): policy, reward, loop figure rlloop, PPO, actor and critic, shaping (Ng, Devlin), MARL, centralised and decentralised policy, shared policy, PRIMAL (window, valid moves only, joint reward, memory), zones (Krnjaic).
- Graph networks (sec:bg:gcn): graph, vertex, edge, features, embedding, message passing, receptive field (the Method's old word "reach" is gone), GCN, graphs over places and over agents, van Knippenberg et al., Pham and Bera (messages).
- Congestion (sec:bg:congestion): congestion, commons, crowd density (Pham and Bera).
- Added 2026-12-16 in Reinforcement learning (author approved): episode, the policy gives a probability to each action, and value. Do not explain them again elsewhere. CBS is cut to one clause.

TASKS, ONE CHAPTER AT A TIME (propose only)
1. Problem Formulation: for SKU, order line, pallet, workstation, dock, put-away, pick and capacity keep the formal definition and drop the plain explanation that the Background now gives, with one back-pointer. Make one term of pick frequency and pick rate (the Background says pick frequency). The conflict figure stays here. No forward references.
2. Method: shorten each credit of van Knippenberg et al., PRIMAL, Pham and Bera and Krnjaic et al. to one clause and a pointer, see the paragraph "Where the ideas come from". Keep the reasons the Method owns (no memory, the mask, the distance label, the step costs). Check that "Update from neighbours" reads well with the figure now in the Background. Add one-clause glosses at first use of feed-forward network, softmax, discount, value head and pooled mean. The progress potential of the reward (Progress and finishing) is reset at a new task and when the target switches from pickup to delivery, a potential that changes over time. Cite Devlin and Kudenko (key devlin2012dynamic, told in the Background under Extra rewards on the way) next to Ng et al. there. Check that the sentence is true against the code before citing.
3. Implementation: lighten the Token Passing paragraph (its reasons are in the Background), keep the implementation facts, gloss ReLU and linear layer at first use, check the pointer to sec:bg:tp.
4. Experiments: check the credits of Ma, Li and Krnjaic against the Background (service time, backlog, pick rate, served share, lifelong), keep one meaning per measure.
5. Related Work (5.RelatedWork.tex): remove what repeats the Background (descriptions of the five systems), keep the comparisons, fix section pointers.
6. Discussion: the paragraph "What the earlier systems reported" and the Krnjaic and Pham sentences may say a fact twice, merge them. Check the receptive field wording.
7. Introduction and Conclusion: check the outline sentence, the NP-hard citation and the names of the earlier systems.
8. Appendices D, H, A, I: Appendix D keeps its own copy of the well-formed figure and its endpoint check, make sure endpoint (Ma et al.) and parking vertex (V_ep) agree. Appendix H uses receptive field.
9. Frontmatter/03terms.tex: add and align placement, pick frequency, travel distance, capacity, receptive field, well-formed, endpoint, parking vertex, standing still, embedding.
10. Global: robot or agent, vertex or position, window or field of view, embedding or state, one term each. Run the checks of the skills auditing-thesis-definitions and reviewing-thesis-style on every chapter you change.

OUTPUT
A numbered proposal per chapter (file, line, before, after, reason), the open questions for the author, and nothing applied.
```
