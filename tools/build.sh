#!/usr/bin/env bash
# Usage: tools/build.sh <section-dir> "<Title>"
#   Optional: <section-dir>/figs/figs.tsv (from extract_figs.py) -> figures appended to each chapter.
set -euo pipefail
DIR="$(cd "$1" && pwd)"; TITLE="$2"; HERE="$(cd "$(dirname "$0")" && pwd)"
NAME="$(basename "$DIR")"; OUT_HTML="$DIR/$NAME.html"; OUT_PDF="$DIR/$NAME.pdf"
TMP="$(mktemp -d)"
for f in $(ls "$DIR"/ch[0-9]*.md | sort); do
  base=$(basename "$f" .md); key=$(echo "${base#ch}" | tr a-z A-Z)
  cat "$f" > "$TMP/$base.md"
  if [ -f "$DIR/figs/figs.tsv" ]; then
    figs=$(awk -F'\t' -v k="$key" '{split($1,a,"_"); if (a[2]==k) print $1}' "$DIR/figs/figs.tsv" | sort)
    if [ -n "$figs" ]; then
      printf '\n\n## Figures (from the book)\n\n' >> "$TMP/$base.md"
      for g in $figs; do printf '<div class="fig"><img src="%s/figs/%s"></div>\n\n' "$DIR" "$g" >> "$TMP/$base.md"; done
    fi
  fi
done
pandoc $(ls "$TMP"/ch*.md | sort) -f gfm -t html5 --standalone --toc --toc-depth=1 \
  --metadata title="$TITLE" --css "$HERE/style.css" --embed-resources -o "$OUT_HTML"
node "$HERE/to_pdf.js" "$OUT_HTML" "$OUT_PDF"
rm -rf "$TMP"
echo "built $OUT_PDF"
