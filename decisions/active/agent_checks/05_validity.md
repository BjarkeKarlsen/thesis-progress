# Check 5, validity

## When to run

Fifth, after the design holes are known. The claims are then softened or defended against the threats this check finds.

## What this check analyses and why

Whether the conclusions follow from what was done. An examiner will test the claims against how the experiments were set up. This check finds the places where the evidence is weaker than the wording, and threats the thesis does not mention.

## Scope

Experimental Setup, Results, Discussion (Limitations), Conclusion, the Abstract and the Introduction (the claims), and the appendices that set values (`D`, `E`, `F`, `H`, `I`, `J`).

## Method

1. Claims register. List every claim in the Abstract, the Introduction (contributions and questions), the Results and the Conclusion, with `file:line`.
2. For each claim, assess the four kinds of validity and name the evidence:
   - Internal: confounding. Examples to test: one training run per policy, the rule and the training run changing together, three controller differences at once, pairing by seed, the order of events, the checkpoint choice.
   - Construct: do the measures (order service time, served share, keep-up check, standing-still time, crowding, locks) measure what the claim says?
   - Statistical: 20 test seeds, paired differences, 95 per cent intervals, the t-test assumptions, many intervals with no correction, a threshold (0.9) that decides which test applies, checkpoint selection on 5 validation seeds.
   - External: generated warehouses of one family, one load set from Token Passing, four sizes, policies trained at one size, the simulator assumptions of the Problem Formulation.
3. Leakage and independence. Check from the setup and the appendices whether any value was set or tuned on test seeds, whether training, validation and test seeds are disjoint, and whether the load and storage values were set on seeds that are also in the test.
4. Language against evidence. Find claims worded stronger than the evidence (shows, proves, establishes, outperforms, robust) and sentences that hide a limit.
5. Threats check. For each threat in the Discussion (Limitations) say whether it is real, whether its size is stated, and whether a consequence for a specific claim is stated. List threats that are missing.

## Output

Report as in the common rules. Add a validity register before the findings: one line per threat with type, affected claim, evidence, severity. Each finding proposes either a text fix (soften the claim, state the limit) or the cheapest experiment that would close the threat, and marks which it is. Name the report `05_validity`.
