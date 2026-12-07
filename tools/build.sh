#!/usr/bin/env bash
# Usage: tools/build.sh <chapter-dir> "<Book title>"  -> <chapter-dir>/<dir>.pdf and .html
set -euo pipefail
DIR="$1"; TITLE="$2"; HERE="$(cd "$(dirname "$0")" && pwd)"
NAME="$(basename "$DIR")"
OUT_HTML="$DIR/$NAME.html"; OUT_PDF="$DIR/$NAME.pdf"
pandoc $(ls "$DIR"/ch[0-9]*.md | sort) -f gfm -t html5 --standalone --toc --toc-depth=1 \
  --metadata title="$TITLE" --css "$HERE/style.css" --embed-resources \
  -V title-prefix="" -o "$OUT_HTML" 2>/dev/null || \
pandoc $(ls "$DIR"/ch[0-9]*.md | sort) -f gfm -t html5 --standalone --toc --toc-depth=1 \
  --metadata title="$TITLE" -H <(echo "<style>"; cat "$HERE/style.css"; echo "</style>") -o "$OUT_HTML"
node "$HERE/to_pdf.js" "$OUT_HTML" "$OUT_PDF"
echo "built $OUT_PDF"
