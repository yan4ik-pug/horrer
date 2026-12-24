"""Hands on the ten new weapons (14…23). python3 n10.py key … [a|b|c] -> n/{key}{part}.json + picture"""
import sys,json,os,time,numpy as np
SK='/tmp/claude-0/s/820588600785/scratchpad/sk/'
KEY=['plz','gdk','srn','obr','jlo','sps','srj','trn','isk','rys'];NUM={k:str(14+i) for i,k in enumerate(KEY)}
X0=dict(plz=.393,gdk=.357,srn=.418,obr=.192,jlo=.096,sps=.418,srj=.356,trn=.328,isk=.0805,rys=.397)
def dump(k):
    z=np.load(SK+f'geo_{k}.npz');P=z['P'];T=P[z['F'].astype(int)].reshape(-1,3);T=np.stack([T[:,2],T[:,1],X0[k]-T[:,0]],1);json.dump(dict(R=[[round(float(v),5) for v in T.ravel()]]),open(f'gun_{NUM[k]}.json','w'))
from grips import *
import grips
from grip2 import boxs,cyls,axb
VB.update({'14':(.115,-.118,-.476,.05),'15':(.115,-.122,-.464,.05),'16':(.110,-.110,-.455,.05),'17':(.110,-.140,-.460,.05),'18':(.085,-.075,-.430,.06),'19':(.115,-.115,-.462,.05),'20':(.112,-.122,-.462,.05),'21':(.112,-.128,-.475,.05),'22':(.085,-.088,-.420,.06),'23':(.120,-.116,-.500,.045)})
SCL.update({'14':.97,'15':.97,'16':.97,'17':.97,'18':.96,'19':.97,'20':.96,'21':1.,'22':.96,'23':.95})
for i,k in enumerate(KEY): NAME[str(14+i)]=k
TP=(26,-26,-64,0,16,22);MW=dict(R=(-1,0,0),a=22,phi=10,thp=TP);TOP=dict(u=(0,0,1),R=(-.42,.90,0),a=0,phi=14,thp=TP);VG=dict(u=(0,1,0),R=(-1,0,0),a=25,phi=8,thp=TP)
RG={ # the right hand: way of the handle, its middle (x,y of the model), dot on the trigger, dot of the thumb
 'plz':((.081,.0245),(.3275,-.080),(.392,-.052),(-.0185,-.052,.350)),'gdk':((.086,.0160),(.3035,-.079),(.357,-.051),(-.0185,-.050,.322)),'srn':((.060,.0045),(.3725,-.080),(.417,-.048),(-.021,-.054,.392)),
 'obr':((.074,.0790),(.1100,-.030),(.186,-.027),(-.018,.002,.146)),'jlo':((.087,.0140),(.0525,-.075),(.096,-.051),(-.018,-.046,.078)),'sps':((.087,.0185),(.3680,-.072),(.418,-.041),(-.019,-.044,.392)),
 'srj':((.077,.0145),(.2950,-.076),(.353,-.050),(-.0185,-.050,.318)),'trn':((.084,.0070),(.2475,-.064),(.323,-.036),(-.024,-.034,.288)),'isk':((.056,.0122),(.0435,-.061),(.109,-.037),(-.017,-.014,.085)),'rys':((.060,.0190),(.3080,-.078),(.397,-.057),(-.021,-.036,.352))}
RO={} # found by the search: along the handle, back, a, lev
if os.path.exists('n/ro.json'): RO=json.load(open('n/ro.json'))
def right(k,o=None,quick=False,S=None):
    n=NUM[k];S=S or sdf(n);x0=X0[k];(uy,ux),(qx,qy),(tx,ty),(hx,hy,hz)=RG[k];u=nrm((0,uy,-ux));dl,db,a,lev=o or RO.get(k,(0,0,20,4));q=np.array((0,qy,x0-qx))+u*dl+np.array((0,0,db));c=SCL[n]
    if quick:
        phi=np.degrees(np.arctan2(-u[2],u[1]))+lev;r=Grip(S,1,frame(u,(1,0,0),a=a,phi=phi),(0,-.030,.074),q,c);L=[r.press(-r.b)]
        for i in (1,2,3):
            q_=None
            for st in ((12,38,20),(0,4,2)):
                q_=r.close1(i,start=st,spread=(0,-2,-5)[i-1],step=3.)
                if q_ is not None: break
            L.append(q_ or 'blocked')
        return r,L
    if k=='obr': return right_grip(S,u,q,(.021,ty,x0-tx),(hx,hy,x0-hz),a=a,lev=lev,EL=el(n),sc=c,idir=(-1,0,0),ind=(6,30,12,6))
    return right_grip(S,u,q,(0,ty,x0-tx),(hx,hy,x0-hz),a=a,lev=lev,EL=el(n),sc=c)
def cost(r,L,k):
    st=r.stat();e=0
    for q in L[1:4]:
        if q=='blocked': e+=60;continue
        e+=.35*max(0,q[0])+.6*max(0,q[1])+1.2*max(0,q[2])+1.5*max(0,-min(q)-2.2)
    n,m=st['palm'];e+=2*max(0,n-.5)+.05*m
    # the trigger must be in reach: from the knuckle of the first finger
    n_=NUM[k];(tx,ty)=RG[k][2];T=np.array((0,ty,X0[k]-tx));kn=r.w(np.array([[.0305,.001,.0905]]))[0];d=np.linalg.norm(T-kn);e+=(1600 if k=='obr' else 400)*max(0,d-(.078 if k=='obr' else .090))+400*max(0,.050-d);return e
def search(k):
    n=NUM[k];S=sdf(n);O=[]
    if k=='obr':
        for dl in (.010,-.004):
            for a in (4,16,28):
                for lev in (-4,-16,-28): r,L=right(k,(dl,.006,a,lev),True,S);O.append((cost(r,L,k),dl,.006,a,lev))
        O.sort();B=[]
        for e,dl,db,a,lev in O[:3]: r,L=right(k,(dl,db,a,lev),False,S);print(round(e,1),(dl,db,a,lev),str(L)[:200],r.stat());B.append((e+2*L[4][1]+L[5][1],(dl,db,a,lev)))
        B.sort();json.dump(B[0][1],open(f'n/{k}_ro.json','w'));print('best',B[0]);return
    for dl in (.006,-.002,-.010,-.018):
        for db in (-.004,.003,.010,.017):
            for a in (2,12,22,32):
                r,L=right(k,(dl,db,a,4),True,S);O.append((cost(r,L,k),dl,db,a))
    print(k,round(time.time()-t,1),O[0],flush=True) if 't' in globals() else 0;O.sort();B=[]
    for e,dl,db,a in O[:3]:
        r,L=right(k,(dl,db,a,4),False,S);g=[q[1] for q in L if isinstance(q,tuple)];st=r.stat();B.append((float(e+2*g[0]+2*g[1]+80*(1-g[2])+.15*sum(st[q][1] for q in ('ind','thumb','mid','ring','lit'))),(dl,db,a,4),[round(float(x),2) for x in g],round(float(e),1)))
    B.sort(key=lambda b:b[0]);print(k,'best',B[0],'| next',B[1][:2],flush=True);json.dump(B[0][1],open(f'n/{k}_ro.json','w'))
def hold(k):
    n=NUM[k];S=sdf(n);x0=X0[k];E,E2=el(n),el(n,0);c=SCL[n];Z=lambda x:x0-x;r,L=right(k);G=lambda *a,**w: left_guard(S,*a,EL=E2,sc=c,**w);l=None;M=[]
    if k=='plz': l,M=G((0,-.004,Z(.650)),.027,(-.028,.010,Z(.695)))
    if k=='gdk': l,M=G((0,-.026,Z(.612)),.036,(-.030,-.006,Z(.655)))
    if k=='srn': l,M=G((0,-.088,Z(.4885)),.017,(-.018,-.052,Z(.500)),**VG)
    if k=='obr': l,M=G((0,-.010,Z(.352)),.030,(-.029,.004,Z(.395)))
    if k=='sps': l,M=G((0,.000,Z(.548)),.032,(-.027,.014,Z(.590)))
    if k=='srj': l,M=G((0,-.012,Z(.528)),.024,(-.024,.002,Z(.572)))
    if k=='trn': l,M=G((0,-.024,Z(.462)),.028,(-.028,-.010,Z(.500)))
    if k=='rys': l,M=G((0,-.030,Z(.600)),.030,(-.026,-.016,Z(.645)))
    if l is None: (uy,ux),(qx,qy)=RG[k][:2];u=nrm((0,uy,-ux));q2=np.array((0,qy,x0-qx))+u*RO.get(k,(0,))[0]-u*.012;l,M=left_guard(Two(S,hmesh(r)),q2,.03,(-.020,-.012 if k=='isk' else -.040,-.040 if k=='isk' else -.016),u=u,R=(-1,0,0),a=12,phi=4,EL=E2,thp=TP,sc=c)
    return r,l,L+M
MAGB={'isk':((0,1.,-.2175),(.0095,.046,.0150),(0,-.134,.0530)),'trn':((0,1.,-.083),(.0145,.052,.0305),(0,-.148,.0870)),'rys':((0,1.,0.),(.0110,.044,.0300),(0,-.088,-.0930))}
def second(k):
    """the left hand on the magazine"""
    n=NUM[k];x0=X0[k];Z=lambda x:x0-x;E2=el(n,0);c=SCL[n];ex=None;G=lambda S,*a,**w: left_guard(S,*a,EL=E2,sc=c,**w)
    if k=='plz': l,L=G(sdf(n),(0,-.138,Z(.499)),.020,(-.014,-.102,Z(.484)),u=(0,.16,.066),**MW)
    if k=='gdk': l,L=G(sdf(n),(0,-.138,Z(.454)),.020,(-.014,-.102,Z(.445)),u=(0,.14,.038),**MW)
    if k=='srn': l,L=G(sdf(n),(0,-.196,Z(.3640)),.018,(-.013,-.158,Z(.3670)),u=(0,1,-.087),**MW)
    if k=='jlo': l,L=G(sdf(n),(0,-.138,Z(.1625)),.018,(-.013,-.100,Z(.1625)),u=(0,1,0),**MW)
    if k=='sps': l,L=G(sdf(n),(0,-.118,Z(.2010)),.018,(-.014,-.082,Z(.2010)),u=(0,1,-.05),**MW)
    if k=='srj': l,L=G(sdf(n),(0,-.138,Z(.4460)),.018,(-.013,-.102,Z(.4370)),u=(0,.14,.040),**MW)
    if k in MAGB:
        u,h,q=MAGB[k];S=ex=axb(q,u,h);uu=nrm(u);t=np.array(q)+uu*.034;l,L=G(S,q,.018,(-h[0]-.003,t[1],t[2]),u=u,**MW)
    if k=='obr':
        q=(0,-.004,.022);S=ex=cyls(q,.0105,.030);l=Grip(S,-1,frame((0,0,-1),(-.16,-.98,.10),a=0,phi=30,side=-1),(.012,-.022,.10),q,c);l.pose[:4]=[[5,34,50,30],[1,36,52,30],[-3,46,56,32],[-8,52,58,34]];pads=[]
        for i in (0,1): m=np.flatnonzero((GR==i)&(SA>J2[i][1]+.004)&(SA<J2[i][1]+.020)&(N[:,1]<-.8));X,nn=fpts(i,l.pose[i],m,-1);pads.append(X.mean(0)+nn.mean(0)*.0105)
        l.t=np.array(q)-l.R@np.mean(pads,0)*c;L=[round(l.thumb((-.002,q[1]+.011,q[2]-.002),p0=(34,-24,-70,0,14,18),k=.8),2),round(l.wrist(E2,bend=(-55,45),turn=(-32,24)),2)]
    return l,L,ex
def rack(k):
    n=NUM[k];x0=X0[k];Z=lambda x:x0-x;E2=el(n,0);c=SCL[n];S=sdf(n);G=lambda *a,**w: left_guard(S,*a,EL=E2,sc=c,**w)
    T={'plz':(.010,.040,Z(.450)),'srn':(0,.034,Z(.392)),'isk':(0,.004,Z(.0420))}
    if k in T: q=T[k];l,L=G(q,.016,(-.020,q[1]-.004,q[2]+.040),**TOP);return l,L
    q={'gdk':(-.031,.011,Z(.4165)),'jlo':(-.031,.006,Z(.126)),'sps':(-.015,.048,Z(.403)),'srj':(-.038,.0245,Z(.5485))}[k];B=None
    for dx in (-.004,-.010,-.016):
        for dy in (0,-.010):
            l=Grip(S,-1,frame((0,1,0),(-1,0,0),a=6,phi=12,side=-1),(.010,-.030,.092),(q[0]+dx,q[1]+dy,q[2]),c);L=[]
            for i in (0,1,2,3): L.append(l.close(i,spread=(4,0,-3,-7)[i]))
            st=l.stat();e=sum(st[f][1] for f in ('palm','ind','mid','ring','lit'))+300*abs(dx)+(0 if L[0]!='blocked' else 80)
            if B is None or e<B[0]: B=(e,l,L,dx,dy)
    e,l,L,dx,dy=B;L=[L,round(float(l.thumb((q[0]-.008,q[1]+.020,q[2]+.012),p0=TP)),2),round(float(l.wrist(E2,bend=(-55,45),turn=(-32,24))),2),dx,dy];return l,L
def bolt():
    k='rys';n=NUM[k];S=sdf(n);c=SCL[n];q=(.049,-.022,X0[k]-.3600);B=None
    for dx in (.009,.016,.023):
        for dy in (0,-.010,-.020):
            r=Grip(S,1,frame((0,1,0),(.86,.12,-.50),a=0,phi=8),(.018,-.030,.106),q,c);L=[];r.t=r.t+np.array([dx,dy,0])
            for i in (0,1,2,3): L.append(r.close(i,spread=(3,0,-2,-5)[i]))
            st=r.stat();e=sum(st[f][1] for f in ('palm','ind','mid','ring','lit'))+400*dx+200*abs(dy)
            if B is None or e<B[0]: B=(e,r,L,dx,dy)
    e,r,L,dx,dy=B;L=[L,dx,dy,float(r.thumb((q[0]+.001,q[1]-.004,q[2]+.013),p0=(34,-30,-70,0,20,26))),float(r.wrist(el(n),bend=(-40,40),turn=(-32,24)))];return r,L
if __name__=='__main__':
    import hand
    k=sys.argv[1];w=sys.argv[2] if len(sys.argv)>2 else 'a';n=NUM[k];t=time.time()
    if w=='d': dump(k);sys.exit()
    if w=='o': search(k);sys.exit()
    if w=='a':
        r,l,L=hold(k);json.dump(dict(r=r.out(),l=l.out()),open(f'n/{k}.json','w'));rowpic(n,[(r,(.75,.62,.48)),(l,(.50,.66,.72))],VB[n]).save(f'n/{k}a.jpg',quality=88);print(k,round(time.time()-t,1),'s',' '.join(str(x).replace('np.float64(','').replace(')','') for x in L));print('  R',r.stat());print('  L',l.stat())
    if w=='b':
        l,L,ex=second(k);json.dump(l.out(),open(f'n/{k}b.json','w'))
        if ex is not None: m0=hand.mesh;hand.mesh=lambda q,m0=m0,ex=ex:trimesh.util.concatenate([m0(q),ex.m])
        rowpic(n,[(l,(.50,.66,.72))],VB[n]).save(f'n/{k}b.jpg',quality=88);print(k,'mag',round(time.time()-t,1),L,l.stat())
    if w=='c':
        if k=='rys': r,L=bolt();col=(.75,.62,.48)
        else: r,L=rack(k);col=(.50,.66,.72)
        json.dump(r.out(),open(f'n/{k}c.json','w'));rowpic(n,[(r,col)],VB[n]).save(f'n/{k}c.jpg',quality=88);print(k,'rack',round(time.time()-t,1),L,r.stat())
