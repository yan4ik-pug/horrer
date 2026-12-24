#!/bin/bash
# the five cases: fronts, boxes (two at a time)
cd /tmp/claude-0/s/820588600785/scratchpad/sk; python3 cfront.py 2>&1 | grep -v Fontconfig
(node cbox.js cs/f_a.png cs/b_a.png '#ff3a14' '#ff7a34' '#7a1c16' '#6a4038' & node cbox.js cs/f_b.png cs/b_b.png '#2a7cff' '#5fd0ff' '#1c4684' '#44587a'; wait)
(node cbox.js cs/f_c.png cs/b_c.png '#ffa81c' '#ffc840' '#8a6018' '#7a6a44' & node cbox.js cs/f_d.png cs/b_d.png '#ff4a80' '#ffb050' '#a83264' '#7a4a5c'; wait)
node cbox.js cs/f_e.png cs/b_e.png '#8a3cff' '#b878ff' '#48288c' '#5a4a7c'
python3 - <<'P'
from PIL import Image
W=Image.new('RGB',(5*300,284+240))
for i,k in enumerate('abcde'):
    q=Image.open(f'cs/b_{k}.png').convert('RGB');W.paste(q.resize((300,284),Image.LANCZOS),(i*300,0))
c=Image.open('../qk/cimg.jpg');W.paste(c.crop((0,0,1500,240)),(0,284));W.save('../qk/bx2.jpg',quality=90)
P
