"""Forearms of the player for every agent: the light mesh, the cloth with folds or the bare skin with a rolled sleeve.
Frame of the hand: the arm runs along -z from the wrist, y out of the back of the hand, x to the thumb. python3 arm.py [agents]"""
import numpy as np,sys,os,time,json
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(1,os.path.join(HERE,'../ag'));sys.path.insert(1,os.path.join(HERE,'../sk'))
from pt import fbm,rid,vor,ss,hx,mix,ramp
import cv2
from PIL import Image
f32=np.float32;S0,S1=.030,.440;NU,NV=24,34;W,H=1024,1024
D=np.pi/180
def smooth(R,su,sv): # around the arm it is a ring
    P=np.concatenate([R[:,-128:],R,R[:,:128]],1);return cv2.GaussianBlur(P,(0,0),su,sigmaY=sv)[:,128:-128]
def base(s,kind):
    """half axes of the arm without folds"""
    if kind=='L':
        k=np.array([[.030,.0340,.0258],[.046,.0345,.0264],[.056,.0385,.0315],[.072,.0425,.0365],[.10,.0428,.0375],[.16,.0465,.0420],[.24,.0525,.0480],[.32,.0570,.0530],[.44,.0620,.0580]])
    else:
        k=np.array([[.030,.0300,.0218],[.050,.0302,.0220],[.075,.0318,.0238],[.11,.0362,.0290],[.15,.0412,.0352],[.19,.0436,.0390],[.225,.0440,.0402],[.26,.0440,.0405],[.44,.0450,.0420]])
    from scipy.interpolate import PchipInterpolator as Pc
    return Pc(k[:,0],k[:,1])(s),Pc(k[:,0],k[:,2])(s)
def shape(kind,seed=3):
    """distance of the surface from the axis of the arm on the full grid"""
    u=(np.arange(W)+.5)/W;v=(np.arange(H)+.5)/H;s=S0+(S1-S0)*v;a,b=base(s,kind);an=2*np.pi*u;ca,sa=np.cos(an)[None],np.sin(an)[None] # u=0 below the arm
    X=np.sin(an)[None]*a[:,None];Y=-np.cos(an)[None]*b[:,None];Q=np.stack([X.ravel(),Y.ravel(),np.repeat(s,W)],1).astype(f32);n=lambda st,f,sd,o=3:fbm(Q*np.array(st,f32),f,sd,o).reshape(H,W);sg=s[:,None]
    if kind=='L': cl=np.ones_like(X)
    else: cl=ss(.205,.206,sg)*np.ones_like(X)
    # folds: round backs and sharp valleys, bent by slow noise
    w1=n((1,1,1),9,seed)-.5;w2=n((1,1,1),11,seed+1)-.5;bil=lambda x,p=1.:1-np.abs(np.clip(x,-1,1))**p
    def ringf(f,sd,tilt,k): q=n((.55,.55,1.),f,sd,3)-.5;return np.abs(q)*2
    r=np.zeros_like(X)
    if kind=='L':
        r+=folds(an,s,a,b,FL,seed+31)*ss(.052,.068,sg);r+=(n((1,1,.6),13,seed+11)-.5)*.0060*ss(.054,.09,sg);cr=n((1,1,1.),60,seed+13,2)-.5;r+=cr*.0009*ss(.056,.07,sg)
    else:
        # forearm: muscles, bones of the wrist, veins; then the turned-up sleeve
        sk=1-cl;r+=sk*(.0016*np.sin(an*1+.6)*ss(.06,.14,sg)+.0014*np.sin(2*an+.9)*ss(.05,.12,sg));r+=sk*.0016*np.exp(-((an-2.35)/.35)**2-((sg-.052)/.012)**2);vn=rid(Q*np.array([1,1,.42],f32),20,seed+17,2).reshape(H,W);r+=sk*.0009*ss(.90,.99,vn)*ss(.05,.09,sg)*(.4+.6*ss(-.2,.6,np.sin(an-np.pi/2)*1.))
        # rolls of the sleeve: two layers
        w=(w1*.010+.0035*np.sin(an+.4));t=sg+w;ed=lambda x0:ss(x0-.0012,x0+.0018,t);l1=ed(.207);l2=ed(.216);l3=ss(.262,.258,t);l4=ss(.270,.267,t);r+=l1*(.0046)+l2*.0030-(1-l3)*.0026*l2-(1-l4)*.0024*l2
        e2=ss(.262,.275,t);r+=folds(an,s,a,b,FB,seed+51)*e2;m=l1*(1-e2);r+=m*(np.abs(np.sin(((an*7+w1*9+sg*30))*1.))**.6-.6)*.0013;r+=(n((1,1,.6),34,seed+11)-.5)*.0026*l1;r+=l1*.0035*ss(.27,.40,sg)
    return an,s,a,b,r,cl
FL=[ # kind of fold: how many, where along the arm, tilt, half length, width, height
 (11,(.066,.112),(-10,10),(.030,.060),(.0034,.0048),(.0022,.0036)),(9,(.115,.21),(-34,26),(.026,.052),(.0045,.0070),(.0020,.0038)),(8,(.20,.33),(-46,40),(.030,.062),(.0055,.0090),(.0026,.0046)),(9,(.31,.45),(-30,30),(.032,.066),(.0055,.0090),(.0028,.0052)),(12,(.10,.43),(-60,60),(.012,.026),(.0030,.0046),(.0010,.0020))]
FB=[(8,(.278,.36),(-34,30),(.026,.056),(.0045,.0075),(.0022,.0042)),(8,(.34,.45),(-40,40),(.030,.060),(.0055,.0085),(.0026,.0046)),(7,(.28,.43),(-60,60),(.012,.024),(.0030,.0046),(.0010,.0018))]
def folds(an,s,a,b,K,seed):
    """single folds of the cloth: each one rises, bends and dies out"""
    G=np.random.default_rng(seed);R=((a+b)*.5)[:,None];S=s[:,None];o=np.zeros((H,W),f32)
    for n,sr,tl,ln,wd,ht in K:
        U=lambda q:G.uniform(*q);a0=G.uniform(0,2*np.pi)
        for i in range(n):
            ac=a0+i*2.399963+G.normal()*.25;sc=sr[0]+(sr[1]-sr[0])*((i+G.uniform(.2,.8))/n);th=U(tl)*D;L=U(ln);w=U(wd);h=U(ht);c=G.normal()*7.;da=np.arctan2(np.sin(an-ac),np.cos(an-ac))[None]*R;ds=S-sc
            p=da*np.cos(th)+ds*np.sin(th);q=ds*np.cos(th)-da*np.sin(th)-c*p*p;t=np.clip(1-(p/L)**2,0,1);ww=w*(.70+.55*t);q=q/ww;pr=np.exp(-np.abs(np.where(q>0,q*1.25,q*.80))**1.7);o+=(h*t**.9*pr)**2.4
    o=o**(1/2.4);return (o-.0012).astype(f32)
class Px:
    """dots of the arm for the painters of the agents"""
    def f(s,q,seed=0,o=4,g=.5): return fbm(s.P,q,seed,o,g)
def build(kind):
    an,s,a,b,r,cl=shape(kind);o=Px();o.kind=kind;sa,ca=np.sin(an)[None],np.cos(an)[None];R=lambda r:np.stack([sa*(a[:,None]+r),-ca*(b[:,None]+r),-np.repeat(s[:,None],W,1)],-1).astype(f32)
    # light mesh: the form without small folds in the corners of the net
    rs=smooth(r,W/NU*.30,H/NV*.34);iu=(np.arange(NU)*W/NU);iv=np.linspace(0,H-1,NV+1);rc=np.zeros((NV+1,NU),f32)
    for j,y in enumerate(iv): rc[j]=np.interp(iu,np.arange(W),rs[int(round(y))],period=W)
    # the same net seen on the full grid (linear between corners)
    full=np.zeros((NV+1,W),f32);x=(np.arange(W)+.5)/W*NU;x0=np.floor(x).astype(int)%NU;tx=x-np.floor(x)
    ang=np.arange(NU)*2*np.pi/NU;sj=S0+(S1-S0)*np.arange(NV+1)/NV;aj,bj=base(sj,kind);PC=np.stack([np.sin(ang)[None]*(aj[:,None]+rc),-np.cos(ang)[None]*(bj[:,None]+rc),-np.repeat(sj[:,None],NU,1)],-1)
    # corner normals of the light mesh, as the page counts them
    du=np.roll(PC,-1,1)-np.roll(PC,1,1);dv=np.gradient(PC,axis=0);NC=np.cross(du,dv);NC/=np.linalg.norm(NC,axis=-1,keepdims=True);NC*=np.sign((NC*PC*np.array([1,1,0])).sum(-1).mean())
    y=(np.arange(H)+.5)/H*NV;y0=np.minimum(np.floor(y).astype(int),NV-1);ty=(y-y0)[:,None,None]
    def up(C): A=C[:,x0]*(1-tx)[None,:,None]+C[:,(x0+1)%NU]*tx[None,:,None];return A[y0]*(1-ty)+A[y0+1]*ty
    PL=up(PC);NL=up(NC);NL/=np.linalg.norm(NL,axis=-1,keepdims=True)
    P=R(r);du=(np.roll(P,-1,1)-np.roll(P,1,1))*.5;dv=np.gradient(P,axis=0);N=np.cross(du,dv);N/=np.linalg.norm(N,axis=-1,keepdims=True);N*=np.sign((N*NL).sum(-1).mean())
    lap=np.zeros((H,W),f32);hw=smooth(r,5,5)-r;lap=-hw/ (5*4.0e-4)**2*2 # ridges +, valleys -
    o.P=P.reshape(-1,3);o.N=N.reshape(-1,3).astype(f32);o.n=W*H;o.x,o.y,o.z=o.P.T;o.cv=lap.ravel();o.A=np.zeros((o.n,9),f32);o.an=np.tile(an.astype(f32),H);o.t=np.repeat(s,W).astype(f32);o.cl=cl.ravel().astype(f32);o.r=r;o.s=np.ones(o.n,f32)
    # shade in the folds: how deep the dot lies under its surroundings
    ao=np.ones((H,W),f32)
    for q,k in ((7,46),(18,62),(44,52)): ao*=np.clip(1-np.maximum(smooth(r,q,q*1.0)-r-.0001,0)*k*2.2,.45,1)
    ao*=1-.60*ss(.064,.050,s)[:,None]
    if kind=='B': ao*=1-.45*np.exp(-np.maximum(.2085+.0035*np.sin(an+.4)[None]-s[:,None],0)/.006)*(1-cl)
    o.ao=ao.ravel().astype(f32);o.PC=PC;o.NC=NC;o.NL=NL;o.PL=PL;o.Nh=N;o.Pg=P;o.rc=rc;return o
def nmap(o,Hh):
    """relief as shares along the picture's axes on the light surface"""
    h=Hh.reshape(H,W);P=o.Pg+o.Nh*h[...,None];du=(np.roll(P,-1,1)-np.roll(P,1,1))*.5;dv=np.gradient(P,axis=0);n=np.cross(du,dv);n/=np.linalg.norm(n,axis=-1,keepdims=True);n*=np.sign((n*o.NL).sum(-1,keepdims=True));N=o.NL
    Tu=(np.roll(o.PL,-1,1)-np.roll(o.PL,1,1));Tv=np.gradient(o.PL,axis=0);t=Tu-N*(Tu*N).sum(-1,keepdims=True);t/=np.linalg.norm(t,axis=-1,keepdims=True);b=Tv-N*(Tv*N).sum(-1,keepdims=True);b/=np.linalg.norm(b,axis=-1,keepdims=True)
    c=(t*b).sum(-1);x=(n*t).sum(-1);y=(n*b).sum(-1);d=np.maximum(1-c*c,.05);return np.clip((x-c*y)/d,-.95,.95),np.clip((y-c*x)/d,-.95,.95)
from pa import fabric,skin,plaid,stitch,groove,splash,mul,col
from pa2 import camo,WOOD,WINT,TIGR
def seam(o,C,Hh,thr,top=0):
    d=np.minimum(o.an,2*np.pi-o.an)*.040;d=np.where(o.an>np.pi,-d,d);m=o.cl>.5;dd=np.where(m,d,9);C=groove(C,Hh,dd,.0013,.5);C=stitch(C,Hh,dd-.0042,o.t,thr);C=stitch(C,Hh,dd-.0078,o.t,thr);return C
def long(o,c,cam=None,grid=True,lift=1.,seed=1,thr=None):
    c=hx(c);thr=thr if thr is not None else tuple(np.clip(c*1.55+.06,0,1));C,G,Hh=fabric(o,c,seed,var=.13,grain=.05,wear=.45,fold=.30,hue=.010);u=o.an*.044
    if grid: g=np.maximum(ss(.90,1,np.cos(u/.0060*6.283)),ss(.90,1,np.cos(o.t/.0060*6.283)));C=mul(C,1+.05*g)
    if cam is not None: C=np.clip(C*cam/np.maximum(c,.02),0,1)
    C=seam(o,C,Hh,thr);C=stitch(C,Hh,np.where(np.abs(o.an-np.pi)<2.4,o.t-.300,9),u,thr);C=groove(C,Hh,np.where(np.abs(o.an-np.pi)<2.4,o.t-.2965,9),.0012,.45)
    C=splash(o,C,np.clip(c*.55,0,1),.28,10,.60,seed+41);return C*lift,G,Hh
def rolled(o,sk,cloth,war=None):
    """bare arm, the sleeve is turned up"""
    C,G,Hh=skin(o,sk,21,.10);a=np.abs(np.arctan2(np.sin(o.an-np.pi),np.cos(o.an-np.pi)));inn=ss(1.7,2.7,a);C=mix(C,np.clip(hx(sk)*np.array([1.12,1.06,1.02]),0,1),inn*.55);vn=rid(o.P*np.array([1,1,.42],f32),20,3+17,2);C=mix(C,hx((.46,.40,.40)),ss(.90,.99,vn)*.20*(1-o.cl))
    hr=rid(o.P*np.array([1.,1.,.32],f32),520,31,2,.5);C=mix(C,hx((.24,.16,.11)),ss(.84,.97,hr)*.34*(1-inn)*ss(.06,.12,o.t))
    if war is not None: C=mix(C,hx(war),ss(.53,.57,o.f(17,71,4))*.62)
    A,g2,h2=cloth;m=o.cl;C=mix(C,A,m);G=G*(1-m)+g2*m;Hh=Hh*(1-m)+h2*m;return C,G,Hh
def rollcloth(o,c,thr,cam=None,seed=95):
    C,G,Hh=fabric(o,c,seed,var=.13,grain=.055,wear=.5,fold=.32,hue=.012)
    if cam is not None: C=np.clip(C*cam/np.maximum(hx(c),.02),0,1)
    w=np.sin(o.an+.4)*.0035;return rolledge(o,C,Hh,thr,w),G,Hh
def rolledge(o,C,Hh,thr,w): C=stitch(C,Hh,np.where(o.cl>.5,o.t+w-.2215,9),o.an*.045,thr);C=stitch(C,Hh,np.where(o.cl>.5,o.t+w-.2530,9),o.an*.045,thr);return C
def rollplaid(o,PL,thr):
    w=np.sin(o.an+.4)*.0035;C=plaid(o.an*.048,o.t+w,**PL);F,G,Hh=fabric(o,(.5,.5,.5),2,var=.10,grain=.05,wear=.35,fold=.32,hue=0);C=np.clip(C*(F/.5),0,1);return rolledge(o,C,Hh,thr,w),G,Hh
def agents():
    B=lambda k:KIND[k];d={}
    d[0]=('L',lambda o:long(o,(.205,.242,.300)));d[1]=('L',lambda o:long(o,(.215,.222,.155),camo(o,WOOD,8.5,5),grid=False));d[4]=('L',lambda o:long(o,(.655,.675,.695),camo(o,WINT,9.5,15,t=(.53,.60,.605)),grid=False));d[5]=('L',lambda o:long(o,(.192,.226,.158)))
    d[7]=('L',lambda o:long(o,(.186,.192,.204),lift=1.08));d[10]=('L',lambda o:long(o,(.150,.174,.232),lift=1.08));d[11]=('L',lambda o:long(o,(.150,.152,.150),lift=1.10));d[12]=('L',lambda o:long(o,(.232,.262,.300)));d[13]=('L',lambda o:long(o,(.290,.282,.205),thr=(.52,.49,.36)))
    d[2]=('B',lambda o:rolled(o,(.600,.405,.292),rollcloth(o,(.415,.342,.242),(.62,.54,.40))));d[3]=('B',lambda o:rolled(o,(.640,.445,.338),rollplaid(o,dict(base=(.330,.078,.068),band=(.085,.066,.066),line=(.050,.042,.042),light=(.440,.175,.140)),(.42,.20,.17))))
    d[6]=('B',lambda o:rolled(o,(.640,.445,.335),rollcloth(o,(.262,.288,.155),(.46,.48,.30),camo(o,TIGR,7.5,25,(.8,.8,3.3),t=(.515,.60,.555),o=5)),war=(.225,.260,.135)));d[8]=('B',lambda o:rolled(o,(.690,.480,.370),rollplaid(o,{},(.62,.5,.42))));d[9]=('B',lambda o:rolled(o,(.650,.450,.345),rollcloth(o,(.275,.215,.165),(.44,.36,.26))));return d
def down(A,n): f=W//n;return A.reshape(n,f,n,f,-1).mean((1,3))
def save(k,o,CGH,sz=512):
    C,G,Hh=CGH;C=np.clip(C,0,1)*(.30+.70*o.ao)[:,None];x,y=nmap(o,Hh);q=lambda a:(np.clip(a,0,1)*255+.5).astype(np.uint8)
    Image.fromarray(q(down(C.reshape(H,W,3),sz))).save(f'{HERE}/o/ar{k}.jpg',quality=86,optimize=True)
    ro=np.clip(1.-G.reshape(H,W)*.62,0,1);Image.fromarray(q(np.concatenate([down(np.stack([x*.5+.5,y*.5+.5],-1),sz),down(ro,sz)],-1))).save(f'{HERE}/o/ar{k}_m.jpg',quality=84,subsampling=0,optimize=True)
def mesh_out(K):
    """corner distances of both light meshes in 1/20 mm, for the page"""
    out={}
    for k,o in K.items(): out[k]=dict(S0=S0,S1=S1,NU=NU,NV=NV,P=[[[round(float(c),5) for c in p] for p in row] for row in o.PC],N=[[[round(float(c),3) for c in p] for p in row] for row in o.NC])
    json.dump(out,open(f'{HERE}/g_ar.json','w'))
if __name__=='__main__':
    t=time.time();KIND={k:build(k) for k in 'LB'};mesh_out(KIND);print('forms',round(time.time()-t,1));d=agents();ids=[int(x) for x in sys.argv[1:]] or sorted(d)
    for i in ids: k,f=d[i];o=KIND[k];save(i,o,f(o));print(i,k,os.path.getsize(f'{HERE}/o/ar{i}.jpg')//1024,os.path.getsize(f'{HERE}/o/ar{i}_m.jpg')//1024,round(time.time()-t,1))
