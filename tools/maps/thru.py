"""all layers along rays from an eye through a target, pitch steps: python3 thru.py map2 "[x,y,z,X,Y,Z]" d0 d1 n"""
import sys,pickle,importlib,json,math,numpy as np
from rt import RT
name=sys.argv[1];importlib.import_module(name);a=json.loads(sys.argv[2]);d0,d1,n=float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5])
M,N,D,vo,v,nb=pickle.load(open(f'{name}_1.pk','rb'));F=D['F'];K=D['K'][F[:,0]];sol=F[K<1.5];V=D['V'];rt=RT(V,sol);g=np.cross(V[sol[:,1]]-V[sol[:,0]],V[sol[:,2]]-V[sol[:,0]]);g/=np.linalg.norm(g,axis=1)[:,None]+1e-12;ob=vo[sol[:,0]]
nm=lambda o:'wall' if o<nb else '/'.join(str(q) for q in M.inst[o-nb]['k'][:3])
e=np.array(a[:3],float);u=np.array(a[3:])-e;h=math.hypot(u[0],u[2]);p0=math.degrees(math.atan2(u[1],h));u=u/h
for q in np.linspace(d0,d1,n):
    p=math.radians(p0+q);d=np.array([u[0]*math.cos(p),math.sin(p),u[2]*math.cos(p)]);o=e.copy();t=0;L=[]
    for _ in range(9):
        i,t2,_a,_b=rt.hit(o[None].astype(np.float32),d[None].astype(np.float32))
        if i[0]<0: L.append('sky');break
        t+=t2[0]+.004;o=e+d*t;fr=(g[i[0]]*d).sum()<=0;L.append(('+' if fr else '-')+nm(ob[i[0]])+'@'+','.join('%.1f'%c for c in e+d*t))
        if fr: break
    print('%.2f'%(p0+q),' '.join(L))
