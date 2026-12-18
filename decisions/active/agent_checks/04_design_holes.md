# Check 4, problems and holes in the design

## When to run

Fourth. It decides what the thesis can claim, so run it before the claims are checked and before the wording is fixed.

## What this check analyses and why

Whether the model, the method and the experiment together can answer the questions asked. A hole in the design is not a wording problem, it is a place where the study cannot support a claim or contradicts itself. Finding it now means the thesis can state it honestly or close it.

## Scope

Introduction (questions), Problem Formulation, Method, Implementation, Experimental Setup, Results, Discussion, and the appendices that justify values. Use the code where a design choice depends on it.

## Method

1. For each research question, ask whether the design can answer it as asked. Look for questions that the data cannot reach (for example a gain that needs controllers that keep up when none does), a comparison that changes more than one thing, a baseline that is missing, a measure that cannot separate the effect from a cause.
2. Check the chain objective, measure, reward, training. Does the reward push the policy toward the measure that is reported? Where do they disagree and what does the thesis say about it?
3. Check the fairness of the comparison: the load and the warehouses set from Token Passing, task assignment (Token Passing picks its own tasks, the learned controllers use a fixed rule), conflict resolution (centralised agents are never overridden), the information each controller has.
4. Check model assumptions that can change the result: deterministic moves, no handling time, one drop point per workstation, stock that never moves, independent SKUs, the generator's layouts, locks.
5. Check contradictions between chapters or between a chapter and an appendix about what was done.
6. Ask what an expert in lifelong MAPD and in warehouse storage would say is missing: a baseline, an ablation, a sensitivity run, a control.
7. For each hole, state the consequence for the claims, the cheapest fix (a sentence that states the limit, a re-labelled result, an extra run, a model change), and what the fix costs.

## Output

Report as in the common rules. Mark each finding Kind: apply (a text fix is enough), author decision, or needs data. Add one line per research question before the findings: answerable as asked, answerable in part, not answerable, with the reason. Name the report `04_design_holes`.
