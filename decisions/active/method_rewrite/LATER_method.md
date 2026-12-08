# Method rewrite, items logged for later

Items the author asked to log, not to do now. Newest at the bottom.

## 2026-12-07 Weight of standing still in a pick

- **What.** The Method says the weight β of congestion-aware storage is a placement weight. The code adds the steps
  stood still to a pick with no weight at all (`environment/multi_agent_env.py`, distance plus standing still, no
  `congestion_weight`). So β = 0 removes standing still from the placement only, and a pick under congestion-aware
  storage always adds it with weight 1.
- **Why it matters.** The author's reading of β is a switch, 1 uses standing still and 0 does not, so that others can
  study whether the weight should change. That holds only for the placement while the pick weight is fixed.
- **Options.** (a) keep the code and the text as they are, the pick weight is not a parameter. (b) make the pick use
  the same β, a change in `slap-mapd-coupling` (issue first, not a PR), and then the Method table says
  `d_G(v,g) + β ω̂_t(v)`. Option (b) needs a rerun to be a valid comparison, so it is a thesis decision first.
- **Where it stands in the text.** `4.Method_new.tex` (Storage rules, the sentence after `eq:storagegreedy`, and the
  sentence after the table), `5.Discussion.tex` ("The congestion weight is not tuned"), `5.Experiments.tex`
  (Factors, β = 1). Logged in `GAPS.md` under [A197].
- **Decision.** None yet, the author said "log it for later".

## 2026-12-07 Three open items of the network section (parked, not decided)

- **Pham et al. reason for crowding (L066).** Dropped from part 2. Proposed: one clause back in the crowding paragraph (route around a crowd before an agent gets stuck in it).
- **Closing sentence of part 2** (the other controllers read a wider window, same target and crowding). Proposed: keep, part 3 does not repeat it.
- **Communication graph and the decentralised policy.** Proposed: the communication graph goes to the part on how information passes, the policy equation stays in the controllers section.
- Also parked: the figure `fig:network` has $f(v,t)$, $h_v^{(L)}$, $z_i$ on its arrows and the text does not define them before the figure.
