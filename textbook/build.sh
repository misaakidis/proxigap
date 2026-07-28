#!/usr/bin/env bash
# textbook/build.sh — build the companion textbook. Mirrors ../tex/build.sh and
# the same environment quirks documented in textbook/README.md and ../tex/README.md
# (no bibtex, only biber; amsthm/mathtools/cleveref not confirmed installed).
#
# Usage:
#   ./build.sh            build main.pdf (pdflatex, biber, pdflatex x2)
#   ./build.sh clean       remove generated files (keeps main.pdf)
#   ./build.sh distclean   remove generated files AND main.pdf
set -euo pipefail
cd "$(dirname "$0")"

DOC=main
GENERATED=("$DOC.aux" "$DOC.log" "$DOC.out" "$DOC.toc" "$DOC.bcf" "$DOC.bbl" \
           "$DOC.blg" "$DOC.run.xml" "$DOC.fls" "$DOC.fdb_latexmk" "$DOC.synctex.gz" \
           missfont.log build1.log build2.log build3.log)

clean() { rm -f "${GENERATED[@]}"; }

case "${1:-}" in
  clean)
    clean
    echo "cleaned generated files (kept $DOC.pdf)"
    exit 0
    ;;
  distclean)
    clean
    rm -f "$DOC.pdf"
    echo "cleaned generated files and $DOC.pdf"
    exit 0
    ;;
  "") ;; # fall through to build
  *)
    echo "usage: $0 [clean|distclean]" >&2
    exit 1
    ;;
esac

for tool in pdflatex biber; do
  command -v "$tool" >/dev/null 2>&1 || { echo "error: $tool not found on PATH" >&2; exit 1; }
done

echo "== pdflatex (pass 1) =="
pdflatex -interaction=nonstopmode -halt-on-error "$DOC.tex"

echo "== biber =="
biber "$DOC"

echo "== pdflatex (pass 2, resolves bibliography) =="
pdflatex -interaction=nonstopmode -halt-on-error "$DOC.tex"

echo "== pdflatex (pass 3, settles cross-references) =="
pdflatex -interaction=nonstopmode -halt-on-error "$DOC.tex"

echo
echo "built $DOC.pdf ($(pdfinfo "$DOC.pdf" 2>/dev/null | awk '/^Pages:/{print $2}') pages)"
