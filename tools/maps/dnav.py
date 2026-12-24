"""ways and bodies round a door: python3 dnav.py map2 id[,id] [r]"""
import sys,pickle,importlib,numpy as np
n=sys.argv[1];importlib.import_module(n);M,N,*_=pickle.load(open(n+'_1.pk','rb'));R=float(sys.argv[3]) if len(sys.argv)>3 else 3.
from nav import *
H,ok,st,x0,z0=N['H'],N['ok'],float(N['st']),N['x0'],N['z0'];B=N['box']
for i in map(int,sys.argv[2].split(',')):
    q=M.dor['L'][i];O,Nn=q['O'],q['N'];print('door',i,np.round(O,2),'normal',Nn,'W',q['W'],'angles',q['ai'],q['ao'],'st',q['st'])
    a=int((O[0]-R-x0)/st);b=int((O[0]+R-x0)/st)+1;c=int((O[2]-R-z0)/st);d=int((O[2]+R-z0)/st)+1
    print('      x from',round(x0+(a+.5)*st,2),'rows z')
    for j in range(c,d):
        r=''
        for k in range(a,b):
            v=[(ok[k,j,l],H[k,j,l]) for l in range(H.shape[2]) if abs(H[k,j,l]-O[1])<.8];r+=' .  ' if not v else (' %-3s'%('o' if v[0][0] else 'x')) if abs(v[0][1]-O[1])<.05 else ('%s%.1f'%('o' if v[0][0] else 'x',v[0][1]-O[1]))[:4]
        print('%7.2f'%(z0+(j+.5)*st),r)
    nr=B[(np.abs(B[:,0]-O[0])<B[:,8]+1.6)&(np.abs(B[:,1]-O[2])<B[:,8]+1.6)&(B[:,7]>O[1]+.46)&(B[:,6]<O[1]+1.74)];print(np.round(nr[:14],2))
