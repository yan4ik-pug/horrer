from g3pic import *
import g3
def thread(r,S,i,c,p0=(-7,40,80,40),lim=((-22,14),(0,88),(10,104),(0,64)),k=1.):
    """finger i goes through a hole in the plane of the knife (x=0) with the middle c=(y,z)"""
    m=np.flatnonzero((GR==i)&(SA>-.002));c=np.array(c)
    def cross(v):
        s,C,_=axis(i,v);X=r.w(C*[r.side,1,1]);j=np.flatnonzero((X[:-1,0]>0)&(X[1:,0]<=0)&(s[:-1]>.02))
        if not len(j): q=np.abs(X[:,0]).argmin();return np.abs(X[:,0]).min()+np.hypot(*(X[q,1:]-c)),s[q]
        j=j[0];t=X[j,0]/(X[j,0]-X[j+1,0]);y=X[j]*(1-t)+X[j+1]*t;return np.hypot(*(y[1:]-c)),s[j]
    def E(v):
        X,n=fpts(i,tuple(v),m,r.side);d=S(r.w(X));pen=np.maximum(0,-d-.0008);e,_=cross(v);return (e/.003)**2*k+(pen**2).sum()*3e5/len(m)*60+sum((max(0,a-x)**2+max(0,x-b)**2)*.05 for x,(a,b) in zip(v,lim))+.04*((v[3]-.55*v[2])/20)**2+.02*((v[0]-p0[0])/8)**2
    best=None
    for st in (p0,(p0[0],60,60,30),(p0[0],25,95,50),(p0[0]-6,50,70,40),(p0[0]+6,50,90,45)):
        o=minimize(E,st,method='Nelder-Mead',options=dict(maxiter=400,xatol=.2,fatol=1e-4,initial_simplex=np.array([st]*5)+np.vstack([np.zeros(4),np.diag([6,12,14,10])])))
        if best is None or o.fun<best.fun: best=o
    r.pose[i]=[float(x) for x in best.x];return round(best.fun,2),round(cross(best.x)[0]*1000,1)
if __name__=='__main__':
    kt=2;f=.703;RC=(-.0367*f*1.0,.12*f);t=time.time()
    # the true middle of the ring from the mesh
    m=kmesh(2);V=m.vertices;q=V[(V[:,2]>.070)&(np.abs(V[:,1]-RC[0])<.025)];print('ring near',RC)
    ys,zs=np.meshgrid(np.linspace(-.045,.0,46),np.linspace(.06,.10,41),indexing='ij');S=ksdf(2);d=S(np.stack([0*ys.ravel(),ys.ravel(),zs.ravel()],1)).reshape(ys.shape);
    # the middle of the hole: the farthest point from the metal inside the ring
    k=(np.hypot(ys-RC[0],zs-RC[1])<.012);j=np.argmax(np.where(k,d,-1));RC=(ys.ravel()[j],zs.ravel()[j]);print('middle of the ring',RC,'radius',d.ravel()[j])
    cfg={};g=[(kt,th,phi,zz,sl,cfg) for th in (76,90) for phi in (24,31,38) for zz in (.072,.080) for sl in (-.029,-.024,-.019)];O=search(kt,cfg,g)
    for o in O[:6]: print(round(o[0],2),[round(x,3) for x in o[1]],'cw',o[4],'palm',o[5],[[int(round(x)) for x in p] for p in o[2]['pose'][:4]],o[3])
    json.dump(O[:12],open(K+'s_2.json','w'));print(round(time.time()-t,1));L=[]
    for o in O[:3]:
        r,e=thumbs(2,o[2],sys.argv[1] if len(sys.argv)>1 else 'hammer');print(thread(r,S,3,RC),r.pose[3]);L.append(draw(2,[r],B0[2],label=str([round(x,3) for x in o[1]])))
    sheet(L,K+'../qk/_p2.jpg');print(round(time.time()-t,1))
