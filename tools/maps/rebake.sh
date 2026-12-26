#!/bin/bash
# live maps: missing pieces back, light anew, into the repo's m/ (the page itself is rebuilt later): bash rebake.sh "2 4 3 5 1"
cd /tmp/claude-0/s/820588600785/scratchpad/mk; L=../qk/rebake.txt; echo "start $(date -u +%T)" >> $L
for I in $1; do
 [ -f map${I}_v.npy ] || timeout 200 python3 fixv.py map$I >> $L 2>&1 || { echo "FIXV FAILED $I" >> $L; continue; }
 timeout 3000 python3 mk2.py map$I $I fin2 > ../qk/rb$I.txt 2>&1; grep -q "pictures \[" ../qk/rb$I.txt && echo "map$I $(tail -n 1 ../qk/rb$I.txt) $(date -u +%T)" >> $L || echo "BAKE FAILED $I" >> $L
done; echo "all $(date -u +%T)" >> $L
