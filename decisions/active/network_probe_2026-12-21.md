# Looking inside the decentralised policy: is it the network or the view?

Note for the author, 2026-12-21. Not thesis text. Nothing here is applied to the thesis.
Script: `scripts/network_probe/probe.py`. Results, summaries and the figure: `results/network_probe/`
(raw per-agent records stay in `~/thesis_runs/network_probe_2026-12-21/`).

## 1. The question

The decentralised controller falls behind and does not scale better. Two explanations were open.
The view is too small for the choice, or the network is too weak to use the view it has.
Memory (LSTM 64) and four message-passing rounds were tried and did not help (one run each). Neither
tells the two explanations apart, so the trained networks were opened instead of trained again.

## 2. What was done

Three decentralised policies at 16 agents, each at its chosen checkpoint (Table `tab:app:checkpoint`):
fixed storage (checkpoint 10, test served share 0.29), demand storage (5, 0.53), congestion-aware
storage (10, 0.80). No messages, no pooling, no memory. The checkpoints are played unchanged. A hook after
the window lookup can take one input away from every window before the network reads it. Nothing in
`slap_mapd_coupling` was edited.

* **Closed loop.** Whole episodes with one input taken away all the time, so the choices change the
  traffic. 4 test seeds, 4000 steps, actions sampled as in every result. The measure is the served share.
  Because 4000 steps is shorter than the 10 000 of the test, the baseline served shares are a little
  different from the table (0.37, 0.60, 0.88). Only the change against the baseline is read.
* **Open loop.** The policy plays as trained. Every 5th step the same windows are read again, with an
  input taken away, and with the gradient on. 3 seeds, 3000 steps. Measures: how often the likeliest move
  changes, the gradient of the log probability of the likeliest move with respect to the vertex features
  (gradient times input, summed by steps from the agent and by feature), and when the agent waits.

## 3. A check that the probe is right

The window is 5 steps. The network has two rounds of message passing and one more step for the move
score, so it can read 3 steps at most. Cutting every vertex beyond 3 steps must change nothing.

* Open loop: no change of the likeliest move, probability shift below 1e-7, for all three policies.
* Closed loop: radius 3 and radius 4 give episodes bit for bit equal to the baseline, for all three.

So the probe takes inputs away the way it says. It also fixes a fact of the design.

**The agent never reads steps 4 and 5 of its window.** Those vertices reach it only through one number,
the crowding signal (the share of the window that is occupied).

A first version of the probe had a bug (illegal slots in the maximum of the softmax, which made the fixed
policy's probabilities NaN). It was found because radius 3 did not give 0 for that policy. The first
output is kept in `~/thesis_runs/network_probe_2026-12-21/first_influence_nan_bug/`. The closed-loop run
does not use that function and was not affected.

## 4. What it shows

Figure: `results/network_probe/network_probe.png`.

### 4.1 Cutting the view (closed loop, change of the served share)

| view | fixed (0.37) | demand (0.60) | congestion-aware (0.88) |
|---|---|---|---|
| 2 steps | +0.08 | -0.03 | -0.18 |
| 1 step | +0.09 | -0.12 | -0.78 |
| 3 steps (full) | 0 | 0 | 0 |

* The best policy needs the third step. Cutting it costs 0.18, and cutting to one step costs 0.78.
* The demand policy gains little from the third step (0.03) and more from the second (0.09).
* **The fixed policy serves more when it is blinded** to one or two steps. It does worse with the view it
  was trained with. Its reading of the farther vertices is worse than not reading them.

### 4.2 Where the choice reads (open loop, share of the gradient)

| steps from the agent | 0 | 1 | 2 | 3 | 4 and 5 |
|---|---|---|---|---|---|
| fixed | 0.12 | 0.37 | 0.39 | 0.12 | 0 |
| demand | 0.10 | 0.40 | 0.37 | 0.13 | 0 |
| congestion-aware | 0.07 | 0.37 | 0.37 | 0.18 | 0 |

The best policy puts the most on the third step. By feature, the direction to the goal takes 35 to 47 per
cent and the goal distance label 14 to 30 per cent. Other agents (the occupied flag) take only 5 to 10 per
cent. The claimed flag takes nothing for all three.

The fixed policy leans most on the distance label (30 per cent against 14 for congestion-aware).

### 4.3 When it waits (open loop)

| | fixed | demand | congestion-aware |
|---|---|---|---|
| share of turns spent waiting | 0.18 | 0.19 | 0.06 |
| waits with no agent within 2 steps and 2+ legal moves | 0.14 | 0.11 | 0.07 |
| waits, goal over 30 steps away | 0.31 | 0.28 | 0.08 |
| waits, goal 0 to 5 steps away | 0.10 | 0.22 | 0.07 |

* The two weaker policies wait often when nothing is near them.
* The fixed policy waits **less** with 3 or more agents within 2 steps (0.15) than with none (0.19). Its
  waiting does not follow the traffic. It follows the distance to the goal.
* The demand policy does wait more in traffic (0.14 with none, 0.29 with 3 or more).
* For the demand policy the 0.22 close to the goal may be legal waiting at a workstation or shelf. That was
  not separated from the rest.

### 4.4 One input taken away all the time (closed loop, change of the served share)

| input removed | fixed | demand | congestion-aware |
|---|---|---|---|
| other agents (occupied, claimed) | -0.36 | -0.58 | -0.85 |
| crowding signal | -0.27 | -0.14 | -0.01 |
| goal (direction and distance) | -0.37 | -0.60 | -0.87 |
| vertex kind | -0.33 | -0.39 | -0.27 |

The crowding signal is the only channel from steps 4 and 5. The two weak policies lean on it. The best does
not.

## 5. What this supports, and what it does not

**Supported.**

1. The window is 5 steps and the network reads 3. This is a fact of the design, proved by the check above.
   Part of the field of view is not seen at all.
2. The farther reading is worth something. The best policy loses 0.18 when it is cut to 2 steps.
3. The weaker policies do not use it well. The fixed policy is better with 1 or 2 steps, and the demand
   policy gains little. Both lean on two coarse signals, the goal distance label and the single crowding
   number, and their waiting follows the goal distance and not the traffic.
4. So the weak policies do not fail because they see too little. They fail with what they have, in the
   sense that more reading does not help them. This points at what was learned and how it was trained more
   than at the view size.

**Not supported, or open.**

* That a wider view would not help. The best policy uses the third step heavily (18 per cent of its
  gradient, 0.18 of served share). That is a reason to expect a fourth step to be used too. The L = 4
  pilot ran on demand storage, the policy that hardly uses the third step. It was the wrong policy to
  show an effect. A run of L = 3 under congestion-aware storage would be the fairer test. It needs
  training, and none was run.
* That the network is wide enough. Width was never changed.
* That the checks explain why the weak policies learned what they did. A different training signal (the
  fixed rule gives different traffic) may be the reason, and this was not tested.

## 6. Limits of the probe

* Taking an input away is off the distribution the network was trained on. A collapse (as when "other
  agents" or the goal is removed) shows dependence, not understanding. The cuts of the view are cleaner, because they only
  remove vertices that the network already treats as absent at the edge of a window.
* One checkpoint per policy, 3 to 4 seeds, episodes of 3000 to 4000 steps (the test is 10 000).
* Gradient share is a local measure. It says what a small change of an input does, not what the policy
  needs.
* "Waits when alone" counts agents within 2 steps by the occupied flag. An agent two steps away behind a
  wall is counted. Waiting at a goal is not separated from other waiting.

## 7. Suggested next steps (none started)

1. **L = 3 under congestion-aware storage**, one run on Kaggle in the 500k setting, compared with the L = 2
   run of the same setting. Tests whether the best policy would use a fourth step.
2. **A policy without the distance label**, or with it capped, trained under fixed storage. The fixed
   policy leans on the label most and waits by goal distance. If it improves, part of the weakness is the
   label.
3. **Width 64 without memory**, as originally planned, to separate weights from memory.
4. **The wait trace** (hypotheses H1 to H5 of the trace work) can now be read against these numbers.
5. Run the same probe on the centralised and section-based arms. Their window is larger, and the pooled
   mean throws away where. The hook works for them as it stands only without the message tables, and the
   policy code differs, so it needs a short check first.

## 8. Where it could go in the thesis

The check of 3 steps (section 3) and the table of 4.1 belong in Appendix H or I, next to the rounds
paragraph, which today says L = 2 was not tuned and no sweep was run. The Discussion paragraph "What the
network can use of what it sees" already says the reach is 3 steps. It could say that the cut was
checked, and that the best policy loses 0.18 without the third step. The Method does not change. Per the
rule, run results stay out of the Method.

## 9. Added the same day: where the lost time goes (closed loop, 4 test seeds, 4000 steps)

Blocked steps per pick, split by why the agent stood still. "Overridden" is a move the policy chose that
conflict resolution turned into a wait. "Chosen" is a wait the policy chose. The split is not in the old
test rows, so these are replays (`*_split.jsonl`).

| | served | blocked | overridden | chosen | override share |
|---|---|---|---|---|---|
| fixed, full view | 0.37 | 80.7 | 51.0 | 29.8 | 0.63 |
| fixed, 2 steps | 0.45 | 48.5 | 24.0 | 24.5 | 0.49 |
| fixed, 1 step | 0.46 | 36.7 | 10.6 | 26.1 | 0.29 |
| demand, full view | 0.60 | 35.8 | 14.9 | 20.9 | 0.42 |
| congestion-aware, full view | 0.88 | 12.7 | 9.0 | 3.7 | 0.71 |

* For the fixed policy most lost time is overridden moves, not waits it chose. Cutting its view lowers the
  overridden time (51 to 24 to 11) and leaves its chosen waits about where they were. So the gain from
  blinding comes from fewer conflicts, not from less waiting. The reason is not known.
* The earlier reading that the weak policies "wait too much" is only half the story. Their chosen waits are
  25 to 30 steps per pick for fixed, but the overridden time is larger.
* Even the best policy loses 9 of its 12.7 blocked steps to overrides.
* A decentralised agent chooses at the same time as the others and cannot see their choice
  (Discussion, conflict resolution). That fits a high override share. It would predict a lower share for the
  centralised arm, which chooses in turn, and for messages. The old rows do not hold the split for those
  arms, so this is not yet checked.

## 10. The three tests of 2026-12-21 (11:20 to 12:20), PC, 4 test seeds, 4000 steps

Files: `results/network_probe/*_cuts.jsonl`, `replay_*.jsonl`. Script: `probe.py ablate --modes ...`,
`replay_split.py`.

**Test 1. Where the lost time goes, by arm (blocked steps per pick, of it overridden by the rule).**

| storage | decentralised | with messages | section-based | centralised |
|---|---|---|---|---|
| fixed | 80.7 (51.0) | 15.3 (8.2) | 13.8 (0.5) | 14.0 (0.0) |
| demand | 35.8 (14.9) | 19.8 (10.8) | 10.8 (0.3) | 19.4 (0.0) |
| congestion-aware | 12.7 (9.0) | 10.9 (7.6) | 9.9 (0.2) | 10.1 (0.0) |

* The centralised and section-based arms choose in turn, with earlier choices masked, so their overridden
  time is near zero by construction. Their zero is not something they learned. It is no evidence that they
  foresee conflicts.
* What does show something is the messages. They keep the choice simultaneous, and still cut the overridden
  time of the fixed policy from 51 to 8, and its blocked time from 81 to 15.
* Under congestion-aware storage all four arms lose about the same (10 to 13 steps). On the 20 test seeds
  the three arms serve 0.80, 0.81 and 0.79 (Table `tab:app:checkpoint`). The same network that fails under
  fixed storage (0.29) is level with the others here. A network that is too weak would be weak under every
  rule. So capacity is not a general explanation. The rule changes the traffic the network has to handle.

**Test 2. The distance label and the goal direction (served share, change against baseline).**

| input removed at every vertex | fixed | demand | congestion-aware |
|---|---|---|---|
| goal distance label only | -0.24 | -0.27 | -0.10 |
| goal direction only (relative distance) | -0.36 | -0.59 | -0.88 |

* The direction is essential. Without it the agents just wait (chosen waits go from 30 to 166 steps per
  pick for fixed).
* The label matters too. For the fixed policy, taking it away raises the overridden time from 51 to 427.
  So the label is not a pure fault of the weak policies. It helps them find where to go.

**Test 3. Which part of the cut view helps the fixed policy.** Only the vertices farther than k steps lose the
input, the nearer ones keep it.

| removed beyond k steps | fixed | demand | congestion-aware |
|---|---|---|---|
| goal information, k = 1 | **+0.22** (4 of 4 seeds) | -0.00 | -0.38 |
| goal information, k = 2 | +0.08 (3 of 4) | +0.01 | -0.07 |
| other agents, k = 1 | -0.32 | -0.53 | -0.85 |
| other agents, k = 2 | -0.12 | -0.17 | -0.37 |

* The gain of the fixed policy comes from goal information at 2 and 3 steps, not from other agents. Its
  overridden time falls from 51 to 13. The policy is led astray by the goal information it reads two and
  three steps out. The reason is not known.
* Other agents at 2 and 3 steps are needed by every policy.
* Caveat. A vertex whose flag is set to zero looks free and at distance 0, which is a false statement and not
  an unknown one. So the "other agents" rows overstate the need, and the "goal" rows are not a clean
  removal. The whole-vertex cut of section 4.1 is the cleaner one (it only hides the vertex). This is the
  limit of a test-time cut that a test with training could remove.

**What the three tests say together.**

1. For fixed and demand storage the decentralised policy loses much of its time to moves the rule overrules.
   Messages remove most of this under fixed storage. The gap is about what the others will do, not about how
   far the agent sees.
2. The fixed policy is also hurt by how it reads goal information two and three steps out.
3. The network is not weak in general, because it is level with the other arms under congestion-aware
   storage.
4. Nothing here says anything yet about scale (32 and 64 agents). The same probe can be run there.

## 11. The same probe at 32 and 64 agents (16-agent policies, 4 test seeds, 4000 steps)

Files: `results/network_probe/scale/`. Warehouses and checkpoints as in the scale test. Seeds better is
in brackets. The 64 agent demand policy has only 2 seeds for two cuts (a crash from a race on the shared
table store, rerun with a smaller set), so read it as a hint.

| change in served share | 32 agents fixed (0.05) | demand (0.35) | congestion-aware (0.57) | 64 agents fixed (0.02) | demand (0.19) | congestion-aware (0.42) |
|---|---|---|---|---|---|---|
| view cut to 1 step | +0.14 (4/4) | -0.14 | -0.56 | +0.04 (4/4) | n/a | -0.41 |
| view cut to 2 steps | +0.01 | -0.02 | -0.14 | +0.00 | +0.07 (2/2) | -0.15 |
| goal information beyond 1 step | +0.11 (4/4) | -0.09 | -0.23 | +0.04 (4/4) | +0.06 (2/2) | -0.18 |
| other agents beyond 2 steps | -0.00 | -0.01 | -0.36 | +0.00 | n/a | -0.15 |

* The fixed policy gains from a smaller view at every size, but it serves almost nothing at 32 and 64
  agents, so the gain is small in absolute terms.
* The congestion-aware policy keeps needing its full view and other agents at 2 and 3 steps, at every size.
* The demand policy at 64 agents also gains from the cuts (2 seeds each).
* Nothing here supports "seeing less helps in a big warehouse". The policy that serves the most needs the
  most.

**Messages against no messages at scale** (served share, blocked steps per pick, of it overridden).
Blocked per pick is over completed picks only, so it is unreliable when almost nothing is served.

| | 16 agents | 32 agents | 64 agents |
|---|---|---|---|
| fixed, decentralised | 0.37, 80.7 (51.0) | 0.05, 49.4 (17.1) | 0.02, 47.5 (24.8) |
| fixed, messages | 0.84, 15.3 (8.2) | 0.41, 98.5 (38.7) | 0.14, 246.1 (18.7) |
| demand, decentralised | 0.60, 35.8 (14.9) | 0.35, 70.7 (17.9) | 0.19, 146.5 (24.3) |
| demand, messages | 0.78, 19.8 (10.8) | 0.41, 34.5 (14.7) | 0.30, 42.8 (12.1) |
| congestion-aware, decentralised | 0.88, 12.7 (9.0) | 0.57, 26.0 (15.7) | 0.42, 30.0 (12.3) |
| congestion-aware, messages | 0.88, 10.9 (7.6) | 0.58, 19.6 (10.6) | 0.38, 42.3 (10.9) |

* Messages keep a large gain at 32 and 64 agents under fixed and demand storage (0.05 to 0.41, 0.02 to
  0.14, 0.35 to 0.41, 0.19 to 0.30). They add nothing under congestion-aware storage.
* At 64 agents the lost time is mostly waits the policy chose and not overridden moves (fixed with
  messages, 19 of 246 steps overridden). So the conflict explanation covers the 16 agent gap and part of
  the larger fleets. What the policy waits for at scale is not known.

## 12. What to do with the results (proposals, nothing applied)

### 12.1 What the thesis can now say, and what it cannot

Can say:
* The window is five steps and the choice can depend on three. Checked, exact.
* At 16 agents under fixed and demand storage, much of the decentralised policy's lost time is moves the
  conflict rule overturned (63 and 42 per cent of its blocked time). Messages remove most of it under
  fixed storage. The centralised and section-based arms have almost none by construction.
* The same network is level with the others under congestion-aware storage (0.80, 0.81, 0.79, 20 test
  seeds), so capacity is not a general cause of the gap.
* The policy that serves the most (congestion-aware) needs its third step and the other agents at two and
  three steps, at 16, 32 and 64 agents.

Cannot say:
* That a wider view would not help. It was not tested. A reach of five steps was tried once under demand
  storage and did not do better, but that policy hardly uses the third step.
* That seeing less helps. Only the fixed policy gains, and it serves almost nothing at 32 and 64 agents.
* Why the policies wait at 64 agents. At that size most lost time is chosen waits, not overridden moves.
* That the network is wide enough. Width was never changed.

### 12.2 Where it goes in the thesis

| Where | Change | Evidence |
|---|---|---|
| Discussion, Limitations, "What the network can use of what it sees" | Say window and reach apart, say it was checked, give the 0.18, say the reach test was run once on the wrong policy. Draft text is in the chat of 2026-12-21. | sections 3 and 4.1 |
| Discussion, "Waits of one agent" | The last sentence says why agents wait "was not traced". Replace with the split: most lost time of the fixed policy is overridden moves, and the share is lower with messages. | section 9, 10 |
| Discussion, Scale and messages, "Messages" | "Why this happens was not tested" becomes a test. Messages cut the overridden time of the fixed policy from 51 to 8 steps per pick. | section 10 |
| Same paragraph, last sentences | "A network that is too simple may also be why messages add nothing there" can be answered. The same network is level with the others under congestion-aware storage. | section 10 |
| Discussion, "The network was set once" | Add that width was not changed and that one memory run (worse) and one L = 4 run (worse) were tried. | the runs |
| Appendix I (Checks) | One new table set: the 3-step check, the view cuts at 16, 32 and 64 agents, the override split by arm. Source `results/network_probe/`. | sections 3 to 11 |
| Appendix H, rounds paragraph | Replace the last sentence with the L = 4 result (131 against 165 tasks per episode, one run). | section 7 of the readout note |

Rules to keep. Results go in the appendix, not the Method. Token Passing stays a yardstick and is not
raised. The new text follows the style rules (no dashes, no colons joining clauses, short sentences).

### 12.3 What the penalty runs decide

* Penalty 2.0 against the penalty 0.5 control and the old baseline, fixed storage on Kaggle and demand
  storage on Colab.
* If the overridden time falls with 2.0, the gap at 16 agents is partly a weak training signal. It goes in
  the appendix as a test. The main results are not retrained, because there is no time and the reward
  values are fixed in the Setup.
* If it does not fall, the gap is about information, which fits the messages result.
* Either way the note and the Discussion say it was one run per setting.

### 12.4 What waits until after hand-in

* The reason for the chosen waits at 64 agents (trace the waits, read them against the distance label).
* A fourth step of reach under congestion-aware storage.
* Width 64, a pooling that keeps place, a signal for the neighbours' intended moves.

### 12.5 Order

1. Now to 23 December. Penalty runs and the 20-seed repeat finish. Read them.
2. 23 to 24 December. Draft the Discussion and Appendix I text and show it for approval.
3. 24 to 28 December. Apply the approved text, build, check numbers, update GAPS.md with new A tags.
4. 29 December. Cut-off for the learned storage run. If it has not learned, it goes in the Discussion as it
   stands.
5. Hand-in 5 January.
