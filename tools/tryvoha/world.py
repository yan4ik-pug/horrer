import pickle,json,math,shapely,numpy as np,time
from shapely import wkb
from shapely.ops import unary_union
K=136.6*540 # метрів на градус довготи в проєкції карти (як у geo.json)
W0=21.95;N0=52.45;my=lambda l:math.degrees(math.log(math.tan(math.pi/4+math.radians(l)/2)))
def pr(c):la=np.radians(c[:,1]);return np.c_[(c[:,0]-W0)*K,(my(N0)-np.degrees(np.log(np.tan(np.pi/4+la/2))))*K]
def P(g):return shapely.make_valid(shapely.transform(g if hasattr(g,'geom_type') else wkb.loads(g),pr))
polys=lambda g:[p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon']
def ring(r):
  c=[(round(x/10),round(y/10)) for x,y in r.coords][:-1];o=[c[0][0],c[0][1]];q=c[0]
  for p in c[1:]:
    if p!=q:o+=[p[0]-q[0],p[1]-q[1]];q=p
  return o if len(o)>=6 else None
def enc(p,hole=2e4):return [r for r in [ring(p.exterior)]+[ring(i) for i in p.interiors if shapely.Polygon(i).area>hole] if r]
a=pickle.load(open('ua.pkl','rb'));land=unary_union([shapely.simplify(P(x['g']),150) for x in a if x['sub']=='region' and x['cl']=='land'])
best={}
for x in a:
  n=x['c'].get('uk') or x['n'] or '';n={'Симферополь':'Сімферополь','Керчь':'Керч'}.get(n,n)
  if x['sub']!='locality' or not n or 'громада' in n or 'округ' in n or n in('Севастополь',):continue
  g=P(x['g']);ar=g.area/1e6
  if ar>11:best[x['id']]=(ar,n,g)
C=sorted(best.values(),key=lambda t:-t[0]);k=next(x for x in a if x['sub']=='region' and x['n']=='Київ' and x['cl']=='land');g=P(k['g']);C=[(g.area/1e6,'Київ',g)]+C
C+=[(134,'Севастополь',P(x['g'])) for x in a if x['sub']=='locality' and x['n']=='Севастополь'][:1]
print(len(C),[(c[1],round(c[0])) for c in C[:45]])
big='Київ Харків Одеса Дніпро Донецьк Запоріжжя Львів Миколаїв Маріуполь Луганськ Вінниця Херсон Полтава Чернігів Черкаси Житомир Суми Хмельницький Чернівці Рівне Івано-Франківськ Тернопіль Луцьк Ужгород Кропивницький Сімферополь Севастополь'.split()
out=[];seen=set()
W=pickle.load(open('water.pkl','rb'));w=[];bb=shapely.box(-3e4,-3e4,1.38e6,9.3e5)
for t,c,n,g in W:
  if t in('stream',) or c in('drain','ditch','fairway','bay'):continue
  g=wkb.loads(g)
  if g.geom_type in('Polygon','MultiPolygon'):
    g=P(g)
    if t=='ocean':w.append((1,g))
    elif g.area>4e5:w.append((0,g))
near=shapely.buffer(land,8e3);shapely.prepare(near)
inl=[shapely.simplify(g,35) for o,g in w if not o and near.intersects(g)];sea=[shapely.simplify(g,150) for o,g in w if o];print('water',len(inl),'ocean',len(sea),shapely.total_bounds(sea))
u=unary_union([shapely.make_valid(g) for g in inl]);parts=[]
# ріжемо великі водойми на клітинки, щоб гра малювала лише близькі
def cut(g,s):
  x0,y0,x1,y1=g.bounds;r=[]
  for i in range(int(x0//s),int(x1//s)+1):
    for j in range(int(y0//s),int(y1//s)+1):
      q=g.intersection(shapely.box(i*s,j*s,(i+1)*s,(j+1)*s))
      r+=[p for p in polys(q) if p.area>3e4]
  return r
for p in polys(u):
  if p.area>5e5:parts+=cut(p,3e4)
S=unary_union([shapely.make_valid(g) for g in sea]).intersection(shapely.box(3e5,5e5,1.4e6,1e6));sp=[]
for p in polys(S):sp+=cut(p,6e4)
wat=[enc(p) for p in parts+sp if enc(p)]
P0=[]
for ar,n,g in C:
  key=(n,round(g.centroid.x/2e4),round(g.centroid.y/2e4))
  if key in seen:continue
  seen.add(key);p=max(polys(g),key=lambda p:p.area);c=p.centroid if p.contains(p.centroid) else p.representative_point()
  sm=shapely.simplify(p,70);cap=1 if n in big and ar>25 else 0
  if cap:big.remove(n)
  out.append([n,round(c.x),round(c.y),round(ar),cap,ring(sm.exterior)]);P0.append((c.x,c.y,ar))
print('missing big',big,len(out))
# дороги: кожне місто з трьома найближчими
E=set()
for i,(x,y,ar) in enumerate(P0):
  d=sorted((math.hypot(x-q[0],y-q[1]),j) for j,q in enumerate(P0) if j!=i)
  for l,j in d[:3]:
    if l<9e4:E.add((min(i,j),max(i,j)))
j=dict(c=out,w=wat,r=[v for e in sorted(E) for v in e]);json.dump(j,open('/home/user/horrer/tryvoha/world.json','w'),ensure_ascii=False,separators=(',',':'))
import os,gzip;b=open('/home/user/horrer/tryvoha/world.json','rb').read();print(len(b),len(gzip.compress(b)),'w',len(json.dumps(wat)),len(wat),'c',len(json.dumps(out)))
