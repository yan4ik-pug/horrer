#!/bin/bash
# free views: bash v5b.sh tag cols W H "[[...]]" [map]
cd /tmp/claude-0/s/820588600785/scratchpad; rm -f qk/$1.jpg; node cam5.js $1 ${6:-5} $2 $3 $4 "$5" "" testA.html 2>&1 | tail -1
