"""
The figures and tables of the Model and training appendix (J.Training.tex, app:training).

Run:  ~/.venvs/rl/bin/python thesis-progress/scripts/images/appendix_training.py   (workspace root)
Out:  thesis-progress/scripts/Images/app_training_curves.png   fig:app:trainingcurves
      thesis-progress/scripts/Images/app_training_stages.png   fig:app:trainingstages
      thesis-progress/scripts/Images/app_training_health.png   fig:app:traininghealth
      stdout: the rows of tab:app:checkpoint and tab:app:hours

Everything is read from the twelve 16-agent policies of the main result, four controllers under
three storage rules, each trained in two stages ([A128]).
- First stage: ~/thesis_runs/training/fleet_16/<arm>/<rule>/, 84 iterations of 3 runners x 2000
  steps, *_training_progress.jsonl (tasks finished per iteration) and PPO*/result.json.
- Long stage: ~/thesis_runs/training/fleet_16/<arm>/<rule>_long[_part2]/, 3 runners x 16 000 steps
  an iteration. A run split in two resumed from a checkpoint of its first part, so the iterations
  of the first part after that checkpoint were trained again in the second (RESUMED_AT). Iterations
  repeated after a restart inside one part are kept once, the last time they ran.
- Validation and test: ~/thesis_runs/evaluation/fleet_16/<arm>/<run>/<EVALUATION>/, written by
  `slap-mapd evaluate`. Keep-up is recounted at f_up 0.9 with served_counts.recount ([A96],
  [A111]), and the checkpoint is chosen by the [A60] rule at 0.9 as in
  ~/thesis_runs/queue_2026-11-23_pc/choice09.py. Only the policy with messages under
  congestion-aware storage changes, from checkpoint 3 to 2. Its test at checkpoint 2 is the
  folder EVALUATION + "_f09_checkpoint_000002".

training_curves() is the validation of every checkpoint of the long stage, training_stages() the
tasks finished per step in both stages, training_health() the PPO losses, entropy and KL of the
long stage from result.json. The training return is not drawn, because the shaping term
dominates it.
"""
import glob
import json
import os
import statistics
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from served_counts import recount  # noqa: E402

from appendix_data import ARMS, ARM_COLOUR, C, plt, style, panel_title, save, RULES  # noqa: E402

TRAINING = os.path.expanduser("~/thesis_runs/training/fleet_16")
LONG_RUNS = os.path.expanduser("~/thesis_runs/evaluation/fleet_16")
EVALUATION = "evaluation_served_horizon10000_warmup5000"
LONG_ARMS = ("centralised", "section", "decentralised", "decentralised_comm")
LONG_LABEL = {**ARMS, "decentralised_comm": "with messages"}
LONG_COLOUR = {**ARM_COLOUR, "decentralised_comm": C["comm"]}
RULE_ORDER = ("fixed", "demand", "congestion")
LONG_BUDGET = 2_000_000
# An iteration gathers one episode from each of 3 runners, and a checkpoint is saved every 3
# iterations, the k-th (from 0) at iteration 3 (k + 1).
LONG_ITERATION = 3 * 16_000
FIRST_ITERATION = 3 * 2_000
CHECKPOINT_EVERY = 3

# The parts of each long run, in order, and the iteration of the first part whose checkpoint the
# second part started from.
PARTS = {
    "centralised": {"fixed": ("fixed_long", "fixed_long_part2"),
                    "demand": ("demand_long", "demand_long_part2"),
                    "congestion": ("congestion_long",)},
    "section": {r: (f"{r}_long", f"{r}_long_part2") for r in RULE_ORDER},
    "decentralised": {r: (f"{r}_long",) for r in RULE_ORDER},
    "decentralised_comm": {"fixed": ("fixed_long",),
                           "demand": ("demand_long", "demand_long_part2"),
                           "congestion": ("congestion_long", "congestion_long_part2")},
}
RESUMED_AT = {("decentralised_comm", "demand"): 27, ("decentralised_comm", "congestion"): 30}
# Where each part trained, read from the hostname field of result.json (bjarke-computer is the
# PC) and the cloud logs in ~/thesis_runs/{kaggle,colab}_2026-11-19_f16long and
# colab_2026-11-21_comm, with SESSION_CONTEXT.md (2026-11-19 to 2026-11-22).
MACHINE = {
    ("centralised", "fixed"): ("Colab", "PC"), ("centralised", "demand"): ("Colab", "Colab"),
    ("centralised", "congestion"): ("PC",),
    ("section", "fixed"): ("Colab", "Colab"), ("section", "demand"): ("Colab", "Colab"),
    ("section", "congestion"): ("Colab", "Colab"),
    ("decentralised", "fixed"): ("Kaggle",), ("decentralised", "demand"): ("Kaggle",),
    ("decentralised", "congestion"): ("Kaggle",),
    ("decentralised_comm", "fixed"): ("PC",), ("decentralised_comm", "demand"): ("Kaggle", "Colab"),
    ("decentralised_comm", "congestion"): ("Kaggle", "Colab"),
}


# ---------------------------------------------------------------- reading
def resumed_at(arm, rule):
    """The iteration of the first part that the second part started from (3 for the runs that
    moved off Colab CPU after their first checkpoint)."""
    return RESUMED_AT.get((arm, rule), CHECKPOINT_EVERY)


def result_lines(folder):
    """Every line of one part's RLlib result.json, restarts included. progress.csv is not read,
    because a restored trial appends rows in another column order than its header."""
    found = glob.glob(os.path.join(folder, "*", "PPO*", "result.json"))
    if not found:
        return []
    with open(found[0]) as handle:
        return [json.loads(line) for line in handle if line.strip()]


def progress_result(folder):
    """The learner statistics of one part, one row per iteration, the last run of an iteration
    kept when a restart repeated it."""
    rows = {r["training_iteration"]: {"training_iteration": r["training_iteration"],
                                      **r["learners"]["shared_policy"]}
            for r in result_lines(folder)}
    return [rows[i] for i in sorted(rows)]


def progress_jsonl(folder):
    found = glob.glob(os.path.join(folder, "*_training_progress.jsonl"))
    if not found:
        return []
    with open(found[0]) as handle:
        rows = {}
        for line in handle:
            if line.strip():
                r = json.loads(line)
                rows[r["iteration"]] = r
    return [rows[i] for i in sorted(rows)]


def long_iterations(arm, rule, reader):
    """(environment steps of the long stage, row) per iteration of the long run, the parts joined
    where the second resumed."""
    parts = PARTS[arm][rule]
    out = []
    for n, part in enumerate(parts):
        rows = reader(os.path.join(TRAINING, arm, part))
        key = "training_iteration" if reader is progress_result else "iteration"
        if n == 0 and len(parts) > 1:
            rows = [r for r in rows if int(r[key]) <= resumed_at(arm, rule)]
        start = resumed_at(arm, rule) if n == 1 else 0
        out += [((start + int(r[key])) * LONG_ITERATION, r) for r in rows]
    return out


def evaluation_folder(arm, rule):
    """The evaluated part of the long run, the last one."""
    return os.path.join(LONG_RUNS, arm, PARTS[arm][rule][-1], EVALUATION)


def validation(arm, rule):
    """Per validated checkpoint in saving order, its environment steps of the long stage and its
    validation rows, and the checkpoint the [A60] rule chooses at f_up 0.9. A second part starts
    where the first part's checkpoint left off."""
    path = evaluation_folder(arm, rule)
    with open(os.path.join(path, "evaluation.json")) as handle:
        evaluation = json.load(handle)
    offset = LONG_BUDGET - evaluation["budget_env_steps"]
    groups = {}
    with open(os.path.join(path, "validation.jsonl")) as handle:
        for line in handle:
            r = json.loads(line)
            groups.setdefault(r["checkpoint"], []).append(r)
    names = sorted(groups)
    points = [(offset + LONG_ITERATION * CHECKPOINT_EVERY * (int(n.split("_")[-1]) + 1),
               groups[n]) for n in names]
    return points, names, choose(groups, names)


def keeps_up(rows):
    return all(recount(r)["keeps_up"] for r in rows)


def choose(groups, names):
    """The [A60] rule at f_up 0.9, as choice09.py. Of the checkpoints that keep up on every
    validation seed, the shortest mean pick service time, else the highest throughput. A tie
    goes to the later checkpoint."""
    service = lambda n: statistics.fmean(r["mean_service_time"] for r in groups[n]
                                         if r["mean_service_time"] is not None)
    passing = [i for i, n in enumerate(names) if keeps_up(groups[n])]
    if passing:
        return names[min(passing, key=lambda i: (service(names[i]), -i))]
    through = lambda i: statistics.fmean(r["throughput"] for r in groups[names[i]])
    return names[max(range(len(names)), key=lambda i: (through(i), i))]


def test_rows(arm, rule, chosen):
    path = evaluation_folder(arm, rule)
    with open(os.path.join(path, "evaluation.json")) as handle:
        if json.load(handle)["chosen"]["checkpoint"] != chosen:
            path += f"_f09_{chosen}"
    with open(os.path.join(path, "test.jsonl")) as handle:
        rows = [json.loads(line) for line in handle if line.strip()]
    return [r for r in rows if r.get("role", "chosen") == "chosen" and r["storage_mode"] == rule]


def first_stage_start(arm, rule):
    """Environment steps of the first-stage checkpoint the long stage started from, the one the
    first stage was tested with."""
    path = os.path.join(LONG_RUNS, arm, rule, EVALUATION, "evaluation.json")
    with open(path) as handle:
        k = int(json.load(handle)["chosen"]["checkpoint"].split("_")[-1])
    return FIRST_ITERATION * CHECKPOINT_EVERY * (k + 1)


# ---------------------------------------------------------------- tables
def checkpoint_table():
    """Rows of tab:app:checkpoint. Steps of the long stage at the chosen checkpoint, and the
    served share with the seeds that keep up, on validation and on test."""
    print("% tab:app:checkpoint, from appendix_training.py checkpoint_table()")
    for arm in LONG_ARMS:
        for n, rule in enumerate(RULE_ORDER):
            points, names, chosen = validation(arm, rule)
            steps, rows = points[names.index(chosen)]
            val = [recount(r) for r in rows]
            test = [recount(r) for r in test_rows(arm, rule, chosen)]
            share = lambda counted: statistics.fmean(c["served_share"] for c in counted)
            print(f"    {LONG_LABEL[arm] if n == 0 else '':15s} & {RULES[rule]:16s} & "
                  f"{int(chosen.split('_')[-1])} & {steps / 1e6:.2f} & "
                  f"{share(val):.2f} ({sum(c['keeps_up'] for c in val)}) & "
                  f"{share(test):.2f} ({sum(c['keeps_up'] for c in test)}) \\\\"
                  f"  % first stage {first_stage_start(arm, rule)} steps")


def hours(folder):
    """Hours of training in one part, the sum of time_this_iter_s over every line of result.json,
    iterations repeated after a restart included."""
    return sum(r["time_this_iter_s"] for r in result_lines(folder)) / 3600


def hours_table():
    """Rows of tab:app:hours. The first stage ran on the PC for every policy."""
    print("% tab:app:hours, from appendix_training.py hours_table()")
    for arm in LONG_ARMS:
        for n, rule in enumerate(RULE_ORDER):
            first = hours(os.path.join(TRAINING, arm, rule))
            parts = [hours(os.path.join(TRAINING, arm, p)) for p in PARTS[arm][rule]]
            where = MACHINE[(arm, rule)]
            long_cells = " + ".join(f"{h:.0f} {m}" for h, m in zip(parts, where))
            print(f"    {LONG_LABEL[arm] if n == 0 else '':15s} & {RULES[rule]:16s} & "
                  f"{first:.1f} & {long_cells} & {sum(parts):.0f} \\\\")


# ---------------------------------------------------------------- figures
def training_curves():
    """The long 16-agent runs, one column per storage rule. Per arm and saved checkpoint, the
    two means over the 5 validation seeds that the checkpoint rule [A60] reads, (a) the
    throughput and (b) the mean pick service time. A filled mark keeps up on every validation
    seed at f_up 0.9. A ring marks the chosen checkpoint, on the service time when some
    checkpoint of the run keeps up on every seed and on the throughput when none does."""
    fig, axes = plt.subplots(2, 3, figsize=(10.5, 5.6), sharex=True, sharey="row",
                             gridspec_kw=dict(hspace=0.18, wspace=0.08))
    for col, rule in enumerate(RULE_ORDER):
        top, bottom = axes[0, col], axes[1, col]
        for arm in LONG_ARMS:
            points, names, chosen = validation(arm, rule)
            steps = [s / 1e6 for s, _ in points]
            through = [statistics.fmean(r["throughput"] for r in rows) for _, rows in points]
            service = [statistics.fmean(r["mean_service_time"] for r in rows
                                        if r["mean_service_time"]) for _, rows in points]
            passing = [keeps_up(rows) for _, rows in points]
            colour = LONG_COLOUR[arm]
            for ax, values in ((top, through), (bottom, service)):
                ax.plot(steps, values, color=colour, lw=1.4, label=LONG_LABEL[arm])
                ax.scatter(steps, values, s=16, color=colour, zorder=3,
                           facecolors=[colour if p else "white" for p in passing],
                           edgecolors=colour, linewidths=1.0)
            i = names.index(chosen)
            ring = bottom if any(passing) else top
            ring.plot(steps[i], (service if any(passing) else through)[i], marker="o", ms=11,
                      mfc="none", mec=colour, mew=1.6, zorder=4)
        panel_title(top, f"({'abc'[col]}) {RULES[rule]} storage")
        bottom.set_yscale("log")
        bottom.set_yticks((500, 1000, 2000, 5000), labels=("500", "1000", "2000", "5000"))
        bottom.minorticks_off()
        for ax in (top, bottom):
            style(ax)
    axes[0, 0].set_ylabel("throughput\n(tasks per step)")
    axes[1, 0].set_ylabel(r"mean pick service" "\n" r"time $\bar\zeta_T$ (steps)")
    fig.supxlabel("environment steps of the long training (millions)", y=0.0, fontsize=11)
    from matplotlib.lines import Line2D
    handles = [Line2D([], [], color=LONG_COLOUR[a], lw=1.6, marker="o", ms=4, label=LONG_LABEL[a])
               for a in LONG_ARMS]
    handles += [Line2D([], [], ls="", marker="o", ms=5, mfc=C["text"], mec=C["text"],
                       label="keeps up on every seed"),
                Line2D([], [], ls="", marker="o", ms=5, mfc="white", mec=C["text"],
                       label="does not")]
    fig.legend(handles=handles, loc="lower center", ncol=len(handles), frameon=False,
               bbox_to_anchor=(0.5, -0.07), fontsize=9, handletextpad=0.4, columnspacing=1.2)
    return save(fig, "app_training_curves.png")


def training_stages():
    """Tasks finished per step against the environment steps, the first stage on top and the long
    stage below, one column per storage rule. Each point is one iteration, the mean over the
    episodes of its 3 runners. A ring on the first stage marks the checkpoint the long stage
    started from."""
    fig, axes = plt.subplots(2, 3, figsize=(10.5, 5.4), sharey=True,
                             gridspec_kw=dict(hspace=0.42, wspace=0.08))
    for col, rule in enumerate(RULE_ORDER):
        top, bottom = axes[0, col], axes[1, col]
        for arm in LONG_ARMS:
            colour = LONG_COLOUR[arm]
            rows = progress_jsonl(os.path.join(TRAINING, arm, rule))
            xs = [FIRST_ITERATION * r["iteration"] / 1e6 for r in rows]
            ys = [r["tasks_completed"] / r["episode_step"] for r in rows]
            top.plot(xs, ys, color=colour, lw=1.2, label=LONG_LABEL[arm])
            start = first_stage_start(arm, rule) / 1e6
            i = min(range(len(xs)), key=lambda j: abs(xs[j] - start))
            top.plot(xs[i], ys[i], marker="o", ms=9, mfc="none", mec=colour, mew=1.4, zorder=4)
            long_rows = long_iterations(arm, rule, progress_jsonl)
            bottom.plot([s / 1e6 for s, _ in long_rows],
                        [r["tasks_completed"] / r["episode_step"] for _, r in long_rows],
                        color=colour, lw=1.2)
        panel_title(top, f"({'abc'[col]}) {RULES[rule]}, first stage")
        panel_title(bottom, f"({'def'[col]}) {RULES[rule]}, long stage")
        for ax in (top, bottom):
            style(ax)
            ax.set_xlabel("environment steps (millions)", fontsize=9)
    for ax in axes[:, 0]:
        ax.set_ylabel("tasks finished per step")
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=4, frameon=False,
               bbox_to_anchor=(0.5, -0.06), fontsize=9)
    return save(fig, "app_training_stages.png")


def training_health():
    """PPO health of the long stage, one row per quantity and one column per storage rule:
    policy loss, value loss, entropy and the KL divergence between the policy before and after
    an update. Entropy near 0 means the policy stopped exploring."""
    fields = (("policy_loss", "policy loss"), ("vf_loss", "value loss"),
              ("entropy", "entropy"), ("mean_kl_loss", "KL divergence"))
    fig, axes = plt.subplots(4, 3, figsize=(10.5, 8.4), sharex=True, sharey="row",
                             gridspec_kw=dict(hspace=0.22, wspace=0.08))
    for col, rule in enumerate(RULE_ORDER):
        for arm in LONG_ARMS:
            rows = long_iterations(arm, rule, progress_result)
            steps = [s / 1e6 for s, _ in rows]
            for row, (field, _) in enumerate(fields):
                values = [float(r[field]) if r.get(field) not in (None, "") else float("nan")
                          for _, r in rows]
                axes[row, col].plot(steps, values, color=LONG_COLOUR[arm], lw=1.2,
                                    label=LONG_LABEL[arm])
        panel_title(axes[0, col], f"({'abc'[col]}) {RULES[rule]} storage")
    for row, (_, label) in enumerate(fields):
        axes[row, 0].set_ylabel(label)
        for ax in axes[row]:
            style(ax)
    axes[3, 0].set_yscale("log")
    axes[3, 0].set_yticks((1e-3, 1e-2, 1e-1), labels=("0.001", "0.01", "0.1"))
    axes[3, 0].minorticks_off()
    fig.supxlabel("environment steps of the long training (millions)", y=0.03, fontsize=11)
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=4, frameon=False,
               bbox_to_anchor=(0.5, -0.01), fontsize=9)
    return save(fig, "app_training_health.png")


def appendix_training():
    return [training_curves(), training_stages(), training_health()]


if __name__ == "__main__":
    checkpoint_table()
    hours_table()
    for path in appendix_training():
        print(path)
