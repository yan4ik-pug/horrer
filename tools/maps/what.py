"""what is seen at a point of a picture: python3 what.py map1 W H "[[x,y,z,yaw,pitch,px,py],…]"   px,py of a picture W x H (fov 75), y = floor"""
import sys,pickle,importlib,math,json,numpy as np
from rt import RT
from geo import *
name=sys.argv[1];W,H=float(sys.argv[2]),float(sys.argv[3]);m=importlib.import_module(name);M,N,D,vo,v,nb=pickle.load(open(f'{name}_1.pk','rb'));F=D['F'];R=RT(D['V'],F);st=np.array([q['v0'] for q in M.inst]);na=D['na'] if 'na' in D else len(M.g.V)
for x,y,z,yaw,pit,px,py in json.loads(sys.argv[4]):
    f=math.tan(math.radians(37.5));a=(px/W*2-1)*f*W/H;b=(1-py/H*2)*f;p,w=math.radians(pit),math.radians(yaw);d=np.array([a,b*math.cos(p)+math.sin(p),b*math.sin(p)-math.cos(p)]);d=np.array([d[0]*math.cos(w)+d[2]*math.sin(w),d[1],-d[0]*math.sin(w)+d[2]*math.cos(w)]);d/=np.linalg.norm(d);o=np.array([x,y+1.6,z],float);t,s,_,_=R.hit(o[None].astype(np.float32),d[None].astype(np.float32));t=int(t[0])
    if t<0: print('sky');continue
    c=F[t,0];h=o+d*float(s[0]);i=np.searchsorted(st,c,'right')-1;q=M.inst[i] if c>=st[0] and i>=0 else None;print('hit',h.round(2),'dist',round(float(s[0]),1),'layer',LAY[int(D['L'][c])],'tint',D['T'][c].round(2),'K',round(float(D['K'][c]),2),('model '+str(q['k'])+' at '+str(q['M'][:3,3].round(2)) if q else 'wall'),'tri',D['V'][F[t]].round(2).tolist())
