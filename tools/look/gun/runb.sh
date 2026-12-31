F='agent-proxy\|game.test\|If a host\|Use the Read\|^map\|^play'; cd /tmp/claude-0/s/820588600785/scratchpad
r(){ echo "m$1 gm$2 $(GM=$2 timeout 85 node q5/${3:-fpvw}.js $1 bt "$(cat q6/bots.js)" 480 270 2>&1 | grep -v "$F")"; }
(r 0 1 $1; r 6 4 $1)& (r 4 1 $1; r 1 2 $1)& wait
