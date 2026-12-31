# Спільне для моделей «Нульової милі»: примітиви Blender, запікання затінення, експорт. Усі моделі власні.
import bpy,bmesh,numpy as np,math,base64,json,random
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
from scipy.interpolate import PchipInterpolator
PI=math.pi
MET=3;RUB=4;SOFT=5
def hx(h): return((h>>16&255)/255,(h>>8&255)/255,(h&255)/255)
A=((1,1,1),1);Bt=((1,1,1),2) # фарбовані в грі частини
def C(h,g=0): return (hx(h),g)
GLASS=((.2,.3,.36),90); LIT=lambda h:(hx(h),91)
class Mdl:
    def __init__(s): s.v=[];s.f=[];s.m=[];s.pal=[]
    def pid(s,c):
        if c not in s.pal:s.pal.append(c)
        return s.pal.index(c)
    def raw(s,v,f,c):
        n=len(s.v);s.v+=[tuple(p) for p in v];s.f+=[tuple(i+n for i in q) for q in f];s.m+=[s.pid(c)]*len(f);return s
    def bm(s,bm,c,mt=None,recalc=True):
        if recalc: bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
        if mt: bm.transform(mt)
        bm.verts.index_update();s.raw([v.co[:] for v in bm.verts],[[v.index for v in f.verts] for f in bm.faces],c);bm.free();return s
    def box(s,x,y,z,w,h,d,c,b=.012,ry=0,rx=0,rz=0,seg=1): # x,z центр, y низ
        bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bm.transform(Matrix.Diagonal((w,h,d,1)))
        if b: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(b,w*.45,h*.45,d*.45),segments=seg,affect='EDGES',profile=.5)
        return s.bm(bm,c,Matrix.Translation((x,y+h/2,z))@Matrix.Rotation(ry,4,'Y')@Matrix.Rotation(rx,4,'X')@Matrix.Rotation(rz,4,'Z'))
    def lathe(s,x,y,z,pts,c,n=12,rot=None,sx=1,sz=1): # pts (r,y)
        v=[];f=[]
        for r,h in pts:
            for i in range(n):a=2*PI*i/n;v.append((math.cos(a)*r*sx,h,math.sin(a)*r*sz))
        for j in range(len(pts)-1):
            for i in range(n):k=(i+1)%n;f.append((j*n+i,j*n+k,(j+1)*n+k,(j+1)*n+i))
        f.append(tuple(range(n)));f.append(tuple((len(pts)-1)*n+i for i in range(n)))
        bm=bmesh.new();q=[bm.verts.new(p) for p in v]
        for a in f:
            try:bm.faces.new([q[i] for i in a])
            except ValueError:pass
        bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5)
        return s.bm(bm,c,Matrix.Translation((x,y,z))@(rot or Matrix()))
    def cyl(s,x,y,z,r,h,c,n=12,rot=None,r2=None): return s.lathe(x,y,z,[(r,0),(r if r2 is None else r2,h)],c,n,rot)
    def ball(s,x,y,z,rx,ry,rz,c,n=12,rot=None):
        bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=n,v_segments=max(5,n*2//3),radius=1);bm.transform(Matrix.Rotation(PI/2,4,'X'));return s.bm(bm,c,Matrix.Translation((x,y,z))@(rot or Matrix())@Matrix.Diagonal((rx,ry,rz,1)))
    def tube(s,pts,c,n=10,cap=True): # pts: (x,y,z,ra,rb) еліптичні перерізи вздовж шляху
        P=[Vector(p[:3]) for p in pts];v=[];f=[];up=Vector((0,0,1))
        for i,p in enumerate(pts):
            t=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized();u=up if abs(t.dot(up))<.9 else Vector((0,1,0));a=u.cross(t).normalized();b=t.cross(a).normalized()
            for k in range(n):q=2*PI*k/n;v.append(tuple(P[i]+a*math.cos(q)*p[3]+b*math.sin(q)*(p[4] if len(p)>4 else p[3])))
        for j in range(len(pts)-1):
            for i in range(n):k=(i+1)%n;f.append((j*n+i,j*n+k,(j+1)*n+k,(j+1)*n+i))
        if cap:f+=[tuple(range(n)),tuple((len(pts)-1)*n+i for i in range(n))]
        bm=bmesh.new();q=[bm.verts.new(p) for p in v];[bm.faces.new([q[i] for i in a]) for a in f];return s.bm(bm,c)
    def pillow(s,x,y,z,w,h,d,c,ry=0,rx=0): return s.box(x,y,z,w,h,d,c,b=min(w,h,d)*.38,ry=ry,rx=rx,seg=2)
    def join(s,o,mt=None):
        v=[(mt@Vector(p))[:] for p in o.v] if mt else o.v;n=len(s.v);s.v+=[tuple(p) for p in v];s.f+=[tuple(i+n for i in q) for q in o.f];s.m+=[s.pid(o.pal[i]) for i in o.m];return s
    def obj(s,name='o',mats=None):
        me=bpy.data.meshes.new(name);me.from_pydata(s.v,[],s.f);ps=mats if mats is not None else s.pal
        for c in ps:
            k=repr(c);me.materials.append(bpy.data.materials.get(k) or bpy.data.materials.new(k))
        me.polygons.foreach_set('material_index',[ps.index(s.pal[i]) for i in s.m] if mats is not None else s.m);me.update();o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o);return o
def modded(o,pal):
    dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));m=Mdl();m.pal=list(pal);m.v=[v.co[:] for v in me.vertices];m.f=[tuple(p.vertices) for p in me.polygons];m.m=[p.material_index for p in me.polygons];bpy.data.objects.remove(o);return m
def remesh(m,vox,smooth=2,tris=None,c=None):
    o=m.obj();r=o.modifiers.new('r','REMESH');r.mode='VOXEL';r.voxel_size=vox
    if smooth:q=o.modifiers.new('s','SMOOTH');q.factor=.5;q.iterations=smooth
    if tris:
        t=o.modifiers.new('t','TRIANGULATE');dg=bpy.context.evaluated_depsgraph_get();n=len(o.evaluated_get(dg).data.polygons)
        if n>tris:d=o.modifiers.new('d','DECIMATE');d.ratio=tris/n
    k=modded(o,[c or m.pal[0]]);k.m=[0]*len(k.f);return k
def decimate(m,ratio):
    o=m.obj();d=o.modifiers.new('d','DECIMATE');d.ratio=ratio;return modded(o,m.pal)
OUT={}
b64=lambda a:base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()
def export(name,m,ang=38,ao=.75,ground=True,extra=None,ref=None):
    o=m.obj();me=o.data;me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.set_sharp_from_angle(angle=math.radians(ang));me.calc_loop_triangles()
    nl=len(me.loops);cn=np.zeros(nl*3,'f4');me.corner_normals.foreach_get('vector',cn);cn=cn.reshape(-1,3);vi=np.zeros(nl,'i4');me.loops.foreach_get('vertex_index',vi);nt=len(me.loop_triangles);tl=np.zeros(nt*3,'i4');me.loop_triangles.foreach_get('loops',tl);tm=np.zeros(nt,'i4');me.loop_triangles.foreach_get('material_index',tm)
    co=np.array(m.v,'f4');mi=np.repeat(tm,3);key=np.c_[vi[tl],np.round(cn[tl]*30).astype(int),mi];u,inv=np.unique(key,axis=0,return_inverse=True);inv=inv.ravel();first=np.zeros(len(u),int);first[inv]=np.arange(len(inv));P=co[u[:,0]];N=cn[tl][first];M=u[:,4]
    r=ref or m;bv=BVHTree.FromPolygons(r.v,r.f);rn=np.random.default_rng(1);D=rn.normal(size=(18,3));D/=np.linalg.norm(D,axis=1)[:,None];sh=np.ones(len(u));size=np.ptp(co,axis=0).max()
    if ao:
        for i in range(len(u)):
            n=Vector(N[i]);p=Vector(P[i])+n*(.004*size**.5);h=0;w=0
            for d in D:
                d=Vector(d);k=d.dot(n)
                if k<0:d=-d;k=-k
                w+=k;q=bv.ray_cast(p,d,min(size*.6,1.3))
                if q[0] is not None:h+=k*(1-q[3]/min(size*.6,1.3))
                elif ground and d.y<-.05 and p.y>-.01 and -p.y/d.y<.9:h+=k*.7
            sh[i]=1-ao*h/w
    parts={}
    G=np.array([c[1] for c in m.pal]);K=np.array([c[0] for c in m.pal]);T=inv.reshape(-1,3)
    for nm,sel in(('m',G<90),('g',G==90),('l',G==91)):
        t=T[sel[tm]]
        if not len(t):continue
        us,ix=np.unique(t,return_inverse=True);s=float(np.abs(P[us]).max())/32767;col=np.clip(K[M[us]]*(1 if nm=='l' else sh[us][:,None])*255,0,255).astype('u1')
        parts[nm]=dict(n=len(us),t=len(t),s=s,i=b64(ix.astype('<u2')),p=b64(np.round(P[us]/s).astype('<i2')),q=b64(np.round(N[us]*127).astype('i1')),c=b64(np.c_[col,G[M[us]].astype('u1') if nm=='m' else np.zeros(len(us),'u1')]))
        if extra and nm=='m':parts[nm].update(extra(P[us]))
    OUT[name]=parts;print(name,{k:v['t'] for k,v in parts.items()},flush=True);bpy.data.objects.remove(o)
def save(f,var):
    s='// Моделі, зроблені в Blender (tools/blender)\nconst '+var+'='+json.dumps(OUT,separators=(',',':'))+';\n';open(f,'w').write(s);print(f,len(s))
