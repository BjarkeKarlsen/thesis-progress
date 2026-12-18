# Check 7, the cold reader

## When to run

Seventh, once the content fixes are in, and again at the very end. It reads the PDF only, so it tests the text as a stranger gets it.

## What this check analyses and why

Whether a reader who knows machine learning but not warehouses, path finding or this project can follow the thesis from the first page to the last. You are that reader. The author already knows the work, so only a reader who does not can find the places where the text needs more.

## Rules for you, different from the other checks

- Read only `thesis/pdf/main.pdf` through `pdftotext -layout`, page by page in order. Do not read the `.tex` files, `GAPS.md`, `SESSION_CONTEXT.md`, the notes or the code. Pretend you know nothing of them. If you need to find a line in the source for your report, do that after the reading pass.
- Read in order and do not jump ahead. Keep a list as you go.

## Method

1. For each page, write down each place where you stop: a term that was never explained, a symbol you cannot place, a number with no frame of reference, a sentence you had to read twice, a figure you cannot read without the text, a step the author skipped, a reference to something you have not met, a claim you do not believe yet and why.
2. After each chapter, score it for a first-time reader from 1 (lost) to 5 (clear) and say in one sentence what a reader takes from it.
3. At the end of the thesis, write down what you believe the thesis found and what you are unsure of. Compare it with the Conclusion.
4. Turn the stops into findings. Group stops that have the same cause.

## Output

Report as in the common rules, with `Where` given as chapter, page and section title (and the `.tex` line if you can find it). The `Fix` says what the text should add, define or move, in words. Add before the findings a table of the chapter scores and the list of the ten terms the reader met first without a definition. Name the report `07_cold_reader`.
