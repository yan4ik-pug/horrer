"""Charts of the glove: back with the fingers, thumb, palm, inside of the cuff. The backs of the two hands have places of their own, the palm is common."""
import numpy as np,sys,time,bpy
sys.path.insert(0,'../ag')
import low as LW
from sdf import vnorm,f32
from rig import *;import gshape as G
from pk import packbest
from glow import light,weights,smoothw,top4
def labels(P,F):
    """0-3 fingers from the back, 4-7 from the palm, 8,9 the thumb, 10 back, 11 palm, 12 inside of the cuff"""
    c=P[F].mean(1);fn,a=LW.fnorm(P,F);e=G.ev(c,full=True);fd=np.stack([f['d'] for f in e['F']],1);k=fd[:,:4].argmin(1);r=np.arange(len(c));s4=np.stack([f['s'] for f in e['F']],1);y4=np.stack([f['y'] for f in e['F']],1);x,y,z=c.T
    L=np.where(fn[:,1]*.006+y+.0040>0,10,11)
    fg=(fd[r,k]<.0035)&(s4[r,k]>np.array([.0125,.0125,.0125,.0118])[k]);L[fg]=np.where(y4[r,k]>-.0026,k,k+4)[fg]
    th=(fd[:,4]<.004)&(s4[:,4]>.036);px=np.interp(z,G.TX[0],G.TX[1]);rt=(z>0)&(z<.080)&(x>px+.0016)&(k==0)&~fg
    yt=y4[:,4];Tn=np.einsum('nj,j->n',fn,RA[4][2][60][:,1]);t=rt|th;L[t]=np.where(yt+Tn*.006>-.0012,8,np.where(s4[:,4]>.046,9,11))[t];L[(L==8)&(y<-.028)]=11
    inn=(e['inner']>-.0012)&(z<-.004)&(np.einsum('nj,nj->n',fn,np.stack([x,y,z*0],1))<0);L[inn]=12;cu=(z<.0)&~inn;L[cu]=np.where(y>-.0004,10,11)[cu];return L
def plabel(p,n):
    """kind of a point of the surface"""
    e=G.ev(p,full=True);fd=np.stack([f['d'] for f in e['F']],1);k=fd[:,:4].argmin(1);r=np.arange(len(p));s4=np.stack([f['s'] for f in e['F']],1);y4=np.stack([f['y'] for f in e['F']],1);x,y,z=p.T
    L=np.where(n[:,1]*.006+y+.0040>0,10,11)
    fg=(fd[r,k]<.0045)&(s4[r,k]>np.array([.0125,.0125,.0125,.0118])[k]);L[fg]=np.where(y4[r,k]>-.0026,k,k+4)[fg]
    px=np.interp(z,G.TX[0],G.TX[1]);th=(fd[:,4]<.0045)&(s4[:,4]>.036);rt=(z>0)&(z<.080)&(x>px+.0016)&(k==0)&~fg;yt=y4[:,4];Tn=np.einsum('nj,j->n',n,RA[4][2][60][:,1]);t=rt|th;L[t]=np.where(yt+Tn*.006>-.0012,8,np.where(s4[:,4]>.046,9,11))[t];L[(L==8)&(y<-.028)]=11
    inn=(e['inner']>-.0012)&(z<-.004)&(np.einsum('nj,nj->n',n,np.stack([x,y,z*0],1))<0);L[inn]=12;cu=(z<.0)&~inn;L[cu]=np.where(y>-.0004,10,11)[cu];return L
def cut(P,F):
    """new corners where the kind changes, so that the pieces end in smooth lines"""
    N=vnorm(P,F).astype(float);P=P.astype(float);v=plabel(P,N);m=len(P);E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);E=np.unique(np.sort(E,1),axis=0)
    # thin strips and lonely spots join what is around them
    from scipy.sparse import coo_matrix
    l=np.linalg.norm(P[E[:,0]]-P[E[:,1]],axis=1);w=np.exp(-l/.003);A=coo_matrix((np.r_[w,w],(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(m,m)).tocsr();H=np.eye(13)[v]
    for _ in range(14): H=.35*H+.65*(A@H)/np.maximum(np.asarray(A.sum(1)),1e-9);
    v=H.argmax(1);E=E[v[E[:,0]]!=v[E[:,1]]];a=np.zeros(len(E));b=np.ones(len(E));pt=lambda t:(P[E[:,0]]*(1-t[:,None])+P[E[:,1]]*t[:,None],N[E[:,0]]*(1-t[:,None])+N[E[:,1]]*t[:,None])
    for _ in range(9): c=(a+b)/2;l=plabel(*pt(c));k=l==v[E[:,0]];a=np.where(k,c,a);b=np.where(k,b,c)
    t=np.clip((a+b)/2,.04,.96);Q=pt(t)[0];key={(int(i),int(j)):m+n for n,(i,j) in enumerate(E)};g=lambda i,j:key[(min(i,j),max(i,j))];out=[];lab=[];ex=[];n0=m+len(E)
    d=(v[F]!=v[F[:,:1]]).any(1);out.append(F[~d]);lab.append(v[F[~d,0]]);o=[];l=[]
    for f in F[d]:
        q=[int(v[i]) for i in f]
        if len(set(q))==2:
            i=next(i for i in range(3) if q.count(q[i])==1);A,B,C=(int(f[(i+j)%3]) for j in range(3));x,y=g(A,B),g(A,C);o+=[(A,x,y),(x,B,C),(x,C,y)];l+=[q[i],q[(i+1)%3],q[(i+1)%3]]
        else:
            A,B,C=(int(i) for i in f);c=n0+len(ex);ex.append(P[f].mean(0));x,y,z=g(A,B),g(B,C),g(C,A);o+=[(A,x,c),(A,c,z),(B,y,c),(B,c,x),(C,z,c),(C,c,y)];l+=[q[0]]*2+[q[1]]*2+[q[2]]*2
    out.append(np.array(o));lab.append(np.array(l));return np.concatenate([P,Q]+([np.array(ex)] if ex else [])).astype(f32),np.concatenate(out),np.concatenate(lab)
def nbr(F):
    """triangles over the three edges, -1 where there is none"""
    m=F.max()+1;E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);k=np.sort(E,1);k=k[:,0]*m+k[:,1];o=np.argsort(k,kind='stable');f=np.tile(np.arange(len(F)),3)[o];e=np.repeat(np.arange(3),len(F))[o];k=k[o];N=np.full((len(F),3),-1);s=np.flatnonzero((k[1:]==k[:-1]));u,c=np.unique(k,return_counts=True);two=np.isin(k[s],u[c==2]);s=s[two];N[f[s],e[s]]=f[s+1];N[f[s+1],e[s+1]]=f[s];return N
def ecomp(N,L):
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
    i=np.repeat(np.arange(len(N)),3);j=N.ravel();k=j>=0;i,j=i[k],j[k];q=L[i]==L[j];return connected_components(coo_matrix((np.ones(q.sum()),(i[q],j[q])),shape=(len(N),)*2),directed=False)[1]
def tidy(F,L):
    """one whole piece of every kind; the rest joins the neighbours"""
    N=nbr(F)
    for it in range(12):
        c=ecomp(N,L);n=np.bincount(c);bad=np.zeros(len(F),bool)
        for q in np.unique(L): i=np.flatnonzero(L==q);u=np.unique(c[i]);g=u[n[u].argmax()];bad[i[c[i]!=g]]=True
        if not bad.any(): break
        H=np.zeros((len(F),13));M=L.copy()
        for e in range(3): k=(N[:,e]>=0)&bad;k2=k&~bad[np.maximum(N[:,e],0)];np.add.at(H,(np.flatnonzero(k2),L[N[k2,e]]),1)
        h=H.max(1)>0;M[h]=H[h].argmax(1);L=M
    for q in range(13):
        f=F[(L==q)&~bad];e=np.unique(np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1),axis=0);x=len(np.unique(f))-len(e)+len(f)
        if x!=1: print('piece',q,'is not a disk',x)
    print('left over',int(bad.sum()));return L,bad
def unwrap(P,F,nrm=None):
    """one chart through Blender: little stretch"""
    u,j=np.unique(F,return_inverse=True);f=j.reshape(-1,3);me=bpy.data.meshes.new('m');me.from_pydata((P[u]*10).tolist(),[],f.tolist());me.update();ul=me.uv_layers.new(name='u');ob=bpy.data.objects.new('m',me);bpy.context.collection.objects.link(ob);bpy.context.view_layer.objects.active=ob;ob.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT')
    try: bpy.ops.uv.unwrap(method='MINIMUM_STRETCH',margin=0,iterations=60,no_flip=True,use_weights=False)
    except Exception as ex: print('slim failed',ex);bpy.ops.uv.unwrap(method='ANGLE_BASED',margin=0)
    bpy.ops.object.mode_set(mode='OBJECT');uv=np.empty(len(me.loops)*2,f32);me.uv_layers[0].data.foreach_get('uv',uv);uv=uv.reshape(-1,3,2).astype(float);bpy.data.objects.remove(ob);bpy.data.meshes.remove(me)
    # true size
    e1=P[F[:,1]]-P[F[:,0]];e2=P[F[:,2]]-P[F[:,0]];A=np.linalg.norm(np.cross(e1,e2),axis=1).sum();d1=uv[:,1]-uv[:,0];d2=uv[:,2]-uv[:,0];cr=d1[:,0]*d2[:,1]-d1[:,1]*d2[:,0];B=np.abs(cr).sum();uv*=np.sqrt(A/B);print('chart',len(F),'flipped',int((np.sign(cr)!=np.sign(cr.sum())).sum()),'stretch %.2f..%.2f'%tuple(np.quantile(np.abs(cr)*(A/B)/np.maximum(np.linalg.norm(np.cross(e1,e2),axis=1),1e-12),(.03,.97))));return uv
def base(n):
    """Blender's collapse keeps the surface whole"""
    import os
    f='base_%d.npz'%n
    if os.path.exists(f) and os.path.getmtime(f)>os.path.getmtime('hi.npz'): z=np.load(f);return z['P'],z['F']
    z=np.load('hi.npz');V,F=z['V'],z['F'];me=bpy.data.meshes.new('m');me.vertices.add(len(V));me.vertices.foreach_set('co',(V*10).astype(np.float32).ravel());me.loops.add(len(F)*3);me.loops.foreach_set('vertex_index',F.astype(np.int32).ravel());me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,len(F)*3,3,dtype=np.int32));me.update(calc_edges=True);me.validate();ob=bpy.data.objects.new('m',me);bpy.context.collection.objects.link(ob)
    md=ob.modifiers.new('d','DECIMATE');md.ratio=n/len(F);md.use_collapse_triangulate=True;dg=bpy.context.evaluated_depsgraph_get();e=ob.evaluated_get(dg);m2=e.to_mesh();m2.calc_loop_triangles();x=np.empty(len(m2.vertices)*3,np.float32);m2.vertices.foreach_get('co',x);t=np.empty(len(m2.loop_triangles)*3,np.int32);m2.loop_triangles.foreach_get('vertices',t);P=x.reshape(-1,3)/10;F=t.reshape(-1,3).astype(np.int64);np.savez(f,P=P,F=F);return P,F
def thin(P,F,U,L,n):
    me=bpy.data.meshes.new('m');me.from_pydata(P.tolist(),[],F.tolist());me.update()
    for k in range(2): ul=me.uv_layers.new(name='u%d'%k);ul.data.foreach_set('uv',U[...,2*k:2*k+2].reshape(-1).astype(np.float32))
    for i in range(13): me.materials.append(bpy.data.materials.new('k%d'%i))
    me.polygons.foreach_set('material_index',L.astype(np.int32));ob=bpy.data.objects.new('m',me);bpy.context.collection.objects.link(ob)
    # sharp borders between the pieces hold the lines
    md=ob.modifiers.new('d','DECIMATE');md.ratio=n/len(F);md.use_collapse_triangulate=True;dg=bpy.context.evaluated_depsgraph_get();e=ob.evaluated_get(dg);m2=e.to_mesh();m2.calc_loop_triangles()
    x=np.empty(len(m2.vertices)*3,np.float32);m2.vertices.foreach_get('co',x);t=np.empty(len(m2.loop_triangles)*3,np.int32);m2.loop_triangles.foreach_get('vertices',t);l=np.empty(len(m2.loop_triangles)*3,np.int32);m2.loop_triangles.foreach_get('loops',l);mi=np.empty(len(m2.loop_triangles),np.int32);m2.loop_triangles.foreach_get('material_index',mi);R=[]
    for k in range(2): u=np.empty(len(m2.loops)*2,np.float32);m2.uv_layers[k].data.foreach_get('uv',u);R.append(u.reshape(-1,2)[l].reshape(-1,3,2))
    e.to_mesh_clear();return x.reshape(-1,3),t.reshape(-1,3).astype(np.int64),np.concatenate(R,-1),mi
if __name__=='__main__':
    t=time.time();n=int(sys.argv[1]) if len(sys.argv)>1 else 9000;P,F=base(n);P,F,L=cut(P,F);L,bad=tidy(F,L);F=F[~bad];L=L[~bad];print(len(F))
    V=np.zeros((len(F),3,2))
    for q in range(13): V[L==q]=unwrap(P,F[L==q])
    # the back once more for the left hand; then all pieces on one sheet
    two=np.isin(L,[0,1,2,3,8,10]);i=np.r_[np.arange(len(F)),np.flatnonzero(two)];ch=np.r_[L,L[two]+13];ch=np.unique(ch,return_inverse=True)[1];w=np.array([1,1,1,1,.66,.66,.66,.66,1,.7,1,.66,.36,1,1,1,1,1,1]);U=packbest(V[i],ch,w,1024,3,int(sys.argv[2]) if len(sys.argv)>2 else 60);UR=U[:len(F)];UL=UR.copy();UL[two]=U[len(F):]
    u,j=np.unique(F,return_inverse=True);P=P[u];F=j.reshape(-1,3);W=smoothw(P,F,weights(P),3);I,b=top4(W)
    # corners with their own places in the picture
    key=np.concatenate([F.reshape(-1,1),np.round(np.c_[UR.reshape(-1,2),UL.reshape(-1,2)]*16384).astype(np.int64)],1);uq,fi,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);v=F.reshape(-1)[fi];N=vnorm(P,F)
    np.savez('lt.npz',P=P[v].astype(f32),N=N[v].astype(f32),UR=UR.reshape(-1,2)[fi].astype(f32),UL=UL.reshape(-1,2)[fi].astype(f32),I=I[v],W=b[v],F=inv.reshape(-1,3).astype(np.int32),L=L);print(len(v),len(F),time.time()-t)
    from PIL import Image,ImageDraw
    im=Image.new('RGB',(1000,1000),(20,20,20));d=ImageDraw.Draw(im);C=[tuple(int(v) for v in q) for q in np.random.default_rng(3).integers(80,230,(13,3))]
    for UU,m in ((UR,L>=0),(UL,two)):
        for f in np.flatnonzero(m): d.polygon([tuple(q) for q in UU[f]*1000],fill=C[L[f]],outline=(30,30,30))
    im.save('uv.jpg')
    from rv import show
    C=np.random.default_rng(3).random((13,3))*.7+.2;p=P[F].reshape(-1,3);c=C[np.repeat(L,3)];R=np.array([[-1,0,0],[0,0,1],[0,1,0]],f32);a=((p@R.T)*np.array([1,1,-1])).astype(f32);f=np.arange(len(p)).reshape(-1,3)[:,::-1];show([(a,f,c)],'s2.jpg',views=(0,60,120,180,240,300),px=330,ao=12,pitch=18)
