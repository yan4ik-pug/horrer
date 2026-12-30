import pyarrow.compute,pyarrow.parquet as pq,pyarrow as pa,re,requests,io,sys
B='https://overturemaps-us-west-2.s3.amazonaws.com/';S=requests.Session()
class F(io.RawIOBase):
  def __init__(s,k):s.u=B+k;s.p=0;s.n=int(S.head(s.u).headers['content-length'])
  def seekable(s):return True
  def readable(s):return True
  def tell(s):return s.p
  def size(s):return s.n
  def seek(s,o,w=0):s.p=o if w==0 else s.p+o if w==1 else s.n+o;return s.p
  def read(s,n=-1):
    if n<0:n=s.n-s.p
    if n==0:return b''
    r=S.get(s.u,headers={'Range':f'bytes={s.p}-{s.p+n-1}'},timeout=120);r.raise_for_status();s.p+=len(r.content);return r.content
out=[]
for k in re.findall('<Key>(.*?)</Key>',S.get(B+'?list-type=2&prefix=release/2026-12-16.0/theme=divisions/type=division_area/').text):
  f=pq.ParquetFile(pa.PythonFile(F(k),'r'),pre_buffer=True);m=f.metadata
  names=[m.schema.column(i).path for i in range(m.num_columns)];ix={n:names.index(n) for n in('bbox.xmin','bbox.xmax','bbox.ymin','bbox.ymax','country')}
  g=[]
  for i in range(m.num_row_groups):
    r=m.row_group(i);st=lambda n:r.column(ix[n]).statistics
    if st('bbox.xmin').min<41 and st('bbox.xmax').max>21 and st('bbox.ymin').min<53 and st('bbox.ymax').max>43:g.append(i)
  hit=0
  for i in g:
    c=f.read_row_group(i,columns=['country','bbox']);
    if not any(a=='UA' for a in c['country'].to_pylist()):continue
    t=f.read_row_group(i,columns=['id','division_id','subtype','class','country','region','names','geometry'])
    t=t.filter(pa.compute.equal(t['country'],'UA'))
    for r in t.to_pylist():out.append(dict(id=r['id'],sub=r['subtype'],cl=r['class'],reg=r['region'],n=r['names']['primary'],c=dict(r['names']['common'] or []),g=r['geometry']));hit+=1
  print(k[-50:],m.num_row_groups,len(g),hit,flush=True)
import pickle,collections;pickle.dump(out,open('ua.pkl','wb'));print(collections.Counter((o['sub'],o['cl']) for o in out))
