I found the red comments. They are in `main-2.pdf`, pages 12 and 20–25, 31 comments total, all in the Problem Formulation chapter.  I read 4.1–4.4 in full and checked the exact sentences each comment points at. Below is the same format as the first task: each comment quoted, then verdict, reasoning and action. [ppl-ai-file-upload.s3.amazonaws](https://ppl-ai-file-upload.s3.amazonaws.com/web/direct-files/attachments/157420003/5477f653-26a0-4dba-a137-b6f626087dd1/main-2.pdf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Checksum-Mode=ENABLED&X-Amz-Credential=ASIA2F3EMEYEVMJ37OHL%2F20261201%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20261201T111638Z&X-Amz-Expires=600&X-Amz-Security-Token=IQoJb3JpZ2luX2VjEGsaCXVzLWVhc3QtMSJHMEUCIQC%2FTtYK3R0gmvt2uZyizg%2FqIHcEA2%2FeHCn0IYqKFZJzaQIgMC9DYGk7DUyKchedoZGOjg9ieQTZAuSTjbtcQbIlqn4qgAUIMxABGgw2OTk3NTMzMDk3MDUiDDgSZX4xChH%2FIeYqXyrdBDBCF50fkA4Kle%2BSOUEU%2FtjPt5dvQovaozAcUmB1pcSbxKHhc4LReDH2kbO6AmG9Bvol8JMe2LEcXv7m6K69pr2P4uxI4ZWDAmNI2Bnothw9AFesNoRQKVc347S35xszUT9zFf96SNM%2BhSSGPddZqTExVyqqxkYWw%2BtBRr6sn3TD3Tt9UiKlOZCjNWi3JqM5WC9wEe%2BKwN%2Fz1TVmd8S9YNlTXtUPtNpGiA%2BExC7UE%2BtxqNDXxhcFiZCff4F2hw67EfS6aUPZxwoYN7F5tc7ArNEklXYx6Wq6MSexo95Vx756JecEeUM3dObHw56KySleLJ7vBW%2BZISz4b%2Fj6XDKFClRs9DhRfcx6G2%2BPGQniBBmlBnhUM%2FWW3V8F6KcWEcBRm%2FUUueGhpSJIARRJARbFlHApDbQKIveVR6dJfrfr7MeMs9mXkM0O2vThvPfBjsGYkD2BoiCL%2B%2BuUPIAd3Bk4YxRXlmPodtF7ww8Srh1iL8d62M4fEb%2FCruYcjmRzbvW0D4hpesb3Ol5Wx5HlMQaFwQjEIqoVu%2FiVeeCjOHQELppkg6VFh52XmPFcw5FPB2dse8BQakViBc7sfUDhmATWY8Gx4ATz74eRumGUjABqok4dTuXFT7zC6k6Wx6MGUqM%2FsVONiDT0fAfDqHyyjGWteWMmCDmeqMOdHwiLrfixzTcVDjKHvRh0uB8raSZNWh17WWOmCTTKIuL7X7gSMQMQrcOKIpZjT%2BYEMwRXE6LktpIUvL%2BJBExgNwUMg2HEuJZcjvFZ7BNfn96e7Yl%2F7W8258lFnFgOlboN%2FIo2RU3oMInIutgGOpgBxh4DrSTBS0xDuEHKziE9SOtSeXJlSvB2%2BzjPjrM0PEJNo6vaG8e7RmO3pHGyuEXYqyLa55DNIv0kjs06ReR8KG1Zor2mSCdU4kmFHg8ToY1SYDYZu4nHBOjOB9kI3wvJ2qbf4bw1heUUx6kNntgn91dDaXXzjKwxk37FsWGCBzstq6JuDlbOTPygzu0iXi%2BandjWNjbfDqs%3D&X-Amz-SignedHeaders=host&x-id=GetObject&X-Amz-Signature=911e4200c85da3c350b310ddbf9e1f70a7f198cd18104752c791d2bc07dc6f3f)

## Structural verdict for 4.1–4.4

The chapter is much better than the earlier build. The opener now states the decision variables and the cost. The order stream is defined. The ω̂ caution and the measured window are handled. The remaining problems are mostly about **where a definition appears relative to its first use**, and about **examples that repeat the prose**.

## Comment-by-comment

## #1 [p12, Introduction, congestion-aware]
> "Is it too early to mention congetsion-aware as this? in the introduction? or is it fine?"
- Verdict: It is fine to mention it, but not to explain it.
- Reasoning: The Introduction should name the third rule and say it closes the loop. It should not explain how it reads standing still or how it ranks shelves. That belongs in 4.3.
- Action: Keep one clause: "Congestion-aware storage also steers stock and picks away from shelves where robots are blocked." Cut the rest.

## #2 [p20, 4.1, numbering]
> "Should we not just use |N| as the numbering as it is most comment to do so?"
- Verdict: Your suggestion is better.
- Reasoning: "The positions are numbered once, V = {v_1, ..., v_|V|}" is unusual. The standard is to index by 1..|V| and write V = {v_1, ..., v_n} with n = |V|, or just V = {v_1, ..., v_|V|} without the word "numbered once".
- Action: Write "Let n = |V|. The positions are V = {v_1, ..., v_n}." Drop "numbered once".

## #3 [p20, 4.1, grid vs lattice]
> "Should we say a non-lattice instead and lattice instead of grid? Or have we mention the lattice earlier"
- Verdict: "Lattice" is the more precise term, but "grid" is fine if you have not used "lattice" before.
- Reasoning: A grid is a special case of a lattice. In the MAPF literature, "grid" is more common. Your Figure 4.1 caption says "The layout is not a lattice", which is correct.
- Action: Keep "grid" in the prose. Keep "lattice" in the figure caption. Add one sentence: "A grid is a special case of a lattice; the model allows layouts that are not lattices."

## #4 [p21, 4.1, edge cost]
> "Reason for this is hard to model dynamic generated graph with other values and what does using other value of 1 help?"
- Verdict: The sentence is confusing because it gives a reason that does not explain anything.
- Reasoning: "The model allows a cost c(v,w) for each edge, but every generated warehouse sets it to 1, so distance and time are measured in the same unit." The reader asks: why allow a cost at all if you always set it to 1?
- Action: Either drop c(v,w) entirely, or say: "We set c(v,w) = 1 for every edge, so travel cost and time use the same unit. A non-uniform cost would model, for example, turning or speed changes, which we do not model."

## #5 [p21, 4.1, shortest-path notation]
> "What is the normal way of noting the shortest-path cost? Should we not use the standard?"
- Verdict: d_G(v,w) is standard. Your instinct is right that it should be introduced more clearly.
- Reasoning: "Formally, it is the shortest-path cost d_G(v,w)" is terse. The reader may not know that d_G means "distance in graph G".
- Action: Write "The travel cost between two positions is the cost of the shortest route between them, following the one-way aisles. We write d_G(v,w) for this cost."

## #6 [p21, 4.1, well-formed]
> "Does the Idle agent have enough places to wait make sense here? I feel like how do we know that why does it make sense to have here?"
- Verdict: Your doubt is justified. The condition is stated as a fact about the generated warehouses, but the reason it matters is not explained here.
- Reasoning: "Every generated warehouse is well-formed in the sense of Ma et al. . Idle agents have enough places to wait out of the way, and an agent can move between any two shelves, workstations, docks or endpoints without passing through a third." The reader asks: why do we need this?
- Action: Add one sentence: "This condition lets Token Passing guarantee that every task is finished, and it gives the reachability that Knippenberg et al. require." You already have this two sentences later. Move it up, or merge the two sentences.

## #7 [p21, 4.2, u_i(t) vs U(v)]
> "Here where is the u_i(t)? I see the set of U(v) then each action is u_i(t)? Just question for myself i need to answer"
- Verdict: The notation is correct but the introduction of u_i(t) is abrupt.
- Reasoning: "Write ℓ_i(t) for the position of agent a_i at step t, and u_i(t) for what it chooses to do." Then U(v) is the set of choices at v. The reader must infer that u_i(t) ∈ U(ℓ_i(t)).
- Action: Add "so u_i(t) ∈ U(ℓ_i(t))" right after defining U(v).

## #8 [p21, 4.2, cite neighbourhood]
> "Should we not cite the [https://en.wikipedia.org/wiki/Neighbourhood_](https://en.wikipedia.org/wiki/Neighbourhood_)(graph_theory) or another cite?"
- Verdict: Do not cite Wikipedia. Cite a textbook or the MAPF paper you already use.
- Reasoning: N^+(v) is standard graph notation. A citation is optional, but if you want one, use Stern et al. 2019 (already cited) or a graph-theory textbook.
- Action: Either drop the citation or cite Stern et al. 2019 again. Do not cite Wikipedia.

## #9 [p22, 4.2, too much space on vertex/swap]
> "Do we use too much space to explain this simple rule for vertex conflict and swap conflict?"
- Verdict: Yes, slightly. The explanation is clear but the figure plus two paragraphs is a lot for two rules.
- Reasoning: The reader needs to understand vertex and swap conflicts once. The figure helps. The prose repeats it.
- Action: Keep the figure. Cut the prose to two sentences: "Two agents may not end a step on the same position (vertex conflict) or trade places across one edge (swap conflict). Figure 4.2 shows both."

## #10 [p22, 4.2, conflict resolution early]
> "Is it fine here to mention conflict resolution since maybe the reader would question this scenario at this point, however it first comes much later. Does it need to be a reference instead of just cursive text?"
- Verdict: Mentioning it here is fine, but it should be a forward reference, not a full explanation.
- Reasoning: "When two chosen moves would break a rule, one of the agents waits instead. This is conflict resolution." The reader asks: how? The answer is in 5.5.
- Action: Change to "When two chosen moves would break a rule, one of the agents waits instead; Section 5.5 gives the rule." Drop "This is conflict resolution" or keep it as a name only.

## #11 [p22, 4.3, "move to for picking it up"]
> "move to for picking it up. This is more clear."
- Verdict: Your wording is better.
- Reasoning: "An agent that fetches an item from a shelf sometimes stands still" is vague. "An agent moves to a shelf to pick up an item" is clearer.
- Action: Rewrite as "An agent moves to a shelf to pick up an item. It sometimes stands still there, usually because another agent is in its way."

## #12 [p22, 4.3, "a bag takes two"]
> "A bag takes two? Here what do we mean with bag? is it not the space one unit takes. What word are we using for that?"
- Verdict: Your doubt is justified. The wording is confusing.
- Reasoning: "A shelf with room 20 holds 20 mugs, or 10 bags of coffee if a bag takes two." Here "bag" means one unit of coffee, and "takes two" means it takes two units of room. The reader has to work this out.
- Action: Rewrite as "A shelf with room 20 holds 20 mugs, or 10 units of coffee if each unit of coffee takes two units of room." Use "unit" consistently, not "bag".

## #13 [p23, 4.3, example repeats]
> "I feel like this example repeats the explanation just above. So how can we structure it more clearly"
- Verdict: Yes, it repeats.
- Reasoning: The prose explains the room constraint with mugs and coffee. The example (Table 4.1) does the same with tea, coffee and mugs. The reader reads the same idea twice.
- Action: Cut the prose example ("A shelf with room 20 holds 20 mugs, or 10 bags of coffee…") and keep only Table 4.1. Or cut the table and keep the prose. Do not keep both.

## #14 [p23, 4.3, add to vocabulary]
> "Then we should also note each of the definition down in the vocabulary"
- Verdict: Yes.
- Reasoning: "Unit", "room", "pallet size", "storage period" and "order line" are all coined terms that should be in the Terminology table.
- Action: Add "unit", "room", "pallet size", "storage period" and "order line" to the Terminology table.

## #15 [p23, 4.3, "new stock comes in to refill them"]
> "Does this confused the reader that new stocks comes in to refill them? Or is it in a fine order of telling them it?"
- Verdict: It is fine, but "refill" is slightly misleading.
- Reasoning: "Stock leaves the shelves when agents pick it for orders, and new stock comes in to refill them." The reader may think the warehouse refills to a target level. It does not; it reorders what it sells.
- Action: Change "refill them" to "replace what was sold".

## #16 [p23, 4.3, unit of SKU]
> "Definition what is a units of SKU? Is a SKU not a Unit and then it is the amount on that pallet? Or do use the size of SKU to know how how much the pallet can take? or is just a total amount?"
- Verdict: Your confusion is justified. The terms are tangled.
- Reasoning: "A unit is one item of a SKU, such as one bag of tea." Then "each unit of stock takes some of it [room]". Then "a pallet holds units of one SKU, and every pallet holds the same number of units, the pallet size Q". The reader must work out that a "unit" is one physical item, that its "room" is its size, and that a pallet holds Q units.
- Action: Define the chain in one place: "A unit is one physical item. Each unit of SKU k takes b_k units of room. A pallet holds Q units of one SKU." Add "unit" and "room" to the Terminology table.

## #17 [p23, 4.3, Δ steps confusing]
> "Delta steps can be confusing for a storage update to read"
- Verdict: Yes. Δ is used before it is motivated.
- Reasoning: "Pallets arrive at a dock at fixed times, every Δ steps." The reader does not yet know why this matters or what a "storage period" is.
- Action: Add one sentence: "The storage period Δ is how often new stock arrives. Between two updates, the storage rule does not change." Then introduce Δ.

## #18 [p23, 4.3, room already taken]
> "Reason for we model that the room is already taken is for simplify it? Right"
- Verdict: Yes, and it should be stated.
- Reasoning: "A pallet on its way already takes room on its shelf, so no other pallet can be given the same space." The reader asks: why?
- Action: Add "This avoids having to track partial deliveries and keeps the room constraint simple."

## #19 [p23, 4.3, reorders what it sells]
> "If it reorder what it sells do we still have changes in what is popular? will the reader question"
- Verdict: Yes, the reader will question it.
- Reasoning: "The warehouse simply reorders what it sells." Then later: "which ones are popular changes over time". The reader asks: if it reorders what it sells, how does popularity change?
- Action: Clarify: "The warehouse reorders what it sells, so the SKUs that are ordered most get the most new stock. Which SKUs are ordered most changes over time, so the storage rule has a reason to adapt."

## #20 [p23, 4.3, why every Q units]
> "Why for every SKU units counted? How does this help anything? The reader may not know the periodic-review rule"
- Verdict: Your doubt is justified. The rule needs a reason.
- Reasoning: "Each SKU counts the units ordered since its last pallet. At a storage update the SKU gets one pallet for every Q units counted, and the rest is carried over." The reader asks: why this rule?
- Action: Add "This keeps the stock roughly level: the warehouse orders a new pallet each time it has sold Q units." Drop the "(R,nQ)" label if it does not help.

## #21 [p23, 4.3, order line not defined]
> "Here we state a order line but we have not defined it earlier. Since we only have mention orders."
- Verdict: Right. This is a definition-before-use error.
- Reasoning: "An order line then waits until a pallet of its SKU is on a shelf." "Order line" is only defined in 4.4.
- Action: Either define "order line" in 4.3 ("an order line is one SKU and a quantity") or move the sentence to 4.4.

## #22 [p23, 4.3, equation with text]
> "Is it fine to have the equation like this with the text? Good part to add why it is important with it starts the same place."
- Verdict: The equation is fine. The "why it matters" is missing.
- Reasoning: Eq. 4.6 defines arrivals. The reader asks: why does this matter?
- Action: Add "This ensures that every storage rule sees the same flow of stock, so a difference in results comes from where the stock is placed, not from how much arrives."

## #23 [p23, 4.3, over-explain no stock moves]
> "Good but do we over explain it here or is it good to state the no stocks is moved from shelf to shelf here or limits section?"
- Verdict: It is fine here, but it could be shorter.
- Reasoning: "Stock already on a shelf stays where it is until it is picked. This was chosen over also moving stored stock, because every arriving pallet is a new choice of shelf that needs no extra trip. Moving stored stock would need trips of its own, or would have to assume they cost nothing." This is three sentences for one assumption.
- Action: Cut to two sentences: "Stock already on a shelf stays where it is until it is picked. Moving stored stock would need extra trips, which we do not model."

## #24 [p24, 4.3, Figure 4.3]
> "Does the image not miss the letter B for the other shelf? Does this align with the picture above and is it fine it does not follow it as we stated that it would? It is fine that the images only shows the fixed and demand storage? since we do not show the congestion aware here? The example we show we can't really display congestion"
- Verdict: Your doubts are justified on all three points.
- Reasoning: The figure shows shelves A and C but not B. The text says "the corner of the warehouse used in every example", but the figure does not match. The figure shows fixed and demand storage but not congestion-aware, which is fine because congestion cannot be shown in a static figure.
- Action: Add shelf B to the figure, or say "the figure shows two of the three shelves". Add a caption note: "Congestion-aware storage is not shown because it depends on traffic, which a static figure cannot show."

## #25 [p24, 4.3, example repeats]
> "This example feels like it is a repetition of the text above. How can we structure this differently?"
- Verdict: Yes, it repeats.
- Reasoning: The prose explains fixed vs demand storage. The example (Figure 4.3) does the same with tea. Same idea twice.
- Action: Cut the prose example ("Under fixed storage, new tea goes back to its home shelf C…") and keep only the figure. Or cut the figure and keep the prose. Do not keep both.

## #26 [p24, 4.3, why order lines in last period]
> "Here the reader will ask a lot of questions. Why did we model it this way for congestion-aware. Why order lines in the last period?"
- Verdict: Your doubt is justified. The choice needs a reason.
- Reasoning: "Write ρ̂_t(k) for the order lines of SKU k per step in the last storage period." The reader asks: why the last period, and why order lines rather than units?
- Action: Add "The last period is the most recent information the rule has. Order lines are used because a line is one pick, so it measures how often the SKU is fetched, not how much is fetched."

## #27 [p24, 4.3, why not congestion of every agent]
> "As a proffessor would ask why not use the data from the congestion of every agent in the area? How can we else model the congestion need a shelf? Is there a problem with modeling it this way? Can it be other reason for the agent standing still?"
- Verdict: Your doubt is justified. This is the weakest part of the rule's justification.
- Reasoning: ω̂_t(v) measures stillness at the shelf, but an agent can stand still for reasons other than congestion at that shelf (workstation queue, aisle jam elsewhere). A professor would ask: why not measure congestion in the whole area around the shelf?
- Action: Add a limitation: "ω̂_t(v) is a per-trip proxy for congestion at the shelf. It also counts stillness caused by a workstation queue or an aisle jam elsewhere. A fuller measure would use the congestion around the shelf, which we leave to future work." You already have this in the Method. Consider adding one clause here too.

## #28 [p25, 4.3, "popular stock" first mention]
> "This is the 1 time we are mention popular stock. Should it have been mentioned earlier?"
- Verdict: Yes, it should.
- Reasoning: "A shelf where this is high is a crowded place to put popular stock." "Popular stock" is not defined before this. The reader has to infer it means "SKUs that are ordered often".
- Action: Either define it in 4.3 ("popular stock means SKUs with high ρ̂_t") or rephrase to "a crowded place to put SKUs that are ordered often".

## #29 [p25, 4.3, pallet lost]
> "A Pallet is lost if it is unplaced? Question will be will it not just be in the Dock? is it not bad modeling to assume that it is gone?"
- Verdict: Your doubt is justified. This is a modelling choice that needs a reason.
- Reasoning: "A pallet that fits on no shelf is left unplaced. An unplaced pallet is lost. Its units do not count towards the SKU's next pallet." The reader asks: why not keep it at the dock?
- Action: Add "We model an unplaced pallet as lost to keep the model simple. In a real warehouse it would stay at the dock, which would need a dock-capacity constraint."

## #30 [p25, 4.3, "line" vs "order line"]
> "The word line is correct however is it a better way to call it a line order since task is not introduced yet? How will the reader have been understand the order, order lines and lines so far and will they be confused?"
- Verdict: Your doubt is justified. The terminology is inconsistent.
- Reasoning: The text uses "order line" in 4.3 and 4.4, then just "line" in 4.4 ("the line takes what that shelf has free"). The reader has to infer they are the same.
- Action: Use "order line" everywhere, or define "line" as short for "order line" at first use. Add both to the Terminology table.

## #31 [p25, 4.3, example adds nothing]
> "Do this example add anything for the reader? is it not just sayning the same simple words again?"
- Verdict: Yes, it repeats.
- Reasoning: The prose explains the storage-update conditions. The example (Figure 4.4) does the same with three pallets of tea. Same idea twice.
- Action: Cut the prose example ("Shelf A is full, so two pallets go to B and C, and the third fits nowhere and is lost") and keep only the figure. Or cut the figure and keep the prose. Do not keep both.

## Hand-off checklist for the other agent

1. Fix the definition-before-use errors: "order line" (#21), "popular stock" (#28), "unit" and "room" (#16).
2. Cut the three examples that repeat the prose (#13, #25, #31). Keep one of prose or figure, not both.
3. Add the missing "why it matters" sentences: edge cost (#4), well-formed (#6), Δ (#17), room-taken (#18), reorder rule (#20), arrivals (#22), ρ̂ choice (#26), ω̂ limitation (#27), lost pallet (#29).
4. Fix the wording: "bag" → "unit" (#12), "refill" → "replace what was sold" (#15), "line" → "order line" (#30), "cell" → "aisle position" (from my earlier 4.1 review).
5. Add "unit", "room", "pallet size", "storage period", "order line" to the Terminology table (#14).
6. Fix Figure 4.3: add shelf B or note it is omitted; note that congestion-aware cannot be shown (#24).
7. Shorten the vertex/swap explanation (#9) and make conflict resolution a forward reference (#10).
8. Fix the notation: n = |V| (#2), u_i(t) ∈ U(ℓ_i(t)) (#7), drop or justify c(v,w) (#4).
9. Do not cite Wikipedia (#8).
10. In the Introduction, keep congestion-aware to one clause (#1).

## Priority order

1. Definition-before-use: #21, #28, #16, #14.
2. Cut repeating examples: #13, #25, #31.
3. Add "why it matters": #4, #6, #17, #18, #20, #22, #26, #27, #29.
4. Fix wording: #12, #15, #30, #11.
5. Fix figure: #24.
6. Fix notation: #2, #7, #4.
7. Shorten: #9, #10, #23.
8. Introduction: #1.

Nothing here is a logic error like the ones I flagged earlier (M1–M12). These are all clarity, structure and definition-placement issues. The chapter is now much stronger than the earlier build.

**Partly.** The pieces of Appendix C that the argument depends on belong in the main text, but the comparisons and the longer formal details can stay in an appendix. The thesis already says each appendix is a separate document, and that Appendix C is "reference material" referred from Chapters 4 and 5.  An examiner who reads only the main thesis will not see them.

## Rule of thumb

The main text should make sense on its own. An appendix should hold material a reader can skip without losing the argument. Chapter 4 currently fails that test in three places. It points to Appendix C.3 for the pickup rule, the zone partition and the elements of the learning problem. These are definitions the problem statement needs.

## What to move and what to keep

| Appendix C part | Where it should go | Reason |
|---|---|---|
| C.3.2 Pickup rule (C.2), with the A/C worked numbers | Main text, Problem Formulation 4.4 | The rule is a core definition. It also replaces the prose example that comments #13, #25 and #31 said repeats the text. |
| C.3.1 Storage update signature (C.1) | Main text, 4.3 | One line, and it fixes what a storage rule takes in and returns. |
| C.3.4 Learning problem tuple and observation function (C.5, C.6, Table C.1) | Main text, 4.8, or a short formal block in Method | It closes the "reward left open" gap and the incomplete observation tuple I flagged earlier. |
| C.3.3 Zone partition and section-based policy (C.3, C.4) | Main text, 4.6 | The section-based controller is one of your three compared controllers. |
| C.2 How the keep-up check counts, with the 900/600 and 800/10 examples | Main text, 4.10 (or Experiments setup) | These examples answer the reader question from your first review comment about what "keep up" means. |
| C.1 Model against its sources | Short version in Method or Related Work, full in appendix | A paragraph on where each design choice comes from helps the reader. The line-by-line comparison with Gilmer, Kipf and Pham and Bera is appendix material. |
| C.3.5 Blocked time and decision time (C.7, C.8) | Appendix or 4.10 | Short. Keep it where the measures are introduced. |
| C.3.6 to C.3.8 Distance legs, vertex features, action mask, claim mask, halo | Appendix | Implementation detail. The main text needs only one sentence on each. |

## Problems in the appendix itself

- **Stale cross-references.** The appendix cites "Section 5.3", "Section 6.3", "(5.19)" and "(6.7)". In the current thesis, Problem Formulation is Chapter 4 and Method is Chapter 5.  These numbers appear to come from the older chapter numbering. Check every reference. [ppl-ai-file-upload.s3.amazonaws](https://ppl-ai-file-upload.s3.amazonaws.com/web/direct-files/attachments/157420003/983e30c0-ade3-464a-a969-93d61af447b1/C.ModelDetails.pdf)
- **Separate bibliography numbering.** The appendix cites Pham and Bera as , while the main thesis cites it as . A reader moving between the two documents has to translate.
- **Incomplete reference.** Entry  reads "PRIMAL: …, 3, vol. 4, 2019, pp. 2378–2385", with the journal name missing.
- **Duplicate symbols in C.3.4.** The tuple lists observation spaces and observation functions with almost the same symbol, 𝒪_i and O_i.
- **Open reward in Table C.1.** The table says the reward is "left open in the Problem Formulation". Moving this into the main text is a chance to define the reward there, which would fix my earlier M3 point.

## What I would check before moving anything

- Your university's rules on thesis length and on whether appendices may be separate files. I could not find the rule in the files. Ask your supervisor, Lukas Esterle.
- Whether the appendices are submitted together with the thesis or separately. If separately, the main text is even more important to keep self-contained.
- That every formal statement left in the appendix has a one-sentence plain-language version in the main text. Appendix A (symbols) already helps here.

## Suggested next step

Move C.3.2, C.3.1, C.3.3, C.3.4 and the C.2 examples into Chapter 4, and replace the repeated prose examples as the comments suggest. That addresses the red comments and the self-containment problem together.