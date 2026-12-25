#!/bin/bash
# all checks of a map in two lanes: bash lanes5.sh 5
cd /tmp/claude-0/s/820588600785/scratchpad; M=$1; O=qk/ln$M; rm -rf $O; mkdir -p $O
( timeout 150 node v2/t5.js $M 78 1 > $O/t5_1.txt 2>&1; timeout 150 node v2/t5.js $M 78 3 > $O/t5_3.txt 2>&1; SIDE=0 timeout 150 node sim2.js testA.html $M 1 5 105 > $O/sim0.raw 2>&1; python3 pr2.py < $O/sim0.raw > $O/sim0.txt 2>&1; echo done > $O/A ) &
( timeout 100 node t118.js testA.html > $O/t118.txt 2>&1; timeout 100 node err.js > $O/err.txt 2>&1; timeout 118 node v2/d4.js $M > $O/d4.txt 2>&1; timeout 150 node v2/d5.js $M $(seq -s, 0 10) > $O/d5.txt 2>&1; timeout 118 node v2/pf.js $M > $O/pf.txt 2>&1; SIDE=1 timeout 150 node sim2.js testA.html $M 1 5 105 > $O/sim1.raw 2>&1; python3 pr2.py < $O/sim1.raw > $O/sim1.txt 2>&1; echo done > $O/B ) &
wait
