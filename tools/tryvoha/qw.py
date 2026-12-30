import sys;exec(open('q.py').read().split('out=[]')[0])
import pickle,collections,concurrent.futures as cf
P='release/2026-12-16.0/theme=base/type=water/'
ks=[k for k in re.findall('<Key>(.*?)</Key>',S.get(B+'?list-type=2&prefix='+P).text)]
def one(k):
  out=[];f=pq.ParquetFile(pa.PythonFile(F(k),'r'),pre_buffer=True);m=f.metadata
  names=[m.schema.column(i).path for i in range(m.num_columns)];ix={n:names.index('bbox.'+n) for n in('xmin','xmax','ymin','ymax')}
  g=[i for i in range(m.num_row_groups) if (lambda r:r.column(ix['xmin']).statistics.min<40.3 and r.column(ix['xmax']).statistics.max>22 and r.column(ix['ymin']).statistics.min<52.4 and r.column(ix['ymax']).statistics.max>44.3)(m.row_group(i))]
  for i in g:
    b=f.read_row_group(i,columns=['bbox'])['bbox'].combine_chunks();x0,x1,y0,y1=[b.field(n).to_numpy() for n in('xmin','xmax','ymin','ymax')]
    q=(x0<40.3)&(x1>22)&(y0<52.4)&(y1>44.3)&((x1-x0>.03)|(y1-y0>.02))
    if not q.any():continue
    t=f.read_row_group(i,columns=['subtype','class','names','geometry']).filter(pa.array(q))
    for r in t.to_pylist():out.append((r['subtype'],r['class'],(r['names'] or {}).get('primary'),r['geometry']))
  return k[-40:],m.num_row_groups,len(g),out
al=[]
with cf.ThreadPoolExecutor(8) as ex:
  for a,b,c,o in ex.map(one,ks):al+=o;print(a,b,c,len(o),flush=True)
pickle.dump(al,open('water.pkl','wb'));from shapely import wkb
print(collections.Counter((a[0],a[1],wkb.loads(a[3]).geom_type) for a in al).most_common(25))
