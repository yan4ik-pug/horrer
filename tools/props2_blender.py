exec(open('helpers.py').read())
R=random.Random(11)
res={}
def lin(c):return tuple((x/255)**2.2 for x in c)
def lathe(bm,prof,seg,col=None):
    rings=[]
    for (pr,pz) in prof:
        rings.append([bm.verts.new((math.cos(i/seg*6.2832)*pr,math.sin(i/seg*6.2832)*pr,pz)) for i in range(seg)])
    for j in range(len(rings)-1):
        for i in range(seg):
            try:bm.faces.new((rings[j][i],rings[j][(i+1)%seg],rings[j+1][(i+1)%seg],rings[j+1][i]))
            except:pass
    return rings
def nz(co,f=3):return noise.noise(Vector((co.x*f,co.y*f,co.z*f)))

# ---------- амфора / ваза (висота ~1.1) ----------
clear();bm=bmesh.new()
prof=[(0,0),(.16,0),(.2,.03),(.3,.2),(.36,.42),(.34,.62),(.24,.8),(.12,.9),(.1,.98),(.15,1.04),(.16,1.08),(.12,1.08),(.09,1.0),(.08,.95)]
lathe(bm,prof,24)
# ручки
for sg in(-1,1):
    pts=[Vector((sg*.11,0,.96)),Vector((sg*.24,0,.98)),Vector((sg*.3,0,.86)),Vector((sg*.27,0,.72))]
    for k in range(3):
        a,b=pts[k],pts[k+1];d=b-a
        bmesh.ops.create_cone(bm,cap_ends=True,segments=8,radius1=.022,radius2=.022,depth=d.length+.02,matrix=Matrix.Translation((a+b)/2)@d.to_track_quat('Z','Y').to_matrix().to_4x4())
o=obj('vase',bm)
TC=lin((176,92,52))
def vcol(co,p):
    band=1.0
    if .5<co.z<.56 or .66<co.z<.69:band=.45
    pat=.75 if (.58<co.z<.64 and math.sin(math.atan2(co.y,co.x)*10)>.3) else 1
    g=.85+.2*nz(co,6)
    dirt=1-.25*max(0,.25-co.z)*4
    return tuple(x*band*pat*g*dirt for x in TC)
colpoly(o,vcol);apply(o);bake_ao(o,.3,.8);res['vase']=export(o,'vase',smooth=True)

# ---------- глечик/горщик широкий ----------
clear();bm=bmesh.new()
prof=[(0,0),(.22,0),(.3,.08),(.36,.25),(.34,.4),(.26,.5),(.22,.53),(.25,.57),(.25,.6),(.2,.6),(.18,.55),(.16,.5)]
lathe(bm,prof,22);o=obj('pot',bm)
colpoly(o,lambda co,p:tuple(x*(.85+.2*nz(co,7))*(.6 if .3<co.z<.33 else 1) for x in lin((150,84,50))))
apply(o);bake_ao(o,.3,.8);res['pot']=export(o,'pot',smooth=True)

# ---------- килим 1x1 (з китицями), візерунок у кольорах вершин ----------
clear();bm=bmesh.new()
N=48;M_=64;vs=[[bm.verts.new(((i/N-.5),(j/M_-.5),.012+.004*noise.noise(Vector((i*.3,j*.3,1))))) for i in range(N+1)] for j in range(M_+1)]
for j in range(M_):
    for i in range(N):bm.faces.new((vs[j][i],vs[j][i+1],vs[j+1][i+1],vs[j+1][i]))
# торці
for j in range(M_+1):
    pass
# китиці
for sgn in(-1,1):
    for i in range(0,N+1,2):
        x=i/N-.5;y=sgn*.5
        a=bm.verts.new((x-.004,y,.012));b=bm.verts.new((x+.004,y,.012));c=bm.verts.new((x+.004,y+sgn*.05,.004));d=bm.verts.new((x-.004,y+sgn*.05,.004))
        bm.faces.new((a,b,c,d) if sgn>0 else (d,c,b,a))
o=obj('rug',bm)
RED=lin((140,30,34));GOLD=lin((214,170,90));NAVY=lin((34,40,92));CR=lin((226,210,170))
def rcol(co,p):
    x=co.x;y=co.y;ax=abs(x);ay=abs(y)
    if ay>.5:return CR
    e=min(.5-ax,.5-ay)
    if e<.03:c=NAVY
    elif e<.05:c=GOLD
    elif e<.1:
        c=NAVY if (int((x+y)*40)%2) else RED
    elif e<.115:c=GOLD
    else:
        # центральний медальйон
        r=abs(x)/.3+abs(y)/.42
        if r<.5:c=GOLD if r<.25 else NAVY
        elif r<.56:c=CR
        elif r<1 and (int(r*12)%2)==0:c=lin((170,50,44))
        else:c=RED
        if math.sin(x*60)*math.sin(y*60)>.85:c=GOLD
    g=.9+.1*noise.noise(Vector((x*30,y*30,2)))
    return tuple(v*g for v in c)
colpoly(o,rcol);apply(o);res['rug']=export(o,'rug',smooth=True)

# ---------- картонна коробка 1x1x1 ----------
clear();bm=bmesh.new()
cube(bm,(0,0,.5),(1,1,.98))
o1=obj('cb',bm);bevel_all(o1,.02,2)
bm=bmesh.new()
cube(bm,(0,0,.992),(.12,1.01,.02))  # скотч зверху
cube(bm,(0,.5,.85),(.12,.02,.3));cube(bm,(0,-.5,.85),(.12,.02,.3))
cube(bm,(.25,.502,.55),(.22,.01,.14)) # етикетка
o2=obj('tape',bm)
CB=lin((176,132,84))
colpoly(o1,lambda co,p:tuple(x*(.88+.12*nz(co,5))*(.92 if abs(co.z-.99)<.02 and abs(co.x)<.02 else 1) for x in CB))
colpoly(o2,lambda co,p:(lin((236,232,220)) if co.y>.49 and co.z<.7 else tuple(x*.9 for x in lin((196,160,110)))))
o=join([o1,o2]);apply(o);bake_ao(o,.3,.8);res['cbox']=export(o,'cbox')

# ---------- монітор (ширина ~.62) ----------
clear();bm=bmesh.new()
cube(bm,(0,0,.29),(.62,.035,.38))       # корпус
cube(bm,(0,.03,.29),(.6,.03,.36))        # задня кришка
cube(bm,(0,.08,.12),(.06,.04,.22))       # стійка
cube(bm,(0,.04,.008),(.26,.18,.016))     # підставка
o1=obj('mon',bm);bevel_all(o1,.008,2)
bm=bmesh.new();cube(bm,(0,-.0185,.3),(.575,.002,.33))
o2=obj('scr',bm)
colpoly(o1,lambda co,p:lin((26,27,30)))
def scol(co,p):
    # робочий стіл: вікна
    x=co.x;z=co.z
    c=lin((40,96,170))
    if -.2<x<.1 and .25<z<.43:c=lin((228,230,236)) if z<.41 else lin((60,70,90))
    if -.25<x<-.21:c=lin((30,34,44))
    if .13<x<.26 and .18<z<.3:c=lin((240,200,90))
    return c
colpoly(o2,scol)
o=join([o1,o2]);apply(o);bake_ao(o,.2,.6);res['monitor']=export(o,'monitor')

# ---------- клавіатура ----------
clear();bm=bmesh.new()
cube(bm,(0,0,.012),(.44,.15,.024))
for r in range(5):
    n=[14,14,13,12,1][r]
    for k in range(n):
        if r==4:w=.2;x=0
        else:w=.024;x=-.2+k*.0295+(r*.006)
        cube(bm,(x,-.055+r*.027 if r<4 else -.055-.0,.03),(w,.022,.014))
o=obj('kb',bm)
colpoly(o,lambda co,p:lin((32,33,36)) if co.z<.024 else lin((58,60,64)) if p.normal.z<.9 else lin((70,72,78)))
apply(o);bake_ao(o,.05,.7);res['keyboard']=export(o,'keyboard')

# ---------- мишка ----------
clear();bm=bmesh.new()
r=bmesh.ops.create_uvsphere(bm,u_segments=16,v_segments=10,radius=.5)
for v in r['verts']:
    v.co=Vector((v.co.x*.06,v.co.y*.1,max(0,v.co.z)*.07+.002))
o=obj('ms',bm)
colpoly(o,lambda co,p:lin((40,40,44)) if not (abs(co.x)<.003 and co.y<0) else lin((10,10,10)))
apply(o);bake_ao(o,.05,.5);res['mouse']=export(o,'mouse',smooth=True)

# ---------- офісне крісло ----------
clear();bm=bmesh.new()
cube(bm,(0,0,.48),(.5,.48,.08))                  # сидіння
cube(bm,(0,.24,.8),(.46,.06,.55),Matrix.Rotation(-.12,3,'X'))  # спинка
bmesh.ops.create_cone(bm,cap_ends=True,segments=10,radius1=.03,radius2=.03,depth=.36,matrix=Matrix.Translation((0,0,.26)))
for k in range(5):
    a=k/5*6.2832;d=Vector((math.cos(a),math.sin(a),0))
    cube(bm,tuple(d*.17+Vector((0,0,.07))),(.34,.04,.035),Matrix.Rotation(a,3,'Z'))
    bmesh.ops.create_uvsphere(bm,u_segments=8,v_segments=5,radius=.03,matrix=Matrix.Translation(d*.32+Vector((0,0,.03))))
for sg in(-1,1):
    cube(bm,(sg*.27,-.02,.65),(.04,.3,.03));cube(bm,(sg*.27,.08,.56),(.03,.03,.16))
o=obj('ch',bm);bevel_all(o,.012,1)
colpoly(o,lambda co,p:lin((30,32,36)) if co.z<.42 else lin((44,50,60)))
apply(o);bake_ao(o,.3,.8);res['chair']=export(o,'chair')

# ---------- хмара ----------
clear();bm=bmesh.new()
for k in range(14):
    c=Vector(((R.random()-.5)*14,(R.random()-.5)*6,R.random()*2.2));r_=2.2+R.random()*2.4
    if abs(c.x)>5:r_*=.75
    rr=bmesh.ops.create_icosphere(bm,subdivisions=2,radius=r_,matrix=Matrix.Translation(c))
    for v in rr['verts']:
        v.co=c+(v.co-c)*(1+.18*noise.noise(v.co*.5))
        if v.co.z<0:v.co.z=v.co.z*.25
o=obj('cl',bm)
colpoly(o,lambda co,p:tuple([min(1,.72+.07*co.z+.06*nz(co,.4))]*3))
apply(o);bake_ao(o,3,.55);res['cloud']=export(o,'cloud',smooth=True)

# ---------- фонтан (діаметр ~4.2) ----------
clear();bm=bmesh.new()
prof=[(0,0),(2.1,0),(2.12,.05),(2.1,.8),(2.2,.85),(2.2,.95),(1.9,.95),(1.85,.9),(1.85,.3),(0,.3)]
lathe(bm,prof,40)
prof2=[(0,.3),(.35,.3),(.25,.6),(.2,1.0),(.28,1.1),(.9,1.25),(.95,1.38),(.85,1.4),(.75,1.3),(.18,1.32),(.14,1.7),(.22,1.8),(.08,1.95),(0,1.98)]
lathe(bm,prof2,28)
o=obj('fn',bm)
ST=lin((196,180,150))
colpoly(o,lambda co,p:tuple(x*(.8+.25*nz(co,4))*(.7 if co.z<.35 and (co.x**2+co.y**2)<3.4 else 1) for x in ST))
apply(o);bake_ao(o,.5,.85);res['fountain']=export(o,'fountain',smooth=True)

# ---------- кондиціонер (на стіну) ----------
clear();bm=bmesh.new()
cube(bm,(0,.2,.35),(.9,.4,.62))
for k in range(9):cube(bm,(.15,-.005,.12+k*.05),(.5,.02,.012))
bmesh.ops.create_cone(bm,cap_ends=True,segments=16,radius1=.2,radius2=.2,depth=.02,matrix=Matrix.Translation((.15,-.002,.35))@Matrix.Rotation(math.pi/2,4,'X'))
cube(bm,(-.3,.2,.02),(.08,.36,.04));cube(bm,(.3,.2,.02),(.08,.36,.04))
bmesh.ops.create_cone(bm,cap_ends=True,segments=6,radius1=.015,radius2=.015,depth=.6,matrix=Matrix.Translation((-.38,.38,-.25)))
o=obj('ac',bm);bevel_all(o,.01,1)
colpoly(o,lambda co,p:tuple(x*(.85+.15*nz(co,8))*(1-.35*max(0,.12-co.z)*4) for x in lin((206,208,204))) if co.y>-.003 or abs(co.x-.15)>.21 else lin((60,62,64)))
apply(o);bake_ao(o,.2,.8);res['ac']=export(o,'ac')

# ---------- електрощиток з трубою ----------
clear();bm=bmesh.new()
cube(bm,(0,.08,.4),(.45,.16,.6))
cube(bm,(0,-.003,.4),(.4,.01,.52))
cube(bm,(.15,-.012,.42),(.03,.012,.06))
bmesh.ops.create_cone(bm,cap_ends=True,segments=8,radius1=.035,radius2=.035,depth=2.4,matrix=Matrix.Translation((-.12,.1,1.9)))
bmesh.ops.create_cone(bm,cap_ends=True,segments=8,radius1=.035,radius2=.035,depth=.4,matrix=Matrix.Translation((-.12,.1,-.1)))
o=obj('eb',bm);bevel_all(o,.006,1)
colpoly(o,lambda co,p:tuple(x*(.8+.2*nz(co,6)) for x in (lin((120,128,120)) if co.z<.75 else lin((90,92,96)))) if not(-.02<co.y<0 and .37<co.z<.46 and co.x>.12) else lin((220,180,40)))
apply(o);bake_ao(o,.2,.8);res['ebox']=export(o,'ebox')

# ---------- мішки з піском (стінка 2м) ----------
clear();bm=bmesh.new()
for row in range(3):
    n=5-(row%2)
    for k in range(n):
        x=-0.8+k*.4+(.2 if row%2 else 0)
        rr=bmesh.ops.create_uvsphere(bm,u_segments=12,v_segments=8,radius=.5,matrix=Matrix.Translation((x,0,.13+row*.24)))
        for v in rr['verts']:
            p_=v.co-Vector((x,0,.13+row*.24))
            v.co=Vector((x,0,.13+row*.24))+Vector((p_.x*.44,p_.y*.6,p_.z*.28))*(1+.06*noise.noise(v.co*9))
o=obj('sb',bm)
colpoly(o,lambda co,p:tuple(x*(.82+.22*nz(co,9)) for x in lin((168,148,104))))
apply(o);bake_ao(o,.2,.85);res['sandbags']=export(o,'sandbags',smooth=True)

json.dump(res,open(sys.argv[-1],'w'))
