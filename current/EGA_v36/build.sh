#!/usr/bin/env bash
# Recreate both self-contained XeLaTeX sources, then compile each three times.
set -eu
cd "$(dirname "$0")"
python3 -B build.py "$@"
if [[ -f ../EGA_v28/scripts/tex_environment.sh ]]; then
  source ../EGA_v28/scripts/tex_environment.sh
fi
for source in single section55-513; do
  for pass in 1 2 3; do
    flags=()
    if [[ "$pass" -lt 3 ]]; then flags=(-no-pdf); fi
    xelatex -interaction=nonstopmode -halt-on-error "${flags[@]}" "$source.tex" > "$source.pass$pass.log.txt" || {
      tail -40 "$source.pass$pass.log.txt"
      exit 1
    }
  done
done
cp single.pdf main.pdf
