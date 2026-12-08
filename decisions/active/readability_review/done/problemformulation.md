**Direct answer:** Most of your doubts are right. Chapter 4 explains the same mechanism in several places, uses terms that the text never defines, and has two real mistakes: Eq. 4.16 has a unit error, and the assignment rule is only a forward reference. Your doubt on #1 is wrong, and #28 and #31 are only partly right.

## File check

- The only file is `main.pdf` (84 pages, 2.73 MB). It has 580 annotations, 31 of them FreeText, all on PDF pp. 21–32, which are thesis pp. 10–21 of Chapter 4, "Problem Formulation".
- There is no second build, so there is no old/new question. The colour field is empty in the file, so I could not confirm that the comments are red. I treated all 31 FreeText items as yours.
- I read the text under each comment in this PDF. Your LaTeX source may be ahead of it. Anything you say you already changed that I cannot find is "not verifiable from the file".
- Two problems apply to many comments. "Storage update" means three things: the moment, the arrival, and the decision. "Zone" and "section" are mixed.
- Outside-field claims below are from my own knowledge, so verify them. I ran no web search.

## Comments in PDF order

#1 [p21, 4.2 Agents and collisions]
"Her why is it u_m and not u_n as the number"
Verdict: No. Your doubt is wrong.
Reasoning: The joint action is \(u_t=(u_1(t),\dots,u_m(t))\) and the fleet is \(m\) agents. The index must be \(m\). \(n\) is already the number of order lines in \(z=\{(k_1,q_1),\dots,(k_n,q_n)\}\) on p22.
Action: Keep \(m\). Optionally add "(one choice per agent, \(m\) in all)".

#2 [p22, 4.2]
"Here we should not define it belong to the controller and so on it is probably better to only state the enviroment rules"
Verdict: Yes.
Reasoning: "They belong to the environment and not to any controller. The Method says what happens when two chosen moves would break them (Section 5.7)" is a design claim and a forward pointer. A reader at this point only needs to know what is illegal.
Action: Replace with: `The two rules are hard limits: no run may break either one.` Move the "environment, not controller" argument to Section 5.7. The rest of Fig. 4.2's caption is fine.

#3 [p24, 4.5 Replenishment]
Your long comment, split below.

a) "is this text not a bit mixed?"
Verdict: Yes.
Reasoning: The section mixes four things: the arrival rule (\(\chi,y_t\)), the storage update, stock on its way (\(x^{in}\)), and lost pallets. It does not follow the order in which events happen.
Action: Reorder the section along the pallet's life: order lines sold → counter \(\chi\) → pallets arrive at a dock (Eq. 4.6 plus the 23-unit example) → storage update (rule picks a shelf) → put-away trip → pallet is on the shelf.

b) "what is the difference between the warehouse reorders what it sells and new stock it replenish with a pallet? … Are the replenish not two processes? One for shelf and one for docks."
Verdict: Yes. The text really does blur two things.
Reasoning: The two sentences describe one process. What you spotted is that "replenish" covers different events: (i) the reorder decision, which pallets arrive at the dock (Eq. 4.6); (ii) the shelf choice at the storage update; (iii) the put-away trip from dock to shelf. There are three events, and the text uses one word for all of them.
Action: Fix the vocabulary and add it to the Terminology table. Use "arrival" for pallets reaching a dock, "storage update" for the moment shelves are chosen, and "put-away" for the trip. Delete "replenish" as a verb in this section.

c) "Do we mention storage updates too early here? … we are describing the storage update here? which just comes soon after?"
Verdict: Yes.
Reasoning: "Each arrival is a storage update … the storage rule chooses a shelf … One agent then carries the pallet" describes 4.8.1 in advance, and 4.8.1 describes it again.
Action: In 4.5 keep only one forward pointer: "At each storage update (Section 4.8.1) every arrived pallet is given a shelf." Define the mechanics once, in 4.8.1.

d) "They are not in x_t, so in what english word does this mean."
Verdict: Yes.
Reasoning: "They are not in \(x_t\)" is notation standing in for a sentence.
Action: `A pallet on its way is not on a shelf yet, so it is not in \(x_t\) and no pick can take it. Its space is already claimed on the shelf it was given.`

e) "A shelf therefore never has to be checked again … More direct with what needs to check."
Verdict: Yes.
Reasoning: The subject "a shelf" is wrong. It is the put-away that would need a capacity check.
Action: `Because the space is claimed at the storage update, a pallet always fits when it arrives. The put-away needs no capacity check.` Add one sentence: \(x^{in}\) reserves space for incoming stock in the same way \(r_t\) reserves units for outgoing picks. That names the symmetry once.

f) "Does any of this first belong after the storage rule? Does the reader understand the text here?"
Verdict: Partly.
Reasoning: The arrival rule (4.6) does not depend on the storage rule and can stay here. The lost-pallet consequence ("a pallet that fits on no shelf is lost") depends on the rule and belongs in 4.8.1, where it already appears. The reader will not follow the current text because the order is wrong, not because the content is.
Action: Cut "How many are placed can differ, because a pallet that fits on no shelf is lost" from 4.5 and keep it in 4.8.1.

Extra issue for #3: \(\chi_t\) has no update equation, only the floor formula. Add \(\chi_{t+\Delta}(k)=\chi_t(k)-y_t(k)+\text{(units ordered in the period)}\), or one sentence saying so.

#4 [p24]
"Every run starts with the same stock is part of the method. The reader will not care at this point."
Verdict: Yes.
Reasoning: It is an experimental-design choice, and the model chapter does not need it.
Action: Move the sentence to the experimental setup or the Method. In 4.5 keep only "Stored stock never moves" (Limits).

#5 [p24, 4.6 Tasks]
"So should we meantion this is the layer of the MAPD? Where we model this part?"
Verdict: Yes.
Reasoning: The line "The warehouse is the part of the model that holds the orders and the stock and applies the fixed rules" is vague. The reader needs to know that orders, stock and storage form the layer above MAPD, and that MAPD starts with the task.
Action: Open 4.6 with: `Orders and stock are the warehouse layer. The tasks they create are the input of the MAPD layer, which decides how agents move.` Alternative: put this map once at the start of Chapter 4.

#6 [p25]
"product Does not need the rest of the text in carries."
Verdict: Yes.
Reasoning: The Terminology table already defines "product". The column "carries" repeats it.
Action: In Table 4.2, shorten to "the order's product". Keep the definition where the word is introduced.

#7 [p25, Fig. 4.3]
"Images text is skipping pages."
Verdict: Yes.
Reasoning: Figure 4.3 is a wrapped figure with the caption in a side column. The paragraph "A task is given by five things…" flows around it and across the page break, so the reading order breaks.
Action: Replace the wrapped figure with a normal float, `\begin{figure}[t] … \end{figure}`, or move it above the paragraph. Not verifiable: I only see the PDF, not the environment you used.

#8 [p26, Fig. 4.3 / "Promised stock"]
"Make sure image text does not cut into it here."
Verdict: Yes. This is the same cause as #7.
Action: Same fix. Check that no paragraph is wrapped beside a figure.

#9 [p26, Which shelf a pick takes from]
"The pickup rule below sets the shelf. This sentence does not make sense. Do we describe it in the right way? So it is always the closest and then the next closest we do not take the next closest with everything in one go?"
Verdict: Yes on the sentence. Partly on the rule.
Reasoning: Your reading of the rule is correct. Eq. 4.8 fills greedily: nearest shelf first, up to what it has free, then the next. It does not take the whole line from the next-closest shelf. The sentence "The pickup rule below sets the shelf" is wrong because the rule sets several shelves, not one.
Action: Rewrite the paragraph:
```latex
An order line may find its SKU on several shelves. The warehouse fills it
greedily: it takes as many free units as it can from the shelf nearest the
workstation, then the rest from the next nearest, and so on. Each shelf it
takes from gives one pick, because a pick has one pickup place.
```
Delete the later sentence "A pick can only take units from one shelf, because a task has one pickup place and the warehouse decides what to take and from where". Its content moves into the last sentence above.

#10 [p26, Fig. 4.4]
a) "The image should it not be in the same warehouse as the other examples or is it better to simplify it."
Verdict: Partly.
Reasoning: Fig. 4.1 says "the corner used in every example of this chapter". If 4.4 uses a different layout, that claim is false. Fig. 4.3 says "8-agent warehouse corner", so check it too. The examples do not all need the same layout, but the claim must be true.
Action: Either redraw 4.4 in the 4.1 corner or change the 4.1 caption to "the corner used in Figures 4.3–4.6". Simpler is better: a schematic with two shelves and a workstation is enough, since the point is the split 1 + 3.

b) "can i define the images style in one section earlier and use that in the rest of the chapters and remove it from every picture?"
Verdict: Yes, with a limit.
Reasoning: One legend, defined once, is standard for repeated figure styles. Each figure still needs its own caption and must be readable without the legend when it uses a new symbol.
Action: Add one "Figure conventions" paragraph (colours for agents, shelves, workstations, docks). Remove repeated legends. Keep a legend only for symbols specific to one figure. Check that it works in greyscale.

#11 [p26]
"The Pickup rule is mention again here as above"
Verdict: Yes.
Reasoning: The rule is described in prose, then in Fig. 4.4's example, then named "This is the pickup rule", then given in Eq. 4.8, and the numbers are redone on p27 ("w1 = min(4,1) = 1…"). That is four forms of one idea.
Action: Keep the one-paragraph rewrite from #9, Eq. 4.8, and Fig. 4.4 with its caption. Delete the "Figure 4.4 shows 4 tea…" paragraph and the "With the numbers of Figure 4.4" recomputation, or move the numbers into the caption. This is the "prose or the example, not both" standard.

#12 [p27, Stock condition]
"Should the stock condition not come before pick from a shelf, since it directly depends on it?"
Verdict: No on the order. Yes on the redundancy.
Reasoning: The condition (4.9) follows from Eq. 4.8, because \(w_i\le x_t-r_t\) by construction. The condition therefore comes after the rule, as the rule's guarantee. As a separate subsection it adds nothing, except that it gives a label to (4.9) for use in (4.19).
Action: Make it the last sentence of the pickup-rule paragraph: `By construction \(w_i\le x_t(k,v_i)-r_t(k,v_i)\), so every pick meets (4.9).` Keep (4.9) as the labelled constraint for Section 4.9.

#13 [p27, Running out]
"Picking uses stock and can run out is repeated from the replenish section."
Verdict: Yes.
Reasoning: 4.5 says "Stock can still run short … An order line then waits until a pallet of its SKU is on a shelf." 4.6 says it again.
Action: Keep the mechanism in 4.6, where the waiting order line is handled, and delete the 4.5 version. Also tidy "This is after the put-away is delivered … It counts as waiting for an agent from the step it is created". The second sentence is unclear. Say: `The wait for stock counts in the order's service time, because a pick keeps its order's release time.`

#14 [p27, 4.7 A task's life]
"What is the two things the model does with a task? it does not reference anything."
Verdict: Yes.
Reasoning: "The stages follow the two things the model does" has no referent until the next sentence.
Action: `The warehouse assigns waiting tasks to free agents, and the controller moves the agents of active tasks. Both steps follow the three stages below.`

#15 [p27]
"Three times mark the changes. Does not make sense this sentence. we already told the reader that it has 3 stages…"
Verdict: Yes.
Reasoning: The text says "three stages" and then "three times". The reader sees two things.
Action: Delete "Three times mark the changes." Start with `A task has three times: released, assigned, delivered.` and let those times define the stages directly. Rename \(t^{finish}\) to \(t^{deliver}\), because the text says "delivered".
Symbol clash: \(Q_t\) (waiting set) collides with the pallet size \(Q\), and \(B_t,C_t\) collide with shelves A, B, C used in examples. Rename the sets, for example \(\mathcal W_t,\mathcal A_t,\mathcal D_t\).

#16 [p28]
"Do we need that a agent move when a task is active? that is self explanatory. Why are we mention conflict resolution here. That should be removed. Should we not mention the blocked indicator when we do the method or implementation?"
Verdict: Mostly yes.
Reasoning: "While a task is active, its agent either moves or stands still" says nothing. Conflict resolution is a Method detail (5.7). The indicator \(\omega_j(t)\) is used by \(\hat\omega_t(v)\) in 4.8.1, so it is needed in Chapter 4, but not here.
Action: Delete the first sentence. Move the definition of \(\omega_j(t)\) to just before \(\hat\omega\) in 4.8.1, and say "chosen wait or a move that was blocked". Do not name conflict resolution here.

#17 [p28]
"The time is pickup t_j^pickup how will the reader understand this is it not just B_t? and the active period? So does it help anything to have the t_j^pickup? or should it be deleted?"
Verdict: Partly. Your doubt is right about this location, not about the symbol.
Reasoning: \(t^{pickup}\) is not the same as \(B_t\). It is the time inside the active period when the agent switches target from \(s_j\) to \(g_j\). It is used in Eq. 5.6 (current target) and 5.23 (potential) in the Method, so deleting it breaks Chapter 5. In Chapter 4 nothing uses it.
Action: Remove it from 4.7 and define it in Section 5, next to Eq. 5.6. If the reader of Chapter 4 should know about it, add: `Inside the active period an agent first goes to \(s_j\) and then to \(g_j\).`

#18 [p28]
"Feels like 3 section here that is not written together. This should just be on paragraph."
Verdict: Yes.
Reasoning: The text has a paragraph about "active when assigned", one about "moves or stands still" and one about "pickup time" and "free agent", with no thread.
Action: One paragraph:
```latex
A task becomes active when it is assigned, not when its agent reaches the
shelf, so the trip to the shelf counts as being served and delay from crowding
is not counted as waiting for an agent. Ma et al.\ instead count a task as
waiting until its agent reaches the shelf. Only a free agent, one with no
active task, can get a new task.
```

#19 [p28, 4.8 Who decides]
"See here we are mention the Delta step and so on and the storage update, but it is mentioned so much ealier and the reader will be question this."
Verdict: Yes.
Reasoning: \(\Delta\) is defined in 4.5, then repeated in 4.8 and 4.8.1. "The storage rule … acts once every \(\Delta\) steps" is the third mention. Table 4.3 also lists "two recent numbers" as inputs before they are defined on p29–30.
Action: In 4.8 write `Two decisions are made: where new stock goes (the storage rule, once per storage period) and how agents move (the controller, every step).` Keep Table 4.3, and have "Sees" say "inputs, defined in 4.8.1".

#20 [p29, 4.8.1]
Sub-questions in your note:

a) "Is the F_rank not our implementation/extension to it? Then do not use the thesis. Use this study or rather delete the sentence"
Verdict: Yes.
Reasoning: "The thesis compares three" is self-referential, and the three rules were already named in 4.8.
Action: Delete the sentence. If the sentence is needed, use "This study compares…". Introduce \(F_{rank}\) in the congestion-aware rule, which is where it differs from the other two, and say it is an extension to the standard formulation (your own contribution, so say so plainly).

b) "What is A rule has a job refering to? A storage rule would be much more precise."
Verdict: Yes.
Action: Replace the paragraph's first sentence with `Storage rules matter because the most ordered SKUs change over time.` The rest of the sentence ("In a real warehouse they shift, for example with the season…") is already in 4.3. Cut it.

c) "Categories gives a places to aim for? … assume the reader does not know what a category is"
Verdict: Yes.
Reasoning: Categories are explained in 4.3, but here the sentence has no content for a reader who skipped back.
Action: Delete it. Where categories matter (a shelf near one workstation), the sentence is in 4.3 already.

d) "Demand storage remove the the experiments test this…"
Verdict: Yes.
Reasoning: "The experiments test this" is a promise of results in a modelling chapter.
Action: Delete it. Keep "Used alone, it can send many agents down the same few aisles, the crowding example of the Introduction" if the example exists. The Introduction should stay non-technical, so check that this example is in plain language.

e) "The classic problem in congestion-aware is it not the demand we are refering to? Why is it now the classic?"
Verdict: Yes.
Reasoning: "This is the classic slotting idea " and "The classic problem has no traffic" name the same thing in two places. [ppl-ai-file-upload.s3.amazonaws](https://ppl-ai-file-upload.s3.amazonaws.com/web/direct-files/attachments/157420003/3b2bace3-b3d7-4089-9af1-cc9a6ab025a2/main.pdf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Checksum-Mode=ENABLED&X-Amz-Credential=ASIA2F3EMEYE2EOJDJFP%2F20261203%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261203T113419Z&X-Amz-Expires=600&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEJz%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJIMEYCIQD0uwWl3CGKDQ%2BBsPYC4d6cdcYxq%2FDdoIEkch0FurcmeAIhAM%2BxRczBv4apSGEGjKEdk7hVdJPJ%2FFVKjV07%2BOBik9vBKoAFCGQQARoMNjk5NzUzMzA5NzA1IgwqFRcjgM1syY5A8wwq3QQ60DQ5XPedaN9uUDXlt9ahF%2BOyryLWRSX0kgs%2F82%2FakwJP39MuHjbvZv3HixfUdXgnNPL5dZqmOpgbGFR03HUBydrE5A4w4B4qo%2BKKNIw0D%2Fhp%2BUYzpGMa9BDRwA4cNtl6TA2c%2B9h%2Bt%2F4hjCt8nEolrnK6naBmOBME%2BAwBcQSKdXqCgOrMLpeK58YLoNXD7bb7jWZ%2BLMggVaRYQirLoHjxbOdXUcmqnGba2W8WwltY0yJQsT%2FrLAVFFj8LxWw5PTxuBk8bY7DYT1T0IYfx0IkVFXAzxTpz%2BGhiuvYVjEdRy%2FXKtWwlCdi42PT501ALIJVXBShF3PVeEfabjr81hKSLrzQ6jagvE4fE39n7bjjN6DTJE6ZAGUfen8k6UXBtjbw%2Fipag5whIKqNjHG6Z6b3gjbt0B7%2BLL3HveyJSnLhV59Dz%2Fpuz%2BsvCQm85OgjF4YcfH0QQcNDO%2Bf9rvX203Q1WlJivaaLUDnXnIb5m62TVbV%2BKBPun5q7Aovlmu51i78ZIINkCRkbBRyKZ10RQ45dq3JAy6Y15envvHOgPRn1pqlgD%2FqMPzdKr834T3pN%2FhnodZqURty4YQCYm9YsAN1EuZGnMU%2F1CxmGoe2ZIFNNcd2Ux3KRss%2FAYzAV6pyg%2ByPYL%2FAC7dAIwNDR8rFuVWALs7a1cZBOxqzgMgRRZFQ%2BVruQlKVdCLLp6FRtttR9Be4FNavxv0lNmueeqE68GAxKxh8zIdgNy7VP5rNnJ%2B2PZPyFNXdSTVrT8%2FVWVGX8jayZ8Cqb1TEEaPg3ZVtWJWG0b0TPFqXzP654Cxl3nODCtosXYBjqXAR5dwgl1Ztg5DuQGox8xD1roe0Rqlm6jaad5PnJJpQkGcqPNdave1EPEbFyKOJzPl6tEwz5G4Pckr4FlXdthVGhwkUV81bW3%2BonqlcoQ4sZOim0nL%2BewvtKsfMkELT%2BwyLh5oagQhEPELPQbCEkilc1k%2Fi%2FYu8ALExiLIY7O9BpqLxcIbetiStu9T%2BC%2F8AM3jov3iSZSJlk%3D&X-Amz-SignedHeaders=host&x-id=GetObject&X-Amz-Signature=e89d4d4808b7f3bcb567ade93d10192a48e3b5ff7940cf6097ff1d1fbd3066fd)
Action: Keep "classic slotting" once, in the demand paragraph. In the congestion-aware paragraph say: `Classic slotting ignores traffic. This rule adds it.`

f) "Feel the demand text is not smooth to read feels ai with how random each sentence is."
Verdict: Yes.
Reasoning: Each sentence adds a separate fact (trip definition, citation, risk, experiment) without a link.
Action: Rewrite as one claim and its reason:
```latex
\textbf{Demand storage} puts the most ordered SKUs on the shelves with the
shortest trip, measured from the dock to the shelf and on to a workstation
\cite{...}. Used alone, it can send many agents down the same few aisles.
```

#21 [p29, "What a storage rule reads"]
"What a storage rules reads is a bad headline. Then we should start with represent what it gets and then start from fixed, then demand and lastly the congestion-aware. … just start with stating what is the first number without having any mention of the number. What is the name for each of the numbers?"
Verdict: Yes.
Reasoning: The heading hides the content. The text says "the first number below" and "two numbers" without names. The three rules are described in the order fixed/demand/congestion-aware but "reads" starts from the general case.
Action: Rename to "Inputs of a storage rule". Name the two signals in the first sentence: the order estimate \(\hat\rho_t(k)\) (how often each SKU is ordered) and the standing-still estimate \(\hat\omega_t(v)\) (how long picks from a shelf stood still). Then: `Fixed storage reads neither, demand reads \(\hat\rho_t\), congestion-aware reads both.` Also delete "No rule knows how the orders will be drawn…", or keep one sentence: "A rule only sees past orders."

#22 [p30, the two numbers]
"Does these numbers text description feel either AI or very hard to read or bad in any way?"
Verdict: Yes.
Reasoning: The \(\hat\rho\) paragraph runs a definition, a sum, a division, a justification and an example in one block. The \(\hat\omega\) paragraph piles up causes ("in a queue in an aisle, when two agents face each other, or in a queue at a workstation"), followed by three caveats.
Action: Give each number one definition sentence, one reason, and one example, in that order. Cut the "sum then divide by Δ" walk-through and let Eq. 4.13 carry it. For \(\hat\omega\) keep the caveat "rough sign of crowding at the shelf itself", which is honest, and cut the cause list.

#23 [p30]
"Does it not feel the right under from the storage rule to what is reads and then to the update? asking about the outline"
Verdict: No, the outline is wrong.
Reasoning: The order is rule → inputs → update → placement constraints → ranking → table. The table that gives the overview comes last, and the ranking comes after the update (see #25).
Action: Suggested outline for 4.8.1: (1) Table 4.4 summary and the three rules; (2) inputs: \(\hat\rho,\hat\omega\); (3) the placement function and its constraints; (4) the ranking function; (5) a worked example (Fig. 4.6 and 4.7).

#24 [p30, "The storage update"]
a) "how can we start in a more smooth way? that it gets five inputs feel very math AIish?"
Verdict: Yes.
Action: `At a storage update the rule decides where each arrived pallet goes. It knows what is on the shelves, what is on its way, which pallets arrived, and the two signals above.` Then give Eq. 4.14. Do not count the inputs.

b) "The last two numbers is not a sentence by itself. What numbers what does they do? Then write phi for that number again … The sentence should be merged"
Verdict: Yes.
Reasoning: "The last two are the two numbers" and "Write \(\varphi_t(k,v)\) for that number" are filler. "That number" is not clear.
Action: Merge: `It returns \(\varphi_t(k,v)\), the number of pallets of SKU \(k\) sent to shelf \(v\).` Then say one thing about \(\varphi_t\), not two.

c) "Why do we have the layout of the warehouse and categories newer changes here? Does it not belong somewhere else?"
Verdict: Yes.
Reasoning: It is a statement about what is not an input. It is a modelling assumption and belongs with the warehouse model (4.1) or Limits (4.10).
Action: Move it to 4.1 or Limits: "The layout and the categories are fixed for a run."

d) "Here F_place is a function. Again does feel odd to write like this"
Verdict: Yes.
Reasoning: "Here \(F_{place}\) is a function. It takes the five inputs and returns the placement" restates Eq. 4.14.
Action: Delete the sentence.

e) "Then the two condition must hold does again not feel connected to the rest of the text."
Verdict: Yes.
Reasoning: The conditions follow a formula with no link to why they are needed.
Action: `A placement is valid if it fits and uses only arrived pallets.` Then the two equations with short labels.

f) "Q is the pallet and phi is the counting function … how does it work with no shelf over capacity? … Then does this rule belong on the shelf or on the storage rule? What do we mean with only pallets that arrived?"
Verdict: Partly.
Reasoning: Three parts.

- Eq. 4.15 is a constraint on the output of \(F_{place}\), not something \(\varphi\) guarantees. It reads: stock + stock on its way + the new pallets must still fit. The rule must check, as it does in the example (Fig. 4.7, third pallet lost). So it belongs to the storage rule, which sees \(x_t\) and \(x^{in}_t\).
- "Only pallets that arrived" is badly worded. You are right that every pallet in \(y_t\) has arrived. The constraint means the rule may not place more pallets than arrived. It also says the rule may place fewer, which is why a pallet can be lost.
- Eq. 4.16 is wrong as written. \(\varphi_t\) counts pallets, while \(y_t(k)=Q\lfloor\chi_t/Q\rfloor\) counts units. So \(\sum_v\varphi_t(k,v)\le y_t(k)Q\) allows \(Q^2\) too many units. It should be \(Q\sum_v\varphi_t(k,v)\le y_t(k)\). This is a correction to my earlier reading too: I first read it as consistent with 4.15, but 4.15 multiplies by \(Q\), and 4.16 does not.

Action:
```latex
\begin{align}
x_t + x^{\mathrm{in}}_t + Q\varphi_t &\in \mathcal X, \tag{4.15}\\
Q\sum_{v\in V_{\mathrm{str}}}\varphi_t(k,v) &\le y_t(k)\quad\forall k, \tag{4.16}
\end{align}
```
with `The first says every shelf still fits. The second says no more pallets are placed than arrived.` Delete "The rule only adds pallets. It never takes one away, and a pallet already on its way keeps the shelf it was given." The last point is the "Stored stock never moves" limit.
Also, "the pallet is lost" is a modelling choice, so give its one-line reason (it avoids modelling a dock queue) and name the alternative (hold at the dock). It is already there, so shorten it.

#25 [p31]
"See here we then go back to rank the shelves, which feels like the whole section is writtne in weird order and the What each storage rule does table belongs in the start to give the reader a overview since this is a thesis."
Verdict: Yes.
Reasoning: The text returns to the rule after placement to explain ranking, then ends with a table of both. The table is the overview.
Action: Move Table 4.4 to the start of 4.8.1, directly after the three rule descriptions, and give both jobs (placing and ranking) in one sentence before it. Use the outline in #23.

#26 [p31, 4.8.2]
"Do we not miss the explanation of the assignment rule? Maybe not in this section but we have removed it completly"
Verdict: Yes.
Reasoning: Chapter 4 says "one fixed rule, the same for every controller" and never states it. The rule appears in Chapter 5 (p38: oldest waiting task first, to the nearest free agent, see also p75) and is called out of scope there. Because the task→agent link is part of the problem, the reader of Chapter 4 cannot define a run without it.
Action: Add to 4.8.2 (or 4.7): `The warehouse gives the oldest waiting task to the nearest free agent. This rule is the same for all three controllers, and Section 5.11 gives the details.` Then a one-line reason (it keeps the comparison to routing) and the alternative (joint assignment such as the Hungarian method, an option you rejected and name in Section 5).

#27 [p31, 4.8.2]
"Why is Agents with capital letter? … Does our 4.7 reference not be a bad one since we haven't explained the assignment rule. … we explain what it does not do and not what is does do … Then the Section-based images feel a bit off…"
Verdict: Partly.

a) Capital "Agents": it is the title of 4.2, "Agents and collisions", cited by name. Style choice: cite sections by number, `Section~\ref{...}`, everywhere. Your suspicion about a weak reference is right. The same text uses names without numbers in several places (4.5, 4.8.1, 4.8.2).
b) The 4.7 reference ("the waiting tasks \(Q_t\) of Section 4.7, A task's life") is fine once #26 is fixed.
c) Introduction by negation is right: "Which agent takes which task is not its decision" comes before "what it does". Reverse it: `A controller chooses one legal action for every agent at every step (the joint action \(u_t\), Section 4.2).`
d) Section-based pictures: Fig. 4.8 is the only controller figure. That is acceptable if it shows the one case that is hard to explain in words (zones). Add a caption line, or no figure at all. Do not draw one for each controller.

Also resolve "zone" versus "section": the controller is "section-based" but the units are "zones" (Terminology, Fig. 4.8). One term per concept. Rename the controller "zone-based" or rename zones to "sections" everywhere, and also in the Method and the results chapters.

#28 [p32, 4.9]
"What problem ask for? What are we refering to?"
Verdict: Yes.
Reasoning: "The problem asks for the storage rule and the controller that give the shortest order service time" uses "the problem" before the chapter has stated it.
Action: `This chapter's question is which storage rule and which controller together give the shortest order service time.` Then say how it is measured.

#29 [p32, Service time]
"Connection to the service time. The result is the mean order service time. But why and there is no introduction to it."
Verdict: Yes.
Reasoning: "The result is the mean order service time" follows no earlier mention of orders as the unit being judged. The reason is in the sentence after ("because the customer waits through all of them"). It should come first.
Action: `We measure what the customer sees: the time from an order's release until it leaves at a dock. It includes waits for stock, for an agent, for the last line and for the shipment.` Then Eqs. 4.17–4.18.

#30 [p32, problem statement]
"Then the formally the problem to find again feel off or odd that it does not feel connected to the rest of the text."
Verdict: Partly.
Reasoning: Eq. 4.19 is an argmin over three rules times three controllers, nine pairs. That is a comparison, not a search, so "find \((F^\star,\pi^\star)\)" overstates it. Also the text says the choice meets "the three conditions above, (4.5), (4.2), (4.3) and (4.9)". That lists four. The placement conditions (4.15, 4.16) and the 4.1 well-formedness are not listed.
Action: Either state it as a comparison (`We compare all nine pairs by \(\mathbb E[\bar\zeta_T(F,\pi)]\)`) or keep the argmin and list all constraints: (4.2), (4.3), (4.5), (4.9), (4.15), (4.16). Name the constraint types in words (collision, capacity, stock, placement).

#31 [p32]
"Did we not already dine to C^order in the task section? for the service time?"
Verdict: Partly.
Reasoning: The task section defines \(\zeta_j\) for a task (Eq. 4.12). Section 4.9 defines \(\zeta^{order}_z\) for an order (4.17). They are different quantities: the first measures a task from release to delivery, the second measures an order from release to its shipment leaving. I could not find a "\(C^{order}\)" in the file, so I assume you mean \(\zeta^{order}\). The Terminology table defines service time as "from when an order is placed until it leaves", which fits only the order version.
Action: Keep both, but say so: `For a task we write \(\zeta_j\); for an order, \(\zeta^{order}_z\).` Add "task service time" and "order service time" to the Terminology table. Use "order service time" in all result tables.

## Other issues I found while reading

- A stray fragment "are drawn at random." appears on p22 after Eq. "z = {…}". It looks like a lost sentence. Check the source ("where \(k_i\)…, \(q_i\)…, are drawn at random" or similar).
- Load is "the average number of new orders per step" (p22) but "the rate at which order lines arrive" in the Terminology table. Pick one.
- Terminology says an order is "a set of SKUs". The text uses a multiset with quantities.
- "Robot" (Terminology: "routes the robots") and "agent" are both used. One term.

## Hand-off checklist for the other agent

- Reorder 4.5: reorder rule → arrival → storage update → put-away; cut the lost-pallet and "same initial stock" sentences from 4.5.
- Fix Eq. 4.16 to \(Q\sum_v\varphi_t(k,v)\le y_t(k)\).
- Define "arrival", "storage update" and "put-away" once and add them to the Terminology table.
- Rewrite the pickup-rule paragraph (#9). Drop the repeated prose and the recomputation of the example (#11). Make the stock condition a consequence of 4.8 (#12).
- Remove the repeated "run out" text from 4.5 (#13).
- Rewrite 4.7: delete "Three times mark the changes"; rename \(t^{finish}\); rename \(Q_t,B_t,C_t\).
- Move \(t^{pickup}\) to Chapter 5, and \(\omega_j(t)\) to 4.8.1.
- Reorder 4.8.1: table → inputs → placement → ranking. Rename "What a storage rule reads" to "Inputs of a storage rule".
- Remove "The thesis compares", "The experiments test this", "A rule has a job", the categories sentence, and "Here \(F_{place}\) is a function".
- Add the assignment rule to 4.8.2 (#26).
- Unify "zone/section", "robot/agent", "load", "order = multiset".
- Rewrite the first sentences of 4.9 and Eq. 4.19; add task versus order service time.
- Replace the wrapped Figure 4.3 with a float. Check the Fig. 4.1 "every example" claim. Add one figure-conventions paragraph.
- Fix the stray "are drawn at random" on p22.

## Priority order

1. Eq. 4.16 unit error and the 4.19 constraint list (correctness).
2. Missing assignment rule (#26).
3. Reorder 4.5 and 4.8.1 (#3, #23, #25).
4. Remove repeated content: pickup rule, running out, \(\Delta\), categories (#11, #13, #19, #20).
5. Terminology: storage update, zone/section, \(Q\)/\(Q_t\), load.
6. Rewrite the number paragraphs and the storage update (#21, #22, #24).
7. Figures: wrapped float, "every example", legend.
8. Style and wording (#1, #2, #15).

One question would change my next answer: is the fixed-assignment rule you rejected (the Hungarian-style joint assignment in Section 5) described in the thesis? If it is, I can name it in the #26 sentence without adding new text.