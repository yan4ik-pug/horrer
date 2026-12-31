"""Тіло й одяг: власна форма тіла, одяг осідає на нього симуляцією тканини"""
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H_,H_+'/../assets']
import pack # саме з assets: у blender є свій pack.py
import re,numpy as np,bpy,math
_s=open(H_+'/../blender/people.py').read();src=_s.split('def head(f):')[0]+'def shoe('+_s.split('def shoe(')[1].split('def person(')[0];exec(src.replace("__file__","'"+H_+"/../blender/people.py'"),globals())
def clean():
    for o in list(bpy.data.objects):bpy.data.objects.remove(o)
    s=bpy.context.scene;s.gravity=(0,-9.81,0);s.frame_set(1)
def edges(F):
    from collections import Counter
    c=Counter(tuple(sorted((f[i],f[(i+1)%len(f)]))) for f in F for i in range(len(f)));return [e for e,n in c.items() if n==1]
def smooth_rim(V,F,it=14):
    """рівний край: згладжуємо межу вздовж неї самої, потім сусідні ряди"""
    N={}
    for a,b in edges(F):N.setdefault(a,[]).append(b);N.setdefault(b,[]).append(a)
    k=[i for i,n in N.items() if len(n)==2];A=np.array([N[i] for i in k]);k=np.array(k);V=V.copy()
    for _ in range(it):V[k]=V[k]*.4+V[A].mean(1)*.6
    M=[set() for _ in V]
    for f in F:
        for i in range(len(f)):M[f[i]].add(f[(i+1)%len(f)]);M[f[(i+1)%len(f)]].add(f[i])
    rim=set(N);r1={j for i in rim for j in M[i]}-rim;r2={j for i in r1 for j in M[i]}-r1-rim
    for _ in range(4):
        for i in list(r1)+list(r2):V[i]=V[i]*.5+V[list(M[i])].mean(0)*.5
    return V
def shell(fn,vox,keep):
    """оболонка з відкритими краями: зливаємо трубки і зрізаємо отвори"""
    q=Mdl();fn(q);k=remesh(q,vox,9,None,((1,1,1),1));V=np.array(k.v);F=[f for f in k.f if keep(V[list(f)].mean(0))]
    # лише найбільший шматок
    p=list(range(len(V)))
    def fd(x):
        while p[x]!=x:p[x]=p[p[x]];x=p[x]
        return x
    for f in F:
        for i in f[1:]:p[fd(i)]=fd(f[0])
    from collections import Counter
    g=Counter(fd(f[0]) for f in F).most_common(1)[0][0];F=[f for f in F if fd(f[0])==g]
    u=sorted({i for f in F for i in f});m={a:i for i,a in enumerate(u)};F=[tuple(m[i] for i in f) for f in F];return smooth_rim(V[u],F),F
def soften(P,F,it=2):
    E=np.array(list({tuple(sorted((f[i],f[(i+1)%len(f)]))) for f in F for i in range(len(f))}));n=np.zeros(len(P));np.add.at(n,E.ravel(),1);rim=np.array(sorted({i for e in edges(F) for i in e}))
    for _ in range(it):
        q=np.zeros_like(P);np.add.at(q,E[:,0],P[E[:,1]]);np.add.at(q,E[:,1],P[E[:,0]]);q=P*.5+q/n[:,None]*.5;q[rim]=P[rim];P=q
    return P
def drape(V,F,cols,pin,frames=34,grow=.03,mass=.18,bend=.35,stiff=18,slack=None):
    T0=V;V=V if slack is None else slack(V)
    me=bpy.data.meshes.new('g');me.from_pydata(V.tolist(),[],F);o=bpy.data.objects.new('g',me);bpy.context.scene.collection.objects.link(o);g=o.vertex_groups.new(name='pin')
    if slack is not None: # тканини трохи більше, ніж місця: закріплені краї сходяться й вона морщиться
        o.shape_key_add(name='a');k=o.shape_key_add(name='b');k.data.foreach_set('co',T0.astype('f4').ravel());k.value=0;k.keyframe_insert('value',frame=1);k.value=1;k.keyframe_insert('value',frame=int(frames*.6))
    for i,w in enumerate(pin):
        if w>.001:g.add([i],float(w),'REPLACE')
    C_=[]
    for v,f in cols:
        q=bpy.data.meshes.new('c');q.from_pydata([tuple(p) for p in v],[],f);c=bpy.data.objects.new('c',q);bpy.context.scene.collection.objects.link(c);c.modifiers.new('c','COLLISION');c.collision.thickness_outer=.003;c.collision.cloth_friction=12;C_.append(c)
    m=o.modifiers.new('cl','CLOTH');s=m.settings;s.quality=6;s.mass=mass;s.tension_stiffness=s.compression_stiffness=stiff;s.shear_stiffness=stiff*.6;s.bending_stiffness=bend;s.vertex_group_mass='pin';s.shrink_min=-grow;s.air_damping=2;c=m.collision_settings;c.distance_min=.003;c.collision_quality=3;c.use_self_collision=False
    sc=bpy.context.scene;sc.frame_end=frames;m.point_cache.frame_end=frames
    for f in range(1,frames+1):sc.frame_set(f)
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();P=np.array([v.co[:] for v in e.vertices]);P=soften(P,F);sc.frame_set(1)
    for x in[o]+C_:bpy.data.objects.remove(x)
    return P
def tri(F):return np.array([t for f in F for t in((f[0],f[1],f[2]),(f[0],f[2],f[3])) if len(f)==4]+[f for f in F if len(f)==3])
def arms(m,f,c):
    k=1-.16*f;R=[(-.05,.040),(0,.051),(.07,.053),(.16,.048),(.25,.040),(.30,.041),(.36,.040),(.45,.031),(.52,.0255),(.56,.026)]
    for s in(1,-1):m.tube([(*arm(s,t),r*k,r*k*1.04) for t,r in R],c,14)
def boots(m):
    '''кросівки: верх і тонка підошва по контуру стопи'''
    for s in(1,-1):
        X=s*.092;U=remesh(Mdl().tube([(X,.05,-.088,.018,.02),(X,.060,-.062,.034,.046),(X,.064,-.012,.037,.050),(X,.052,.055,.040,.038),(X,.042,.115,.041,.028),(X,.037,.150,.034,.022),(X,.033,.174,.016,.014)],SH,16).tube([(X,.05,-.03,.034,.043),(X,.112,-.036,.037,.047)],SH,14).box(X,.004,.042,.072,.03,.20,SH,.014),.0055,4,2600,SH);V=np.array(U.v);k=V[:,1]<.024;V[k,1]=np.maximum(V[k,1],.002);n=len(m.v);m.v+=[tuple(p) for p in V]
        for f_ in U.f:y=V[list(f_)].mean(0)[1];m.f.append(tuple(i+n for i in f_));m.m.append(m.pid(C(0xe9e7e0) if y<.023 else SH))
def body(f):
    b=Mdl();torso(b,f,SK);arms(b,f,SK);legs(b,f,SK,0,.0);hands(b,f);k=remesh(b,.0085,3,None,SK);return np.array(k.v),k.f
def tshirt(f,cols,ease=.020,sl=.20,hem=.885):
    def fn(m):
        torso(m,f,TP,ease,1.02,1.56);m.tube([(0,1.30,.003,.170+ease-.018*f,.112+ease),(0,1.12,.0,.160+ease-.010*f,.112+ease),(0,1.0,-.004,.176+ease+.004*f,.130+ease),(0,.90,-.006,.186+ease+.012*f,.142+ease),(0,.82,-.006,.188+ease+.014*f,.144+ease)],TP,26);R=[(-.05,.046),(0,.054),(.08,.056),(.16,.053),(.28,.050),(.40,.046)]
        for s in(1,-1):m.tube([(*arm(s,t),r+ease*.35,r+ease*.75) for t,r in R if t<=sl+.14],TP,14)
    def keep(c):
        t=max((c-np.array(arm(s,0)))@np.array([s*dx,dy,0]) for s in(1,-1)) if abs(c[0])>.19 and c[1]>1.12 else 0;r=np.hypot(c[0]/.080,(c[2]-.012)/.088);return c[1]>hem and t<sl and not(c[1]>1.42 and r<1)
    V,F=shell(fn,.0105,keep);r=np.hypot(V[:,0]/.080,(V[:,2]-.012)/.088);pin=np.where((V[:,1]>1.44)&(r<1.22),1.,0);return drape(V,F,cols,pin,grow=.010,bend=.5,mass=.16,stiff=32),F
def trousers(f,B,ease=.012,lo=.045,grow=.010):
    def fn(m):
        torso(m,f,BT,ease,.84,1.10);R=[(.95,.086,.099,0),(.86,.094+.004*f,.104,-.004),(.76,.087,.095,0),(.62,.074,.081,.003),(.50,.062,.068,.004),(.40,.060,.067,-.003),(.28,.058,.066,-.008),(.16,.056,.066,-.004),(.0,.056,.068,.002)]
        for s in(1,-1):m.tube([(s*(.09 if y<.8 else .085),y,z,a+ease*.8,b+ease*.8) for y,a,b,z in R],BT,16)
    V,F=shell(fn,.0105,lambda c:lo<c[1]<1.015);pin=np.where((V[:,1]>.965)|(V[:,1]<lo+.022),1.,0);return drape(V,F,[B],pin,grow=grow,bend=1.6,mass=.30,stiff=40,slack=lambda V:np.stack([V[:,0],lo+(V[:,1]-lo)*1.055,V[:,2]],1)),F
def part(V,F,col):return dict(p=np.asarray(V,float),i=tri(F),c=np.tile(np.array(col,float),(len(V),1)))
if __name__=='__main__':
    O,f=sys.argv[1],int(sys.argv[2]);import time;t=time.time();clean();B=body(f);print('тіло',len(B[0]),round(time.time()-t,1));J=trousers(f,B);print('штани',len(J[0]),round(time.time()-t,1));T=tshirt(f,[B,J]);print('футболка',len(T[0]),round(time.time()-t,1));np.savez(f'{O}/b{f}.npz',bp=B[0],bi=tri(B[1]),tp=T[0],ti=tri(T[1]),jp=J[0],ji=tri(J[1]))
