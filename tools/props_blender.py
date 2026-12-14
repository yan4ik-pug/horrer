import bpy,bmesh,math,random,struct,base64,json,sys
from mathutils import Vector,Matrix,noise
OUT=sys.argv[-1]
def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def obj(name,bm):
    me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free();o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);return o
def setcol(o,c):
    me=o.data
    if 'col' not in me.color_attributes: me.color_attributes.new('col','FLOAT_COLOR','CORNER')
    a=me.color_attributes['col']
    for i,l in enumerate(me.loops):
        cc=c(me.vertices[l.vertex_index].co,me.polygons[0]) if callable(c) else c
        a.data[i].color=(cc[0],cc[1],cc[2],1)
def colpoly(o,fn):
    me=o.data
    if 'col' not in me.color_attributes: me.color_attributes.new('col','FLOAT_COLOR','CORNER')
    a=me.color_attributes['col']
    for p in me.polygons:
        for li in p.loop_indices:
            c=fn(me.vertices[me.loops[li].vertex_index].co,p);a.data[li].color=(c[0],c[1],c[2],1)
def cube(bm,c,s,rot=None):
    r=bmesh.ops.create_cube(bm,size=1)
    vs=r['verts']
    for v in vs:
        v.co=Vector((v.co.x*s[0],v.co.y*s[1],v.co.z*s[2]))
        if rot: v.co=rot@v.co
        v.co+=Vector(c)
    return vs
def bevel_all(o,w,seg=1):
    m=o.modifiers.new('b','BEVEL');m.width=w;m.segments=seg;m.limit_method='ANGLE'
def join(objs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0];bpy.ops.object.join();return objs[0]
def apply(o):
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
    for m in list(o.modifiers):bpy.ops.object.modifier_apply(modifier=m.name)
def bake_ao(o,dist=.5,strength=1.):
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=48;sc.cycles.device='CPU'
    me=o.data
    base=me.color_attributes['col'];basec=[tuple(d.color) for d in base.data]
    ao=me.color_attributes.new('ao','FLOAT_COLOR','CORNER');me.color_attributes.active_color=ao
    mat=bpy.data.materials.new('m');mat.use_nodes=True;o.data.materials.clear();o.data.materials.append(mat)
    w=bpy.data.worlds.new('w');sc.world=w
    sc.render.bake.target='VERTEX_COLORS';sc.render.bake.margin=0
    sc.world.light_settings.distance=dist
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
    bpy.ops.object.bake(type='AO')
    for i,d in enumerate(base.data):
        a=ao.data[i].color[0];a=1-(1-a)*strength
        c=basec[i];d.color=(c[0]*a,c[1]*a,c[2]*a,1)
def export(o,name,smooth=False,flat_split=True):
    apply(o)
    me=o.data
    if smooth:
        for p in me.polygons:p.use_smooth=True
        me.update()
    me.calc_loop_triangles()
    col=me.color_attributes['col']
    # per-corner verts (flat or smooth normals from split)
    if hasattr(me,'calc_normals_split'):me.calc_normals_split()
    V={};pos=[];nor=[];cols=[];idx=[]
    for t in me.loop_triangles:
        for k,li in enumerate(t.loops):
            v=me.vertices[me.loops[li].vertex_index]
            n=(me.corner_normals[li].vector if hasattr(me,'corner_normals') else me.loops[li].normal) if smooth else t.normal
            c=col.data[li].color
            key=(v.index,round(n.x,3),round(n.y,3),round(n.z,3),round(c[0],2),round(c[1],2),round(c[2],2))
            if key not in V:
                V[key]=len(pos)
                pos.append((v.co.x,v.co.z,-v.co.y));nor.append((n.x,n.z,-n.y))
                cc=[max(0,min(1,x)) for x in c[:3]]
                cols.append(tuple(int(round((x**(1/2.2))*255)) for x in cc))
            idx.append(V[key])
    mx=max(max(abs(a) for a in p) for p in pos)
    b=struct.pack('<%dh'%(len(pos)*3),*[int(round(a/mx*32767)) for p in pos for a in p])
    b+=struct.pack('<%db'%(len(pos)*3),*[int(round(a*127)) for p in nor for a in p])
    b+=bytes([x for c in cols for x in c])
    if len(pos)%2: b+=b'\0'
    big=len(pos)>65535
    b+=struct.pack('<%d%s'%(len(idx),'I' if big else 'H'),*idx)
    if len(b)%4: b+=b'\0'*(4-len(b)%4)
    d={'n':len(pos),'t':len(idx),'s':mx,'I':int(big),'b':base64.b64encode(b).decode()}
    print(name,'verts',len(pos),'tris',len(idx)//3,'kb',len(b)/1024)
    return d

R=random.Random(7)
res={}
def jit(c,a=.06):
    f=1+(R.random()-.5)*2*a;return (c[0]*f,c[1]*f,c[2]*f)
def lin(c):return tuple((x/255)**2.2 for x in c)

# ---------- ящик 1x1x1 (основа на 0) ----------
clear()
parts=[]
W1=lin((176,128,78));W2=lin((140,98,58));FR=lin((112,76,44))
bm=bmesh.new()
# дошки на кожній з 6 граней (5 дошок), трохи заглиблені
def planks(axis,sign):
    for k in range(5):
        a=-0.4+k*0.2
        t=.035
        if axis=='x':c=(sign*(.5-t/2-.012),a*.95,.5);s=(t,.188*.95,.9)
        elif axis=='y':c=(a*.95,sign*(.5-t/2-.012),.5);s=(.188*.95,t,.9)
        else:c=(a*.95,0,.5+sign*(.5-t/2-.012));s=(.188*.95,.9,t)
        vs=cube(bm,c,s)
for ax in 'xyz':
    for sg in (-1,1):planks(ax,sg)
o1=obj('pl',bm)
def plcol(co,p):
    h=noise.noise(Vector((co.x*3.1,co.y*3.1,co.z*0.4+7)))
    k=int((p.center.x+p.center.y+p.center.z)*50)%7
    base=W1 if k%2 else W2
    g=.86+.14*h+.03*math.sin(co.z*40+co.x*9)
    return tuple(x*g for x in base)
colpoly(o1,plcol)
bevel_all(o1,.008)
# рама: 12 ребер
bm=bmesh.new();t=.11
for x in(-1,1):
    for y in(-1,1):cube(bm,(x*(.5-t/2),y*(.5-t/2),.5),(t,t,1))
for z in(0,1):
    for x in(-1,1):cube(bm,(x*(.5-t/2),0,z*(1-t)+t/2),(t,1-2*t+.002,t))
    for y in(-1,1):cube(bm,(0,y*(.5-t/2),z*(1-t)+t/2),(1-2*t+.002,t,t))
# діагональні розпірки на 4 бічних гранях
L=math.hypot(1-2*t,1-2*t)
for ax,sg in [('x',1),('x',-1),('y',1),('y',-1)]:
    ang=math.atan2(1,1)*(1 if sg>0 else -1)
    if ax=='x':rot=Matrix.Rotation(ang,3,'X');c=(sg*(.5-.03),0,.5);s=(.05,L*.98,.1)
    else:rot=Matrix.Rotation(ang,3,'Y');c=(0,sg*(.5-.03),.5);s=(L*.98,.05,.1)
    cube(bm,c,s,rot)
o2=obj('fr',bm)
colpoly(o2,lambda co,p:tuple(x*(.85+.15*noise.noise(Vector((co.x*5,co.y*5,co.z*5))))  for x in FR))
bevel_all(o2,.012)
# цвяхи
bm=bmesh.new()
for x in(-1,1):
    for y in(-1,1):
        for z in(.06,.94):
            for d in [(x*.505,y*.445,z),(x*.445,y*.505,z)]:
                bmesh.ops.create_cone(bm,cap_ends=True,segments=6,radius1=.012,radius2=.012,depth=.01,matrix=Matrix.Translation(d)@(Matrix.Rotation(math.pi/2,4,'Y') if abs(d[0])>.5 else Matrix.Rotation(math.pi/2,4,'X')))
o3=obj('nl',bm);colpoly(o3,lambda co,p:lin((70,66,60)))
o=join([o1,o2,o3]);apply(o);bake_ao(o,.35,.9);res['crate']=export(o,'crate')

# ---------- бочка ----------
clear()
bm=bmesh.new();r=.42;h=1.2;seg=28
# тіло з поясами (профіль, обертання)
prof=[(0.0,.02),(r-.01,.0),(r,.02),(r,.2),(r+.02,.22),(r+.02,.26),(r,.28),(r,.45),(r+.012,.47),(r,.49),(r,.71),(r+.012,.73),(r,.75),(r,.92),(r+.02,.94),(r+.02,.98),(r,1.0),(r,1.17),(r+.015,1.18),(r+.015,h),(r-.03,h),(r-.035,h-.03),(0,h-.03)]
vs_prev=None;rings=[]
for (pr,pz) in prof:
    ring=[]
    for i in range(seg):
        a=i/seg*2*math.pi
        dent=1-.03*max(0,math.cos(a-1.2))*math.exp(-((pz-.6)/.2)**2)
        ring.append(bm.verts.new((math.cos(a)*pr*dent,math.sin(a)*pr*dent,pz)))
    rings.append(ring)
for j in range(len(rings)-1):
    for i in range(seg):
        a,b2=rings[j][i],rings[j][(i+1)%seg];c,d=rings[j+1][(i+1)%seg],rings[j+1][i]
        try:bm.faces.new((a,b2,c,d))
        except:pass
o=obj('br',bm)
bmesh_b=bmesh.new()
bmesh.ops.create_cone(bmesh_b,cap_ends=True,segments=10,radius1=.05,radius2=.045,depth=.03,matrix=Matrix.Translation((.2,.1,h-.015)))
bmesh.ops.create_cone(bmesh_b,cap_ends=True,segments=8,radius1=.03,radius2=.03,depth=.03,matrix=Matrix.Translation((-.22,-.08,h-.015)))
o2=obj('bung',bmesh_b)
def bcol(co,p):
    n=noise.noise(Vector((co.x*4,co.y*4,co.z*3)))
    rust=max(0,min(1,(.35-co.z)*2.5+n*.6-.1))+max(0,n-.45)*1.5
    rust=min(1,rust)
    base=(.92,.92,.92)
    if abs(p.normal.z)<.5 and (co.x**2+co.y**2)**.5>r+.005:base=(.7,.7,.7)
    ru=(.5,.33,.22)
    c=tuple(base[i]*(1-rust*.8)+ru[i]*rust*.8 for i in range(3))
    s=.9+.1*noise.noise(Vector((co.x*20,co.y*20,co.z*20)))
    return tuple(x*s for x in c)
colpoly(o,bcol);colpoly(o2,lambda co,p:(.55,.55,.55))
o=join([o,o2]);bpy.ops.object.shade_smooth() if False else None
apply(o);bake_ao(o,.3,.8);res['barrel']=export(o,'barrel',smooth=True)

# ---------- пальма (висота 6.5) ----------
clear()
H=6.5;bm=bmesh.new()
# стовбур — вигнута крива з кільцями
N=26;seg=10;rings=[];pts=[]
for j in range(N+1):
    t=j/N;x=.9*t*t;z=H*t
    pts.append(Vector((x,0,z)))
for j in range(N+1):
    t=j/N;p=pts[j]
    rad=(.24-.1*t)*(1+.12*(j%2))
    ring=[bm.verts.new(p+Vector((math.cos(i/seg*6.283)*rad,math.sin(i/seg*6.283)*rad,0))) for i in range(seg)]
    rings.append(ring)
for j in range(N):
    for i in range(seg):bm.faces.new((rings[j][i],rings[j][(i+1)%seg],rings[j+1][(i+1)%seg],rings[j+1][i]))
bm.faces.new(list(reversed(rings[0])))
tr=obj('trunk',bm)
colpoly(tr,lambda co,p:tuple(x*(.8+.25*((int(co.z*4))%2)+.1*noise.noise(co*6)) for x in lin((122,92,62))))
top=pts[-1]
# горіхи
bm=bmesh.new()
for k in range(5):
    a=k/5*6.283
    bmesh.ops.create_uvsphere(bm,u_segments=8,v_segments=6,radius=.13,matrix=Matrix.Translation(top+Vector((math.cos(a)*.22,math.sin(a)*.22,-.25))))
cn=obj('nuts',bm);colpoly(cn,lambda co,p:lin((92,70,40)))
# листя
bm=bmesh.new()
NF=14
for f in range(NF):
    a=f/NF*6.283+R.random()*.3;up=.55+R.random()*.35;Lf=2.6+R.random()*.8
    d=Vector((math.cos(a),math.sin(a),0))
    side=Vector((-d.y,d.x,0))
    S=26;spine=[]
    for k in range(S+1):
        t=k/S;spine.append(top+d*(Lf*t)+Vector((0,0,Lf*(up*t-1.15*t*t))))
    for k in range(1,S):
        t=k/S;p=spine[k];ln=.8*math.sin(math.pi*min(1,t*1.1))+.1
        for sg in(-1,1):
            tip=p+side*sg*ln+Vector((0,0,-.35*ln))+d*.3
            w=.07
            b1=bm.verts.new(p-d*w);b2=bm.verts.new(p+d*w);t1=bm.verts.new(tip+d*w*.5);t2=bm.verts.new(tip-d*w*.3+side*sg*.03)
            bm.faces.new((b1,b2,t1,t2))
    # стрижень
    for k in range(S):
        a1=bm.verts.new(spine[k]+side*.025);a2=bm.verts.new(spine[k]-side*.025);b1=bm.verts.new(spine[k+1]-side*.02);b2=bm.verts.new(spine[k+1]+side*.02)
        bm.faces.new((a1,a2,b1,b2))
lv=obj('leaves',bm)
def lcol(co,p):
    dd=(co-top).length/3.2
    g=.75+.3*noise.noise(co*2.2)
    c=lin((70,122,46)) if dd<.6 else lin((96,138,52))
    if dd>.85:c=lin((128,140,70))
    return tuple(x*g for x in c)
colpoly(lv,lcol)
o=join([tr,cn,lv]);apply(o);bake_ao(o,.8,.7);res['palm']=export(o,'palm',smooth=True)

# ---------- джунглеве дерево (висота 9) ----------
clear()
H=9;bm=bmesh.new();seg=12;N=18;rings=[]
for j in range(N+1):
    t=j/N;p=Vector((.3*math.sin(t*2.4),.2*math.sin(t*3.1),H*.72*t))
    rad=.5-.27*t+(.5*(1-t)**6)
    ring=[]
    for i in range(seg):
        a=i/seg*6.283;fl=1+(.35*max(0,math.cos(a*4))*(1-t)**5)
        ring.append(bm.verts.new(p+Vector((math.cos(a)*rad*fl,math.sin(a)*rad*fl,0))))
    rings.append(ring)
for j in range(N):
    for i in range(seg):bm.faces.new((rings[j][i],rings[j][(i+1)%seg],rings[j+1][(i+1)%seg],rings[j+1][i]))
# гілки
tops=[]
for k in range(5):
    a=k/5*6.283+.4;b0=Vector((.3*math.sin(1.7),0,H*(.5+.04*k)));d=Vector((math.cos(a),math.sin(a),.9)).normalized()
    e=b0+d*(2.2+R.random())
    bmesh.ops.create_cone(bm,cap_ends=False,segments=7,radius1=.16,radius2=.07,depth=(e-b0).length,matrix=Matrix.Translation((b0+e)/2)@d.to_track_quat('Z','Y').to_matrix().to_4x4())
    tops.append(e)
tr=obj('tr',bm);colpoly(tr,lambda co,p:tuple(x*(.8+.25*noise.noise(Vector((co.x*3,co.y*3,co.z*.6))))for x in lin((96,80,62))))
# крона: кластери ікосфер з шумом
bm=bmesh.new()
cl=tops+[Vector((0,0,H*.85)),Vector((.6,.4,H*.95))]
for c in cl:
    for q in range(3):
        cc=c+Vector(((R.random()-.5)*1.6,(R.random()-.5)*1.6,(R.random()-.3)*.8))
        r_=1.1+R.random()*.7
        res_=bmesh.ops.create_icosphere(bm,subdivisions=2,radius=r_,matrix=Matrix.Translation(cc))
        for v in res_['verts']:
            nn=noise.noise(v.co*1.3)
            v.co=cc+(v.co-cc)*(1+.28*nn)
            v.co.z=cc.z+(v.co.z-cc.z)*.62
cr=obj('cr',bm)
colpoly(cr,lambda co,p:tuple(x*(.8+.3*noise.noise(co*1.2)) for x in lin((60,108,44))))
o=join([tr,cr]);apply(o);bake_ao(o,1.2,.75);res['tree']=export(o,'tree',smooth=True)

# ---------- камені/уламки (кластер) ----------
clear()
bm=bmesh.new()
for k in range(7):
    c=Vector(((R.random()-.5)*1.2,(R.random()-.5)*1.2,0));r_=.12+R.random()*.22
    rr=bmesh.ops.create_icosphere(bm,subdivisions=1,radius=r_,matrix=Matrix.Translation(c))
    sx,sy,sz=.8+R.random()*.6,.8+R.random()*.6,.5+R.random()*.3
    for v in rr['verts']:
        v.co=c+Vector(((v.co.x-c.x)*sx,(v.co.y-c.y)*sy,(v.co.z-c.z)*sz))*(1+.25*noise.noise(v.co*5))
        v.co.z=max(v.co.z,-.02)
ro=obj('rk',bm)
colpoly(ro,lambda co,p:tuple(x*(.8+.25*noise.noise(co*4))*(1.08 if p.normal.z>.6 else .92) for x in lin((150,144,132))))
apply(ro);bake_ao(ro,.25,.9);res['rocks']=export(ro,'rocks')

# ---------- кущ/папороть ----------
clear()
bm=bmesh.new()
for f in range(20):
    a=f/20*6.283+R.random()*.4;up=.9+R.random()*.6;Lf=.8+R.random()*.5
    d=Vector((math.cos(a),math.sin(a),0));side=Vector((-d.y,d.x,0))
    S=10;sp=[d*(Lf*k/S)+Vector((0,0,Lf*(up*k/S-1.1*(k/S)**2)))for k in range(S+1)]
    for k in range(1,S):
        t=k/S;ln=.22*math.sin(math.pi*t)+.03
        for sg in(-1,1):
            b1=bm.verts.new(sp[k]-d*.05);b2=bm.verts.new(sp[k]+d*.05);t1=bm.verts.new(sp[k]+side*sg*ln+d*.1-Vector((0,0,.06)));t2=bm.verts.new(sp[k]+side*sg*ln*.8+d*.02-Vector((0,0,.05)))
            bm.faces.new((b1,b2,t1,t2))
    for k in range(S):
        a1=bm.verts.new(sp[k]+side*.012);a2=bm.verts.new(sp[k]-side*.012);b1=bm.verts.new(sp[k+1]-side*.01);b2=bm.verts.new(sp[k+1]+side*.01);bm.faces.new((a1,a2,b1,b2))
bu=obj('bu',bm)
colpoly(bu,lambda co,p:tuple(x*(.8+.3*noise.noise(co*3)) for x in (lin((62,118,42)) if co.length<.6 else lin((86,134,50)))))
apply(bu);bake_ao(bu,.3,.6);res['bush']=export(bu,'bush')

json.dump(res,open(OUT,'w'))
