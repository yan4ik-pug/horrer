#!/bin/bash
# the Linux build against the test site on a screen of its own: bash lx.sh seconds TAG W H script.js [fresh]
cd /tmp/claude-0/s/820588600785/scratchpad; SHT_SITE=http://127.0.0.1:8791/s/ SHT_RAW=http://127.0.0.1:8791/r SHT_API=http://127.0.0.1:8791/a NOPX=1 HTTPS_PROXY= HTTP_PROXY= https_proxy= http_proxy= THEN=$5 timeout $1 xvfb-run -a -s "-screen 0 $3x$4x24" bash -c "openbox 2>/dev/null & sleep .4; node pc/t1.js $2 $3 $4 $6"
