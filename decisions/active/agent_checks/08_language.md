# Check 8, language and how the lines are written

## When to run

Eighth, after the content is settled. Wording fixed earlier would be redone when the content changes.

## What this check analyses and why

How the text is written, line by line. The thesis is read end to end by someone who does not know the work. A correct sentence that is hard to read, or a sentence that is broken, costs the reader the point. This check finds the passages that break the house style or that a reader will stumble on, and proposes a rewrite for each, so the author can apply it.

## Scope

All chapters and all appendices. Work chapter by chapter in the order of `main.tex`.

## Method

1. Mechanical pass. For each `.tex` file, strip comments (an unescaped `%` to the end of the line), then list: sentences over 30 words, paragraphs over 150 words, sentences that start with a lowercase letter, paragraphs that do not end with a full stop, doubled words, `--`, colons and semicolons joining clauses, arrows, "this thesis", the banned words, US spellings, `robot`/`agent` and `vertex`/`position` mixed in one chapter, undefined abbreviations.
2. Swallowed words. A `%` in the middle of a line hides the rest of that line. Compare the stripped `.tex` text with `pdftotext` of the same chapter and report any sentence that is cut off or starts mid-thought. This has happened before.
3. Read pass. Read each chapter as prose. Note: a paragraph with more than one idea, a paragraph that does not lead with its point, an equation that comes before its plain-words explanation, a formula with undefined inputs, a symbol explained after use, a noun pile ("the storage-assignment-rule-update-period parameter"), passive chains, vague words (some, various, a number of, may possibly), sentences that open the same way three times in a row, jargon without a gloss at first use (ReLU, linear layer, critic, embedding and so on), a heading that is not a plain phrase.
4. For every passage you report, write a rewrite that keeps the meaning, follows the house style and adds no fact.

## What is not a problem

A short paragraph, a list where the content is a list, a technical term that is defined where it is first used.

## Output

Report as in the common rules. Add per chapter, before the findings, one line: chapter, words, mean sentence length, number of passages reported. Name the report `08_language`.
