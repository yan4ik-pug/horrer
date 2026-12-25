"""marks the leaves that move in the wind (plants, nets, cloth) in a finished map file; signs and grates stay still"""
import sys,json,zlib,base64,numpy as np
from lod import dec,_idx
MOVE=('crown','frond','ivy','grass','carp1','carp2','pine','net','leaf','fern','reed','vine','lily','flag','banan','monst','boug','citr','cypr','date','canop','hmoss','bambl','helic','maple','birch','oakg','creep','flow')
def cells(n): return json.load(open({'atl':'cell.json','atlp':'cellp.json'}.get(n,'cell'+n[3:]+'.json')))
def run(f):
    o=json.load(open(f));h=o['h'];B=bytearray(zlib.decompress(base64.b64decode(o['d']),-15));lay=h['lay'];at=[i for i,k in enumerate(lay) if k[:3]=='atl'][0];C=[v for k,v in cells(lay[at]).items() if any(k.startswith(m) for m in MOVE)];n=[0,0]
    def mark(U,M,F):
        k=(M[F[:,0],2]&128)>0;F=F[k];uv=U[F].astype(float).mean(1)/512.;x=(uv[:,0]%1)*1024;y=((-uv[:,1])%1)*1024;w=np.zeros(len(F),bool)
        for a,b,c,d in C: w|=(x>a)&(x<a+c)&(y>b)&(y<b+d)
        w&=M[F[:,0],0]==at;M[:,2]=np.where(M[:,2]&128,M[:,2]&0xF0,M[:,2]);M[F[w].ravel(),2]|=1;n[0]+=int(w.sum());n[1]+=len(F)
    def put(k,A):
        q,r,c,t,d=h['s'][k];x=A.T.copy()
        if d: y=x.copy();y[:,1:]=x[:,1:]-x[:,:-1];x=y
        B[q:q+r*c]=x.astype(np.uint8).tobytes()
    lib=dec(h,bytes(B),'lib');U=dec(h,bytes(B),'lU').astype(int);M=dec(h,bytes(B),'lM').copy();I=dec(h,bytes(B),'lI').astype(np.int32);X=np.zeros_like(I);v0=np.concatenate([[0],np.cumsum(lib[:,0])]);t0=np.concatenate([[0],np.cumsum(lib[:,1]+lib[:,2])])
    for m in range(len(lib)): _idx(I,t0[m],t0[m+1]-t0[m],X);X[t0[m]:t0[m+1]]+=v0[m]
    mark(U,M,X);put('lM',M)
    if 'aM' in h['s']:
        U=dec(h,bytes(B),'aU').astype(int);M=dec(h,bytes(B),'aM').copy();I=dec(h,bytes(B),'aI').astype(np.int32);X=np.zeros_like(I);_idx(I,0,len(I),X);assert X.max()<len(U),(X.max(),len(U));mark(U,M,X);put('aM',M)
    assert len(B)==h['n'];o['d']=base64.b64encode(zlib.compress(bytes(B),9)[2:-4]).decode();json.dump(o,open(f,'w'),separators=(',',':'));return n
if __name__=='__main__':
    for f in sys.argv[1:]: print(f,'moving',run(f))
