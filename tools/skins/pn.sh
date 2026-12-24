#!/bin/bash
# paint ids with four processes and make the pictures of the rows: ./pn.sh "ids for each of up to four processes" ...
cd /tmp/claude-0/s/820588600785/scratchpad/sk; export OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
for a in "$@"; do (python3 n120.py $a 2>&1 | grep -v Fontconfig | grep -v ' s [0-9]* + ') & done; wait
