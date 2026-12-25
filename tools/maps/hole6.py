# what lies along the rays of a picture: python3 hole6.py file x y z yaw pitch fov W H "[[px,py],…]"
import sys,json,math,numpy as np
from zfj import world
import rt
f,x,y,z,yaw,pit,fov,W,H,P=sys.argv[1:11];x,y,z,yaw,pit,fov,W,H=[float(q) for q in (x,y,z,yaw,pit,fov,W,H)]
h,D,V,F,L,K,C,O=world(f);R=rt.RT(V,F)
N=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])
a,b=math.radians(yaw),math.radians(pit)
for px,py in json.loads(P):
    t=math.tan(math.radians(fov)/2);u=(px/W*2-1)*t*W/H;v=(1-py/H*2)*t
    d=np.array([u,v*math.cos(b)+math.sin(b),v*math.sin(b)-math.cos(b)]);d=np.array([d[0]*math.cos(a)+d[2]*math.sin(a),d[1],-d[0]*math.sin(a)+d[2]*math.cos(a)]);d/=np.linalg.norm(d)
    o=np.array([x,y,z],float);s=0;out=[]
    for k in range(8):
        q=R.hit((o+d*(s+.001))[None].astype(np.float32),d[None].astype(np.float32));i=int(q[0][0]);
        if i<0 or i==4294967295: out.append('none');break
        s+=float(q[1][0])+.001;p=o+d*s;out.append('%s %.2f (%.2f,%.2f,%.2f) lay %d obj %d'%('F' if N[i]@d<0 else 'b',s,*p,int(L[i]),int(O[i])))
        if N[i]@d<0: break
    print(px,py,np.round(d,2),out)
