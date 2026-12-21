# The decentralised agents keep asking for vertices they do not get

Note for the author, 2026-12-21. Not thesis text. Nothing here is applied to the thesis.
Figure: `results/network_probe/conflict_issue.png` (source `fig_conflict_issue.py`).
Data: `results/network_probe/` and the training logs in `~/thesis_runs/training/fleet_16/`.
Companion note: `network_probe_2026-12-21.md`.

## 1. The issue in plain words

At 16 agents, under fixed and demand storage, the decentralised policy loses most of its time to moves
that conflict resolution turns into waits. An agent chooses to move, another agent chose the same vertex,
the rule lets one of them go and the other waits. The one that waits has made no progress and pays more
than if it had chosen to wait.

Three facts make this hard to learn.

1. **Everyone chooses at the same time.** An agent does not see what the others chose.
2. **The one who loses is decided by a hidden ranking.** The ranking is random, fixed for the run, and it
   is not in the observation (checked, `environment/observation.py` has no rank). So even a clash that
   is certain to happen is a coin toss to the agent.
3. **The agent only learns from the loss.** A loss costs 0.7 for a step (0.2 for standing still and 0.5
   for being overridden). Nothing says which vertex or which neighbour caused it.

Van Knippenberg et al. end the episode at a collision. The signal is large and it arrives with the whole
episode lost. Here no collision ever happens, because the rule removes it first. The price is that the
signal is small and the agent can keep trying.

## 2. Why an agent keeps trying (the arithmetic)

Per step, for an agent that is serving a task, from `environment/reward_function.py`:

| | what happens | reward |
|---|---|---|
| the move goes through | one step closer (+1 from the progress term), move cost 0.1 | +0.9 |
| the move is overturned | no progress, wait cost 0.2, override cost 0.5 | -0.7 |
| the agent chooses to wait | wait cost 0.2 | -0.2 |

Call p the chance that a move goes through. Trying beats waiting when
0.9 p - 0.7 (1 - p) > -0.2, which is p > 0.31.

So with the penalty at 0.5 an agent should push into a vertex even when it expects to lose two times out
of three. With the penalty at 2.0 the break-even is p > 0.65. It would try only when it is fairly sure.
At a 50/50 clash (two agents, random ranking) the first rule says push (+0.1) and the second says give way
(-0.65 against -0.2). Middle panel of the figure.

Assumptions. Progress of one step on the shortest path, discount close to one, the agent serves a task
(a free agent pays no wait cost). The 0.5 is "set, not tested" (Appendix B, row for the reward weights).

## 3. What the existing logs already show

Training logs of the first-stage runs (500k steps). The overturned share of agent steps, first fifth of
training against last fifth:

| run | overturned, first fifth | last fifth | standing still, first | last |
|---|---|---|---|---|
| decentralised, fixed | 0.14 | 0.12 | 0.47 | 0.35 |
| decentralised, demand | 0.14 | 0.10 | 0.48 | 0.34 |
| decentralised, congestion-aware | 0.13 | 0.16 | 0.38 | 0.29 |

For the long runs (the policies used in the results) it does not fall at all: 0.11 to 0.18 for fixed, 0.11
to 0.15 for demand. Right panel of the figure.

What this says. The policies learn to stand still less. They learn to deliver. They do not learn to be
overturned less. The overturned share sits at 10 to 18 per cent of agent steps for the whole of training.
That is what the arithmetic predicts for a policy that cannot tell which moves will clash.

At test time, over the finished policies, the fixed policy loses 51 of its 81 blocked steps per pick this
way. Messages cut it to 8. The centralised and section-based arms have near zero by construction, since
earlier choices are masked (so their zero is not evidence of foresight).

## 4. Two explanations, and the test that tells them apart

* **A. The penalty is too small.** The agent could tell which moves will clash but the 0.5 does not make
  it worth giving way.
* **B. The agent cannot tell.** It does not see the others' choices or the ranking, so the best it can do is
  push on average. A larger penalty then only teaches it to give way everywhere.

The running tests (Kaggle fixed storage, Colab demand storage, each with a penalty 0.5 control) change the
penalty from 0.5 to 2.0. What each explanation predicts, read on the overturned share of blocked time, the
chosen waits, and the served share:

| result of penalty 2.0 against the control | reading |
|---|---|
| overturned time falls a lot, chosen waits barely rise, served share rises | **A**. The signal was too weak. |
| overturned time falls, chosen waits rise by about as much, served share flat or lower | **B**. The agent gives way blindly. |
| overturned time does not fall | neither. The agent does not respond to the signal at all, and the cause is elsewhere (training length, credit). |

Messages give a second view of B. They tell an agent what its neighbours read. With them the overturned
time falls from 51 to 8 and the served share rises from 0.37 to 0.84 (fixed storage, 16 agents, same
seeds). A fall that comes with a rise in service is what a missing-information cause predicts.

The training logs also say what the first outcome would look like inside training. If the penalty is the
cause, the overturned share should fall during training with 2.0 and not with 0.5. Both runs write it
(`override_rate` in the progress file).

## 5. How to present it so it does not appear from nowhere

Build the argument in steps, each with its own evidence, so a reader can check each one.

1. **Observation.** At 16 agents, under fixed and demand storage, the decentralised policy has a long
   standing-still time. (Existing result.)
2. **Where the time goes.** Most of it is moves the rule overturned, not waits the agent chose. A new
   split of the blocked time (table in the probe note, section 10). The split is measured, so it is not an
   interpretation.
3. **Why it is not the network.** The same network is level with the other arms under congestion-aware
   storage (0.80, 0.81, 0.79 on 20 seeds). A weak network would be weak there too.
4. **A mechanism with numbers.** The reward arithmetic of section 2. It is from the reward definition, so a
   reader can recompute it.
5. **A check in the training logs.** The overturned share is flat during training while the standing-still
   share falls. The policies learned to move and not to avoid.
6. **A direct test of the cause.** Raise the penalty and read the three results of section 4. Whatever
   comes out, it says something.
7. **A comparison from the literature.** Van Knippenberg et al. end the episode at a collision, which is a
   much stronger signal. The thesis already says there is no collision penalty here and why (Method, "What
   a step costs").

A draft sentence for the Discussion, to be shown to the author before use:

> At 16 agents under fixed and demand storage, most of the time the decentralised agents lose is spent on
> moves that conflict resolution turns into waits, 51 of 81 steps per pick under fixed storage. The share
> of overturned moves does not fall during training, although the time spent standing still does. With
> the weight of 0.5 on an overturned move, pushing into a contested vertex pays when the agent expects to
> get through one time in three. The weight was set and not tested. Raising it to 2.0 [result]. Messages,
> which tell an agent what its neighbours read, cut the overturned time to 8 steps per pick.

What not to write.
* That the penalty is the cause before the test is read.
* That conflict resolution is wrong. It is a fixed rule of the environment, kept so that no collision ever
  happens (Discussion, conflict resolution, the two alternatives).
* That the centralised arms are better at avoiding clashes. They never clash.

## 6. Where it goes

* Method, "What a step costs": nothing new. The reason for the override cost is already there.
* Discussion, "Waits of one agent" and "Messages": the split and the sentence above.
* Appendix H or I: the split table, the training-log table, the arithmetic (one short paragraph), and the
  penalty test table once it is in.
* Do not change the reward values of the main results.

## 7. What to do if the result is A

Raising the penalty is a model change, so it cannot go into the main results now. It goes in the appendix as
a test, and in the Discussion and Conclusion as "a likely cheap fix, tested once". A real fix would be to
tune the override weight (and to log the overturned share as a standard training diagnostic) and to retrain
the arms. That is future work.

## 8. Still to add to this note

* The Kaggle result (fixed storage, 2.0 against 0.5 control and the old baseline).
* The Colab result (demand storage, 2.0 against its 0.5 control).
* One panel in the figure for the overturned share during training with 2.0 against 0.5.

## 9. What the literature uses, and what is normal to test

Read in `papers/` this session (PRIMAL, `1809.03531v3.pdf`, Table I and the reward text; van Knippenberg
et al., `knippenberg21a.pdf`, Table 1).

| | move | wait or stay off goal | collision | collision also ends the episode |
|---|---|---|---|---|
| PRIMAL (Sartoretti et al. 2019) | -0.3 | -0.5 | -2.0 | no (agents act in random order and can still collide) |
| van Knippenberg et al. (2021) | -0.1 | -0.2 | -2.0 | yes |
| this thesis | -0.1 (and +1 progress) | -0.2 | override cost 0.5 on top of the wait cost | no collision ever happens |

Both papers use a collision cost of 2.0. That is the value the penalty test uses, so the run that is
going is the normal one.

The same break-even as in section 2, written for the literature rewards (trying beats waiting when the
chance of getting through is above the value):

* PRIMAL: -0.3 p - 2 (1 - p) > -0.5, so p > 0.88.
* van Knippenberg: -0.1 p - 2 (1 - p) > -0.2, so p > 0.95 (and a collision also ends the episode).
* This thesis, penalty 0.5: p > 0.31. Penalty 2.0: p > 0.65.

In the literature rewards an agent pushes in only when it is almost sure. Here it pushes at one chance in
three. The difference is mostly the progress term, which pays +1 for every step closer to the goal and so
makes a successful move worth +0.9. This is a reason for the thesis to give for the penalty test and a
reason not to read the 0.5 as a copy of the literature.

What is normal to do.

1. A sensitivity sweep over the weight, three or four values, the same budget, at least a control run. The
   weight was "set, not tested" (Appendix B). A sweep of 0.5, 1.0, 2.0 and perhaps 4.0 would show a trend, and
   a trend is better evidence than one pair of runs.
2. Read the break-even for each value, so the sweep has a reason for its values and not only a range.
3. Read three things for each value, the overturned share, the standing-still share and the served share,
   so freezing shows up if it happens.
4. Several training seeds, since one run per setting is the weakest part. (Not possible before hand-in.
   Say so as a limit.)
