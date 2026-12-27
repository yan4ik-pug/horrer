# lines of commands from a file, two at a time, each with its own log: bash q6/runall.sh file [n]
cd /tmp/claude-0/s/820588600785/scratchpad; F='agent-proxy\|game.test\|If a host\|Use the Read'; mkdir -p q6/log; rm -f q6/log/*; n=0
while IFS= read -r l; do [ -z "$l" ] && continue; n=$((n+1)); k=$(printf %02d $n); ( echo "== $l" > q6/log/$k; timeout ${TMO:-110} bash -c "$l" 2>&1 | grep -v "$F" | tail -n ${LN:-6} | cut -c1-${CW:-400} >> q6/log/$k ) &
 while [ "$(jobs -r | wc -l)" -ge ${2:-2} ]; do sleep .4; done; done < $1
wait; echo done > q6/log/zz
