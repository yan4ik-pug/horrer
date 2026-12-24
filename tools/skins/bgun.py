"""low models of the guns for the bots: few triangles, colours of the painted default gun baked per face"""
import numpy as np,json,base64,sys,fast_simplification as fs,trimesh
from PIL import Image
from scipy.spatial import cKDTree
TH={'usp':.11,'r870':.07,'plz':.085,'gdk':.09,'srn':.07,'obr':.08,'jlo':.10,'sps':.06,'srj':.075,'trn':.12,'isk':.14,'rys':.06}
MN={'plz':.7,'gdk':.7,'srn':.7,'obr':.7,'jlo':.6,'trn':.6,'isk':.6,'srj':.8}
BX_={'rys':(.38,.54,.030,.076,.0003),'gdk':(.30,.41,.045,.090,.0004)}
def go(k,nf):
    lo_=None
    if k=='asn':
        import hawk;m_=hawk.hawk_lo();lv,lf,lg=m_.get()
        for g_ in np.unique(lg):
            q_=lg==g_;a_=lv[lf[q_]]-lv[lf[q_]].reshape(-1,3).mean(0)
            if np.einsum('ij,ij->i',a_[:,0],np.cross(a_[:,1],a_[:,2])).sum()<0: lf[q_]=lf[q_][:,::-1]
        lo_=(lv,lf)
    z=np.load(f'geo_{k}.npz');P=z['P'].astype(np.float64);U=z['uv'];F=z['F'].astype(np.int64);im=np.asarray(Image.open(f'o/{k}.jpg').convert('RGB').resize((512,512),Image.LANCZOS)).astype(np.float32)/255
    mn=P.min(0);L=(P.max(0)-mn).max();Q=(P-mn)/L
    # weld, drop tiny loose parts, simplify
    q=np.round(Q/2e-4).astype(np.int64);_,f,inv=np.unique(q,axis=0,return_index=True,return_inverse=True);inv=inv.reshape(-1);V=Q[f];T=inv[F];T=T[(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2])]
    m=trimesh.Trimesh(V,T,process=False);cc=trimesh.graph.connected_components(m.face_adjacency,nodes=np.arange(len(T)));keep=np.zeros(len(T),bool)
    for c in cc:
        e=V[T[c]].reshape(-1,3);d=np.sort(np.ptp(e,axis=0))[::-1]
        if d[0]>TH.get(k,.05) or d[0]*d[1]>TH.get(k,.05)*.024: keep[c]=True
        # small parts that carry something bigger (rings of a scope) stay as well
        elif k in BX_ and d[0]*d[1]>BX_[k][4] and (lambda a_,b_:a_[0]>BX_[k][0] and b_[0]<BX_[k][1] and a_[1]>BX_[k][2] and b_[1]<BX_[k][3])(e.min(0)*L+mn,e.max(0)*L+mn): keep[c]=True
    # every loose part gets its own budget, so thin tubes and sights do not collapse
    L_=[c for c in cc if keep[c[0]]];tri=V[T];A=np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1)/2;wt=np.array([(A[c].sum())**.6 for c in L_]);wt/=wt.sum();VV=[];FF=[];o=0
    for c,w_ in zip(L_,wt):
        t=T[c];u,i2=np.unique(t,return_inverse=True);v=V[u];t=i2.reshape(-1,3);e=np.sort(np.ptp(v,axis=0))[::-1];mn_=int((44 if e[0]>.25 else 30 if e[0]>.1 else 16)*MN.get(k,1))
        n_=max(mn_,int(nf*w_))
        if len(t)>n_:
            q=fs.simplify(v.astype(np.float32),t.astype(np.int32),target_count=n_,agg=3)
            # a collapsed part loses its thickness: keep more faces then
            k_=n_
            while k_<len(t) and (np.sort(np.ptp(q[0],axis=0))[0]<.72*np.sort(np.ptp(v,axis=0))[0] or np.sort(np.ptp(q[0],axis=0))[1]<.8*np.sort(np.ptp(v,axis=0))[1]): k_=int(k_*1.5)+2;q=fs.simplify(v.astype(np.float32),t.astype(np.int32),target_count=min(k_,len(t)-1),agg=2)
            v,t=q
        VV.append(np.asarray(v,np.float64));FF.append(np.asarray(t)+o);o+=len(v)
    v2=np.vstack(VV);f2=np.vstack(FF)
    if lo_ is not None: v2=(lo_[0]-mn)/L;f2=lo_[1]
    a=v2[f2];n=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]);ar=np.linalg.norm(n,axis=1);ok=ar>1e-7;f2=f2[ok];a=a[ok];n=n[ok]/ar[ok][:,None];ar=ar[ok]
    # dense coloured samples of the real gun
    g=trimesh.Trimesh(Q,F,process=False);rs=np.random.default_rng(3);S,fi=trimesh.sample.sample_surface(g,120000,seed=3);b=trimesh.triangles.points_to_barycentric(Q[F[fi]],S);uv=(U[F[fi]]*b[:,:,None]).sum(1);h,w=im.shape[:2];C=im[np.clip((uv[:,1]*h).astype(int),0,h-1),np.clip((uv[:,0]*w).astype(int),0,w-1)];SN=g.face_normals[fi]
    tr=cKDTree(np.hstack([S,SN*.02]));col=np.zeros((len(f2),3),np.float32)
    bw=rs.dirichlet([1,1,1],12)
    for i in range(len(f2)):
        p=bw@a[i];_,j=tr.query(np.hstack([p,np.repeat(n[i][None]*.02,12,0)]),k=4);c=C[j.reshape(-1)];col[i]=np.sqrt((c**2).mean(0))
    # shared corners when the faces look alike
    ps=np.round(v2*65535).astype(np.int64);key={};PO=[];NO=[];CO=[];IX=[]
    for i in range(len(f2)):
        for c in range(3):
            vi=f2[i,c];lst=key.setdefault(vi,[]);hit=-1
            for q_ in lst:
                if np.dot(NO[q_]/np.linalg.norm(NO[q_]),n[i])>.78 and np.abs(CO[q_][0]/CO[q_][1]-col[i]).max()<.07: hit=q_;break
            if hit<0: hit=len(PO);PO.append(v2[vi]);NO.append(n[i]*ar[i]);CO.append([col[i]*ar[i],ar[i]]);lst.append(hit)
            else: NO[hit]=NO[hit]+n[i]*ar[i];CO[hit]=[CO[hit][0]+col[i]*ar[i],CO[hit][1]+ar[i]]
            IX.append(hit)
    PO=np.array(PO);NO=np.array(NO);NO/=np.linalg.norm(NO,axis=1,keepdims=True);CO=np.array([c[0]/c[1] for c in CO])
    e=lambda x:base64.b64encode(x.tobytes()).decode();d=dict(mn=[round(float(x),5) for x in mn],mx=[round(float(x),5) for x in P.max(0)],sc=round(float(L),6),p=e(np.round(np.clip(PO,0,1)*65535).astype(np.uint16)),n=e(np.round(NO*127).astype(np.int8)),c=e(np.round(np.clip(CO,0,1)*255).astype(np.uint8)),i=e(np.array(IX,np.uint16)));print(k,len(f2),'tris',len(PO),'verts',sum(len(d[q]) for q in 'pnci')//1024,'KB',flush=True);return d
if __name__=='__main__':
    N=dict(ak=800,m4=800,m4s=800,awp=800,aug=850,p90=750,tpm=700,xm=700,r870=600,g17=400,usp=500,de=420,asn=850)
    out=sys.argv[1];json.dump({k:go(k,N[k]) for k in sys.argv[2:]},open(out,'w'))
