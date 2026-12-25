import sys,json,numpy as np,fitbox as f
for i in map(int,sys.argv[1:]):
    Q=np.array(json.load(open(f'../qk/trc{i}.json')));W=f.World(f'/home/user/horrer/m/{i}.json');D=Q[:,3:6]/np.linalg.norm(Q[:,3:6],axis=1)[:,None];v,w=W.front(Q[:,:3],D,60.);t=np.where(Q[:,6]<0,1e9,Q[:,6]);d=np.abs(np.minimum(t,60)-np.minimum(v,60));P=Q[:,:3]+D*np.minimum(v,60)[:,None];inn=(np.abs(P[:,0])<60)&(np.abs(P[:,2])<62);far=(d>.02)&(t>v)&inn;near=(d>.02)&(t<v);print('map',i,'missed inside the map',int(far.sum()),'page nearer',int(near.sum()))
    n=0
    for k in np.where(far|near)[0]:
        o,dd=Q[k,:3],D[k];
        # is the difference only an edge: tiny turns of the ray
        r=np.random.default_rng(1);o4=np.repeat(o[None],40,0);d4=dd+r.normal(0,4e-4,(40,3));d4/=np.linalg.norm(d4,axis=1)[:,None];v4,_=W.front(o4,d4,60.);mn=min(t[k],v[k]);same=(np.abs(v4-mn)<.05).mean()
        if (t[k]>v[k] and same>.9) or (t[k]<v[k] and same<.1): 
            n+=1
            if n<=4: print('  ',np.round(Q[k,:3],2).tolist(),np.round(dd,3).tolist(),'page',round(min(t[k],999),3),'file',round(v[k],3),'copy',w[k],'share of near rays with the nearer hit',same,'type',W.D('iB')[w[k],0] if w[k]>=0 else -1)
    print('   real differences',n)
