"""Painter of the gloves. Every glove is one picture for both hands: colour, surface (roughness, metal, glow). The relief is common."""
import numpy as np,cv2,sys,os,math,time
sys.path.insert(0,'../sk')
from pt import fbm,rid,vor,ss,hx,mix,ramp,Art,poly,pth,over
import pt
from PIL import Image
S=2048;f32=np.float32;HERE=os.path.dirname(os.path.abspath(__file__));V3=lambda *a:np.array(a,f32)
class Gl:
    """all dots of the picture; page coordinates u to the right, v down, unit .1 m, the fingers look up"""
    def __init__(w):
        z=np.load(f'{HERE}/bk.npz')
        for k in z.files: setattr(w,k,z[k])
        import gshape as G;w.k='gl';w.N=len(w.p);w.S=S;x,y,q=w.p.T;f=w.fk;w.n=w.n/np.maximum(np.linalg.norm(w.n,axis=1,keepdims=True),1e-6)
        w.th=(f==4)&(w.fd<.0034)&(w.f_s>.030-.022*(w.f_x*G.TSG>0));w.fg=(f<4)&(w.fd<.0036)&(w.f_s>.0095);w.back=np.isin(w.L,[0,1,2,3,8,10]);w.pal=np.isin(w.L,[4,5,6,7,9,11]);w.inn=w.L==12
        up=w.f_y>0;w.padm=np.where((w.fg|w.th)&up,ss(.0003,-.0003,w.f_pad),0).astype(f32);w.padi=np.zeros(w.N,np.int8)
        for i in range(5):
            for n,(a,b,h) in enumerate(G.padlist(i)): w.padi[(f==i)&(np.abs(w.f_s-(a+b)/2)<(b-a)/2+.001)]=n
        c=np.where(w.fg&(w.f_s>.011)|w.th&((w.f_s>.041)|(w.f_x*G.TSG>0)&(w.f_s>.008)),w.f_cord,9.);w.cordd=np.minimum(c,w.cord);w.cordm=ss(.00125,.00085,w.cordd)*(~w.inn);w.domem=(ss(.0009,.0002,w.dome)*(y>0)).astype(f32);dor=(y>.0)&~w.inn
        w.guardm=np.where(dor&~w.fg,ss(.0002,-.0003,w.guard),0);w.panelm=np.where(dor,ss(.0002,-.0003,w.panel),0);w.strapm=(ss(-.0408,-.0402,q)*ss(-.0084,-.0090,q)*(~w.inn)).astype(f32);w.loopm=np.where(dor,ss(.0002,-.0003,w.loop),0);w.labelm=np.where(dor,ss(.0002,-.0002,w.label),0);w.rimm=(ss(.0020,.0015,w.rim)*(~w.inn)).astype(f32);w.palmm=np.where((y<0)&(w.t_d>.002),ss(.0002,-.0003,w.palmp),0);w.cuffm=(ss(.001,-.0045,q)*(~w.inn)).astype(f32)
        # page: the left hand is a mirror
        side=np.clip((.011-y)*(1-np.abs(w.n[:,1])),0,.03)*np.sign(x);X=x+side;w.X=np.where(w.left,X,-X).astype(f32);w.u=w.X*10+.7;w.v=(.212-q)*10;w.h=2.7
        # places on the other hand get other noise
        w.q=w.p+np.where(w.left,1.,0.)[:,None]*V3(.7,.3,.5)
    def art(w,px=1300): a=Art(1.4,2.7,px,.02);return a
_W=None
def load():
    global _W
    if _W is None: _W=Gl()
    return _W
def contour(f,box,lv,n=700):
    """line f=lv in the plane of the back: points with the length along it"""
    from skimage.measure import find_contours
    x=np.linspace(box[0],box[1],n);z=np.linspace(box[2],box[3],n);A,B=np.meshgrid(x,z);c=max(find_contours(f(A.ravel(),B.ravel()).reshape(A.shape),lv),key=len);p=np.stack([np.interp(c[:,1],np.arange(n),x),np.interp(c[:,0],np.arange(n),z)],1);return p,np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
def near(line,x,z):
    from scipy.spatial import cKDTree
    p,s=line;d,i=cKDTree(p).query(np.stack([x,z],1),workers=-1);return d,s[i]
def stitch(d,s,L=.0030,g=.0010,r=.00042):
    """height of a thread along a line: distance from the line, length along it"""
    n=max(1,round(s.max()/(L+g)));P=s.max()/n if s.max()>.02 else L+g;t=(s/P)%1.;a=(t-.5)*P;h=(L*P/(L+g))/2;e=np.sqrt(np.maximum(np.abs(a)-h+r*1.6,0)**2+d*d);return np.sqrt(np.clip(1-(e/(r*1.15))**2,0,1)),e
def relief():
    """common height of leather, cloth, threads -> the relief picture; keeps masks for the painter"""
    import gshape as G
    w=load();x,y,z=w.p.T;q=w.p;H=np.zeros(w.N,f32);v=vor(q,820,3,.95);gr=np.clip((v[:,1]-v[:,0])*1.6,0,1)**.7;gr2=fbm(q,2300,5,2);wr=rid(q*V3(1,1,1),190,9,3,.5)
    soft=1-np.clip(w.domem+w.padm*.55+w.labelm*.5,0,1);H+=(gr*.000050+gr2*.000012)*(.25+.75*soft)
    # cloth between the fingers and on the band
    cl=np.where(((w.fg&(w.f_y<-.0004)&~w.pal)|(w.fg&w.back&(np.abs(w.f_y)<.0022)&(w.f_cord>.0016))),1.,0.);a=np.sin(w.f_s*2*np.pi/.0011)*np.sin(np.arctan2(w.f_x,w.f_y)*10.5e-3*2*np.pi/.0011);H=np.where(cl>0,H*.4+a*.00004,H)
    # wrinkles where it bends
    fl=np.where(w.fg|w.th,np.exp(-(w.f_flex/.006)**2),0)*(1-w.padm);H+=(wr-.5)*.00020*(fl+.35*w.palmm+.5*np.exp(-((z-.0015)/.006)**2)*(~w.inn))
    # threads
    dor=(y>0)&~w.inn&~w.fg&~w.th;T=np.zeros(w.N,f32);bx=(-.055,.055,0,.10)
    for f,lv,m,bb in ((G.panel,-.0017,dor&(w.panel<.002),bx),(G.panel,.0026,dor&(w.panel<.006)&(w.panel>-.0005)&(w.guard>.0012),bx),(G.guardline,-.0017,dor&(w.guard<.002)&(z<G.zc(x)-.006)&(w.dome>.0012),bx)):
        L=contour(f,bb,lv);i=np.flatnonzero(m);d,s=near(L,x[i],z[i]);h,e=stitch(d,s);T[i]=np.maximum(T[i],h)
    an=np.arctan2(x,y)*.0385
    for zz,m in ((-.0112,w.strapm>.5),(-.0378,w.strapm>.5),(-.0445,(z<-.042)&~w.inn),(.0035,(z>.001)&(z<.006)&~w.inn)):
        i=np.flatnonzero(m);h,e=stitch(z[i]-zz,an[i]+.2);T[i]=np.maximum(T[i],h)
    i=np.flatnonzero((w.loopm>.5)&(np.abs(x-.0188)<.003));h,e=stitch(x[i]-.0188,z[i]+.1);T[i]=np.maximum(T[i],h)
    i=np.flatnonzero((y<0)&(w.palmm>.3));L=contour(lambda a,b:G.rb(a,b,-.0055,.0455,.0285,.0300,.012),(-.05,.05,0,.1),-.0017);d,s=near(L,x[i],z[i]);h,e=stitch(d,s);T[i]=np.maximum(T[i],h)
    # threads along the cords of the fingers
    i=np.flatnonzero((w.fg|w.th)&w.back&(w.f_cord<.004)&(w.f_y>.001));c=(w.f_y[i]-.22*.0095)-.0027;h,e=stitch(c,w.f_s[i],.0024,.0009,.00034);T[i]=np.maximum(T[i],h*(w.padm[i]<.3))
    H+=T*.00026;w.T=T;w.gr=gr;w.wr=wr;np.savez(f'{HERE}/rel.npz',H=H,T=T,gr=gr.astype(f32),wr=wr.astype(f32));return H
def normals(sz=1024,q=90,k=1.):
    """the big shapes from the sculpture and the small ones from the height, one picture"""
    w=load();H=relief() if not os.path.exists(f'{HERE}/rel.npz') else np.load(f'{HERE}/rel.npz')['H'];I=np.zeros(S*S,f32);I[w.M]=H;I=I.reshape(S,S);m=np.zeros(S*S,f32);m[w.M]=1;m=m.reshape(S,S);du=np.zeros_like(I);dv=np.zeros_like(I)
    a=m[:,2:]*m[:,:-2];du[:,1:-1]=(I[:,2:]-I[:,:-2])*.5*a;a=m[2:]*m[:-2];dv[1:-1]=(I[2:]-I[:-2])*.5*a;gu=du.ravel()[w.M]*S;gv=dv.ravel()[w.M]*S # metres per unit of the picture
    Tu,Tv=w.Tu,w.Tv;lu=np.maximum((Tu*Tu).sum(1),1e-9);lv=np.maximum((Tv*Tv).sum(1),1e-9);n=w.n-Tu*(gu*k/lu)[:,None]-Tv*(gv*k/lv)[:,None];n/=np.linalg.norm(n,axis=1,keepdims=True)
    # share along the picture's own axes on the light surface
    N=w.nl;t=Tu-N*(Tu*N).sum(1)[:,None];t/=np.maximum(np.linalg.norm(t,axis=1,keepdims=True),1e-9);b=Tv-N*(Tv*N).sum(1)[:,None];b/=np.maximum(np.linalg.norm(b,axis=1,keepdims=True),1e-9)
    # not quite square axes: solve for the shares
    c=(t*b).sum(1);x=(n*t).sum(1);y=(n*b).sum(1);D=np.maximum(1-c*c,.05);X=(x-c*y)/D;Y=(y-c*x)/D;X=np.clip(X,-.96,.96);Y=np.clip(Y,-.96,.96);A=np.stack([X*.5+.5,Y*.5+.5,np.ones(w.N)],1).astype(f32);save_one(w,A,f'{HERE}/o/gl_n.jpg',sz,q,(.5,.5,1.),0);return A
def pyr(w,X,out,fill=None):
    """fill the gaps between the pieces and shrink"""
    c=X.shape[1];A=np.zeros((S*S,c),f32);A[w.M]=X;m=np.zeros(S*S,f32);m[w.M]=1;A=A.reshape(S,S,c);m=m.reshape(S,S);f=S//out;x=A.reshape(out,f,out,f,c).sum((1,3));q=m.reshape(out,f,out,f).sum((1,3));lv=[(x,q)]
    while lv[-1][0].shape[0]>4: x,q=lv[-1];n=x.shape[0]//2;lv.append((x.reshape(n,2,n,2,c).sum((1,3)),q.reshape(n,2,n,2).sum((1,3))))
    x,q=lv[-1];r=x/np.maximum(q,1e-6)[...,None]
    for x,q in lv[-2::-1]: r=cv2.resize(r,(x.shape[1],x.shape[0]),interpolation=cv2.INTER_LINEAR);k=q>0;r=np.where(k[...,None],x/np.maximum(q,1e-6)[...,None],r)
    return r
def save_one(w,X,path,sz,q,fill,sub=1): Image.fromarray((np.clip(pyr(w,X,sz),0,1)*255+.5).astype(np.uint8)).save(path,quality=q,subsampling=sub,optimize=True)
if __name__=='__main__':
    t=time.time();os.makedirs(f'{HERE}/o',exist_ok=True);load();print('load',time.time()-t);relief();print('relief',time.time()-t);normals();print('normals',time.time()-t,os.path.getsize(f'{HERE}/o/gl_n.jpg')//1024,'KB')
