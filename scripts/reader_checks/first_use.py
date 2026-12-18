"""First-use check: where does a term first appear in the thesis, and is it marked as defined (\\emph) before a later chapter uses it?

Run:  python3 -I first_use.py [chapter_dir]     (default ../../../thesis/Chapters)
The term list is a hand-made list, edit TERMS. A noisy heuristic. A term that is "first met" in a late chapter is the one to read.
Chapters are read in the order of the printed thesis, so a term met first in the Implementation but defined in the Setup shows up.
"""
import re
import sys
from pathlib import Path

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[3] / "thesis" / "Chapters"
ORDER = ["1.Abstract", "2.Introduction", "3.Background", "3.ProblemFormulation", "4.Method",
         "4.Implementation", "5.ExperimentalSetup"]
NAMES = ["Abstract", "Introduction", "Background", "ProblemFormulation", "Method", "Implementation", "Setup"]
TERMS = ["window", "embedding", "message", "head", "action mask", "padding", "runner", "learner", "iteration",
         "checkpoint", "critic", "PPO", "RLlib", "episode", "seed", "stream", "priority order", "override",
         "well-formed", "strongly connected", "Token Passing", "category", "SKU", "put-away", "keeps up",
         "served share", "decision time", "validation", "training seeds"]


def clean(s: str) -> str:
    s = re.sub(r"(?m)(?<!\\)%.*$", "", s)
    return re.sub(r"\\(cite[a-z]*|ref|nref|label|eqref)\{[^}]*\}", " ", s)


raw = {n: (root / f"{f}.tex").read_text() for n, f in zip(NAMES, ORDER)}
text = {n: clean(r) for n, r in raw.items()}
print(f"{'term':20} {'first used in':20} {'defined with emph in':22} uses in the Implementation")
for term in TERMS:
    uses = len(re.findall(re.escape(term), text["Implementation"], re.I))
    if not uses:
        continue
    first = next((n for n in NAMES if re.search(re.escape(term), text[n], re.I)), "-")
    emph = next((n for n in NAMES if re.search(r"\\emph\{[^}]*" + re.escape(term), raw[n], re.I)), "-")
    note = "  <-- first met in a late chapter" if first in ("Implementation", "Setup") else ""
    print(f"{term:20} {first:20} {emph:22} {uses:3}{note}")
