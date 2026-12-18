"""Words per section of a chapter, to see where the pages go.

Run from anywhere:  python3 -I section_words.py ../../../thesis/Chapters/4.Implementation.tex [more.tex ...]
Counts running text only. Comments, equations and LaTeX commands are not counted. Rough, a few per cent.
"""
import re
import sys
from pathlib import Path


def words(s: str) -> int:
    s = re.sub(r"(?m)(?<!\\)%.*$", "", s)
    s = re.sub(r"\\begin\{(equation|align)\*?\}.*?\\end\{\1\*?\}", " ", s, flags=re.S)
    s = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?(\{[^}]*\})?", " ", s)
    return len(re.findall(r"[A-Za-z][A-Za-z'-]*", s))


for name in sys.argv[1:]:
    text = Path(name).read_text()
    parts = re.split(r"(?m)^(\\(?:section|subsection)\{[^}]*\})", text)
    print("==", name, "total words", words(text))
    current, buffer, rows = "opening", parts[0], []
    for i in range(1, len(parts), 2):
        rows.append((current, words(buffer)))
        current = re.sub(r"\\(sub)?section\{([^}]*)\}", r"\2", parts[i])
        buffer = parts[i + 1]
    rows.append((current, words(buffer)))
    for title, n in rows:
        print(f"{n:6}  {title}")
