#!/bin/bash
# the faces seen from behind come back on all maps, one after another: bash mk/bfall.sh "0 1 2 3 4 5 6"
cd /tmp/claude-0/s/820588600785/scratchpad/mk; mkdir -p ../bt/pre_bk; for i in $1; do cp -n /home/user/horrer/m/$i.json ../bt/pre_bk/; python3 backfix.py $i write > ../qk/bf$i.txt 2>&1 || echo "BACKFIX FAILED $i" >> ../qk/bfall.txt; echo "map $i $(tail -1 ../qk/bf$i.txt | cut -c1-200) $(date -u +%T)" >> ../qk/bfall.txt; done; echo "all $(date -u +%T)" >> ../qk/bfall.txt
