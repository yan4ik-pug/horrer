"""doors that stay shut models: how near one can come: python3 shutd.py map1"""
import sys,pickle,importlib,numpy as np
n=sys.argv[1];importlib.import_module(n);M,N,*_=pickle.load(open(n+'_1.pk','rb'));H,ok,st,x0,z0=N['H'],N['ok'],float(N['st']),N['x0'],N['z0'];C=np.argwhere(ok);P=np.stack([x0+(C[:,0]+.5)*st,H[C[:,0],C[:,1],C[:,2]],z0+(C[:,1]+.5)*st],1)
for q in M.inst:
    if q['k'][0] in('door','doorS','doorR'):
        A=q['M'];O=A[:,3];Nn=A[:,2];D=P-O;t=D@Nn;f=(t>-.2)&(np.abs(D[:,1])<1.3);d=np.hypot(D[:,0],D[:,2]);d[~f]=99;i=d.argmin()
        if d[i]<9: print(q['k'][:4],np.round(O,2),'N',np.round(Nn[[0,2]]),'near %.1f'%d[i])
