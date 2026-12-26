"""models of a finished layout (mapN_1.pk) built anew with the present kits: python3 pkup.py map3 [write "kinds;…"]
lists every model whose shape is another one now; with write the named kinds (texts of the keys, * = all) are put in and the big mesh is gathered anew (same copies, same order)"""
import sys,pickle,importlib,numpy as np,time,os
t0=time.time();name=sys.argv[1];wr='write' in sys.argv;T=sys.argv[3].split(';') if wr else [];m=importlib.import_module(name)
import place,facp,kit1,bake,mk1,arch
M,N,D,vo,v,nb=pickle.load(open(f'{name}_1.pk','rb'));print(name,'loaded',round(time.time()-t0,1),'models',len(M.lib),'copies',len(M.inst),flush=True)
def new(k):
    if not isinstance(k,tuple): return None
    if k[0]=='awn': return kit1.awning(k[2],1.1 if k[2]<2.5 else 1.4,.42 if k[2]<2.5 else .5,('b5452f','2f6f7a','c08a2e','5a7a4a')[k[1]],seed=k[1])
    if k[0]=='lampw': return __import__('kitp').lampwall(k[1])
    if k[0]=='canopy' and len(k)==2: return facp.canopy(k[1],1.1 if k[1]==2. else 1.3 if k[1]==2.4 else 1.6)
    if len(k)==1 and str(k[0])[:1]=='L':
        q=place.LK.get(k[0][1:]);return q[0]() if q else dict(bulb=place.bulb,lantern=place.lantern,hang=place.hanglamp).get(k[0][1:],lambda:None)()
    if len(k)==3 and k[0] in place.KIND: return place.KIND[k[0]][0](k[1],k[2])
import inspect;print('copies' ,sum(1 for q in M.inst),flush=True)
n={};up=[];bad=[];OLDN={k:len(g.V) for k,g in M.lib.items()}
for q in M.inst: n[q['k']]=n.get(q['k'],0)+1
fam={}
for k,g in M.lib.items():
    if k not in n: continue
    try: g2=new(k)
    except Exception as e: bad.append((str(k)[:40],repr(e)[:80]));continue
    if g2 is None: fam.setdefault('no builder',[]).append(k);continue
    g2=arch.fin_(g2);g2=arch.prune(g2) if k[0] not in('intr','vault','uniq') else g2
    if hasattr(g,'S'):
        if len(g2.V)==len(g.V): g2.S=g.S
        else: bad.append((str(k)[:40],'two colours, other corners'));continue
    mk1.tint(type('X',(),{'g':g2,'lib':{}})(),getattr(m,'TF',None))
    a=(len(g.V),len(g.F));b=(len(g2.V),len(g2.F));same=a==b and np.abs(g.V-g2.V).max()<1e-4 and (g.F==g2.F).all() and np.abs(g.U-g2.U).max()<1e-3 and np.abs(g.T-g2.T).max()<2e-3
    if same: continue
    bb=max(np.abs(g.V.min(0)-g2.V.min(0)).max(),np.abs(g.V.max(0)-g2.V.max(0)).max());d=np.abs(g.V-g2.V).max() if a==b else -1;tt=np.abs(g.T-g2.T).max() if a==b else -1
    up.append(k);print('changed',str(k)[:44].ljust(46),'corners',a[0],b[0],'faces',a[1],b[1],'box',round(float(bb),3),'most',round(float(d),3),'tint',round(float(tt),3),'copies',n[k],flush=True)
    if wr and any(t=='*' or t in str(k) for t in T): M.lib[k]=g2
print('failed',bad[:12],len(bad));q=sorted({str(k[0]) for k in fam.get('no builder',[])});print('no builder',len(q),' '.join(q)[:1500]);print('time',round(time.time()-t0,1))
if wr:
    D2=bake.gather(M);na=len(M.g.V);vo=np.zeros(len(D2['V']),int);b=M.g.blk;vo[:na]=np.searchsorted(b,np.arange(na),side='right')-1;assert nb==len(b)-1
    for i,q in enumerate(M.inst): vo[q['v0']:q['v0']+q['nv']]=nb+i
    o=D;va=np.concatenate([[na],np.cumsum([len(M.lib[q['k']].V) for q in M.inst])+na]);assert all(np.array_equal(o[k][:na],D2[k][:na]) for k in 'VNULBTMKCQ');ch=set(up);a_=na;w=0
    for i,q in enumerate(M.inst):
        if q['k'] in ch: a_+=OLDN[q['k']];continue
        z=q['nv'];w+=not(np.array_equal(o['V'][a_:a_+z],D2['V'][q['v0']:q['v0']+z]) and np.array_equal(o['T'][a_:a_+z],D2['T'][q['v0']:q['v0']+z]));a_+=z
    print('other copies that differ',w,'end',a_==len(o['V']))
    print('mesh',len(D['V']),len(D['F']),'->',len(D2['V']),len(D2['F']));os.path.exists(f'{name}_1_old.pk') or os.rename(f'{name}_1.pk',f'{name}_1_old.pk');pickle.dump((M,N,D2,vo,v,nb),open(f'{name}_1.pk','wb'),protocol=4);print('written',round(time.time()-t0,1))
