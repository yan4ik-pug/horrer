"""«Яструб»: a self-loading marksman rifle of our own design. Metres, x forward, y up, z to the right hand side, the bore is y=0."""
import numpy as np,math
from msh import *
class H(M):
    def __init__(s): super().__init__();s.C={}
    def part(s,c='P'): s.g+=1;s.C[s.g]=c;return s
def seg(m,sec,x0,x1,c0=True,c1=True,ins=0.,ins1=None):
    """body with a constant section (y,z) between x0 and x1; ins = chamfer of the ends"""
    S=np.array(sec,float);c=S.mean(0);ins1=ins if ins1 is None else ins1
    def r(x,k): q=S-c;d=np.abs(q).max(0);q=q*(1-k/d);return np.column_stack([np.full(len(S),x),q+c])
    R=[]
    if ins>0: R+=[r(x0,ins),r(x0+ins,0)]
    else: R+=[r(x0,0)]
    if ins1>0: R+=[r(x1-ins1,0),r(x1,ins1)]
    else: R+=[r(x1,0)]
    return loft(m,R,c0,c1)
def lathe(m,p,cy=0.,cz=0.,n=32,ax='x',kn=0.,o=(0,0,0)):
    """turned body: p = [(along,radius)…]; kn = depth of the knurl (every second line)"""
    t=np.arange(n)/n*2*np.pi;R=[]
    for q in p:
        a,r=q[0],q[1];k=np.where(np.arange(n)%2,1-(q[2] if len(q)>2 else 0.),1.);u,v=r*k*np.cos(t),r*k*np.sin(t);A=np.full(n,a)
        R.append(np.stack({'x':[A,cy+u,cz+v],'y':[cy+u,A,cz+v],'z':[cy+u,cz+v,A]}[ax],1))
    return loft(m,R,p[0][1]>1e-6,p[-1][1]>1e-6)
def lx(m,p,cy=0.,cz=0.,n=32): return lathe(m,p,cy,cz,n,'x')
def ly(m,x,z,p,n=24): return lathe(m,p,x,z,n,'y')
def lz(m,x,y,p,n=24): return lathe(m,p,x,y,n,'z')
def tri(p):
    import trimesh
    v,f=trimesh.creation.triangulate_polygon(p,engine='earcut');return np.asarray(v),np.asarray(f)
def pipe(m,x0,x1,cy,ry,rz,ch,th,holes,cz=0.):
    """eight-sided tube with rounded corners; holes[i] = polygons (x, 0..1 across the face) in face i (0 = top, 2 = right, 4 = bottom, 6 = left)"""
    from shapely.geometry import Polygon
    a=np.arange(8)*math.pi/4;t=math.tan(math.pi/8);N=np.stack([np.cos(a),np.sin(a)],1);T=np.stack([-np.sin(a),np.cos(a)],1);A=[];B=[]
    for i in range(8):
        n,q=N[i],T[i];h=t*(1-ch);A.append(n-q*h);B.append(n+q*h)
    sc=np.array([ry,rz]);A=np.array(A)*sc;B=np.array(B)*sc;k=np.array([(ry-th)/ry,(rz-th)/rz]);D=lambda p,x:np.column_stack([x,p[:,0]+cy,p[:,1]+cz])
    for i in range(8):
        P=Polygon([(x0,0),(x1,0),(x1,1),(x0,1)],[h for h in holes.get(i,[])]);v,f=tri(P);p=A[i][None]*(1-v[:,1:2])+B[i][None]*v[:,1:2];o=D(p,v[:,0]);w=D(p*k,v[:,0]);e=o[f];nn=np.cross(e[:,1]-e[:,0],e[:,2]-e[:,0]);n3=np.array([0,N[i][0],N[i][1]]);f=np.where(((nn@n3)>0)[:,None],f,f[:,::-1]);m.add(o,f);m.add(w,f[:,::-1])
        for r in P.interiors:
            c=np.array(r.coords)[:-1];n=len(c)
            if Polygon(c).exterior.is_ccw: c=c[::-1]
            p=A[i][None]*(1-c[:,1:2])+B[i][None]*c[:,1:2];V=np.vstack([D(p,c[:,0]),D(p*k,c[:,0])]);F=[]
            for j in range(n): a_,b=j,(j+1)%n;F+=[(a_,b,b+n),(a_,b+n,a_+n)]
            F=np.array(F);e=V[F];g=np.cross(e[:,1]-e[:,0],e[:,2]-e[:,0]);cc=D((A[i][None]*(1-c[:,1:2].mean(0,keepdims=True))+B[i][None]*c[:,1:2].mean(0,keepdims=True)),c[:,0].mean(0,keepdims=True))[0]
            s=((cc-e.mean(1))*g).sum()
            m.add(V,F if s>0 else F[:,::-1])
        j=(i+1)%8;q=np.array([B[i],A[j]])
        for s,kk in ((1,1.),(-1,k)):
            V=np.vstack([D(q*kk,np.full(2,x0)),D(q*kk,np.full(2,x1))]);F=np.array([(0,2,3),(0,3,1)]);e=V[F];g=np.cross(e[:,1]-e[:,0],e[:,2]-e[:,0]);c=np.array([0,*(N[i]+N[j])]);F=F if ((g@c).sum()*s>0) else F[:,::-1];m.add(V,F)
        for x,s in ((x0,-1),(x1,1)):
            for a_,b in ((A[i],B[i]),(B[i],A[j])):
                V=D(np.array([a_,b,b*k,a_*k]),np.full(4,x));F=np.array([(0,1,2),(0,2,3)]);e=V[F];g=np.cross(e[:,1]-e[:,0],e[:,2]-e[:,0]);F=F if g[:,0].sum()*s>0 else F[:,::-1];m.add(V,F)
    return m
def ringh(cx,cy,cz,rx,rz,tilt,n=24,e=2.6):
    """section of the grip, almost level, leaned by tilt"""
    t=np.arange(n)/n*2*np.pi;c,q=np.cos(t),np.sin(t);u=rx*np.sign(c)*np.abs(c)**(2/e);w=rz*np.sign(q)*np.abs(q)**(2/e);return np.stack([cx+u*math.cos(tilt),cy+u*math.sin(tilt),cz+w],1)
def slot(x,y0,y1,w,lean,r=.18):
    """leaned vent with cut corners"""
    h=y1-y0;s=lean*h;c=r;return [(x+c*w,y0),(x+w,y0),(x+w+s*(1-c),y1-c*h),(x+w+s-c*w*.4,y1),(x+s,y1),(x+s*c,y0+c*h)]
def screw(m,x,y,z,s,r=.0032,h=.0011,c='M'):
    """head of a screw with a hollow on the side s"""
    m.part(c);lz(m,x,y,[(z,r),(z+s*h*.6,r),(z+s*h,r*.82),(z+s*h,r*.5),(z+s*h*.2,r*.46)],12)
def hawk():
    m=H();YS=.081
    # ---- upper receiver with a real ejection port on the right
    L=[(.0300,-.0112),(.0225,-.0190),(.0120,-.0212),(-.0205,-.0212)];U=[(-.0205,.0212),(.0120,.0212),(.0225,.0190),(.0300,.0112)];Pp=[(-.0205,.0212),(-.0095,.0212),(-.0095,.0085),(.0135,.0085),(.0135,.02095),(.0225,.0190),(.0300,.0112)]
    full=L+U;port=L+Pp;m.part('P')
    S=np.array(L+[(-.0205,.0212),(-.0095,.0212),(.0120,.0212),(.0135,.02095),(.0225,.0190),(.0300,.0112)]);n_=len(S);R0=[np.column_stack([np.full(n_,x),S*[1,k]]) for x,k in ((.2800,.86),(.2840,1.))]
    Pp=[(-.0205,.0212),(-.0095,.0212),(-.0095,.0085),(.0135,.0085),(.0135,.02095),(.0225,.0190),(.0300,.0112)];port=L+Pp
    loft(m,R0+[np.column_stack([np.full(n_,.3700),S])],True,False);seg(m,port,.3700,.4320,False,False);loft(m,[np.column_stack([np.full(n_,x),S*[1,k]]) for x,k in ((.4320,1.),(.5200,1.),(.5250,.88))],False,True)
    rc=np.array([(-.0095,.0212),(-.0095,.0085),(.0135,.0085),(.0135,.02095),(.0120,.0212)])
    for x,f in ((.3700,1),(.4320,-1)): m.add(np.column_stack([np.full(5,x),rc]),[(0,i,i+1)[::f] for i in (1,2,3)])
    m.part('B');loft(m,[ring(x,.0018,.0052,ry,rz,20,2.6) for x,ry,rz in ((.3665,.0098,.0098),(.3850,.0098,.0098),(.3856,.0090,.0090),(.3876,.0090,.0090),(.3882,.0098,.0098),(.4330,.0098,.0098))])
    m.part('P');plate(m,[(.3520,-.0085),(.3520,.0110),(.3690,.0150),(.3690,-.0125)],.0205,.0262,.0022)
    # ---- lower receiver
    m.part('Q');plate(m,[(.2815,-.0205),(.2815,-.0350),(.2960,-.0500),(.3230,-.0500),(.3310,-.0455),(.3800,-.0455),(.3860,-.0520),(.3890,-.0820),(.4780,-.0765),(.4870,-.0540),(.5130,-.0390),(.5250,-.0205)],-.0190,.0190,.0034)
    m.part('Q');plate(m,[(.3865,-.0690),(.3872,-.0890),(.4835,-.0830),(.4850,-.0635)],-.0222,.0222,.0032)
    m.part('Q');plate(m,[(.4930,-.0205),(.4930,-.0330),(.5080,-.0330),(.5180,-.0270),(.5180,-.0205)],-.0212,.0212,.0020)
    # trigger guard and trigger
    m.part('K');g=[(.3230,-.0480),(.3290,-.0640),(.3370,-.0735),(.3450,-.0765),(.3830,-.0765),(.3885,-.0720),(.3885,-.0480),(.3835,-.0480),(.3835,-.0690),(.3805,-.0718),(.3470,-.0718),(.3405,-.0695),(.3335,-.0615),(.3285,-.0480)];plate(m,g,-.0072,.0072,.0014)
    m.part('M');o=curve([(.3500,-.0440),(.3480,-.0540),(.3510,-.0615),(.3570,-.0670)],9);i=curve([(.3610,-.0675),(.3565,-.0610),(.3558,-.0540),(.3600,-.0440)],9);plate(m,np.vstack([o,i]),-.0042,.0042,.0012)
    # ---- magazine: slightly bent, ribs, floor plate
    arc=lambda t,d:(.4335+d*math.cos(t*.14)+.0095*t*t,-.0250-.1360*t-d*math.sin(t*.14)*1.)
    q=np.linspace(0,1,9);back=[arc(t,-.0380) for t in q];front=[arc(t,.0375) for t in q[::-1]];m.part('A');plate(m,back+front,-.0118,.0118,.0026)
    for s in (1,-1):
        for t0 in (.56,.70,.84):
            m.part('A');a=[arc(t0+.02,-.0300),arc(t0-.055,.0180),arc(t0-.055,.0290),arc(t0-.012,.0290),arc(t0-.012,.0190),arc(t0+.063,-.0300)];z=(.0112,.0133);plate(m,a,min(s*z[0],s*z[1]),max(s*z[0],s*z[1]),.0008)
    m.part('K');plate(m,[arc(.975,-.0400),arc(1.055,-.0405),arc(1.075,-.0360),arc(1.075,.0400),arc(1.02,.0440),arc(.975,.0405)],-.0146,.0146,.0026)
    # ---- grip
    m.part('K');a=-.30;R=[]
    for x,y,rx,rz in ((.3040,-.0440,.0170,.0125),(.3030,-.0500,.0205,.0150),(.3000,-.0600,.0212,.0158),(.2965,-.0720,.0205,.0160),(.2930,-.0840,.0212,.0166),(.2890,-.0980,.0222,.0170),(.2850,-.1120,.0226,.0172),(.2812,-.1250,.0230,.0174),(.2785,-.1340,.0232,.0172),(.2776,-.1372,.0220,.0160)): R.append(ringh(x,y,0,rx,rz,a*.55,26,2.7))
    loft(m,R)
    m.part('Q');plate(m,[(.2690,-.0390),(.2640,-.0450),(.2690,-.0520),(.2860,-.0560),(.2980,-.0480),(.2900,-.0360)],-.0128,.0128,.0036)
    # ---- controls
    for s in (-1,1):
        m.part('M');lz(m,.3100,-.0315,[(s*.0186,.0066),(s*.0212,.0066),(s*.0220,.0058)],20);z=(.0205,.0232);m.part('M');plate(m,[(.3080,-.0355),(.3080,-.0275),(.3300,-.0288),(.3330,-.0312),(.3300,-.0338)],min(s*z[0],s*z[1]),max(s*z[0],s*z[1]),.0008)
        for x,y in ((.2930,-.0272),(.3680,-.0325),(.4700,-.0420)): screw(m,x,y,s*.0188,s,.0036,.0014)
        screw(m,.4990,-.0268,s*.0210,s,.0040,.0014)
    m.part('M');plate(m,[(.4080,-.0230),(.4080,-.0320),(.4140,-.0400),(.4230,-.0400),(.4230,-.0310),(.4180,-.0230)],-.0218,-.0186,.0010)
    m.part('M');lz(m,.3990,-.0360,[(.0186,.0052),(.0222,.0052),(.0230,.0044)],16)
    # charging handle on the left
    m.part('M');lz(m,.4560,.0150,[(-.0195,.0052),(-.0270,.0052),(-.0280,.0046)],14);m.part('M');lz(m,.4560,.0150,[(-.0275,.0068),(-.0290,.0080,.05),(-.0400,.0088,.05),(-.0425,.0070)],18)
    # ---- fore-end with leaned vents
    nx=6;X0=.5250;X1=.8620;hl={}
    side=[slot(.5520+i*.0470,.16,.84,.0250,.0170) for i in range(nx)];sider=[[(x,1-y) for x,y in s] for s in side]
    hl[6]=sider;hl[2]=side
    dg=lambda k:[slot(.5520+i*.0470,.24,.76,.0270,.0080*k,.3) for i in range(nx)]
    hl[3]=dg(1);hl[5]=[[(x,1-y) for x,y in s] for s in dg(1)];hl[4]=[[(x+.004,.3),(x+.026,.3),(x+.030,.42),(x+.030,.58),(x+.026,.7),(x+.004,.7),(x,.58),(x,.42)] for x in [.5560+i*.0470 for i in range(nx)]]
    hl[1]=[slot(.5560+i*.0470,.30,.72,.0200,.0060,.3) for i in range(nx)];hl[7]=[[(x,1-y) for x,y in s] for s in hl[1]]
    m.part('P');pipe(m,X0,X1,.0015,.0270,.0245,.30,.0030,hl)
    m.part('M');lx(m,[(.8600,.0135),(.8600,.0212),(.8640,.0212),(.8665,.0190),(.8665,.0120)],.0010,0,28)
    m.part('K');plate(m,[(.7990,-.0235),(.8060,-.0300),(.8240,-.0440),(.8340,-.0450),(.8390,-.0400),(.8420,-.0235)],-.0088,.0088,.0024)
    for s in (-1,1):
        for x in (.5335,.8480): screw(m,x,.0015,s*.0243,s,.0036,.0012)
    # ---- top rail: a bar with teeth
    m.part('M');seg(m,[(.0282,-.0098),(.0282,.0098),(.0338,.0078),(.0338,-.0078)],.2900,.8560);m.part('M');k=0;x=.2920
    T=[(.0336,-.0078),(.0336,.0078),(.0362,.0106),(.0374,.0106),(.0392,.0088),(.0392,-.0088),(.0374,-.0106),(.0362,-.0106)]
    while x<.8520: seg(m,T,x,x+.0052);x+=.0100
    # ---- barrel, gas block, brake
    m.part('M');lx(m,[(.5200,.0120),(.7000,.0116),(.7040,.0098),(.8660,.0098),(.9120,.0096),(.9160,.0088),(1.0290,.0084)],0,0,24)
    m.part('M');plate(m,[(.8720,-.0125),(.8720,.0170),(.8790,.0235),(.8990,.0235),(.9080,.0150),(.9080,-.0125)],-.0122,.0122,.0028);m.part('M');lx(m,[(.9060,.0066),(.9075,.0070,.0),(.9200,.0070),(.9215,.0062)],.0150,0,14);m.part('M');lx(m,[(.8600,.0045),(.8740,.0045)],.0165,0,12)
    for s in (-1,1): screw(m,.8900,-.0040,s*.0120,s,.0030,.0011)
    m.part('M');lx(m,[(1.0240,.0092),(1.0255,.0112),(1.0330,.0112),(1.0350,.0100)],0,0,24)
    pr=[[(x,.10),(x+.0100,.10),(x+.0135,.90),(x+.0035,.90)] for x in (1.0420,1.0600,1.0780)];qr=[[(a,1-b) for a,b in q] for q in pr];pd=[[(x+.0015,.2),(x+.0085,.2),(x+.0085,.8),(x+.0015,.8)] for x in (1.0420,1.0600,1.0780)]
    m.part('M');pipe(m,1.0345,1.1000,0,.0142,.0148,.34,.0030,{2:pr,6:qr,1:pd,7:pd});m.part('M');lx(m,[(1.0860,.0116),(1.1000,.0124),(1.1012,.0116),(1.1012,.0050),(1.0800,.0046)],0,0,24)
    for x in (1.0385,1.0565,1.0745): m.part('M');lx(m,[(x,.0118),(x+.0022,.0118)],0,0,20)
    # ---- stock: a swept skeleton
    m.part('P');loft(m,[ring(x,y,0,ry,rz,24,3.2) for x,y,ry,rz in ((.2820,.0000,.0178,.0168),(.2700,.0000,.0190,.0180),(.2640,.0000,.0190,.0180),(.2600,.0000,.0168,.0160),(.1000,.0000,.0168,.0160),(.0600,.0000,.0168,.0158))])
    out=[(.2560,.0135),(.0360,.0135),(.0240,.0090),(.0215,-.0020),(.0215,-.1060),(.0270,-.1160),(.0400,-.1190),(.0640,-.1160),(.1200,-.0850),(.1750,-.0560),(.2050,-.0440),(.2560,-.0340)]
    h1=[(.2020,-.0205),(.0860,-.0205),(.0700,-.0290),(.0650,-.0420),(.0650,-.0880),(.0690,-.0935),(.0760,-.0935),(.1150,-.0705),(.1640,-.0445),(.2000,-.0300)]
    m.part('P');plate(m,out,-.0128,.0128,.0036,[h1])
    for i in range(3): m.part('K');x=.1080+i*.0400;plate(m,[(x,-.0100),(x+.0260,-.0100),(x+.0330,.0060),(x+.0070,.0060)],-.0168,.0168,.0008)
    # cheek rest on two posts
    for x in (.1100,.1900): m.part('M');ly(m,x,0,[(.0100,.0046),(.0300,.0046)],14)
    m.part('K');R=[]
    for x,k,d in ((.0740,.55,-.004),(.0765,.80,-.0015),(.0830,.96,0),(.1000,1.,0),(.1500,1.,0),(.2000,1.,0),(.2150,.96,0),(.2230,.80,-.0015),(.2260,.55,-.004)):
        t=np.arange(26)/26*2*np.pi;c,q=np.cos(t),np.sin(t);y=.0330+d+np.where(c>0,.0150*np.abs(c)**.85,-.0085*np.abs(c)**.45)*k;z=.0188*np.sign(q)*np.abs(q)**.75*k*(1-.10*(c>0)*c);R.append(np.stack([np.full(26,x),y,z],1))
    loft(m,R)
    for s in (-1,1): m.part('M');lz(m,.1500,.0010,[(s*.0158,.0098),(s*.0190,.0098,.06),(s*.0236,.0098,.06),(s*.0246,.0082)],24)
    # butt pad
    m.part('K');loft(m,[ring(x,-.0500,0,ry,rz,34,4.2) for x,ry,rz in ((.0290,.0690,.0150),(.0180,.0700,.0156),(.0175,.0700,.0156))]);m.part('R');loft(m,[ring(x,-.0500,0,ry,rz,34,4.2) for x,ry,rz in ((.0178,.0712,.0166),(.0050,.0712,.0166),(.0016,.0696,.0152),(.0000,.0660,.0118))])
    # ---- scope
    m.part('R');lx(m,[(.2700,.0166),(.2590,.0172),(.2580,.0188),(.2588,.0206),(.2620,.0212),(.2850,.0212),(.2870,.0200)],YS,0,40)
    m.part('K');lx(m,[(.2860,.0204),(.2875,.0212,.0),(.2890,.0216,.045),(.3050,.0216,.045),(.3065,.0212,.0),(.3080,.0198),(.3260,.0198),(.3280,.0190),(.3440,.0154),(.4080,.0154),(.4100,.0176),(.4110,.0180),(.4540,.0180),(.4550,.0176),(.4570,.0154),(.5120,.0154),(.5480,.0262),(.5520,.0270),(.6040,.0270),(.6060,.0262),(.6060,.0240),(.5880,.0232)],YS,0,40)
    m.part('G');lx(m,[(.2700,.0166),(.2690,.0110),(.2686,.00001)],YS,0,28);m.part('G');lx(m,[(.5880,.0232),(.5905,.0150),(.5915,.00001)],YS,0,28)
    m.part('M');ly(m,.4325,0,[(YS+.0150,.0140),(YS+.0200,.0140),(YS+.0210,.0132)],28);m.part('K');ly(m,.4325,0,[(YS+.0205,.0112),(YS+.0225,.0112),(YS+.0232,.0122,.06),(YS+.0385,.0122,.06),(YS+.0400,.0108)],36)
    for s in (-1,1): e=.0385 if s<0 else .0350;m.part('M');lz(m,.4325,YS,[(s*.0150,.0134),(s*.0195,.0134),(s*.0205,.0126)],28);m.part('K');lz(m,.4325,YS,[(s*.0200,.0108),(s*.0218,.0108),(s*.0225,.0118,.06),(s*e,.0118,.06),(s*(e+.0015),.0104)],36)
    # mount: a bridge with two rings
    m.part('M');plate(m,[(.3640,.0370),(.3640,.0445),(.3700,.0490),(.5030,.0490),(.5090,.0445),(.5090,.0370)],-.0130,.0130,.0022)
    for x in (.3810,.4870):
        m.part('M');plate(m,[(x-.0085,.0470),(x-.0085,.0660),(x+.0085,.0660),(x+.0085,.0470)],-.0118,.0118,.0020);m.part('M');lx(m,[(x-.0090,.0150),(x-.0090,.0186),(x-.0075,.0198),(x+.0075,.0198),(x+.0090,.0186),(x+.0090,.0150)],YS,0,34)
        for s in (-1,1):
            z=(.0168,.0252);m.part('M');plate(m,[(x-.0072,YS-.0062),(x-.0072,YS+.0062),(x+.0072,YS+.0062),(x+.0072,YS-.0062)],min(s*z[0],s*z[1]),max(s*z[0],s*z[1]),.0012)
            m.part('B');ly(m,x,s*.0216,[(YS+.0060,.0027),(YS+.0078,.0027),(YS+.0084,.0021),(YS+.0084,.0013),(YS+.0066,.0012)],12)
    for x in (.3780,.4950): m.part('M');lz(m,x,.0420,[(-.0125,.0058),(-.0185,.0058),(-.0195,.0048),(-.0195,.0026),(-.0170,.0024)],6);screw(m,x,.0420,.0125,1,.0046,.0022)
    m.part('M');seg(m,[(.0352,-.0130),(.0352,-.0098),(.0385,-.0098),(.0385,-.0130)],.3680,.5050);m.part('M');seg(m,[(.0352,.0098),(.0352,.0130),(.0385,.0130),(.0385,.0098)],.3680,.5050)
    return m
def hawk_lo():
    """the same rifle for the hands of a bot: a few hundred faces"""
    m=H();YS=.081;m.part();seg(m,[(.0300,-.0112),(.0200,-.0205),(-.0205,-.0212),(-.0205,.0212),(.0200,.0205),(.0300,.0112)],.2800,.5250)
    m.part();plate(m,[(.2815,-.0205),(.2815,-.0350),(.2960,-.0500),(.3860,-.0500),(.3880,-.0890),(.4835,-.0830),(.4870,-.0540),(.5250,-.0205)],-.0200,.0200)
    m.part();plate(m,[(.3230,-.0500),(.3380,-.0765),(.3885,-.0765),(.3885,-.0710),(.3430,-.0710),(.3300,-.0500)],-.0070,.0070)
    m.part();plate(m,[(.3960,-.0800),(.4000,-.1560),(.4760,-.1640),(.4715,-.0800)],-.0120,.0120);m.part();plate(m,[(.3930,-.1550),(.3950,-.1740),(.4800,-.1810),(.4840,-.1620)],-.0148,.0148)
    m.part();loft(m,[ringh(x,y,0,rx,rz,-.16,6,2.4) for x,y,rx,rz in ((.3030,-.0460,.0190,.0150),(.2776,-.1372,.0235,.0172))])
    m.part();loft(m,[ring(x,.0015,0,.0275,.0255,8,2.4,math.pi/8) for x in (.5250,.8620)]);m.part();seg(m,[(.0282,-.0100),(.0282,.0100),(.0392,.0092),(.0392,-.0092)],.2900,.8560)
    m.part();lx(m,[(.8600,.0100),(1.0350,.0090)],0,0,6);m.part();seg(m,[(-.0125,-.0122),(-.0125,.0122),(.0235,.0105),(.0235,-.0105)],.8720,.9080);m.part();lx(m,[(1.0340,.0145),(1.1012,.0145)],0,0,6)
    m.part();loft(m,[ring(x,0,0,.0175,.0165,8,3.) for x in (.0300,.2820)]);m.part();plate(m,[(.2560,-.0120),(.0215,-.0120),(.0215,-.1160),(.0640,-.1160),(.1750,-.0560),(.2560,-.0340)],-.0128,.0128,0,[[(.2020,-.0205),(.0680,-.0205),(.0650,-.0930),(.0760,-.0935),(.1640,-.0445)]])
    m.part();loft(m,[ring(x,.0350,0,.0125*k,.0185*k,8,2.4) for x,k in ((.0740,.7),(.0840,1.),(.2160,1.),(.2260,.7))]);m.part();loft(m,[ring(x,-.0500,0,.0712,.0166,8,4.,math.pi/8) for x in (.0,.0290)])
    m.part();lx(m,[(.2580,.0212),(.3065,.0212),(.3440,.0154),(.5120,.0154),(.5500,.0270),(.6060,.0270)],YS,0,8);m.part();ly(m,.4325,0,[(YS+.0120,.0135),(YS+.0395,.0120)],6)
    for s in (-1,1): m.part();lz(m,.4325,YS,[(s*.0120,.0130),(s*.0380,.0115)],6)
    m.part();seg(m,[(.0360,-.0130),(.0360,.0130),(.0490,.0120),(.0490,-.0120)],.3640,.5090)
    for x in (.3810,.4870): m.part();seg(m,[(.0470,-.0118),(.0470,.0118),(YS+.0080,.0220),(YS+.0190,.0100),(YS+.0190,-.0100),(YS+.0080,-.0220)],x-.0085,x+.0085)
    m.part();lz(m,.4560,.0150,[(-.0195,.0060),(-.0425,.0080)],5);return m
def smoothw(V,F,deg=50,tol=1e-6):
    """shared normals weighted by the area: big faces stay flat, the narrow chamfers become round edges"""
    q=np.round(V/tol).astype(np.int64);_,f,inv=np.unique(q,axis=0,return_index=True,return_inverse=True);inv=inv.reshape(-1);W=V[f];F=inv[F];ok=(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2]);F=F[ok]
    a=W[F];n=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]);ar=np.linalg.norm(n,axis=1);k=ar>1e-13;F=F[k];a=a[k];n=n[k]/ar[k,None];ar=ar[k];kk=np.nonzero(ok)[0][k]
    # coplanar neighbours count as one face
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
    E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);ft=np.tile(np.arange(len(F)),3);es=np.sort(E,1);key=es[:,0]*len(W)+es[:,1];o=np.argsort(key,kind='stable');s=np.nonzero(key[o][1:]==key[o][:-1])[0];x,y=ft[o[s]],ft[o[s+1]];c=(n[x]*n[y]).sum(1)>.9995;_,l=connected_components(coo_matrix((np.ones(c.sum()),(x[c],y[c])),shape=(len(F),len(F))),directed=False);A=np.bincount(l,ar)[l]
    cv=F.reshape(-1);cf=np.repeat(np.arange(len(F)),3);o=np.argsort(cv,kind='stable');st=np.r_[0,np.nonzero(np.diff(cv[o]))[0]+1,len(o)];cs=math.cos(math.radians(deg));N=np.zeros((len(cv),3))
    for s,e in zip(st[:-1],st[1:]):
        c=o[s:e];nn=n[cf[c]];d=(nn@nn.T)>cs;gl=l[cf[c]];_,fi=np.unique(gl,return_index=True);w=np.zeros(len(c));w[fi]=A[cf[c]][fi];r=(d*w[None,:])@nn;N[c]=r/np.maximum(np.linalg.norm(r,axis=1,keepdims=True),1e-12)
    P=W[cv];key=np.concatenate([np.round(P/tol),np.round(N*50)],1);_,f2,i2=np.unique(key,axis=0,return_index=True,return_inverse=True);return P[f2],N[f2],i2.reshape(-1,3),kk
def load():
    m=hawk();V,F,G=m.get()
    for g in np.unique(G):
        q=G==g;a=V[F[q]]-V[F[q]].reshape(-1,3).mean(0)
        if np.einsum('ij,ij->i',a[:,0],np.cross(a[:,1],a[:,2])).sum()<0: F[q]=F[q][:,::-1]
    P,N,I,kk=smoothw(V,F);u=np.unique(I);lo,hi=P[u].min(0),P[u].max(0);L=hi[0]-lo[0];Q=(P-np.array([lo[0],lo[1],(lo[2]+hi[2])/2]))/L
    return dict(k='asn',P=Q,N=N,U=np.zeros((len(P),2)),I=I,mi=np.zeros(len(I),int),T=[None],size=(hi-lo)/L,raw=P,rawN=N,part=G[kk],pc=m.C)
if __name__=='__main__':
    m=load();print(len(m['P']),len(m['I']),m['size'],m['raw'].min(0),m['raw'].max(0),len(m['pc']))
