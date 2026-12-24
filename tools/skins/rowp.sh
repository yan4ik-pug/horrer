#!/bin/bash
# picture of one row of the new skins (12 cells, 4 columns) : ./rowp.sh row out.jpg [cellW cellH] [yaw]
cd /tmp/claude-0/s/820588600785/scratchpad/sk
K=(sps srj trn isk rys plz gdk srn obr jlo);r=$1;k=${K[$r]};L=""
for c in 0 1 2 3 4 5 6 7 8 9 10 11; do i=$((304+r*12+c)); L="$L[\"$k\",\"o/$i\",\"$i\"],"; done
node pv2.js $2 "[${L%,}]" ${3:-500} ${4:-250} 4 ${5:-0} 0
