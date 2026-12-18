# Prompt for a new agent: fix up the trace tooling

Written 2026-12-18 by the author and Claude. Paste this whole file into a fresh Claude Code session started in `/home/bjarkek/Documents/thesis`. Do not start sub-agents. Do not commit, push or open a pull request, the author does that.

## Why this task exists

A trace is a file that records one run step by step. It is the only way to see what the agents actually did. Today it is hard to use for three reasons. The tool that reads it well is a private script outside the code repository. There is no readable account of a run. And the thesis figures made from a run take their data from a separate script, not from the trace. The author wants the trace to be understandable, for the reader of the thesis (who will see a figure of a real run), for the author when something looks wrong, and for an examiner who receives the code.

This task is tooling only. Do not edit the thesis chapters or appendices. The thesis session will choose the run and make the final figure after this tool exists.

## Where things live, and why (read this before you create any file)

| Place | What it is | Rule |
|---|---|---|
| `slap-mapd-coupling/` | The code. Its own git repository and remote. The hand-in archive contains it at its last commit. | Must stay cloneable on its own. Nothing in it may refer to a sibling folder (`thesis/`, `thesis-progress/`). Its own `AGENTS.md` and `CLAUDE.md` decide its conventions. All new tool code goes here. |
| `slap-mapd-coupling/src/slap_mapd_coupling/evaluation/` | `trace.py` (writer, reader, summary), `evaluator.py` (the only place a trace is written, line 103), `metrics.py` (the numbers the thesis reports). | The trace reader, the report and the frame command belong next to `trace.py`. |
| `slap-mapd-coupling/src/slap_mapd_coupling/viz/` | The pygame viewer (`pygame_renderer.py`, `TraceReplay`, `replay`, `screenshot`), the shared palette `theme.py`, static matplotlib plots `warehouse_plot.py`, `layout.py`. | Drawing code and palette stay here, so a frame looks the same as the viewer. |
| `slap-mapd-coupling/src/slap_mapd_coupling/main.py` | The command line (click group). Commands today: `simulate`, `train`, `resume`, `evaluate`, `validate`, `prepare-warehouses`, `sweep`. | New commands are added here. |
| `slap-mapd-coupling/tests/unit/` | `test_trace.py`, `test_pygame_renderer.py`, `test_token_passing_planner.py` already test traces. | New tests go here. |
| `~/thesis_runs/traces/trace_look.py` | Today's private reader. It is outside every repository, so a reader of the hand-in cannot get it. | The source of the ideas. Move its function into the repository. Do not delete the original. |
| `thesis-progress/scripts/images/` | The thesis figure scripts (matplotlib, `base.py` holds the viewer look `PG`, `shelf_slot`, `aisle_node`, `work_mark`, `dock_mark`, `role_handles`). Outputs go to `thesis-progress/scripts/Images/`, the author copies them to `thesis/Images/`. | Figure scripts stay here. They may import the installed package. The package may not import them. |
| `appendix/` | A copy of the hand-in material, made 2026-12-01. | Not a source. Do not edit it. Tell the author what must be copied in at hand-in. |

## Read first, in this order

1. `AGENTS.md` and `CLAUDE.md` at the workspace root, then `slap-mapd-coupling/AGENTS.md` and `CLAUDE.md`.
2. `slap-mapd-coupling/src/slap_mapd_coupling/evaluation/trace.py` (655 lines, the module docstring first), then `evaluator.py` around line 103.
3. `~/thesis_runs/traces/trace_look.py` (commands `summary`, `agent`, `still`, and the meaning of every line it prints).
4. `slap-mapd-coupling/src/slap_mapd_coupling/viz/pygame_renderer.py` (`TraceReplay`, `replay`, `screenshot`), `viz/theme.py`, `viz/warehouse_plot.py`.
5. `thesis-progress/decisions/ideas/trace_extension_plan.md` (old, 2026-10-16. Its proposal of a closing line listing every task is already built, that is the `tasks` line) and `thesis-progress/decisions/active/trace_tasks.md` (the hypotheses H1 to H5 the traces were made for).
6. The definitions the thesis uses, so the report agrees with the thesis. From the workspace root run `python3 thesis_section.py --list`, then print the sections on the measures and on stalls and locks (Problem Formulation, Objective and evaluation measure, Setup, What is measured, Appendix I, What is logged). Read `evaluation/metrics.py` too. The report must use the same definitions as the code that makes the thesis tables.

## What is wrong or missing today

1. The good reader is private (`trace_look.py`), outside the repository.
2. `trace.py` reads plain files only. It has no `.gz` support, but the long traces are compressed and `trace_look.py` reads `.gz`.
3. There is no readable account of a run. A task's story, from release to delivery, has to be assembled by hand from the last line and the step lines.
4. The report does not cover the things the thesis argues about: the longest stand-still of one agent, the longest whole-fleet still run, locks at a workstation (neighbours still for 200 steps, see the Discussion and Appendix J), stalls (the longest stretch after the warm-up without a finished task), queues at shelves, overrides and where they happen.
5. Storage events are not shown as events. A put-away can be derived from the task list, but nothing says in order "at step 1200, SKU tea went to shelf B".
6. A figure of a run cannot be drawn straight from a trace. `thesis-progress/scripts/images/stock_moments_data.py` makes its own data file. The viewer can save a screenshot of its window (`S`), but there is no command that draws a chosen step to a file without opening a window.
7. The trace format is described only in the module docstring. No short plain description exists for a reader.

## What to build, in this order

Stop after each numbered part, report, and wait for "next". Ask the author before anything that changes the trace format or deletes a file.

**Part 1. Move the reader into the repository.** Bring the function of `trace_look.py` into `evaluation/` as a module, with a command in `main.py`. Add `.gz` reading to the loader in `trace.py`. Add tests.

**Part 2. A readable report.** One command turns one trace into a one-page text account (plain text or Markdown, the author reads it in a terminal and may paste an excerpt into an appendix). It holds:
- a header: warehouse size, fleet, storage rule, controller, seed, steps, warm-up;
- the totals, which must equal the run row that `metrics.py` gives for the same run (add a test that compares them);
- stand-still: moving, chosen wait, refused move, as shares of agent-steps of agents holding a task, the longest still run of one agent (median, lowest and highest over agents) and the longest whole-fleet still run;
- locks: where, which agents, first step, how long, using the thesis definition;
- stalls: the longest stretch after the warm-up with no finished task;
- queues: the shelves with the most waiting picks, and the shelf with the highest standing-still reading;
- storage updates: for each update, which SKUs went to which shelves, how many units;
- overrides: the rate, and where they happen (zone borders for the section-based controller);
- the story of a few tasks, chosen by a rule you state (for example the longest service time and a typical one): released, assigned, picked up, delivered, steps waiting for an agent, steps standing still.
Use only words from the thesis (agent, vertex, shelf, workstation, dock, task, storage update, stand still). Explain each line of the report once, at its head, in a plain sentence.

**Part 3. Frames from a trace.** A command such as `trace frame TRACE --step 1500 --out file.png`, and one that draws a strip of several steps. It works without opening a window. It follows the viewer look: a shelf is a white square slot with a blue rim, filled from the bottom one band per SKU in the viewer's popularity colours, with a purple rim where a put-away has arrived. Workstations are orange squares, docks purple triangles, aisle positions small white circles. Agents and their trips take the viewer colour for what they do, orange to a pick, purple on a put-away. Use `viz/theme.py` so the colours are not copied. Draw the number of picks waiting on a shelf. Use the drawing positions in the trace header, and fall back to `viz/layout.py` when they are missing. Read the stock from the nearest stock line and say so in the docstring. Check first whether pygame can draw off screen with a dummy video driver, or whether `viz/warehouse_plot.py` (matplotlib) is the better backend, and tell the author which you chose and why.

**Part 4. Make the figure data come from the trace.** Show how `thesis-progress/scripts/images/stock_moments.py` can read the trace directly through the new package functions, so `stock_moments_data.py` is no longer needed. Do not rewrite the thesis figure. Describe the change and leave it to the thesis session.

**Part 5. Optional, only if the author says so.** An events line in the trace (put-away, pick finished, override) as trace format 3, readable alongside formats 1 and 2. Everything already written must still read.

**Part 6. A plain description of the format.** About one page: what each kind of line holds and how to read one. Put it where the repository keeps its docs (look in `docs/`), not in the thesis.

## Rules

- Follow the repository's conventions. Every change is additive, so the traces that exist keep reading.
- Run only the tests of the code you changed. Never the whole suite.
- Keep the code self-contained: no path or mention of `thesis-progress` inside `slap-mapd-coupling`. Thesis labels in docstrings are allowed in the way the repository already does it.
- Do not move or delete anything in `~/thesis_runs` or `appendix/`.
- Leave all changes uncommitted. Say in your report which files you added or changed.
- To make a sample trace, run one short episode of a few hundred steps at 8 agents (the `evaluate` or `simulate` path with tracing, find out which). Tell the author the command before you run it, and keep the output in a scratch folder.

## Report back

After each part: what you built, the files, what you tested and the result, and what is still unclear. At the end: a list of everything the author must copy or commit at hand-in so the archive holds the new tool.
