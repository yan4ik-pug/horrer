"""walk grid round a place: python3 navl.py map6 x0 z0 x1 z1 y [tol] ; '#' no floor, '.' floor but not walkable, 'o' reached"""
import sys,pickle,importlib,numpy as np
n=sys.argv[1];importlib.import_module(n);M,N,*_=pickle.load(open(n+'_1.pk','rb'))
x0,z0,x1,z1,y=map(float,sys.argv[2:7]);tol=float(sys.argv[7]) if len(sys.argv)>7 else .7
H,ok,S,X,Z,st=N['H'],N['ok'],N['std'],N['x0'],N['z0'],float(N['st'])
xs=np.arange(int((x0-X)/st),int((x1-X)/st)+1);zs=np.arange(int((z0-Z)/st),int((z1-Z)/st)+1)
print('      '+' '.join('%5.1f'%(X+(i+.5)*st) for i in xs))
for j in zs:
    r=''
    for i in xs:
        c='    # '
        for l in range(H.shape[2]):
            h=H[i,j,l]
            if np.isfinite(h) and abs(h-y)<tol: c='%4.1f%s '%(h,'o' if ok[i,j,l] else ('s' if S[i,j,l] else '.'));break
        r+=c
    print('%6.1f'%(Z+(j+.5)*st)+r)
