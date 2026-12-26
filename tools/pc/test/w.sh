#!/bin/bash
# wine in a clean environment with a screen: bash w.sh seconds cmd… (variables SHT_* go through)
D=/tmp/claude-0/s/820588600785/scratchpad/pc; T=$1; shift; env -i HOME=/root PATH=/usr/bin:/bin:/usr/sbin WINEPREFIX=$D/wine WINEARCH=win64 LANG=C.UTF-8 LC_ALL=C.UTF-8 WINEDEBUG=${WD:--all} DISPLAY=$DISPLAY XAUTHORITY=$XAUTHORITY $(env | grep '^SHT_') timeout $T /usr/lib/wine/wine64 "$@"
