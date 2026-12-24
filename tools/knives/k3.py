from g3pic import *
import g3
def fit(r,S,i,tg,sg=(6,8,10,10),pad=1.):
    """the finger takes the pose tg as near as the metal lets it"""
    m=np.flatnonzero((GR==i)&(SA>-.002))[::2];tg=np.array(tg,float);sa=SA[m];J=J2[i];pd=np.flatnonzero(sa>J[1]+.004);md=np.flatnonzero((sa>J[0]+.002)&(sa<J[1]-.002))
    def E(v):
        X,n=fpts(i,tuple(v),m,r.side);d=S(r.w(X));pen=np.maximum(0,-d-.0014);return (pen**2).sum()*3e5/len(m)*40+(((v-tg)/sg)**2).sum()*.35+pad*(max(0,d[pd].min())/.004)**2+.6*pad*(max(0,d[md].min())/.004)**2
    best=None
    for k in (0,1,2):
        st=tg+np.array([[0,0,0,0],[4,-10,-6,0],[-4,-10,-6,0]][k]);o=minimize(E,st,method='Nelder-Mead',options=dict(maxiter=260,xatol=.3,fatol=1e-3,initial_simplex=np.array([st]*5)+np.vstack([np.zeros(4),np.diag([5,8,10,8])])))
        if best is None or o.fun<best.fun: best=o
    r.pose[i]=[float(x) for x in best.x];X,n=fpts(i,tuple(best.x),m,r.side);d=S(r.w(X))*1000;return [round(float(d[(sa>a)&(sa<b)].min()),1) for a,b in ((.006,J[0]-.003),(J[0]+.002,J[1]-.003),(J[1]+.002,9))]
def one3(a):
    kt,al,phi,zz,xx,sp=a;S=g3.SD;u=np.array([0,-1.,0]);R=Rv(B0[3]);E=R.T@(EL-np.array(B0[3][:3]));t=np.radians(al)
    b=np.cos(t)*np.array([-1.,0,0])+np.sin(t)*np.array([0,0,-1.]);fr=frame(u,b,a=0,phi=phi);q=np.array([0,0,.0135]);r=Grip(S,1,fr,(xx,-.030,zz),q,1.,al=.0018);r.press(-r.b);L=[]
    a0=r.close(0,spread=sp+3);a3=r.close(3,spread=-sp-5);p0,p3=r.pose[0][1:],r.pose[3][1:];mx=[max(x,y) for x,y in zip(p0,p3)] if a0!='blocked' and a3!='blocked' else [68,80,45]
    L=[a0,fit(r,S,1,(sp,*mx)),fit(r,S,2,(-sp,*mx)),a3]
    r.wrist(E,bend=(-46,40),turn=(-32,24));d=nrm(r.R.T@(E-r.t));cw=rig.ry(-r.pose[5][1]*D)@rig.rx(-r.pose[5][0]*D)@np.array([0,0,-1.])@d;e,n=score(r,L,cw);return e,(al,phi,zz,xx,sp),r.out(),L,round(float(cw),3),round(float(n),3)
if __name__=='__main__':
    t=time.time();ksdf(3);G=[(3,al,phi,zz,xx,sp) for al in (-24,-8,8) for phi in (-4,6) for zz in (.070,.078,.086) for xx in (-.0014,) for sp in (7,)]
    with Pool(4,init,(3,)) as p: O=p.map(one3,G,chunksize=2)
    O.sort(key=lambda o:o[0]);print(round(time.time()-t,1))
    for o in O[:7]: print(round(o[0],2),o[1],'cw',o[4],'palm',o[5],[[int(round(x)) for x in p] for p in o[2]['pose'][:4]],o[3])
    json.dump(O[:12],open(K+'s_3.json','w'));L=[]
    for o in O[:3]:
        r=load_out(o[2],3);S=ksdf(3);mk=trimesh.Trimesh(r.verts(LP,LI,LW_),LF,process=False);dm=LI[LF[:,0],0];f=LF[(dm<OFS[4])&(dm>0)];m=trimesh.Trimesh(mk.vertices,f,process=False);s2=Sdf.__new__(Sdf);Sdf.build(s2,m,.002,.03);r.sdf=lambda p:np.minimum(S(p),s2(p))
        # the thumb closes over the first and the second finger
        T=r.w(np.array([[.012,-.052,.075]]))[0];e=r.thumb(T,p0=(40,-40,-84,0,30,40),k=.6);L.append(draw(3,[r],B0[3],label=f'{o[1]} thumb {e:.2f} {[int(x) for x in r.pose[4]]}'))
    sheet(L,K+'../qk/_p3.jpg');print(round(time.time()-t,1))
