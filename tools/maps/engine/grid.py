# walk grid around a place: python3 grid.py map x z r
import sys,json,zlib,base64,numpy as np
i,x,z,r=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]) if len(sys.argv)>4 else 5
o=json.load(open(f'/home/user/horrer/m/{i}.json'));h=o['h'];B=zlib.decompress(base64.b64decode(o['d']),-15)
def sec(k):
    a,n,c,t,d=h['s'][k];t=np.dtype('<'+t if t[1]!='1' else t);w=t.itemsize;b=np.frombuffer(B,np.uint8,n*c*w,a).reshape(w,-1).T.copy().view(t).reshape(c,n)
    if d: b=np.cumsum(b.astype(np.int64),1).astype(t)
    return b.T
X0,Z0,st,A,C,L=h['nav'];H=sec('nH').reshape(L,A,C);W=sec('nW').reshape(L,A,C)
a0,a1=int((x-r-X0)*2),int((x+r-X0)*2);c0,c1=int((z-r-Z0)*2),int((z+r-Z0)*2)
for l in range(L):
    if not H[l,a0:a1,c0:c1].any(): continue
    print('level',l,'columns x from',X0+a0/2,'to',X0+a1/2)
    for c in range(c0,c1): print('%6.1f '%(Z0+c/2)+' '.join('%4.1f'%((H[l,a,c]-1)/20-3) if H[l,a,c] else '  . ' for a in range(a0,a1)))
bx=sec('bx');rp=sec('rp')
for b in bx:
    if abs(b[0]-x)<r+b[2] and abs(b[1]-z)<r+b[3] and b[5]<4 and b[2]<8 and b[3]<8: print('box',[round(float(v),2) for v in b])
for b in rp:
    if b[0]<x+r and b[2]>x-r and b[1]<z+r and b[3]>z-r: print('ramp',[round(float(v),2) for v in b])
