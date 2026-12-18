# Setup rewrite, pass 1 (A265 draft, nothing applied)

Draft: `thesis/Chapters/5.ExperimentalSetup_tmp.tex`, diff PDF `thesis/pdf/5.ExperimentalSetup_diff.pdf`.

## The mapping of the questions to comparisons is cut from the setup (author, 2026-12-17)

Reason given by the author: it does not belong in the experimental setup. The Results states findings per question, the Discussion says how or how not each question was answered, the Conclusion answers it directly. The setup keeps the design only.
Where its content went. The rule for which runs are compared on service time and which on served share is in The keep-up check and The gain test. The percentage form is in The gain test. Which factor serves which question is in the Factors table. The Token Passing sentence on larger sizes moved to Run plan (the half "at the other sizes" is added). The sentence that no gain is formed at the other sizes is now the reason in The gain test. The decision time up to 128 agents beside RQ3 is told in What it costs of the Results. Original text, word for word:

```latex
\paragraph{Mapping questions to comparisons.} Each research question % [A150]
compares runs that differ in one factor. Where both runs keep up, the % [A150]
comparison is the gain test of \nref{eq:rqformal}. Where a fleet falls % [A150]
behind, it is compared on its served share. RQ1 compares fixed and demand % [A150]
storage under each
controller. It asks how large that gain is and how it differs between controllers, read as a percentage of service time under fixed storage (\nref{eq:relgain}). % [A51] [A245]
RQ2 compares congestion-aware storage with demand storage at the % [A42] [A84] [A148]
load, paired by seed. For Token Passing the difference is in service % [A148]
time, as a percentage of service time under fixed storage as in % [A148]
\nref{eq:relgain}. For a fleet that falls behind it is in served share. % [A148]
Crowding and standing-still time are read alongside. RQ3 plays the learned % [A148] [A150] [A154]
controllers at larger and at smaller sizes than the one they trained at, as set out under Factors, so no gain is formed for them there. Their result is how the % [A150] [A154] [A179]
served share changes, and the keep-up check says whether they fall behind. Token % [A154] [A245]
Passing plays the same warehouses under every storage rule. It sets the % [A154]
load at each size and shows that each warehouse can be served, and its % [A154]
gain is reported as that check, not as an answer to RQ3. Decision time is % [A154]
measured in its own runs, up to 128 agents, and is reported as a cost % [A150] [A154]
beside RQ3, not as part of it. RQ4 compares the decentralised controller with and without % [A33] [A150]
messages, on the served share and under each storage rule. % [A245]
```

## Other changes of pass 1

The order of the sections is the old one, except that The load comes before The starting stock (one section), Stalls and Locks moved to What is measured, the table of measures opens What is measured, and Measuring a condition opens How a condition is judged. One repeat is cut (the load sweep of Token Passing in Run plan, told in The load). Long paragraphs are split. The opening roadmap lists the sections in the new order.

## The hypotheses are cut (author, 2026-12-17)

Reason given by the author: a thesis with research questions does not need hypotheses, and the chain Results, Discussion retelling them, Conclusion repeated the same findings three times. The section What was expected is cut from the setup, the Factors table loses its column Research question, and the Discussion section What was expected and what was found is cut. The Results opening no longer says that the Discussion checks the expectations.
What was unique in them and where it went. The two opposite reasons for the centralised controller (sees every agent, but the shared reward makes learning noisier) are a paragraph The controllers in the first Discussion section. The size of the window of the decentralised controller against the centralised one at 32 and 64 agents is in the same paragraph. The statement that the load assumed every controller could keep up, and does not hold for the learned controllers at 16 agents, is one sentence in the Discussion paragraph on the warehouses and the load. The explanation that Token Passing plans ahead and waits its turn is in the congestion-aware section. The reasons of the hypotheses for RQ2 and RQ3 are told in the congestion-aware section and in the setup (the same floor space per agent). The earlier test that switches messages off (Pham and Bera, 4 to 11 points) is already in Relation to earlier work. The SePar remark is in Related Work and Future work.

### Setup, the section as it was

```latex
\section{What was expected} % [A187] new subsection, the paragraphs keep their text
\paragraph{Hypotheses.} For RQ1, demand storage should shorten service time % [A164] moved from the Introduction, Expected outcome
under every controller, because the most ordered stock then sits closer to the
workstations and trips get shorter. The gain may differ between controllers,
for two opposite reasons. The centralised controller sees where every agent is
going, and can keep them out of each other's way when storage pulls traffic
towards the same shelves. That points to the largest gain. But the agents it
decides for share one reward, so each decision is judged by an average, which
makes learning noisier and points to a smaller gain. The expectation was the
first. The learned controllers should keep up at the load and come close
to Token Passing. This is not certain, because \citet{zhao2025separ} found, with their method SePar, that
a learned policy in warehouse maps also needs to copy a
planner.

For RQ2, closing the loop should change little for a fleet that keeps up, at
the load, where the aisles are rarely full. A fleet that falls behind
loses time to agents standing still, so closing the loop should let it serve more of
the arriving work, though longer trips to shelves further away may eat part of
that.

For RQ3, the served share should stay about the same at the other sizes as at 16 agents. Every size gives each agent the same space and aisles of the same % [A245]
depth, so a larger fleet does not by itself mean more crowding per agent. The decentralised % [A179]
controller should be the first to fall behind as the fleet grows, because each
agent decides alone and runs into more conflicts.

For RQ4, messages should help the decentralised controller clear crowding near
it and serve more of the work, because an agent then hears about crowding beyond what % [A245]
it sees. They should do so under every storage rule. The effect may be small.
In the earlier test that switches messages off, on an $80\times 80$ grid with 4 to 64 agents,
success fell by 4 to 11 points~\citep{pham2024optimizingcrowdawaremultiagentpath}.
Size is not varied for RQ4, so nothing is predicted for how messages help as
the warehouse grows.
```

### Discussion, the part that was cut

```latex
\section{What was expected and what was found} % [A187] new subsection, the paragraphs keep their text
\paragraph{What was expected.} Some of the % [A98] [A99] [A164]
hypotheses of Chapter~\ref{sec:exp:setup} held and some did not. Demand storage
did shorten orders, through shorter trips, as predicted. The learned
controllers did not keep up at 16 agents and did not come close to Token
Passing. Whether the centralised controller gains the most could not be % [A110] [A149]
tested, because no learned controller keeps up. A % [A125] [A149] [A179]
possible reason is the one given in the Method (Section~\ref{sec:method:centralised}, The centralised controller). % [A179] [A218] label of the subsubsection
Closing the loop changed little for Token Passing, as predicted, because its
agents rarely stand still. Token Passing plans each path ahead, and an agent waits its turn as part of the plan. The learned controllers trained under the rule served % [A148] [A264] the sentence on how Token Passing plans moved here from the Results (Closing the loop), the explanation of the result
more, but the rise cannot be put down to the rule alone. % [A148]
Messages helped the decentralised controller under fixed and demand % [A102] [A152]
storage, but not under every rule as predicted. Under congestion-aware % [A152]
storage it served about the same with and without them. % [A152] [A179]
The gain of demand storage held for Token Passing at every fleet size, as % [A142] [A150]
expected, though it was smaller at 64 agents. The % [A150] [A142] [A179]
prediction that the decentralised controller falls behind first holds % [A150]
only in part. % [A150] [A179]

The decentralised controller reads a % [A142] [A150] [A179]
window of the same size at every fleet, so its input looks the same in a % [A142] [A150]
larger warehouse. Even so it serves less than the centralised controller at 32 and 64 agents (Chapter~\ref{sec:exp:results}). % [A150] [A179]

\paragraph{The load.} The load assumed that every controller could % [A96] [A99]
keep up. The assumption held for Token Passing, and at 16 % [A111] [A179]
agents it did not hold for the learned controllers.
```
