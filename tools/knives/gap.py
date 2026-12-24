import re,json,base64,numpy as np,sys
s=open('/home/user/horrer/index.html').read()
def bgd(s):
    i=s.index('const BGD={');j=s.index('};',i);t=s[i+len('const BGD='):j+1]
    return json.loads(re.sub(r'([{,\n])\s*([A-Za-z_]\w*)\s*:',r'\1"\2":',t))
def comps(d):
    P=np.frombuffer(base64.b64decode(d['p']),np.uint16).reshape(-1,3)/65535*d['sc']+np.array(d['mn']);I=np.frombuffer(base64.b64decode(d['i']),np.uint16).reshape(-1,3)
    q=np.round(P,4);_,inv=np.unique(q,axis=0,return_inverse=True);inv=inv.ravel();par=np.arange(inv.max()+1)
    def f(a):
        while par[a]!=a: par[a]=par[par[a]];a=par[a]
        return a
    for a,b,c in inv[I]: par[f(a)]=f(b);par[f(b)]=f(c)
    return P,I,np.array([f(a) for a in inv])
if __name__=='__main__':
    D=bgd(s)
    for k in sys.argv[1:]:
        P,I,R=comps(D[k]);L=[(P[R==r].min(0),P[R==r].max(0),(R==r).sum()) for r in np.unique(R)];L.sort(key=lambda a:a[0][0]);print(k)
        for a,b,n in L[:9]: print('  ',np.round(a,2),np.round(b,2),n)
    # gaps along x
    for k,d in D.items():
        P,I,R=comps(d);T=P[I][:,:,0];lo=T.min(1);hi=T.max(1);o=np.argsort(lo);e=-1e9;g=[]
        for a,b in zip(lo[o],hi[o]):
            if a>e+.004*d['sc'] and e>-1e8: g.append((round(float(e),2),round(float(a),2)))
            e=max(e,b)
        print(k,'gaps',g)
