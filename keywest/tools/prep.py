import pyarrow.parquet as pq, shapely, numpy as np, base64, io, json, math, collections
from shapely import affinity
from shapely.geometry import box, Point, LineString, Polygon
from shapely.ops import unary_union
from shapely.strtree import STRtree
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt as edt
LON,LAT=-81.779,24.5585; KX=111320*math.cos(math.radians(LAT)); KZ=110780
X0,Z0,X1,Z1=-3440,-1660,3440,1700; C=4
def load(t):
    out=[]
    for r in pq.read_table(t+'.parquet').to_pylist():
        g=shapely.transform(shapely.from_wkb(r['geometry']),lambda a:np.c_[(a[:,0]-LON)*KX,-(a[:,1]-LAT)*KZ])
        r['g']=g; out.append(r)
    return out
W=box(X0,Z0,X1,Z1)
seg,bld,wat,lan,use,inf=[load(t) for t in('segment','building','water','land','land_use','infrastructure')]
print(collections.Counter((r['subtype'],r['class']) for r in inf).most_common(25))
nx,nz=(X1-X0)//C,(Z1-Z0)//C
def burn(img,g,v):
    d=ImageDraw.Draw(img)
    for p in getattr(g,'geoms',[g]):
        if p.geom_type!='Polygon' or p.is_empty: continue
        if p.interiors:
            m=Image.new('L',img.size,0); q=ImageDraw.Draw(m)
            q.polygon([((x-X0)/C,(z-Z0)/C) for x,z in p.exterior.coords],fill=255)
            for i in p.interiors:q.polygon([((x-X0)/C,(z-Z0)/C) for x,z in i.coords],fill=0)
            img.paste(v,(0,0),m)
        else: d.polygon([((x-X0)/C,(z-Z0)/C) for x,z in p.exterior.coords],fill=v)
L=Image.new('L',(nx,nz),0); T=Image.new('L',(nx,nz),0)
def cl(g):
    g=shapely.make_valid(g); return g.intersection(W.buffer(200))
for r in lan:
    if r['subtype']=='land' and r['class'] in('island','islet','land'): burn(L,cl(r['g']),255)
for r in wat:
    if r['g'].geom_type!='LineString' and r['class'] in('canal','water','pond','bay','tidal_channel','wastewater') and r['g'].area<3e6: burn(L,cl(r['g']),0)
TY={'park':1,'dog_park':1,'recreation_ground':1,'pitch':1,'garden':1,'grass':1,'cemetery':2,'retail':3,'commercial':3,'industrial':3,'pedestrian':3,'beach_resort':4,'marina':3,'nature_reserve':5,'school':1}
for r in sorted(use,key=lambda r:-r['g'].area):
    if r['class'] in TY: burn(T,cl(r['g']),TY[r['class']])
for r in lan:
    if r['subtype']=='sand': burn(T,cl(r['g']),4)
    if r['subtype'] in('forest','wetland') and r['g'].geom_type!='LineString': burn(T,cl(r['g']),5)
for r in inf:
    g=r['g']
    if r['class']=='pier':
        g=g if g.geom_type in('Polygon','MultiPolygon') else g.buffer(2.2)
        burn(L,cl(g),255); burn(T,cl(g),6)
    if r['class'] in('runway','taxiway','apron'):
        g=g if g.geom_type in('Polygon','MultiPolygon') else g.buffer(15 if r['class']=='runway' else 7)
        burn(T,cl(g),7)
WD={'trunk':9,'primary':10,'secondary':10,'tertiary':9,'residential':7.5,'unclassified':7.5,'living_street':6.5,'unknown':6,'service':4.5}
DR=('trunk','primary','secondary','tertiary','residential','unclassified','living_street')
names=[''];roads=[];lines=[]
for r in seg:
    if r['subtype']!='road' or r['class'] not in WD or not r['g'].intersects(W): continue
    ow=0
    for a in r['access_restrictions'] or []:
        w=a.get('when') or {}
        if a['access_type']=='denied' and w.get('heading') and not w.get('mode') and not w.get('using') and not w.get('vehicle'): ow=1 if w['heading']=='backward' else 2
    n=(r['names'] or {}).get('primary') or ''
    if n not in names:names.append(n)
    roads.append((r['g'],r['class'],ow,names.index(n)))
used=collections.Counter()
for g,c,o,n in roads:
    if c in DR:
        for p in g.coords: used[p]+=1
        used[g.coords[0]]+=1;used[g.coords[-1]]+=1
E=[]
for g,c,o,n in roads:
    if c not in DR: E.append((list(g.coords),c,0,n)); continue
    cur=[g.coords[0]]
    for p in g.coords[1:]:
        cur.append(p)
        if used[p]>1: E.append((cur,c,o,n));cur=[p]
# connected component of driveable
par={}
def f(a):
    par.setdefault(a,a)
    while par[a]!=a: par[a]=par[par[a]];a=par[a]
    return a
ins=lambda p:X0+60<p[0]<X1-60 and Z0+60<p[1]<Z1-60
E=[e for e in E if ins(e[0][0]) and ins(e[0][-1])]
for e in E:
    if e[1] in DR: par[f(e[0][0])]=f(e[0][-1])
big=collections.Counter(f(e[0][0]) for e in E if e[1] in DR).most_common(1)[0][0]
nid={};R=[]
for p,c,o,n in E:
    d=c in DR
    if d and f(p[0])!=big: continue
    l=LineString(p)
    if l.length<1.5 and not d: continue
    q=[p[0]]+[a for a in l.simplify(.35).coords[1:-1]]+[p[-1]]
    if o==2:q=q[::-1]
    a=b=-1
    if d:a=nid.setdefault(q[0],len(nid));b=nid.setdefault(q[-1],len(nid))
    R.append([a,b,WD[c],1 if o else 0,n,[v for t in q for v in(round(t[0],1),round(t[1],1))]])
    burn(L,l.buffer(WD[c]/2+4),255)
print('edges',len(R),'nodes',len(nid),'oneway',sum(r[3] for r in R))
drv=[(LineString(np.array(r[5]).reshape(-1,2)),r[2],r[0]>=0) for r in R if len(r[5])>=4]
tr=STRtree([d[0] for d in drv]); main=[d[0] for d in drv if d[2]]; tm=STRtree(main)
A=np.array(L)>0; sd=np.where(A,edt(A),-edt(~A))*C
B=[];skip=0;U=.2
rng=np.random.default_rng(5)
lm=[]
for r in bld:
    g=r['g']
    if g.geom_type!='Polygon':g=max(g.geoms,key=lambda a:a.area)
    c=g.centroid
    if not ins((c.x,c.y)) or g.area<9: continue
    if not A[int((c.y-Z0)/C),int((c.x-X0)/C)]: continue
    if any(g.distance(drv[i][0])<(drv[i][1]/2 if drv[i][2] else 1.2) for i in tr.query(g.buffer(6))):
        g2=g.buffer(-1.2)
        if g2.is_empty or g2.geom_type!='Polygon' or any(g2.distance(drv[i][0])<(drv[i][1]/2-.4 if drv[i][2] else .8) for i in tr.query(g.buffer(6))): skip+=1;continue
        g=g2
    h=r['height'] or (r['num_floors'] or 1)*3.4+.8
    s=r['subtype'];t={'commercial':1,'entertainment':1,'industrial':2,'religious':3,'outbuilding':4,'service':2,'military':2,'transportation':2}.get(s,0)
    if s is None and g.area>420:t=1
    if g.area<22:t=4
    o=g.minimum_rotated_rectangle
    fr=main[tm.nearest(Point(c.x,c.y))]
    if o.geom_type=='Polygon' and g.area/o.area>.76 and g.area<900:
        o=affinity.scale(o,math.sqrt(g.area/o.area),math.sqrt(g.area/o.area)); p=list(o.exterior.coords)[:4]
    else:
        p=list(g.simplify(.6).exterior.coords)[:-1]
    if Polygon(p).exterior.is_ccw: p=p[::-1]
    # rotate so that the first edge looks at the street
    k=min(range(len(p)),key=lambda i:fr.distance(Point((p[i][0]+p[(i+1)%len(p)][0])/2,(p[i][1]+p[(i+1)%len(p)][1])/2)) + (0 if math.dist(p[i],p[(i+1)%len(p)])>3 else 99))
    p=p[k:]+p[:k]
    d=int(min(255,fr.distance(LineString([p[0],p[1]]))*2))
    B.append((c.x,c.y,[int(max(2.4,h)*10),t,d,len(p)]+[int(round(v/U)) for q in p for v in q]))
B.sort(key=lambda b:(int(b[0]//160),int(b[1]//160)))
flat=np.array([v for b in B for v in b[2]],dtype='<i2')
print('buildings',len(B),'skipped',skip,'bytes',flat.nbytes)
G=np.zeros((nz,nx,3),np.uint8);G[...,0]=np.clip(128+sd*2,0,255);G[...,1]=np.array(T)*30
bio=io.BytesIO();Image.fromarray(G).save(bio,'PNG',optimize=True)
trees=[[round(r['g'].x),round(r['g'].y)] for r in lan if r['class']=='tree' and r['g'].geom_type=='Point' and ins((r['g'].x,r['g'].y))]
o=dict(x0=X0,z0=Z0,nx=nx,nz=nz,c=C,names=names,roads=R,nodes=len(nid),trees=trees,b=base64.b64encode(flat.tobytes()).decode(),img='data:image/png;base64,'+base64.b64encode(bio.getvalue()).decode())
s='// Кі-Вест, Флорида. Дані: © OpenStreetMap contributors, Overture Maps Foundation (ODbL). Створено tools/prep.py\nconst MAP='+json.dumps(o,ensure_ascii=False,separators=(',',':'))+';\n'
open('/home/user/horrer/keywest/map.js','w').write(s);print(len(s),len(bio.getvalue()))
P=np.zeros((nz,nx,3),np.uint8);P[...]=(30,110,140);P[A]=(200,200,170);im=Image.fromarray(P);d=ImageDraw.Draw(im)
for r in R:d.line([((x-X0)/C,(z-Z0)/C) for x,z in np.array(r[5]).reshape(-1,2)],fill=(200,60,40) if r[0]>=0 else (140,140,140))
for b in B:d.point(((b[0]-X0)/C,(b[1]-Z0)/C),fill=(20,20,60))
im.save('prev.png')
for n in ['Duval Street','Truman Avenue','South Street']:
    print(n,[r[5][:2] for r in R if names[r[4]]==n][:3])
