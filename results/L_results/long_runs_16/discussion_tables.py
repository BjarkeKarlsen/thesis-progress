"""Three tables behind numbers of the Discussion ([A275], F07 items 1 to 3 of check 03).

Run:  python3 -I thesis-progress/results/L_results/long_runs_16/discussion_tables.py   (workspace root)
Out:  LaTeX table bodies on standard output, one block per table.

  tab:app:longeststill  longest stand-still of one agent, median [min, max] over the 20 test seeds
  tab:app:owed          pick share as counted and with the shipments still owed (replay of the order
                        stream, ~/thesis_runs/shipment_range_2026-11-23, [A112]), keep-up counts
  tab:app:firststage    served share after the first stage and after the long stage

The long runs and the recount are those of tables.py (same folder). The first stage is the folder
named after the storage rule, the long stage the *_long folders, 20 test seeds, 10000 steps.
"""
import json
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
src = open(os.path.join(HERE, "tables.py")).read().split("TABLES = (")[0]
ns = {"__file__": os.path.join(HERE, "tables.py")}
exec(src, ns)
rows, recount, NAMES, EVAL, SERVED = ns["rows"], ns["recount"], ns["NAMES"], ns["EVAL"], ns["SERVED"]
ARMS = ("centralised", "section", "decentralised", "decentralised_comm")
RULES = ("fixed", "demand", "congestion")
SHIP = os.path.expanduser("~/thesis_runs/shipment_range_2026-11-23")


def load(path):
    return [json.loads(line) for line in open(path)]


def table1():
    print("% tab:app:longeststill")
    for arm in ARMS:
        cells = []
        for rule in RULES:
            v = [r["longest_stand_still"] for r in rows(arm, rule)]
            m = statistics.median(v)
            cells.append(f"{m:g} [{min(v):g}, {max(v):g}]")
        print(f"    {NAMES[arm]:14s} & " + " & ".join(cells) + r" \\")


def table2():
    print("% tab:app:owed")
    sh = load(f"{SHIP}/runs11/rows.jsonl") + load(f"{SHIP}/cen_dem/rows.jsonl")
    tp = load(f"{SHIP}/token_passing_rows.jsonl")
    for rule in RULES:
        first = True
        picks = [("Token Passing", [r for r in tp if r["storage_mode"] == rule])]
        for arm in ARMS:
            if (arm, rule) == ("decentralised_comm", "congestion"):
                v = load(f"{SHIP}/comm_cng_ckpt2_rows.jsonl")
                picks.append((NAMES[arm], v))
            else:
                picks.append((NAMES[arm], [r for r in sh if r["arm"] == arm and r["storage_mode"] == rule]))
        for name, v in picks:
            assert len(v) == 20, (name, rule, len(v))
            hi = statistics.fmean(r["picks_high"] for r in v)
            lo = statistics.fmean(r["picks_low"] for r in v)
            if "keeps_up_high" in v[0]:
                ku = f"{sum(bool(r['keeps_up_high']) for r in v)} to {sum(bool(r['keeps_up_low']) for r in v)}"
            else:
                ku = "6 to 6"  # comm, congestion-aware, checkpoint 2: GAPS [A112], rows hold no keep-up flag
            lead = rule.replace("congestion", "congestion-aware") if first else ""
            print(f"    {lead:17s} & {name:14s} & {hi:.3f} & {lo:.3f} & {hi - lo:.3f} & {ku} " + r"\\")
            first = False
        if rule != RULES[-1]:
            print(r"    \midrule")


def table3():
    print("% tab:app:firststage")
    for arm in ARMS:
        first = True
        for rule in RULES:
            p = os.path.join(EVAL, arm, rule, SERVED, "test.jsonl")
            a = [r for r in load(p) if r.get("role", "chosen") == "chosen" and r["storage_mode"] == rule]
            a = [{**r, **recount(r)} for r in a]
            b = rows(arm, rule)

            def f(rs):
                k = sum(bool(r["keeps_up_picks"]) and bool(r["keeps_up_putaways"]) for r in rs)
                return statistics.fmean(r["served_share"] for r in rs), k

            (sa, ka), (sb, kb) = f(a), f(b)
            lead = NAMES[arm] if first else ""
            print(f"    {lead:14s} & {rule.replace('congestion', 'congestion-aware'):17s} & {sa:.2f} ({ka}) & {sb:.2f} ({kb}) " + r"\\")
            first = False
        if arm != ARMS[-1]:
            print(r"    \midrule")


if __name__ == "__main__":
    table1()
    print()
    table2()
    print()
    table3()
