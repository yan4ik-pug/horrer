import pyarrow.dataset as ds, pyarrow.fs as fs, pyarrow.compute as pc, pyarrow.parquet as pq, sys, os, time
from concurrent.futures import ThreadPoolExecutor
B=(-81.815,24.540,-81.725,24.605)
px=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
s3=fs.S3FileSystem(anonymous=True,region='us-west-2',proxy_options=px, tls_ca_file_path='/root/.ccr/ca-bundle.crt') 
R='overturemaps-us-west-2/release/2026-12-16.0/'
f=(pc.field('bbox','xmin')<B[2])&(pc.field('bbox','xmax')>B[0])&(pc.field('bbox','ymin')<B[3])&(pc.field('bbox','ymax')>B[1])
def go(a):
    th,ty,cols=a;t=time.time()
    d=ds.dataset(R+f'theme={th}/type={ty}/',filesystem=s3,format='parquet')
    cols=[c for c in cols if c in d.schema.names]
    T=d.to_table(columns=cols,filter=f); pq.write_table(T,ty+'.parquet'); print(ty,T.num_rows,round(time.time()-t),flush=True)
for a in [('transportation','segment',['geometry','class','subtype','names','access_restrictions']),('base','infrastructure',['geometry','class','subtype','names'])]:
    try: go(a)
    except Exception as e: print(a[1],'ERR',str(e)[:500],flush=True)
