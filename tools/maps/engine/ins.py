# puts v2a.js, v2b.js, v2c.js into the page in place of the block that is there
import re
D='/tmp/claude-0/s/820588600785/scratchpad/v2/';G='/home/user/horrer/index.html'
js=''.join(open(D+f,encoding='utf8').read() for f in ('v2a.js','v2d.js','v2e.js','v2b.js','v2c.js'))
js=js.replace('V2.set(w.x','@@.set(w.x');js=re.sub(r'\bV2\b','BM',js).replace('@@','V2');js=re.sub(r'\bRH\b','RHT',js)
s=open(G,encoding='utf8').read();a=s.index('// ===== big maps built of ready models');b=s.index('\nbuildMap(0);\n',a);s=s[:a]+js+s[b+1:];open(G,'w',encoding='utf8').write(s);print('in',len(js))
