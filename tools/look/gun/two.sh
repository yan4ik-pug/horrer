# the same script on a computer and on a phone at once, then one sheet for each: bash q6/two.sh script map "WxH" "WxH"
cd /tmp/claude-0/s/820588600785/scratchpad; F='agent-proxy\|game.test\|If a host\|Use the Read'; m=${2:-0}; A=${3:-1280 720}; B=${4:-956 440}
rm -f q5/fpv_hd_*.jpg q5/fpv_ht_*.jpg
(PR=${PR:-.5} timeout 100 node q5/fpv.js $m hd "$(cat $1)" $A 2>&1 | grep -v "$F" > q6/h1.log) & (PR=${PR:-.6} TOUCH=1 timeout 100 node q5/fpv.js $m ht "$(cat $1)" $B 2>&1 | grep -v "$F" > q6/h2.log) &
for i in $(seq 1 68); do sleep 1.5; [ -z "$(jobs -r)" ] && break; done; cat q6/h1.log q6/h2.log
cd q5; python3 - <<'P'
from PIL import Image
import glob
for t in ('hd','ht'):
    L=sorted(glob.glob(f'fpv_{t}_*.jpg'))
    if not L: continue
    I=[Image.open(f) for f in L];w,h=I[0].size;im=Image.new('RGB',(w*2,h*((len(L)+1)//2)))
    for i,x in enumerate(I): im.paste(x,((i%2)*w,(i//2)*h))
    im.save(f'sheet_{t}.jpg',quality=88);print(t,len(L),im.size)
P
