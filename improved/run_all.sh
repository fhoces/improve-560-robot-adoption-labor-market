#!/bin/bash
# The whole chain. Usage: ./run_all.sh [folder of the author's repository at commit 8b27d565]
# Without the folder, the author's files are fetched from GitHub at that commit. They have no licence, so this
# repository does not hold them. SKIP_FAR=1 leaves out the second start.
set -e -o pipefail
cd "$(dirname "$0")"
C=8b27d56510bd6c26803094687c33c14dd06be50d
mkdir -p logs out
[ -e run ] && { echo "run/ exists already: move it away first"; exit 1; }
if [ -n "$1" ]; then R="$(cd "$1" && pwd)"; else
  mkdir -p package/8b27d565
  curl -sSfL "https://codeload.github.com/humlum/robot_ge/zip/$C" -o package/robot_ge.zip
  unzip -q -n package/robot_ge.zip -d package/8b27d565
  R="$PWD/package/8b27d565/robot_ge-$C"
fi
check() { (cd "$1" && shasum -a 256 -c --quiet "$2") && echo "PASS the author's files are unchanged: $1"; }
check "$R" "$PWD/code/author_files.sha256" | tee logs/files.log
T=$(mktemp -d); code/oct.sh tests/test_standins.m "$R" "$T" < /dev/null 2>&1 | tee logs/tests.log
if grep -q FAIL logs/tests.log; then exit 1; fi
# Copies with an empty output/ folder: the author's stored results are out of reach of the solver.
for s in author far; do mkdir -p run/$s/output; cp -R "$R/code" "$R/input" run/$s/; done
pids=()
for e in 1 2 3; do code/oct.sh code/drive.m "$PWD/run/author" $e author < /dev/null > logs/solve-author-$e.log 2>&1 & pids+=($!); done
if [ -z "$SKIP_FAR" ]; then code/oct.sh code/drive.m "$PWD/run/far" 1 far < /dev/null > logs/solve-far-1.log 2>&1 & pids+=($!); fi
for p in "${pids[@]}"; do wait "$p"; done
code/oct.sh code/drive.m "$PWD/run/author" report < /dev/null > logs/report-author.log 2>&1
code/oct.sh code/start_effect.m "$PWD/run/author" < /dev/null | tee logs/start_effect.log
for s in author far; do (cd run/$s && grep -E " \./(code|input)/" ../../code/author_files.sha256 | shasum -a 256 -c --quiet) && echo "PASS code and input unchanged after the runs: $s"; done | tee -a logs/files.log
if [ -z "$SKIP_FAR" ]; then python3 -I code/compare.py "$R" run/author run/far out | tee logs/compare.log; fi
python3 -I second_check/independent.py "$R/input" run/author/output/geq_NoRobots.mat | tee out/second_check.txt
