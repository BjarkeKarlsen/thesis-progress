# Thesis style guide: text and chapters (general)

## 1. Chapter structure
A typical thesis follows this order:
1. Introduction: motivation, problem, gap, research questions, contributions, scope, outline.
2. Background: established concepts the reader needs, each defined once.
3. Related Work: what others have done, organised by theme, ending with the gap.
4. Method / Problem formulation: what you built or modelled, and why.
5. Implementation: how it was built. No re-explaining the method.
6. Experiments: setup, results, discussion, threats to validity.
7. Conclusion: answers to the research questions, limitations, future work.

Rules for the structure:
- Each chapter has one job. If two chapters say the same thing, merge them.
- Open each chapter with a short paragraph on what it covers and why it is there.
- Close each chapter by pointing to what comes next.
- Do not add chapters that only repeat the Introduction (e.g. "Project description", "Expected outcome").

## 2. Introduction
- Keep it readable for someone outside the subfield. Avoid formulas, internal parameters and implementation details.
- Order: why the topic matters, what is missing, what you do about it, what the reader will find.
- State the gap in one or two sentences. Develop it fully at the end of Related Work.
- Write research questions that can be understood alone, without conditions packed inside.
- List contributions in plain language. Do not list baselines or experimental controls as contributions.
- Put delimitations (what you do not study) in a short scope paragraph, not scattered through the text.

## 3. Background and Related Work
- Background teaches. Related Work positions your work against others.
- Define every concept once. Elsewhere, refer back to it.
- Organise Related Work by theme, not paper by paper.
- Name methods, not only "author, year", so the reader remembers them.
- Describe a paper in depth only once. Elsewhere use one clause.
- End with a comparison table and a short summary of the gap. Use cautious wording such as "to our knowledge".

## 4. Writing rules
- Define a term before its first use, in plain words. Add a glossary if there are many coined terms.
- Start each paragraph with a topic sentence. Say why the reader needs it.
- Group related claims. Do not give one sentence per claim with a citation each.
- Vary sentence length and use signposts ("This matters because…", "In contrast…"). Avoid long runs of short, uniform sentences.
- Use one term for one concept throughout. Do not mix synonyms (e.g. "zone" and "section").
- State a choice together with its reason, and name the main alternative.
- Do not overclaim. Prefer "primary comparison" to "main result" and "suggests" to "proves".
- Give concrete numbers where a reader will ask "how much?".

## 5. Research questions and hypotheses
- Few, focused and answerable. Each should map to one experiment.
- Give each hypothesis a reason. Where two mechanisms point in opposite directions, state both.
- Check that the setup can show an effect. Do not test a question where the measure is saturated or fixed by design.
- Put hypotheses in the experimental setup, not in a separate "expected outcome" section at the front.

## 6. Experiments chapter
- Setup first: variables, parameters and how they were chosen, baselines and why, hypotheses, validity checks.
- Justify any calibrated or arbitrary-looking parameter, and test sensitivity to it.
- Report results before interpreting them. Then discuss, and compare to the hypotheses.
- Include threats to validity: what could make the comparison unfair or the result narrower than it looks.

## 7. Citations
- One style throughout. With author-year styles, use narrative form when the author is the subject and parenthetical form otherwise.
- No "ibid." in author-year styles.
- Cite at first mention. Remove sources that nothing in the text relies on.

## 8. Pre-submit checklist
- [ ] Each chapter has one job and no repeated content.
- [ ] Every term is defined before use.
- [ ] The Introduction is non-technical and states the gap briefly.
- [ ] Each research question can be read alone.
- [ ] Each hypothesis has a reason.
- [ ] Related Work is by theme and ends with the gap.
- [ ] Citation style and terminology are consistent.
- [ ] Paragraphs have topic sentences and varied rhythm.
- [ ] Choices are justified and limitations are stated.
- [ ] AI-assistance disclosure follows your university's rules.