"""Paint for the other ten agents. python3 pa2.py a12"""
import pa
from pa import *;import head2 as H2,agent2 as A2
from agent2 import Rig,VestH,Thigh,PO1,PO2,JC
from PIL import ImageDraw
pa.LIFT.update(a0=.86,a1=.90,a3=.86,a5=.84,a7=.84,a12=.88,a13=.92,a6=.94)
k_=lambda c,m:tuple(np.clip(hx(c)*m,0,1))
sd=lambda px:1. if (px.x>0).mean()>.5 else -1.
# ---------------------------------------------------------------- own patches
def _mk(name,f):
    W=384;im=Image.new('RGBA',(W,W),(0,0,0,0));f(ImageDraw.Draw(im));pa._im[name]=np.asarray(im).astype(f32)/255
def _rock(d): d.rounded_rectangle((14,50,370,334),34,fill=(46,48,52,255));d.rounded_rectangle((30,66,354,318),26,outline=(190,192,196,255),width=8);d.polygon([(56,286),(150,120),(206,212),(248,152),(330,286)],fill=(196,198,202,255));d.polygon([(150,120),(176,164),(152,184),(134,166),(118,176)],fill=(236,238,240,255))
def _snake(d): d.ellipse((14,14,370,370),fill=(24,24,24,255));d.ellipse((30,30,354,354),outline=(150,160,70,255),width=9);import math;P=[(192+78*math.sin(t*1.05),88+t*31) for t in np.linspace(0,6.8,60)];d.line(P,fill=(160,172,76,255),width=30,joint='curve');d.ellipse((168,66,226,112),fill=(160,172,76,255))
_mk('rock',_rock);_mk('snake',_snake)
# ---------------------------------------------------------------- cloth
def camo(px,cols,f=9,seed=0,st=(1,1,1),t=(.535,.56,.60),sh=.010,o=4,P=None):
    """spots of several colours one over another"""
    q=(px.P if P is None else P)*np.array(st,f32);C=np.tile(hx(cols[0])[None],(px.n,1)).astype(f32)
    for i,c in enumerate(cols[1:]): n=fbm(q+np.array([3.1*i,1.7*i,5.3*i],f32),f*(1+.18*i),seed+i*17,o,.52);C=mix(C,hx(c),ss(t[i]-sh,t[i]+sh,n))
    return C
def dyed(fn,K,c,k=1.): 
    """garment painted in the even colour c gets the pattern K"""
    def g(px): C,G,Hh=fn(px);return np.clip(C*mix(np.ones(3,f32)[None],K(px)/np.maximum(hx(c),.02),np.full(px.n,k,f32)),0,1),G,Hh
    return g
def rc(fn,a,b):
    r=np.clip(hx(b),.004,1)/np.clip(hx(a),.02,1)
    def g(px): C,G,Hh=fn(px);return np.clip(C*r,0,1).astype(f32),G,Hh
    return g
def cargo(px,O,thr=None,dust=(.43,.37,.28)):
    thr=thr or k_(O,1.6);C,G,Hh=fabric(px,O,1,var=.13,grain=.05,wear=.55,fold=.45);a,y=px.a,px.A[:,2];C=legseams(px,C,Hh,thr,a,y);C=fly(px,C,Hh,thr,y);w=a-1.72;C=pockseam(C,Hh,w*.108,y-.690,.150,.185,.27,thr);k=y>.75;C=np.where(k[:,None],pockseam(C.copy(),Hh,(a-2.50)*.125,y-.862,.125,.120,.33,thr),C)
    C=mix(C,np.clip(hx(O)*1.45+.03,0,1),.35*np.exp(-((a)/.8)**2-((y-.49)/.09)**2)*ss(.4,.65,px.f(24,41,4)));C=splash(px,C,k_(O,.55),.35,9,.58,43);C=dirt(px,C,dust,.6,.05,.42);return C,G,Hh
def knitlow(px,c,cut=None,seed=14): r=knit(px,c,seed,ribs=150,rows=.0034,dp=.55);cut=cut or H.cut_low;return mul(r[0],1-.45*np.exp(-((cut(px.P)-.0018)/.0016)**2)),r[1],r[2]
def P_fur(px,c,cloth=(.42,.445,.47),seed=31):
    e=H2.hi(px.P,1.7700,.20);top=(px.y>1.8180+.25*np.abs(px.z+.02))&(np.hypot(px.x,px.z)<.112);n=rid(px.P*np.array([1,.34,1],f32),300,seed,3);n2=px.f(60,seed+3,3);C=mul(col(px,c),.62+.42*n+.22*(n2-.5));C=mix(C,k_(c,.62),ss(.62,.30,n)*.35);G=np.full(px.n,.10,f32);Hh=(n*.0009).astype(f32);A=fabric(px,cloth,seed+5,var=.10,wear=.5);a=np.arctan2(px.x,-(px.z-.01));C2=A[0]
    for k in range(4): C2=stitch(C2,A[2],np.sin(a-k*np.pi/4)*np.hypot(px.x,px.z-.01),px.y+px.x,k_(cloth,1.5))
    return np.clip(np.where(top[:,None],C2,C),0,1),np.where(top,A[1],G),np.where(top,A[2],Hh)
def P_cap(px,c,seed=33,mark=(.42,.45,.20)):
    C,G,Hh=fabric(px,c,seed,var=.10,wear=.7,fold=.4);x,y,z=px.x,px.y,px.z;pk,r=H2.peak(px.P);br=(z<-.078)&(np.abs(pk)<.0032)&(H2.capd(px.P)>.002);a=np.arctan2(x,-(z-.010));R=np.hypot(x,z-.010);thr=k_(c,1.9)
    for k in range(3): d=np.where(br,9,np.sin(a-np.pi/6-k*np.pi/3)*R);C=groove(C,Hh,d,.0010,.5);C=stitch(C,Hh,np.abs(d)-.0040,y+R,thr)
    for q in (.96,.90,.84,.78,.72,.66,.60): C=stitch(C,Hh,np.where(br,(r-q)*.085,9),a*.1,thr,w=.0006)
    e=H2.cape(px.P);C=stitch(C,Hh,np.where(br,9,e-.0125),a*.1,thr)
    f=(z<-.03)&~br;d=np.abs(x-.0085*np.sin((y-1.7960)*150))-.0026-.0012*(y>1.806);m=ss(.0006,-.0004,d)*f*(np.abs(y-1.7955)<.0190);C=mix(C,mul(col(px,mark),.8+.4*px.f(700,3,2)),m);Hh+=(m*.0008).astype(f32);return np.clip(C,0,1),G,Hh
def P_beret(px,c,seed=35):
    C,G,Hh=fabric(px,c,seed,var=.10,grain=.07,wear=.35,fold=.45,gl=.10);f=px.f(520,seed+3,2);C=mul(C,.90+.20*f);e=H2.hi(px.P,1.7720,.17);b=(np.abs(e+.0005)<.0102)&(np.abs(H.skull(px.P,.0098))<.0050);L=leather(px,k_((.10,.085,.08),1.),seed+1,gl=.5,wear=.7);L=(stitch(L[0],L[2],np.abs(e)-.0070,np.arctan2(px.x,-px.z)*.1,(.26,.22,.2)),L[1],L[2]);return np.where(b[:,None],L[0],C),np.where(b,L[1],G),np.where(b,L[2],Hh)
def P_boonie(px,pat,c,seed=37):
    C,G,Hh=fabric(px,c,seed,var=.10,wear=.6,fold=.4);yb,r,a=H2.brimy(px.P);thr=k_(c,1.7);b=(r>.098);C=np.clip(C*pat(px)/np.maximum(hx(c),.02),0,1)
    for q in (.155,.149,.143,.137,.131,.125,.119): C=stitch(C,Hh,np.where(b,r-q,9),a*.13,thr)
    w=np.abs(px.y-yb-.0125)<.0088;bd=np.where(b|~w,9,np.abs(((a/6.283*14)%1)-.5)*.045);C=mix(C,k_(c,.72),(w&~b)*.8);C=groove(C,Hh,np.where(b,9,np.abs(px.y-yb-.0125)-.0088),.0010,.5);C=stitch(C,Hh,bd-.0205,px.y,thr);h=np.where(b,9,np.hypot(np.abs(px.z-.009)-.016,px.y-1.805));C=mix(C,(.05,.05,.045),ss(.0030,.0022,h)*(np.abs(px.x)>.06));return np.clip(C,0,1),G,Hh
def P_beard(px,c=(.12,.088,.062),seed=39): n=rid(px.P*np.array([1,.26,1],f32),520,seed,3);n2=px.f(70,seed+1,3);C=mul(col(px,c),.60+.62*n+.45*(n2-.5));C=mix(C,k_(c,1.9),ss(.86,.99,n)*.35);return np.clip(C,0,1),np.full(px.n,.22,f32),(n*.0009).astype(f32)
def P_headset(px,c=(.155,.160,.140),seed=41):
    C,G,Hh=hard(px,c,seed,.35,chip=(.35,.35,.32),wear=.6);x=np.abs(px.x);R=rubber(px,(.075,.075,.078),seed+1,.25);p=(x<.0885)&(np.hypot(px.y-1.696,px.z-.012)<.046);C=np.where(p[:,None],R[0],C);G=np.where(p,R[1],G);r=np.hypot(px.y-1.696,px.z-.012);C=groove(C,Hh,np.where(x>.095,r-.0200,9),.0010,.5);C=mix(C,hx((.30,.31,.27)),ss(.0012,.0004,np.abs(r-.0085)-.0010)*(x>.098));return np.clip(C,0,1),G,Hh
def P_pack(px,k,c,thr,seed=43):
    q=k.at(px.P);x,y,z=q.T;d=k.d;C,G,Hh=nylon(px,c,seed,wear=1.,gl=.18);C=splash(px,C,k_(c,.6),.45,9,.57,seed+1);l=k.h/2-.088+.010*np.cos(x*26);C=mul(C,1-.45*np.exp(-((y-l+.002)/.0022)**2));C=stitch(C,Hh,y-l-.0045,x+z,thr);A=q-VV(0,-.070,d-.004);f=pouch(A,k.w*.74,k.h*.44,.040,r=.018,flap=.34,lift=.004,belly=.006)<.004;B_=bagpaint(px,A,k.w*.74,k.h*.44,.040,k_(c,.96),seed+2,.34,snap=(.36,.34,.27),thr=thr);s=np.abs(x)>k.w/2+.002;C=stitch(C,Hh,np.where(s,np.abs(y+.075)-.068,9),z,thr);C=stitch(C,Hh,np.where(s,np.abs(z-d*.48)-.034,9),y,thr);return np.where(f[:,None],B_[0],np.clip(C,0,1)),np.where(f,B_[1],G),np.where(f,B_[2],Hh)
def packs(D,k,c,thr,st,roll=None):
    D['pk_body']=lambda px:P_pack(px,k,c,thr);D['pk_strap']=lambda px:nylon(px,st,45,wear=.9);D['pk_tie']=lambda px:nylon(px,st,46,wear=.9)
    if roll: D['pk_roll']=lambda px:fabric(px,roll,47,var=.14,wear=.6,fold=.5)
# ---------------------------------------------------------------- vests
def V2(D,v,K,T,ex=()):
    D['v_vest']=lambda px:P_vest(px,v,K,61,T,(1.225,));D['v_edge']=lambda px:nylon(px,k_(K,1.23),62,wear=.9);D['v_pads']=lambda px:P_pads(px,v,k_(K,1.10));D['v_web']=lambda px:P_web(px,k_(K,1.09),(1.250,1.288,1.326));sn=(.3,.3,.29)
    D['v_mag']=lambda px:bags(px,v.m,.068,.150,.036,k_(K,.95),64,flap=.46,snap=(.42,.41,.38),thr=T);D['v_um']=lambda px:bags(px,v.u,.044,.060,.018,k_(K,.97),66,flap=.45,snap=sn,thr=T);D['v_side']=lambda px:bags(px,v.si,.088,.130,.040,k_(K,.97),67,flap=.38,snap=sn,thr=T);D['v_back']=lambda px:bagpaint(px,v.bk(px.P),.140,.112,.036,k_(K,.97),68,.42,snap=sn,thr=T);D['v_bl']=lambda px:bags(px,v.bl,.115,.120,.026,k_(K,.97),69,flap=.36,snap=sn,thr=T);D['v_radio']=lambda px:P_radio(px,v.ra);return D
def V3(D,v,K,T,sn=(.40,.37,.28)):
    k2=k_(K,.92);D['v_vest']=lambda px:P_vest(px,v,K,61,T,(1.225,1.348));D['v_edge']=lambda px:nylon(px,k_(K,.80),62,wear=.9);D['v_pads']=lambda px:P_pads(px,v,k_(K,.88));D['v_straps']=lambda px:P_pads(px,v,k_(K,.75),70);D['v_web']=lambda px:P_web(px,k2,(1.250,1.288,1.326));D['v_chest']=lambda px:bags(px,v.ch,.092,.088,.014,k2,64,flap=.36,snap=sn,thr=T);D['v_bag']=lambda px:bags(px,v.bg,.074,.118,.038,k2,66,flap=.38,snap=sn,thr=T);D['v_bag2']=lambda px:bags(px,v.b2,.078,.108,.036,k2,67,flap=.38,snap=sn,thr=T);D['v_low']=lambda px:bags(px,v.pt,.098,.090,.030,k2,69,flap=.4,snap=sn,thr=T);D['v_belt']=lambda px:webbing(px,k_(K,.72),px.y-1.105,np.arctan2(px.x,-px.z)*.16,71,ed=.0095);D['v_buckle']=lambda px:hard(px,(.13,.125,.11),72,.45);D['v_radio']=lambda px:P_radio(px,v.ra)
    def pack(px):
        q=v.pk(px.P);A=q-VV(0,-.040,.056);f=pouch(A,.132,.120,.026,r=.012,flap=.36,lift=.004,belly=.005)<.0035;B_=bagpaint(px,A,.132,.120,.026,k2,73,.36,snap=sn,thr=T);C,G,Hh=nylon(px,k_(K,.95),74,wear=.9);w=np.min([np.abs(q[:,0]-k) for k in (-.066,.066)],0);C=mix(C,hx(k_(K,.66)),ss(.0108,.0100,w));C=stitch(C,Hh,np.abs(w-.0085),q[:,1]+q[:,2],T);zz=np.abs(np.where(q[:,2]>.006,.128-np.abs(q[:,1]),9)-.010);C=mix(C,k_(K,.55),ss(.0032,.0022,zz)*.8);return np.where(f[:,None],B_[0],np.clip(C,0,1)),np.where(f,B_[1],G),np.where(f,B_[2],Hh)
    D['v_pack']=pack;return D
def V1(D,K): 
    """soft vest in another colour"""
    s=pa.t1();r=k_(K,1.);o=(.610,.550,.425)
    for n in ('v_vest','v_edge','v_band','v_pads','v_trim','v_bag','v_back','v_handle'): D[n]=rc(s[n],o,r)
    return D
def bare(D,sk,glove=(.085,.082,.080),strap=(.13,.125,.12)):
    D['arm']=lambda px:P_arm(px,c=sk);D['hand']=lambda px:P_arm(px,24,c=sk);D['glove']=lambda px:P_glove(px,'trig' if sd(px)>0 else 'fore',0. if sd(px)>0 else 1.15,glove,strap=strap)
def boots_(D,c,thr=None,sole=(.12,.10,.085),lace=None,lea=None): D['boot']=lambda px:P_boot(px,c,thr=thr or k_(c,1.5),lea=lea);D['sole']=lambda px:P_sole(px,sole);D['lace']=lambda px:P_lace(px,lace or k_(c,.68))
def cuffs(D,t0,w,fn): 
    def cuff(px): d,a,t=Cuff(sd(px),UA*t0,w).loc(px.P);return fn(px,a,t)
    D['cuff']=cuff
def pou_(D,L,c,o=.022,snap=(.20,.20,.20),thr=None,lea=False):
    for i,(a,w,hh,y,dp) in enumerate(L): D[f'pou{i}']=lambda px,a=a,w=w,hh=hh,y=y,dp=dp:bagpaint(px,On(HP,a,y,o,tilt=.2)(px.P),w,hh,dp,c,20+a%7,.42,snap=snap,thr=thr or k_(c,2.),**(dict(mat=lambda p,c,sd_,**k:leather(p,c,sd_,gl=.45,wear=.8)) if lea else {}))
def holst(D,c,dk,sd_=1): h=Holster(sd_,y=.735,o=.022);D['holster']=lambda px:P_holster(px,h,c);D['hs_strap0']=lambda px:P_band(px,dk,sd_,.745);D['hs_strap1']=lambda px:P_band(px,dk,sd_,.660);D['hs_up']=lambda px:webbing(px,dk,h.at(px.P)[:,0]+.002,px.y,55,ed=.0105)
def P_nv(px): t=np.clip((px.y-1.90)/.03,0,1);C=ramp(t+px.x*3+.2,[(0,(.05,.13,.08)),(.5,(.16,.42,.24)),(.8,(.30,.62,.38)),(1,(.08,.2,.12))]);return C,np.full(px.n,.95,f32),np.zeros(px.n,f32)
def P_face2(px,c,brow=(.13,.09,.06),stub=.25,hair=(.17,.12,.08),top=1.90):
    """face with short hair at the back and the sides"""
    C,G,Hh=face(px,c,brow=brow,stub=stub);x=np.abs(px.x);y,z=px.y,px.z;n=rid(px.P*np.array([1,.35,1],f32),420,51,3);l=np.interp(z,[-.02,.0,.03,.10],[1.735,1.700,1.655,1.630])+.004*(px.f(90,52,2)-.5);ear=np.hypot((y-1.701)/1.6,z-.012)<.0185;m=ss(-.002,.010,y-l)*ss(-.030,-.015,z)*(1-ear*(x>.074))*(y<top);C=mix(C,mul(col(px,hair),.65+.6*n),m*(.72+.25*n));Hh+=(m*n*.0006).astype(f32);return np.clip(C,0,1),G,Hh
def war(px,c,A,B_):
    """face paint"""
    C,G,Hh=P_face2(px,c,stub=.45);n=px.f(26,61,3);y,x=px.y,px.x;w=np.sin((y*1.0+x*.55+.012*(n-.5))/.0205*3.1416);f=ss(.0,-.02,px.z)*ss(1.595,1.62,y);C=mix(C,hx(A),ss(-.10,.18,w)*f*.80);C=mix(C,hx(B_),ss(.62,.80,w)*f*.85);e=np.hypot((np.abs(x)-.0315)/1.5,y-1.7090);C=mul(C,1-.25*np.exp(-((e-.0085)/.0045)**2)*f);return np.clip(C,0,1),G,Hh
# ================================================================ starters
def a12():
    v=Vest2();v.parts();U=(.232,.262,.300);K=(.172,.176,.186);T=(.36,.36,.36);D=police(U,K,{-1:'flag',1:'flag'},PO=PO1,mask=(.16,.17,.185));V2(D,v,K,T);h=H.Helmet();D['face']=lambda px:P_face2(px,(.70,.49,.385),(.16,.11,.07),.22);D['helmet']=lambda px:P_helmet(px,h,(.215,.240,.275),rim=(.10,.105,.11));D['chin']=lambda px:webbing(px,(.115,.12,.125),px.x+px.y,px.z,74)
    def hb(px): C,G,Hh=rubber(px,(.10,.10,.105),75,.3);e=px.y-1.7790+.12*(px.z+.1);C=mix(C,hx((.50,.56,.42)),ss(.0004,-.0004,box2(np.abs(px.x)-.024,e,.011,.0050,.002))*(px.z>.05));return C,G,Hh
    D['hband']=hb;return D
def a13():
    D={};v=Rig();v.parts();U=(.290,.282,.205);O=(.268,.232,.172);Y=(.375,.318,.215);T=(.56,.49,.35);SK=(.66,.455,.345);D['shirt']=lambda px:P_uniform(px,U,1,None,dust=(.44,.38,.29));D['pants']=lambda px:cargo(px,O);D['loops']=lambda px:fabric(px,O,1,wear=.7)
    def collar(px): c=Collar(**JC);a,y,r=c.loc(px.P);C,G,Hh=fabric(px,U,3,var=.10,wear=.6,fold=.4);C=stitch(C,Hh,np.where(r>c.r0+.006,c.y1-y-.0400,9),a*.08,k_(U,1.6));return np.clip(C,0,1),G,Hh
    D['collar']=collar;D['under']=lambda px:fabric(px,(.15,.145,.13),4);D['face']=lambda px:P_face2(px,SK,(.11,.08,.055),0,(.12,.09,.065));D['eyes']=eye;D['mask']=lambda px:knitlow(px,(.165,.158,.148));D['hat']=lambda px:knit(px,(.225,.205,.178),14,ribs=88,rows=.0052,dp=.9);D['glove']=lambda px:P_glove(px,'trig' if sd(px)>0 else 'fore',0. if sd(px)>0 else 1.15,(.235,.180,.125),strap=(.16,.13,.10))
    boots_(D,(.300,.232,.165),(.47,.38,.27));D['belt']=lambda px:P_belt(px,(.165,.140,.105));D['buckle']=lambda px:hard(px,(.36,.33,.25),3,.6,chip=(.7,.66,.55));pou_(D,PO2[1:],(.29,.185,.108),.019,snap=(.6,.5,.32),thr=(.60,.46,.28),lea=True);holst(D,(.150,.125,.098),(.20,.150,.10))
    def rig(px): C,G,Hh=nylon(px,Y,61,wear=.9,gl=.16);C=splash(px,C,k_(Y,.62),.5,8,.56,62);e=-v.band(px.P);a=np.arctan2(px.x,-px.z)*.16;C=stitch(C,Hh,e-.0045,a+px.y,T);w=np.abs(px.y-1.176)-.0125;C=mix(C,k_(Y,.74),ss(.0006,-.0006,w)*(np.abs(a)>.02));C=stitch(C,Hh,np.abs(w+.003),a,T);return np.clip(C,0,1),G,Hh
    D['v_rig']=rig;D['v_strap']=lambda px:P_strapY(px,(.345,.290,.190));D['v_buckle']=lambda px:hard(px,(.17,.155,.125),2,.4);D['v_mag']=lambda px:bags(px,v.m,.066,.138,.034,k_(Y,.94),64,flap=.40,snap=(.30,.27,.20),thr=T);D['v_side']=lambda px:bags(px,v.si,.082,.100,.036,k_(Y,.90),67,flap=.40,snap=(.30,.27,.20),thr=T);return D
# ================================================================ government side
def goggles_(D,c1,c2,y0=1.711,fr=(.095,.095,.10),st=(.13,.13,.135)): D['goggles']=lambda px:rubber(px,fr,75,.35);D['lens']=lambda px:P_lens(px,c1,c2,y0);D['gstrap']=lambda px:webbing(px,st,px.y-y0-.10*(px.z+.08),np.arctan2(px.x,-px.z)*.12,76,ed=.0105)
def a0():
    v=Vest2();v.parts();U=(.205,.242,.300);K=(.182,.187,.198);D=police(U,K,{-1:'falcon',1:'flag'},PO=PO1,kn=(.225,.23,.24));V2(D,v,K,(.37,.37,.37));h=H.Helmet();headgear(D,h,(.190,.222,.272));goggles_(D,(.085,.115,.150),(.60,.74,.86));D['mask']=lambda px:knitlow(px,(.120,.128,.145));return D
WOOD=((.262,.272,.188),(.168,.190,.122),(.225,.178,.120),(.092,.098,.080));WINT=((.720,.738,.755),(.560,.585,.612),(.800,.815,.825),(.385,.410,.440));TIGR=((.318,.348,.185),(.182,.215,.105),(.420,.388,.232),(.100,.108,.068))
wood=lambda px:camo(px,WOOD,8.5,5,(1,1.25,1));wint=lambda px:camo(px,WINT,9.5,15,(1,1.1,1),t=(.53,.60,.605));tigr=lambda px:camo(px,TIGR,7.5,25,(.8,3.3,.8),t=(.515,.60,.555),o=5)
def a1():
    v=Vest3();v.parts();U=(.215,.222,.155);K=(.222,.226,.160);T=(.44,.44,.33);D=police(U,K,{-1:'wolf',1:'flag'},PO=PO1[:1],dk=(.150,.150,.115),mask=(.150,.155,.118),kn=(.215,.215,.165),boot=(.185,.155,.120));V3(D,v,K,T);h=H.Helmet();headgear(D,h,U,dk=(.13,.13,.10),ears=(.17,.17,.13));D['shirt']=dyed(D['shirt'],wood,U);D['pants']=dyed(D['pants'],wood,U);D['collar']=dyed(D['collar'],wood,U)
    def hel(px): C,G,Hh=fabric(px,U,71,var=.10,wear=.6,fold=.4);C=np.clip(C*wood(px)/hx(U),0,1);e=h.low(px.P)-px.y;C=stitch(C,Hh,e+.012,np.arctan2(px.x,-px.z)*.12,(.36,.36,.26));C=groove(C,Hh,np.abs(px.x)-.036,.0011,.45,al=ss(.0,.01,-e-.012));return C,G,Hh
    D['helmet']=hel;D['nvg']=lambda px:hard(px,(.115,.118,.108),81,.45,chip=(.36,.36,.33),wear=.8);D['nvlens']=P_nv;packs(D,H2.Pack(o=.030,y=1.285,w=.235,h=.310,d=.100,roll=False),(.238,.236,.165),T,(.135,.132,.098));return D
def a4():
    v=Vest3();v.parts();U=(.655,.675,.695);K=(.455,.480,.508);T=(.74,.76,.78);D=police(U,K,{-1:'bear',1:'flag'},PO=PO1,dk=(.300,.315,.335),mask=(.560,.580,.600),kn=(.395,.415,.44),boot=(.330,.335,.345));V3(D,v,K,T,(.55,.55,.55));goggles_(D,(.115,.085,.070),(.92,.62,.34),fr=(.72,.735,.75),st=(.30,.315,.335))
    for n in ('shirt','pants','collar'): D[n]=dyed(D[n],wint,U)
    D['mask']=lambda px:knitlow(px,(.560,.580,.605));D['hat']=lambda px:P_fur(px,(.830,.815,.785));D['glove']=lambda px:P_glove(px,'trig' if sd(px)>0 else 'fore',0. if sd(px)>0 else 1.15,(.235,.245,.262),strap=(.33,.345,.365));D['plate']=lambda px:hard(px,(.30,.315,.335),6,.45);return D
def a5():
    v=Vest2();v.parts();U=(.192,.226,.158);K=(.152,.160,.140);D=police(U,K,{-1:'star',1:'flag'},PO=PO1,dk=(.112,.114,.100),boot=(.105,.098,.090));V2(D,v,K,(.35,.36,.31));D['face']=lambda px:P_face2(px,(.665,.462,.355),(.11,.08,.055),0,(.135,.100,.072));D['hat']=lambda px:P_beret(px,(.400,.062,.100));D['badge']=lambda px:hard(px,(.66,.52,.25),3,.8,chip=(.9,.8,.5));D['headset']=P_headset;D['mic']=lambda px:rubber(px,(.07,.07,.072),5,.3);D['beard']=lambda px:P_beard(px,(.155,.112,.078));return D
# ================================================================ the other side
def a2():
    D={};SC=(.545,.455,.318);W_=(.115,.095,.080);SK=(.600,.405,.292);b=H2.Bando();D['wrap']=lambda px:P_scarf(px,SC,W_,chest=False);D['scarf']=lambda px:P_scarf(px,SC,W_);D['face']=lambda px:P_face2(px,SK,(.07,.05,.04),0);D['eyes']=eye;bare(D,SK,(.225,.165,.110),(.15,.115,.08));D['shirt']=lambda px:P_shirt2(px,(.415,.342,.242),(.600,.520,.395),95,(.62,.54,.40));D['pants']=lambda px:cargo(px,(.262,.205,.142));D['loops']=lambda px:fabric(px,(.262,.205,.142),1,wear=.7)
    def cf(px,a,t): C,G,Hh=fabric(px,(.430,.358,.255),96,var=.14,wear=.6,fold=.45);C=stitch(C,Hh,np.abs(t)-.0245,a*.07,(.62,.54,.40));return np.clip(C,0,1),G,Hh
    cuffs(D,.92,.062,cf);boots_(D,(.285,.215,.150),(.46,.36,.25));LE=(.305,.188,.108);D['belt']=lambda px:P_belt(px,(.200,.150,.100));D['buckle']=lambda px:hard(px,(.50,.42,.27),3,.7,chip=(.80,.72,.52));pou_(D,PO2,LE,.019,snap=(.62,.52,.32),thr=(.62,.47,.28),lea=True)
    def bnd(px): C,G,Hh=leather(px,(.275,.170,.098),61,gl=.42,wear=.9);w,t=b.uv(px.P);C=stitch(C,Hh,np.abs(w)-.0232,t,(.60,.46,.28));C=np.where(((px.z<.02)&(np.abs(w+.004)<.0135))[:,None],mul(C,.86+.25*np.abs(np.cos(t/.0165*np.pi))),C);return np.clip(C,0,1),G,Hh
    D['bando']=bnd
    def shl(px): w,t=b.uv(px.P);C,G,Hh=hard(px,(.560,.120,.085),62,.5,chip=(.72,.30,.22),wear=.4);m=w<-.0120;R=hard(px,(.660,.500,.235),63,.8,chip=(.88,.76,.46),wear=.7);return np.where(m[:,None],R[0],C),np.where(m,R[1],G),np.where(m,R[2],Hh)
    D['shell']=shl;q=On(HP,-172,.975,.020,tilt=.2)
    def flask(px): C,G,Hh=fabric(px,(.268,.262,.168),64,var=.14,wear=.7);k=q(px.P);C=stitch(C,Hh,k[:,2]-.028,k[:,0]+k[:,1],(.45,.44,.30));m=k[:,1]>.050;R=hard(px,(.30,.30,.28),65,.5);return np.where(m[:,None],R[0],C),np.where(m,R[1],G),np.where(m,R[2],Hh)
    D['flask']=flask;return D
def a3():
    D={};v=Vest1();v.parts();SK=(.640,.445,.338);PL=dict(base=(.330,.078,.068),band=(.085,.066,.066),line=(.050,.042,.042),light=(.440,.175,.140));V1(D,(.150,.150,.155));bare(D,SK);D['under']=lambda px:fabric(px,(.12,.12,.125),4);thr=(.42,.20,.17)
    def shirt(px):
        an,t,wa=armuv(px);y=px.A[:,2];sl=wa>.5;u=np.where(sl,an*.070,px.a*.155);w=np.where(sl,t,y);C=plaid(u,w,**PL);F_,G,Hh=fabric(px,(.5,.5,.5),2,var=.10,grain=.05,wear=.35,fold=.45,hue=.0);C=C*(F_/.5);C=groove(C,Hh,(wa-.5)*.10,.0014,.5);C=stitch(C,Hh,(wa-.5)*.10-.005,y+t,thr);return np.clip(C,0,1),G,Hh
    D['shirt']=shirt
    def collar(px): c=Collar();a,y,r=c.loc(px.P);C=plaid(a*.075+.01,c.y1-y+.02,**PL);F_,G,Hh=fabric(px,(.5,.5,.5),2,var=.08,wear=.4,fold=.4,hue=0);return np.clip(C*(F_/.5),0,1),G,Hh
    D['collar']=collar
    def cf(px,a,t): C=plaid(a*.072,t+.017,**PL);F_,G,Hh=fabric(px,(.5,.5,.5),2,var=.08,wear=.4,fold=.45,hue=0);C=C*(F_/.5);C=stitch(C,Hh,np.abs(t)-.0195,a*.07,thr);return np.clip(C,0,1),G,Hh
    cuffs(D,.80,.052,cf);J=dict(c=(.135,.145,.168),fade=(.265,.282,.312),thr=(.34,.30,.24));D['pants']=lambda px:denim(px,**J);D['loops']=lambda px:fabric(px,(.140,.150,.172),4,wear=.8);D['face']=lambda px:P_face2(px,SK,(.09,.065,.05),0,(.105,.080,.060));D['beard']=lambda px:P_beard(px,(.112,.084,.062));D['hat']=lambda px:P_cap(px,(.125,.125,.130));D['shades']=lambda px:hard(px,(.055,.055,.058),1,.7,wear=.25);D['glass']=lambda px:P_lens(px,(.030,.026,.022),(.50,.34,.16),1.712)
    boots_(D,(.170,.145,.120),(.32,.28,.23));D['belt']=lambda px:P_belt(px,(.120,.100,.085));D['buckle']=lambda px:hard(px,(.42,.40,.36),3,.7,chip=(.75,.72,.64));pou_(D,PO2[1:],(.135,.120,.110),.019,snap=(.42,.40,.35),thr=(.34,.30,.26),lea=True);holst(D,(.105,.10,.098),(.125,.115,.105));return D
def a6():
    D={};v=Vest3();v.parts();U=(.262,.288,.155);K=(.246,.262,.160);T=(.46,.48,.32);SK=(.640,.445,.335);V3(D,v,K,T);D['under']=lambda px:fabric(px,(.17,.18,.115),4);D['face']=lambda px:war(px,SK,(.205,.245,.120),(.075,.080,.055));D['eyes']=eye;D['hat']=lambda px:P_boonie(px,tigr,U);bare(D,SK,(.150,.150,.115),(.20,.20,.14));A_=D['arm'];cam=lambda px,r:(mix(r[0],hx((.225,.260,.135)),ss(.53,.57,px.f(17,71,4))*.62),r[1],r[2]);D['arm']=lambda px:cam(px,P_arm(px,c=SK))
    def shirt(px): 
        an,t,wa=armuv(px);C,G,Hh=fabric(px,U,2,var=.12,wear=.5,fold=.45);C=groove(C,Hh,(wa-.5)*.10,.0014,.5);C=stitch(C,Hh,(wa-.5)*.10-.005,px.A[:,2]+t,k_(U,1.6));return C,G,Hh
    D['shirt']=dyed(shirt,tigr,U)
    def collar(px): c=Collar();a,y,r=c.loc(px.P);C,G,Hh=fabric(px,U,3,wear=.5);C=stitch(C,Hh,c.y1-y-.006,a*.08,k_(U,1.6));return C,G,Hh
    D['collar']=dyed(collar,tigr,U)
    def cf(px,a,t): C,G,Hh=fabric(px,U,96,wear=.6,fold=.45);C=stitch(C,Hh,np.abs(t)-.0195,a*.07,k_(U,1.6));return C,G,Hh
    cuffs(D,.80,.052,dyed(lambda px:cf(px,*Cuff(sd(px),UA*.80,.052).loc(px.P)[1:]),tigr,U) and (lambda px,a,t:(lambda r:(np.clip(r[0]*tigr(px)/hx(U),0,1),r[1],r[2]))(cf(px,a,t))));D['pants']=dyed(lambda px:cargo(px,U),tigr,U);D['loops']=lambda px:fabric(px,U,1,wear=.7);boots_(D,(.270,.235,.155),(.46,.42,.30))
    D['pad']=lambda px:nylon(px,(.155,.155,.115),7);D['cup']=lambda px:P_knee(px,(.225,.228,.165))
    for s_ in (1,-1):
        for i,yy in enumerate((.533,.425)): D[f'kstrap{i}{s_}']=lambda px,s_=s_,yy=yy:P_band(px,(.150,.150,.110),s_,yy,0.,w=.024)
    D['belt']=lambda px:P_belt(px,(.160,.155,.110));D['buckle']=lambda px:hard(px,(.24,.235,.18),3,.5);pou_(D,PO1[:1],k_(K,.8));holst(D,(.150,.150,.110),(.145,.142,.105));packs(D,H2.Pack(o=.030,y=1.270,w=.225,h=.270,d=.090,roll=True),(.255,.262,.165),T,(.140,.138,.098),(.335,.320,.205));return D
def a7():
    v=VestH();v.parts();U=(.186,.192,.204);K=(.212,.220,.234);T=(.42,.42,.42);D=police(U,K,{-1:'rock',1:'rock'},PO=((-118,.078,.080,1.0,.034),(118,.078,.080,1.0,.034)),kn=(.250,.258,.272),mask=(.13,.13,.135));h=H2.Heavy();HC=(.262,.272,.290);ch=(.52,.53,.55)
    def scr(px,r,k=1.): 
        C,G,Hh=r;n=rid(px.P*np.array([1,2.4,1],f32),95,91,3);C=mix(C,hx((.50,.51,.53)),ss(.90,.985,n)*.40*k);return np.clip(C,0,1),G,Hh
    D['v_vest']=lambda px:P_vest(px,v,K,61,T,());D['v_edge']=lambda px:nylon(px,k_(K,.62),62,wear=.9);D['v_pads']=lambda px:P_pads(px,v,k_(K,.9))
    def plate(px): C,G,Hh=scr(px,hard(px,HC,81,.42,chip=ch,wear=1.));x,y=px.x,px.y;C=np.where((px.z<0)[:,None],patch(px,C.copy(),Hh,x+0*y,y-1.322,'rock',.085),C);C=dirt(px,C,(.40,.37,.32),.2,1.2,1.4);return np.clip(C,0,1),G,Hh
    D['v_plate']=plate
    def groin(px): C,G,Hh=nylon(px,k_(K,.92),83,wear=.9);x,y=np.abs(px.x),px.y;e=np.minimum(.070-.10*np.maximum(.95-y,0)-x,y-.800-3.2*x*x);C=stitch(C,Hh,e-.006,px.x+y,T);return np.clip(C,0,1),G,Hh
    D['v_groin']=groin;D['v_mag']=lambda px:bags(px,v.m,.072,.128,.036,k_(K,.80),64,flap=.42,snap=(.42,.41,.38),thr=T);D['v_radio']=lambda px:P_radio(px,v.ra)
    def hel(px): C,G,Hh=scr(px,hard(px,HC,71,.45,chip=ch,wear=.9));C=mul(C,.93+.14*px.f(480,74,2));e=h.low(px.P)-px.y;C=mix(C,hx((.09,.09,.095)),ss(-.0075,-.0055,e));C=groove(C,Hh,np.abs(px.x)-.040,.0013,.5,al=ss(1.80,1.83,px.y));return np.clip(C,0,1),G,Hh
    D['helmet']=hel;D['visor']=lambda px:P_lens(px,(.070,.080,.100),(.52,.60,.70),1.69);D['frame']=lambda px:rubber(px,(.085,.085,.09),76,.4)
    def gor(px): C,G,Hh=nylon(px,k_(K,.85),84,wear=.9);C=stitch(C,Hh,px.y-1.492,np.arctan2(px.x,-px.z)*.1,T);return np.clip(C,0,1),G,Hh
    D['gorget']=gor;D['spad']=lambda px:scr(px,hard(px,HC,85,.42,chip=ch,wear=1.));D['thigh']=lambda px:scr(px,hard(px,HC,86,.42,chip=ch,wear=1.))
    for s_ in (1,-1):
        for i,yy in enumerate((.735,.620)): D[f'tstrap{i}{s_}']=lambda px,s_=s_,yy=yy:P_band(px,(.115,.115,.118),s_,yy,0.,w=.024)
    return D
if __name__=='__main__':
    for n in sys.argv[1:]: finish(n,globals()[n]())
