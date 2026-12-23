"""python look.py map0 '[[x,y,z,yaw,pitch,fov],..]' cols W H ao"""
import sys,json
from full import load
import pre
g=load(sys.argv[1]+'.npz');V=json.loads(sys.argv[2]);a=sys.argv[3:];cols=int(a[0]) if a else 2;W_=int(a[1]) if len(a)>1 else 640;H_=int(a[2]) if len(a)>2 else 320;ao=int(a[3]) if len(a)>3 else 5
import geo
geo.TILE.update()
pre.init(g,ao=ao,q=2,sun=(-.50,.70,.42));pre.shots([((v[0],v[1],v[2]),v[3],v[4] if len(v)>4 else 0,v[5] if len(v)>5 else 62) for v in V],W_,H_,cols,'../qk/_x.jpg',ss=2)
