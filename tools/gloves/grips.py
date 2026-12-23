"""All weapons: where the hands lie. python3 grips.py key ... -> g/{key}.json + g/{key}.jpg"""
from hand import *
from gunsdf import sdf
import trimesh,os,sys,time
os.makedirs('g',exist_ok=True)
class Two:
    """weapon + the hand that already holds it"""
    def __init__(s,a,M,h=.0025):
        s.a=a;b=Sdf.__new__(Sdf);s.b=b;Sdf.build(b,M,h,.03)
    def __call__(s,p): return np.minimum(s.a(p),s.b(p))
def hmesh(g): return trimesh.Trimesh(g.verts(LP,LI,LW_),LF if g.side>0 else LF[:,::-1],process=False)
# place in the view: right, up, back, turn
VB={'0':(.115,-.150,-.47,.05),'6':(.115,-.150,-.47,.05),'8':(.115,-.150,-.47,.05),'9':(.115,-.165,-.47,.05),'3':(.115,-.135,-.47,.05),'13':(.115,-.135,-.47,.05),'4':(.12,-.110,-.50,.045),'11':(.12,-.150,-.47,.045),'2':(.11,-.085,-.42,.05),'10':(.11,-.095,-.42,.05),'1':(.085,-.085,-.42,.06),'12':(.085,-.090,-.42,.06),'7':(.085,-.085,-.42,.06)}
SCL={'11':.93,'3':.95,'9':.94,'13':.94,'4':.90,'12':.95,'7':.94,'1':.96}
def right_grip(S,u,q,T,th,a=20,phi=None,lev=4,zz=.074,yy=-.030,EL=None,ind=(3,30,50,22),thd=None,xx=0,thp=(26,-26,-64,0,16,22),spread=(0,-2,-5),pd=None,cl=None,sc=1.,idir=(0,0,1)):
    if phi is None: phi=np.degrees(np.arctan2(-u[2],u[1]))+lev # the fingers go level
    r=Grip(S,1,frame(u,(1,0,0),a=a,phi=phi),(xx,yy,zz),q,sc);L=[r.press(-r.b if pd is None else pd)]
    for i in (1,2,3): L.append(r.close(i,spread=spread[i-1],**(cl or {})))
    L.append(('ind',round(r.reach(0,T,idir,p0=ind),2)));L.append(('th',round(r.thumb(th,p0=thp,dirn=thd),2)));L.append(('wr',round(r.wrist(EL,bend=(-44,42),turn=(-32,22)),2)));return r,L
def left_guard(S,q,rr,th,theta=28,phi=60,zz=.068,yy=None,EL=None,u=(0,0,-1),a=0,xx=0,thp=(30,-22,-50,0,14,18),thd=None,pd=None,spread=(3,0,-2,-5),far=.05,cl=None,R=None,sc=1.,bend=(-55,45),turn=(-32,24)):
    t=np.radians(theta);r_=(-np.sin(t),-np.cos(t),0) if R is None else R;r=Grip(S,-1,frame(u,r_,a=a,phi=phi,side=-1),(xx,-.0165-rr if yy is None else yy,zz),q,sc);L=[0 if pd=='no' else r.press(-r.b if pd is None else pd,far=far)]
    for i in (0,1,2,3): L.append(r.close(i,spread=spread[i],**(cl or {})))
    for i in (1,2,3): r.pose[i][1:]=[min(b,a+c) for a,b,c in zip(r.pose[i-1][1:],r.pose[i][1:],(26,34,30))]
    L.append(('th',round(r.thumb(th,p0=thp,dirn=thd),2)));L.append(('wr',round(r.wrist(EL,bend=bend,turn=turn),2)));return r,L
def el(k,right=True):
    """the elbow in the frame of the weapon"""
    B=VB[k];e=np.array([.24,-.40,-.02]) if right else np.array([-.20,-.40,-.16]);return ry(B[3]).T@(e-np.array(B[:3]))
def make(k):
    S=sdf(k);r=l=None;L=[];E,E2=el(k),el(k,0);c=SCL.get(k,1.);TP=(26,-26,-64,0,16,22);R=lambda *a,**w: right_grip(S,*a,EL=E,sc=c,**w);G=lambda *a,**w: left_guard(S,*a,EL=E2,sc=c,**w)
    if k=='0':
        r,L=R((0,.085,-.032),(0,-.048,.056),(0,-.006,.0),(-.018,-.030,.040));l,M=G((0,.055,-.275),.028,(-.030,.070,-.315));L+=M
    if k in '68':
        r,L=R((0,.105,-.035),(0,-.073,.069),(0,-.028,.003),(-.020,-.040,.050));l,M=G((0,.045,-.215),.036,(-.036,.055,-.26));L+=M
    if k=='11':
        r,L=R((0,.0872,-.0254),(0,-.0955,.0925),(0,-.0510,.0290),(-.0195,-.0520,.0740),lev=6);l,M=G((0,.0014,-.262),.0245,(-.0265,.012,-.305));L+=M
    if k=='9':
        r,L=R((0,.065,-.030),(0,-.010,.017),(0,.028,-.040),(-.02,.010,-.01));l,M=G((0,-.030,-.212),.018,(-.018,.0,-.225),u=(0,1,0),R=(-1,0,0),a=25,phi=12,thp=TP);L+=M
    if k=='3':
        r,L=R((0,.047,-.070),(0,.004,.099),(.020,.012,.016),(-.020,.034,.062),lev=-3,a=24,idir=(-1,0,0),ind=(6,30,12,6));l,M=G((0,.027,-.310),.022,(-.024,.040,-.35));L+=M
    if k=='13':
        r,L=R((0,.065,-.03),(0,-.050,.080),(0,-.008,.022),(-.018,-.022,.060));l,M=G((0,.022,-.235),.026,(-.026,.035,-.28));L+=M
    if k=='4':
        r,L=R((0,.07,-.012),(0,-.090,.135),(0,-.050,.095),(-.022,-.055,.130),a=12);l,M=G((0,-.018,-.088),.02,(-.022,-.002,-.13));L+=M
    if k=='2':
        r,L=R((0,1,-.08),(0,-.107,-.028),(0,-.062,-.095),(-.02,-.070,-.05));l,M=G((0,-.110,-.184),.018,(-.016,-.075,-.20),u=(0,.95,.15),R=(-1,0,0),a=25,phi=8,thp=TP);L+=M
    if k=='10':
        r,L=R((0,.6,-.6),(0,-.080,.016),(0,-.057,-.051),(-.022,-.045,.005),a=10,lev=0);l,M=G((0,-.085,-.085),.03,(-.024,-.03,-.13),u=(0,1,0),R=(-1,0,0),a=25,phi=6,thp=TP);L+=M
    if k in ('1','12','7'):
        u,q,T,th={'1':((0,.075,-.028),(0,-.060,.037),(0,-.026,-.014),(-.016,-.006,.0)),'12':((0,.11,-.03),(0,-.071,.032),(0,-.034,-.018),(-.018,-.010,.0)),'7':((0,.09,-.02),(0,-.066,.026),(0,-.034,-.012),(-.018,-.010,.0))}[k]
        r,L=R(u,q,T,th,a=20);q2=np.array(q)+np.array([0,-.012,-.004]);l,M=left_guard(Two(S,hmesh(r)),q2,.03,(-.020,-.012,-.035),u=u,R=(-1,0,0),a=12,phi=4,EL=E2,thp=TP,sc=c);L+=M
    return r,l,L
def rowpic(k,Gs,B,extra=None):
    """one row: first person, from the left, from the right, from below"""
    look(k,Gs,f'g/_{k}.jpg',B=B,W_=580,H_=276);from PIL import Image
    im=Image.open(f'g/_{k}.jpg');w,h=290,276;o=Image.new('RGB',(580+290*4,276));o.paste(im.crop((0,0,580+580,276)),(0,0));o.paste(im.crop((0,276,290,552)),(1160,0));o.paste(im.crop((580,276,870,552)),(1450,0));os.remove(f'g/_{k}.jpg');return o
# knives: right, up, back, blade up, turned to the left, roll
KNB={0:[.13,-.115,-.40,.40,.95,-.1],1:[.13,-.115,-.40,.40,.95,-.1],2:[.12,-.115,-.38,.35,1.05,-.15],3:[.13,-.115,-.40,.30,.75,-1.25],4:[.13,-.115,-.40,.40,.95,-.1],5:[.13,-.115,-.40,.40,.95,-.1],6:[.14,-.12,-.42,.36,.95,-.1],7:[.13,-.115,-.40,.40,.95,-.1]}
KH={0:((0,.0,-.1),(0,.0,.061)),1:((0,.018,-.07),(0,.013,.060)),2:((0,.035,-.08),(0,.020,.045)),3:((0,-1,0),(0,.0014,.022)),4:((0,.01,-.1),(0,-.011,.067)),5:((0,.006,-.1),(0,.0,.060)),6:((0,.045,-.09),(0,.000,.018)),7:((0,.0,-.1),(0,.0,.058))}
def knife(kt,bv=(.10,.85,.50),phi=36,zz=.072,yy=-.030,th=None):
    k='k%d'%kt;S=sdf(k);B=KNB[kt];R=ry(B[4])@rx(B[3])@rz(B[5]);u,q=KH[kt];E=R.T@(np.array([.30,-.46,.06])-np.array(B[:3]))
    if kt==3:
        m=mesh(k);T=m.triangles;T=T[T[:,:,2].max(1)>.002];S=Sdf.__new__(Sdf);Sdf.build(S,trimesh.Trimesh(T.reshape(-1,3),np.arange(len(T)*3).reshape(-1,3),process=False),.002,.05);phi=8
    r=Grip(S,1,frame(u,R.T@np.array(bv,float),a=0,phi=phi),(0,yy,zz),q);L=[r.press(-r.b)];sp=(5,1,-4,-9) if kt==3 else (3,0,-3,-6)
    for i in range(4): L.append(r.close(i,spread=sp[i]))
    # the thumb lies on the side of the handle, along the blade
    un=nrm(u);T=np.array(q)+un*(.036 if kt==0 else .048)-r.b*.0+(-r.f+ (r.f@un)*un)*.014 if th is None else np.array(th)
    L.append(('th',round(r.thumb(T,p0=(30,-34,-70,0,18,20)),2)));L.append(('wr',round(r.wrist(E,bend=(-50,40),turn=(-34,24)),2)));return r,L
def kpic(kt,r):
    import hand
    B=KNB[kt];R=ry(B[4])@rx(B[3])@rz(B[5]);hand.VWS=[(R.T@np.array(d,float),R.T@np.array(up,float)) for d,up in (((0,-1,0),(0,0,-1)),((1,0,0),(0,1,0)),((0,0,-1),(0,1,0)),((-1,0,0),(0,1,0)),((0,1,0),(0,0,-1)))];im=rowpic('k%d'%kt,[(r,(.75,.62,.48))],B);hand.VWS=None;return im
if __name__=='__main__':
    for k in sys.argv[1:]:
        t=time.time()
        if k[0]=='k':
            r,L=knife(int(k[1:]));l=None;json.dump(dict(r=r.out(),l=None),open(f'g/{k}.json','w'));kpic(int(k[1:]),r).save(f'g/{k}.jpg',quality=88)
        else:
            r,l,L=make(k);Gs=[(r,(.75,.62,.48))]+([(l,(.50,.66,.72))] if l else []);json.dump(dict(r=r.out(),l=l.out() if l else None),open(f'g/{k}.json','w'));rowpic(k,Gs,VB[k]).save(f'g/{k}.jpg',quality=88)
        print(k,NAME.get(k,k),round(time.time()-t,1),'s',' '.join(str(x).replace('np.float64(','').replace(')','') for x in L));print('  R',r.stat(),[np.round(p).astype(int).tolist() for p in r.pose]);l and print('  L',l.stat(),[np.round(p).astype(int).tolist() for p in l.pose])
