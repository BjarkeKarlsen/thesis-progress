Most of your 41 comments are right. The ones that matter most point to missing reasons and missing definitions, not to wording. Three of your doubts are wrong or only half right: #2, #9 and #29. I read the text each comment points at (PDF pp. 22–31, chapter 4, sections 4.3–4.7), so every verdict below rests on the text, not on memory of an earlier version.

**Scope and checks**
- This is the only build I have, so there is no old → new direction to report.
- Page numbers are PDF pages. The printed page number is the PDF page minus 11.
- I matched each comment to its text by its position on the page. The matches for #27 and #28 are less certain, and I flag them in those entries.
- I did not run an outside literature search in this pass. Anything from my own knowledge is marked "verify".
- Your LaTeX source may be ahead of this PDF. I can't check that.

## Review of the 41 comments

### Section 4.3 Items and orders (p. 22–23)

#1 [p. 22, 4.3 Items and orders]
"The reader has to get the k is the SKU and q is the quantity here"
Verdict: yes. The formal sentence uses k and q without saying what they are.
Reasoning: The prose says "K is the set of them", but the line z = {(k₁,q₁),…,(kₙ,qₙ)} gives no role to k or q. The reader should not have to infer them.
Action: Replace the sentence with: "Formally, an order z ∈ Z is a finite multiset of order lines z = {(k₁,q₁),…,(kₙ,qₙ)}, where kᵢ ∈ K is the SKU and qᵢ ∈ ℕ the number of units of that order line."

#2 [p. 22, 4.3]
"Here should we not say k is a SKU which is a set of K?"
Verdict: partly. Your doubt is right, but your wording is wrong.
Reasoning: K is the set of SKUs. A single k is an element of K, not a set.
Action: Write "k ∈ K is a SKU". This is the same fix as #1.

#3 [p. 23, 4.3]
"Here we are mention category, but the reader would ask what and why do we do this category. Reason if we let any work-station complete any work then it does not matter where they items are places. So, therefore we need to split it out over different workstation. Missing argument and reason"
Verdict: yes. This is a missing reason, and it breaks "define before use".
Reasoning: The text says "Every SKU belongs to one category, served by a group of workstations", with no purpose. The reason only appears on p. 28, in 4.7.1. Your argument is sound but slightly overstated. Without categories, every shelf is about equally far from all workstations on average, so slotting has little to gain. It does not become zero, because dock distance and congestion still matter.
Action: Add after the category sentence: "Categories make location matter. If every workstation could receive every SKU, a shelf near one workstation would be far from the others, and where stock is stored would change little." Then shorten the p. 28 version to a back-reference. Also state whether the category decides the workstation group or the order picks one first. "An order picks one workstation at random and asks only for SKUs of its category" reads as if the order comes first.

### Section 4.4 Stock on the shelves (p. 23–24)

#4 [p. 23, 4.4]
"must move to pick up the stock."
Verdict: yes. The sentence "where the stock sits decides where the agents must move to" is incomplete.
Reasoning: It is unclear what the agents move to do.
Action: Write "An agent must move to a shelf to pick up stock, so where stock sits decides how far agents travel."

#5 [p. 23, 4.4]
"Is room the right term? or better terms for it?"
Verdict: yes. "Room" is the wrong register for a formal model.
Reasoning: The model already uses cap(v), which says "capacity". "Room" also reads like everyday speech ("has room").
Action: Use "capacity" for cap(v) and "size" for b_k ("the size of one unit of SKU k"). Replace every "room" in 4.4, 4.7 and Figure 4.7. Add both terms to the Terminology table.

#6 [p. 23, 4.4, the long comment at the top of the page]
"Why are we not saying that is should replace 50 stock per period and default to something simplier will the proffesor ask?"
(a) Verdict: partly. A fixed 50 per period is simpler, but it would break the experiment.
Reasoning: Demand changes over time. A fixed amount would overflow the shelves for SKUs that sell less, and would run short for SKUs that sell more. The current rule (replace what was ordered, in batches of Q) keeps stock level and ties arrivals to demand. It does not depend on the controller or the storage rule.
Action: Add one sentence: "A fixed amount per period would not follow demand and would overflow or starve shelves." Name the alternative.

"Here we model another problem which we use the sweep to solve, but this could have been handled easier. Since we are saying Q size is the pallet size. But it always the same number?"
(b) Verdict: partly.
Reasoning: Q is constant, since every pallet holds Q units. What changes between SKUs is the size per unit b_k, so a pallet takes Q·b_k capacity. The text never says that. I read "the sweep" as the sweep over the storage period ∆ (p. 91, Section 5). I can't confirm that from this chapter.
Action: Add: "Q is a number of units, the same for all SKUs. A pallet takes Q·b_k capacity."

"Is there anything here that will confuse the reader with all the terms in one section?"
(c) Verdict: yes.
Reasoning: Section 4.4 introduces about a dozen new terms: storage state, capacity, X, pallet, Q, ∆, storage update, storage period, put-away, x^in, χ, y and arrivals.
Action: Split it into 4.4 "Stock on the shelves" (x, capacity, X, Table 4.1) and 4.5 "Replenishment" (pallet, Q, ∆, put-away, x^in, χ, y). Renumber the later sections.

#7 [p. 24, 4.4]
"Good so we are modeling more like a real system, but here it could have been first counted when it arrived but this is easier for the storage system."
Verdict: partly. The choice is sound, but the text justifies it only thinly and names no alternative.
Reasoning: Counting a pallet's capacity from the moment it is assigned is a real design choice. The text's reason, "keeps the room constraint simple", is present but weak. "More like a real system" is an overclaim. Reserving a location before the pallet arrives is common practice, but verify.
Action: Add: "The alternative is to count a pallet only on arrival. Then a shelf could be over-assigned and would need a later check." Drop the "real system" framing.

#8 [p. 24, 4.4]
"Note we write there comes random in at pallet, but then warehouse reorder what it sells. Why do we reorder it? What is the reason for it?"
Verdict: yes. The reason is missing.
Reasoning: I can't find "random pallets" on pp. 23–24. If it is stated elsewhere (for example in Chapter 1 or 3), it contradicts the reorder rule. The reorder rule is also what makes the storage rule matter at all. The storage rule only acts when pallets arrive, apart from shelf ranking, so without replenishment it would have almost nothing to decide. Without replenishment the shelves also run empty.
Action: Add: "Stock is replaced in proportion to what is ordered, so shelves stay stocked over a long run and the storage rule has new stock to place." Remove any wording that calls arrivals random.

#9 [p. 24, 4.4]
"Then the same stock arrives under every storage rule? Does it not depend if it complete more task then it reorder more? Is there not a general problem model here?"
Verdict: partly. Your doubt about task completion is wrong. Your instinct about the model is right.
Reasoning: χ_t counts units ordered, not units picked or completed. Orders do not depend on stock (p. 22), so with the same seed the arrivals y_t are identical across rules. There is a real weakness, though. Lost pallets (p. 30) are decided by shelf fullness, so the stock actually placed can differ between rules even when y_t is the same.
Action: Change the sentence to "The same pallets arrive under every storage rule. How many are placed can differ." Add a short "exogenous vs endogenous" line: orders and arrivals are exogenous; tasks and stock are endogenous.

#10 [p. 24, 4.4]
"So what is units counted for SKU k? Is it the used units or is it the new excepted base on what? The reader will be confused if we are not precise"
Verdict: yes.
Reasoning: χ_t(k) is the units ordered since the last pallet, plus the carry-over. It is not picked units and not a forecast. The text says this, but late. Equation (4.6) gives y_t but not how χ is updated.
Action: Rename χ to "ordered-unit counter". Add the update: χ_t(k) = χ_{t−∆}(k) − y_t(k) + Σ q over order lines of k received in the last period. Move the definition before the example.

#11 [p. 24, 4.4]
"Good with the start with the same, but does this part belong in the implementation? since the modelling is just the how it is?"
Verdict: partly.
Reasoning: The initial state is part of the model. The way it is generated (for example a random fill to a given percentage) is experiment setup.
Action: Keep one sentence: "Every run starts from the same x₀ ∈ X, whatever the storage rule." Move how x₀ is built to the experiment chapter.

### Section 4.5 Tasks (p. 24–27)

#12 [p. 24, 4.5]
"Why do we use the word goods here? we should use the same terms."
Verdict: yes.
Reasoning: The text mixes goods, items, units and stock for the same thing. "Goods-to-person" is a proper name and can stay when citing Krnjaic et al.
Action: Use "unit(s)" everywhere, "order" for the whole order, and "SKU" for the product kind. Replace "goods" and "item", except inside "goods-to-person".

#13 [p. 24, 4.5]
"An order is real-eased... does not work as a standalone sentence. We say every order line go to the same workstation, but why is that? The idea that they would be packed or created to be a product, but since it is a simulation then we abstract the product away. Does this make sense?"
(a) Verdict: yes. "An order is released when it comes in" tells the reader nothing.
Reasoning: "Released" is defined for tasks (t^released), but here it is used for orders.
Action: Write: "When an order comes in, the warehouse creates one pick for each order line, or several if a shelf is short."

(b) Verdict: yes. Your reasoning makes sense.
Reasoning: The workstation stands for the packing station, and packing itself is abstracted away. The single workstation also follows from 4.3, since an order picks one workstation. The reader will ask about the alternative of splitting an order across workstations and consolidating it.
Action: Add: "A workstation stands for packing. Packing is not modelled, so an order is complete when all its units have reached its one workstation."

#14 [p. 24, 4.5, Table 4.2]
"Here we need to define more clearly why we use a pallet, order line and product (the whole order). So they are not just why it can carry different amount at each task. As it is a pit self explanatory what the 3 types. Also the carries in the table should be more simple as a units of one order line and remove from one shelf."
Verdict: yes.
Reasoning: "Pallet" matters in 4.4 for placement. As a payload in the task table it is just Q units of one SKU. The table row "units of one order line, from one shelf" carries the single-shelf idea, but "one order line, from one shelf" is the simpler wording you want. "Product (the whole order)" is the same concept as "order". "An agent can carry any amount" is a strong assumption that the reader will question.
Action: Rewrite the "carries" column: "Q units of one SKU", "units of one order line from one shelf", "all units of one order". Give one sentence per task kind about the flow it serves (in, to workstation, out). Name the capacity-free carry as an assumption and the capacity-limited agent as the alternative.

#15 [p. 25, 4.5, the long comment on the page]
"This make sense but can be hard for a reader to understand that we are referring to g_j and s_j."
(a) Verdict: yes.
Reasoning: Table 4.2 gives the words "picks up at" and "delivers to", and the text says "Table 4.2 gives s_j and g_j", but the symbols are not in the table.
Action: Add s_j and g_j to the column headers.

"Promised stock the image text push the text of promised stock so it look misform"
(b) Verdict: yes (layout). I can't see the render, so I can't say how the float is set.
Action: Put Figure 4.3 at the top of the page as [t], or make it narrower, or put the example in the caption.

"Promised stock is it not the same as x^in(k,v)? What makes it different?"
(c) Verdict: no. They are different, but the reader will ask.
Reasoning: x^in is stock on its way to a shelf and not on it yet. r is stock already on a shelf and promised to a pick that has not picked it up yet. One concerns inbound units, the other outbound. Reserved units still take capacity. In-transit units are not in x, so x − r excludes them.
Action: Add one line: "x^in is stock on its way to a shelf; r is stock on a shelf that is already promised to a pick."

"Promise stock is for the agent, to understand, that this cannot be taken. But is it not the store system that controls what to task and where to take the stock? So here in the Which shelf a pick takes from is it then agent that decide or the system? … Then another property that is important is the agent only able to take a pick from 1 shelf even if is missing part of the order line?"
(d) Verdict: partly. Your instinct is right, but the reservation is not "for the agent".
Reasoning: Reservation is bookkeeping by the warehouse, so that two picks cannot claim the same last unit. The agent never chooses a shelf. A pick is created with one fixed s_j, and the agent only gets assigned a task. The text never says who chooses the shelf. Section 4.7.1 implies that the storage rule ranks shelves (p. 28 and p. 31), and the pickup rule applies that ranking. An agent can serve only one shelf because a pick has one s_j, and a missing part becomes another pick.
Action: Add: "The warehouse, not the agent, chooses the shelf. Agents never choose what to pick." Add: "A pick has one shelf. A shortage on that shelf becomes a second pick from the next shelf."

#16 [p. 26, 4.5, the long comment on the page]
"Because that is a limitation and where the system probably will loose a lot on the congestion-aware storage over the fixed. Would the reader not ask not to let 1 agent go to both picks in one round to improve performance by a lot? this is just a design choose."
(a) Verdict: yes. The reader will ask.
Reasoning: Splitting an order line into two picks is a limitation of one-trip MAPD tasks. How often a split happens depends on the storage rule, because stock spread over more shelves means more splits. Your guess that congestion-aware loses "a lot" is untested, so keep it out of the thesis text.
Action: State it as a limitation: "One agent could serve both picks in a multi-stop trip, but MAPD tasks have one pickup and one delivery." Add one line to the discussion about multi-stop tasks.

"The pickup rule here the v(1) v(2)... does not help the reader is it not better to have v(1)...v(n)? Do we mention to often that SKU is k or does it help the reader? and what are we trying to say with list the shelves that hold free units of k as v(1)? what is the v here? vertex for the V of V_workstation, W_shelf, W_dock?"
(b) Verdict: partly. v₁,…,vₙ is better, but v is also the shelf vertex.
Reasoning: Bracketed subscripts v(i) look like order statistics, which the reader does not expect. "SKU k" appears in several sentences, and once per equation is enough. I can't check the chapter 3 notation, so I can't confirm what V_str is exactly.
Action: Write "Let v₁,…,vₙ be the shelves in V_str that hold free units of k, sorted by shortest-path distance d_G(vᵢ,g) to the workstation g, nearest first."

"The equation is the quantitive minus the sum of q^(l)? what is q^(l)? and l has to be smaller than i? The rest is the stock minus the promised stock. The available stock. Then where is the q^(1) from? And what does the min help? we need to help out the reader here to understand it. We never explain the rules with word"
(c) Verdict: yes.
Reasoning: q^(i) is the units taken from the i-th shelf. The sum over l < i is what earlier shelves already cover. So q − Σ is what is still missing. The min with x − r is what the shelf can give. For i = 1 the sum is empty, so q^(1) = min(q, free). The symbol q is also used for the order-line quantity and for q_j in the task, so it is overloaded.
Action: Add a sentence before the formula: "Each shelf gives what the order line still needs, but no more than it has free." Then write: need_i = q − Σ_{l<i} u_l, free_i = x_t(k,vᵢ) − r_t(k,vᵢ), u_i = min(need_i, free_i). Rename q^(i) to u_i.

#17 [p. 26, 4.5]
"What do we mean for the reader with it maybe be in another order for the storage rule will the reader ask here?"
Verdict: yes. This is a forward reference with no content.
Reasoning: "A storage rule may list the shelves in another order" does not say how or why.
Action: Define the rule for an abstract ranking: "The list is sorted by a ranking set by the storage rule. Plain storage ranks by distance. Congestion-aware storage ranks by distance plus standing-still time (4.7.1)." Say that (4.8) holds for any ranking.

#18 [p. 26, 4.5]
"Is the stock condition not in the equation above in the where it takes a pick from? So here maybe we should move it around the two sections."
Verdict: yes. Condition (4.9) follows from (4.8).
Reasoning: In (4.8) each shelf gives at most x − r, so every pick it creates satisfies x − r ≥ q_j. As written, (4.9) is a consequence, not a separate condition.
Action: Move (4.9) to directly after (4.8) as "so every pick meets…". Keep it only if you refer to it later.

#19 [p. 26, 4.5]
"No picks which is the storage system than creates them?"
Verdict: no. It is not the storage system.
Reasoning: The sentence "No pick is created for stock that is not on the shelf…" has no subject. In the text the warehouse creates all tasks. Picks are created when an order comes in. Put-aways are created at a storage update. Shipments are created when the last pick is delivered. The storage rule only chooses shelves.
Action: Add "The warehouse creates the tasks" to 4.5, and add a row or note in Table 4.3 saying who creates tasks. Rewrite: "The warehouse creates a pick only for units that are on a shelf and not promised."

#20 [p. 26, 4.5]
"The reservation with the put-away what are we trying to tell the reader? Does it belong here and not at a put-away?"
Verdict: yes.
Reasoning: The paragraph "A put-away has no stock condition… the storage update set that room aside" repeats what 4.4 already says about in-transit pallets. It is not needed to understand picks.
Action: Cut it. If you want one remark, put it in the put-away paragraph in 4.4. Move "Units on their way to a shelf are not free" to the x^in line in #15(c).

#21 [p. 26–27, 4.5, Running out]
"An order line whose units are still on their way waits? How does the storage system know about this? Does it wait with giving out the task?"
Verdict: yes. The mechanism is missing.
Reasoning: The warehouse, not the storage system, holds the order line. No pick is created until free units exist on a shelf (x − r > 0), which happens after the put-away is delivered. So the task does not exist while it waits. The text also gives no rule for which waiting order line gets new stock first.
Action: Write: "The warehouse keeps the order line and re-applies the pickup rule each step. A pick is created only when free units exist." Add a first-in, first-out rule by order release time.

### Section 4.6 A task's life (p. 27–28)

#22 [p. 27, 4.5 to 4.6, "Running out"]
"Feel like we just slip in the backlog now? Does it mean anything for the system or is it just used as a messaure of performance and does it need a symbol? Is it used anywhere else?"
Verdict: yes. N_t is used before it is defined.
Reasoning: N_t appears here but is defined later, as |Q_t| + |B_t| + |Z^wait_t|. It is a performance measure for the stability check, and the log records it each step (Chapter 6). The symbol appears only a few times, so a symbol is borderline.
Action: Remove "so the backlog N_t never counts it twice" here. Define N_t where it is used as a measure, and refer to that place if you need it here.

#23 [p. 27, 4.6]
"Does the image not feel like it doubles the waiting active, completed amd the service time Should we not scale the information down to what is acctually needed?"
Verdict: yes.
Reasoning: Figure 4.5, the stage sets (4.10), the prose and the "5, 9 and 14" sentence all say the same thing. Q_t, B_t and C_t are used later (4.7.2), so the sets stay.
Action: Keep the figure and the sets. Cut the prose sentences that restate them, and cut the "for the tea task τ₁ these are 5, 9 and 14" sentence. The caption can carry it.

#24 [p. 27, 4.6]
"Probably should reference the task section for the s_j and the g_j and say they can look at the image"
Verdict: yes.
Reasoning: The pickup time t^pickup_j is defined with "where the task picks up", but s_j and g_j are defined in (4.7).
Action: Write "(s_j and g_j from (4.7); see Figure 4.5)". The symbol t^pickup appears only once in the extracted text and is not in an equation, so drop it unless it is used elsewhere (verify). The logs record pickup times (Chapter 6).

#25 [p. 27–28, 4.6]
"Here we have a free agent moves away when not having a task, but does it not feel like this is implementation or part of agents and not task?"
Verdict: yes.
Reasoning: It is an environment rule that applies to all controllers, like conflict resolution. It is not part of a task's life. "Free endpoint" is not defined in this section.
Action: Move it to 4.2 "Agents and collisions" next to conflict resolution, and state that it is the same for every controller.

#26 [p. 28, 4.6]
"Why is it no just t_j that is the service time? would it not make it easier with the rest being a group of it"
Verdict: partly.
Reasoning: t_j would clash with the three time stamps and mixes an instant with a duration. The real cost is the heavy superscripts t^released_j, t^assigned_j and t^finish_j. ζ_j is used as a metric.
Action: Keep ζ_j and shorten the time stamps to t^rel_j, t^asg_j and t^fin_j. Do not use r, which is promised stock.

### Section 4.7 Who decides (p. 28–31)

#27 [p. 28, 4.7, Table 4.3]
"should we remove every here?"
Verdict: no (keep it), with low certainty. Its position is the "acts" column of Table 4.3.
Reasoning: "every ∆ steps" needs "every". "every step" can be "each step". Dropping the word makes the column unclear.
Action: Keep "every ∆ steps" and write "each step" for the controller. If you meant another sentence, tell me which.

#28 [p. 28, 4.7, Table 4.3]
"I feel like there should be a line inbetween it. Cannot see what belong to who decides. Should it not be capital letters to start with"
Verdict: yes.
Reasoning: The "decides" cell for the storage rule runs together two decisions (a shelf for each pallet, and under congestion-aware storage the order of shelves). The reader cannot tell what belongs to whom.
Action: Use \midrule between rows, capitalise each cell, and split the storage rule's "decides" cell into two lines. Add a "creates" row for tasks (see #19).

#29 [p. 28, 4.7.1]
"Does this feel smooth to read? Is it not too strong statement with the fixed would be as good the point is fine but we do have evidence from the apative storage that it perform bettter from articles. So too strong of a statement."
Verdict: partly. The sentence is too strong, but not for your reason.
Reasoning: The sentence says that with unchanging demand, fixed storage set well at the start "would be as good as any rule that reacts". The adaptive-storage evidence concerns changing demand, so it does not contradict this conditional. The claim is too strong because a reactive rule can still win under stable demand, for example by avoiding congestion or by placing pallets when a home shelf is full. For the literature on dedicated vs dynamic storage, verify before citing.
Action: Rewrite: "If the most ordered SKUs never changed, a fixed assignment set well at the start would lose little against a rule that reacts." Also read the surrounding paragraph aloud, because the long sentences stack conditions.

#30 [p. 29, 4.7.1, bullet on Fcng]
"the same as what? the demand..."
Verdict: yes.
Reasoning: "does the same" is unclear. It means "puts the most ordered SKUs on shelves with the shortest trip".
Action: Write: "Congestion-aware storage F_cng places stock like demand storage, but avoids shelves where agents often stand still."

#31 [p. 29, 4.7.1, bullet on Fcng]
"Should this not be more about congestion and describe demand more under demand?"
Verdict: yes.
Reasoning: The congestion bullet carries a sentence about demand storage ("sends the most ordered SKUs down the same few aisles"). It is also a claim without evidence. Put it with demand storage and mark it as the motivation or hypothesis, not a result.
Action: Move it to the demand bullet, and keep the congestion bullet about congestion and ranking.

#32 [p. 29, Figure 4.6]
"Why does the congestion-aware not having any pick on the picture when the rest does?"
Verdict: yes (figure issue). I can't check the figure.
Reasoning: The text says picks stood still at A, which is the reason B is chosen. The congestion-aware panel should show those picks, or the reader cannot see the reason.
Action: Draw the picks at A in all three panels, with those at A marked "standing still".

#33 [p. 29, 4.7.1, "What the rule reads"]
"Is this a good symbol for order lines, do we not already have one? why v_s why s?"
Verdict: yes.
Reasoning: ν is Greek nu, which looks like v, the shelf. "lines" as a label is odd. The subscript s is a summation index over steps.
Action: Rename to n^line_s(k), or use λ. Say that s runs over steps.

#34 [p. 29, 4.7.1]
"So comes in at step s? is that the last \delta? or what are we refering to? Hard for the reader to know. order esitmate why is it this and not just at last? delta? since we only get order in at one time? So is it because we keep on ordering thoughtout a period?"
Verdict: partly.
Reasoning: s is a dummy index, not a fixed step. It runs from t − ∆ to t − 1. Orders do arrive at many steps within a period. The estimate ρ̂_t(k) is the average number of order lines per step over the last period. The last single step is too noisy, since most steps have no order for a given SKU.
Action: Write: "ρ̂_t(k) is the number of order lines of SKU k received per step, averaged over the last ∆ steps." Keep the 30-in-100 example.

#35 [p. 29, 4.7.1, the last comment on the page]
"So if s is t so s is the time from right now minus the last period? Then just the \delta just a period Then it is the sum of the all order lines in the time where k is the SKU? So the first time is for demand storage and the second is only for congestion, this the reader will not know so we should be more clear about this. An agnet move to pick up and looses time whenever congestion happens. Do we not overexplain a concept we have defined long ago? the V is the vertex and the v is the shelf? is it not confusing with the v for shelf?"
(a) Verdict: partly. s is not t.
Reasoning: s runs over the last ∆ steps. t is the current step. ∆ is the period length. The sum counts the order lines of SKU k in that window. Your reading of the sum is right.
Action: Add "s runs over the steps of the last period".

(b) Verdict: yes.
Reasoning: The text says which rule reads which number only on the next page (p. 30). The reader should know before the definitions.
Action: Open "What a storage rule reads" with "Demand storage reads the first number. Congestion-aware storage reads both."

(c) Verdict: yes.
Reasoning: The sentence about an agent losing time restates an idea from 4.2 and the pickup text.
Action: Shorten it to one sentence. The ν/v clash is handled in #33.

#36 [p. 29–30, 4.7.1, ω̂]
"When too much congestion orrcures/happen then pick lose time. and is it only toward the shelf? So we do not know the state afterwards it picks it, which also can be a modelling issue. Else we should have formulated as just a estimation of x amount of vertex neightbours at every timestep over a period. This should maybe go in the discussion of how to else model it better."
(a) Verdict: yes. The measure is under-specified.
Reasoning: "Stood still at shelf v" can mean the leg before the pickup or the whole trip. The leg from shelf to workstation depends on the workstation, not the shelf. Standing still at a workstation queue is attributed to the shelf too. "Recently" has no window. The text admits "only a rough sign".
Action: Define: "ω̂_t(v) is the mean number of steps agents stood still on the way to shelf v, over the picks to v finished in the last ∆ steps." State the leg and the window.

(b) Verdict: yes. This is a design choice and a limitation.
Reasoning: An occupancy measure (agents on neighbouring vertices per step) would avoid the attribution problem. It is a fair alternative.
Action: Put the alternative in the discussion chapter. Do not make it a new model here.

#37 [p. 30, 4.7.1]
"The demand storage read only the first number is a bit late it comes maybe this should be the opening and then extend what the congestion aware also have"
Verdict: yes. This is the same fix as #35(b).
Action: Open with the sentence about which rule reads what, then define each number.

#38 [p. 30, 4.7.1, The storage update, eq. 4.13]
"storage update the rule gets there parameter and why and what doe it give out a state which is why? I do not get the arrow does it mean counting function? and since phi of (k,v)) is for one and the K times V_str is because of the whole system? Or how do we prensent it in a decent way for the reader?"
Verdict: yes.
Reasoning: φ_t is itself a function: φ_t(k,v) is the number of pallets of SKU k sent to shelf v. K × V_str is its domain, one value for each pair, so the whole system. It is a count of pallets, not units, so the units are Qφ. The arrow maps the input tuple to that function. Equation (4.13) also covers only placement. The ranking part of F (p. 31, "F means both parts") is not in the signature. The layout and the category map are fixed inputs that are not listed.
Action: Write "φ_t = F_place(x_t, x^in_t, y_t, ρ̂_t, ω̂_t)", say φ_t(k,v) is the number of pallets of k sent to v, and say the layout and categories are fixed. Define F as a pair (F_place, F_rank).

#39 [p. 30, 4.7.1]
"So what is the rule concretely for? so we cannot place more stock than there is room for, but does this not already be a contrain on the shelf? So why does the rule also need it? I want us to be very critical of these small but important decision and why it is there. So these are if statement in code? I need more a general guide to understand this and if there is anything missing or over complicated."
Verdict: partly.
Reasoning: The capacity limit is not enforced by the shelf. A shelf does nothing. (4.14) says what a valid output of F is, so the rule must produce a placement that fits. The code can enforce it with an assert or a clipping step.
- The "third condition" (only add pallets) follows from φ ≥ 0, so it is not a condition. There are two conditions.
- A lost pallet is silent stock loss. Its size depends on the rule, so it affects comparability. Count lost pallets as a metric (verify whether Chapter 7 does).
- The general guide is: inputs, one output φ, and two validity checks.
Action: Write "the two conditions" and delete the third. Add a lost-pallets metric if it is missing.

#40 [p. 30, 4.7.1]
"I do not like how we represent the conditions. How are they applied to the warehouse and is it part of implemtation or modelling of it since it is constraints?"
Verdict: partly.
Reasoning: Which placements are valid is part of the model, because it defines which rules F exist. How the warehouse enforces it (assert, clipping, rejection) is implementation.
Action: Define a set: "Φ(s) = {φ : x + x^in + Qφ ∈ X, Σ_v φ(k,v) ≤ y(k)/Q for all k}", then "F(s) ∈ Φ(s)". Move enforcement to Chapter 6.

#41 [p. 30–31, 4.7.1, "Under congestion-aware storage"]
"So under congestion-aware storage feels like we jump into it. What does it text belong with? Here we mention the second rule of the what the rule reads. Also the section title for what the rule reads should it not be what the storage rule read. to be more precise then the headline should live separately. Then since the section under congestion... does it not almost belong with the section above since we are talking about the same factor om movement. I feel like next page text is just a repetion"
Verdict: yes.
Reasoning: The paragraph ranks shelves by d_G + ω̂ for an order line. That is the pickup rule's ranking input, and it uses ω̂, which has just been defined. The next-page text ("Fixed and demand storage keep taking the nearest shelf", "A storage rule therefore does two things") repeats Table 4.4 and the bullets.
- The claim "the gap shows only what reading congestion adds" is too strong. F_cng differs from demand storage in two ways at once, placement and ranking. The gap cannot separate them. Add an ablation (congestion in placement only, ranking only), or state the bundle.
Action: Rename the heading "What a storage rule reads". Structure 4.7.1 as: (1) the three rules, (2) what a rule reads, (3) placement (the storage update), (4) ranking (an input to the pickup rule). Merge "Under congestion-aware storage" into (4). Cut the repeated text on p. 31.

#42 [p. 31, 4.7.1, Table 4.4]
"The readablility of this matrix is questionable. First is the rule row the headline? then mark it more clearly. Then should it be smaller text for reability. Is there too much information written down in it? Is it not a repetiontion of the list tabluar above?"
Verdict: yes.
Reasoning: Table 4.4 repeats the three bullets on pp. 28–29, with the "what it reads" column overlapping the reads paragraph.
Action: Keep the bullets, because they hold the reasons. Shrink the table to three short columns. Use booktabs, a bold header row, \small and short cell text, for example "SKU's home shelf", "nearest shelf", "nothing".

## Hand-off checklist

1. Put one-line reasons in: category (#3), reorder (#8), fixed vs reorder amount (#6a), in-transit capacity (#7), single workstation (#13b).
2. Define before use: χ and its update (#10), N_t (#22), the standing-still measure and window (#36), "free endpoint" (#25).
3. Say who decides: the warehouse creates tasks (#19), the warehouse and storage rule choose the shelf (#15d), the agent only follows (#15d), the warehouse holds waiting order lines (#21).
4. Fix the terminology: capacity and size (#5), unit (#12), ordered-unit counter (#10), n^line instead of ν (#33). Use "order line" only, never "line" alone.
5. Rewrite the pickup rule with v₁,…,vₙ, need_i, free_i and u_i (#16), and make the ranking abstract (#17).
6. Cut or move: the stock condition (#18), the reservation paragraph (#20), the figure prose duplicate (#23), the t^pickup symbol (#24), the free-agent paragraph (#25), the repeated paragraph on p. 31 (#41), the extra table content (#42).
7. Correct claims: the "same stock arrives" sentence (#9), "as good as any rule that reacts" (#29), "shows only what reading congestion adds" (#41), the "real system" framing (#7).
8. Rewrite F: the signature (#38), the two conditions as a set Φ(s) (#39, #40), and a lost-pallet metric.
9. Layout: Figure 4.3 float (#15b), Figure 4.6 picks (#32), Table 4.3 lines and capitals (#28), Table 4.4 style (#42).
10. Move to the discussion: multi-stop picks (#16a) and the occupancy measure (#36b).

## Priority order

1. Claims and design logic: #9, #29, #41 (ablation), #39 (lost pallets), #16a, #15d. A reviewer or supervisor will test these first.
2. Missing reasons and who-decides: #3, #6, #8, #13, #19, #21, #36.
3. Definitions before use: #1, #2, #10, #22, #24, #33–35.
4. Notation and equations: #16c, #17, #18, #26, #38, #40.
5. Cuts and moves: #11, #20, #23, #25, #41, #42.
6. Wording and layout: #4, #5, #12, #14, #15a–b, #27, #28, #30–32.

Which section do you want rewritten in LaTeX first? I'd start with 4.5 "Tasks", since #13–#21 all land there.