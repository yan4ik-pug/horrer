"""doors that have no floor to walk on in front of them or behind them: python3 doorsides.py maps…"""
import sys,json,numpy as np
from zfj import world
from lod import dec
import zlib,base64
for i in sys.argv[1:]:
    o=json.load(open(f'/home/user/horrer/m/{i}.json'));h=o['h'];B=zlib.decompress(base64.b64decode(o['d']),-15);x0,z0,st,nx,nz,nl=h['nav'];H=dec(h,B,'nH').astype(int).reshape(int(nl),int(nx),int(nz));q=np.argwhere(H>0);E=np.stack([x0+(q[:,1]+.5)*st,(H[q[:,0],q[:,1],q[:,2]]-1)/20-3,z0+(q[:,2]+.5)*st],1);bad=[]
    for k,d in enumerate(h['dor']):
        p=np.array(d['p']);a=d['a'];n=np.array([np.sin(a),0,np.cos(a)]);t=np.array([np.cos(a),0,-np.sin(a)]);r=E-p;s=r@n;u=r@t;c=(np.abs(r[:,1])<.7)&(np.abs(u)<d['W']/2+.5);f=c&(s>.3)&(s<2.2);b=c&(s<-.3)&(s>-2.6)
        if not f.any() or not (b.any() or 'c' in d): bad.append((k,np.round(p,1).tolist(),'W',d['W'],'front',int(f.sum()),'back',int(b.sum()),'closet' if 'c' in d else ''))
    print('map',i,'doors',len(h['dor']),'bad',len(bad));[print('   ',*q) for q in bad]
