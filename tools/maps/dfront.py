"""things that stand in front of doors: python3 dfront.py map2 [depth]"""
import sys,pickle,importlib,numpy as np,math
n=sys.argv[1];importlib.import_module(n);M,N,*_=pickle.load(open(n+'_1.pk','rb'));DP=float(sys.argv[2]) if len(sys.argv)>2 else 1.0
ops={i:q for i,q in enumerate(M.ops)}
def corners(c): a,s=math.cos(c['a']),math.sin(c['a']);return [(c['x']+u*c['hx']*a+v*c['hz']*s,c['z']-u*c['hx']*s+v*c['hz']*a) for u in (-1,0,1) for v in (-1,0,1)]
for i,q in enumerate(M.dor['L']):
    O,X,Nn=q['O'],q['X'],q['N']
    for sd in ((1,) if q['cl'] else (1,-1)):
        hit=[]
        for c in M.col:
            if c['y1']<O[1]+.3 or c['y0']>O[1]+1.6 or math.hypot(c['x']-O[0],c['z']-O[2])>5: continue
            # samples of the region against the box
            a,s=math.cos(c['a']),math.sin(c['a']);k=0
            for t in np.linspace(.12+(q.get('th') or 0 if sd<0 else 0),DP,8):
                for u in np.linspace(-q['W']/2+.05,q['W']/2-.05,9):
                    P=O+Nn*t*sd+X*u;dx,dz=P[0]-c['x'],P[2]-c['z']
                    if abs(dx*a-dz*s)<c['hx'] and abs(dx*s+dz*a)<c['hz']: k+=1
            if k: hit.append((k,round(c['x'],2),round(c['z'],2),round(c['hx'],2),round(c['hz'],2),round(c['a'],2),round(c['y0'],2),round(c['y1'],2),'m%d f%d'%(c['m'],c['f'])))
        if hit: print('door',i,'closet' if q['cl'] else 'pass %s'%q.get('ar'),np.round(O,1),'side',sd,hit)
