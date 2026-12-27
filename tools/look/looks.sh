# bash q5/looks.sh tag map "views" "js…" : in the background, result look_tag.jpg
cd /tmp/claude-0/s/820588600785/scratchpad; t=$1; shift; timeout 110 node q5/look.js $1 $t "$2" "${@:3}" 2>&1 | grep -v 'agent-proxy\|game.test\|If a host\|Use the Read' > q5/look_$t.log
