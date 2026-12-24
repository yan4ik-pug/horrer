import sys;sys.path.insert(0,'/tmp/claude-0/s/820588600785/scratchpad/kf')
from gap import *
D=bgd(s)
P,I,R=comps(D['aug']);L=[(P[R==r].min(0),P[R==r].max(0),(R==r).sum(),r) for r in np.unique(R)];L.sort(key=lambda a:-a[1][0])
for a,b,n,r in L[:7]: print('aug',np.round(a,2),np.round(b,2),n)
print(D['aug']['sc'],D['aug']['mn'],D['aug']['mx'])
def move(k,sel,dx):
    global s
    d=D[k];P,I,R=comps(d);m=sel(P,R);Q=np.frombuffer(base64.b64decode(d['p']),np.uint16).reshape(-1,3).copy();v=np.round(Q[m,0].astype(float)+dx/d['sc']*65535);assert v.min()>=0 and v.max()<=65535;Q[m,0]=v.astype(np.uint16)
    n=base64.b64encode(Q.tobytes()).decode();assert s.count(d['p'])==1;s=s.replace(d['p'],n);print(k,m.sum(),'moved')
if 'write' in sys.argv:
    def sup(P,R):
        r=R[np.argmin(P[:,0])];return (R==r)&(P[:,0]>-16.2)
    move('m4s',sup,.85)
    def tip(P,R):
        out=np.zeros(len(P),bool)
        for r in np.unique(R):
            m=R==r
            if P[m][:,0].min()>35.5: out|=m
        return out
    move('aug',tip,-.5);open('/home/user/horrer/index.html','w').write(s)
