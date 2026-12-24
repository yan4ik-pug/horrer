"""walkable squares of a level: python3 lvl.py map2 x0 z0 x1 z1 y"""
import sys,pickle,importlib,numpy as np
n=sys.argv[1];importlib.import_module(n);M,N,*_=pickle.load(open(n+'_1.pk','rb'));a=[float(v) for v in sys.argv[2:7]]
H,ok,st,x0,z0=N['H'],N['ok'],float(N['st']),N['x0'],N['z0']
i0,i1=int((a[0]-x0)/st),int((a[2]-x0)/st);j0,j1=int((a[1]-z0)/st),int((a[3]-z0)/st)
print('x from',x0+(i0+.5)*st)
for j in range(j0,j1):
    r=''
    for i in range(i0,i1):
        c=' '
        for l in range(H.shape[2]):
            if abs(H[i,j,l]-a[4])<1.3 and H[i,j,l]>-90: c=('O' if abs(H[i,j,l]-a[4])<.1 else 'o') if ok[i,j,l] else 'x'
        r+=c
    print('%7.2f'%(z0+(j+.5)*st),r)
for q in M.ramps: print('ramp',q['b'],q['y0'],q['y1'],q['ax'])
