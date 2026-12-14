exec(open('helpers.py').read())
R=random.Random(5);res={}
def lin(c):return tuple((x/255)**2.2 for x in c)
def nz(co,f=3):return noise.noise(Vector((co.x*f,co.y*f,co.z*f)))
def tube(bm,a,b,r,seg=8):
    a=Vector(a);b=Vector(b);d=b-a
    bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r,radius2=r,depth=d.length,matrix=Matrix.Translation((a+b)/2)@d.to_track_quat('Z','Y').to_matrix().to_4x4())
# ===== вікно (проріз 1.1 x 1.5, фронт -y, центр у 0) =====
clear();bm=bmesh.new()
W,H=1.1,1.5
cube(bm,(0,-.02,H/2+.06),(W+.3,.1,.14))          # перемичка
cube(bm,(0,-.02,H/2+.16),(W+.42,.14,.08))
cube(bm,(0,-.1,-H/2-.06),(W+.36,.26,.1))         # підвіконня
cube(bm,(0,-.06,-H/2-.14),(W+.2,.14,.08))
for sx in(-1,1):cube(bm,(sx*(W/2+.07),-.02,0),(.14,.1,H+.1))  # укоси
o1=obj('frame',bm);bevel_all(o1,.012,1)
colpoly(o1,lambda co,p:tuple(x*(.85+.2*nz(co,6)) for x in lin((214,196,160))))
bm=bmesh.new()
cube(bm,(0,.03,0),(W,.02,H))                       # скло
o2=obj('glass',bm)
def gcol(co,p):
    t=(co.z+H/2)/H;g=lin((30,44,60));sky=lin((120,150,176))
    k=max(0,min(1,t*1.2-.1+.25*math.sin(co.x*3+co.z*2)))
    return tuple(g[i]*(1-k*.55)+sky[i]*k*.55 for i in range(3))
colpoly(o2,gcol)
bm=bmesh.new()
cube(bm,(0,.0,0),(W,.05,.05));cube(bm,(0,0,0),(.05,.05,H))   # хрестовина
cube(bm,(0,0,H/2-.025),(W,.06,.05));cube(bm,(0,0,-H/2+.025),(W,.06,.05))
for sx in(-1,1):cube(bm,(sx*(W/2-.025),0,0),(.05,.06,H))
for k in range(5):tube(bm,(-W/2+.18+k*.185,-.05,-H/2),(-W/2+.18+k*.185,-.05,H/2),.012,6)   # грати
tube(bm,(-W/2,-.05,-.2),(W/2,-.05,-.2),.012,6);tube(bm,(-W/2,-.05,.35),(W/2,-.05,.35),.012,6)
o3=obj('mull',bm);colpoly(o3,lambda co,p:lin((40,36,32)) if co.y<-.03 else lin((92,70,48)))
o=join([o1,o2,o3]);apply(o);bake_ao(o,.25,.85);res['winF']=export(o,'winF')
# віконниці (тонуються кольором матеріалу)
clear();bm=bmesh.new()
for sx in(-1,1):
    cx=sx*(W/2+.12+.28)
    cube(bm,(cx,-.07,0),(.56,.04,H))
    for k in range(13):cube(bm,(cx,-.095,-H/2+.1+k*.1),(.48,.015,.06),Matrix.Rotation(.5,3,'X'))
    cube(bm,(cx,-.09,0),(.56,.03,.06))
o=obj('sh',bm);bevel_all(o,.006,1)
colpoly(o,lambda co,p:tuple([.85+.15*nz(co,10)]*3))
apply(o);bake_ao(o,.1,.8);res['winS']=export(o,'winS')
# ===== ліхтар на кронштейні (фронт -y = назовні) =====
clear();bm=bmesh.new()
cube(bm,(0,.0,0),(.16,.04,.24))                    # пластина
tube(bm,(0,0,.05),(0,-.5,.05),.018);tube(bm,(0,-.02,-.08),(0,-.4,.05),.012)   # кронштейн
tube(bm,(0,-.5,.05),(0,-.5,-.05),.012)
cube(bm,(0,-.5,-.08),(.2,.2,.03));cube(bm,(0,-.5,-.42),(.18,.18,.04))
bmesh.ops.create_cone(bm,cap_ends=True,segments=4,radius1=.17,radius2=.02,depth=.12,matrix=Matrix.Translation((0,-.5,-.03))@Matrix.Rotation(math.pi/4,4,'Z'))
for sx in(-1,1):
    for sy in(-1,1):tube(bm,(sx*.085,-.5+sy*.085,-.42),(sx*.085,-.5+sy*.085,-.08),.008,5)
o=obj('lant',bm);colpoly(o,lambda co,p:tuple(x*(.8+.2*nz(co,9)) for x in lin((44,40,36))));apply(o);bake_ao(o,.1,.7);res['lantF']=export(o,'lantF')
clear();bm=bmesh.new();cube(bm,(0,-.5,-.25),(.16,.16,.3));o=obj('lg',bm)
colpoly(o,lambda co,p:tuple(x*(1-.25*abs(co.z+.25)/.15) for x in (1,.86,.55)));apply(o);res['lantG']=export(o,'lantG')
# ===== стельовий світильник (довжина 1.2) =====
clear();bm=bmesh.new()
prof=[(-.62,-.0),(-.62,.06),(-.2,.12)]
cube(bm,(0,0,.06),(1.24,.4,.06));
for sx in(-1,1):cube(bm,(0,sx*.19,0),(1.24,.03,.12))
for sx in(-1,1):cube(bm,(sx*.61,0,.0),(.03,.4,.12))
for sx in(-1,1):tube(bm,(sx*.45,0,.08),(sx*.45,0,.6),.006,4)
o=obj('cl',bm);colpoly(o,lambda co,p:lin((190,192,196)) if co.z>.0 else lin((140,142,146)));apply(o);bake_ao(o,.1,.6);res['clampF']=export(o,'clampF')
clear();bm=bmesh.new();tube(bm,(-.56,.07,-.02),(.56,.07,-.02),.025,8);tube(bm,(-.56,-.07,-.02),(.56,-.07,-.02),.025,8);o=obj('tb',bm)
colpoly(o,lambda co,p:(1,1,.97));apply(o);res['clampG']=export(o,'clampG')
# ===== навіс (сегмент 1x1, високий край на -y, низький на +y, фестони) =====
def awning(white):
    clear();bm=bmesh.new();NX=8;NY=10
    vs=[]
    for j in range(NY+1):
        row=[]
        for i in range(NX+1):
            x=i/NX-.5;y=j/NY-.5;z=.15-.3*(j/NY)-.05*math.sin(math.pi*j/NY)-.02*math.sin(math.pi*(i/NX))*(j/NY)
            row.append(bm.verts.new((x,y,z)))
        vs.append(row)
    for j in range(NY):
        for i in range(NX):bm.faces.new((vs[j][i],vs[j][i+1],vs[j+1][i+1],vs[j+1][i]))
    # фестони
    top=-.15-.0;N2=16;prev=None
    for i in range(N2+1):
        x=i/N2-.5;dep=.17+.05*abs(math.cos(i/N2*math.pi*4))
        a=bm.verts.new((x,.5,-.15));b=bm.verts.new((x,.5,-.15-dep))
        if prev:bm.faces.new((prev[0],a,b,prev[1]))
        prev=(a,b)
    o=obj('aw',bm)
    def keep(co):
        k=int((co.x+.5)*4)%2
        return (k==0)==white
    # фарбуємо: смуга
    colpoly(o,lambda co,p:tuple([(.95 if white else 1)*(.82+.18*nz(co,7))]*3))
    # видаляємо непотрібні смуги
    bm=bmesh.new();bm.from_mesh(o.data)
    dl=[f for f in bm.faces if not keep(f.calc_center_median())]
    bmesh.ops.delete(bm,geom=dl,context='FACES');bm.to_mesh(o.data);bm.free()
    apply(o);bake_ao(o,.15,.6);return export(o,'awn'+('W' if white else 'C'))
res['awnW']=awning(True);res['awnC']=awning(False)
# ===== кільце арки (внутр. радіус .5), камені-клини + замковий, фронт -y =====
clear();bm=bmesh.new();N=15
for k in range(N):
    a0=math.pi*k/N+.012;a1=math.pi*(k+1)/N-.012;r0=.5;r1=.62+(.06 if k==N//2 else 0)
    vs=[]
    for (a,r) in [(a0,r0),(a1,r0),(a1,r1),(a0,r1)]:
        for y in(-.08,0):vs.append(bm.verts.new((math.cos(a)*r,y,math.sin(a)*r)))
    f=[(0,2,4,6),(1,7,5,3),(0,1,3,2),(4,5,7,6),(0,6,7,1),(2,3,5,4)]
    for q in f:
        try:bm.faces.new([vs[i] for i in q])
        except:pass
for sx in(-1,1):cube(bm,(sx*.56,-.04,-.05),(.18,.08,.1))
o=obj('ar',bm);bmesh.ops.recalc_face_normals if False else None
bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free()
colpoly(o,lambda co,p:tuple(x*(.85+.2*nz(co,8)) for x in lin((222,204,166))))
apply(o);bake_ao(o,.1,.8);res['archR']=export(o,'archR')
# ===== кутові камені (висота 1, на кут +x+y; блоки чергуються) =====
clear();bm=bmesh.new();n=8
for k in range(n):
    z0=k/n;h=1/n-.008;L=.36 if k%2 else .22
    cube(bm,(L/2-.02,-.02,z0+h/2+.004),(L,.06,h))      # по осі x (фронт -y)
    cube(bm,(-.02,L/2-.02,z0+h/2+.004),(.06,L if k%2==0 else .22,h))
o=obj('q',bm);bevel_all(o,.01,1)
colpoly(o,lambda co,p:tuple([.9+.15*nz(co,7)]*3))
apply(o);bake_ao(o,.1,.7);res['quoin']=export(o,'quoin')
# ===== водостічна труба (висота 1) =====
clear();bm=bmesh.new()
tube(bm,(0,-.12,0),(0,-.12,.96),.05,10)
bmesh.ops.create_cone(bm,cap_ends=True,segments=10,radius1=.05,radius2=.12,depth=.1,matrix=Matrix.Translation((0,-.12,.98)))
for k in range(4):cube(bm,(0,-.06,.1+k*.25),(.14,.13,.025))
o=obj('dp',bm);colpoly(o,lambda co,p:tuple(x*(.8+.25*nz(co,5)) for x in lin((120,124,126))));apply(o);bake_ao(o,.1,.6);res['pipe']=export(o,'pipe',smooth=True)
json.dump(res,open(sys.argv[-1],'w'))
