#!/bin/bash
# quick chain for looking: bash chf.sh map6 6     (model, light in "fast" quality, into the page); log qk/chf_map6.txt
cd /tmp/claude-0/s/820588600785/scratchpad/mk; M=$1; I=$2; L=../qk/chf_$M.txt; echo "start $(date -u +%T)" > $L
rm -f ${M}_rc.npz; timeout 400 python3 mk1.py $M > ../qk/mk1_$M.txt 2>&1 || { echo "MK1 FAILED" >> $L; tail -n 4 ../qk/mk1_$M.txt >> $L; exit 1; }
echo "mk1 $(date -u +%T)" >> $L; (bash chk.sh $M; python3 runder.py $M > ../qk/chk_$M/runder.txt 2>&1) > /dev/null 2>&1 &
timeout 1500 python3 mk2.py $M $I fast$I fast > ../qk/m${I}f.txt 2>&1; tail -n 1 ../qk/m${I}f.txt >> $L; grep -q "pictures \[" ../qk/m${I}f.txt || { echo "BAKE FAILED" >> $L; exit 1; }
cd ..; bash putmap.sh $I fast$I renav >> $L 2>&1; echo "all $(date -u +%T)" >> $L
