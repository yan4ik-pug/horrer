"""Second poses: the left hand on the magazine or with a shell, the right hand on the bolt. python3 grip2.py key ... -> g/{key}b.json + picture"""
from grips import *
def boxs(c,h,R=np.eye(3)): m=trimesh.creation.box(2*np.array(h));T=np.eye(4);T[:3,:3]=R;T[:3,3]=c;m.apply_transform(T);s=Sdf.__new__(Sdf);Sdf.build(s,m,.002,.05);s.m=m;return s
def cyls(c,r,h): m=trimesh.creation.cylinder(r,2*h,sections=20);T=np.eye(4);T[:3,3]=c;m.apply_transform(T);s=Sdf.__new__(Sdf);Sdf.build(s,m,.0015,.05);s.m=m;return s
def axb(c,u,h):
    u=nrm(u);x=np.array([1.,0,0]);z=np.cross(x,u);return boxs(c,h,np.stack([x,u,z],1))
def second(k):
    E2=el(k,0);c=SCL.get(k,1.);TP=(26,-26,-64,0,16,22);G=lambda S,*a,**w: left_guard(S,*a,EL=E2,sc=c,**w);ex=None;W=dict(R=(-1,0,0),a=22,phi=10,thp=TP)
    if k=='0': S=sdf(k);q=(0,-.116,-.150);l,L=G(S,q,.020,(-.014,-.082,-.135),u=(0,.07,.040),**W)
    elif k in '68': S=sdf(k);q=(0,-.092,-.062);l,L=G(S,q,.018,(-.014,-.062,-.058),u=(0,1,.05),**W)
    elif k=='11': S=sdf(k);q=(0,-.1130,-.0467);l,L=G(S,q,.018,(-.0135,-.080,-.040),u=(0,1,.07),**W)
    elif k=='9': S=sdf(k);q=(0,-.080,.116);l,L=G(S,q,.018,(-.016,-.045,.13),u=(0,.08,.03),**W)
    elif k=='2': S=sdf(k);q=(0,-.205,-.034);l,L=G(S,q,.018,(-.013,-.165,-.03),u=(0,1,0),**W)
    elif k=='10': S=sdf(k);q=(0,.006,.055);l,L=G(S,q,.018,(-.027,.012,.10),u=(0,0,1),R=(-.42,.90,0),a=0,phi=14,thp=TP)
    elif k=='4': q=(-.009,-.088,.021);S=ex=boxs(q,(.0105,.040,.030));l,L=G(S,q,.018,(-.02,-.052,.02),u=(0,1,0),**W)
    elif k in ('1','12','7'):
        q,u={'1':((0,-.124,.0635),(0,.075,-.028)),'12':((0,-.152,.053),(0,.11,-.03)),'7':((0,-.132,.0425),(0,.09,-.02))}[k];S=ex=axb(q,u,(.0095,.042,.0150));l,L=G(S,q,.016,(-.012,q[1]+.036,q[2]-.004),u=u,**W)
    elif k in ('3','13'):
        # the shell lies between the thumb and two fingers
        q={'3':(0,-.016,-.028),'13':(0,-.024,-.062)}[k];S=ex=cyls(q,.0105,.030);l=Grip(S,-1,frame((0,0,-1),(-.16,-.98,.10),a=0,phi=30,side=-1),(.012,-.022,.10),q,c)
        l.pose[:4]=[[5,34,50,30],[1,36,52,30],[-3,46,56,32],[-8,52,58,34]];pads=[]
        for i in (0,1): m=np.flatnonzero((GR==i)&(SA>J2[i][1]+.004)&(SA<J2[i][1]+.020)&(N[:,1]<-.8));X,n=fpts(i,l.pose[i],m,-1);pads.append(X.mean(0)+n.mean(0)*.0105)
        l.t=np.array(q)-l.R@np.mean(pads,0)*c;L=[round(l.thumb((-.002,q[1]+.011,q[2]-.002),p0=(34,-24,-70,0,14,18),k=.8),2),round(l.wrist(E2,bend=(-55,45),turn=(-32,24)),2)]
    return l,L,ex
def rack(k):
    """the left hand pulls the bolt or the slide"""
    E2=el(k,0);c=SCL.get(k,1.);S=sdf(k);TP=(26,-26,-64,0,16,22);G=lambda *a,**w: left_guard(S,*a,EL=E2,sc=c,**w);top=dict(u=(0,0,1),R=(-.42,.90,0),a=0,phi=14,thp=TP)
    q={'1':(0,.004,.016),'12':(0,.012,.030),'7':(0,.006,.030),'0':(.004,.055,-.030),'2':(0,.006,.035),'13':(.004,.046,-.045)}
    if k in q: l,L=G(q[k],.016,(-.020,q[k][1]-.004,q[k][2]+.040),**top);return l,L,None
    if k in '68': # the palm hits the catch on the left side
        l=Grip(S,-1,frame((0,1,0),(-1,0,0),a=8,phi=22,side=-1),(0,-.020,.075),(-.030,.030,-.020),c);l.pose[:5]=[[6,10,18,10],[1,12,20,12],[-4,15,24,13],[-10,20,28,15],[34,-6,-50,0,10,12]];L=[l.press((1,0,0)),round(l.wrist(E2,bend=(-55,45),turn=(-32,24)),2)];return l,L,None
    q={'9':(-.032,.070,-.135),'10':(-.034,.000,-.120),'11':(-.0315,.0140,-.0634)}[k];l=Grip(S,-1,frame((0,1,0),(-1,0,0),a=0,phi=12,side=-1),(.010,-.030,.092),q,c);l.pose[:4]=[[4,44,62,34],[0,48,66,36],[-3,52,70,38],[-7,56,72,40]];L=[round(l.thumb((q[0]-.008,q[1]+.020,q[2]+.012),p0=TP),2),round(l.wrist(E2,bend=(-55,45),turn=(-32,24)),2)];return l,L,None
def bolt():
    """the sniper rifle: the right hand takes the bolt"""
    k='4';S=sdf(k);c=SCL[k];q=(.035,-.008,.073);r=Grip(S,1,frame((0,1,0),(.86,.12,-.50),a=0,phi=8),(.018,-.030,.106),q,c);L=[]
    r.t=r.t+np.array([.009,0,0]);r.pose[:4]=[[3,30,56,30],[0,38,62,34],[-2,46,66,36],[-5,50,68,38]]
    L.append(r.thumb((.036,-.012,.086),p0=(34,-30,-70,0,20,26)));L.append(r.wrist(el(k),bend=(-40,40),turn=(-32,24)));return r,L
if __name__=='__main__':
    import hand
    for k in sys.argv[1:]:
        t=time.time()
        if k[-1]=='c':
            k=k[:-1];l,L,ex=rack(k);json.dump(l.out(),open(f'g/{k}c.json','w'));rowpic(k,[(l,(.50,.66,.72))],VB[k]).save(f'g/{k}cb.jpg',quality=88);print(k,'rack',round(time.time()-t,1),L,l.stat());continue
        if k=='bolt': r,L=bolt();json.dump(r.out(),open('g/bolt.json','w'));rowpic('4',[(r,(.75,.62,.48))],VB['4']).save('g/boltb.jpg',quality=88);print('bolt',r.stat(),L[-2:]);continue
        l,L,ex=second(k);json.dump(l.out(),open(f'g/{k}b.json','w'))
        if ex is not None:
            import gunsdf;m0=gunsdf.mesh;hand.mesh=lambda q,m0=m0,ex=ex:trimesh.util.concatenate([m0(q),ex.m])
        rowpic(k,[(l,(.50,.66,.72))],VB[k]).save(f'g/{k}b.jpg',quality=88)
        if ex is not None: hand.mesh=m0
        print(k,round(time.time()-t,1),'s',' '.join(str(x).replace('np.float64(','').replace(')','') for x in L));print('  L',l.stat(),[np.round(p).astype(int).tolist() for p in l.pose])
