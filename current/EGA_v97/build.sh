#!/usr/bin/env bash
set -eo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 build.py
if [[ -f ../EGA_v28/scripts/tex_environment.sh ]]; then
  source ../EGA_v28/scripts/tex_environment.sh
fi
mkdir -p build
compile_book() {
  local doc="$1" out="$2" pass
  local -a flags
  for pass in 1 2 3; do
    flags=()
    if [[ "$pass" -lt 3 ]]; then flags=(-no-pdf); fi
    xelatex -output-directory=build -interaction=nonstopmode -halt-on-error "${flags[@]}" "$doc.tex" > "build/$doc.pass$pass.txt" || { tail -45 "build/$doc.pass$pass.txt"; return 1; }
    echo "$doc pass $pass completed"
  done
  cp "build/$doc.pdf" "$out"
}
if [[ ${1:-} == --booklet ]]; then
  compile_book adic adic.pdf
  compile_book cycles cycles.pdf
  exit
fi
compile_book single main.pdf &
pid=$!
compile_book adic adic.pdf
compile_book cycles cycles.pdf
wait "$pid"
