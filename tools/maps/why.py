"""what lies behind a wall: python3 why.py map0 x z nx nz [y]"""
import sys,pickle,importlib,numpy as np
n=sys.argv[1];importlib.import_module(n);M,N,*_=pickle.load(open(n+'_1.pk','rb'))
from fac import solid_at
x,z,nx,nz=map(float,sys.argv[2:6]);y0=float(sys.argv[6]) if len(sys.argv)>6 else 0.
Nn=np.array([nx,0,nz]);X=np.cross([0,1.,0],Nn);O=np.array([x,y0,z])
print(n,O,'depth down, across -1.6..1.6 (step .2); # solid at all heights, digits: how many of 4 heights are air')
for t in np.arange(.05,3.4,.15):
    r=''
    for u in np.arange(-1.6,1.61,.2):
        P=O-Nn*t+X*u;c=[solid_at(M,(P[0],P[1]+h,P[2])) for h in (.2,1.,1.8,2.4)];r+='#' if all(c) else str(4-sum(c))
    print('%5.2f %s'%(t,r))
for q in M.ramps:
    b=q['b']
    if b[0]-3<x<b[2]+3 and b[1]-3<z<b[3]+3: print('ramp',b,q['y0'],q['y1'],q['ax'])
