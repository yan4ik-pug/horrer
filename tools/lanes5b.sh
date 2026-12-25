#!/bin/bash
# second half of the checks: bash lanes5b.sh 5
cd /tmp/claude-0/s/820588600785/scratchpad; M=$1; O=qk/ln$M; mkdir -p $O
while pgrep -f "lanes5.sh" > /dev/null; do sleep 1; done
( timeout 150 node v2/d5.js $M $(seq -s, 11 20) > $O/d5b.txt 2>&1; timeout 150 node v2/d5.js $M $(seq -s, 21 30) > $O/d5c.txt 2>&1; timeout 118 node lay.js testA.html 956 440 > $O/lay.txt 2>&1; echo done > $O/C ) &
( timeout 118 node v2/t9.js > $O/t9.txt 2>&1; timeout 118 node mlt.js testA.html MLT5 $M 1 1 956 440 > $O/mlt.txt 2>&1; timeout 118 node scr.js testA.html > $O/scr.txt 2>&1; echo done > $O/D ) &
wait
