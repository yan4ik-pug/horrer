"""random places to look at: python3 rspots.py map1 seed count -> json of [x,y,z,yaw,pitch]"""
import sys,pickle,importlib,numpy as np,json
from rt import RT
name=sys.argv[1];importlib.import_module(name);M,N,D,vo,v,nb=pickle.load(open(f'{name}_1.pk','rb'));K=D['K'];R=RT(D['V'],D['F'][K[D['F'][:,0]]<1.5]);r=np.random.default_rng(int(sys.argv[2]));H,ok=N['H'],N['ok'];C=np.argwhere(ok);O=[]
while len(O)<int(sys.argv[3]):
    i,j,l=C[r.integers(len(C))];p=np.array([N['x0']+(i+.5)*.5,H[i,j,l],N['z0']+(j+.5)*.5]);y=r.uniform(0,360);b=None
    for k in range(12):
        a=np.radians(y+30*k);d=np.array([[-np.sin(a),0,-np.cos(a)]],np.float32);h=min([R.hit((p+[0,1.6,0])[None].astype(np.float32),np.array([[-np.sin(a+o),0,-np.cos(a+o)]],np.float32))[0][0] if hasattr(R,'hit') else 0 for o in (-.4,0,.4)])
        if b is None or h>b[0]: b=(h,y+30*k)
    if b[0]<4 or any(np.hypot(p[0]-q[0],p[2]-q[2])<9 for q in O): continue
    O.append([round(float(p[0]),1),round(float(p[1]),1),round(float(p[2]),1),round((b[1]+180)%360-180),int(r.integers(-6,9))])
print(json.dumps(O))
