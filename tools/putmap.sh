#!/bin/bash
# finished bake into the page: bash putmap.sh 4 fin
cd /tmp/claude-0/s/820588600785/scratchpad; python3 v2/put.py $1 $2 2>&1 | tail -1 | cut -c1-200; (cd mk && [ "$3" = renav ] && python3 renav.py map$1 2>&1 | tail -1 | cut -c1-200); python3 v2/ins.py 2>&1 | tail -1 | cut -c1-120; bash nob.sh 2>&1 | tail -1 | cut -c1-120; ls -la /home/user/horrer/m/$1* | awk '{print $5,$9}'
