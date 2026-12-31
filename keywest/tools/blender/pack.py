# Складає props.js і частини автопарку (w c1 c2 c3 c4 t m) у models.js; для далеких коліс робить спрощену копію.  python3 pack.py тека_з_виходами ../../models.js
import sys,json,base64,re,numpy as np
D,O=sys.argv[1:3]
rd=lambda f:json.loads(re.search(r'const \w+=(.*);\s*$',open(f'{D}/{f}').read(),re.S).group(1))
de=lambda s,t:np.frombuffer(base64.b64decode(s),t);b64=lambda a:base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()
def low(p,cell):
    P=de(p['p'],'<i2').reshape(-1,3)*p['s'];N=de(p['q'],'i1').reshape(-1,3).astype(float);C=de(p['c'],'u1').reshape(-1,4);T=de(p['i'],'<u2').reshape(-1,3)
    key=np.c_[np.floor(P/cell).astype(int),C[:,3],(N@np.array([0,0,1])>-20).astype(int)];u,inv=np.unique(key,axis=0,return_inverse=True);inv=inv.ravel();n=len(u);w=np.bincount(inv,minlength=n)[:,None]
    av=lambda A:np.stack([np.bincount(inv,A[:,k],n) for k in range(A.shape[1])],1)/w
    p2=av(P);n2=av(N);n2/=np.linalg.norm(n2,axis=1)[:,None]+1e-6;c2=np.c_[av(C[:,:3].astype(float)),u[:,3]];rep=np.zeros(n,int);d=np.linalg.norm(P-p2[inv],axis=1);o=np.argsort(-d);rep[inv[o]]=o
    t=inv[T];t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])];_,ix=np.unique(np.sort(t,1),axis=0,return_index=True);t=t[ix];us,t=np.unique(t,return_inverse=True);t=t.reshape(-1,3);p2,n2,c2,rep=p2[us],n2[us],c2[us],rep[us]
    s=float(np.abs(p2).max())/32767;r=dict(n=len(us),t=len(t),s=s,i=b64(t.astype('<u2')),p=b64(np.round(p2/s).astype('<i2')),q=b64(np.round(n2*127).astype('i1')),c=b64(np.round(c2).astype('u1')))
    if 'si' in p:r['si']=b64(de(p['si'],'u1').reshape(-1,4)[rep]);r['sw']=b64(de(p['sw'],'u1').reshape(-1,4)[rep])
    return r
import os
CA={}
for f in 'w c1 c2 c3 c4 t m'.split():CA.update(rd(f+'.js'))
for k in CA:
    if k.startswith('wheel'):CA[k]['lo']=low(CA[k]['m'],.24);print(k,CA[k]['m']['t'],CA[k]['lo']['t'])
PR=rd('props.js') if os.path.exists(D+'/props.js') else json.loads(re.search(r'const PROPS=(.*);',open(O).read()).group(1))
s='// Моделі, зроблені в Blender скриптами з tools/blender\n'+''.join(f'const {n}={json.dumps(o,separators=(",",":"))};\n' for n,o in(('PROPS',PR),('CARM',CA)));open(O,'w').write(s);print(len(s))
