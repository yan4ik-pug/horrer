import pickle,json,shapely,re,math
from shapely import wkb
from shapely.ops import unary_union
a=pickle.load(open('ua.pkl','rb'));d=json.load(open('live/5'))
fix={'Володимир-Волинський район':'Володимирський район','Сєвєродонецький район':'Сіверськодонецький район','Кам’янський район':"Кам'янський район",'Красноградський район':'Берестинський район'}
sid={};ob={}
for s in d['states']:
  ob[s['regionName']]=s['regionId']
  for c in s['regionChildIds']:sid[fix.get(c['regionName'],c['regionName'])]=(c['regionId'],c)
iso={x['reg']:x['n'] for x in a if x['sub']=='region' and x['cl']=='land'}
U=[]
for x in a:
  if x['cl']!='land':continue
  g=wkb.loads(x['g'])
  if x['sub']=='county' and x['reg'] not in('UA-43','UA-40'):
    o=iso[x['reg']];U.append([sid.get(x['n'],('L'+x['id'][:4],0))[0],x['n'],ob[o],o,g])
  if x['sub']=='region' and x['reg'] in('UA-43','UA-40','UA-30'):
    k={'UA-43':'9999','UA-40':'sev','UA-30':'31'}[x['reg']];U.append([k,x['n'],k,x['n'],g])
print(len(U))
W=21.95;N=52.45;my=lambda l:math.degrees(math.log(math.tan(math.pi/4+math.radians(l)/2)))
def pr(c):
  import numpy as np;K=54;la=np.radians(c[:,1]);return np.c_[(c[:,0]-W)*K,(my(N)-np.degrees(np.log(np.tan(np.pi/4+la/2))))*K]
G=[shapely.make_valid(shapely.transform(u[4],pr)) for u in U]
print('valid coverage',shapely.coverage_is_valid(G))
G=[shapely.set_precision(g,.02) for g in G]
e=shapely.coverage_invalid_edges(G);print([(u[1],round(x.length,1)) for u,x in zip(U,e) if x.length>0]);ov=[(U[i][1],U[j][1],round(G[i].intersection(G[j]).area,2)) for i,j in shapely.STRtree(G).query(G,'overlaps').T if i<j];print(ov)
S=list(shapely.coverage_simplify(G,1.3))
def polys(g):return [p for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.geom_type=='Polygon']
def path(g,mina=.6):
  ps=sorted(polys(g),key=lambda p:-p.area);out=''
  for i,p in enumerate(ps):
    if i and p.area<mina:continue
    for r in [p.exterior,*[r for r in p.interiors if shapely.Polygon(r).area>1.5]]:
      c=[(round(x*10),round(y*10)) for x,y in r.coords][:-1];q=c[0];s=f'M{q[0]} {q[1]}l';t=[]
      for x,y in c[1:]:
        if (x,y)!=q:t+=[f'{x-q[0]} {y-q[1]}'];q=(x,y)
      out+=s+' '.join(t).replace(' -','-')+'z'
  return out
units=[]
for u,g in zip(U,S):
  big=max(polys(g),key=lambda p:p.area);p=shapely.maximum_inscribed_circle(big,1).coords[0]
  units.append([u[0],u[1],u[2],path(g),round(p[0]*10),round(p[1]*10)])
obl={}
for u,g in zip(U,S):obl.setdefault((u[2],u[3]),[]).append(g)
obls=[]
for (i,n),gs in obl.items():
  m=unary_union([shapely.buffer(g,.05) for g in gs]);b=max(polys(m),key=lambda p:p.area)
  hs=[r for r in b.interiors if shapely.Polygon(r).area>5];m=shapely.Polygon(b.exterior,hs)
  c=shapely.maximum_inscribed_circle(shapely.Polygon(b.exterior),1).coords[0];obls.append([i,n,path(shapely.simplify(m,.1)),round(c[0]*10),round(c[1]*10)])
# громади -> точка центрального міста чи села в тому ж районі
loc=[(x['n'],shapely.Point(*pr(shapely.get_coordinates(wkb.loads(x['g']).representative_point()))[0])) for x in a if x['sub']=='locality' and x['n']]
tree=shapely.STRtree([p for _,p in loc]);raw={u[0]:g for u,g in zip(U,G)}
strip=lambda s:re.sub(r"(ська|зька|цька|ий|а)$",'',s.lower().replace('’',"'"))
def cp(x,y):
  i=0
  while i<min(len(x),len(y)) and x[i]==y[i]:i+=1
  return i
H={};miss=[]
def add(c,g,par):
  nm=c['regionName'].replace('територіальна громада','').strip();ci=re.match(r'(?:м|смт|с)\.\s*(.+?)\s+та',nm);w=re.split(r'\s+та\s+',nm)[-1].strip().lower().replace('’',"'")
  best=(0,None)
  for o,z in {'ватутін':'багачеве','южноукра':'південноукраїнськ','южнен':'південне','сєвєродон':'сіверськодонецьк','червоногр':'шептицький','новоград-в':'звягель'}.items():
    if w.startswith(o):w=z+'xxx';ci=None
  for i in tree.query(g,'intersects'):
    n,p=loc[i];l=n.lower().replace('’',"'");k=cp(l,w);s=(100 if ci and ci[1].lower().replace('’',"'")==l else 0)+k*2-abs(len(l)-(len(w)-3))*.5
    if (k>=min(len(w)-5,len(l)-1) and k>=3 or s>90) and s>best[0]:best=(s,p)
  if best[1] is not None:H[c['regionId']]=[round(best[1].x*10),round(best[1].y*10),par]
  else:
    miss.append(nm);H[c['regionId']]=[None,None,par]
for s in d['states']:
  if s['regionId'] in('564','926','1293'):
    rr=sid[{'564':'Запорізький район','926':'Миколаївський район','1293':'Харківський район'}[s['regionId']]][0];add(s,raw[rr],rr)
  for c in s['regionChildIds']:
    for h in c['regionChildIds']:
      if c['regionId'] in raw:add(h,raw[c['regionId']],c['regionId'])
print(len(H),'miss',len(miss),miss[:12],{k:H[k] for k in('1313','351','349','1284','564','1293','926')})
b=shapely.total_bounds(S);print(b)
j=dict(w=round(b[2]*10)+60,h=round(b[3]*10)+60,proj=dict(lon=W,lat=N,k=540),units=units,obl=obls,hrom=H)
json.dump(j,open('/home/user/horrer/tryvoha/geo.json','w'),ensure_ascii=False,separators=(',',':'))
