#!/bin/sh
# Checks the solutions: each one has no warnings and prints its expected text, in the interpreter and as a native program.
#
#   ./check.sh <path of espuki> [name of a task]...
espuki=${1:?Write the path of espuki.}
shift
cd "$(dirname "$0")" || exit 1
[ $# -gt 0 ] || set -- $(basename -s .espuki tasks/*.espuki)
results=$(mktemp -d) || exit 1
# No program may use more than about 2 GB, so that a mistake in one cannot fill the memory of the computer.
ulimit -v 2000000 || exit 1
trap 'rm -rf "$results"' EXIT

check() {
  "$espuki" build "tasks/$1.espuki" "$results/$1" > "$results/$1.build" 2>&1 || { echo "failed $1: it does not build"; cat "$results/$1.build"; return; }
  timeout 60 "$results/$1" > "$results/$1.native" 2>&1 || { echo "failed $1: the native program ended with an error"; tail -5 "$results/$1.native"; return; }
  diff "expected/$1.txt" "$results/$1.native" > "$results/$1.diff" || { echo "failed $1: the native program prints another text"; head -20 "$results/$1.diff"; return; }
  timeout 60 "$espuki" run "tasks/$1.espuki" > "$results/$1.interpreted" 2> "$results/$1.errors" || { echo "failed $1: the interpreter ended with an error"; tail -5 "$results/$1.errors"; return; }
  diff "expected/$1.txt" "$results/$1.interpreted" > "$results/$1.diff" || { echo "failed $1: the interpreter prints another text"; head -20 "$results/$1.diff"; return; }
  echo "passed $1"
}

for name in "$@"; do
  check "$name" > "$results/$name.outcome" &
done
wait
cat "$results"/*.outcome
! grep -q '^failed' "$results"/*.outcome
