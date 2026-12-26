#!/bin/bash
# publishes the app: builds the folder and pushes it as the branch gh-pages (own history, no force): bash tools/app/pub.sh "message"
set -e; cd "$(dirname "$0")/../.."; O=${SITE_DIR:-/tmp/claude-0/s/820588600785/scratchpad/site/horrer}
git fetch -q origin gh-pages 2>/dev/null && P=$(git rev-parse FETCH_HEAD) || P=
python3 tools/app/site.py "$O"; export GIT_INDEX_FILE=$(mktemp -u); git --work-tree="$O" add -A -f . ':!pc'
# the installer for Windows stays on the branch as it is; a new one: PC=file bash tools/app/pub.sh "message"
if [ -n "$PC" ]; then git update-index --add --cacheinfo "100644,$(git hash-object -w "$PC"),pc/Shturm-Setup.exe"
elif [ -n "$P" ] && git cat-file -e "$P:pc" 2>/dev/null; then git read-tree --prefix=pc/ "$P:pc"; fi
T=$(git write-tree); rm -f "$GIT_INDEX_FILE"; unset GIT_INDEX_FILE
[ -n "$P" ] && [ "$(git rev-parse "$P^{tree}")" = "$T" ] && { echo "nothing new"; exit 0; }
C=$(printf '%s\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_019Y4hJVsS2GWDhnSoXzzvKh\n' "$1" | git commit-tree "$T" ${P:+-p $P})
git push -q origin "$C:refs/heads/gh-pages"; echo "gh-pages $C"
