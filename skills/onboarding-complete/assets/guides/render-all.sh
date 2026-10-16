#!/bin/bash
# Render the four onboarding guides to A4 PDFs, plus a contact sheet each for checking.
# Usage: render-all.sh <out_dir> [doc ...]   (docs default to all four)
set -e
cd "$(dirname "$0")"
OUT="${1:?out dir}"; shift
mkdir -p "$OUT"
DOCS=("$@"); [ ${#DOCS[@]} -eq 0 ] && DOCS=(parent-guide life-chart child-guide getting-ready)
for d in "${DOCS[@]}"; do
  bash ../../../ebook/scripts/render.sh "$d.html" "$OUT/$d.pdf" >/dev/null
  find "$OUT" -maxdepth 1 -name "$d-pg-*.png" -delete
  pdftoppm -r 30 -png "$OUT/$d.pdf" "$OUT/$d-pg"
  python3 - "$OUT" "$d" <<'EOF'
import sys,glob; from PIL import Image
o,d=sys.argv[1:3]
fs=sorted(glob.glob(f'{o}/{d}-pg-*.png')); ims=[Image.open(f) for f in fs]; w,h=ims[0].size; c=6; r=(len(ims)+c-1)//c
s=Image.new('RGB',(c*(w+8),r*(h+8)),'#888')
for i,im in enumerate(ims): s.paste(im,((i%c)*(w+8),(i//c)*(h+8)))
s.save(f'{o}/{d}-sheet.png'); print(d, len(ims), 'pages')
EOF
done
