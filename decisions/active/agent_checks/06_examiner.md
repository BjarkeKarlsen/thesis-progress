# Check 6, the examiner

## When to run

Sixth, once the claims are settled, to find what is still unanswered.

## What this check analyses and why

What a critical examiner at a Danish master's defence would ask, and whether the thesis already answers it. Questions the thesis cannot answer are the real weaknesses. This check lists them so the text can answer them or the author can prepare.

## Scope

The whole thesis, the Abstract to the appendices.

## Method

1. Read the thesis as an examiner who knows reinforcement learning, graph neural networks, multi-agent path finding and warehouse storage assignment.
2. Write the 40 hardest questions, grouped: motivation and novelty, the model, the storage rules, the controllers and the network, the training, the experimental design, the statistics, the results, the comparison with Token Passing, the limits, the choices that were not tested, scope, what you would do next. Include the questions that show the author understands the choices, for example why this reward, why this threshold, why 16 agents, why one training run, why Token Passing as the reference.
3. For each question, find where the thesis answers it (`file:line`), say whether the answer is complete, partial or missing, and say how the text could answer it, or what the author should prepare.
4. Rank the questions by how dangerous they are.

## Output

Report as in the common rules, with one finding per question that is partial or missing (up to 40). Before the findings list all 40 questions in one line each with the answer status. Name the report `06_examiner`. Kind is `apply` when a sentence in the thesis fixes it and `author decision` when the author has to prepare an answer or run something.
