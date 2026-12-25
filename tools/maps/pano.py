"""quick look at the land around: python3 pano.py map5p x y z [yaw0 yaw1 el0 el1 W] -> ../qk/_pano.jpg"""
import sys,numpy as np,importlib,json,math
import themec;themec.use()
from geo import *
from rt import RT
from PIL import Image
m=importlib.import_module(sys.argv[1]);x,y,z=[float(q) for q in sys.argv[2:5]];y0,y1,e0,e1=[float(q) for q in sys.argv[5:9]] if len(sys.argv)>8 else (-180,180,-12,34);W_=int(sys.argv[9]) if len(sys.argv)>9 else 1800
class D:
    def __init__(s): s.L=[]
    def put(s,key,fn,M_,**k): s.L.append((key,fn(),np.asarray(M_)))
d=D();m.land(d);V=[];F=[];T=[];U=[];L=[];K=[];o=0;tot=0
for k,g,M in d.L:
    g=g if not isinstance(g.F,list) else g.fin();v=g.V@M[:,:3].T+M[:,3];V.append(v);F.append(np.asarray(g.F)+o);T.append(np.asarray(g.T,float));U.append(g.U);L.append(np.asarray(g.L));K.append(np.asarray(g.K));o+=len(v);tot+=len(g.F)
V,F,T,U,L,K=[np.concatenate(q) for q in (V,F,T,U,L,K)];print('objects',len(d.L),'triangles',tot,'extent',np.abs(V).max(0).round(1),'y',V[:,1].min().round(1),V[:,1].max().round(1))
C=[]
for i in range(16):
    try: q=np.load(tfile(i) if callable(tfile) else tfile[i]);C.append((q['c'].reshape(-1,3).mean(0)/255.))
    except Exception as e: C.append(np.array([.6,.6,.6]))
A=np.load('tex/atlc.npz');ac=A['c']/255.;ah=A['h']/255.
rt=RT(V.astype(np.float32),F);w=W_;h=int(w*(e1-e0)/(y1-y0));ya=np.radians(np.linspace(y0,y1,w));el=np.radians(np.linspace(e1,e0,h));Y,E=np.meshgrid(ya,el);R=np.stack([-np.sin(Y)*np.cos(E),np.sin(E),-np.cos(Y)*np.cos(E)],-1).reshape(-1,3);O=np.tile([x,y,z],(len(R),1)).astype(float)
sun=np.array([-.62,.5,.36]);sun/=np.linalg.norm(sun);out=np.zeros((len(R),3));sky=np.array([.62,.76,.95])*np.clip(1-R[:,1:2]*1.1,0,1)*.5+np.array([.93,.82,.70])*np.clip(.8-R[:,1:2]*2.2,0,1)*.6+np.array([.22,.36,.62])*.5;out[:]=np.clip(sky,0,1);act=np.arange(len(R));t0=np.zeros(len(R));wl=getattr(m,'WL',None)
tl=np.full(len(R),1e9)
if wl is not None:
    q=R[:,1]<-1e-4;tw=np.where(q,(wl-y)/np.where(q,R[:,1],-1),1e9);px,pz=x+R[:,0]*tw,z+R[:,2]*tw;on=q&(np.abs(px)<248)&(np.abs(pz)<248);on[on]&=m.lake(px[on],pz[on])>-5;tl=np.where(on,tw,1e9)
for it in range(14):
    if not len(act): break
    O_=(O[act]+R[act]*t0[act][:,None]).astype(np.float32);q=rt.hit(O_,R[act].astype(np.float32));p,t=q[0],q[1];g=p>=0;tt=t0[act]+np.where(g,t,1e9);P=O[act]+R[act]*np.where(g,tt,0)[:,None];nx=[]
    a=act[g];f=F[p[g]];pt=P[g];v=V[f];e1_=v[:,1]-v[:,0];e2_=v[:,2]-v[:,0];n=np.cross(e1_,e2_);nl=np.linalg.norm(n,axis=1)+1e-12;n=n/nl[:,None];q_=pt-v[:,0];b2=(np.cross(e1_,q_)*n).sum(1)/nl;b1=(np.cross(q_,e2_)*n).sum(1)/nl;b=np.stack([1-b1-b2,b1,b2],1)
    uv=(U[f]*b[...,None]).sum(1);col=(T[f]*b[...,None]).sum(1);l=L[f[:,0]];base=np.array(C)[l];lf=K[f[:,0]]>1.5
    if lf.any(): i=np.clip((uv[lf,0]*1024).astype(int),0,1023);j=np.clip(((1-uv[lf,1])*1024).astype(int),0,1023);base[lf]=ac[j,i]
    al=np.ones(len(a),bool);al[lf]=ah[j,i]>.45 if lf.any() else True;wat=tl[a]<tt[g]
    n=np.where((n*R[a]).sum(1)[:,None]>0,-n,n);sh=.42+.58*np.maximum((n@sun),0)*1.5;c=base*col*sh[:,None]*1.35;fo=np.clip((tt[g]-60)/330,0,1)[:,None]*.75;c=c*(1-fo)+np.array([.80,.80,.82])*fo;k=al|wat;out[a[k]]=np.where(wat[k][:,None],np.array([.22,.34,.42]),c[k])
    # water below holes
    mis=act[~g];wm=tl[mis]<1e8;out[mis[wm]]=np.array([.22,.34,.42]);go=a[~k];t0[go]=tt[g][~k]+.02;act=go
Image.fromarray((np.clip(out,0,1)**.85*255).astype(np.uint8).reshape(h,w,3)).save('../qk/_pano.jpg',quality=88);print('done')
