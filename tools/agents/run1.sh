#!/bin/bash
# one agent from the high model to the painted light one
cd /tmp/claude-0/s/820588600785/scratchpad/ag
n=$1; A=agent; B=pa; case $n in a*) A=agent2; B=pa2;; esac; { [ "$2" = skip ] || { [ "$2" = all ] && python3 ${A}.py $n; python3 low.py $n; }; } > log_$n.txt 2>&1 && python3 bk.py $n >> log_$n.txt 2>&1 && python3 ${B}.py $n >> log_$n.txt 2>&1 && python3 tv.py $n v_$n.jpg >> log_$n.txt 2>&1; tail -2 log_$n.txt
