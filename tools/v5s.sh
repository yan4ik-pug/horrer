#!/bin/bash
# first views from the places of the start: bash v5s.sh map ct|t "0 1 2…" tag
cd /tmp/claude-0/s/820588600785/scratchpad
V=$(python3 - $1 $2 "$3" <<'P'
import json,sys,math
q=json.load(open(f'qk/sp{sys.argv[1]}.txt'))[sys.argv[2]];o=[]
for k in map(int,sys.argv[3].split()): x,y,z=q[k];o.append([x,y,z,round(math.degrees(math.atan2(x,z)),1),-3])
print(json.dumps(o))
P
)
timeout 115 node cam5.js $4 $1 2 700 322 "$V" 2>&1 | grep -v "agent-proxy\|game.test\|If a host\|Use the Read" | cut -c1-200 | tail -2
