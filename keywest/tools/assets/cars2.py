"""Решта транспорту: одна сітка, колеса знаходимо як окремі острівці."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import cars;from cars import *
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
def comps(m):
    _,b=np.unique(np.round(m['p']*1000),axis=0,return_inverse=True);b=b.reshape(-1);t=b[m['i']];n=b.max()+1;g=coo_matrix((np.ones(len(t)*2),(np.r_[t[:,0],t[:,1]],np.r_[t[:,1],t[:,2]])),shape=(n,n));return connected_components(g,False)[1][t[:,0]]
def sub(m,sel):return used({**m,'i':m['i'][sel]})
def split(L,rmin,rmax,wmax,moto=False,ex=1.03):
    """вирізати колеса з L['det']"""
    m=cat(L['det']);c=comps(m);T=m['p'][m['i']];n=c.max()+1;lo=np.full((n,3),1e9);hi=-lo
    for k in range(3):np.minimum.at(lo,c,T[:,k]);np.maximum.at(hi,c,T[:,k])
    y0=m['p'][:,1].min();s=hi-lo;W=[]
    for i in np.argsort(-s[:,1]):
        r=s[i,1]/2
        if lo[i,1]<y0+.06*max(1,rmax) and rmin<r<rmax and abs(s[i,2]/s[i,1]-1)<.12 and s[i,0]<wmax:
            q=(lo[i]+hi[i])/2
            if not any(np.hypot(*(q-w[0])[1:])<.35*r and (moto or abs(q[0]-w[0][0])<wmax) for w in W):W.append([q,r,s[i,0]])
    a=np.full(len(c),-1);cc=(lo+hi)/2
    for k,(q,r,w) in enumerate(W):
        far=np.maximum(np.hypot(lo[:,1]-q[1],lo[:,2]-q[2]),np.hypot(hi[:,1]-q[1],hi[:,2]-q[2]));ins=(np.maximum(abs(hi[:,1]-q[1]),abs(lo[:,1]-q[1]))<r*ex)&(np.maximum(abs(hi[:,2]-q[2]),abs(lo[:,2]-q[2]))<r*ex)&(abs(cc[:,0]-q[0])<max(w*.75,.05))&(s[:,0]<max(w*1.4,.1));a[ins[c]]=k
    L['det']=[sub(m,a<0)];return [(q,sub(m,a==k)) for k,(q,r,w) in enumerate(W)]
def load(f,names,M,A,sz=256,big={},skip=None,col=None,glassy='glass'):
    G=Glb(f'{SRC}/{f}.glb');L=dict(paint=[],det=[],glass=[]);G.k=0
    for i,n in enumerate(G.N):
        if 'mesh' not in n:continue
        up=[];q=i
        while q is not None:up.append(G.N[q].get('name',''));q=G.par.get(q)
        if names and not any(u==names for u in up):continue
        if skip and any(re.search(skip,u,re.I) for u in up[:3]):continue
        for d in geo(G,i,M):
            mt=G.j['materials'][d['mat']];nm=mt['name'];d=inuv(d);s=big.get(nm,sz);r=tiles(G,d['mat'],A,s,s,f+nm);q=put(d,r,ao(G,d['mat'],d['uv'])*.6+.4);L['glass' if re.search(glassy,nm,re.I) and mt.get('alphaMode')=='BLEND' else 'det'].append(q)
    return L
def norm(L,length,axis=None,flip=False,yaw=False):
    """довша вісь -> z, розмір у метри"""
    P=np.concatenate([d['p'] for g in L.values() for d in g]);a=min(np.arange(0,np.pi/2,np.pi/360),key=lambda a:np.prod(np.ptp(P@ry(a)[:3,:3].T,axis=0)[[0,2]])) if yaw else 0;Y=ry(a);P=P@Y[:3,:3].T;s=P.max(0)-P.min(0);M=np.eye(4)
    if (axis or ('x' if s[0]>s[2] else 'z'))=='x':M=ry(np.pi/2)
    if flip:M=ry(np.pi)@M
    P=P@M[:3,:3].T;M=M@Y;s=P.max(0)-P.min(0);k=length/s[2];o=(P.max(0)+P.min(0))/2;o[1]=P[:,1].min()
    for g in L.values():
        for d in g:d['p']=(d['p']@M[:3,:3].T-o)*k;d['n']=d['n']@M[:3,:3].T
if __name__=='__main__':
    A=Atlas((2048,4096),0);cr=lambda f:json.load(open(f'{SRC}/{f}.json'))
    C='8ff2a13f';G=Glb(f'{SRC}/{C}.glb');big={n:512 for n in('ambulance','citybus','firetruck','garbagetruck_tex','schoolbus_tex','towtruck','postvan','cervicetruck_tex')}
    for k,nm,l,fl in(('bus','citybus',11.2,1),('fire','fire_truck',8.6,0),('truck2','garbage_truck',8.2,1),('school','school_bus',9.6,0),('van2','postvan',4.9,1),('tow','towtruck',7,0),('service','rdservtruck',5.6,1)):
        L=load(C,nm,np.eye(4),A,128,big)
        if not L['det']:print('нема вузла',nm,{G.N[c]['name'] for c in G.N[2]['children']});continue
        norm(L,l,flip=bool(fl),yaw=True);w=split(L,.28,.62,.75);finish(k,L,w,(0,8000,900),dict(a=1),cr(C))
    for k,f,l,fl,sk in(('moto1','a3855791',2.35,0,None),('moto2','bdb34382',2.3,1,None),('moto3','3009c80e:dirt_bike red',2.1,1,None),('moto4','5bb654ae',2.1,0,None)):
        f,_,nd=f.partition(':');L=load(f,nd or None,np.eye(4),A,512 if k!='moto4' else 32,{},sk);norm(L,l,flip=bool(fl));w=split(L,.2,.45,.35,True) if k!='moto2' else [];finish(k,L,w,(0,9000,300),dict(a=1,moto=1),cr(f))
    A.im.save(f'{OUT}/a1.webp',quality=84,method=6);A.orm.save(f'{OUT}/o1.webp',quality=80,method=6);A.im.save(f'{OUT}/a1.png');json.dump(cars.CR,open(f'{OUT}/credits1.json','w'),ensure_ascii=False);print(A.y+A.h)
