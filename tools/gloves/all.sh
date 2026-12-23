#!/bin/bash
# the glove from the shape to the pictures
cd /tmp/claude-0/s/820588600785/scratchpad/fp
python3 gshape.py .0006 >/dev/null && python3 genus.py | head -2 && python3 guv.py 6000 90 2>&1 | grep -v "^Info\|^Warn\|^chart" && python3 gbk.py | grep lost && python3 gp.py && python3 expj.py
