#!/bin/bash
set -u
cd -- "$(dirname -- "$0")"
cg="/sys/fs/cgroup$(cut -d: -f3 /proc/self/cgroup)"
mem=$(cat "$cg/memory.max"); swap=$(cat "$cg/memory.swap.max")
[[ "$mem" =~ ^[0-9]+$ ]] && (( mem <= 3000000000 )) && [[ "$swap" == 0 ]] || exit 12
printf 'memory.max=%s\nmemory.swap.max=%s\n' "$mem" "$swap" > cap-verified.txt
if (( $# == 0 )); then set -- baseline-cpu baseline-sse; fi
for n in "$@"; do
 case "$n" in *-cpu) engine=cpu;; *-sse) engine=multithreaded;; *) exit 20;; esac
 (
 cd -- "$n"
 date -u +%FT%TZ > started.utc
 /usr/bin/time -f 'wall=%e user=%U system=%S peak_rss_kb=%M' -o timing.txt stdbuf -oL -eL /usr/local/bin/openEMS line.xml --engine="$engine" --numThreads=4 > solve.log 2>&1
 rc=$?
 printf '%s %s\n' "$rc" "$(date -u +%FT%TZ)" > case.receipt
 )
done
date -u +%FT%TZ > batch.done
