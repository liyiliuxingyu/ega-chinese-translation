#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
python3 build.py
if [[ -f ../EGA_v28/scripts/tex_environment.sh ]]; then
  source ../EGA_v28/scripts/tex_environment.sh
fi
for doc in section13-15 section16 single; do
  for pass in 1 2 3; do
    flags=()
    if [[ "$pass" -lt 3 ]]; then flags=(-no-pdf); fi
    xelatex -interaction=nonstopmode -halt-on-error "${flags[@]}" "$doc.tex" > "$doc.pass$pass.txt" || { tail -40 "$doc.pass$pass.txt"; exit 1; }
  done
done
cp single.pdf main.pdf
