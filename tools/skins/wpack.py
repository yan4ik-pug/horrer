"""The ten new weapons -> d/10.json (T) and d/11.json (CT): model for the hands (triangles in the order body, magazine, moving part; differences + deflate) and the light one for the bots.
python3 wpack.py [out dir]"""
import numpy as np,json,base64,sys,zlib,os
from scipy.spatial import cKDTree
import models,bgun
R=lambda a,b: list(range(a,b+1))
MAG=dict(plz=R(38,47),gdk=R(49,64),srn=R(42,55),obr=R(1,6)+R(37,42),jlo=R(31,48),sps=R(61,70),srj=R(70,77),trn=[90,91],isk=[63,64],rys=R(83,87)+R(91,93))
MOV=dict(plz=[11,12],gdk=[4],srn=[24],obr=R(14,20)+R(25,31),jlo=[50],sps=[43,44],srj=[34,35],trn=R(66,74),isk=[1,3,4]+R(7,30)+R(65,70),rys=[37,38])
SIDE=[['plz','gdk','srn','obr','jlo'],['sps','srj','trn','isk','rys']]
BN=dict(plz=850,gdk=850,srn=620,obr=430,jlo=460,sps=800,srj=720,trn=760,isk=400,rys=850)
d16=lambda a:(lambda d:np.concatenate([(d&255).astype(np.uint8),(d>>8).astype(np.uint8)]).tobytes())(np.diff(np.asarray(a).astype(np.int64),prepend=0)&65535)
d8=lambda a:(np.diff(np.asarray(a).astype(np.int64),prepend=0)&255).astype(np.uint8).tobytes()
def enc(k):
    z=np.load(f'geo_{k}.npz');P=z['P'];N=z['N'];U=z['uv'];F=z['F'].astype(np.int64);m=models.load(k);I=m['I'].reshape(-1,3);d,j=cKDTree(m['raw'][I].mean(1)).query(P[F].mean(1));assert d.max()<1e-4,(k,d.max())
    p=np.asarray(m['part'])[j];g=np.where(np.isin(p,MAG[k]),1,np.where(np.isin(p,MOV[k]),2,0));o=np.argsort(g,kind='stable');F=F[o];ct=[int((g==i).sum()) for i in range(3)]
    f=F.reshape(-1);u,i=np.unique(f,return_index=True);q=u[np.argsort(i)];mp=np.full(len(P),-1);mp[q]=np.arange(len(q));F=mp[F];P,N,U=P[q],N[q],U[q]
    mn=P.min(0);sc=float((P.max(0)-mn).max());X=np.round((P-mn)/sc*65535);n8=np.round(np.clip(N,-1,1)*127).astype(np.int64)&255;U16=np.round(np.clip(U,0,1)*65535)
    raw=b''.join([d16(X[:,a]) for a in range(3)]+[d8(n8[:,a]) for a in range(3)]+[d16(U16[:,a]) for a in range(2)]+[d16(F.reshape(-1))]);co=zlib.compressobj(9,zlib.DEFLATED,-15);c=co.compress(raw)+co.flush()
    print(k,'verts',len(P),'tris',len(F),ct,'raw',len(raw)//1024,'KB packed',len(c)//1024,'KB');return dict(mn=[round(float(v),6) for v in mn],sc=round(sc,6),vc=len(P),tc=len(F),ct=ct,n=len(raw),z=base64.b64encode(c).decode())
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '/home/user/horrer/d/'
    for i,L in enumerate(SIDE):
        d=dict(GLM={k:enc(k) for k in L},BGD={k:bgun.go(k,BN[k]) for k in L});f=f'{out}{10+i}.json';json.dump(d,open(f,'w'),separators=(',',':'));print(f,os.path.getsize(f)//1024,'KB')
