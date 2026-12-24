"""carved doors of the palace that open: leaves (x from the hinge, y up, +z = street side) and their frames"""
from dorm import *
from dorm import _S,_ring,_cap
BRS=hx('caa04a')*.82;TRQ=hx('2f8a8e');RVI=hx('b8664a');CRB=hx('efe0c2');MRW=hx('efe9dd')
RIS={1.5:.52,1.7:.60,1.3:.40} # how high the round top is, by the width of the hole
def ris(w): return RIS.get(round(w,2),round(w*.34,2))
def _strap(g,y,L,c,t=LT):
    """brass band with a round end on both faces"""
    F=_S(g,t);F.box(-.022,L,y-.024,y+.024,0,.006,'metal',c)
    for s in (1,-1):
        m=mv(L,y,s*t,ry=0 if s>0 else math.pi);g.join(_cap(.042,.010,c),m)
        for i in range(3): g.join(_cap(.012,.012,c*1.25),mv(.05+i*(L-.09)/2,y,s*(t+.006),ry=0 if s>0 else math.pi))
def _stud(g,x,y,r,d,c,t=LT):
    for s in (1,-1): g.join(_cap(r,d,c),mv(x,y,s*t,ry=0 if s>0 else math.pi))
def lfR(w,h,c='6a4a30',wt=W,kind=0,ast=0,seed=0):
    """carved leaf: 0 three panels with a star, 1 small fields in two rows, 2 boards with rows of brass studs"""
    g=G();c=np.asarray(hx(c),float);r=rnd(seed+int(w*100)+kind);a,b=-.026,w-.026;F=_S(g);m=(a+b)/2;s=.072
    if kind==2:
        n=max(3,round((b-a)/.165));q=(b-a)/n
        for i in range(n): e=.0012*(r.random()*2);g.plank(a+i*q,a+(i+1)*q,.012,h,-LT+e,LT-e,r,c*(.86+.22*r.random()),'wood',0,skip=('' if i==0 else 'l')+('' if i==n-1 else 'r'))
        for y in (h*.12,h*.88): _strap(g,y,w*.80,BRS)
        k=max(3,round((b-a)/.155))
        for y in (h*.27,h*.40,h*.62,h*.75):
            for i in range(k): _stud(g,a+.07+(b-a-.14)*i/(k-1),y,.021,.018,BRS*1.05)
        F.box(a+.05,b-.05,h*.335-.016,h*.335+.016,0,.008,'wood',c*.72);F.box(a+.05,b-.05,h*.685-.016,h*.685+.016,0,.008,'wood',c*.72)
    else:
        n=max(2,round((b-a)/.2));q=(b-a)/n
        for i in range(n): g.plank(a+i*q,a+(i+1)*q,.012,h,-LT+.011,LT-.011,r,c*(.74+.10*r.random()),'wood',0,skip=('' if i==0 else 'l')+('' if i==n-1 else 'r'))
        Y=[.012,h*.30,h*.70,h] if kind==0 else [.012,h*.215,h*.41,h*.605,h*.80,h];hs=.055
        for x0,x1 in ((a,a+s),(b-s,b)): g.plank(x0,x1,.012,h,-LT,LT,r,c*(.98+.08*r.random()),'wood',0)
        for i,y in enumerate(Y): y0,y1=(y,y+hs*1.6) if i==0 else (y-hs*1.3,y) if i==len(Y)-1 else (y-hs/2-.008,y+hs/2+.008);g.plank(a+s,b-s,y0,y1,-LT,LT,r,c*(.98+.08*r.random()),'wood',0,skip='lr')
        for i in range(len(Y)-1):
            y0=Y[i]+(hs*1.6 if i==0 else hs/2+.008)+.016;y1=Y[i+1]-(hs*1.3 if i==len(Y)-2 else hs/2+.008)-.016
            if kind==0 and i==1: # star of strips in the tall field
                x0,x1=a+s+.016,b-s-.016;ym=(y0+y1)/2;R=min(x1-x0,y1-y0)/2-.01;F.box(x0,x1,y0,y1,-.011,-.005,'carv',c*1.75)
                for A in (0,1):
                    P=[(m+R*math.sin(t+A*math.pi/4),ym+R*math.cos(t+A*math.pi/4)) for t in np.arange(4)*math.pi/2+math.pi/4*0]
                    for j in range(4):
                        p,q_=np.array(P[j]),np.array(P[(j+1)%4]);d=(q_-p)/np.linalg.norm(q_-p);nn=np.array([-d[1],d[0]])*.014
                        for z in (1,-1): K=[(p-nn),(q_-nn),(q_+nn),(p+nn)];zz=z*(LT+.004);V=[(k[0],k[1],zz) for k in K];nz=np.cross(np.array(V[1])-V[0],np.array(V[2])-V[0])[2];g.quad(*(V if nz*z>0 else V[::-1]),'wood',c*1.35,n=(0,0,float(z)))
                _stud(g,m,ym,.030,.022,BRS*1.05,LT+.002)
            elif kind==1:
                xm=m
                for x0,x1 in ((a+s+.014,xm-.022),(xm+.022,b-s-.014)):
                    if x1-x0<.06: x0,x1=a+s+.014,b-s-.014
                    F.box(x0,x1,y0,y1,-.011,.001,'carv' if i%2 else 'wood',c*1.75 if i%2 else c*1.12,.006)
                    if x1-x0>.3: break
                _stud(g,a+s/2,(y0+y1)/2,.017,.014,BRS);_stud(g,b-s/2,(y0+y1)/2,.017,.014,BRS)
            else: F.box(a+s+.016,b-s-.016,y0,y1,-.011,.001,'carv',c*1.75,.006)
    for y in (.14,.84): g.lathe([(0,h*y-.06),(.0135,h*y-.058),(.0135,h*y+.058),(0,h*y+.06)],'metal',BRS*.8,7,c=(-.016,LT+.006))
    _ring(g,b-.10 if kind==2 else b-s/2,h*.47,-1,c=BRS)
    if ast: g.plank(b-.024,b+.026,.014,h-.004,LT,LT+.012,r,c*1.12,'wood',0,skip='k');g.plank(b-.024,b+.026,.014,h-.004,-LT-.012,-LT,r,c*1.12,'wood',0,skip='f')
    return g
def frR(w,h,d,c='6a4a30',wt=W,ri=None,seed=0,eav=0):
    """hole of a carved door: niche with a round top, carved field over the leaves, ring of two colours, strips of tiles"""
    g=G();c=np.asarray(hx(c),float);wt=np.asarray(wt);ri=ris(w) if ri is None else ri;hd=h-ri;N_=12;P_=.10;reveal(g,w,h,d,wt,'plaster',top=False)
    for x0,x1,s in ((-w/2,-w/2+.05,'lb'),(w/2-.05,w/2,'rb')): g.box(x0,x1,0,hd,-d,-d+.09,'wood',c*.9,skip=s)
    g.box(-w/2+.05,w/2-.05,hd-.06,hd+.05,-d,-d+.11,'wood',c*.95,skip='lr')
    x,y=arcpts(w,hd,ri,N_,P_);z=-d+.03
    for i in range(N_): g.quad((x[i],hd,z),(x[i+1],hd,z),(x[i+1],y[i+1],z),(x[i],y[i],z),'carv',c*1.7,n=(0,0,1),uv=[(x[i],hd),(x[i+1],hd),(x[i+1],y[i+1]),(x[i],y[i])])
    g.tube([(-math.cos(t)*w*.30,hd+.03+math.sin(t)*ri*.60,z+.012) for t in np.linspace(0,np.pi,9)],.017,'wood',c*1.25,4)
    for t in np.linspace(0,np.pi,7)[1:-1]: g.tube([(-math.cos(t)*w*.30,hd+.03+math.sin(t)*ri*.60,z+.012),(-math.cos(t)*w*.47,hd+math.sin(t)*ri*.93,z+.012)],.014,'wood',c*1.25,4)
    g.join(_cap(.05,.03,BRS),mv(0,hd+.13,z+.004))
    spandrel(g,w,hd,ri,h,0,'plaster',wt,N_,P_);intrados(g,w,hd,ri,-d,0,'plaster',wt*.97,N_,P_)
    # ring of two colours, jambs with tiles, straight frame round all
    X,Y=arcpts(w+.40,hd,ri+.20,N_+1,P_);x,y=arcpts(w,hd,ri,N_+1,P_);e=.026
    for i in range(N_+1):
        t=(CRB,RVI)[i%2];A,B,C,D=(x[i],y[i]),(x[i+1],y[i+1]),(X[i+1],Y[i+1]),(X[i],Y[i]);g.quad((*A,e),(*B,e),(*C,e),(*D,e),'plaster',t,n=(0,0,1));k=((A[0]+B[0])/2,(A[1]+B[1])/2-hd);l=math.hypot(*k)+1e-9;g.quad((*D,e),(*C,e),(*C,-.01),(*D,-.01),'plaster',t*.92,n=(k[0]/l,k[1]/l,0))
    for s in (-1,1):
        x0,x1=sorted((s*w/2,s*(w/2+.20)));g.box(x0,x1,0,hd,-.01,e,'zel',W,skip='kb');g.box(*sorted((s*(w/2+.20),s*(w/2+.255))),0,h+.30,-.01,.045,'plain',MRW,skip='kb');g.box(*sorted((s*w/2,s*(w/2-.0)-s*.0+s*.012)),0,hd,-.01,.034,'plain',MRW,skip='kb')
    g.box(-w/2-.255,w/2+.255,h+.25,h+.31,-.01,.05,'plain',MRW,skip='k')
    a,b=-w/2-.2,w/2+.2;n=len(X)
    for i in range(n-1): # tiles in the corners between the ring and the frame
        g.quad((X[i],Y[i],.012),(X[i+1],Y[i+1],.012),(X[i+1],h+.25,.012),(X[i],h+.25,.012),'zel',W,n=(0,0,1),uv=[(X[i],Y[i]),(X[i+1],Y[i+1]),(X[i+1],h+.25),(X[i],h+.25)])
    g.box(-w/2-.14,w/2+.14,-.02,.05,-.06,.26,'ashlar',MRW,.012,skip='kb');return g
def faceR(w,h,ri,P_=.10,tile=1):
    """what lies on the wall round a passage with a round top: ring of two colours, tiles, straight frame"""
    g=G();hd=h-ri;N_=max(12,int(w*8));X,Y=arcpts(w+.40,hd,ri+.20,N_+1,P_);x,y=arcpts(w,hd,ri,N_+1,P_);e=.026
    for i in range(N_+1):
        t=(CRB,RVI)[i%2];A,B,C,D=(x[i],y[i]),(x[i+1],y[i+1]),(X[i+1],Y[i+1]),(X[i],Y[i]);g.quad((*A,e),(*B,e),(*C,e),(*D,e),'plaster',t,n=(0,0,1));k=((A[0]+B[0])/2,(A[1]+B[1])/2-hd);l=math.hypot(*k)+1e-9;g.quad((*D,e),(*C,e),(*C,-.01),(*D,-.01),'plaster',t*.92,n=(k[0]/l,k[1]/l,0));g.quad((*B,e),(*A,e),(*A,-.01),(*B,-.01),'plaster',t*.92,n=(-k[0]/l,-k[1]/l,0))
    for s in (-1,1):
        x0,x1=sorted((s*w/2,s*(w/2+.20)));g.box(x0,x1,.05,hd,-.01,e,'zel' if tile else 'ashlar',W if tile else CRB,skip='kb')
        if tile: g.box(*sorted((s*(w/2+.20),s*(w/2+.255))),.05,h+.30,-.01,.045,'plain',MRW,skip='kb')
        g.box(*sorted((s*w/2,s*(w/2+.27))),0,.07,-.01,.06,'ashlar',MRW,.012,skip='kb')
    if tile:
        g.box(-w/2-.255,w/2+.255,h+.25,h+.31,-.01,.05,'plain',MRW,skip='k')
        for i in range(len(X)-1): g.quad((X[i],Y[i],.012),(X[i+1],Y[i+1],.012),(X[i+1],h+.25,.012),(X[i],h+.25,.012),'zel',W,n=(0,0,1),uv=[(X[i],Y[i]),(X[i+1],Y[i+1]),(X[i+1],h+.25),(X[i],h+.25)])
    return g
def doorRc(w,h,d,c='6a4a30',wt=W,kind=0):
    """the same door, closed for good: far from the ways"""
    g=frR(w,h,d,c,wt);o=G();g.fin();o.join(g);hd=h-ris(w);l=(w-.1)/2;zc=-d+.045
    for s in (1,-1): m=lfR(l-.004,hd-.072,c,W,kind,int(s<0),0);m.fin();A=mv(-s*(w/2-.05-.026),.006,zc);A=A@np.diag([s,1.,1.,1.]) if A.shape[0]==4 else np.array(A)@np.diag([s,1.,1.,1.]);o.join(m,A)
    o.quad((-w/2,0,-d),(w/2,0,-d),(w/2,h-.02,-d),(-w/2,h-.02,-d),'plain',np.array([.05,.05,.05]),n=(0,0,1.));return o
