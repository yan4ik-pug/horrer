"""glove mesh, both arm meshes and the common relief picture -> one file sk/gl.jpg (picture, packed mesh, sizes at the end, as for the agents); grips of all weapons -> hgp.js
python3 exgl.py [mesh] [grips]"""
import numpy as np,json,struct,zlib,sys,os
from scipy.spatial.transform import Rotation as Ro
OUT='/home/user/horrer/sk/gl.jpg'
d16=lambda a:(lambda d:np.concatenate([(d&255).astype(np.uint8),(d>>8).astype(np.uint8)]).tobytes())(np.diff(np.asarray(a).astype(np.int64),prepend=0)&65535)
d8=lambda a:(np.diff(np.asarray(a).astype(np.int64),prepend=0)&255).astype(np.uint8).tobytes()
def mesh():
    z=np.load('lt.npz');P,N,F,UR,UL,I,W=(z[k] for k in ('P','N','F','UR','UL','I','W'))
    f=F.reshape(-1);u,i=np.unique(f,return_index=True);p=u[np.argsort(i)];m=np.full(len(P),-1);m[p]=np.arange(len(p));F=m[F];P,N,UR,UL,I,W=(a[p] for a in (P,N,UR,UL,I,W))
    mn=P.min(0);sc=float((P.max(0)-mn).max());q=np.round((P-mn)/sc*65535);n8=np.round(N*127);b=[struct.pack('<2I4f',len(P),F.size,*mn,sc)]
    b+=[d16(q[:,k]) for k in range(3)]+[d8(n8[:,k]) for k in range(3)]+[d16(np.round(a[:,k]*65535)) for a in (UR,UL) for k in range(2)]+[I[:,k].astype(np.uint8).tobytes() for k in range(4)]+[d8(W[:,k]) for k in range(4)]+[d16(F.reshape(-1))]
    A=json.load(open('g_ar.json'))
    for k in 'LB':
        P,N=np.array(A[k]['P']),np.array(A[k]['N']);P=P.reshape(-1,3);N=N.reshape(-1,3);q=np.round((P+.45)/.6*65535);b+=[d16(q[:,j]) for j in range(3)]+[d8(np.round(N[:,j]*127)) for j in range(3)]
    raw=b''.join(b);co=zlib.compressobj(9,zlib.DEFLATED,-15);z=co.compress(raw)+co.flush();c=open('o/gl_n.jpg','rb').read();c+=b'\0'*(-len(c)%4);open(OUT,'wb').write(c+z+struct.pack('<4I',len(c),len(z),0x31544741,len(raw)));print('gl.jpg',len(c)//1024,'+',len(z)//1024,'KB, raw',len(raw)//1024)
def grips():
    def one(d):
        R=np.array(d['R']).reshape(3,3);v=Ro.from_matrix(R).as_rotvec();f=lambda x,n:(lambda s:s.replace('-0.','-.').replace('0.','.',1) if s.startswith(('0.','-0.')) else s)(repr(round(float(x),n))) if round(float(x),n)%1 else str(int(round(float(x),n)))
        return '['+','.join([f(x,4) for x in v]+[f(x,4) for x in d['t']]+[f(d['sc'],2)]+[str(int(round(x))) for q in d['pose'] for x in q])+']'
    L=[]
    for k in ['0','1','2','3','4','6','7','8','9','10','11','12','13']+['k%d'%i for i in range(8)]:
        g=json.load(open(f'g/{k}.json'));E=[one(g['r']),one(g['l']) if g.get('l') else '0']
        for s in 'bc': E.append(one(json.load(open(f'g/{k}{s}.json'))) if os.path.exists(f'g/{k}{s}.json') and k[0]!='k' else '0')
        if k=='4': E.append(one(json.load(open('g/bolt.json'))))
        while E[-1]=='0': E.pop()
        L.append(f"{k}:[{','.join(E)}]")
    s='const HGP={'+',\n'.join(L)+'};';open('hgp.js','w').write(s);print('hgp.js',len(s))
if __name__=='__main__':
    a=sys.argv[1:] or ['mesh','grips']
    if 'mesh' in a: mesh()
    if 'grips' in a: grips()
