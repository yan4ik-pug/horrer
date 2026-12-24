from kgeo import *
NEW={0:.345,1:.285,2:.222,3:.160,4:.325,5:.270,6:.385,7:.275} # length of the whole knife (before gun.scale .95)
def make(kt):
    P,N,U,F,c,s,o=load(kt);A=np.hstack([N,U]);k0=OLD[kt][0];hd=c==75
    mm=.001
    if kt in (1,4): reg=None
    elif kt==3: reg=lambda p:p[:,2]>-.030
    else: reg={0:lambda p:p[:,2]>-.008,2:lambda p:p[:,2]>-.030,5:lambda p:p[:,2]>-.004,6:lambda p:p[:,2]>-.035,7:lambda p:p[:,2]>-.030}[kt]
    if reg:
        ax,ot=(2,1) if kt==3 else (1,2);L={3:.0075}.get(kt,.0085)
        P,A,F=split(P,A,F,lambda a,b:reg(a)&reg(b)&((np.abs(a-b)[:,ax]>L)|(np.abs(a-b)[:,ot]>.022)),5)
    N,U=A[:,:3],A[:,3:];N=N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
    if kt in (0,2,5,6,7):
        # middle line and half height of the handle
        z0,z1={0:(.016,.096),2:(-.016,.100),5:(.0,.155),6:(-.022,.070),7:(.014,.120)}[kt];zs=np.linspace(z0,z1,60);lo,hi=prof(P,F,zs);lo,hi=smooth(lo,7),smooth(hi,7);yc,hh=(lo+hi)/2,np.maximum((hi-lo)/2,.008)
        a={0:(-.006,.0,.103,.108),2:(-.024,-.014,.094,.108),5:(-.004,.004,.158,.166),6:(-.028,-.018,.080,.090),7:(.010,.022,.112,.124)}[kt];Fm={0:2.15,2:2.25,5:1.42,6:1.75,7:2.0}[kt];k,pw={0:(.42,2.4),2:(.50,2.4),5:(.42,2.4),6:(.42,2.6),7:(.48,2.4)}[kt]
        def f(p):
            q=p.copy();y,z=p[:,1],p[:,2];t=np.clip((y-np.interp(z,zs,yc))/np.interp(z,zs,hh),-1.25,1.25);w=bump(z,*a);r=1-k*np.abs(t)**pw
            if kt==0: g=bump(z,-.008,-.004,.014,.018);e=ss(.092,.098,z);r=r*(1-g)+.78*g;r=r*(1-e)+.80*e # the guard and the end stay flat
            if kt==2: e=ss(.092,.106,z);r=r*(1-e)+.62*e;w=np.maximum(w,e) # the ring
            if kt==7: e=bump(z,-.032,-.024,.006,.018);w=np.maximum(w,e);r=r*(1-e)+.72*e
            q[:,0]=p[:,0]*(1+w*(Fm*r-1))
            if kt==0: q[:,2]=z+.010*ss(.020,.090,z)
            return q
        P,N=warp(P,N,f)
    if kt==1:
        def f(p):
            q=p.copy();w=ss(-.030,-.018,p[:,2]);q[:,0]=p[:,0]*(1+w*.42);return q
        P,N=warp(P,N,f)
    if kt==3:
        ys=np.linspace(-.060,.060,61);lo,hi=prof(P[:],F,ys,1,2)
        # the bar of the handle only: the stem is not its part
        lo=np.where(np.abs(ys)<.012,np.nan,lo);k=np.isfinite(lo);lo=np.interp(ys,ys[k],lo[k]);lo,hi=smooth(lo,5),smooth(hi,5);lo=np.maximum(lo,-.004);zc,hz=(lo+hi)/2,np.maximum((hi-lo)/2,.006)
        def f(p):
            q=p.copy();y,z=p[:,1],p[:,2];t=np.clip((z-np.interp(y,ys,zc))/np.interp(y,ys,hz),-1.2,1.2);w=ss(-.010,.002,z);g=ss(-.045,-.035,z)*(1-w);q[:,0]=p[:,0]*(1+w*(2.1*(1-.45*np.abs(t)**2.4)-1)+g*.25);return q
        P,N=warp(P,N,f)
    s2=NEW[kt]*.95/(P[:,2].max()-P[:,2].min());P=P*s2
    return P,N,U,F
def enc(P,N,U,F):
    mn=P.min(0);sc=float((P.max(0)-mn).max());b=lambda a:base64.b64encode(a.tobytes()).decode()
    # equal corners once
    p=np.round((P-mn)/sc*65535).astype(np.uint16);n=np.round(np.clip(N,-1,1)*127).astype(np.int8);u=np.round(np.clip(U,0,1)*65535).astype(np.uint16);K=np.hstack([p.astype(int),n.astype(int),u.astype(int)]);_,i,inv=np.unique(K,axis=0,return_index=True,return_inverse=True);inv=inv.ravel();F=inv[F];p,n,u=p[i],n[i],u[i]
    F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]
    # the order of the corners as they are used
    o=np.full(len(p),-1);k=0;S=[]
    for v in F.ravel():
        if o[v]<0: o[v]=k;k+=1;S.append(v)
    p,n,u,F=p[S],n[S],u[S],o[F];assert len(p)<65536
    return dict(mn=[round(float(x),7) for x in mn],sc=round(sc,7),p=b(p),n=b(n),u=b(u),i=b(F.astype(np.uint16)),vc=len(p),tc=len(F))
if __name__=='__main__':
    for kt in ([int(a) for a in sys.argv[1:]] or range(8)):
        P,N,U,F=make(kt);d=enc(P,N,U,F);json.dump(d,open(f'g_{kt}.json','w'));np.savez(f'kg_{kt}.npz',P=P,N=N,U=U,F=F);print(kt,OLD[kt][0],'corners',d['vc'],'faces',d['tc'],'size mm',np.round((P.max(0)-P.min(0))*1000,1),'KB',round(sum(len(d[k]) for k in 'pnui')/1024,1))
