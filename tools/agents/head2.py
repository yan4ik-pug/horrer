"""Hats and other things of the remaining agents: knitted hat, cap, beret, field hat, fur hat, heavy helmet with a visor, night glasses, headset, beard, packs, cartridge belts."""
import numpy as np,sys
sys.path.insert(0,'../sk')
from sdf import *;import head as H;from head import skull,sx,face,wv,crease;from gear import *
from pt import fbm
from body import *;from body import _u,_f
def hi(p,y0,k): return p[...,1]-(y0-k*(p[...,2]+.10))
# ---------------------------------------------------------------- knitted hat
def beanie(p):
    q=sx(p);d=smin(skull(p,.0095),ell(q,(.0785,1.7010,.0120),(.0095,.0290,.0190)),.02);d=smin(d,ell(p,(0,1.806,.030),(.074,.045,.082)),.03)-.0016*wv(p,26,3.);e=hi(p,1.7580,.36);s=smax(np.maximum(d,-(d+.006)),-e,.004);r=smax(np.abs(d-.0035)-.0045,np.abs(e-.021)-.0205,.0045);return smin(s,r,.003)
# ---------------------------------------------------------------- cap
def capd(p,o=0.): q=sx(p);return smin(skull(p,.0085+o),ell(p,(0,1.7830,.010),(.0870+o,.0640+o,.1040+o)),.025)
def cape(p): return hi(p,1.7640,.17)
def peak(p):
    x,y,z=p[...,0],p[...,1],p[...,2];t=np.maximum(-z-.085,0);q=np.clip(t/.03,.35,1);yv=1.7670-.22*t-5.6*x*x*q;r=np.sqrt((x/.0800)**2+((z+.0750)/.0930)**2);return smax(np.abs(y-yv)/np.sqrt(1+(11.2*x*q)**2+.05)-.0027,np.maximum((r-1)*.085,z+.060),.0016),r
def cap_(p):
    d=capd(p);x,y,z=np.abs(p[...,0]),p[...,1],p[...,2];s=smax(np.maximum(d,-(d+.0040)),-cape(p),.003);hole=np.maximum(np.sqrt((x/.036)**2+((y-1.744)/.030)**2)*.03-.03,-z+.03);s=smax(s,-hole,.002);b=smax(np.abs(d+.001)-.0020,np.maximum(np.abs(y-1.7490)-.0085,-z+.05),.0015);k,_=peak(p);return smin(np.minimum(np.minimum(s,b),ell(p,(0,1.8475,.010),(.0075,.0036,.0075))),k,.003)
# ---------------------------------------------------------------- beret
def beret(p):
    x,y,z=p[...,0],p[...,1],p[...,2];a=np.arctan2(x-.02,-z);d=ell(p,(.014,1.8030,.004),(.1080,.0360,.1200),rot(0,0,-.17));d=smin(d,ell(p,(.0600,1.7830,.002),(.0600,.0440,.0900),rot(0,0,-.55)),.035);d=smin(d,smax(skull(p,.0108),-hi(p,1.7740,.17),.004),.022);d=d-.0030*crease((a*.9+.16*np.sin(z*40)+y*5.)/1.1)*np.clip((x+.02)/.05,0,1)-.0014*wv(p,22,5.)
    e=hi(p,1.7720,.17);b=smax(np.abs(skull(p,.0098))-.0036,np.abs(e+.0005)-.0095,.0025);d=smax(d,-(e-.002),.004);return smin(d,b,.004)
def badge(p): q=(p-V(-.0420,1.7930,-.0950))@rot(-.20,.42,0);x,y,z=q[...,0],q[...,1],q[...,2];d=ell(q,(0,0,0),(.0125,.0160,.0100));r=np.sqrt((x/.0125)**2+(y/.016)**2);return smax(d,z+.0002-.0*r,.001)
# ---------------------------------------------------------------- field hat
def brimy(p): x,y,z=p[...,0],p[...,1],p[...,2];a=np.arctan2(x,-z);r=np.hypot(x,z-.008);return 1.7660+.0095*np.sin(2*a+.5)*np.clip((r-.09)/.07,0,1)+.0055*np.sin(3*a+2.1)*np.clip((r-.09)/.07,0,1)-.26*np.maximum(r-.105,0),r,a
def boonie(p):
    x,y,z=p[...,0],p[...,1],p[...,2];n=wv(p,17,2.);c=smax(ell(p,(0,1.7750,.009),(.0950,.0930,.1120)),y-1.8450-.004*n,.022)-.0015*n;yb,r,a=brimy(p);c=smax(c,yb-.003-y,.003);R=.1600+.004*np.sin(2*a+1);b=smax(np.abs(y-yb)-.0021,np.maximum(r-R,.080-r),.0016);rim=np.sqrt((y-yb)**2+(r-R)**2)-.0032;w=smax(ell(p,(0,1.7750,.009),(.0972,.0952,.1142)),np.abs(y-yb-.0125)-.0085,.0015);return smin(np.minimum(np.minimum(c,b),rim),w,.002)
# ---------------------------------------------------------------- fur hat with the flaps down
def fur(p):
    q=sx(p);y=p[...,1];z=p[...,2];n=fbm(np.asarray(p,f32).reshape(-1,3)*np.array([1,.55,1],f32),190,3,2).reshape(y.shape)-.5;n2=fbm(np.asarray(p,f32).reshape(-1,3),45,7,2).reshape(y.shape)-.5
    c=smin(skull(p,.012),ell(p,(0,1.7930,.010),(.0960,.0660,.1120)),.02);f=ell(p,(0,1.7980,-.0930),(.0800,.0400,.0250),rot(.25,0,0));s=ell(q,(.0930,1.7820,.0080),(.0230,.0420,.0980));e=ell(q,(.0915,1.6880,.0140),(.0210,.0680,.0480),rot(0,0,.10));b=ell(p,(0,1.7100,.0980),(.0800,.0760,.0290));d=smin(smin(f,s,.045),smin(e,b,.045),.030)-.0085*n-.0060*n2;t=smax(c,-(hi(p,1.7700,.20)),.004);return smin(d,t,.004)
# ---------------------------------------------------------------- heavy helmet
class Heavy(H.Helmet):
    def __init__(s): super().__init__(.006,0)
    def dome(s,p,o=0.): return super().dome(p,o+.0065)
    def low(s,p): x,z=np.abs(p[...,0]),p[...,2];a=np.clip((z+.040)/.030,0,1);a=a*a*(3-2*a);return 1.7700-.098*a-.016*np.clip((z-.03)/.06,0,1)
    def visor(s,p):
        q=sx(p);x,y,z=q[...,0],q[...,1],q[...,2];d=ell(q,(0,1.7000,-.0080),(.1290,.1750,.1500));reg=np.maximum(np.maximum(z+.010+.10*np.maximum(1.70-y,0),y-1.7900),1.5880+1.1*x*x-y);return smax(np.abs(d)-.0024,reg,.0016),d,reg
    def frame(s,p):
        q=sx(p);_,d,reg=s.visor(p);f=smax(np.abs(d)-.0048,np.abs(reg+.0035)-.0060,.002);h=cyl(q,(.1190,1.7560,-.0060),(.1330,1.7560,-.0060),.0165,.003);bar=smax(np.abs(d-.004)-.0050,np.maximum(np.abs(q[...,1]-1.7900)-.0100,q[...,2]+.02),.002);return np.minimum(np.minimum(f,h),bar)
def nvg(p):
    """night glasses turned up on the front of the helmet"""
    q=sx(p);m=box(p,(0,1.8060,-.1120),(.0190,.0170,.0135),rot(.35,0,0),r=.003);a=box(p,(0,1.8420,-.1310),(.0095,.0260,.0060),rot(.38,0,0),r=.003);b=box(p,(0,1.8680,-.1500),(.0300,.0100,.0130),rot(.60,0,0),r=.005);A,B_=V(.0330,1.8480,-.1420),V(.0330,1.9080,-.1870);t=cyl(q,A,B_,.0168,.003);u=unit(B_-A);r1=cyl(q,B_-u*.010,B_+u*.004,.0190,.002);r0=cyl(q,A-u*.004,A+u*.008,.0180,.002);k=cyl(q,B_-u*.001,B_+u*.007,.0145,.001);return np.minimum(np.minimum(np.minimum(m,a),smin(b,t,.006)),smax(np.minimum(r1,r0),-k,.001))
def nvlens(p): q=sx(p);A,B_=V(.0330,1.8480,-.1420),V(.0330,1.9080,-.1870);u=unit(B_-A);return cyl(q,B_-u*.006,B_+u*.0005,.0150,.001)
# ---------------------------------------------------------------- headset
def headset(p):
    q=sx(p);x,y,z=q[...,0],q[...,1],q[...,2];c=ell(q,(.0920,1.6960,.0120),(.0190,.0370,.0320));c=smax(c,x-.1030,.004);rg=smax(np.abs(ell(q,(.0830,1.6960,.0120),(.0150,.0400,.0345)))-.0040,np.abs(x-.0830)-.0065,.003);d=skull(p,.0140);b=smax(np.abs(d-.0015)-.0030,np.maximum(np.abs(z-.030-.6*np.maximum(1.735-y,0))-.0105,1.705-y),.002);return np.minimum(smin(c,rg,.004),b)
def mic(p): a=cap(p,(-.0980,1.6800,-.0120),(-.0720,1.6480,-.0760),.0021);b=cap(p,(-.0720,1.6480,-.0760),(-.0300,1.6420,-.1130),.0021);return np.minimum(np.minimum(a,b),ell(p,(-.0240,1.6420,-.1150),(.0110,.0058,.0058)))
# ---------------------------------------------------------------- beard
def beardm(p):
    """over zero where hair grows"""
    q=sx(p);x,y,z=q[...,0],q[...,1],q[...,2];top=np.interp(x,[0,.018,.032,.050,.066,.080],[1.6705,1.6690,1.6500,1.6480,1.6720,1.7050]);a=np.minimum(np.minimum(top-y,.034-z),y-1.6020-.18*np.maximum(z+.03,0));lips=(np.sqrt((x/.0250)**2+((y-1.6425)/.0085)**2)-1)*.0085;lips=np.where(z<-.06,lips,.05);return np.minimum(a,lips)
def beard(p):
    m=beardm(p);n=fbm(np.asarray(p,f32).reshape(-1,3)*np.array([1,.30,1],f32),330,5,2).reshape(m.shape)-.5;t=.0085*np.clip(m/.016,0,1)**.8*(1+.55*np.clip((1.640-p[...,1])/.03,0,1))+.0030*n*np.clip(m/.006,0,1);d=face(p)-t;return smax(d,-m-.0008,.0015)
# ---------------------------------------------------------------- pack with a roll on it
class Pack:
    def __init__(s,o=.036,y=1.290,w=.255,h=.330,d=.115,roll=True): s.at=On(VT,180,y,o,x=0,tilt=.15);s.w,s.h,s.d,s.roll=w,h,d,roll
    def body(s,p):
        q=s.at(p);w,h,d=s.w,s.h,s.d;x,y,z=q[...,0],q[...,1],q[...,2];n=.0022*wv(p,20,8.);b=rbox(q,(0,-.010,d/2),(w/2,h/2,d/2),.034)-n;l=smax(rbox(q,(0,h/2-.030,d/2+.003),(w/2+.004,.062,d/2+.007),.032)-n*.7,h/2-.088+.010*np.cos(x*26)-y,.004);b=smin(b,l,.0015);b=smin(b,pouch(q-V(0,-.070,d-.004),w*.74,h*.44,.040,r=.018,flap=.34,lift=.004,belly=.006),.004)
        for s_ in (-1,1): b=smin(b,rbox(q,(s_*(w/2+.014),-.075,d*.48),(.024,.078,.042),.016)-n*.6,.004)
        return b
    def straps(s,p):
        q=s.at(p);h,d=s.h,s.d;b=rbox(q,(0,-.010,d/2),(s.w/2+.003,h/2+.004,d/2+.008),.036);x=np.abs(np.abs(q[...,0])-.062)-.0105;o=smax(np.abs(b-.0020)-.0020,np.maximum(np.maximum(x,-q[...,2]+.03),-.055-q[...,1]),.0012);k=smax(np.abs(b-.0045)-.0045,np.maximum(box2(np.abs(q[...,0])-.062,q[...,1]-.045,.0165,.0110,.003),-q[...,2]+.05),.002);return np.minimum(o,k)
    def bed(s,p): q=s.at(p);y0,z0=s.h/2+.040,s.d*.50;r=np.hypot(q[...,1]-y0,q[...,2]-z0);a=np.arctan2(q[...,1]-y0,q[...,2]-z0);b=smax(r-.0440-.0016*wv(p,24,2.),np.abs(q[...,0])-s.w/2-.030,.014);sp=.0030*np.clip(np.cos((r/.0085-a/6.283)*6.283),-1,1);b=b-np.where(np.abs(q[...,0])>s.w/2+.02,sp*.7,0);t=smax(np.abs(r-.0455)-.0020,np.abs(np.abs(q[...,0])-.062)-.0105,.0012);return b,t
    def parts(s): L=[('pk_body',s.body),('pk_strap',s.straps)];return L+([('pk_roll',lambda p:s.bed(p)[0]),('pk_tie',lambda p:s.bed(p)[1])] if s.roll else [])
# ---------------------------------------------------------------- cartridge belt over the shoulder
class Bando:
    def __init__(s,sd=1,o=.0150,surf=None): s.sd=sd;s.o=o;s.S=surf or VT;s.n=unit(np.array([.865,.501]));s.c=float(s.n@np.array([-.100,1.500]))
    def uv(s,p):
        x,y,z=p[...,0]*s.sd,p[...,1],p[...,2];a,b=x/.0256,z/.0121;l=np.maximum(np.sqrt(a*a+b*b),1e-6);a,b=a/l,b/l;g=np.sqrt((s.n[0]*(1-a*a))**2+(s.n[0]*a*b)**2+s.n[1]**2);return (x*s.n[0]+y*s.n[1]-s.c)/g,x*s.n[1]-y*s.n[0]
    def belt(s,p): v,t=s.uv(p);d=s.S(p);e=np.abs(v)-.0265;b=panel(d,np.maximum(e,1.03-p[...,1]),s.o,.0045,.0018);lp=np.where(p[...,2]<.02,panel(d,np.maximum(np.abs(v+.004)-.0135,1.03-p[...,1]),s.o+.0045,.0060+.0040*np.abs(np.cos(t/.0165*np.pi)),.002),1.);return smin(b,lp,.001)
    def shells(s,p):
        v,t=s.uv(p);d=s.S(p)-s.o-.0125;k=(t/.0165-.5);k=(k-np.round(k))*.0165;r=np.sqrt(k*k+d*d);L=np.abs(v-.001)-.0275;c=smax(r-.0066,L,.0012);rim=smax(r-.0074,np.abs(v+.0258)-.0014,.0006);c=np.minimum(c,rim);f=np.maximum(np.maximum(p[...,2]-.005,np.abs(p[...,0])-.165),np.maximum(1.085-p[...,1],p[...,1]-1.455));return smax(c,f,.001)
# ---------------------------------------------------------------- hard pads on the shoulders, collar of the heavy armour
def spad(p,s):
    q=p*V(s,1,1);S=SH;u=_u;d=q-V(*S);t=d@V(*u);a=np.linalg.norm(d-t[...,None]*V(*u),axis=-1);c=ell(q,tuple(S+u*.030+np.array([.012,.006,0])),(.0950,.1080,.0980));o=None
    for i,(t0,w) in enumerate(((.000,.052),(.066,.036),(.124,.034))): e=smax(np.abs(c-.004*(2-i)-.001)-.0055,np.maximum(np.abs(t-t0+.000)-w,.045-(q[...,0]-S[0])-.055),.005);o=e if o is None else np.minimum(o,e)
    return o
def gorget(p):
    x,y,z=p[...,0],p[...,1],p[...,2];r=np.hypot(x/1.02,(z-.016)/1.04);R=.0920+.10*np.maximum(y-1.52,0);top=1.585+.16*np.clip(z+.02,0,.06)-.35*np.maximum(-z-.05,0);c=smax(np.abs(r-R)-.0085,np.maximum(y-top,1.470-y),.006);gap=np.maximum(np.abs(x)-.016,z);return smax(c,-gap,.004)
if __name__=='__main__':
    import time;from rv import show;t=time.time();c=(.6,.6,.62);sk=(.72,.52,.42);bb=((-.19,1.45,-.24),(.19,1.95,.20));h=.0026;L=[]
    fc=mesh(H.face,(-.13,1.47,-.17),(.13,1.87,.14),h,nrm=False);ey=mesh(H.eyes,(-.05,1.69,-.105),(.05,1.73,-.06),.0015,nrm=False);hv=Heavy();P=[]
    def M(f,b=bb,h=h): return mesh(f,*b,h,nrm=False)
    from PIL import Image
    sets={'beanie':[beanie],'cap':[cap_],'beret':[beret,badge,headset,mic,beard],'boonie':[boonie],'fur':[fur],'heavy':[hv.shell,lambda p:hv.visor(p)[0],hv.frame,gorget],'nvg':[H.Helmet().shell,nvg,nvlens]}
    for n in (sys.argv[1:] or sets):
        x=[(fc[0],fc[1],sk),(ey[0],ey[1],(.9,.9,.9))]
        for i,f in enumerate(sets[n]): v,F=M(f);x.append((v,F,[(.45,.47,.42),(.75,.65,.3),(.15,.15,.16),(.1,.1,.1),(.25,.18,.13)][i%5]))
        show(x,f'h_{n}.jpg',views=(0,40,90,180),px=260,box=((-.17,1.48,-.2),(.17,1.94,.17)));P.append(Image.open(f'h_{n}.jpg'))
    w=max(a.width for a in P);im=Image.new('RGB',(w*2,sum(a.height for a in P[::2])));
    y=0
    for i,a in enumerate(P): im.paste(a,(i%2*w,y));y+=a.height if i%2 else 0
    im.save('h2.jpg',quality=88);print(im.size,'%.1f'%(time.time()-t))
