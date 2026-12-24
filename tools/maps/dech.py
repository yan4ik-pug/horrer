"""what the game really draws at a point of a picture: python3 dech.py file.json W H "[[x,y,z,yaw,pitch,px,py],…]" """
import json,zlib,base64,sys,math,numpy as np,lod
from rt import RT
o=json.load(open(sys.argv[1]));h=o['h'];B=zlib.decompress(base64.b64decode(o['d']),-15);d=lambda k:lod.dec(h,B,k);P=d('aP')/128.;I=d('aI').astype(np.int32);W=np.zeros_like(I);lod._idx(I,0,len(I),W);lib=d('lib');lP=d('lP');lI=d('lI').astype(np.int32);LX=np.zeros_like(lI);v0=np.concatenate([[0],np.cumsum(lib[:,0])]);t0=np.concatenate([[0],np.cumsum(lib[:,1]+lib[:,2])])
for m in range(len(lib)): lod._idx(lI,t0[m],t0[m+1]-t0[m],LX)
iA=d('iA').reshape(-1,3,4);iB=d('iB');V=[P];F=[W];own=[np.full(len(W),-1)];n=len(P);bad=0
for k in range(len(iB)):
    m=iB[k,0];q=lP[v0[m]:v0[m+1]]/float(lib[m,3]);f=LX[t0[m]:t0[m+1]];V.append(q@iA[k,:,:3].T+iA[k,:,3]);F.append(f+n);own.append(np.full(len(f),k));n+=len(q)
    if f.max()>=lib[m,0] or f.min()<0: print('bad index in model',m,f.min(),f.max(),lib[m])
V=np.concatenate(V);F=np.concatenate(F);own=np.concatenate(own);R=RT(V,F);w,H=float(sys.argv[2]),float(sys.argv[3])
for x,y,z,yaw,pit,px,py in json.loads(sys.argv[4]):
    f=math.tan(math.radians(37.5));a=(px/w*2-1)*f*w/H;b=(1-py/H*2)*f;p,q=math.radians(pit),math.radians(yaw);r=np.array([a,b*math.cos(p)+math.sin(p),b*math.sin(p)-math.cos(p)]);r=np.array([r[0]*math.cos(q)+r[2]*math.sin(q),r[1],-r[0]*math.sin(q)+r[2]*math.cos(q)]);r/=np.linalg.norm(r);e=np.array([x,y+1.6,z],float)
    for _ in range(3):
        t,s,_,_=R.hit(e[None].astype(np.float32),r[None].astype(np.float32));t=int(t[0])
        if t<0: print('sky');break
        k=own[t];print('hit',(e+r*float(s[0])).round(2),'copy',k,'model',iB[k,0] if k>=0 else 'wall',V[F[t]].round(2).tolist());e=e+r*(float(s[0])+.02)
    print('-')
