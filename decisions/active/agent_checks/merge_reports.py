#!/usr/bin/env python3 -I
"""Merge the partial reports of one check into one report.

Usage, from the agent_checks folder:
    python3 -I merge_reports.py 01_correctness            # writes reports/<date>_01_correctness_MERGED.md
    python3 -I merge_reports.py 02_repetition --date 2026-12-16

Reads only reports/*_<check>_partial*.md. Writes one new file, never edits or deletes a partial.
Finding ids get the check number in front (01-F03) so they cannot be mixed up with another check.
The merged file says which partials it holds and which chunks are still open, from the
"Not checked yet" part of the last partial.
"""
import re, sys, glob, os, datetime

SEV = ["blocker", "major", "minor", "nit"]

def split_partial(text):
    """header lines, list of finding blocks, tail sections (## ...)"""
    parts = re.split(r"(?m)^(?=### F\d+ )", text)
    head = parts[0]
    findings, tail = [], ""
    for block in parts[1:]:
        m = re.search(r"(?m)^## ", block)
        if m:  # the last finding runs into the tail sections
            findings.append(block[: m.start()].rstrip() + "\n")
            tail += block[m.start():]
        else:
            findings.append(block.rstrip() + "\n")
    return head, findings, tail

def severity(block):
    m = re.search(r"(?m)^- Severity:\s*(\w+)", block)
    return m.group(1).lower() if m else "nit"

def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    check = args[0]
    date = args[args.index("--date") + 1] if "--date" in args else datetime.date.today().isoformat()
    number = check.split("_")[0]
    here = os.path.dirname(os.path.abspath(__file__))
    files = sorted(glob.glob(os.path.join(here, "reports", f"*_{check}_partial*.md")))
    if not files:
        sys.exit(f"no partial reports for {check}")
    rows, all_findings, sections, last_tail = [], [], [], ""
    for f in files:
        text = open(f, encoding="utf-8").read()
        head, findings, tail = split_partial(text)
        scope = re.search(r"(?m)^Scope[^\n]*", head)
        rows.append((os.path.basename(f), len(findings), (scope.group(0) if scope else "")[:220]))
        for b in findings:
            b = re.sub(r"^### F(\d+)", lambda m: f"### {number}-F{m.group(1)}", b)
            all_findings.append((SEV.index(severity(b)) if severity(b) in SEV else 3, len(all_findings), b))
        keep = re.split(r"(?m)^(?=## )", tail)
        for s in keep:
            if s.startswith("## Not checked"):
                last_tail = f"(from {os.path.basename(f)})\n" + s
            elif s.strip():
                sections.append(f"<!-- {os.path.basename(f)} -->\n" + s.rstrip() + "\n")
    all_findings.sort(key=lambda t: (t[0], t[1]))
    counts = {s: sum(1 for t in all_findings if SEV[t[0]] == s) for s in SEV}
    out = [f"# {check}, MERGED report, {date}",
           "Made by `merge_reports.py` from the partial reports below. Do not edit by hand, edit the partial and merge again.",
           "",
           "Counts: " + ", ".join(f"{s} {n}" for s, n in counts.items()) + f", total {len(all_findings)}",
           "", "## Partial reports in this merge", "",
           "| File | Findings | Scope line |", "|---|---|---|"]
    out += [f"| `{n}` | {c} | {s} |" for n, c, s in rows]
    out += ["", "## What is still open (from the last partial)", "", last_tail.strip() or "Nothing listed.", "",
            "## Findings, by severity", ""]
    out += [b for _, _, b in all_findings]
    out += ["", "## Verified lists and notes of each partial", ""] + sections
    dest = os.path.join(here, "reports", f"{date}_{check}_MERGED.md")
    open(dest, "w", encoding="utf-8").write("\n".join(out) + "\n")
    print(dest, counts, len(files), "partials")

main()
