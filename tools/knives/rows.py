"""chosen grips -> rows of HGP: python3 rows.py (writes rows.json)"""
from g3pic import *
from k2 import thread
from k3 import *
from scipy.spatial.transform import Rotation as Ro
def row(r):
    v=Ro.from_matrix(np.array(r.R)).as_rotvec();f=lambda x,n:round(float(x),n)+0.
    return [f(x,4) for x in v]+[f(x,4) for x in r.t]+[r.sc]+[int(round(x)) for i in range(4) for x in r.pose[i]]+[int(round(x)) for x in r.pose[4]]+[int(round(x)) for x in r.pose[5]]
PICK={0:(0,'hammer'),1:(0,'saber'),4:(0,'hammer'),5:(0,'saber'),6:(0,'hammer'),7:(0,'hammer'),2:(1,'hammer')}
if __name__=='__main__':
    out={};L=[]
    for kt in map(int,sys.argv[1:] or '01234567'):
        O=json.load(open(K+f's_{kt}.json'));S=ksdf(kt)
        if kt==3:
            r=load_out(O[0][2],3);mk=trimesh.Trimesh(r.verts(LP,LI,LW_),LF,process=False);dm=LI[LF[:,0],0];f=LF[(dm<OFS[4])&(dm>0)];m=trimesh.Trimesh(mk.vertices,f,process=False);s2=Sdf.__new__(Sdf);Sdf.build(s2,m,.002,.03);r.sdf=lambda p:np.minimum(S(p),s2(p));T=r.w(np.array([[.012,-.052,.075]]))[0];r.thumb(T,p0=(40,-40,-84,0,30,40),k=.6)
        else:
            j,sd=PICK[kt];r,e=thumbs(kt,O[j][2],sd)
            if kt==2: print('ring',thread(r,S,3,(-.026,.085)))
        r.sdf=S;print(kt,r.stat());out[kt]=row(r);L.append(draw(kt,[r],B0[kt],label=str(kt)))
    old=json.load(open(K+'rows.json')) if os.path.exists(K+'rows.json') else {};old.update({str(a):b for a,b in out.items()});json.dump(old,open(K+'rows.json','w'));sheet(L,K+'../qk/_rows.jpg')
