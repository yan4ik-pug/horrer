# several scenes at once, two at a time: lines "tag|map|gm|touch(0/1)|W H|script" in q6/multi.txt -> q5/fpv_TAG_*.jpg
cd /tmp/claude-0/s/820588600785/scratchpad; F='agent-proxy\|game.test\|If a host\|Use the Read'
while IFS='|' read -r tag m gm tc wh f; do [ -z "$tag" ] && continue; rm -f q5/fpv_${tag}_*.jpg
 ( if [ "$tc" = 1 ]; then export TOUCH=1; fi; GM=$gm PR=${PR:-.4} timeout 70 node q5/fpv.js $m $tag "$(cat $f)" $wh 2>&1 | grep -v "$F" > q6/m_$tag.log ) &
 while [ "$(jobs -r | wc -l)" -ge 2 ]; do sleep .5; done; done < q6/multi.txt
for i in $(seq 1 60); do sleep 1; [ -z "$(jobs -r)" ] && break; done; tail -n 2 q6/m_*.log | cut -c1-300
