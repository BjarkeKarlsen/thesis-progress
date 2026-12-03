# Thesis review: red comments, verdicts and actions
Source: Downloads/main_part1.pdf (Master thesis "Coupled Storage Routing Problem with SLAP and MAPD").
Each entry: [page] original comment → verdict → reasoning → action.

## Global structural verdict (applies to many comments)
- Chapter 2 "Project Description" duplicates the Introduction and should be removed as a chapter.
- Suggested structure:
  1. Introduction: motivation, problem, gap in 2 sentences, RQs, contributions in plain language, scope/delimitations, outline.
  2. Background: SLAP, MAPF/MAPD incl. Token Passing, RL, GNN, congestion.
  3. Related Work: thematic, ending with a comparison table and the research gap.
  4. Problem Formulation.
  5. Method.
  6. Implementation.
  7. Experiments: setup incl. hypotheses and load definition, results, discussion.
  8. Conclusion.
- Rule: define a term before its first use; describe each thing (e.g. Token Passing) once, then refer back to it.

---

## #1 [p9, List of Tables]
> "Are we not missing a table of word meaning here?"
- Verdict: Yes, but a glossary alone is not enough.
- Reasoning: The thesis uses many coined terms (main load, keep up, served share, closing the loop, section-based, controller) that appear in Chapter 1, far from any definition.
- Action: Add "Terminology and abbreviations" after the List of Tables. Also define every term at first use in plain words.

## #2 [p10, Introduction, Token Passing sentence]
> "Should we cite Token Passing here? Does the sentence with why Token Passing are here make sense or is it way to off? Are we too technical in the introduction?"
- Verdict: Yes (cite), the sentence is off-topic for an intro, and yes the intro is too technical.
- Reasoning: "It comes from the paper that defines MAPD" has no citation at that point. "It needs no training so it sets the main load" is a design detail, not motivation. The same paragraph also lists three controllers, GNNs, RL and TP.
- Action: Cite H. Ma et al. 2017 at first mention. Reduce TP to one clause ("a classical non-learning MAPD planner as reference"). Move the load-calibration reasoning to Experimental setup. Intro order: motivation → two layers → coupling example → gap → what the thesis does.

## #3 [p11, Introduction, "main load"]
> "Does the wording main load mean anything here for the reader or should they just know that they are tested under a load which is where new task comes in at a certain speed.?"
- Verdict: The wording means nothing to a first-time reader; the user's replacement idea is better.
- Reasoning: "Load" is the order arrival rate. "Main" sounds like "biggest" and hides the calibration to TP.
- Action: Say "tested at a fixed order arrival rate". Define formally as orders (or tasks) per step in Experiments. Rename to "test load" or "operating load" everywhere.

## #4 [p12, 2.1 Aim and scope]
> "The Aim and scope is before the research question, but is it not just the same 4 things as the research question? Does the Aim and scope belong after the research question? Does we need test in the Project Decription before the aim and scope?"
- Verdict: Yes, they duplicate each other. Aim and scope should not precede the RQs.
- Reasoning: The four varied things (storage rule, controller, communication, scale) are the experiment's independent variables, which the RQs already express.
- Action: Delete "Aim and scope" as written. Move the factor list to Experiments (Table 8.1 already has it). Keep one aim sentence in the Introduction. Put a short scope/delimitations paragraph after the RQs. Order: gap → RQ → contributions → scope.

## #5 [p12, margin note on "main load 0.6", "keep up", "main result"]
> "The main load at 0.6? What does it tell the reader? Would the reader not question this? The main load should it not just be a load defined from running a load where the Token Passing is keeping up? What does keep up mean for the reader? Will they understand it? The main result? are we sure it is a big thing to say it is the main result."

### #5a: "main load at 0.6, would the reader question it?"
- Verdict: Yes.
- Reasoning: 0.6 looks arbitrary. The text says only "busy but not at its limit".
- Action: Justify with the queueing argument (see #6). Give absolute numbers per size: λmax (orders/step) for TP under fixed storage, and 0.6·λmax. Add a sensitivity sweep (e.g. 0.4, 0.6, 0.8 of λmax), including a load near the limit (see #12e).

### #5b: "should the load be defined from running where TP keeps up?"
- Verdict: That is already what the thesis does (0.6 of the highest rate TP keeps up under fixed storage). The user's point is that it is not explained clearly.
- Reasoning: The load is calibrated to one specific baseline in one specific condition. Acceptable, but it must be stated up front, and it is a limitation if the baseline changes.
- Action: Write the calibration procedure explicitly in Experimental setup.

### #5c: "what does keep up mean for the reader?"
- Verdict: Not understandable as used.
- Action: Define "stable" once: backlog bounded and throughput equals release rate (H. Ma et al.'s bounded service time). Use that term, or define "keeps up" once and use it consistently.

### #5d: "the main result?"
- Verdict: Overclaim.
- Reasoning: The results are not known when the intro is written, and the intro is not the place to rank results.
- Action: Replace with "primary comparison".

## #6 [p12, busy fleet, "keeps up", served share]
> "So why is important that the fleet is busy and not waiting will a question be? How do we answer this? So a fleet keeps up when is defined after the usage of the word multipe times. Should we not define it and then say what it is used for and why it is important? Why do the then measure it by the served share if it does not keep up? what is the served share will the reader again ask. Is it too technical already?"
- Verdict: Definitions must come before use, and the justification is missing in the front.
- Reasoning: The real reason: at low load the fleet is idle, so there is no congestion and storage barely matters. Near the limit, waiting grows sharply as utilisation approaches 1 (queueing behaviour), so a small travel saving turns into a large waiting saving and the "gain" would measure closeness to the limit, not what storage adds. When a fleet is unstable, the mean service time over finished tasks is biased (backlog keeps growing), so served share is used instead.
- Action: Add a Definitions block in this order: (1) service time, (2) stable/"keeps up", (3) why a busy-but-stable fleet is the test point, (4) served share and why it is only used for unstable runs.

## #7 [p12, left margin note on "scale"]
> "The scale comes out of nothing what does it mean since it is hard to understand from the RQ. Since we need to define it again in the text below. Do they need to the network is a graph at this point? Here the Token Passing have the information. Robot join or leave during a run why is it here? Good with the time."

### #7a: "the scale comes out of nothing"
- Verdict: Right.
- Action: Rename the factor "fleet size and warehouse size (size generalisation)". Define in one sentence: train at 16 agents, test at other sizes with warehouse and order rate scaled together.

### #7b: "do they need to know the network is a graph at this point?"
- Verdict: No.
- Reasoning: The GNN size-independence property is background (Section 3.4).
- Action: Cite it only in Background; remove from scope text.

### #7c: "Here the Token Passing have the information"
- Verdict: TP sets the load per size, which is correct but belongs in Experimental setup, not here.

### #7d: "Robot join or leave during a run, why is it here?"
- Verdict: It is a delimitation, not part of the scale explanation.
- Action: Move to the scope/delimitations list.

### #7e: "Good with the time"
- Verdict: Keep: decision time is reported as a cost next to the main test, not as part of it.

## #8 [p12, Token Passing mentioned early]
> "We mention Token Passing a lot early on but is that not a choose later on and then it should be a planner model or a plan MAPF we should mention earlier on? Does it not feel more right to do so?"
- Verdict: Right.
- Reasoning: TP is a baseline choice, described in four places (Introduction, 2.1, 4.2, 7.1). The reader should first meet the class of planner (MAPD/lifelong planners) and then TP as one instance.
- Action: Describe TP once in Background 3.2 or Related Work 4.2. Everywhere else write "the TP baseline (Section X)".

## #9 [p13, text above RQ1 and RQ2]
> "RQ1 and RQ2 does it need the text above since it should be understood from the RQ itself, right?"
- Verdict: The text above is partly redundant, but that exposes a flaw: the RQs depend on it.
- Reasoning: RQ1 and RQ2 embed conditions ("at a load where the fleet keeps up"), which forces explanation around them. An RQ should stand alone.
- Action: Shorten RQs, e.g. RQ1: "Does demand-based storage shorten order service time compared with fixed storage, and does the gain depend on the controller?" Move load conditions to setup. Consider whether main RQ + four sub-RQs is too many for a master's thesis; check RQ4 is not a side project.

## #10 [p13, Contribution 1]
> "The each changes what the other face is not goo wording."
- Verdict: Right.
- Action: Rewrite, e.g. "decisions in one layer change the problem the other layer faces" or "storage shapes routing, and routing congestion shapes storage".

## #11 [p13, Project Description and Contributions]
> "Should it have been the research question then the aim and scope. What is the difference here between the project description and the introduction. Do we not present the product in the introduction instead of having it in the product description? Is the contribution too early? Is it wrong to cite Heskett here and first do it when we present it? A simulator? do we mean a RL learning or are we refering to the whole GNN with RL? Why the Token Passing here? Is that part of our contribution? 3. Here what make sense and what does not make any sense to have here?"

### #11a: RQ then aim and scope? Difference between Project Description and Introduction?
- Verdict: Yes; there is no real difference, so merge. See global verdict and #4.

### #11b: "Is the contribution too early?"
- Verdict: No. Contributions normally end the Introduction. The problem is that they use undefined terms.
- Action: Keep, but rewrite in plain, self-contained language with chapter references.

### #11c: "Is it wrong to cite Heskett here?"
- Verdict: Not wrong; citing at first mention is fine. But a contribution list should be self-contained.
- Action: Write "a classical popularity-based rule" and keep the Heskett citation in Background 3.1.

### #11d: "A simulator? RL learning or the whole GNN with RL?"
- Verdict: Ambiguous wording.
- Reasoning: Contribution 3 is the environment (warehouse model, generator, logging, RLlib multi-agent interface), not the learner.
- Action: Call it "simulation environment" or "benchmark". The GNN+PPO controllers are described separately.

### #11e: "Why the Token Passing here? Is that part of our contribution?"
- Verdict: No, TP is not a contribution.
- Reasoning: The TP versus learned-controller control argument (only the storage rule changes between TP runs) is experimental design.
- Action: Move to Method/Experimental design and Threats to validity.

### #11f: "3. what makes sense and what doesn't?"
- Verdict: Keep the first sentence (environment can swap rule and controller independently, same warehouses and orders). Remove the TP argument and the training-run caveat.
- Action: Contributions = (1) integrated model, (2) congestion-aware storage rule, (3) simulation environment, optionally (4) empirical findings.

## #12 [p14, Expected outcome]
> "Excepted outcome is it needed and does it provide any good information for a thesis? Is this almost the same as moving the aim and scope with is what we measure and then present hte excepted outcome as part of it? Then the gain should be largest for the centralised? is it not maybe wrong since it will at the most mixed signal for its learning? Does the Token Passing belong here? Should we redefine the word the main load as the speed the task arrives at or the order? Which is it the reader will be very confused by the the word the main load. RQ2 change a little at the main load? What do we mean? That the closed loop forfills the most task? is it the congestion-aware. Arriving work what is this? RQ3. What do we mean here? Why the larger warehouse should be easy to serve as the smallest is it not easier in a smaller warehouse since there is less congestion with less agent. The simpliest case is the small warehouse. RQ3. Every size gives each robot the same space and aisles of the same depth meaning? i do not get this? We assume as more agent gets to the network the less good it will perform due to congestion and each agents has to guess what the other agent want to do. Yes we assume the with message help the agent, since now they have a way of talking together, which we assume that it helps the when the warehouse grows in side. The load at 0.6 we have to know for the reader in the implementation of the graph how many task or orders is that?"

### #12a: Is "Expected outcome" needed / same as aim and scope?
- Verdict: Not as a section near the front. Hypotheses are acceptable if reasoned.
- Action: Convert to hypotheses H1–H4 in Experimental setup, each with reasoning, and check them in Discussion.

### #12b: "Gain largest for the centralised? Mixed learning signal?"
- Verdict: The user's doubt is justified.
- Reasoning: The thesis argues the centralised controller sees every agent's destination. But each action is judged by the average reward of the agents choosing together with it, so the centralised controller gets the weakest and noisiest credit assignment. Both effects are plausible.
- Action: State both mechanisms, or say "the gain may differ by controller". Avoid a confident directional claim that may fail.

### #12c: "Does the Token Passing belong here?"
- Verdict: A TP expectation ("learned controllers come close to TP") is acceptable only as a hypothesis with a reason (learned MAPF policies often trail planners unless trained by imitation).

### #12d: Redefine "main load" as arrival speed of tasks or orders?
- Verdict: Yes. See #3 and #5.
- Action: Pick one unit (orders per step or tasks per step) and use it everywhere.

### #12e: RQ2 "change a little at the main load", "arriving work"
- Verdict: Logic problem, not only wording.
- Reasoning: The text predicts that closing the loop changes little at the test load because aisles are rarely full. It also predicts the fleet serves more of the arriving work. But the test load is defined so that all fleets keep up, so served share is about 100% and cannot differ. The experiment is predicted to give a null result.
- Action: Test RQ2 at a load near λmax or sweep the load. Replace "arriving work" with "released tasks".

### #12f: RQ3 "larger warehouse should be easy to serve"; is the small warehouse simplest?
- Verdict: The user's intuition is reasonable; the thesis wording is the problem.
- Reasoning: In the thesis, "easy to serve" only means TP keeps up at each size (a validity check, not an answer to RQ3). The load is recalibrated per size.
- Action: Move this sentence to setup as a validity check. State that RQ3 tests transfer of a policy trained at 16 agents. Keep the hypothesis that the decentralised controller falls behind first.

### #12g: "Same space and aisles of the same depth, meaning?"
- Verdict: The user asked for plain meaning, and the thesis does not give it.
- Reasoning: The generator adds blocks and aisles as the fleet grows, so robots per aisle and floor per robot stay constant. Density is therefore constant, so the experiment does not directly test "more agents → more congestion".
- Action: Say this in plain words. If congestion versus agent count must be tested, add a separate density factor.

### #12h: Messages help when the warehouse grows
- Verdict: This is an extra hypothesis that RQ4 does not test.
- Reasoning: RQ4 does not vary size. Related work suggests the effect may be modest (Pham and Bera: success 85 → 79 without messages, in one 80x80, 4-agent test).
- Action: Either add a size interaction to RQ4 or state the hypothesis only at the tested size, and say the effect may be small.

### #12i: "The load at 0.6, how many tasks or orders is that?"
- Verdict: Required.
- Action: Add λmax and 0.6·λmax per size (orders/step and tasks/step) to Table 8.1/8.2.

## #13 [p15, 3.1 SLAP]
> "SLAP i feel like this text is a bit hard to get what we want to present from it. There is a lot of sources and is the also empty source?"
- Verdict: Right. It is dense and not linked to why the thesis needs it.
- Reasoning: Many sentences each carry one claim and one citation. "Empty source" is unclear: check for bibliography entries never cited, and citations that do not support their sentence.
- Action: Give each paragraph a topic sentence and a link to the thesis ("static SLAP assumes fixed demand, so DSLAP matters here"). Keep only sources used later. Replace "ibid." (used in 3.1, 3.2 and Chapter 5) with author-year citations, since "ibid." is not normal in author-year styles.

## #14 [p15, 3.1 SLAP]
> "Does it feel like AI or just a bit hard to read?"
- Verdict: I cannot tell who wrote it, but it reads machine-flat.
- Reasoning: Uniform short sentences, "So…" chaining, illustrative asides, no variation in emphasis.
- Action: Vary sentence rhythm, add signposting ("This matters because…"), state your own judgement where you make a choice. Check your university's rules on disclosing AI writing assistance.

## #15 [p17, citation style]
> "Note the citation is not the same everywhere... The Krnjaic et al., 2022 and the Pham and Bear (2024) is not the cite style. We need to have on style for citation"
- Verdict: Right.
- Reasoning: Both narrative and parenthetical forms are valid, but they are used without a rule. Some narrative citations appear to lack parentheses around the year ("Ng, Harada, and Russell 1999 show").
- Action: Use biblatex authoryear with \textcite when the author is the sentence subject and \parencite otherwise. Use "et al." consistently. Re-check the PDF.

## #16 [p18, 4.1]
> "4.1 maybe need to be a bit easier to read."
- Verdict: Yes.
- Reasoning: 4.1 is a run of "paper X does Y. Their routes, though…" paragraphs.
- Action: Reorganise by theme (storage-only, storage plus picker routing, robotic mobile fulfilment). End with a table: paper | storage handled | routing handled | learned? | traffic fed back to storage? The table also supports the gap claim (#21).

## #17 [p18, 4.2, Token Passing duplicated; CBS?]
> "Since we present Token Passing here can we maybe remove it from implemtation and just state we are using it since it feels like we are mention it doubled. Then we should question later on if we should have used a CBS instead of a Token Passing to compare against? Why the Token passing? Did we make a mistake here?"
- Verdict: Describe TP once. The baseline choice needs an explicit defence. CBS is not the right alternative.
- Reasoning: CBS is a one-shot MAPF solver, not a lifelong MAPD planner. A stronger lifelong baseline is Rolling-Horizon Collision Resolution (RHCR, J. Li et al. 2021), which scales to 1,000 agents in simulated warehouses. TP is a reasonable choice: designed for MAPD, guarantees on well-formed instances, cheap to run, and it fits the load calibration. A possible confound: Section 5.6 says all learned controllers share one task-assignment rule, but TP assigns tasks itself.
- Action: Remove the TP description from Implementation; refer back. Add a "Why TP" paragraph (3 reasons above). Acknowledge RHCR as a stronger baseline and a limitation, or add it if time allows. State the assignment confound under Threats to validity.

## #18 [p19, 4.3 learning-based routing]
> "One this is the reader can follow the link but does the papers not have a title for each of the models so they would understand or remeber what we are talking about. Then the manager and zone we have not done why did we not do this since we know of it and why did we model it as centralized just for a section of the warehouse?"

### #18a: Use model names
- Verdict: Right. Only PRIMAL, SeParS and PICO are named.
- Action: Give each method a short name. (Verify from background knowledge: Q. Li, Gama et al. 2020 = decentralised GNN path planning; Q. Li, Lin et al. 2021 = MAGAT; Z. Ma, Luo, H. Ma 2021 = DHC.)

### #18b: Why no learned manager/zones; why centralised per section?
- Verdict: Defensible, but must be stated.
- Reasoning: The section-based controller is a fixed geometric partition where all agents in a zone choose in sequence. Krnjaic et al. use a learned manager that assigns workers to zones. The thesis's version is the middle point on its own granularity axis (whole fleet / zone / one agent), without a learned hierarchy, which isolates decision granularity.
- Action: In 4.3 or 6.4, say the manager is not learned and why. Say it is inspired by Krnjaic et al. and list the missing hierarchy as a limitation. Use one term, "zone" or "section", throughout (the text mixes both).

## #19 [p19, 4.4 intro]
> "This line is just a repetition from the GNN should we only mention it here so the reader dont read it twice?"
- Verdict: Right.
- Reasoning: The "places" versus "agents" distinction repeats the end of 3.4.
- Action: Define it once in 3.4. In 4.4 use one signpost sentence.

## #20 [p19, 4.4.2 GNN over agents]
> "GNN over agents here do we not repeat the same articles as before and should we not use the article name , so the reader can remeber it. And the text is a bit of repeting from earlier?"
- Verdict: Right on both.
- Reasoning: Knippenberg et al. and Pham and Bera appear in 3.3, 3.5, 4.4.1, 4.4.2 and Chapter 5.
- Action: In Background cite them only for the general concept. In Related Work describe them in depth and use method names.

## #21 [p20, 4.5 Research gap and positioning]
> "Does this feel right here to have the research gap and positioning of this thesis? Also i think the headline is wrong... Then should this not be part of aim and scope or where should this be places."
- Verdict: The gap belongs at the end of Related Work, with a short version in the Introduction. The headline is too long.
- Reasoning: Standard practice is that the Introduction states the gap briefly and the literature review ends with it. It does not belong in "aim and scope".
- Action: Rename to "Summary and research gap". Soften "none of this work closes the loop" to "to our knowledge". Check the robotic mobile fulfilment literature carefully before claiming novelty. Support the claim with the comparison table from #16.

---

## Hand-off checklist
1. Delete Chapter 2. Move factors and load definition to Experiments, scope to the Introduction, and Expected outcome to hypotheses H1–H4.
2. Add a glossary. Define "stable", "served share", "service time" and "load" before first use.
3. Shorten the RQs and remove embedded conditions.
4. Fix RQ2: test near λmax or sweep load, because served share is saturated at 0.6.
5. Rewrite RQ3 (state that density is constant, so it tests transfer) and RQ4 (add the size interaction or restrict the claim).
6. Make the centralised-gain hypothesis two-sided.
7. Describe TP once. Add "Why TP", RHCR as a limitation, and the assignment-rule confound.
8. Restructure 4.1 thematically with a comparison table. Name each method. Remove duplicated GNN text.
9. Put the gap at the end of Related Work, soften it, and add a short version to the Introduction.
10. Unify citation commands, remove "ibid.", and use one term for "zone"/"section".
11. Rewrite dense Background text with topic sentences. Check the university AI-disclosure rule.