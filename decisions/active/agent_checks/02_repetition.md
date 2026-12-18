# Check 2, repetition

## When to run

Second. Repeats are cut or merged before anything is polished, so no wording work is spent on text that goes.

## What this check analyses and why

The thesis must not say the same thing again and again. The author has asked for this many times. This check finds every claim, finding, limit, definition and design reason that is stated in more than one place, and says which single place should keep it.

## Scope

All chapters and all appendices.

## Method

1. Near-duplicate text. Write a small script that strips comments and maths, splits the text into sentences, and finds pairs of sentences or paragraphs in different places with high overlap (word 4-grams or `difflib` ratio above 0.6). Report the pairs.
2. Repeated ideas in different words. Read for these clusters and find where each is stated: the learned controllers fall behind, demand storage shortens orders, closing the loop made no detectable difference, one training run per rule, Token Passing keeps up by design, the load and warehouses set from Token Passing, stored stock never moves, locks at a workstation, the keep-up check and the served share, the three controller differences, why standing still is the signal. Add any cluster you find.
3. Roles. Apply the rule: Problem Formulation defines, Method gives design reasons, Implementation says what the code adds, Setup gives the design of the experiment, Results states findings once, Discussion explains and limits, Conclusion answers. Decide for each cluster which place keeps the full statement and which places keep at most a pointer or one clause.
4. Do not count as repetition: a definition recalled by a pointer, a one-clause reminder needed to read a sentence, a table that summarises text that is not also repeated in a paragraph.

## Output

Report as in the common rules. Each finding is one cluster: list every place (`file:line`) with a short quote, name the home, and for the other places say cut, shorten to a pointer, or keep. Add at the top the ten clusters with the most places. Name the report `02_repetition`.
