"""High model -> one light skin: union by voxels, only what is seen, fewer triangles, unwrap, lighter copies, bone weights."""
import numpy as np,time,sys,cloth,xatlas,fast_simplification as fs
from sdf import *;from body import *;from body import _u,_f;import boots as B
sys.path.insert(0,'../sk')
from rv import scene,hemi,frame
from shirt import arms
from scipy.spatial import cKDTree
SS=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
def solidify(v,F,th=.007):
    n=vnorm(v,F);bd=cloth.topo(F)[3];w=v-n*th;m=len(v)
    # keep the winding of the border strip
    E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);k=np.sort(E,1);key=k[:,0]*m+k[:,1];u,c=np.unique(key,return_counts=True);b=E[np.isin(key,u[c==1])];S=np.concatenate([np.stack([b[:,1],b[:,0],b[:,0]+m],1),np.stack([b[:,1],b[:,0]+m,b[:,1]+m],1)]);return np.concatenate([v,w]).astype(f32),np.concatenate([F,F[:,::-1]+m,S])
def vis(V,F,P,N,n=40,far=3.):
    sc=scene(V,F);T,B_=frame(N);o=(P+N*6e-4).astype(f32);h=np.zeros(len(P));rng=np.random.default_rng(2);r=rng.random(len(P))*6.283;c,s=np.cos(r),np.sin(r)
    for d in hemi(n): x=d[0]*c-d[1]*s;y=d[0]*s+d[1]*c;h+=sc.run(o,(T*x[:,None]+B_*y[:,None]+N*d[2]).astype(f32),np.full(len(P),far,f32),query='OCCLUDED')==-1
    return h/n
def fnorm(V,F): n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);l=np.linalg.norm(n,axis=1,keepdims=True);return n/np.maximum(l,1e-12),l[:,0]/2
def comps(V,F):
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
    e=cloth.topo(F)[0];c,l=connected_components(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(V),)*2),directed=False);return l
# more triangles where people look: the head and the hands are blown up before the simplification
Y0,Y1,KH=1.50,1.56,1.55;Z0,Z1,KZ=-.33,-.39,1.9
_y=np.linspace(-.2,2.2,2401);_s=1+(KH-1)*SS(Y0,Y1,_y);_G=np.cumsum(_s)*(_y[1]-_y[0]);_G-=np.interp(0,_y,_G);_z=np.linspace(-1,1,2001);_t=1+(KZ-1)*SS(-Z0,-Z1,-_z);_H=np.cumsum(_t)*(_z[1]-_z[0]);_H-=np.interp(0,_z,_H)
def warp(V):
    s=np.interp(V[:,1],_y,_s);W=np.stack([V[:,0]*s,np.interp(V[:,1],_y,_G),V[:,2]*s],1);z=W[:,2];hand=V[:,1]<1.35;t=np.where(hand,np.interp(z,_z,_t),1);return np.stack([W[:,0]*t,1.15+(W[:,1]-1.15)*t,np.where(hand,np.interp(z,_z,_H),z)],1)
def unwarp(W):
    hand=W[:,1]<1.42;z=np.where(hand,np.interp(W[:,2],_H,_z),W[:,2]);t=np.where(hand,np.interp(z,_z,_t),1);x=W[:,0]/t;Y=1.15+(W[:,1]-1.15)/t;y=np.interp(Y,_G,_y);s=np.interp(y,_y,_s);return np.stack([x/s,y,z/s],1)
def segs(V,F):
    """pieces for the unwrap: front and back halves of the limbs, the head, the trunk"""
    n,a=fnorm(V,F);c=V[F].mean(1);wa,wf,t,an,s=arms(c);x,y,z=c.T;L=np.zeros(len(F),int);arm=(wa>.5)&(y>1.02)&(y<1.5);side=(np.abs(an)<np.pi/2);hand=arm&(t>UA+FA*.93)
    L[:]=np.where(n[:,2]<0,1,2) # trunk
    # the trunk splits at its sides, not by the wrinkles
    tr=~arm;L=np.where(z<.0+.0*y,1,2);head=y>1.555;L[head]=np.where(z<.012,3,4)[head]
    from pants import legax,legz
    leg=(y<.835)&~arm;sx=np.sign(x);L[leg]=(np.where(z<legz(y),5,6)+2*(sx>0))[leg];foot=(y<.115)&~arm
    q=np.where((sx>0)[:,None],B.loc(c.astype(f32),1),B.loc(c.astype(f32),-1));bot=(n[:,1]<-.75)&(y<.03);L[foot]=(np.where(q[:,0]<0,9,10)+3*(sx>0))[foot];L[foot&bot]=(11+3*(sx>0))[foot&bot]
    L[arm]=(np.where(side,15,16)+2*(wf>.5)+6*(s>0))[arm];L[hand]=(np.where(side,19,20)+6*(s>0))[hand];return L
WT={3:1.75,4:1.25,1:1.12,2:1.0,19:1.35,20:1.35,25:1.35,26:1.35,11:.35,14:.35,5:.92,6:.86,7:.92,8:.86}
def smoothlab(V,F,L,it=6):
    """islands of one or two triangles join their neighbours"""
    e,b,be,bd=cloth.topo(F);m=len(V);E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);k=np.sort(E,1);k=k[:,0]*m+k[:,1];o=np.argsort(k,kind='stable');f=np.tile(np.arange(len(F)),3)[o];k=k[o];s=np.flatnonzero(k[1:]==k[:-1]);A=np.concatenate([f[s],f[s+1]]);Bb=np.concatenate([f[s+1],f[s]])
    for _ in range(it):
        K=L.max()+1;H=np.zeros((len(F),K),np.int16);np.add.at(H,(A,L[Bb]),1);H[np.arange(len(F)),L]+=1;L=np.where(H.max(1)>H[np.arange(len(F)),L],H.argmax(1),L)
    return L
def decimate(V,F,UV,n):
    """Blender's collapse with the picture coordinates kept; UV per corner"""
    import bpy
    me=bpy.data.meshes.new('m');me.from_pydata(V.tolist(),[],F.tolist());me.update();ul=me.uv_layers.new(name='u');ul.data.foreach_set('uv',UV.reshape(-1).astype(np.float32));ob=bpy.data.objects.new('m',me);bpy.context.collection.objects.link(ob);md=ob.modifiers.new('d','DECIMATE');md.ratio=n/len(F);md.use_collapse_triangulate=True;dg=bpy.context.evaluated_depsgraph_get();e=ob.evaluated_get(dg);m2=e.to_mesh();m2.calc_loop_triangles()
    x=np.empty(len(m2.vertices)*3,np.float32);m2.vertices.foreach_get('co',x);t=np.empty(len(m2.loop_triangles)*3,np.int32);m2.loop_triangles.foreach_get('vertices',t);l=np.empty(len(m2.loop_triangles)*3,np.int32);m2.loop_triangles.foreach_get('loops',l);u=np.empty(len(m2.loops)*2,np.float32);m2.uv_layers[0].data.foreach_get('uv',u);e.to_mesh_clear();bpy.data.objects.remove(ob);bpy.data.meshes.remove(me);return x.reshape(-1,3),t.reshape(-1,3).astype(np.int64),u.reshape(-1,2)[l].reshape(-1,3,2)
def clean(P,G,lim=.05,small=12):
    """drop what sits deep in the gaps, then crumbs"""
    fn,a=fnorm(P,G);v=np.zeros(len(G))
    for w in ((1/3,1/3,1/3),(.7,.15,.15),(.15,.7,.15),(.15,.15,.7)): v=np.maximum(v,vis(P,G,(P[G]*np.array(w)[None,:,None]).sum(1),fn,64))
    k=v>lim;G=G[k];l=comps(P,G);c=np.bincount(l[G[:,0]],minlength=l.max()+1);G=G[c[l[G[:,0]]]>=small];u,j=np.unique(G,return_inverse=True);return P[u],j.reshape(-1,3)
def pack(P,G,UV3,ch,w,R=1024,pad=2):
    """own packing of ready charts: every chart is turned to its smallest box and placed by its real outline"""
    import cv2,math
    n=ch.max()+1;C=[]
    for c in range(n):
        f=np.flatnonzero(ch==c);u=UV3[f].reshape(-1,2)*w[c];r=cv2.minAreaRect(u.astype(f32));an=np.radians(r[2]);m=np.array([[np.cos(an),np.sin(an)],[-np.sin(an),np.cos(an)]]);q=u@m.T;q-=q.min(0)
        if q[:,0].max()>q[:,1].max(): q=np.stack([q[:,1],q[:,0].max()-q[:,0]],1)
        C.append((f,q.reshape(-1,3,2)))
    o=sorted(range(n),key=lambda c:-(C[c][1].reshape(-1,2).max(0).prod()**.5+C[c][1].reshape(-1,2).max()))
    def go(t,D=2):
        """D - dots of the picture per cell of the search grid"""
        H=R//D;occ=np.zeros((H,H),np.uint8);out=[None]*n
        for c in o:
            q=C[c][1]*t;best=None
            for k in range(4 if len(C[c][0])>1 else 1):
                p=q
                for _ in range(k): p=np.stack([p[...,1],-p[...,0]],-1)
                p=p-p.reshape(-1,2).min(0);wh=p.reshape(-1,2).max(0);W_,H_=int(math.ceil((wh[0]+2*pad)/D))+1,int(math.ceil((wh[1]+2*pad)/D))+1
                if W_>H or H_>H: continue
                ms=np.zeros((H_*4,W_*4),np.uint8);cv2.fillPoly(ms,[x for x in np.round((p+pad)/D*4).astype(np.int32)],1);
                for x in np.round((p+pad)/D*4).astype(np.int32): pass
                ms=cv2.dilate(ms,np.ones((int(pad*4/D)*2+1,)*2,np.uint8));ms=cv2.resize(ms,(W_,H_),interpolation=cv2.INTER_AREA) if 0 else ms.reshape(H_,4,W_,4).max((1,3))
                r=cv2.matchTemplate(occ.astype(f32),ms.astype(f32),cv2.TM_CCORR);y,x=np.nonzero(r<.5)
                if not len(y): continue
                sc=np.maximum(x+W_,y+H_)*40+x+y;i=sc.argmin()
                if best is None or sc[i]<best[0]: best=(sc[i],x[i],y[i],ms,p)
            if best is None: return None
            _,x,y,ms,p=best;occ[y:y+ms.shape[0],x:x+ms.shape[1]]|=ms;out[c]=p+pad+np.array([x,y])*D
        return out
    ar2=lambda q:np.abs((q[:,1,0]-q[:,0,0])*(q[:,2,1]-q[:,0,1])-(q[:,1,1]-q[:,0,1])*(q[:,2,0]-q[:,0,0])).sum()/2;A=sum(ar2(q) for f,q in C);t=math.sqrt(.72/A)*R;st=.965;res=None
    while res is None: res=go(t);t*=st
    print('texels per metre %.0f'%(t/st));UV=np.zeros((len(G),3,2),f32)
    for (f,_),p in zip(C,res): UV[f]=p/R
    return UV
def charts(meshes):
    at=xatlas.Atlas()
    for v,f,n in meshes: at.add_mesh(v,f,n)
    co=xatlas.ChartOptions();co.max_cost=18.;co.normal_deviation_weight=.7;co.roundness_weight=.02;co.straightness_weight=3;co.normal_seam_weight=.4;co.max_iterations=3;po=xatlas.PackOptions();po.resolution=0;po.padding=0;po.rotate_charts=False;po.bruteForce=False;po.texels_per_unit=1000;at.generate(co,po);return at
def skin(HV,HF,HI,HN,HG,vox,log):
    Vs=[];Fs=[];n=0
    for i,nm in enumerate(HN):
        if nm.startswith('lace') or nm.startswith('x_'): continue
        f=HF[HI==i];u,j=np.unique(f,return_inverse=True);v=HV[u];f=j.reshape(-1,3)
        if nm in ('pants','shirt') or HG[i]=='c': v,f=solidify(v,f)
        Vs.append(v);Fs.append(f+n);n+=len(v)
    V,F=cloth.remesh(np.concatenate(Vs),np.concatenate(Fs),vox);log('voxels',len(V),len(F))
    fn,a=fnorm(V,F);c=V[F].mean(1);k=vis(V,F,c,fn,36)>.02
    # close pinholes in the choice, then only big pieces
    vv=np.zeros(len(V));cn=np.zeros(len(V))
    for i in range(3): np.add.at(vv,F[:,i],k);np.add.at(cn,F[:,i],1)
    k|=(vv/np.maximum(cn,1))[F].mean(1)>.45;F=F[k];u,j=np.unique(F,return_inverse=True);V=V[u];F=j.reshape(-1,3);l=comps(V,F);c=np.bincount(l);k=c[l[F[:,0]]]>150;F=F[k];u,j=np.unique(F,return_inverse=True);V=V[u];F=j.reshape(-1,3);log('seen',len(V),len(F))
    return V,F
def build(name,n0=12000,n1=3400,n2=1500,vox=.0046,verb=True):
    import os;t0=time.time();log=lambda *a:verb and print('%5.1f'%(time.time()-t0),*a,flush=True);z=np.load(f'hi_{name}.npz');HV,HF,HI,HN,HG=z['V'],z['F'],z['I'],z['names'],z['grp']
    sf=f'sn_{name}.npz'
    if os.path.exists(sf) and os.path.getmtime(sf)>os.path.getmtime(f'hi_{name}.npz'): q=np.load(sf);V,F=q['V'],q['F']
    else: V,F=skin(HV,HF,HI,HN,HG,vox,log);np.savez(sf,V=V,F=F)
    W=warp(V);P,G=fs.simplify(W.astype(f32),F.astype(np.uint32),target_count=n0,agg=3);P=unwarp(P).astype(f32);G=G.astype(np.int64);fn,a=fnorm(P,G);G=G[a>1e-9];P,G=clean(P,G);log('light',len(P),len(G))
    L=smoothlab(P,G,segs(P,G));mp=[];VN=vnorm(P,G);ms=[]
    for q in np.unique(L):
        f=G[L==q];u,j=np.unique(f,return_inverse=True);ms.append(((P[u]*WT.get(q,1.)).astype(f32),j.reshape(-1,3).astype(np.uint32),VN[u].astype(f32)));mp.append((u,np.flatnonzero(L==q)))
    at=charts(ms);UV=np.zeros((len(G),3,2),f32);nc=at.chart_count
    for i,(u,fi) in enumerate(mp): vm,ff,uv=at[i];UV[fi]=(uv*np.array([at.width,at.height])/1000)[ff.astype(int)]
    # charts: triangles joined over edges with the same picture places; less room for what is hardly seen
    key=np.concatenate([G.reshape(-1,1),np.round(UV.reshape(-1,2)*4000).astype(np.int64)],1);inv=np.unique(key,axis=0,return_inverse=True)[1].reshape(-1,3);ch=comps(np.zeros((inv.max()+1,3)),inv)[inv[:,0]];ch=np.unique(ch,return_inverse=True)[1];fn,ar=fnorm(P,G);sv=vis(P,G,P[G].mean(1),fn,64);sv=np.bincount(ch,sv*ar)/np.bincount(ch,ar);w=np.clip(.30+sv*1.75,.42,1.);UV=pack(P,G,UV,ch,w)
    # each triangle must keep its corners in order
    chk=np.concatenate([mp[i][0][at[i][0][at[i][1].astype(int)]] for i in range(len(mp))]);o=np.concatenate([m[1] for m in mp]);log('unwrap charts',nc,ch.max()+1,'order ok',bool((chk==G[o]).all()))
    lods=[(P,G,UV)];p,g,uv=P,G,UV
    for k in (n1,n2): p,g,uv=decimate(P,G,UV,k);lods.append((p,g,uv));log('lod',len(p),len(g))
    out={}
    for i,(p,g,uv) in enumerate(lods):
        # split corners by picture place, smooth normals stay common
        N=vnorm(p,g);key=np.concatenate([g.reshape(-1,1),np.round(uv.reshape(-1,2)*8192).astype(np.int64)],1);uq,fi,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);v=g.reshape(-1)[fi];out[f'P{i}']=p[v].astype(f32);out[f'N{i}']=N[v].astype(f32);out[f'U{i}']=uv.reshape(-1,2)[fi].astype(f32);out[f'F{i}']=inv.reshape(-1,3).astype(np.int32)
    # which part a corner belongs to
    kd=cKDTree(HV);lab=np.zeros(len(HV),np.int16);lab[HF[:,0]]=HI;lab[HF[:,1]]=HI;lab[HF[:,2]]=HI
    for i in range(3): out[f'L{i}']=lab[kd.query(out[f'P{i}'],workers=-1)[1]]
    np.savez(f'lo_{name}.npz',**out,names=HN);log('done',[len(out[f'P{i}']) for i in range(3)],[len(out[f'F{i}']) for i in range(3)])
def look(name,out,l=0,views=(0,90,180,270),px=430,flat=False,charts=False):
    from rv import show
    z=np.load(f'lo_{name}.npz');P,F,U,N=z[f'P{l}'],z[f'F{l}'],z[f'U{l}'],z[f'N{l}'];c=(.45,.42,.38)
    if charts: lb=comps(P,F);r=np.random.default_rng(1).random((lb.max()+1,3))*.6+.25;c=r[lb]
    if flat: P=P[F].reshape(-1,3);F=np.arange(len(P)).reshape(-1,3);N=None;c=np.asarray(c);c=c if c.ndim==1 else c
    return show([(P,F,c,N)],out,views=views,px=px,ao=8)
if __name__=='__main__':
    for n in sys.argv[1:]:
        if n!='-v': build(n)
    if '-v' in sys.argv:
        from PIL import Image
        n=sys.argv[1];look(n,'l0.jpg',0,views=(0,90,180),px=330);look(n,'l0f.jpg',0,views=(0,),px=330,flat=True);look(n,'l1.jpg',1,views=(0,),px=330);look(n,'l2.jpg',2,views=(0,),px=330);look(n,'l3.jpg',0,views=(0,180),px=330,charts=True)
        A=[Image.open(f'{k}.jpg') for k in ('l0','l0f','l1','l2','l3')];im=Image.new('RGB',(sum(a.width for a in A),max(a.height for a in A)));x=0
        for a in A: im.paste(a,(x,0));x+=a.width
        im.save('l.jpg',quality=88);print(im.size)
