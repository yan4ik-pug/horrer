"""High models of the agents out of parts. python3 agent.py t1 -> hi_t1.npz; look(name) draws it."""
import time,sys,numpy as np
from vest import *;import head as H,hand as Q,boots as B,cloth
from concurrent.futures import ThreadPoolExecutor
SS=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
HB=((-.13,1.47,-.17),(.13,1.87,.14));WB=((-.27,.92,-.25),(.27,1.08,.27))
class M:
    def __init__(s,name): s.n=name;s.J=[];s.C=[];s.t=time.time()
    def add(s,name,f,lo,hi,h,grp='b'): s.J.append((name,f,np.array(lo,float),np.array(hi,float),h,grp))
    def at(s,name,k,r,f,h=.0028,grp='b'): s.add(name,f,k.o-r,k.o+r,h,grp)
    def cloth(s,name,V,F,A,grp): s.C.append((name,V,F,A,grp))
    def run(s):
        def go(j): n,f,lo,hi,h,g=j;v,F=mesh(f,lo,hi,h,nrm=False);return n,v,F,None,g
        with ThreadPoolExecutor(4) as e: R=list(e.map(go,s.J))
        R+=s.C;V=[];F=[];A=[];I=[];n=0;N=[];G=[]
        for i,(nm,v,f,a,g) in enumerate(R): V.append(v.astype(f32));F.append(f+n);n+=len(v);A.append(np.zeros((len(v),8),f32) if a is None else a.astype(f32));I.append(np.full(len(f),i,np.int16));N.append(nm);G.append(g)
        V=np.concatenate(V);F=np.concatenate(F);np.savez(f'hi_{s.n}.npz',V=V,F=F,A=np.concatenate(A),I=np.concatenate(I),names=np.array(N),grp=np.array(G));print(s.n,'parts',len(R),'verts',len(V),'tris',len(F),'%.1f s'%(time.time()-s.t),flush=True)
def cs(a): return np.cos(a),np.sin(a)
def pants(name,push=[],disp=None,n=2):
    """-> V,F,A: cos,sin of the angle, height, side"""
    z=np.load(f'pants_{name}.npz');x,F,p=z['x'],z['F'],z['par'];c,s_=cs(p[:,0]);a=np.stack([c,s_,p[:,1],p[:,2]],1)
    for d,reg,lim in push: x=pushin(x,d,reg,lim)
    V,F,a=cloth.loop(cloth.lap(x,F,1,.4),F,[a],n);return finish(V,F,a,disp)
def shirt(name,push=[],disp=None,n=2):
    """-> V,F,A: cos,sin around the trunk, height, sleeve, place along the arm, cos,sin around the arm, side"""
    z=np.load(f'shirt_{name}.npz');x,F,p=z['x'],z['F'],z['par'];c,s_=cs(p[:,0]);C,S_=cs(p[:,4]);a=np.stack([c,s_,p[:,1],p[:,2],p[:,3],C,S_,p[:,5]],1)
    for d,reg,lim in push+[(HP,lambda p:p[...,1]-1.030,.0125)]: x=pushin(x,d,reg,lim)
    V,F,a=cloth.loop(cloth.lap(x,F,1,.4),F,[a],n);return finish(V,F,a,disp)
def finish(V,F,a,disp):
    if disp is not None: h=disp(a);V=V+vnorm(V,F)*h[:,None]
    return V.astype(f32),F,np.pad(a,((0,0),(0,8-a.shape[1]))).astype(f32)
def outof(V,F,f,lim=.0025,it=3):
    """cloth goes over what is inside of it"""
    V=V.copy()
    for i in range(it):
        d=f(V);k=np.flatnonzero(d<lim)
        if not len(k): break
        g=grad(f,V[k],.004);V[k]+=g*np.minimum(lim-d[k],.012)[:,None]
    return V.astype(f32)
def hands(m,cut=None,grips=(('trig',0.),('fore',1.15)),pl=False,h=.0026):
    for s,(g,r) in zip((1,-1),grips):
        c=mx(HD,s);l=lambda p,s=s,r=r:Q.local(p,s,r)
        if cut is not None: m.add(f'hand{s}',lambda p,g=g,l=l:Q.hand(l(p),g)[0],c-.115,c+.115,h,'a')
        m.add(f'glove{s}',lambda p,g=g,l=l:Q.glove(l(p),g,cut=cut),c-.115,c+.115,h,'a')
        if pl: m.add(f'plate{s}',lambda p,g=g,l=l:Q.plate(l(p),g),c-.115,c+.115,h,'a')
def under(m): m.add('under',lambda p:smax(smax(np.abs(TR(p)-.004)-.004,np.hypot(p[...,0],p[...,2]-.01)-.105,.004),np.maximum(p[...,1]-1.500,1.36-p[...,1]),.004),(-.12,1.35,-.16),(.12,1.52,.13),.004)
def boot(m,h=.17,r=.05,hh=.0028):
    for s in (1,-1):
        c=np.array([AN[0]*s,0,AN[2]])
        for n,f in (('boot',lambda q:B.detail(q,h,r)),('sole',B.sole),('lace',lambda q:B.laces(q,h,r,.098 if h<.2 else 9.))): m.add(f'{n}{s}',lambda p,f=f,s=s:f(B.loc(p,s)),c+V(-.10,-.012,-.22),c+V(.10,h+.02 if n!='sole' else .05,.11),hh,'l')
def pocket(u,y,w,h,flap=.3,th=.0050,lf=.0030,r=.006):
    """height of a patch pocket with a lid over the cloth; u,y measured from its middle"""
    a=box2(u,y,w/2,h/2,r);k=SS(.0012,-.0022,a);f=box2(u,y-h/2+h*flap/2,w/2+.002,h*flap/2+.002,r*.6);return np.maximum(th*k*(1-.35*SS(-.012,0,a)),(th+lf)*SS(.0012,-.0020,f))
def belt(m,y=1.003,o=.0165,th=.006,hh=.0215,loops=(-2.55,-1.85,-.85,.85,1.85,2.55,3.1)):
    m.add('belt',lambda p:beltz(p,o,th,y,hh),*WB,.0030)
    def lp(p): d=HP(p);a=np.arctan2(p[...,0],-p[...,2]);r=np.hypot(p[...,0],p[...,2]);return np.min([smax(np.abs(d-o-.005)-.0035,np.maximum(np.abs((a-k)*r)-.0072,np.abs(p[...,1]-y)-hh-.006),.002) for k in loops],0)
    if loops: m.add('loops',lp,*WB,.0030)
# ================================================================ raider
def t1():
    m=M('t1');v=Vest1()
    for n,f in v.parts(): m.add('v_'+n,f,*VB,.0034)
    m.add('collar',Collar(),(-.13,1.42,-.13),(.13,1.61,.16),.0024);m.add('face',H.face,*HB,.0026);m.add('eyes',H.eyes,(-.05,1.69,-.105),(.05,1.73,-.06),.0015);m.add('mask',lambda p:H.shell(H.ymask,p,cut=H.cut_t1),*HB,.0026);hands(m,.95);boot(m)
    for s in (1,-1): e=mx(EL,s);m.add(f'cuff{s}',Cuff(s,UA*.80,.052),e-.15,e+.15,.0028,'a');m.add(f'arm{s}',lambda p,s=s:BD.armf(p,s),e-V(.12,.12,.27),e+V(.12,.16,.12),.004,'a')
    under(m);belt(m);bk=On(HP,0,1.003,.0225,x=0,tilt=.3)
    def ol(p):
        q=bk(p);x,y,z=q[...,0],q[...,1],q[...,2];a=smax(box2(x,y,.047,.029,.010),np.abs(z-.0065)-.0065,.003);a=smin(a,smax(box2(np.abs(x)-.030,y,.020,.020,.006),np.abs(z-.010)-.0055,.003),.002);return smax(a,-smax(box2(x,y,.010,.022,.003),.0095-z,.001),.002)
    m.add('buckle',ol,(-.07,.95,-.25),(.07,1.05,-.08),.0024)
    for i,a in enumerate((97,-97)): k=On(HP,a,.998,.019,tilt=.2);m.at(f'hip{i}',k,.085,lambda p,k=k:pouch(k(p),.078,.090,.034,r=.010,flap=.45))
    def disp(a):
        an=np.arctan2(a[:,1],a[:,0]);y=a[:,2];w=an-1.72;h=pocket(w*.108,y-.690,.150,.185,.27)
        b=(an-2.50);b=pocket(b*.125,y-.862,.125,.120,.33,th=.0032,lf=.0026)*(y>.7);return np.maximum(h,b)
    V_,F,a=pants('t',disp=disp);V_=outof(V_,F,lambda p:B.solid(p));m.cloth('pants',V_,F,a,'l')
    V_,F,a=shirt('t1',[(VT,lambda p:v.reg(p),.011)]);m.cloth('shirt',V_,F,a,'s');m.run()
# ================================================================ mirage
def hreg(p):
    """webbing over the shoulders down to the belt: under zero on the strap"""
    x,y,z=np.abs(p[...,0]),p[...,1],p[...,2];xf=np.interp(y,[1.36,1.44,1.52],[.126,.113,.103]);a=np.arctan2(x,-z);af=np.interp(y,[1.0,1.10,1.20,1.36],[1.36,1.30,1.17,.838]);xb=np.interp(y,[1.0,1.15,1.35,1.52],[.070,.078,.098,.105]);f=z<.02;c=np.where(f,np.where(y>1.36,x-xf,(a-af)*np.hypot(x,z)*.93),x-xb);w=np.where(f,.0105+.0080*SS(1.350,1.362,y),.0165);return np.maximum(np.abs(c)-w,1.02-y)
def harness(p): return panel(VT(p),hreg(p),.0135,.0042,.0016)
def hbuckle(p):
    d=VT(p);x,y,z=np.abs(p[...,0]),p[...,1],p[...,2];o=None
    for yy in (1.352,): xf=np.interp(yy,[1.0,1.2,1.35,1.44,1.52],[.158,.150,.128,.112,.103]);e=np.maximum(box2(x-xf,y-yy,.0235,.0145,.003),-np.minimum(box2(x-xf,y-yy-.0055,.0165,.0024,.001),box2(x-xf,y-yy+.0055,.0165,.0024,.001)));o=np.where(z<0,panel(d,e,.0160,.0055,.0015),1.)
    for yy in (1.405,1.440): xf=np.interp(yy,[1.0,1.2,1.35,1.44,1.52],[.158,.150,.128,.112,.103]);o=np.minimum(o,np.where(z<0,panel(d,box2(x-xf,y-yy,.0205,.0050,.002),.0165,.0040,.0012),1.))
    return o
def drop(sd=1,y=.735): return Holster(sd,y=y)
def holster(m,sd=1,y=.735,sy=(.745,.660),o=.016):
    h=Holster(sd,y=y,o=o+.006);m.at('holster',h.at,.13,h,h=.0026,grp='l')
    for i,yy in enumerate(sy): b=Band(sd,yy,.026,o=o,th=.004,sl=.06);c=np.array([HIP[0]*sd,yy,0]);m.add(f'hs_strap{i}',b,c-V(.15,.045,.16),c+V(.15,.045,.16),.003,'l')
    def up(p):
        q=h.at(p);d=HP(p);r=np.maximum(np.abs(q[...,0]+.002)-.0135,np.maximum(y+.050-p[...,1],p[...,1]-.99));return smax(np.abs(d-o-.002)-.0022,np.where(p[...,0]*sd>.05,r,1.),.0012)
    m.add('hs_up',up,(.05 if sd>0 else -.27,.76,-.16),(.27 if sd>0 else -.05,1.01,.16),.003,'l');return h
def t2():
    m=M('t2');m.add('face',H.face,*HB,.0026);m.add('wrap',H.wrapped,(-.14,1.50,-.18),(.14,1.89,.16),.0024);m.add('scarf',H.kerchief(TR),(-.19,1.24,-.24),(.19,1.63,.20),.0026);m.add('shades',H.shades,(-.10,1.66,-.14),(.10,1.76,.04),.0015);m.add('glass',H.glass,(-.08,1.66,-.13),(.08,1.76,-.05),.0014);hands(m,.95);boot(m)
    for s in (1,-1): e=mx(EL,s);m.add(f'cuff{s}',Cuff(s,UA*.92,.062),e-.16,e+.16,.0028,'a');m.add(f'arm{s}',lambda p,s=s:BD.armf(p,s),e-V(.12,.12,.27),e+V(.12,.16,.12),.004,'a')
    belt(m,th=.005,o=.0165);k=On(HP,0,1.003,.0215,x=0,tilt=.3);m.at('buckle',k,.06,lambda p:buckle(k(p),.056,.042,.0065),h=.002)
    m.add('harness',harness,(-.25,.98,-.24),(.25,1.60,.25),.0032);m.add('hbuckle',hbuckle,(-.2,1.32,-.24),(.2,1.47,.0),.0026)
    for i,(a,w,h,y,dp,fl) in enumerate(((-88,.070,.098,.992,.034,.42),(-140,.086,.088,.995,.036,.45),(148,.062,.078,1.0,.030,.45))): q=On(HP,a,y,.019,tilt=.2);m.at(f'pou{i}',q,.09,lambda p,q=q,w=w,h=h,dp=dp,fl=fl:pouch(q(p),w,h,dp,r=.009,flap=fl))
    holster(m)
    def disp(a): an=np.arctan2(a[:,1],a[:,0]);y=a[:,2];return pocket((an-2.42)*.125,y-.868,.135,.140,0.02,th=.0022,lf=0.,r=.012)*(y>.7)
    V_,F,a=pants('jn',disp=disp);V_=outof(V_,F,lambda p:B.solid(p));m.cloth('pants',V_,F,a,'l')
    def ds(a):
        an=np.arctan2(a[:,1],a[:,0]);u=np.abs(an)*.150;b=a[:,3]<.5;f=np.abs(an)<1.5;h=pocket(u-.080,a[:,2]-1.300,.098,.112,.36,th=.0026,lf=.0030)*b*f;return h+.0018*SS(.0165,.0150,np.abs(an)*.150)*b
    V_,F,a=shirt('t2',[(VT,lambda p:hreg(p)-.003,.0118),(TR,H.ktip,.010)],ds);m.cloth('shirt',V_,F,a,'s');m.run()
# ================================================================ guard and night: common dress
def uniform(m,v,pl=True,bh=.275,pn='ct',knee=True,push=[]):
    under(m)
    m.add('collar',Collar(y1=1.572,op=30.,drop=.045,tip=.066,r0=.0690,fl=.50,tilt=.26),(-.14,1.42,-.14),(.14,1.63,.17),.0024);m.add('face',H.face,*HB,.0026);m.add('eyes',H.eyes,(-.05,1.69,-.105),(.05,1.73,-.06),.0015);hands(m,None,pl=pl);boot(m,bh,.052)
    if knee:
        for s in (1,-1):
            k=Pad(s,o=.0175);m.at(f'pad{s}',k.at,.115,k.soft,h=.0026,grp='l');m.at(f'cup{s}',k.at,.115,k.hard,h=.0024,grp='l')
            for i,yy in enumerate((.533,.425)): b=Band(s,yy,.024,o=.016,th=.0035);c=np.array([KN[0]*s,yy,0]);m.add(f'kstrap{i}{s}',b,c-V(.12,.03,.12),c+V(.12,.03,.13),.003,'l')
    def disp(a):
        an=np.arctan2(a[:,1],a[:,0]);y=a[:,2];w=an-1.62;h=pocket(w*.108,y-.665,.140,.165,.30)*(a[:,3]<0);b=pocket((an-2.50)*.125,y-.875,.110,.105,.36,th=.0028,lf=.0026)*(y>.7);return np.maximum(h,b)
    V_,F,a=pants(pn,push,disp=disp);V_=outof(V_,F,lambda p:B.solid(p,bh,.052),.0085);m.cloth('pants',V_,F,a,'l')
    def ds(a): w=a[:,3]>.5;an=np.arctan2(a[:,6],a[:,5]);u=(np.abs(an)-1.35)*.07;return pocket(u,a[:,4]-.135,.086,.105,.30,th=.0028,lf=.0026)*w*(a[:,4]<.24)
    V_,F,a=shirt('long',[(VT,lambda p:v.reg(p),.011)],ds);m.cloth('shirt',V_,F,a,'s')
def ct1():
    m=M('ct1');v=Vest2()
    for n,f in v.parts(): m.add('v_'+n,f,*VB,.0033)
    uniform(m,v);m.add('mask',lambda p:H.shell(H.ymask,p,cut=H.cut_ct),*HB,.0026);h=H.Helmet();hb=((-.145,1.58,-.19),(.145,1.90,.17));m.add('helmet',h.shell,*hb,.0026);m.add('rails',h.rails,*hb,.0024);m.add('ears',h.pads,(-.13,1.64,-.05),(.13,1.75,.06),.0026);m.add('chin',h.strap,(-.11,1.58,-.15),(.11,1.76,.06),.0022)
    m.add('goggles',lambda p:H.goggles(p)[0],(-.11,1.72,-.18),(.11,1.87,-.03),.0024);m.add('lens',lambda p:H.goggles(p)[1],(-.11,1.72,-.18),(.11,1.87,-.03),.0020);m.add('gstrap',lambda p:H.gstrap(p,h),*hb,.0026)
    belt(m,loops=None,hh=.0245,o=.0175,th=.007);k=On(HP,0,1.003,.0245,x=0,tilt=.3);m.at('buckle',k,.06,lambda p:smax(rbox(k(p),(0,0,.006),(.031,.0255,.0065),.005),-smax(box2(np.abs(k(p)[...,0])-.017,k(p)[...,1],.004,.015,.002),.007-k(p)[...,2],.001),.001),h=.002)
    for i,(a,w,h_,y,dp) in enumerate(((-75,.070,.090,.995,.034),(-118,.078,.080,1.0,.034),(118,.078,.080,1.0,.034),(-158,.060,.075,1.0,.030))): q=On(HP,a,y,.022,tilt=.2);m.at(f'pou{i}',q,.09,lambda p,q=q,w=w,h_=h_,dp=dp:pouch(q(p),w,h_,dp,r=.009,flap=.42))
    holster(m);m.run()
def ct2():
    m=M('ct2');v=Vest3()
    for n,f in v.parts(): m.add('v_'+n,f,*VB,.0033) if n!='pack' else m.add('v_pack',f,(-.12,1.10,.06),(.12,1.44,.34),.0030)
    uniform(m,v);m.add('mask',lambda p:H.shell(H.ymask,p,cut=H.cut_ct),*HB,.0026)
    belt(m,loops=None,hh=.0245,o=.0175,th=.007);k=On(HP,0,1.003,.0245,x=0,tilt=.3);m.at('buckle',k,.06,lambda p:buckle(k(p),.060,.046,.007),h=.002)
    for i,(a,w,h_,y,dp) in enumerate(((-82,.074,.092,.995,.034),(-128,.078,.080,1.0,.034),(125,.078,.080,1.0,.034))): q=On(HP,a,y,.022,tilt=.2);m.at(f'pou{i}',q,.09,lambda p,q=q,w=w,h_=h_,dp=dp:pouch(q(p),w,h_,dp,r=.009,flap=.42))
    holster(m);m.run()
NAV=(.13,.15,.21);BK=(.12,.12,.125);OLV=(.24,.225,.18)
COL=dict(v_vest=(.62,.57,.45),v_edge=(.24,.23,.18),v_band=(.55,.51,.41),v_pads=(.20,.19,.15),v_trim=(.25,.24,.18),v_bag=(.2,.19,.15),v_back=(.5,.46,.36),v_handle=(.2,.19,.15),collar=(.55,.42,.34),cuff=(.6,.47,.38),shirt=(.55,.42,.34),face=(.7,.5,.4),hand=(.7,.5,.4),arm=(.7,.5,.4),eyes=(.9,.9,.88),mask=(.21,.185,.12),pants=(.21,.185,.12),loops=(.21,.185,.12),glove=(.1,.1,.1),boot=(.45,.36,.25),sole=(.22,.17,.12),lace=(.28,.23,.17),belt=(.13,.12,.10),buckle=(.34,.32,.22),hip=(.17,.16,.13),wrap=(.5,.25,.2),scarf=(.5,.25,.2),harness=(.42,.33,.18),hbuckle=(.2,.18,.14),pou=(.28,.18,.1),holster=(.1,.1,.1),helmet=NAV,goggles=BK,lens=(.05,.06,.07),glass=(.03,.03,.03),shades=(.06,.06,.06),cup=(.3,.3,.3),pad=BK,hs_strap=(.16,.11,.07),hs_up=(.16,.11,.07),under=(.2,.2,.18))
def look(name,out,views=(0,90,180,270),px=430,box=None,ao=10):
    from rv import show
    z=np.load(f'hi_{name}.npz');V_,F,I,N=z['V'],z['F'],z['I'],z['names'];L=[]
    for i,n in enumerate(N):
        f=F[I==i];u,j=np.unique(f,return_inverse=True);k=n.rstrip('-0123456789');L.append((V_[u],j.reshape(-1,3),COL.get(n,COL.get(k,(.4,.4,.4)))))
    return show(L,out,views=views,px=px,ao=ao,box=box)
if __name__=='__main__':
    for n in sys.argv[1:]:
        globals()[n]();t=time.time();c={'t2':(.24,.19,.15)}.get(n);COL.update(shirt=c or COL['shirt'],cuff=c or COL['cuff']);COL.update(pants=(.33,.38,.44)) if n=='t2' else 0
        if n in('ct1','ct2'): u=NAV if n=='ct1' else BK;COL.update({k:u for k in('shirt','pants','collar')});COL.update({k:(BK if n=='ct1' else OLV) for k in list(COL)+['v_mag','v_um','v_side','v_bl','v_web','v_pack','v_low','v_chest','v_straps','v_belt','v_buckle','v_bag2'] if k.startswith('v_')});COL.update(under=(.2,.2,.2),kstrap=BK,hs_strap=BK,hs_up=BK,gstrap=BK,rails=BK,chin=BK,v_radio=BK,mask=BK,boot=BK,sole=BK,lace=BK,plate=BK,pou=BK,ears=OLV)
        print(look(n,f'a_{n}.jpg'),'%.1f s'%(time.time()-t))
