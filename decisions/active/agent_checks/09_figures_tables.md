# Check 9, figures, tables and captions

## When to run

Ninth, after the text is settled, because figures and tables follow the text.

## What this check analyses and why

Whether every figure and table is correct, readable and tied to the text. Floats are where numbers and claims sit, and layout faults (a table above a chapter title, a big gap, an overlap) cost the reader's trust.

## Scope

All chapters and appendices, the built `thesis/pdf/main.pdf`, the figure sources in `thesis-progress/scripts/images`, the images in `thesis/Images`.

## Rules to check (from `AGENTS.md`, `CLAUDE.md`, `LATEX.md`)

Captions: one or two sentences, aim for 25 words or fewer and stay under 45, under 25 for a wrapped figure. Name what the figure shows, at most one point the picture does not show. Do not restate the legend, colours or body text. Any shading, highlight or odd border has its reason in the caption, otherwise drop it. No text in a picture beyond short titles, and the names in the picture are the names in the text. Figures follow the viewer colours. Use $a_1$, $a_2$ for named example agents.

## Method

1. List every float: label, caption, word count, where it is first referred to, whether it is referred to before it appears, how often.
2. Check each caption against the rules and against the figure (look at it with `pdftoppm -r 60` and read the image).
3. Check each figure or table against the equations, the text and the code where it shows a mechanism (an arrow, a count, a feature).
4. Tables: units, consistent abbreviations across tables (for example cng., cong.-aware and congestion-aware), column headings that match the text names, numbers in the table against the numbers in the text.
5. Layout from the PDF pages: render pages as thumbnails and report a float above a chapter title, a gap of more than a third of a page, a float far from its first reference, a figure that overlaps text, a table that runs off the page, a lone last page of a chapter.
6. Labels: labels that are unused, a figure that is never referred to, a reference that points to the wrong float.

## Output

Report as in the common rules. Add before the findings a table of all floats with label, page, caption words and first reference. Name the report `09_figures_tables`.
