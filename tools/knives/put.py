# puts the new meshes, lengths and grips into the page
import json,re,sys
S='/tmp/claude-0/s/820588600785/scratchpad/kf/';f='/home/user/horrer/index.html';s=open(f).read();sys.path.insert(0,S)
from kmake import NEW;from kgeo import OLD
i0=s.index('const GLM={')
if 'g' in sys.argv[1:]:
    for kt,k in {0:'kn0',1:'kn1',2:'kn2',3:'kn3',4:'kn4',5:'kn5',6:'kuk',7:'kn6'}.items():
        d=json.load(open(S+f'g_{kt}.json'));i=s.index('\n'+k+':{"mn"',i0)+1;j=s.index('}',i)+1;n=k+':'+json.dumps(d,separators=(',',':'));print(k,j-i,'->',len(n));s=s[:i]+n+s[j:]
def num(x): t=('%.4f'%x).rstrip('0').rstrip('.');return t.replace('0.','.',1) if t.startswith(('0.','-0.')) else t
import numpy as np
BF={b:(lambda P:-P[:,2].min()/(P[:,2].max()-P[:,2].min()))(np.load(S+f'kg_{b}.npz')['P']) for b in range(8)}
i=s.index('const KGL={');j=s.index('};',i)+2;s=s[:i]+'const KGL={'+','.join(f"{a}:['{OLD[b][0]}',{num(NEW[b])},{num(BF[b])}]" for a,b in ((6,6),(0,0),(1,1),(2,2),(3,3),(4,4),(5,5),(7,7),(8,5)))+'};'+s[j:]
R=json.load(open(S+'rows.json'))
for k,r in R.items():
    i=s.index('\nk'+k+':[[')+1;j=s.index(']]',i)+2;s=s[:i]+f'k{k}:[['+','.join(num(x) for x in r)+']]'+s[j:]
open(f,'w').write(s);print(len(s))
