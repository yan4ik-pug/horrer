"""python3 archst.py map4 … : passages that lead into the body of a stair (ramps are solid from top to bottom)"""
import sys,pickle,importlib,numpy as np
TH={'map0':'kit1','map1':'themep','map2':'themeb','map3':'themeo','map4':'themej','map5':'themec','map6':'themef'}
def solid_at(M,p): return bool(M.sol[int(np.clip(np.searchsorted(M.X,p[0])-1,0,M.nx-1)),int(np.clip(np.searchsorted(M.Y,p[1])-1,0,M.ny-1)),int(np.clip(np.searchsorted(M.Z,p[2])-1,0,M.nz-1))])
for m in sys.argv[1:]:
    importlib.import_module(TH[m]);M,*_=pickle.load(open(m+'_1.pk','rb'))
    for i,q in enumerate(M.arches):
        x0,z0,x1,z1=q['b'];y=q['y'];h=q.get('h',2.4);cx,cz=(x0+x1)/2,(z0+z1)/2;az=not solid_at(M,(cx,y+.6,z0-.05)) and not solid_at(M,(cx,y+.6,z1+.05))
        for s in (-1,1):
            b=(x0+.08,z0-1.3,x1-.08,z0) if az and s<0 else (x0+.08,z1,x1-.08,z1+1.3) if az else (x0-1.3,z0+.08,x0,z1-.08) if s<0 else (x1,z0+.08,x1+1.3,z1-.08)
            for r in M.ramps:
                a=r['b'];lo=(max(a[0],b[0]),max(a[1],b[1]));hi=(min(a[2],b[2]),min(a[3],b[3]))
                if lo[0]>=hi[0]-.05 or lo[1]>=hi[1]-.05: continue
                k=1 if r['ax']=='z' else 0;a0,a1=(a[1],a[3]) if k else (a[0],a[2]);Y=[r['y0']+(r['y1']-r['y0'])*(c[k]-a0)/(a1-a0) for c in (lo,hi)];bot=max(r['k'].get('bot',-9),min(r['y0'],r['y1'])-6)
                share=(hi[0]-lo[0])*(hi[1]-lo[1])/((b[2]-b[0])*(b[3]-b[1]))
                if max(Y)>y+.55 and bot<y+1.6 and not(abs(min(Y)-y)<.3 and ((k==1)==az)): print(m,'passage',i,np.round(q['b'],2).tolist(),'y',y,'h',h,'side',('z' if az else 'x')+('-' if s<0 else '+'),'stair',np.round(a,2).tolist(),round(r['y0'],1),round(r['y1'],1),'height there',np.round(Y,2).tolist(),'share',round(share,2))
