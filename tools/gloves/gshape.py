"""The glove as a distance field: open right hand. ev(p) gives the distance and everything the painter wants to know about a point."""
import numpy as np,numba as nb,sys,time
sys.path.insert(0,'../ag')
from sdf import smin,smax,ell,box2,mesh,ln,V
from rig import RA,FG,TB,f32
@nb.njit(parallel=True,fastmath=True,cache=True)
def _tube(P,S,C,R,out):
    m=len(S)
    for n in nb.prange(len(P)):
        x,y,z=P[n,0],P[n,1],P[n,2];b=9e9;k=0
        for i in range(0,m,2):
            d=(x-C[i,0])**2+(y-C[i,1])**2+(z-C[i,2])**2
            if d<b: b=d;k=i
        # two steps to the plane that goes through the point
        s=S[k]+(x-C[k,0])*R[k,0,2]+(y-C[k,1])*R[k,1,2]+(z-C[k,2])*R[k,2,2];ds=S[1]-S[0]
        for it in range(3):
            t=min(max((s-S[0])/ds,0.),m-1.0001);i=int(t);f=t-i;g=1-f
            cx=C[i,0]*g+C[i+1,0]*f;cy=C[i,1]*g+C[i+1,1]*f;cz=C[i,2]*g+C[i+1,2]*f;ax=R[i,0,2]*g+R[i+1,0,2]*f;ay=R[i,1,2]*g+R[i+1,1,2]*f;az=R[i,2,2]*g+R[i+1,2,2]*f
            a=(x-cx)*ax+(y-cy)*ay+(z-cz)*az;sc=S[0]+t*ds
            if it<2: s=sc+a*.9
        dx=x-cx;dy=y-cy;dz=z-cz
        out[n,0]=sc+a;out[n,1]=dx*(R[i,0,0]*g+R[i+1,0,0]*f)+dy*(R[i,1,0]*g+R[i+1,1,0]*f)+dz*(R[i,2,0]*g+R[i+1,2,0]*f);out[n,2]=dx*(R[i,0,1]*g+R[i+1,0,1]*f)+dy*(R[i,1,1]*g+R[i+1,1,1]*f)+dz*(R[i,2,1]*g+R[i+1,2,1]*f)
AX=[tuple(np.ascontiguousarray(a) for a in A) for A in RA]
def tube(P,i): o=np.empty((len(P),3));_tube(P.astype(np.float64),*AX[i],o);return o[:,0],o[:,1],o[:,2]
cl=lambda x,a=0.,b=1.: np.clip(x,a,b)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def rb(x,y,cx,cy,hx,hy,r): return box2(x-cx,y-cy,hx,hy,r)
FK=[.985,1.,.965,.865]
def radii(i,s):
    """half width, height to the back, height to the palm"""
    if i<4:
        L=FG[i]['L'];k=FK[i];J1=L[0];J2=L[0]+L[1];E=sum(L);x=[-.0275,-.010,0,.35*J1,.8*J1,J1,J1+.5*L[1],J2,E-.0098]
        return [np.interp(s,x,np.array(v)*k) for v in ([.0096,.0106,.0114,.0113,.0109,.0112,.0105,.0104,.0097],[.0070,.0088,.0104,.0102,.0099,.0104,.0095,.0093,.0082],[.0100,.0112,.0114,.0116,.0106,.0100,.0106,.0099,.0096])]
    x=[-.02,0,.02,.036,.044,.061,.0785,.1095-.0105];return [np.interp(s,x,v) for v in ([.0140,.0160,.0152,.0130,.0127,.0114,.0116,.0101],[.0120,.0130,.0128,.0118,.0117,.0106,.0102,.0086],[.0130,.0165,.0160,.0134,.0122,.0114,.0110,.0101])]
TSG=-1.
TIP=[.0098,.0098,.0096,.0086,.0108]
TOT=[sum(f['L']) for f in FG]+[sum(TB['L'])]
def padlist(i):
    if i<4: L=FG[i]['L'];k=FK[i];J1=L[0];J2=J1+L[1];return [(.0150*k,J1-.0046*k,.0093*k),(J1+.0044*k,J2-.0040*k,.0089*k),(J2+.0038*k,TOT[i]-.0034*k,.0080*k)]
    return [(.0500,.0740,.0095),(.0828,.1060,.0086)]
def finger(P,i,o=0.,det=True):
    s,x,y=tube(P,i);w,hd,hp=radii(i,s);h=np.where(y>0,hd,hp);E=TOT[i];T=TIP[i];s1=E-T;c=.22*hd
    f=dict(s=s,x=x,y=y)
    dsp=np.full(len(P),o)
    if det:
        # pads on the back, bending places between them, a cord along the sides
        up=ss(-.0004,.0014,y-.27*hd);pm=np.full(len(P),1.);b=None
        for n,(a,z,hw) in enumerate(padlist(i)):
            r=min(.0034,hw*.45);q=rb(s,x,(a+z)/2,0,(z-a)/2,hw,r);pm=np.minimum(pm,q)
        f['pad']=pm;dsp=dsp+.0013*ss(.0002,-.0011,pm)*up+.0004*ss(-.0008,-.0045,pm)*up
        J=np.r_[np.cumsum(FG[i]['L'])[:2]] if i<4 else np.array([.0785]);fl=np.min([np.abs(s-j) for j in J],0);f['flex']=fl
        dsp=dsp+(-.0010+.0007*np.cos(fl*2*np.pi/.0030))*ss(.0054,.0036,fl)*up*ss(-.0002,.0008,pm)
        # the seam behind the fingertip and the creases on the palm side
        dn=ss(.0010,-.0020,y);dsp=dsp-.0008*np.exp(-(fl/.0010)**2)*dn
        cd=np.abs(y-c);on=ss(.010,.015,s) if i<4 else np.where(x*TSG>0,ss(.006,.014,s),ss(.040,.046,s));f['cord']=np.where(on>.5,cd,9.);dsp=dsp+.0009*np.sqrt(np.clip(1-(cd/.0011)**2,0,1))*on-.0004*np.exp(-((cd-.0018)/.0006)**2)*on
    e=2.25;W=w+dsp;H=h+dsp;k=((np.abs(x)/W)**e+(np.abs(y)/H)**e)**(1/e);rr=np.sqrt(x*x+y*y);sd=np.where(k>1e-4,rr*(1-1/np.maximum(k,1e-4)),-np.minimum(W,H))
    # the round end
    z=np.maximum(s-s1,0);TT=T+dsp;q=((np.abs(x)/W)**e+(np.abs(y)/H)**e+(z/TT)**2.2)**(1/2.22);R=np.sqrt(x*x+y*y+z*z);se=np.where(q>1e-4,R*(1-1/np.maximum(q,1e-4)),-T);d=np.where(s>s1,se,sd);u=np.maximum((-.0135 if i<4 else -.004)-s,0);f['d']=np.where(u>0,np.where(d>0,np.sqrt(np.maximum(d,0)**2+u*u),np.maximum(d,u-.006)),d);return f
def palmbody(P,o=0.):
    x,y,z=P[:,0],P[:,1]-.0,P[:,2];Z=[-.06,-.045,-.03,-.015,0,.012,.03,.05,.068,.082,.092,.101]
    r=[np.interp(z,Z,v)+o for v in ([.0385,.0375,.0360,.0345,.0335,.0345,.0385,.0410,.0422,.0418,.0385,.030],[.0385,.0375,.0360,.0345,.0335,.0345,.0375,.0395,.0405,.0398,.036,.030],[.0300,.0292,.0278,.0262,.0248,.0238,.0218,.0196,.0172,.0150,.0118,.008],[.0300,.0292,.0278,.0262,.0252,.0250,.0246,.0226,.0188,.0156,.0130,.010])]
    W=np.where(x>0,r[0],r[1]);H=np.where(y>0,r[2],r[3]);e=2.35;k=((np.abs(x)/W)**e+(np.abs(y)/H)**e)**(1/e);rr=np.sqrt(x*x+y*y);sd=np.where(k>1e-4,rr*(1-1/np.maximum(k,1e-4)),-np.minimum(W,H));return np.where(z>.101,np.sqrt(np.maximum(sd,0)**2+(z-.101)**2),sd)
KX=np.array([-.05,-.0320,-.0122,.0094,.0305,.05]);KZ=np.array([.0735,.0825,.0905,.0950,.0905,.0825])
from scipy.interpolate import CubicSpline
_kz=CubicSpline(KX,KZ)
def zc(x): return _kz(np.clip(x,-.05,.05))
def guardline(x,z): return rb(x+.0010,z-zc(x)+.0095,0,0,.0430,.0168,.0095)
def panel(x,z):
    """the place on the back under the knuckles"""
    t=cl((z-.006)/.055);hw=.0262+.0060*t;top=zc(x)-.0296;return smax(smax(np.abs(x+.0005)-hw,z-top,.010),.0075-z,.010)
_tx=CubicSpline([.0,.015,.035,.055,.072,.080],[.0325,.0325,.0335,.0362,.0400,.0425]);TX=(np.linspace(0,.08,81),_tx(np.linspace(0,.08,81)))
def dome(P,i,o=0.):
    a=RA[i];C=a[1][np.argmin(np.abs(a[0]))];k=FK[i];return ell(P,(C[0]*.985,C[1]+(.0066,.0062,.0068,.0088)[i],C[2]-.0070),(.0118*k+o,.0110*k+o,.0172*k+o))
_ax=lambda i,x:np.array([np.interp(x,RA[i][0],RA[i][1][:,c]) for c in range(3)])
WB=[(_ax(i,.0065)+_ax(i+1,.0065))/2-np.array([0,.0012,0]) for i in range(3)]
def ev(P,det=True,full=False):
    P=np.asarray(P,f32).reshape(-1,3);x,y,z=P[:,0],P[:,1],P[:,2];F=[finger(P,i,det=det) for i in range(5)];d=palmbody(P)
    # flesh of the thumb and of the little finger side, tendons of the knuckles
    a=ell(P,(.0300,-.0125,.0400),(.0175,.0165,.0330),TR);d=smin(d,a,.014);d=smin(d,ell(P,(-.0275,-.0120,.0330),(.0135,.0145,.0345)),.012)
    for i in range(4): d=smin(d,F[i]['d'],.0075)
    # keep the gaps between the fingers clean: past the webs every finger has its own room
    fv=np.stack([F[i]['d'] for i in range(4)]);gp=[]
    for i in range(4):
        q=fv[i]
        for j in (i-1,i+1):
            if 0<=j<4: q=np.maximum(q,(fv[i]-fv[j])*.5+.0007)
        gp.append(q)
    fr=np.minimum.reduce(gp);g=ss(.0,.0110,z-zc(x)-.0020);d=np.minimum(d*(1-g)+fr*g,fr)
    for c in WB: d=smin(d,ell(P,c,(.0062,.0078,.0082)),.0035)
    d=smin(d,F[4]['d'],.010)
    out={}
    if det:
        bk=ss(-.001,.004,y);q=guardline(x,z);d=d-.0016*ss(.0004,-.0010,q)*bk
        dm=None
        for i in range(4): e=dome(P,i);dm=e if dm is None else smin(dm,e,.0022)
        d=smin(d,dm,.0010);pn=panel(x,z);d=d-(.0011*ss(.0003,-.0009,pn)-.0007*np.exp(-((pn-.0012)/.0007)**2))*bk
        cs=np.where((x<-.02)&(z>.002)&(z<.082),np.abs(y+.0012),9.);px=np.interp(z,TX[0],TX[1]);ct=np.where((y>-.004)&(z>.002)&(z<.079),np.abs(x-px)*.92,9.);cb=np.minimum(cs,ct);d=d-.0009*np.sqrt(np.clip(1-(cb/.0011)**2,0,1))+.0004*np.exp(-((cb-.0018)/.0006)**2)
        # the strap: a band with a loose end on the back, a label on it
        B=lambda z0,z1,k=.0009:ss(0,k,z-z0)*ss(0,k,z1-z);ang=np.arctan2(x,y);st=B(-.0405,-.0085);d=d+.0016*np.exp(-((z+.0062)/.0011)**2)-.0020*st
        lp=smax(np.abs(z+.0245)-.0148,np.where(y>0,x-.0205,9.),.003);d=d-.0014*ss(.0002,-.0007,lp)*(y>0)*ss(-.040,-.030,x)
        lb=rb(x,z,.0135,-.0245,.0036,.0082,.0010);d=d-.0008*ss(.0002,-.0005,lb)*(y>0)
        rm=np.abs(z+.0500);d=d-.0016*np.sqrt(np.clip(1-(rm/.0019)**2,0,1))
        # palm: a leather piece on the heel, one under the thumb
        dn=ss(.001,-.004,y);pp=smax(rb(x,z,-.0055,.0455,.0285,.0300,.012),-(F[4]['d']-.012),.004);d=d-.0009*ss(.0003,-.0008,pp)*dn
        out.update(guard=q,panel=pn,loop=lp,label=lb,rim=rm,palmp=pp,dome=dm,cord=cb)
    # cut at the wrist and hollow
    d=smax(d,-.0517-z,.0010);inn=palmbody(P,-.0030);d=smax(d,-smax(inn,z+.010,.012),.0010)
    if full:
        fd=np.stack([f['d'] for f in F],1);out.update(d=d,F=F,fd=fd,inner=inn);return out
    return d
from sdf import look
TR=look((.55,-.10,.80),(0,1,0))
if __name__=='__main__':
    t=time.time();h=float(sys.argv[1]) if len(sys.argv)>1 else .001
    f=lambda p:ev(p).reshape(p.shape[:-1]);v,F,N=mesh(f,(-.064,-.052,-.058),(.106,.036,.216),h);print(len(v),len(F),time.time()-t);np.savez('hi.npz',V=v,F=F,N=N)
    from rv import show
    # looked at from above: the back; the page goes along the fingers
    R=np.array([[-1,0,0],[0,0,1],[0,1,0]],f32) # x page=-x, up=z, to the viewer=+y
    a=v@R.T;n=N@R.T;import os
    show([(a*np.array([1,1,-1]),F[:,::-1],(.50,.50,.52),n*np.array([1,1,-1]))],'s0.jpg',views=(0,50,130,180,230,310),px=430,ao=20,pitch=18);print(time.time()-t)
