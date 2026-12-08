#!/usr/bin/env python3
r"""Rebuild LEDGER_method.md from the old Method source.
Usage: python ledger_extract.py method_old.tex LEDGER_method.md
Takes the text up to \chapter{Implementation} if present."""
import re, sys

def clean(s):
    s = re.sub(r'(?<!\\)%.*', '', s)
    return re.sub(r'\s+', ' ', s).strip()

def segment(text):
    out, cur, path, sec, env = [], [], '', [0, 0, 0], None
    def flush():
        nonlocal cur
        if cur:
            out.append((path, '\n'.join(cur))); cur = []
    for ln in text.split('\n'):
        s = ln.strip()
        mh = re.match(r'\\(section|subsection|subsubsection)\{(.+?)\}', s)
        if mh and env is None:
            flush()
            lvl = {'section': 0, 'subsection': 1, 'subsubsection': 2}[mh.group(1)]
            sec[lvl] += 1
            for k in range(lvl + 1, 3): sec[k] = 0
            path = 'M' + '.'.join(str(x) for x in sec[:lvl + 1]) + ' ' + clean(mh.group(2))
            continue
        if env is None:
            me = re.match(r'\\begin\{(equation|align|figure|table|itemize)\*?\}', s)
            if me:
                flush(); env = me.group(1); cur = [ln]
                if re.search(r'\\end\{' + env + r'\*?\}', s): flush(); env = None
                continue
            if s.startswith('\\myfig'):
                flush(); cur = [ln]; flush(); continue
            if s == '':
                flush(); continue
            cur.append(ln)
        else:
            cur.append(ln)
            if re.search(r'\\end\{' + env + r'\*?\}', s):
                flush(); env = None
    flush()
    return out

def main(src, dst):
    text = open(src, encoding='utf-8').read()
    k = text.find('\\chapter{Implementation}')
    if k > 0: text = text[:k]
    rows, n = [], 0
    for p, b in segment(text):
        c = clean(b)
        if not c or c.startswith('\\documentclass') or c == '\\begin{document}': continue
        st = b.strip()
        typ = ('chapter' if st.startswith('\\chapter') else
               'equation' if re.match(r'\\begin\{(equation|align)', st) else
               'figure' if st.startswith(('\\myfig', '\\begin{figure')) else
               'table' if st.startswith('\\begin{table') else
               'list' if st.startswith('\\begin{itemize') else 'text')
        labs = ', '.join(dict.fromkeys(re.findall(r'\\label\{([^}]+)\}', b)))
        n += 1
        rows.append(f"| L{n:03d} | {p or 'M0'} | {typ} | {labs} | {c[:120].replace('|', '/')} | | |")
    with open(dst, 'w', encoding='utf-8') as f:
        f.write('| ID | old section | type | labels | first words | decision | new location / reason |\n|---|---|---|---|---|---|---|\n')
        f.write('\n'.join(rows) + '\n')
    print(n, 'rows written')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
