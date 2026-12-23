cd /tmp/claude-0/s/820588600785/scratchpad/ag
(for n in a0 a2 a4 a6; do bash run1.sh $n all; done) > ra.txt 2>&1 &
(for n in a1 a3 a5 a7; do bash run1.sh $n all; done) > rb.txt 2>&1 &
wait; echo done
