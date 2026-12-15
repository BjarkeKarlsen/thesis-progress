# Our network against the GNN design space (You, Ying and Leskovec)

Note for the author, 2026-12-14. Not thesis text. Source: `thesis-progress/papers/2011.08843v2.pdf`
(cited in the thesis as `you2020designspace`). The thesis uses the paper only as a guide for how to
draw and set out the parts of the network, not to compare against it. This note is where the
comparison lives.

## What the paper is, and why its findings are only hints

The paper trains many graph networks on 32 supervised tasks (node or graph classification on fixed
graphs, scored by validation accuracy) and ranks each design choice by how often it wins. Our
network is trained by PPO, shares its weights across agents, reads a small window around each agent
and is scored by service time. So a finding of the paper tells us what is worth a look. It does not
tell us what is best for the warehouse. Every "paper finds" below is from the paper, every "my
reasoning" is mine and untested.

## The differences, choice by choice

| Choice | Our network | The paper's options | What the paper finds | Matters for us? |
|---|---|---|---|---|
| Batch normalisation | none | yes or no | yes is generally helpful | Probably not. My reasoning: in PPO the data changes as the policy changes, so the running averages of batch normalisation are a known source of trouble. Not tested. |
| Dropout | none | none, 0.3, 0.6 | dropout is usually not effective | No. We agree with the paper. |
| Activation | ReLU | ReLU, PReLU, Swish | PReLU clearly stands out | Small. Cheap to try, but only by retraining. |
| Aggregation | mean over neighbours | mean, max, sum | sum is best, and the most expressive in theory | Possibly. See problem 1. |
| Layer connectivity | stack, the own vector joins each update | stack, skip-sum, skip-cat | skip connections are generally favourable | Low at two rounds. The own vector already goes into every update. |
| Pre-process layers | none | 1, 2, 3 | task specific | Low. |
| Message-passing layers | 2 rounds | 2, 4, 6, 8 | no best number, task specific | Tied to the window. The halo must be at least as wide as the rounds (Method). |
| Post-process layers | heads, one hidden layer of 32 | 1, 2, 3 | task specific | Low. |
| Width | 32 in the rounds and the heads | 256 in the paper's budget, adjusted per design | not a studied dimension | See problem 2. |
| Learning rate, batch size, epochs, optimiser | 0.0003, minibatch 128, 5 epochs | 0.1 to 0.001, 16 to 64, 100 to 400 epochs, SGD or Adam | batch 32, rate 0.01, Adam, more epochs | No. These are supervised values. Ours are the PPO values of Schulman et al., cited in Appendix B. The optimiser is not named in the code I read, probably the RLlib default, not verified. |

## Problems I see for our network

1. **The mean hides how many neighbours there are.** A vertex with two neighbours and one with four
   give a mean of the same size, so the network cannot count the agents round a vertex, only the
   share. The paper finds sum best because it can count. In a warehouse, aisle positions and
   junctions have different numbers of neighbours, so the count could matter. The crowding number in
   the agent vector partly covers this. My reasoning, untested.
2. **Width 32 is small and shared by every controller.** The encoder has 6 112 weights and the whole
   network 10 000 to 14 600. The centralised controller reads the whole warehouse through the same
   width. Appendix B says the width is "open, not tuned". A reader can ask why not. This is the most
   likely question about the network.
3. **Nothing in the network was searched.** The thesis sets each choice once. That is honest and
   already said in Appendix B for the sizes. The Discussion could name it as a limit, with the paper
   as the reason a search could change results. Not checked where the Discussion says it now.
4. **The paper's training values do not transfer.** Not a problem for us, only a trap if a reader
   compares the two tables.
5. **The paper's task space suggests which of its findings apply.** Our use is node-level, a score
   for each vertex a move leads to, on small windows of one graph. The paper's node-level tasks on
   real graphs favoured different choices from its graph-level tasks, so only its node-level
   results are relevant.

## What the thesis text does with this

Nothing of the comparison goes into the Implementation. The Implementation network part shows the
parts and their sizes, drawn the way the paper draws a graph network (one layer taken out of its
stack, with sizes on the arrows), and says the choices were set once and not tuned. The Method
already draws one round the same way (`fig:networkstack`) and credits the paper there.
