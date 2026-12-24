#!/bin/bash
# all checks of a map's model, four at a time: bash chk.sh map3
m=$1; o=../qk/chk_$m; rm -rf $o; mkdir -p $o
( python3 clash.py $m > $o/clash.txt 2>&1; python3 dfront.py $m > $o/dfront.txt 2>&1; python3 comps.py $m > $o/comps.txt 2>&1 ) &
( python3 holes.py $m > $o/holes.txt 2>&1; python3 shutd.py $m > $o/shutd.txt 2>&1 ) &
( python3 sight.py $m > $o/sight.txt 2>&1; python3 s2s.py $m > $o/s2s.txt 2>&1; python3 gatelog.py $m > $o/gatelog.txt 2>&1 ) &
( python3 slits.py $m 1200 > $o/slits.txt 2>&1; python3 reachall.py $m 4 > $o/reachall.txt 2>&1 ) &
wait; echo done > $o/done
