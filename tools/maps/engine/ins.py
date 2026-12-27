# puts v2a.js, v2b.js, v2c.js into the page in place of the block that is there
import re
D='/tmp/claude-0/s/820588600785/scratchpad/v2/';G='/home/user/horrer/index.html'
js=''.join(open(D+f,encoding='utf8').read() for f in ('v2a.js','v2d.js','v2e.js','v2b.js','v2s.js','v2p.js','v2g.js','v2c.js','v2r.js'))
import os,json,re as _r
H='/home/user/horrer/'
def head(i):
    t=open(H+f'm/{i}.json').read(400000);k=t.index('"lay":');return json.loads(t[k+6:t.index(']',k)+1])
M=[i for i in range(7) if os.path.exists(H+f'm/{i}.json')];L=[head(i) if i in M else [] for i in range(max(M)+1)]
z=json.dumps(dict(m=[[os.path.getsize(H+f'm/{i}'+e) for e in ('.json','l.jpg','g.jpg')] if i in M else [] for i in range(max(M)+1)],t={n:os.path.getsize(H+f't2/{n}.webp') for n in sorted({n for l in L for n in l})},l=L),separators=(',',':'))
js=_r.sub(r'/\*<v2z>\*/.*?/\*</v2z>\*/',lambda m:'/*<v2z>*/'+z+'/*</v2z>*/',js,flags=_r.S);print(z[:200])
js=js.replace('V2.set(w.x','@@.set(w.x');js=re.sub(r'\bV2\b','BM',js).replace('@@','V2');js=re.sub(r'\bRH\b','RHT',js)
s=open(G,encoding='utf8').read();a=s.index('// ===== big maps built of ready models');b=s.index('\n// the map that was picked last is loaded first\n',a);s=s[:a]+js+s[b+1:];open(G,'w',encoding='utf8').write(s);print('in',len(js))
