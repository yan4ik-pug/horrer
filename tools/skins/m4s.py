"""«Тиша»: the carbine with its own modelled silencer, in the coordinates of the m4 model"""
import numpy as np,wlib
_l=wlib.load
def lathe(prof,n=40):
    """surface of revolution around x: prof = [(x,r)...] with hard edges between the points given twice"""
    P=[];N=[];I=[]
    for (x0,r0),(x1,r1) in zip(prof,prof[1:]):
        if abs(x0-x1)<1e-9 and abs(r0-r1)<1e-9: continue
        d=np.array([x1-x0,r1-r0]);l=np.hypot(*d);nx,nr=d[1]/l*-1*-1,0;nn=np.array([-(r1-r0)/l,(x1-x0)/l]);nn=nn if nn[1]>0 or (abs(nn[1])<1e-9) else -nn;o=len(P)
        for i in range(n+1):
            t=i/n*2*np.pi;c,s=np.cos(t),np.sin(t)
            for x,r in ((x0,r0),(x1,r1)): P.append((x,r*c,r*s));N.append((nn[0],nn[1]*c,nn[1]*s))
        for i in range(n): a=o+i*2;I+=[(a,a+1,a+3),(a,a+3,a+2)]
    return np.array(P,float),np.array(N,float),np.array(I)
def load(k):
    if k!='m4s': return _l(k)
    m=_l('m4');raw,rN,I=m['raw'],m['rawN'],m['I'];u=np.unique(I);lo=raw[u].min(0);hi=raw[u].max(0);s=1.2/(hi[0]-lo[0])   # game units per raw unit
    # the middle of the barrel in the raw model: vertices close to the muzzle
    q=u[raw[u][:,0]<lo[0]+.03/s];cy=(raw[q][:,1].min()+raw[q][:,1].max())/2;cz=(raw[q][:,2].min()+raw[q][:,2].max())/2
    # profile in game units from the muzzle end (x=0) to the back (.30): caps, bore, shallow grooves
    R=.0285;pr=[(.012,.0065),(.0,.0085),(.0,.021),(.004,.0262),(.022,.0262),(.022,.0245),(.026,.0245),(.026,R),(.030,R+.0008)]
    x=.030;pr+=[(.075,R+.0008)]
    for g in (.075,.155,.235): pr+=[(g,R+.0008),(g+.0015,R-.0014),(g+.0055,R-.0014),(g+.007,R+.0008)]
    pr+=[(.262,R+.0008),(.265,R-.0004),(.265,.0255),(.271,.0255),(.271,.0275),(.288,.0275),(.292,.0245),(.300,.0245),(.300,.0125)]
    P,N,J=lathe(pr,44);x0=(lo[0]*s-.26)/s;P=np.stack([P[:,0]/s+x0,P[:,1]/s+cy,P[:,2]/s+cz],1)
    o=len(raw);raw=np.vstack([raw,P]);rN=np.vstack([rN,N]);I=np.vstack([I,J+o])
    # the front of the silencer looks to -x in the raw model as the muzzle does
    sg=-1;Q=np.stack([raw[:,0]*sg,raw[:,1],raw[:,2]*sg],1);NN=np.stack([rN[:,0]*sg,rN[:,1],rN[:,2]*sg],1);u=np.unique(I);lo=Q[u].min(0);hi=Q[u].max(0);L=hi[0]-lo[0];Q=(Q-np.array([lo[0],lo[1],(lo[2]+hi[2])/2]))/L
    print('m4s length ratio',L*s,'dy',None);return dict(k=k,P=Q,N=NN,U=np.zeros((len(Q),2)),I=I,mi=np.zeros(len(I),int),T=[None],size=(hi-lo)/L,raw=raw,rawN=rN)
if __name__=='__main__':
    m=load('m4s');cl,nc=wlib.comps(m['P'],m['I']);P,I=m['P'],m['I'];ar=np.linalg.norm(np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]),axis=1)/2;A=np.bincount(cl,ar,nc);rk=np.argsort(-A)
    for i,c in enumerate(rk[:24]): q=P[I[cl==c]].reshape(-1,3);print(i,round(A[c]/A.sum()*100,1),q.min(0).round(3),q.max(0).round(3))
