import warnings;warnings.filterwarnings('ignore')
import copy
from map2 import *
from arch import prune
from rt import RT
def test(name,g,**k):
    g=g.fin();a=copy.deepcopy(g);n0=len(g.F);t=__import__('time').time();b=prune(copy.deepcopy(g),**k);t=__import__('time').time()-t
    r=np.random.default_rng(1);lo,hi=a.V.min(0),a.V.max(0);c=(lo+hi)/2;R=np.linalg.norm(hi-lo);n=60000;d=r.normal(size=(n,3));d[:,1]=np.abs(d[:,1])*.6;d/=np.linalg.norm(d,axis=1)[:,None];o=c+d*R;tg=lo+(hi-lo)*r.random((n,3));e=tg-o;e/=np.linalg.norm(e,axis=1)[:,None]
    def hit(m):
        F=m.F[m.K[m.F[:,0]]<1.5];q=RT(m.V.astype(np.float32),F);p,tt,_,_=q.hit(o.astype(np.float32),e.astype(np.float32));N=np.cross(m.V[F[:,1]]-m.V[F[:,0]],m.V[F[:,2]]-m.V[F[:,0]]);h=p>=0;bk=np.zeros(n,bool);bk[h]=(N[p[h]]*e[h]).sum(1)>1e-9;return h,tt,bk
    h0,t0,b0=hit(a);h1,t1,b1=hit(b);bad=h0&((~h1)|(np.abs(t1-t0)>1e-3));print(name,n0,'->',len(b.F),'time',round(t,2),'changed %.4f'%(bad.sum()/max(h0.sum(),1)),'back before %.4f after %.4f'%(b0.sum()/h0.sum(),b1.sum()/h1.sum()))
if __name__=='__main__':
    for q in (.92,.84,.75):
        print(q);test('bagw',bagwall(2.4,6,0),q_=q);test('crate2',place.KIND['crate2'][0](None,0),q_=q);test('ttent',atruck('tent',0),q_=q);test('bunk',bunk(0),q_=q);test('srack',srack(0),q_=q);test('apc',apc(),q_=q);test('jet',jet(),q_=q);test('barrel',place.KIND['barrel'][0](None,0),q_=q);test('tires',place.KIND['tires'][0](None,0),q_=q);test('bagarc',bagarc(1.8,-1.5,1.5,5),q_=q)
