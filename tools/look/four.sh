# four looks at once, two at a time: bash q5/four.sh  (reads q5/four.txt: tag|map|views|js…) -> q5/p.jpg
cd /tmp/claude-0/s/820588600785/scratchpad; mapfile -t L < q5/four.txt; T=""
run(){ IFS='|' read -ra A <<< "$1"; rm -f q5/look_${A[0]}.jpg; bash q5/looks.sh "${A[0]}" "${A[1]}" "${A[2]}" "${A[@]:3}"; echo "${A[0]} $(head -c 300 q5/look_${A[0]}.log)"; }
(run "${L[0]}"; [ -n "${L[2]}" ] && run "${L[2]}") & (run "${L[1]}"; [ -n "${L[3]}" ] && run "${L[3]}") & wait
python3 - "${L[@]}" <<'P'
import sys,os
from PIL import Image
D='/tmp/claude-0/s/820588600785/scratchpad/q5/'
ims=[Image.open(D+'look_%s.jpg'%l.split('|')[0]) for l in sys.argv[1:] if l and os.path.exists(D+'look_%s.jpg'%l.split('|')[0])]
W=max(i.size[0] for i in ims);H=max(i.size[1] for i in ims);n=len(ims);c=2 if n>1 else 1;o=Image.new('RGB',(W*c,H*((n+c-1)//c)))
for i,m in enumerate(ims):o.paste(m,((i%c)*W,(i//c)*H))
o.save(D+'p.jpg',quality=86);print(o.size)
P
