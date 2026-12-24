"""Models built by code, in the frame of wlib: x forward, y up, z to the right"""
import numpy as np,math,m4s,wlib
from msh import *
def bayonet():
    """a wide fighting bayonet as in the pictures: saw back, clip point, tall guard, ribbed handle"""
    m=M()
    # blade: stations along x, every section = spine, shoulder, groove, bevel line, edge
    g=.425;tip=1.0;xs=list(np.linspace(g,.50,4))
    teeth=[]
    x=.505;p=.0292
    while x<.755: teeth+=[(x,.0),(x+p*.14,-.0195),(x+p*.58,-.0195),(x+p*.93,.0)];x+=p
    X=sorted(set([round(a,5) for a in xs]+[round(a,5) for a,_ in teeth]+[round(a,5) for a in np.linspace(.775,.985,24)]+[.993,.998]))
    X=np.array(X);tx=np.array([a for a,_ in teeth]);ty=np.array([b for _,b in teeth])
    c=curve([(g,.066),(.62,.069),(.775,.069),(.83,.060),(.89,.038),(.95,.018),(1.,.002)],200);sp=np.interp(X,c[:,0],c[:,1]);inn=(X>=tx[0])&(X<=tx[-1]);sp=sp+np.where(inn,np.interp(X,tx,ty),0)
    c=curve([(g,-.066),(.60,-.073),(.74,-.075),(.84,-.066),(.92,-.043),(.97,-.018),(1.,.002)],200);ed=np.interp(X,c[:,0],c[:,1]);ch=(X>g+.004)&(X<g+.022);ed=np.where(ch,ed+.012*np.sin((X-g-.004)/.018*np.pi),ed)
    smooth_sp=np.interp(X,*np.array([(g,.066),(.775,.069),(.83,.060),(.89,.038),(.95,.018),(1.,.002)]).T)
    t=.0125*np.clip((1.02-X)/.12,.12,1);bv=ed+(smooth_sp-ed)*.42;q=np.clip((smooth_sp-ed)*.55/.056,.02,1);gt=smooth_sp-.031*q;gb=smooth_sp-.049*q;fg=np.clip((X-g-.03)/.02,0,1)*np.clip((.80-X)/.03,0,1)*.0042;base=smooth_sp-.0245*q
    for s in (1,-1):
        S=[(sp,t*.55),(np.maximum(np.minimum(sp-.004*q,smooth_sp-.004*q),base+.0005*q),t),(base,t),(gt,t),(gt-.004*q,t-fg),(gb+.004*q,t-fg),(gb,t),(bv,t),(ed,np.full(len(X),.0006))];n=len(X);V=[];F=[]
        for y,z in S: V.append(np.stack([X,y,np.asarray(z)*s],1))
        for i in range(len(S)-1):
            for j in range(n-1): a,b=i*n+j,i*n+j+1;qq=[(a,a+n,b+n),(a,b+n,b)];F+=qq if s>0 else [w[::-1] for w in qq]
        m.add(np.vstack(V),F)
    # back of the blade
    n=len(X);V=np.vstack([np.stack([X,sp,t*.55],1),np.stack([X,sp,-t*.55],1)]);F=[]
    for j in range(n-1): F+=[(j,j+1,j+1+n),(j,j+1+n,j+n)]
    m.add(V,F);V=np.vstack([np.stack([X,ed,np.full(n,.0006)],1),np.stack([X,ed,np.full(n,-.0006)],1)]);m.add(V,[f[::-1] for f in F])
    # guard: a tall bar with a ring on top and a curl below
    m.part();c=curve([(.413,-.098),(.4105,-.088),(.409,-.06),(.408,0),(.408,.07),(.4085,.10),(.41,.118)],22);R=[]
    for i,(x,y) in enumerate(c):
        k=i/21;w=.0245*(1-.35*max(0,abs(k*2-1)-.72)/.28);d=.0118*(1+.25*max(0,abs(k*2-1)-.8)/.2);e=.55 if i in (0,21) else 1.
        n_=16;a=np.arange(n_)/n_*2*np.pi;cc,ss=np.cos(a),np.sin(a);R.append(np.stack([x+d*e*np.sign(cc)*abs(cc)**.6,np.full(n_,y),w*e*np.sign(ss)*abs(ss)**.6],1)[::-1])
    loft(m,R);m.part();a=np.arange(28)/28*2*np.pi;RR=[]
    for r,x in ((.0165,.3985),(.0225,.3985),(.024,.401),(.024,.416),(.0225,.4185),(.0165,.4185),(.0165,.3985)): RR.append(np.stack([np.full(28,x),.128+r*np.cos(a),r*np.sin(a)],1))
    loft(m,RR,False,False)
    # collar, ribs, pommel
    ax=lambda x:-.030*((.40-x)/.40)**2+.0
    m.part();loft(m,[ring(x,ax(x),0,ry,rz,24,2.5) for x,ry,rz in ((.402,.050,.030),(.400,.054,.034),(.386,.054,.034),(.383,.050,.031))])
    m.part();x=.383;k=8;L=(.383-.075)/k;R=[]
    for i in range(k):
        for f,s in ((.0,.90),(.09,.985),(.3,1.02),(.7,1.02),(.91,.985),(1.,.90)): q=x-(i+f)*L;b=1+.05*math.sin((i+f)/k*math.pi);R.append(ring(q,ax(q),0,.0475*s*b,.0315*s*b,22,2.35))
    loft(m,R)
    m.part();loft(m,[ring(x,ax(x),0,ry,rz,24,2.7) for x,ry,rz in ((.0755,.046,.030),(.0735,.052,.0345),(.066,.054,.036),(.022,.056,.037),(.008,.053,.034),(.0,.044,.027))])
    for s in (1,-1): m.part();tube(m,(.040,ax(.04),.030*s),(.040,ax(.04),.0395*s),.0165,18,.0145);m.part();tube(m,(.040,ax(.04),.034*s),(.040,ax(.04),.0402*s),.0075,12)
    # pins on the first and the last rib
    for q in (.352,.105):
        for s in (1,-1): m.part();tube(m,(q,ax(q),.026*s),(q,ax(q),.0345*s),.0075,12,.0062)
    return m
BUILT={'kn4':bayonet}
CM={}
# the ten weapons of the winter update: five for each side
NEW={'plz':('wa','polz'),'gdk':('wa','gadk'),'srn':('wa','saran'),'obr':('wa','obriz'),'jlo':('wa','zhalo'),'sps':('wb','sapsan'),'srj':('wb','stryzh'),'trn':('wb','taran'),'isk':('wb','iskra'),'rys':('wb','rys')}
def pack(k,m,deg=36):
    V,F,G=m.get()
    for g in np.unique(G):
        q=G==g;a=V[F[q]]-V[F[q]].reshape(-1,3).mean(0)
        if np.einsum('ij,ij->i',a[:,0],np.cross(a[:,1],a[:,2])).sum()<0: F[q]=F[q][:,::-1]
    P,N,I,kk=smooth(V,F,deg);u=np.unique(I);lo,hi=P[u].min(0),P[u].max(0);L=hi[0]-lo[0];Q=(P-np.array([lo[0],lo[1],(lo[2]+hi[2])/2]))/L
    raw=np.stack([P[:,2],P[:,1],-P[:,0]],1);rn=np.stack([N[:,2],N[:,1],-N[:,0]],1);return dict(k=k,P=Q,N=N,U=np.zeros((len(P),2)),I=I,mi=np.zeros(len(I),int),T=[None],size=(hi-lo)/L,raw=raw,rawN=rn,part=G[kk])
def load(k):
    if k=='asn': import hawk;return hawk.load()
    if k in NEW: import importlib,gk;q=NEW[k];return gk.load(k,getattr(importlib.import_module(q[0]),q[1]))
    return pack(k,BUILT[k]()) if k in BUILT else m4s.load(k)
if __name__=='__main__':
    import sys
    for k in sys.argv[1:]: m=load(k);print(k,len(m['I']),'tris',len(m['P']),'verts',m['size'],np.bincount(m['part']) if 'part' in m else '')
