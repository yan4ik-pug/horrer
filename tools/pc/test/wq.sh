cd /tmp/claude-0/s/820588600785/scratchpad/pc; TAG=$1; N=$2; shift 2; WD=err+all,fixme-all ./w.sh $((N+4)) out/Shturm-win32-x64/Shturm.exe --user-data-dir="C:\\ud_$TAG" "$@" > wexe_$TAG.log 2>&1 &
for i in 1 2 3; do sleep $((N/3)); import -window root shot/wexe_${TAG}_$i.png 2>/dev/null; done; xwininfo -root -tree 2>/dev/null | head -30 > wexe_$TAG.win; wait
