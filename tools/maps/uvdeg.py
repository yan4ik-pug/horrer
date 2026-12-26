"""triangles whose picture is stretched into streaks (uv does not change in one direction): python3 uvdeg.py file.json [least area m2]"""
import sys,json,zlib,base64,numpy as np
from lod import dec,_idx,unoct
def load(f):
    o=json.load(open(f));h=o['h'];B=zlib.decompress(base64.b64decode(o['d']),-15);return o,h,B
def lib(h,B):
    L=dec(h,B,'lib');I=dec(h,B,'lI').astype(np.int32);X=np.zeros_like(I);v0=np.concatenate([[0],np.cumsum(L[:,0])]).astype(int);t0=np.concatenate([[0],np.cumsum(L[:,1]+L[:,2])]).astype(int)
    for m in range(len(L)): _idx(I,t0[m],t0[m+1]-t0[m],X);X[t0[m]:t0[m+1]]+=v0[m]
    P=dec(h,B,'lP').astype(float);s=np.repeat(L[:,3].astype(float),L[:,0].astype(int))
    return L,X,P/s[:,None] if s.max()>2 else P*s[:,None],v0,t0
def stretch(P,U,F):
    """least and greatest change of the picture per metre, area"""
    a,b=P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]];n=np.cross(a,b);A=np.linalg.norm(n,axis=1);l=np.linalg.norm(a,axis=1);e1=a/np.maximum(l,1e-9)[:,None];nn=n/np.maximum(A,1e-12)[:,None];e2=np.cross(nn,e1)
    x2,y2=(b*e1).sum(1),(b*e2).sum(1);ua,ub=U[F[:,1]]-U[F[:,0]],U[F[:,2]]-U[F[:,0]];l=np.maximum(l,1e-9);y=np.where(np.abs(y2)<1e-9,1e-9,y2)
    J1=ua/l[:,None];J2=(ub-J1*x2[:,None])/y[:,None];M=np.stack([J1,J2],2);s=np.linalg.svd(M,compute_uv=False);return s[:,1],s[:,0],A/2,nn
if __name__=='__main__':
    f=sys.argv[1];mn=float(sys.argv[2]) if len(sys.argv)>2 else .15;o,h,B=load(f);lay=h['lay'];sk=[i for i,k in enumerate(lay) if k[:3]=='atl' or k in('plain','water','glz')]
    if 'lib' in h['s']:
        L,X,P,v0,t0=lib(h,B);U=dec(h,B,'lU').astype(float)/512;M=dec(h,B,'lM');l=M[X[:,0],0];lf=(M[X[:,0],2]&128)>0;s0,s1,A,n=stretch(P,U,X);ok=~np.isin(l,sk)&~lf&(A>1e-5);bad=ok&(s0<.12)&(s1>.2)
        own=np.searchsorted(t0,np.arange(len(X)),'right')-1;kid=dec(h,B,'iB')[:,0].astype(int);cnt=np.bincount(kid,minlength=len(L));ar=np.bincount(own[bad],A[bad],minlength=len(L))
        print(f.split('/')[-1],'models',len(L),'with streaks',int((ar>.01).sum()),'area of all copies %.1f m2'%(ar*cnt).sum(),'of %.0f'%((np.bincount(own[ok],A[ok],minlength=len(L))*cnt).sum()))
        for m in np.argsort(-ar*cnt)[:14]:
            if ar[m]*cnt[m]<mn: break
            q=bad&(own==m);print('  model',m,'copies',cnt[m],'area %.2f'%ar[m],'layers',{lay[k]:round(float(A[q&(l==k)].sum()),2) for k in np.unique(l[q])},'ny %.2f'%np.average(n[q][:,1],weights=A[q]))
    if 'aU' in h['s']:
        P=dec(h,B,'aP').astype(float)/128;U=dec(h,B,'aU').astype(float)/512;M=dec(h,B,'aM');I=dec(h,B,'aI').astype(np.int32);X=np.zeros_like(I);_idx(I,0,len(I),X);l=M[X[:,0],0];lf=(M[X[:,0],2]&128)>0;s0,s1,A,n=stretch(P,U,X);ok=~np.isin(l,sk)&~lf&(A>1e-5);bad=ok&(s0<.12)&(s1>.2)
        print('  walls: streaks %.1f m2 of %.0f'%(A[bad].sum(),A[ok].sum()),{lay[k]:round(float(A[bad&(l==k)].sum()),1) for k in np.unique(l[bad])},'up/down %.1f'%A[bad&(np.abs(n[:,1])>.9)].sum())
