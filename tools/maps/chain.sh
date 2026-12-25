#!/bin/bash
# whole chain of a map: bash chain.sh map5 5 fin   (mk1, checks, light, into the page)
cd /tmp/claude-0/s/820588600785/scratchpad/mk; M=$1; I=$2; T=$3; L=../qk/chain_$M.txt; echo "start $(date -u +%T)" > $L
timeout 400 python3 mk1.py $M > ../qk/mk1_$M.txt 2>&1 || { echo "MK1 FAILED" >> $L; tail -n 5 ../qk/mk1_$M.txt >> $L; exit 1; }
echo "mk1 $(date -u +%T)" >> $L; bash chk.sh $M > ../qk/chk_$M.log 2>&1; grep -c "FLOOR OF A" ../qk/chk_$M/reachall.txt >> $L; head -c 300 ../qk/chk_$M/sight.txt >> $L; head -c 200 ../qk/chk_$M/s2s.txt >> $L; python3 runder.py $M >> $L 2>&1
timeout 3000 python3 mk2.py $M $I $T > ../qk/m$I.txt 2>&1; tail -n 1 ../qk/m$I.txt >> $L; grep -q "pictures \[" ../qk/m$I.txt || { echo "BAKE FAILED" >> $L; exit 1; }
cd ..; bash putmap.sh $I $T renav >> ${L#../} 2>&1; echo "all $(date -u +%T)" >> ${L#../}
