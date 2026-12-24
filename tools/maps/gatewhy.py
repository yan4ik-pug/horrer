"""why a gate cannot open: python3 gatewhy.py map1 x z   (what stands behind it, from .1 to 6 m)"""
import sys,pickle,importlib,numpy as np,dor
n=sys.argv[1];importlib.import_module(n);M=pickle.load(open(n+'_1.pk','rb'))[0]
C=np.array([[float(a) for a in s.split(',')] for s in sys.argv[2:]])
for c in C:
    best=None
    for p in M.panels:
        if p.kind!='w': continue
        O=p.O;d=np.array([c[0],O[1],c[1]])-O
        if abs(d@p.Nn)>.06: continue
        u=float(d@p.R)
        if not(p.us[0]<=u<=p.us[-1]): continue
        P=np.array([c[0],c[2] if len(c)>2 else 0,c[1]])
        q=M.sol[dor.cells_(M,dor.wbox(P,p.R,p.Nn,-.05,.05,.5,.6,.02,.06))]
        if q.any(): continue
        best=(p,u);X,N=p.R,p.Nn;print('gate',c.tolist(),'N',np.round(N).tolist())
        for w in (2.4,3.0,3.4):
            r=[]
            for t in np.arange(.1,6,.2):
                f=float(M.sol[dor.cells_(M,dor.wbox(P,X,N,-w/2,w/2,.05,2.6,-t-.1,-t))].mean());r.append('#' if f>.999 else '.' if f<.001 else str(int(f*10)))
            print('  w',w,''.join(r))
        cc=[(round(float(o['x']),1),round(float(o['z']),1),round(float(o['hx']),2),round(float(o['hz']),2)) for o in M.col if abs((o['x']-c[0]))+abs(o['z']-c[1])<4.2];print('   things',cc[:12])
