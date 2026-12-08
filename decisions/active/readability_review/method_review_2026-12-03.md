**Direct answer:** The Method chapter reads much better than the old queue says, and its best parts are the reasons it gives (why hand-made storage rules, why no collision penalty, why no critic over the whole warehouse, why truncated episodes). It still has two real mistakes, one real text-versus-code gap, and four things a first reader will stumble on. The mistakes are a broken sentence in the Token Passing section and a claim about randomness that leaves out the starting stock. The gap is that the pick ranking and the placement score use the standing-still weight differently and the text says so nowhere. The stumbles are "crowding" meaning two things, "message" meaning two things, the same idea told two or three times, and equations that live in the appendices.

## What I read

- `thesis/Chapters/4.Implementation.tex`, lines 8 to 1135, the chapter "Method" (Chapter 5, PDF pp. 34 to 53, thesis pp. 23 to 42). The chapter "Implementation" that follows in the same file is not part of this review.
- The compiled PDF for the same pages (figures, tables, page breaks).
- `GAPS.md` entries the chapter carries ([A106] to [A140], [A176] to [A181]), so nothing below asks for a reason that is already decided. The old `method_review_queue.md` is stale (25 Nov) and I did not use its section list.
- Code checked: `storage/arrival.py`, `environment/multi_agent_env.py` (pick ranking, put-away tasks), `environment/storage_estimates.py` (five readings), `core/experiment_config.py` (units per line). Where a point depends on the code I say what the code does.
- Page numbers below are PDF page, then thesis page (PDF page minus 11).
- I only comment. Nothing in the thesis was changed.

## Comments in reading order

### The chapter as a whole

**C1. [p34 / 23] The chapter has no opening and no closing.**
"The three controllers of the Problem Formulation each choose their moves with a learned policy..." is the first line of the chapter.
Verdict: Yes, a miss.
Reasoning: `style.md` section 1 asks every chapter to open with a short paragraph on what it covers and why it is there, and to close by pointing to what comes next. The Method starts inside the loop and ends after Token Passing with no pointer to the Implementation or the Experiments.
Action: Two sentences first (what the Method adds to the Problem Formulation: how stock is placed, how each controller chooses, how it learns, and the reference planner). One closing sentence after Token Passing.

### Opening and Section 5.1, how the two layers close the loop

**1. [p34 / 23] The opening paragraph tells the loop twice.**
The paragraph walks through the six stages in prose and Figure 5.1 shows the same six stages right below it.
Verdict: Yes, repetition.
Reasoning: The figure is clear and its caption says what differs between controllers. The paragraph then repeats every stage.
Action: Keep two sentences (what the loop is, where Token Passing differs) and let the figure carry the stages. Move "Every parameter value, and where it comes from, is in Appendix B" into the new chapter opening, it floats alone now.

**2. [p34 / 23] "Storage reads standing still instead, because a crowd that keeps moving costs no time."**
Verdict: Unclear.
Reasoning: "Instead" of what? The reader has just read that many picks to one shelf make agents wait. The sentence means "storage reads standing still, not how many agents are there", but it never says so. The idea is also in the Problem Formulation (inputs of a storage rule).
Action: "The rule reads how long picks stand still, not how many agents are near, because a crowd that keeps moving costs no time." Then cut the repeat if the Problem Formulation says it.

**3. [p34 / 23] "Traffic reaches the stock under every rule, because slow put-aways delay stock and a shelf that is not emptied has no capacity left for a pallet."**
Verdict: Good. Keep.
Reasoning: This is the honest answer to "is the loop closed under demand storage". It says what is true and what only the third rule adds. No change. Be critical only about the last sentence, "The loop is closed only in RQ2". A reader who skipped the Introduction does not know RQ2 yet. Say "only under congestion-aware storage (RQ2)".

**4. [p34 / 23] Figure 5.2 (the tea example a period later).**
Verdict: Fine. It reuses the figure of the Problem Formulation, so the reader already knows it. Good.

### Section 5.2, where arriving stock goes (pp. 35 to 38 / 24 to 27)

**5. [p35 / 24] "Only the ranking differs, the order in which a rule takes the SKUs and, for each SKU, the order of its shelves."**
Verdict: A word with two jobs.
Reasoning: In the Problem Formulation "rank" is the job $F_{\mathrm{rank}}$, the order of shelves an order line picks from. Here "ranking" means the order used to place pallets. One word, two jobs (question 4).
Action: Say "the order of the SKUs and the order of the shelves for each SKU when stock is placed", and keep "rank" for the pick job only.

**6. [p35 / 24] "The rules are made by hand and not learned."**
Verdict: Good. The reason is given at the place of the choice (it would need far more training and it would learn while the controllers learn). No change.

**7. [p35 to 36 / 24 to 25] The trip legs (d^dock, d^work, the pallet rate, the tea example).**
Verdict: Correct and well explained, but the section is too long to find things in.
Reasoning: The words come before the formula, the example with numbers 12 against 14, then 2.1 against 2.76 is exactly what the readability pass asks for. Code check: a line asks for 1 to 5 units uniformly (`units_per_line: [1, 5]`), mean 3, so "three units on average and a pallet holds 10" is true. The problem is length. Section 5.2 runs three pages and holds the shelf judging, three rules, the standing-still average, ties and the storage period.
Action: Split into subsections, as you asked before ("split fixed, demand and congestion so it is easier to find what belongs to what"): (a) How a shelf is judged (the legs), (b) The three rules, (c) How standing still is read, (d) Ties and the storage period.

**8. [p36 / 25] "The demand rules are not told a SKU's category h(k)..."**
Verdict: Reason is fine. The symbol is not needed.
Reasoning: $h(k)$ appears here and in "Fixed storage uses $h(k)$ directly", twice. The Problem Formulation never gives the category a symbol. A plain "the SKU's category" works.
Action: Drop $h(k)$ unless the notation table needs it elsewhere (question 6).

**9. [p36 / 25] "The rules aim to keep $D+\beta K$ small... Neither rule searches for the smallest value."**
Verdict: The two sentences contradict each other.
Reasoning: "Aim to keep small" and "neither searches for the smallest" say opposite things to a first reader. Your own rule is that a stand-in such as $D+\beta K$ must not be called the objective, and the label is still `eq:storageobjective`. Also ask the question 6 way. Are $D$ and $K$ and their equation needed? The score below ((5.2)) is what the rules use. $D$ and $K$ are used only in the notation table and the label.
Action: "The rules can be read as keeping $D+\beta K$ small" in the one place, rename the label, and decide whether the cost equation stays or the score alone carries it.

**10. [p37 / 26] The congestion-aware score, and the pick ranking. This is a gap.**
Verdict: True, but the text leaves a hole.
Reasoning: The placement score uses $\beta$ ((5.2)). The Problem Formulation ranks shelves for a pick by distance plus standing still, and the code does exactly that, with no weight (`multi_agent_env.py:1103-1115`, `distance + still.get(v, 0.0)`). So the pick ranking has an implicit $\beta=1$ and the placement score has a tuned $\beta$. The Method never says this or why.
Action: One sentence where the score is given: the pick ranking adds standing still to the distance with no weight, and placement weights it by $\beta$ because placement also weighs trips by how often they are walked. If the two should use the same weight, that is a decision for you, not for the text.

**11. [p37 / 26] "Fixed and demand storage keep taking the nearest shelf. Congestion-aware storage differs from demand storage in two ways at once..."**
Verdict: Good and honest. It names a limit of the comparison and does not hide it. Keep.

**12. [p37 / 26] The standing-still average and the long paragraph after it.**
Verdict: Repetition.
Reasoning: The five-reading average is right (`SHELF_READINGS = 5` in `storage_estimates.py`), and the honest "not tuned" is good. But "Standing still is the simplest sign of crowding... a queue at a workstation raises the reading of every shelf whose picks end in that queue" repeats the caveat the Problem Formulation now gives in the paragraph on the standing-still estimate, almost word for word.
Action: Keep the caveat in one chapter. What the Method adds is the detour point (a pick that goes round a crowded aisle does not stand still) and that the five-reading average keeps one queue from deciding. Keep those two, cut the rest.

**13. [p37 to 38 / 26 to 27] Equations that are not on the page.**
Verdict: A reading problem for the whole chapter.
Reasoning: The Method points to equations that live in the appendices: `eq:tripdistance` (C.3), `eq:shelftrip` (D), `eq:features` (C.4), `eq:mask` (C.5), `eq:claimmask` (C.6), `eq:halo` (C.7), `eq:waiting` (C.1). A reader who sees "the plain trip of the shelf~(D.1) is compared first" has to leave the chapter to learn what the sentence means.
Action: For each, either say the thing in words in the Method (usually one clause is enough) or drop the pointer.

**14. [p38 / 27] The storage period paragraph ("out of date by the time they are used").** Fine. Good wording.

### Section 5.3, who takes which task

**15. [p38 / 27] The assignment rule is told here and again in the Problem Formulation.**
Verdict: Repetition that I created.
Reasoning: In the Problem Formulation pass I added "The oldest waiting task goes to the nearest free agent" to the controllers subsection (comment #26 of the Problem Formulation review). This section opens with the same sentence and the formula. So the rule is now stated twice, the exact thing the repetition pass removed.
Action: Either the Problem Formulation keeps one clause and a pointer back is impossible (it comes first), or it says only "by one fixed rule, the same for every controller" and the Method holds the rule. I lean to the second, since the Method holds how. Your call.

**16. [p38 / 27] "the priority order below would decide."**
Verdict: Forward reference to something undefined.
Reasoning: The priority order is first explained in Section 5.6. Here the reader meets it with no idea what it is.
Action: "...a fixed priority order of the agents decides (Section 5.6)" or move the tie rule to Section 5.6.

**17. [p38 / 27] "The thesis studies how storage and the choice of moves affect each other, so a better assignment rule is out of scope."**
Verdict: Good reason, plain. Minor: "An optimal matching could replace it without changing anything else." Name it (for example the Hungarian method) or cut it, a bare "optimal matching" is a hint with no source (question 2).

### Section 5.4, what a decentralised agent reads (pp. 38 to 40 / 27 to 29)

**18. [p39 / 28] Figure 5.3, the field of view.**
Verdict: Concrete, and it becomes the running example. Good.
Problem: The caption says "Blue numbers are the travel distances to its target $W_1$, defined below". The distance label is defined two pages later (the section on how the network reads). Forward reference in a caption (questions 3 and 9).
Action: Either leave the numbers out of this figure and add them in the figure of the distance label, or say in one clause what they are.

**19. [p39 / 28] "Write $\sigma(j)$ for the agent task $\tau_j$ is assigned to."**
Verdict: The symbol does not earn its place.
Reasoning: $\sigma(j)$ is used in the same line ("so $\sigma(j)=i$") and nowhere else in the Method. The notation table lists it. The sentence before it already says "for agent $a_i$ serving task $\tau_j$".
Action: Drop $\sigma$ and the row in the table, or show where it is needed.

**20. [p39 / 28] The idle agent's target (the long paragraph about being in the way).**
Verdict: Good, with its reason ("without this rule an idle agent would stay where its last task ended, often on a dock or a workstation, and block the next agent"). But the rule has four conditions in one sentence and no picture.
Action: Be critical, a small figure may help (an idle agent on a dock, the nearest free endpoint), or split the "in the way" conditions into a short list.

**21. [p39 to 40 / 28 to 29] Crowding means two things.**
Verdict: The biggest naming problem in the chapter.
Reasoning: In 5.4.3 "crowding" is the share of the field of view where another agent stands ($\delta_i$). In the storage rules and the Problem Formulation "crowding" is how long picks stand still at a shelf. Two measures, one word. The heading "How crowded the neighbourhood is, for every controller" does not help, since the later paragraph says no controller reads the crowding of its other agents.
Action: Name them apart. For example "occupancy of the field of view" for $\delta_i$ and "standing still" for the shelf measure, and keep "crowding" for the idea only.

**22. [p40 / 29] The crowding feature is defined twice in one subsection.**
"A second number, the crowding feature $\delta_i(t)$, gives the agent that. It is the share..." and then "Formally, the crowding feature counts the other agents in the field of view and divides by the other vertices there". The words before the formula already say it.
Verdict: Repetition. Action: keep the words, then the formula, drop the repeated definition. Figure 5.4 (reads 0.25) is concrete and good.

**23. [p40 / 29] Messages are introduced before the network that makes them.**
Verdict: Reading order and repetition.
Reasoning: Section 5.4.4 says "what a message says is learned". The paragraph "Messages." in the next section says it again, with the reason. The word "message" also means two things: what a vertex hears in a round ($m_v^{(r)}$) and the representation sent by an agent ($\xi_j$). The queue noted this and the move score now says "message representation", but the first use does not.
Action: Move 5.4.4 into Section 5.5 next to the "Messages." paragraph, so the idea, the graph and the reason come together, and use "vertex message" and "agent message" from the first use.

### Section 5.5, how a decentralised agent chooses its move (pp. 40 to 44 / 29 to 33)

**24. [p41 / 30] Figure 5.5 caption: "The value is used only in training."**
Verdict: "The value" is undefined here.
Reasoning: The value head is introduced in Section 5.10. Here "value" is a bare word (question 3).
Action: "The value estimate, a second output used only in training (Section 5.10)" or leave it out of this figure.

**25. [p41 / 30] "The network follows van Knippenberg, who built on PRIMAL... It replaces their graph convolution with general message passing, so that a vertex can weigh a neighbour by what is on it."**
Verdict: Good. The source is cited where it is used and the change comes with its reason (question 2). Keep.

**26. [p41 / 30] "What the network reads" lists the facts, and the controllers appear in it.**
Verdict: A first reader drowns here.
Reasoning: The paragraph lists five facts, then explains them over the next four paragraphs (the distance label, the relative label, the scaled label). It also names "an earlier agent in the same decision" and the set $\mathcal V_{\prec i}$, which only means something for the centralised controller, two sections later.
Action: List only what a decentralised agent reads. Introduce $\mathcal V_{\prec i}$ in Section 5.6 where it is used.

**27. [p41 / 30] "A zone or the centralised controller sees more agents, so the crowding of those agents could be worked out, but no controller reads it."**
Verdict: It states something that is not done.
Reasoning: A sentence about what could be and is not tells the reader nothing to use (question 8). It also fights the heading "for every controller" (comment 21).
Action: Drop it, or say plainly that every network reads only its own agent's feature.

**28. [p41 to 42 / 30 to 31] Three forms of one distance ($\eta$, $\tilde\eta$, $\eta/50$).**
Verdict: Reasons are given. Symbols are many, and one claim is not the whole story.
Reasoning: Each form has its reason, relative so the way to go is easy to read, scaled so the label stays near the other facts. But three symbols for one input is a lot (question 6). The bigger point is question 10. The text says the 50 is the same in every warehouse "so the label means the same in each", and that it "stays below 1" in the 16-agent warehouse. That is true there. In the large warehouse the label reaches 2 to 4, and that was the cause of the waiting found on 2026-11-30 (Appendix K, "What the large warehouse does to the distance input"). The Method does not say so, and the sentence "means the same in each" is too strong.
Action: Keep the numbers, soften the claim to "in the 16-agent warehouse", and add one pointer to Appendix K. This does not put the cap in the model. It only keeps the sentence true.

**29. [p42 / 31] The message passing equations.**
Verdict: Plain words first, then the formula, as asked. Good.
Missing reason: Why the mean? The sentence "with the mean collecting what arrives" gives none. One clause is enough (a mean has the same size for any number of senders and does not depend on their order), as the chapter says later for the pooled readout.

**30. [p42 / 31] The "Messages." paragraph.**
Verdict: The reasoning is the best part of the chapter (a hand-made message cannot say which way the sender is heading, the weights are shared so the receiver's loss reaches the sender). But it is one paragraph of eleven lines and it repeats comment 23. After the move there, split it into "what a message is" and "why one round".

**31. [p43 / 32] Scoring each move, "Only moves that exist", Figure 5.7.**
Verdict: Good. The grid versus graph argument (a move has no name, only the vertex it leads to), the pointer mechanism cited, the five slots example, PRIMAL credited. Figure 5.7 is concrete and the caption names the agents. No change.

**32. [p44 / 33] "No memory."**
Verdict: Reason is given (memory makes training heavier). Add to the Discussion list that a memoryless policy may favour the controllers that see more, which the old queue already notes. Check the Discussion has it.

**33. [p44 / 33] "The decentralised policy" comes last.**
Verdict: Order.
Reasoning: The formula $u_i\sim\pi^{\mathrm{dec}}_\theta(\cdot\mid o_i(t))$ and the statement that every agent uses the same policy come after seven paragraphs of detail about the network. The sentence "decides for one agent from what that agent sees" repeats the Problem Formulation.
Action: Move it to the section opening, right after "Every learned controller chooses moves with the same network". Then the details read as the inside of that policy.

### Section 5.6, the centralised and section-based controllers (pp. 44 to 46 / 33 to 35)

**34. [p44 / 33] "One agent after another" is said three times.**
The section opening ("run the network on a larger window, for one agent after another"), the paragraph "Centralised. It does not pick the joint action in one go... the agents choose one at a time" and the long paragraph "Each agent runs the network on every vertex it can stand on, once per agent in priority order".
Verdict: Repetition. Action: say it once, with the three-agent example, and keep the reason (the joint actions grow exponentially).

**35. [p44 / 33] "...so the controller is still central."**
Verdict: The answer to your own question is too quick.
Reasoning: Your earlier comment was "if they select one at a time, is it still centralised, what can we criticise about this way of doing it?". The text says it is still central and stops. What can be criticised is real. The order is fixed per episode, so a late agent always gets what is left. The choice is sequential, so it is not a joint optimum. Both belong in the Discussion.
Action: One clause here, the criticism in the Discussion.

**36. [p44 to 45 / 33 to 34] The claim mask.**
Verdict: Good. The reason an earlier agent may not move onto an agent that has not chosen yet (that agent may stay) is clear, and it says what differs from prioritised planning. Keep.

**37. [p45 / 34] "What the larger window adds."**
Verdict: Honest, but the last paragraph is a finding.
Reasoning: "In a large warehouse one earlier choice changes the mean very little... What sets it apart from a decentralised agent is mainly that it knows the earlier choices near it..." is an argument about what the controller really adds. The old queue already put this in the Discussion. In a Method chapter that should give design reasons only, it reads as a result.
Action: Keep the design reason (the mean makes the window the same size whatever the size of the warehouse) and move the rest to the Discussion.

**38. [p45 / 34] "The zones are blocks of neighbouring aisles, as equal in size as the aisles allow."**
Verdict: No reason given (question 1).
Reasoning: The text says what the cut is and that it is not the SKU categories. It does not say why this cut. The old queue notes that the code cuts three bands of consecutive aisles. Why bands, and why three?
Action: One reason (for example, a cut that needs no knowledge of the stock, so the controller does not get the SKU categories for free). If the true reason is simply "the simplest cut", say that. Ask the author.

**39. [p46 / 35] The halo and "At the border".**
Verdict: Good. DistDGL is cited where the idea is used, and the cost of deciding in zones is named as part of the comparison. Keep.

**40. [p46 / 35] Figure 5.8 (claim mask).**
Verdict: Concrete, drawn in the viewer style, and the caption says what (b) and (c) show. Now the only picture of a zone in the thesis, since the Problem Formulation figure was removed today. If the reader needs a picture of the zones themselves, panel (a) has to carry it.

### Section 5.7, when moves still clash (pp. 46 to 47 / 35 to 36)

**41. [p46 to 47 / 35 to 36] The four rules of conflict resolution.**
Verdict: Correct but hard to follow and without an example.
Reasoning: "Ready", "handled", "waits on" and "never ready" are words from the algorithm, not from the reader's vocabulary (question 5). Rule 4 repeats the paragraph right after it ("An agent is never ready when the agents it waits on form a circle"). There is no worked example. A swap and a follower are easy to show with three agents in a row.
Action: Plain words first ("an agent that wants a vertex waits until the agent on it has moved"), a three-agent example, then the list. Merge rule 4 with the paragraph after it.

**42. [p47 / 36] The workstation lock paragraphs.**
Verdict: Two long paragraphs that do two jobs.
Reasoning: The first says what the rule cannot solve. The second explains why no rule is added and what each controller learns. The second leans on the reward (the wait cost, the override term) before the reward is defined, and it is largely a discussion of learned behaviour, which the old queue also put in the Discussion.
Action: Keep one paragraph (the lock exists, no rule is added, and the reason). Move the rest to the Discussion or to the reward section, where the costs are defined.

**43. [p47 / 36] "...the warehouse is random only through the arrival of orders and the dock drawn at random for each shipment and put-away."**
Verdict: Not the whole story, and said three times.
Reasoning: The starting stock is also drawn at random for the seed (Experiments, "The starting stock"). I added it to the Limits entry today. This sentence, the one in the learning problem ("Its randomness is the arrival of orders and the dock...") and the Limits entry say the same list, and two of them are now out of date.
Action: Say it in one place (the Limits) and point to it from the other two, or update all three.

### Section 5.8, the learning problem (pp. 48 to 49 / 37 to 38)

**44. [p48 to 49 / 37 to 38] The tuple, Table 5.1 and the observation function.**
Verdict: Too much formal scaffolding for what is used.
Reasoning: The tuple has eight elements. After it only the reward and the discount are used again. Table 5.1 says "where it was defined" for each element, which repeats the text above. The observation function repeats what the three policy equations already condition on. Ask question 6: which of these symbols does the reader need? The reason for the form is given (a partially observable stochastic game is the standard model, Hansen).
Action: Keep the sentence on why a POSG, and consider keeping only the table or only the text, not both.

**45. [p49 / 38] "Messages and the moves of earlier agents are not part of what an agent sees (Section 5.4)."**
Verdict: This contradicts the centralised policy.
Reasoning: Equation (5.17) conditions on $u_{\prec i}(t)$, the moves of earlier agents. The sentence says they are not part of what an agent sees. It means "not part of the observation $O_i$", but the reader cannot tell.
Action: "The moves of earlier agents and the messages are inputs of the policy, not of the observation function", or drop the sentence.

### Section 5.9, what an agent is rewarded for (pp. 49 to 51 / 38 to 40)

**46. [p49 / 38] The opening paragraph and Table 5.2.**
Verdict: The opening is plain and good ("a step closer to done pays, a wait costs a little and a step away costs most").
Problem: Table 5.2 lists $\gamma$ as the "weight" of the progress term. $\gamma$ is the discount, the progress term has no weight of its own. Ask question 6 and 10. Either say "weight 1, discount $\gamma$" or move $\gamma$ out of the weight column.

**47. [p50 / 39] "The reason is that an agent avoids a charge on finishing by never finishing."**
Verdict: "The reason" has no referent.
Reasoning: It follows the paragraph on progress counted only within a task, but the reader has to work back to see which choice it justifies.
Action: Open with the choice ("The count restarts with every task, because...") and then give the reason. Check the long potential argument that follows for the same order (choice, then reason, then the caveat that the guarantee holds only within a task).

**48. [p50 to 51 / 39 to 40] No collision penalty, the 12-step example, the detour argument.**
Verdict: Good. Reasons are given with the alternative (the $-2$ of van Knippenberg), the numbers are concrete (about 20.8, then 0.2 and 0.7), and the order of the three actions is checked. The last paragraph ("Over a whole route the order of waiting and a detour turns round... so $c_{\mathrm{wait}}$ makes standing still dearer than moving, rather than making an agent yield") is a finding. The old queue put it in the Discussion. Move that conclusion there and keep the arithmetic here.

### Section 5.10, how the controllers learn (pp. 51 to 52 / 40 to 41)

**49. [p51 / 40] The critic paragraph.**
Verdict: The reason is thin.
Reasoning: "So the critic sees the same window as its own policy, because what a controller sees is set by the agents it decides for, so that limit should hold when it learns as well as when it acts." It rejects the standard centralised-critic setup (Lowe et al.) without saying what is lost. Be critical.
Action: One clause on what is given up, and in the Discussion that the decentralised controller does not learn the cost it causes others because of its credit, not its critic (the old queue says so).

**50. [p51 to 52 / 40 to 41] Truncated episodes, the credit group, the own-policy-per-rule paragraph.**
Verdict: Good. The cut-not-ended reason, the mean credit with its reason (same scale, same PPO values), and "the gain then compares two whole systems, and part of it can come from training" are the kind of honest reasons the chapter should have everywhere. No change.

### Section 5.11, Token Passing (p52 / 41)

**51. [p52 / 41] "...every generated warehouse is (Appendix well-formed)."**
Verdict: A broken sentence, a real mistake.
Reasoning: Line 1099 to 1101 reads "It is also one of the methods that promise to finish every task when the warehouse is well-formed, and every generated warehouse is (Appendix~\ref{app:wellformed})." The word "well-formed" is missing after "is". The Problem Formulation had the same fault in line 71, which I fixed today.
Action: "and every generated warehouse is well-formed (Appendix D.3)."

**52. [p52 / 41] "...for the sake of one router."**
Verdict: Wrong word.
Reasoning: The queue records that "router" was replaced by "controller" ([A106]). It is still here, and in "5.Experiments.tex" (line 325, "the router learns on the...").
Action: "for the sake of one controller" or "one planner", since Token Passing is the reference planner.

**53. [p52 / 41] Why Token Passing and not Token Passing with Task Swaps.**
Verdict: Good. The reason (with swaps an agent can lose its task, a learned agent keeps its task once it has one) is given where the choice is made. Keep.

## Other things I found

- **"Section 5.x" numbers.** The comments above use the PDF numbers (5.1 to 5.11). The `4.Implementation.tex` source uses labels. Do not copy my numbers into the text.
- **Two chapters in one file.** The Method and the Implementation are both in `4.Implementation.tex`, so a search for "router" or "randomness" covers both. The same four items (randomness list, "router", $h(k)$, $\sigma$) may also be in the Implementation chapter. I did not read it.
- **Reading order of the appendices.** The Method sends the reader to Appendix C for six equations. If you want the Method to stand alone, these are the first place to cut.

## Status, 2026-12-03 evening

Fixed ([A182]): 51, 52, 45, 43, 15, 38 (three zones, number not tuned, no reason added), 10 (first clause only, tagged OPEN, the author revalidates). 28 done later (softened claim, pointer to Appendix K, three sentences in the Discussion, Relation to earlier work). 47, 46 and 49 done. 48 and 37 stay in the Method on a second look. 44 done (table removed). 9 done. 42, 41, 35, 34, 33 done. 32 not applied. 48, 37 stay. 30, 29, 27, 26, 24, 22, 21, 20 done. 28 and 23 not applied. 19, 18, 17, 16, 13, 12, 8, 7, 5, 3, 2, 1, C1 done. All review comments are now done or decided, and Figure 5.2 moved into Section 5.2 (author, 2026-12-03).

## Hand-off checklist

- Fix "every generated warehouse is (Appendix D.3)" (comment 51) and "one router" (52).
- Update the randomness list in the Method (43) to include the starting stock, or point to the Limits.
- Say in one sentence why the pick ranking has no weight and the placement score has $\beta$ (10).
- Add the opening and closing paragraphs of the chapter (C1).
- Split Section 5.2 into four subsections (7). Drop $h(k)$ (8), $\sigma(j)$ (19) and decide on $D$, $K$ (9).
- Name the two "crowding" measures apart (21). Name vertex messages and agent messages apart (23).
- Soften "the label means the same in each" and point to Appendix K (28).
- Move the findings out of the Method into the Discussion (35, 37, 42, 48, 49).
- Cut repetition: opening paragraph (1), assignment rule (15), standing still caveat (12), "one agent after another" (34), crowding definition (22).
- Fix forward references: priority order (16), Figure 5.3 caption (18), "the value" (24), the reward terms in the lock paragraph (42).

## Priority order

1. Mistakes and the code gap: comments 51, 52, 43, 10.
2. Names that mean two things: 21, 23, 5.
3. Claims that are too strong or contradictory: 28, 45, 9.
4. Findings in the Method that belong in the Discussion: 35, 37, 42, 48, 49.
5. Repetition and reading order: C1, 1, 12, 15, 33, 34.
6. Symbols that do not earn their place: 8, 19, 44, 46.
7. Figures and wording: 18, 20, 24, 41.

## Questions for you

1. Comment 15. Should the assignment rule sit in the Problem Formulation or only in the Method?
2. Comment 10. Should the pick ranking carry the same weight $\beta$ as the placement score, or stay as it is and be explained?
3. Comment 38. What is the reason for cutting the zones as three bands of aisles?
4. Comment 28. Do you want the Appendix K pointer in the Method, or does that open a door you want closed?
