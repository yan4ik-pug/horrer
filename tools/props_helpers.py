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

