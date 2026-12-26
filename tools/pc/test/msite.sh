#!/bin/bash
# a test site of the present page with the insides open (window._T): bash msite.sh -> pc/site
S=/tmp/claude-0/s/820588600785/scratchpad; python3 /home/user/horrer/tools/app/site.py $S/pc/site > /dev/null; python3 - <<'P'
import re,json,hashlib
S='/tmp/claude-0/s/820588600785/scratchpad/';t=open(S+'test.html',encoding='utf8').read();i=t.index('window._T={');j=t.index('resetRound();requestAnimationFrame(loop);',i);T=t[i:j]
p=S+'pc/site/index.html';s=open(p,encoding='utf8').read();a='resetRound();requestAnimationFrame(loop);';assert s.count(a)==1;s=s.replace(a,T+a);open(p,'w',encoding='utf8').write(s)
b=s.encode();q=S+'pc/site/pc.json';m=json.load(open(q));m['files']['index.html']=[hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest(),len(b)];m['id']=hashlib.sha1(json.dumps(m['files']).encode()).hexdigest();json.dump(m,open(q,'w'))
print('site',m['id'][:8],len(b))
P
