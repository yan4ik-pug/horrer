"""floors one could stand on, but that nobody can reach: python3 reachall.py map2 [least m2]"""
import sys,pickle,importlib,numpy as np
n=sys.argv[1];m=importlib.import_module(n);M,N,*_=pickle.load(open(n+'_1.pk','rb'));mn=float(sys.argv[2]) if len(sys.argv)>2 else 5.
import nav
H,ok,st,x0,z0=N['H'],N['ok'],float(N['st']),N['x0'],N['z0'];S=N['std']&~ok if 'std' in N else None
P=[q for q in M.ops if q['a']]
while S.any():
    i,j,l=np.argwhere(S)[0];R=nav.flood(H,S,int(i),int(j),int(l));S&=~R;w=np.argwhere(R)
    if len(w)*st*st<mn: continue
    a,b=w.min(0),w.max(0);y=H[w[:,0],w[:,1],w[:,2]];k=w[len(w)//2];x,z=x0+(k[0]+.5)*st,z0+(k[1]+.5)*st
    under=any(q['b'][0]<=x<=q['b'][2] and q['b'][1]<=z<=q['b'][3] and abs(q['y0']-H[tuple(k)])<.3 for q in P)
    print('%5.1f m2'%(len(w)*st*st),'y %.1f..%.1f'%(y.min(),y.max()),'x %.1f..%.1f z %.1f..%.1f'%(x0+a[0]*st,x0+(b[0]+1)*st,z0+a[1]*st,z0+(b[1]+1)*st),'FLOOR OF A ROOM/YARD' if under else 'top of something')
