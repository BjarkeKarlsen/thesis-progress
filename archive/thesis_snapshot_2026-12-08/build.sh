#!/usr/bin/env bash
# Builds the thesis and the appendices. Source stays in place, the build
# files go to aux/ and the PDFs to pdf/ (both ignored by git).
#   ./build.sh              main.pdf
#   ./build.sh A B          main not built, Appendices/A.*.tex and B.*.tex
#   ./build.sh Chapters/2.Introduction.tex   any single .tex file (relative or absolute)
#   ./build.sh all          main and every appendix
#   ./build.sh clean        empty aux/ and pdf/
set -euo pipefail
root="$(cd "$(dirname "$0")" && pwd)"
cd "$root"
mkdir -p aux pdf

if [[ "${1:-}" == clean ]]; then
  rm -rf aux/* pdf/*
  exit 0
fi

run() {
  latexmk -pdf -cd -interaction=nonstopmode -halt-on-error \
    -auxdir="$root/aux" -outdir="$root/pdf" "$@"
}

if [[ $# -eq 0 ]]; then
  run main.tex
elif [[ "$1" == all ]]; then
  run main.tex
  for f in Appendices/[A-Z].*.tex; do
    [[ "$f" == *V1.tex ]] || run "$f"
  done
elif [[ "$1" == *.tex ]]; then
  for f in "$@"; do run "$f"; done
else
  for letter in "$@"; do
    for f in Appendices/"$letter".*.tex; do
      [[ "$f" == *V1.tex ]] || run "$f"
    done
  done
fi
