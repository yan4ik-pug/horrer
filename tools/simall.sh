#!/bin/bash
# fights of the bots on every map, both sides: bash simall.sh "0 1 2 3" lane   -> qk/sim_{map}_{side}.txt
cd /tmp/claude-0/s/820588600785/scratchpad
for m in $1; do for s in 0 1; do SIDE=$s timeout 118 node sim2.js testA.html $m 1 8 ${3:-100} 2>/dev/null > qk/sim_${m}_$s.raw; python3 pr2.py < qk/sim_${m}_$s.raw > qk/sim_${m}_$s.txt 2>&1; done; done; echo done > qk/simall_$2
