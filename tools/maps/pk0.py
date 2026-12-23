"""small props with colours in the corners, in the format of the page (PRD)"""
import numpy as np,math,base64,json
class P:
    def __init__(s): s.V=[];s.N=[];s.C=[];s.F=[];s.n=0
    def quad(s,a,b,c,d,col,n=None):
        a,b,c,d=[np.asarray(t,float) for t in (a,b,c,d)]
        if n is None: n=np.cross(b-a,c-a);n=n/(np.linalg.norm(n)+1e-12)
        cs=col if isinstance(col,list) else [col]*4
        for p,q in zip((a,b,c,d),cs): s.V.append(p);s.N.append(n);s.C.append(q)
        o=s.n;s.F+=[(o,o+1,o+2),(o,o+2,o+3)];s.n+=4
    def tri(s,a,b,c,col,n=None):
        a,b,c=[np.asarray(t,float) for t in (a,b,c)]
        if n is None: n=np.cross(b-a,c-a);n=n/(np.linalg.norm(n)+1e-12)
        for p in (a,b,c): s.V.append(p);s.N.append(n);s.C.append(col)
        o=s.n;s.F.append((o,o+1,o+2));s.n+=3
    def box(s,x0,x1,y0,y1,z0,z1,col,c=0.,skip=''):
        """box with chamfer c; skip = letters of the faces left out (l r b t k f)"""
        X,Y,Z=(x0,x1),(y0,y1),(z0,z1);g=lambda y:tuple(np.asarray(col)*(1 if y>(y0+y1)/2 else .90))
        def f(n,p): s.quad(*p,[g(q[1]) for q in p],n)
        i=c
        if 'f' not in skip: f((0,0,1),[(x0+i,y0+i,z1),(x1-i,y0+i,z1),(x1-i,y1-i,z1),(x0+i,y1-i,z1)])
        if 'k' not in skip: f((0,0,-1),[(x1-i,y0+i,z0),(x0+i,y0+i,z0),(x0+i,y1-i,z0),(x1-i,y1-i,z0)])
        if 'r' not in skip: f((1,0,0),[(x1,y0+i,z1-i),(x1,y0+i,z0+i),(x1,y1-i,z0+i),(x1,y1-i,z1-i)])
        if 'l' not in skip: f((-1,0,0),[(x0,y0+i,z0+i),(x0,y0+i,z1-i),(x0,y1-i,z1-i),(x0,y1-i,z0+i)])
        if 't' not in skip: f((0,1,0),[(x0+i,y1,z1-i),(x1-i,y1,z1-i),(x1-i,y1,z0+i),(x0+i,y1,z0+i)])
        if 'b' not in skip: f((0,-1,0),[(x0+i,y0,z0+i),(x1-i,y0,z0+i),(x1-i,y0,z1-i),(x0+i,y0,z1-i)])
        if c>0:
            hi=tuple(np.minimum(1,np.asarray(col)*1.12));r=.7071
            for sx,x in ((-1,x0),(1,x1)):
                for sz,z in ((-1,z0),(1,z1)):
                    a=(x-sx*i,0,z);b=(x,0,z-sz*i);p=[(a[0],y0+i,a[2]),(b[0],y0+i,b[2]),(b[0],y1-i,b[2]),(a[0],y1-i,a[2])]
                    if sx*sz<0: p=[p[1],p[0],p[3],p[2]]
                    s.quad(*p,hi,(sx*r,0,sz*r))
                for sy,y in ((-1,y0),(1,y1)):
                    p=[(x-sx*i,y,z0+i),(x-sx*i,y,z1-i),(x,y-sy*i,z1-i),(x,y-sy*i,z0+i)]
                    if sx*sy>0: p=p[::-1] if False else p
                    n=np.array([sx*r,sy*r,0]);q=np.cross(np.subtract(p[1],p[0]),np.subtract(p[2],p[0]));p=p if q@n>0 else p[::-1];s.quad(*p,hi,n)
            for sz,z in ((-1,z0),(1,z1)):
                for sy,y in ((-1,y0),(1,y1)):
                    p=[(x0+i,y,z-sz*i),(x1-i,y,z-sz*i),(x1-i,y-sy*i,z),(x0+i,y-sy*i,z)];n=np.array([0,sy*r,sz*r]);q=np.cross(np.subtract(p[1],p[0]),np.subtract(p[2],p[0]));p=p if q@n>0 else p[::-1];s.quad(*p,hi,n)
            for sx,x in ((-1,x0),(1,x1)):
                for sy,y in ((-1,y0),(1,y1)):
                    for sz,z in ((-1,z0),(1,z1)):
                        p=[(x-sx*i,y-sy*i,z),(x,y-sy*i,z-sz*i),(x-sx*i,y,z-sz*i)];n=np.array([sx,sy,sz])*.57735;q=np.cross(np.subtract(p[1],p[0]),np.subtract(p[2],p[0]));p=p if q@n>0 else p[::-1];s.tri(*p,hi,n)
    def ring(s,cx,cy,z,r0,r1,col,n=24,col1=None):
        """flat ring looking to +z"""
        for k in range(n):
            a,b=2*math.pi*k/n,2*math.pi*(k+1)/n;c=lambda r,t:(cx+r*math.cos(t),cy+r*math.sin(t),z)
            if r0<=0: s.tri((cx,cy,z),c(r1,a),c(r1,b),col,(0,0,1))
            else: s.quad(c(r0,a),c(r1,a),c(r1,b),c(r0,b),[col,col1 or col,col1 or col,col],(0,0,1))
    def tube(s,a,b,r,col,n=8,cap=False):
        a,b=np.asarray(a,float),np.asarray(b,float);d=b-a;d/=np.linalg.norm(d);u=np.cross(d,(0,1,0) if abs(d[1])<.9 else (1,0,0));u/=np.linalg.norm(u);v=np.cross(d,u)
        for k in range(n):
            t0,t1=2*math.pi*k/n,2*math.pi*(k+1)/n;n0,n1=u*math.cos(t0)+v*math.sin(t0),u*math.cos(t1)+v*math.sin(t1);o=s.n
            for p,q in ((a+n0*r,n0),(a+n1*r,n1),(b+n1*r,n1),(b+n0*r,n0)): s.V.append(p);s.N.append(q);s.C.append(tuple(np.asarray(col)*(.86+.14*q[1])))
            q=np.cross(s.V[o+1]-s.V[o],s.V[o+2]-s.V[o]);s.F+=[(o,o+1,o+2),(o,o+2,o+3)] if q@n0>0 else [(o,o+2,o+1),(o,o+3,o+2)];s.n+=4
            if cap:
                for c,sg in ((a,-1),(b,1)):
                    p=[c,c+n0*r,c+n1*r];q=np.cross(p[1]-p[0],p[2]-p[0]);p=p if q@d*sg>0 else [p[0],p[2],p[1]];s.tri(*p,col,d*sg)
    def arr(s): return np.array(s.V),np.array(s.N),np.clip(np.array(s.C),0,1),np.array(s.F)
def prd(p):
    V,N,C,F=p.arr();
    # weld equal corners
    k=np.round(np.concatenate([V*2000,N*100,C*200],1)).astype(np.int64);_,i,j=np.unique(k,axis=0,return_index=True,return_inverse=True);j=j.ravel();V,N,C=V[i],N[i],C[i];F=j[F];S=float(np.abs(V).max());n=len(V)
    b=np.round(V/S*32767).astype(np.int16).tobytes()+np.round(N*127).astype(np.int8).tobytes()+np.round(C*255).astype(np.uint8).tobytes()
    if n%2: b+=b'\0'
    b+=F.astype(np.uint16).tobytes();return dict(n=n,t=len(F)*3,s=S,I=0,b=base64.b64encode(b).decode())
def ac():
    m=P();w=(.80,.80,.775);d=(.60,.605,.59);x0,x1,y0,y1,z0,z1=-.45,.45,-.30,.30,-.34,0.
    m.box(x0,x1,y0,y1,z0,z1,w,.018)
    # fan behind the grille
    cx,cy,R=-.115,0.,.245;z=z1+.0006;m.ring(cx,cy,z+.0002,0,R*.985,(.045,.046,.05),28)
    for k in range(5):
        a=k*2*math.pi/5
        for q in range(3):
            t0,t1=a+q*.2,a+(q+1)*.2;c=lambda r,t,zz:(cx+r*math.cos(t),cy+r*math.sin(t),z+zz);v=.10+.07*q;m.quad(c(.055,t0,.0008),c(R*.93,t0+.12,.0008),c(R*.93,t1+.12,.0008),c(.055,t1,.0008),(v,v,v+.01),(0,0,1))
    for r in (.075,.115,.155,.195,.232): m.ring(cx,cy,z+.012,r-.0042,r+.0042,(.62,.62,.60),28)
    for k in range(4):
        a=k*math.pi/4+.39;u=np.array([math.cos(a),math.sin(a),0]);t=np.array([-u[1],u[0],0])*.005;c=np.array([cx,cy,z+.0135]);m.quad(c-u*R-t,c+u*R-t,c+u*R+t,c-u*R+t,(.66,.66,.64),(0,0,1))
    m.ring(cx,cy,z+.015,0,.045,(.70,.70,.68),16);m.ring(cx,cy,z+.004,R*.97,R*1.06,(.52,.52,.50),28,(.80,.80,.775))
    # louvers of the service side
    for i in range(9): y=-.2+i*.034;m.quad((.19,y,z+.0002),(.40,y,z+.0002),(.40,y+.016,z+.0002),(.19,y+.016,z+.0002),[(.16,.16,.17)]*2+[(.34,.34,.34)]*2,(0,0,1))
    m.quad((.20,.15,z+.0004),(.33,.15,z+.0004),(.33,.215,z+.0004),(.20,.215,z+.0004),(.16,.33,.52),(0,0,1));m.quad((.21,.170,z+.0008),(.32,.170,z+.0008),(.32,.195,z+.0008),(.21,.195,z+.0008),(.88,.9,.92),(0,0,1))
    # seam, screws
    m.quad((.155,y0+.02,z+.0002),(.160,y0+.02,z+.0002),(.160,y1-.02,z+.0002),(.155,y1-.02,z+.0002),(.42,.42,.41),(0,0,1))
    # side vents
    for i in range(7): y=-.18+i*.05;m.quad((x0-.0006,y,z0+.05),(x0-.0006,y,z1-.06),(x0-.0006,y+.022,z1-.06),(x0-.0006,y+.022,z0+.05),[(.2,.2,.2)]*2+[(.4,.4,.4)]*2,(-1,0,0))
    # brackets to the wall, pipe
    b=(.30,.31,.33)
    for x in (-.34,.34): m.box(x-.02,x+.02,y0-.035,y0,-.40,z1-.04,b);m.box(x-.02,x+.02,y0-.30,y0-.03,-.40,-.375,b);m.tube((x,y0-.27,-.385),(x,y0-.03,-.09),.011,b,6)
    m.tube((.38,-.16,-.30),(.52,-.16,-.30),.02,(.12,.12,.13),8);m.tube((.52,-.16,-.30),(.52,-.62,-.375),.02,(.12,.12,.13),8);m.tube((.52,-.16,-.30),(.52,-.16,-.40),.02,(.12,.12,.13),8)
    return m
if __name__=='__main__':
    p=ac();d=prd(p);print(d['n'],d['t']//3,len(d['b'])//1024,'KB');json.dump({'ac':d},open('ac.json','w'))
