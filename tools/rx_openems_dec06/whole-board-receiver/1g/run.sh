#!/bin/bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
cg="/sys/fs/cgroup$(cut -d: -f3 /proc/self/cgroup)"
cap=$(cat "$cg/memory.max")
swap=$(cat "$cg/memory.swap.max")
[[ "$cap" =~ ^[0-9]+$ ]] && (( cap <= 3000000000 )) && [[ "$swap" == 0 ]] || exit 12
printf 'memory.max=%s\nmemory.swap.max=%s\n' "$cap" "$swap" > cap-verified.txt
date -u +%FT%TZ > started.utc
exec stdbuf -oL -eL /usr/local/bin/openEMS board.xml --engine=cpu --numThreads=4 >> solve.log 2>&1
