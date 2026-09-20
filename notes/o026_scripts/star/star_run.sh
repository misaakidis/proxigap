#!/bin/sh
# Start or RESUME the (star') enumeration.  Safe to run again after any stop: finished jobs are read back from run_bkz60/done.log.
# Usage: ./star_run.sh [threads]      (default 5, at the lowest CPU priority).  Stop with:  pkill -TERM -x star_count
cd "$(dirname "$0")" || exit 1
[ -x ./star_count ] || gcc -O3 -march=native -fopenmp -o star_count star_count.c -lm || exit 1
if pgrep -x star_count >/dev/null; then echo "star_count is already running"; exit 0; fi
nohup nice -n 19 ./star_count run basis_bkz60v.txt run_bkz60 "${1:-5}" 100000 >> run_bkz60.stdout 2>&1 &
echo "started; follow run_bkz60/progress.log and run_bkz60/findings.log"
