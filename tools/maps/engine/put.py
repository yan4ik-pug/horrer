# puts the ready map and its surfaces into the game: python3 put.py 0 mk/out
import sys,json,os,shutil,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
S='/tmp/claude-0/s/820588600785/scratchpad/';G='/home/user/horrer/';i=sys.argv[1];out=S+'mk/'+(sys.argv[2] if len(sys.argv)>2 else 'out');sys.path.insert(0,S+'mk')
o=json.load(open(f'{out}/{i}.json'));h=o['h']
if 'lay' not in h:
    from geo import LAY,TILE
    t=dict(TILE);t['pave']=2.9;h['lay']=list(LAY);h['tile']=[t[k] for k in LAY];h['sc']=[2.35,2.0915,1.692]
json.dump(o,open(f'{G}m/{i}.json','w'),separators=(',',':'));cwd=os.getcwd();os.chdir(S+'mk');import sway;print('leaves in the wind',sway.run(f'{G}m/{i}.json'));import uvfix;print('streaks',uvfix.run(f'{G}m/{i}.json',1));os.chdir(cwd)
for k in 'lg': shutil.copy(f'{out}/{i}{k}.jpg',f'{G}m/{i}{k}.jpg')
def tx(n):
    f=f'{G}t2/{n}.webp'
    if os.path.exists(f) and '-t' not in sys.argv: return n,os.path.getsize(f)
    a=np.load(f'{S}mk/tex/{n}.npz');c,q=a['c'],a['h'];im=np.zeros((c.shape[0],c.shape[1]*2,3),np.uint8);im[:,:c.shape[1]]=c;im[:,c.shape[1]:]=q[...,None] if q.ndim==2 else q;Image.fromarray(im).save(f,quality=72,method=6);return n,os.path.getsize(f)
with ThreadPoolExecutor(4) as ex: r=list(ex.map(tx,h['lay']))
print(r,sum(v for _,v in r)//1024,'KB');print({k:os.path.getsize(f'{G}m/{i}{k}')//1024 for k in ('.json','l.jpg','g.jpg')})
