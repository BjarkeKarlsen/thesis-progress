# 02_repetition, partial report 1, 2026-12-16
Scope read so far: whole text of `1.Abstract`, `2.Introduction`, `5.ExperimentalSetup`, `5.Results`, `5.RelatedWork`, `5.Discussion`, `6.Conclusion`, `4.Implementation`. Read in parts: `3.ProblemFormulation` (lines 536 to 575, 655 to 769), `4.Method` (lines 138 to 240, 310 to 318, 505 to 520, 660 to 770, 795 to 812, 1036 to 1090), `3.Background` (lines 296 to 330). Appendices `B`, `D`, `E`, `F`, `G`, `J` only the lines quoted below. Appendices `H` and `I` only through the near-duplicate script and keyword searches.
Method: a script (`python3 -I`, comments and maths stripped, sentences of 7 words or more, word 4-grams, overlap 0.4 or more, 2997 sentences, 150 pairs read) plus keyword searches for each cluster named in the check, then reading the places found. `GAPS.md` A179, A264, A266 to A269 read so the settled items are not reported again. No build, nothing edited.
Counts so far: blocker 0, major 9, minor 12, nit 6

## The ten clusters with the most places

| No. | Cluster | Places | Finding |
|---|---|---|---|
| 1 | A run that does not keep up is read on served share, not on the gain test | 12 | F02 |
| 2 | Standing still is the signal of crowding, and why | 11 | F03 |
| 3 | Locks at a workstation | 11 | F04 |
| 4 | One training run per rule, so a gain holds training luck | 9 | F01 |
| 5 | Closing the loop made no detectable difference for Token Passing | 8 | F05 |
| 6 | Limits of the model told again in the Discussion | 8 | F06 |
| 7 | Safety stock sized to the most ordered rank (told as problem, fix and result) | 7 | F13 |
| 8 | The load and warehouses are set from Token Passing, so it keeps up by design | 7 | F07 |
| 9 | How decision time is measured and why it grows | 7 | F11 |
| 10 | The three differences between the controllers | 6 | F08 |

Next in size, each with 5 places: messages learned together with the network (F09), Token Passing sends one agent at a time to a workstation (F12), the well-formed definition and figure (F10), the order stream told in the Setup and in Appendix D (F14), and the Summary, Results and Conclusion of each appendix paper (F15).

## Settled by the author, not reported again
- A179 and A267: the Conclusion keeps its numbers because it answers the questions directly. F16 only asks for the one overlap with the Results that is word for word.
- A264: locks are told once at 16 agents and once under scale in the Results. The Results lock paragraphs are not reported.
- A268 open (b) and A269 open (d) name the one training run and the three controller differences as still said twice. F01 and F08 give the home and the cuts.

---

### F01 One training run per rule, said in nine places
- Severity: major
- Where: 1.Abstract.tex:33-34; 5.ExperimentalSetup.tex:228 and :543; 5.Results.tex:161; 5.Discussion.tex:101 and :298-305; 6.Conclusion.tex:14 and :20; J.Results.tex:194
- Quote: "Each rule has its own training run, so this rise cannot be put down to the rule alone." (6.Conclusion.tex:14). "Each controller and rule has one training run, started from the policy of its first run" (5.Discussion.tex:301).
- Problem: The same caveat (one training run per policy, so a difference between two policies also holds the luck of the training) is told in full in the Abstract, Setup twice, Results, Discussion twice, Conclusion twice and Appendix J. In the Discussion it is a reason inside Why the rise is not proof (line 101) and again in its own limit paragraph (line 298).
- Why it matters: This is the caveat the author has asked to say once. Nine statements make it read as the main weakness and also make the reader skip it.
- Fix: Homes are Setup, Warm-up and pairs (line 538-544, where the Results already points) for the design fact, and Discussion, One training run per rule (line 298) for the limit and what would settle it. Keep one clause in the Abstract (line 33), one clause with a pointer in Results line 161, in Conclusion line 14 (the RQ2 answer needs it) and in J line 194. Cut: Setup line 228 to the count only ("Each controller and storage rule has one training run"), Discussion line 101-102 to "First, each rule has its own training run (see One training run per rule)", Conclusion line 20 "Each controller was trained once ... luck of their training runs" to a pointer to the Discussion.
- Kind: apply
- Status: applied (A276)

### F02 "None keeps up, so read on served share and not on the gain test" is said in twelve places
- Severity: major
- Where: 1.Abstract.tex:25-28; 2.Introduction.tex:83-84; 5.ExperimentalSetup.tex:246 (checkpoint), :290 (measures table), :490-491 and :515-516 (How a condition is judged); 5.Results.tex:15, :57-58, :138-139; 6.Conclusion.tex:12; J.Results.tex:136-137
- Quote: "A run that does not keep up is reported by its served share and is not compared on service time." (Setup :490). "None of the learned controllers keeps up on all 20 seeds under any rule. They are therefore read on served share and not on the gain test." (Results :57).
- Problem: The rule, and the reason for it, come again at the start of Results, at the start of RQ1 ("For the learned controllers the gain cannot be formed, because none keeps up on all seeds", Results :139) and again in the Conclusion. Setup states it twice in the same section (:490 and :515-516).
- Why it matters: The reader meets the same sentence at the top of three consecutive Results sections.
- Fix: Home is Setup line 490-491. Keep the Introduction (line 83, it frames the questions) and the Abstract. In Results keep line 57-58 (it opens the learned-controller section) and cut the clause at line 139 to "For the learned controllers the same seeds give only served shares". In Setup cut the reason at line 515-516 ("because no gain is formed ... (Factors)") to "RQ3 is read on the served share". In Conclusion line 12 cut "so the gain cannot be measured for them in the same way" because the next sentence says it.
- Kind: apply
- Status: applied (A276)

### F03 Why standing still is the signal, told in eleven places
- Severity: major
- Where: 1.Abstract.tex:16-18; 2.Introduction.tex:33-37 and :94-96; 3.ProblemFormulation.tex:546-547 and :662-664; 4.Method.tex:143-146 and :232-236; 5.ExperimentalSetup.tex:364-366; 5.Discussion.tex:88-95 and :109-114; E.StorageValues.tex:190-198
- Quote: "It reads how long picks stand still, not how many agents are near, because a crowd that keeps moving costs no time." (3.ProblemFormulation.tex:662-664). "A pick that goes round a crowded aisle does not stand still, so the time its detour takes is not counted." (4.Method.tex:233-234).
- Problem: The motivation (crowded aisles make picks wait) is in the Introduction, the Method and the Discussion in nearly the same words. The reason for reading standing still and not a head count is given in the Problem Formulation, Method (line 232) and Setup (line 364-366: "Crowding without standing still costs nothing, as with a line of agents that keeps moving"). The limit that a detour is not counted is in the Method (line 233) and the Discussion (line 109-110).
- Why it matters: The Problem Formulation must define and not argue. The reason is said three times in three roles.
- Fix: Home for the reason is Method, Congestion-aware storage and How standing still is read. Keep Abstract and Introduction (motivation). In the Problem Formulation cut ", because agents in the same aisles slow each other down" (line 546-547) and the sentence "It reads how long picks stand still, not how many agents are near, because a crowd that keeps moving costs no time" (line 662-664), keeping the first half "It reads how long picks stand still". Keep Setup line 364-366 (it is the reading rule for two measures). In the Method cut the sentence on the detour (line 233-234) because the Discussion keeps the limit. In the Discussion line 88-90 ("The intuition behind congestion-aware storage is that demand storage crowds a few aisles") cut to a pointer to the Introduction example.
- Kind: apply
- Status: applied in part (A276), the reason sentence of the Problem Formulation stays whole, as the author asked

### F04 Locks at a workstation, told in eleven places
- Severity: major
- Where: 3.ProblemFormulation.tex:728-730; 4.Method.tex:1065-1068; 5.ExperimentalSetup.tex:379-395; 5.Discussion.tex:15-17, :196, :223-230, :257-260; 6.Conclusion.tex:35; J.Results.tex:144-145
- Quote: "the lock ends only when one of them chooses to back out" (4.Method.tex:1067). "Locks are rare, and the seeds that lock serve no less than the others." (5.Discussion.tex:16-17). "Locked seeds serve no less than the rest, so the layout explains little of the gap" (:229-230).
- Problem: (a) The mechanism, that two agents stand in each other's way and the lock ends only when one backs out, is in the Problem Formulation (line 728) and again in the Method (line 1065-1068). (b) The finding "locks are rare and locked seeds serve no less" is in the Discussion twice (line 15-17 and line 229-230). (c) "Agents can lock at a workstation (Section pf:scope)" is said three times in the Discussion (:196, :223, :259). (d) Setup line 387-389 and J line 144-145 both explain that a stall is not a lock, in the same words.
- Why it matters: The Discussion repeats itself inside one chapter.
- Fix: Homes are Problem Formulation line 728 (definition), Setup line 379-395 (the measure), Method line 1070-1078 (why a controller backs out or not) and Discussion line 15-17 (the finding). In the Method cut the first two sentences of the paragraph (:1065-1067) to "A lock can form at a workstation (Section pf:scope)". In the Discussion keep the limit paragraph at line 223 but cut its last sentence "Locked seeds serve no less than the rest" (the finding is at line 16) and cut line 259-260 ("Agents can therefore lock ... (pf:scope)") and the clause "but they can lock at a workstation instead" at :196. In Appendix J cut the sentence "A stall stops the whole fleet. It is not a lock" to a pointer to Setup, Locks. Conclusion line 35 keeps its one reason for the future work, shortened to "so backing out of a lock for another agent gains it nothing".
- Kind: apply
- Status: applied in part (A276), the Discussion sentence "Agents can therefore lock" stays

### F05 Closing the loop made no detectable difference for Token Passing, told in eight places
- Severity: major
- Where: 1.Abstract.tex:24-25; 5.Results.tex:42-47 and :186-187; 5.Discussion.tex:88-96 and :336-338; 6.Conclusion.tex:14 and :22
- Quote: "The experiment did not detect that congestion-aware storage makes Token Passing's orders faster than demand storage does." (5.Results.tex:42). "Under Token Passing, congestion-aware storage makes no detectable difference over demand storage" (:186).
- Problem: The Results answers RQ2 for Token Passing twice, once in the Token Passing section (line 42-47, with numbers) and again as the first sentence of the RQ2 section (line 186). For RQ1 the Results does it right, it states the Token Passing result once (line 21) and points to the table at the RQ1 section (line 138). The Discussion says "Token Passing's agents rarely stand still" at line 94-95 and again at line 336-338 (One load). The Conclusion says it at line 14 ("Its picks stand still for about 2 steps") and line 22 ("a planner whose agents rarely stand still").
- Why it matters: The same negative result is the main finding for RQ2. Eight statements give it more weight than the evidence has, and the claim is worded alike every time.
- Fix: Home is Results line 42-47. At line 186 replace the first sentence by a pointer as RQ1 does: "For Token Passing the result is in Table~\ref{tab:exp:rq1}." In the Discussion cut line 336-338 to "RQ2 is tested at one load only", and in the Conclusion line 22 cut "for a planner whose agents rarely stand still" because RQ2 above says it.
- Kind: apply
- Status: applied in part (A276), the Results RQ2 opening stays

### F06 The Discussion restates the Problem Formulation's limits word for word
- Severity: major
- Where: 3.ProblemFormulation.tex:719-767 against 5.Discussion.tex:191-230 (and 2.Introduction.tex:106-110)
- Quote: "Apart from sharing a category, the SKUs of an order are drawn independently." (in both, PF :742 and Disc :212). "A move that is allowed always succeeds." (both, PF :719 and Disc :219)
- Problem: Six of the Discussion's model limits copy the definition from Limits of the model and add one sentence of consequence: One drop point per workstation (PF :745-747 against Disc :196-198, "Several drop points per workstation would remove most of the wait"), Permanent assignment (PF :761-765 against Disc :200-204, the contrast with Ma et al.), Stored stock never moves (PF :749-754 against Disc :206-209, "keeps its shelf near the workstations until it is picked empty"), SKUs ordered independently (PF :742-744 against Disc :212-215), Handling, packing, docks and failed moves (PF :735-739 against Disc :217-221). The Introduction (line 106-110) also lists four of them and points to the list.
- Why it matters: The Problem Formulation defines and the Discussion limits. Here the Discussion gives the definition a second time and the reader reads the list twice.
- Fix: Keep the Problem Formulation list. In each Discussion paragraph cut the restated definition and keep only what it does to the results. Example for SKUs ordered independently. Old: "Apart from sharing a category, the SKUs of an order are drawn independently. A rule that keeps SKUs ordered together close to each other has nothing to find, so it is not studied, and the gain of demand storage here comes only from how often each SKU is ordered." New: "Because the SKUs of an order are independent, the gain of demand storage here comes only from how often each SKU is ordered." Do the same for the other five.
- Kind: apply
- Status: applied (A276)

### F07 The load and warehouses set from Token Passing, told in seven places
- Severity: minor
- Where: 1.Abstract.tex:18-20; 5.ExperimentalSetup.tex:36-47, :181 and :252-257; 5.Results.tex:13; 5.Discussion.tex:327-333; 6.Conclusion.tex:20; D.Warehouses.tex:398-414
- Quote: "So Token Passing keeps up by design." (5.Discussion.tex:331). "The storage values come from sweeps of Token Passing" (Setup :255-256).
- Problem: Setup line 42-47 says Token Passing sets the load, the storage period and the pallet size. Setup line 252-257 says again that the storage values come from sweeps of Token Passing. The Discussion (line 327-333) says the load and the warehouses come from Token Passing and so it keeps up, then adds that the storage values do too. The Conclusion (line 20) says both again. Results line 13 says "because it set the load of each warehouse".
- Why it matters: A planner that sets the design is a threat to validity, so it is right to say it. Said seven times it reads as an apology.
- Fix: Homes are Setup line 42-47 (design) and Discussion line 327-333 (limit). Cut the sentence at Setup line 255-256 to "The storage values come from the sweeps above" or drop it. Shorten the Conclusion line 20 sentence to a pointer: "The warehouses and the load were set from Token Passing (Discussion, The experiments)." Keep Results line 13.
- Kind: apply
- Status: applied in part (A276), only the Conclusion

### F08 The three differences between the controllers, said in six places
- Severity: minor
- Where: 5.ExperimentalSetup.tex:31-34; 4.Method.tex:678-679 and :1045-1050; 5.Discussion.tex:51-52, :54-57, :262-271
- Quote: "The comparison of the controllers therefore mixes three things." (5.Discussion.tex:266). "a result compares the controllers as a whole, so it cannot say which of their three differences caused it" (Setup :32-33)
- Problem: The Discussion has three paragraphs on the same point. The controllers (line 51-52, "The agents it decides for also share one reward"), Choosing one at a time (line 54-57, a later agent "sees the choices of all before it") and What the controllers know of each other's moves (line 262-271, "A later agent sees which vertices the earlier agents have chosen, and a claim mask keeps it off them"). The Method says the same twice (line 678-679, line 1045-1050: "So the three controllers do not learn the same thing").
- Why it matters: Same as F01, the reader meets the central confound over and over, and this is the one the author already named in A269 open (d).
- Fix: Home for the design is the Method table of the controllers. Home for the limit is Discussion line 262-271. Keep Setup line 31-34 as one sentence with a pointer. In the Discussion cut line 263-265 (a later agent sees ... mask) because line 54-56 says it. Merge line 51-52 into line 262-267.
- Kind: apply
- Status: applied (A276)

### F09 Messages "learned together with the rest of the network", in four places
- Severity: minor
- Where: 3.Background.tex:313-316; 4.Method.tex:802-803 and :1060-1062; 5.RelatedWork.tex:134-137
- Quote: "messages are learned together with the rest of the network, so that the error at the receiver reaches the sender" (3.Background.tex:315-316). "Messages are learned together with the rest of the network. Sender and receiver use the same weights" (4.Method.tex:1060-1061).
- Problem: The Background retells the thesis's own message design (the sentence "The decentralised controller sends messages in the same way. A message is the sender's own final embedding, and ...") after telling Pham and Bera. The Method says it at line 802 (What a message says is learned ...) and at line 1060 in full. The Related Work (line 134) says again that "each agent's message is its own final vertex embedding".
- Why it matters: Background tells earlier work, Method the design. Background should not carry the design.
- Fix: Home is Method line 1060-1062 for the training and line 802 for what a message holds. In the Background cut line 313-316 from "The decentralised controller sends messages in the same way" to the end, keeping "The thesis takes no memory from them" and one pointer to the Method. In the Method cut line 802-803 to a pointer to the training paragraph. In Related Work keep only the difference ("The communication graph is unweighted and directed, where theirs weighs agents by distance").
- Kind: apply
- Status: applied in part (A276), the Method pointer, Related Work stays

### F10 The well-formed definition and its figure, twice
- Severity: major
- Where: 3.Background.tex:149-165 against D.Warehouses.tex:93-135 (also 4.Implementation.tex:22, F.Horizon.tex:78)
- Quote: "Well-formed MAPD instances with $m=2$ agents. Only (a) is well-formed. (b) has too few non-task endpoints" (the caption, in both files, 3.Background.tex:165 and D.Warehouses.tex:135)
- Problem: The three properties of a well-formed instance and the same figure with the same caption are in the Background and in Appendix D.
- Why it matters: The same figure printed twice in one submission.
- Fix: Home is the Background (A254 made the figure the author's). In Appendix D keep the sentence "A warehouse is well-formed when it passes the Background's three properties" and the generator's guarantee, and cut the enumerated definition and the figure. Option: if Appendix D must stand alone as its own paper (submission format), keep the definition there and drop the figure only. My advice is the first, because the Background is cited from D already.
- Kind: author decision
- Status: applied (A276), Appendix D points to the Background

### F11 How decision time is measured and why it grows, in seven places
- Severity: minor
- Where: 5.ExperimentalSetup.tex:404-405; 5.Results.tex:212-214, :230-235; 4.Implementation.tex:85 and :172-173; 5.Discussion.tex:138-139, :154-156, :175-179; J.Results.tex:492 and :550
- Quote: "Each time is the mean over the five seeds." (5.Results.tex:233 and J.Results.tex:492, same sentence). "Most of a step goes into building the input, not into the network." (5.Discussion.tex:175 and J.Results.tex:550, same sentence)
- Problem: The timing design (the last 1000 of a run of 3000, five seeds) is in Setup (line 405), in the Results (line 230-235) and in Appendix J (line 492-498). The GPU against CPU remark is in the Results (line 213-214), the Implementation (line 172) and the figure caption. "Each agent reads its own window of the same size at every fleet size" is in the Discussion twice (line 138-139 and line 154-156), and in the Implementation (line 85). The sentence on building the input is copied from the Discussion to Appendix J.
- Why it matters: The Results should give findings, and line 230-236 is design.
- Fix: Home for the design is Setup line 404-405. In the Results cut line 230-236 to "These runs measure time only (Setup, Reported measures). Appendix J gives every value." and keep the GPU against CPU sentence. In Appendix J line 492 and 550 replace by pointers. In the Discussion cut line 138-140 (the decentralised window of the same size) because the next section says it at 154-156. In the Implementation keep line 85.
- Kind: apply
- Status: open

### F12 Token Passing sends one agent at a time to a workstation, in five places
- Severity: minor
- Where: 5.ExperimentalSetup.tex:39-40; 4.Implementation.tex:123-125; 5.Discussion.tex:191-198; D.Warehouses.tex:638-642; 3.ProblemFormulation.tex:745-747
- Quote: "Only one Token Passing agent heads for a workstation at a time. Its path ends there, and no other task may then deliver to it." (4.Implementation.tex:123). "because its path ends there and no other task may then deliver to it" (5.Discussion.tex:192).
- Problem: The cause (the path ends at the workstation) is told in the Implementation, the Discussion and Appendix D (line 640, "only one agent heads for a workstation at a time").
- Why it matters: Minor, but it is a mechanism that the Implementation owns.
- Fix: Home is Implementation line 123-125. Discussion line 191-193 keep "Token Passing sends one agent at a time to a workstation (Section impl:reference), so ...". Appendix D line 640-642 replace by a pointer.
- Kind: apply
- Status: open

### F13 The safety stock fix, told in seven places
- Severity: minor
- Where: D.Warehouses.tex:432-436, :612-616, :970-973; E.StorageValues.tex:16-17, :327-337, :356-358, :364-366
- Quote: "Every SKU now keeps the safety stock of the most ordered rank." (E.StorageValues.tex:333). "every SKU keeps the safety stock of the most ordered rank, because the drift takes every SKU to the top and the old size left up to 14 percent of the orders waiting for stock" (E :356-358)
- Problem: Appendix E tells it in the Summary, the body (the check, line 327-337) and the Conclusion (line 356-358, with the reason repeated). Appendix D tells the problem and the fix in the initial run (line 432), the updated run (line 612) and the demand section (line 970). The figure "fewer than 0.3 or 0.4 percent of the lines wait for stock" is given at D :970, E :167, E :338 and E :364.
- Why it matters: The history of the fix is told as a story in two papers, but only the final value matters for the thesis.
- Fix: Home is E line 322-337 (the check and its numbers). D keeps one clause with a pointer at line 432 and :612. In E the Conclusion keeps only the value ("Every SKU keeps the safety stock of the most ordered rank (above)") and drops the reason.
- Kind: author decision (see F15)
- Status: open

### F14 The order stream is told in the Setup and again in Appendix D, word for word
- Severity: major
- Where: 5.ExperimentalSetup.tex:115-119, :135-139, :146-150, :161-163 against D.Warehouses.tex:177, :737-741, :749-752, :762-763
- Quote: "It then draws its lines from that workstation's category, each line a different SKU, by the weights of the category's SKUs scaled to sum to one." (both, Setup :146-148 and D :737-739)
- Problem: Four passages are copies. The order draw (Setup :146 and D :737), the drift ("Every SKU climbs that many places and the most ordered ones drop to the bottom", Setup :138 and D :749), "The orders do not depend on where the stock is" (Setup :161 and D :762), and the docks along the left wall (Setup :118 and D :177). D line 725 even says "The categories and the Zipf weight are those of Chapter Setup" and then tells them.
- Why it matters: The Setup gives the design of the experiment and Appendix D the experiments that set values. A copy in D is design text in an appendix.
- Fix: Home is Setup. In D keep what the sweeps add (the skew and the 80/15/5 comparison, the 8-agent single category) and replace the copies by "as in Chapter Setup, The orders". If Appendix D must read alone (separate paper), keep one summary sentence of the order draw and cut the other three.
- Kind: author decision
- Status: open

### F15 Each appendix paper says its result in the Summary, the Results and the Conclusion
- Severity: major
- Where: F.Horizon.tex:17-19, :75-77 and :155-158; G.Reward.tex:16-31, :135-138 and :150-153; E.StorageValues.tex:13-28 and :347-370; I.Checks.tex:194, :205 and :321; H.Training.tex:16 and :353; D.Warehouses.tex:14-24
- Quote: "The delivery reward, the override penalty and the crowding weight were not swept." (G.Reward.tex:135). "The delivery reward, the override penalty and the crowding weight are set without a test, and every controller trains with the same values." (:150-153)
- Problem: G says four times that the three reward weights are not tested (Summary line 16, 25-26, Results line 135, Conclusion line 150). F gives the stall length (400, 200, 120, 60, "no healthy Token Passing run reaches it") in the Summary, the Method (line 75) and the Conclusion. I says "the service times without the cap average only the tasks that finished, so they understate the delay" at line 194, 205 and 321. H says twice that the learning rate, clipping value and GAE parameter match the PPO paper (line 16 and line 353), and twice that every run uses the same epochs, minibatches and entropy coefficient (line 107 and 220).
- Why it matters: An appendix paper has a Summary and a Conclusion by format (the author's choice), but the middle text then retells the same value a third time.
- Fix: Keep the Summary (question and values the thesis takes) and the Results. Cut the Conclusion to one sentence or drop it where it only repeats. Cut the repeats inside the body (G line 135 or 150, I line 205 or 321, H line 220 or 107, F line 155-157). Decision for the author whether the appendix papers keep a Conclusion at all.
- Kind: author decision
- Status: open

### F16 The Conclusion copies two sentences from the Results word for word
- Severity: minor
- Where: 6.Conclusion.tex:16 and :18 against 5.Results.tex:191 and :205
- Quote: "At 32 agents they serve 0.28 to 0.63 and at 64 agents 0.28 to 0.45." (both). "Under fixed storage the policy with messages serves 0.63 of the work against 0.29 without" (Conclusion :18, Results :205, 0.63 against 0.29)
- Problem: A267 settled that the Conclusion keeps its numbers. These sentences go further, they are the same sentences, including "none keeps up on any test seed" and "the centralised controller serves the most", not a new wording of the answer.
- Why it matters: The reader sees the same sentence twice within a few pages.
- Fix: Keep the direct answer and one number per question in the Conclusion, for example RQ3 "They serve 0.96 to 0.99 of the work at 8 agents, 0.78 to 0.81 at 16 and at most 0.63 at 32 and 0.45 at 64." Drop the second sentence on which controller serves the most and "None keeps up on any seed". RQ4: keep "0.63 against 0.29" and drop the clause "and under congestion-aware storage the two cannot be told apart" only if the next sentence says it (it does, "the effect depends on the storage rule").
- Kind: apply
- Status: open

### F17 The research questions are retold at the head of every Results section
- Severity: minor
- Where: 5.Results.tex:138, :186, :191, :205 against 2.Introduction.tex:69-80
- Quote: "RQ3 asks how the share of work a learned controller serves changes when it is moved from the warehouse size it was trained at to a larger or smaller one." (5.Results.tex:191)
- Problem: Each Results section opens by repeating its research question nearly as the Introduction states it (overlap 0.74 for RQ3 and 0.55 for RQ2).
- Why it matters: A264 chose "Each question section opens with the question in words". The words are the Introduction's own words, so the question is read twice in a row for four questions.
- Fix: Replace each opening by a short form that adds nothing to the Introduction, for example "RQ3, scale. The learned policies serve less the larger the fleet." Keep the full question in the Introduction only.
- Kind: author decision
- Status: open

### F18 The distance label that goes out of range, told in Discussion, Related Work and Appendix I
- Severity: minor
- Where: 5.Discussion.tex:142-145; 5.RelatedWork.tex:160-165; I.Checks.tex:218
- Quote: "The distance label is divided by one fixed number, 50" (5.Discussion.tex:142). "The distance input of their network reaches 4 on the large warehouse and stayed below 0.8 in training" (5.RelatedWork.tex:160-161)
- Problem: The same cause (the scaled distance is not near the range seen in training) is told twice for two tests, the 64-agent warehouse (Discussion) and the large benchmark warehouse (Related Work), and a third time in Appendix I.
- Why it matters: The two numbers differ (the label reaches about 1.7 in the Discussion, 4 in Related Work) because the warehouses differ, which a reader does not know when both are told in the same words. The numbers are a check for 01.
- Fix: Home is Appendix I (subsection "What the large warehouse does to the distance input"). Keep the Discussion paragraph (it explains the scale result) and cut Related Work line 160-165 to one sentence with a pointer to Appendix I.
- Kind: author decision
- Status: open

### F19 The standing-still estimate is defined twice
- Severity: minor
- Where: 3.ProblemFormulation.tex:570-573 against 4.Method.tex:147-149 (and :215)
- Quote: "the standing-still estimate is the average number of steps that picks from shelf $v_{\mathrm{str}}$ stood still" (4.Method.tex:147, almost the PF sentence at :570)
- Problem: The Method repeats the Problem Formulation definition and then at line 215 says "This is the concrete form of the standing-still estimate defined in Section pf:storagerule".
- Why it matters: A definition is stated twice in two chapters, and the Method's version differs by a few words.
- Fix: In the Method cut the sentence at line 147-148 ("Formally, the standing-still estimate ... stood still. It is measured on the picks from the shelf, so it belongs to the pick trip") to "The standing-still estimate (Problem Formulation, The storage rule) is measured on the picks from the shelf, so it belongs to the pick trip."
- Kind: apply
- Status: open

### F20 The three storage rules are described again in the Method
- Severity: nit
- Where: 3.ProblemFormulation.tex:548-553 against 4.Method.tex:141-142 and :190
- Quote: "Demand storage puts the SKUs ordered most often on the shelves with the shortest trip." (PF :550). "Demand storage puts the SKUs that are ordered most on the shelves with the lowest shelf cost" (Method :141)
- Problem: The Problem Formulation names each rule in one line. The Method restates the first lines (demand storage, and fixed storage "gives every SKU a home shelf once at the start", line 190) before it gives the cost.
- Why it matters: Small, but the Method should start from the cost.
- Fix: Open the Method paragraph at "The shelf cost looks only at distance, so it cannot see where agents hold each other up" (line 142) and drop the first sentence. Keep line 190 only if the "once at the start" is new (it is, so keep the clause).
- Kind: apply
- Status: open

### F21 The two-stage training and the long episodes are told in the Setup and the Discussion
- Severity: minor
- Where: 5.ExperimentalSetup.tex:218-226 against 5.Discussion.tex:30-38 and :318-322
- Quote: "The episodes of the second run are longer than an evaluation run, 10 000 steps, so a fleet that falls behind over an evaluation run also falls behind in training" (Setup :222-224). "The 16-agent policies were then trained again on runs of 16 000 steps and chosen on runs of the same length." (Discussion :33-34)
- Problem: The Discussion retells the two stages (2000-step runs, then 16 000) and, at line 321-322, that the 16 000-step episodes are longer than a test run. Both are in the Setup.
- Why it matters: The Discussion should add the effect (0.66 to 0.80, 0.63 to 0.76), not the design.
- Fix: Home is Setup. Discussion line 30-34 cut to "The first policies were trained and chosen on runs of 2000 steps (Setup, Two stages). Training on 16 000 steps raised the served share of every run ...". Discussion line 321-322 ("Training episodes of 16 000 steps, longer than a test run, make this smaller") keep, it is a new point.
- Kind: apply
- Status: open

### F22 The assignment rule told twice inside the Discussion
- Severity: nit
- Where: 5.Discussion.tex:40-43 and :248-250
- Quote: "The assignment rule hands out the oldest task first, to the nearest free agent" (:41-42). "the oldest waiting task to the nearest free agent" (:249)
- Problem: The rule is told in Orders are not seen and in The assignment rule is fixed, both in the same chapter, and in the Problem Formulation and the Method.
- Why it matters: Small.
- Fix: In The assignment rule is fixed (line 248-250) replace the restated rule by "(Section method:assignment)".
- Kind: apply
- Status: open

### F23 The Related Work repeats the Introduction's claim of novelty
- Severity: nit
- Where: 5.RelatedWork.tex:15-17 against 2.Introduction.tex:43-45
- Quote: "the claim of the Introduction that, to our knowledge, no earlier work lets the traffic of robots that react to each other change where stock is kept" (RelatedWork :15-17)
- Problem: The claim is stated in full in the Introduction, and the Related Work opening quotes it again (overlap 0.95). The sentence is also a sentence about the text.
- Why it matters: Meta-commentary and a copy.
- Fix: Old: "Together they are the ground for the claim of the Introduction that, to our knowledge, no earlier work lets the traffic of robots ... change where stock is kept." New: "Together they are the ground for the claim of novelty in the Introduction."
- Kind: apply
- Status: open

### F24 The first contribution is the Abstract's sentence, again in the Introduction and the Conclusion
- Severity: nit
- Where: 1.Abstract.tex:11-13; 2.Introduction.tex:90-93; 6.Conclusion.tex:22
- Quote: "one model in which storage assignment, task assignment and path finding share the same warehouse graph and the same stock" (Abstract :11-13, Introduction :90-91)
- Problem: The contribution is the same sentence in three places. This is by design (Abstract, contribution list, answer), so it is a nit.
- Why it matters: It follows the structure, but the Conclusion could point to the numbered contribution.
- Fix: Conclusion line 22 "The model puts storage assignment, task assignment and path finding on one warehouse graph with one stock, so that one change can be followed through all three" keep. No change needed unless the author wants fewer repeats.
- Kind: author decision
- Status: open

### F25 The cited, tested, set and open labels are defined in Appendix B and again, differently, in Appendix D
- Severity: minor
- Where: B.Parameters.tex:12-17 against D.Warehouses.tex:1013-1016
- Quote: "A value is cited when it is taken from a paper, derived when it follows from other values by a calculation, tested when it is read off a calibration run, and open when none of these holds yet." (B :12-15). "A value is cited when it is taken from a paper, tested when it is read off a calibration run, set when it is a choice of the thesis, and open" (D :1013-1015)
- Problem: Two definitions of the same table column, with different labels (derived in B, set in D).
- Why it matters: A repeat and also a conflict, one source word has two meanings.
- Fix: Define the four or five labels once in Appendix B and let D say "the source labels are those of Appendix B". If D must stand alone, copy the full list (cited, derived, tested, set, open) into both. Also check B for the label set (check 01 or 03).
- Kind: author decision
- Status: open

### F26 The settings of the test runs are told twice at the head of Appendix J
- Severity: nit
- Where: J.Results.tex:23-24 and :30-34
- Quote: "every run plays the test seeds of steps with the first left out" (J :30). "at 16 agents each storage rule is played by the policy trained under it on test seeds of steps with the first left out" (J :23-24)
- Problem: The same setting twice, within eight lines, and again in Setup (line 540) and Discussion (line 358).
- Why it matters: Small.
- Fix: Keep line 23-24 and cut line 30.
- Kind: apply
- Status: open

### F27 The pooled-mean sentence says the same in the Method and in the Discussion
- Severity: nit
- Where: 4.Method.tex:675 and :1033-1035 against 5.Discussion.tex:273-275
- Quote: "The pooled mean says that a part of the warehouse is busy, and not where." (4.Method.tex:675, sentence repeated in 5.Discussion.tex:274)
- Problem: The Discussion copies the Method's reason and then adds "so these controllers use their larger window only as an average".
- Why it matters: The Method gives the reason, the Discussion draws the consequence.
- Fix: In the Discussion write "The pooled mean (Section method:centralised) keeps no place, so these controllers use their larger window only as an average."
- Kind: apply
- Status: open

---

## Checked and kept (not repetition)
A one-clause reminder or a pointer, kept: the lock definition in Results line 115 (pointer to Setup), the keep-up check in Results line 15, the Method pointer "as in the crowding example of the Introduction" (line 144), the Setup's worked examples (they are on numbers the reader has), lost units (PF :598 defines, Setup :352 explains, Results :93 reports, D and J point), the Results and Appendix J tables (summaries of the same runs by design, and Results has fewer rows).

## Not checked
- `3.Background.tex` outside lines 296 to 330 (Background against Method for the controllers and the storage terms, changed in A250 and A251).
- `3.ProblemFormulation.tex` lines 1 to 535 (against the Method for assignment, the pickup rule, conflict resolution) and lines 575 to 655.
- `4.Method.tex` lines 1 to 137, 240 to 310, 320 to 505, 520 to 660, 770 to 795, 812 to 1035 (storage rules ranking, the reward, the network). Only checked against the clusters.
- Appendices `H.Training`, `I.Checks` (except the lines quoted), `J.Results` (except the lines quoted), `D.Warehouses` outside the quoted lines, `E.StorageValues` outside the quoted lines, `A.Notation`.
- `Frontmatter/03terms.tex` and the list of acronyms, which repeat definitions by design.

## Belongs to another check
- F18 (4 against 86 steps for the distance label), the check 01 should confirm the numbers.
- F25 (the label set of Appendix B), check 01 and the definitions auditor.
- The Discussion's numbers without a table (A268 open a), check 01 part B.
- "The thesis does not separate them" (5.Discussion.tex:268) and "the thesis cannot tell" (:275) talk about the text itself, check 08 (language) decides.
