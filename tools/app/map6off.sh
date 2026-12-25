#!/bin/bash
# map 6 out of the page and of the repo folders (a release without it): bash bt/map6off.sh ; back: bash bt/map6on.sh
cd /tmp/claude-0/s/820588600785/scratchpad; G=/home/user/horrer
python3 - <<'P'
s=open('v2/v2c.js').read();i=s.index('const V2LK=[');j=s.index('];',i);k=s.rindex(',\n {fill:',i,j);e=s[k:j];assert 'top:0x35568f' in e;open('bt/v2lk6.txt','w').write(e);open('v2/v2c.js','w').write(s[:k]+s[j:]);print('entry out')
P
[ -f $G/m/6.json ] && mv $G/m/6.json $G/m/6l.jpg $G/m/6g.jpg bt/m6b/live/; for t in rivet glz gblk clink atlf; do [ -f $G/t2/$t.webp ] && mv $G/t2/$t.webp bt/m6b/live/; done
python3 v2/ins.py | tail -1; python3 bt/ins.py | tail -1; bash nob.sh | tail -1; ls $G/m | tr '\n' ' '
