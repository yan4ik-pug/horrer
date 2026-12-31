"""Волосся: смужки з намальованими пасмами, покладені по голові"""
import numpy as np
from head import *
def card_tex(W=256,H=512,col=(60,40,28),seed=3,n=230,curl=0.):
    from PIL import Image,ImageDraw
    r=np.random.default_rng(seed);A=Image.new('L',(W,H),0);C=Image.new('RGB',(W,H),tuple(int(x*.88) for x in col));da,dc=ImageDraw.Draw(A),ImageDraw.Draw(C);k=4
    for j in range(k):
        x0=j*W/k;w=W/k
        for i in range(int(n*(1.5-j*.32)/1.5)):
            x=x0+w*(.5+np.clip(r.normal(0,.21),-.44,.44));L=H*(1-min(.8,abs(r.normal(0,.24+.05*j))));t0=abs(r.normal(0,.05));f=r.uniform(-.16,.16)*w;ph=r.uniform(0,6);am=r.uniform(0,.03+curl)*w;q=[]
            for t in np.linspace(0,1,14):q.append((np.clip(x+f*t*t+am*np.sin(ph+t*(5+curl*30)),x0+1,x0+w-2),t0*H+t*max(1,L-t0*H)))
            b=r.uniform(.80,1.22);cc=tuple(int(np.clip(v*b+r.normal(0,3),0,255)) for v in col);wd=1 if i%3 else 2;da.line(q,fill=255,width=wd);dc.line(q,fill=cc,width=wd+1)
    # колір розтікається за межі пасом, щоб не було облямівки
    im=np.dstack([np.asarray(C),np.asarray(A)]);return im
def hairline(F,th):
    """нижня межа волосся за кутом"""
    a=np.abs(th);return np.interp(a,[0,.35,.62,.80,1.05,1.30,1.50,1.72,2.0,2.5,3.15],[1.7565,1.758,1.749,1.733,1.716,1.688,1.712,1.706,1.655,1.612,1.602] if not F.f else [1.757,1.755,1.744,1.728,1.710,1.690,1.708,1.700,1.655,1.612,1.602])
STY=dict( # густина рядів, довжина(верх, бік, потил), відстань, куди чесане
 short=dict(n=820,L=(.046,.024,.026),up=(.16,.02,.02),part=.3,w=.0105),crop=dict(n=760,L=(.016,.011,.012),up=(.10,.02,.02),part=0,w=.0090),slick=dict(n=620,L=(.075,.040,.040),up=(.03,.02,.02),part=9,w=.014),
 long=dict(n=430,L=(.27,.25,.24),up=(.05,.03,.03),part=.02,w=.020),bob=dict(n=430,L=(.165,.12,.10),up=(.06,.05,.05),part=.03,w=.019),pony=dict(n=620,L=(.115,.095,.075),up=(.02,.01,.01),part=8,w=.016),curly=dict(n=620,L=(.045,.035,.035),up=(.75,.5,.5),part=1,w=.022),bun=dict(n=620,L=(.115,.095,.075),up=(.02,.01,.01),part=8,w=.016))
def hair(F,style,uvr,seed=1):
    S=STY[style];r=np.random.default_rng(seed);P=[];N=[];T=[];I=[];C0=np.array([0,1.700,-.010]);ns=6 if style in('long','bob','pony','bun') else 3
    # відстань від центра голови до поверхні за напрямком
    th,y=np.meshgrid(np.linspace(-np.pi,np.pi,180),np.concatenate([np.linspace(Y0,1.76,90),np.linspace(1.762,Y1,60)]));Q=F.pos(th,y,False)[0].reshape(-1,3)-C0;rr=np.linalg.norm(Q,axis=1);D=Q/rr[:,None]
    from scipy.spatial import cKDTree
    KT=cKDTree(D)
    def Rd(d):e,i=KT.query(d,k=3);w=1/(e+1e-4);return float((rr[i]*w).sum()/w.sum())
    def top(p,m):
        d=p-C0;h=np.linalg.norm(d)
        if S['part'] in(8,9) and p[1]>1.60 and h>1e-6 and np.linalg.norm(p-[0,1.757,-.112])>.022:d=d/h;return C0+d*(Rd(d)+m)
        if h>.17 or p[1]<1.54:return p
        d=d/h;R=Rd(d)+m
        return C0+d*R if h<R else p
    def curtain(q,p):
        '''довге волосся обрамляє лице, а не закриває його'''
        if q[2]>-.005 and q[1]<1.752:
            a=.030+.046*ss(1.752,1.705,q[1]);sg=1 if p[0]>S['part'] else -1
            if q[0]*sg<a:q=np.array([sg*a,q[1],q[2]-.6*(a-q[0]*sg)])
        return q
    roots=[];g=(1+5**.5)/2;M=S['n']*3;
    for i in range(M):
        z=1-1.72*(i+.5)/M;a=2*np.pi*i/g;q=np.sqrt(1-z*z);d=np.array([q*np.sin(a),z,q*np.cos(a)]);p=C0+d*Rd(d);th=np.arctan2(p[0],p[2]);y=p[1]
        if y<hairline(F,th)+.001:continue
        roots.append((p,th))
    r.shuffle(roots);roots=roots[:S['n']];roots.sort(key=lambda q:q[0][1])
    for p,th in roots:
        yk=ss(1.735,1.770,p[1]);side=np.abs(np.sin(th))*(1-yk);bk=ss(.1,-.5,np.cos(th))*(1-yk);L=(S['L'][0]*yk+(1-yk)*(S['L'][1]*(1-bk)+S['L'][2]*bk))*r.uniform(.75,1.12);up=S['up'][0]*yk+(1-yk)*S['up'][1]
        n=(p-C0)/[.0775**2,.096**2,.1**2];n/=np.linalg.norm(n);pt=S['part']
        if pt==9 or pt==8:d=np.array([-p[0]*(3 if pt==8 else .5),.25*(pt==8)-.10,-1.]);tg=np.array([0,1.755,-.115]);d=(tg-p) if pt==8 else d
        elif pt==1:d=r.normal(size=3)
        elif style in('long','bob'):sd=1 if p[0]>pt else -1;d=np.array([sd*(1.25*yk+.10),-.55-.6*(1-yk),-.35*yk-.15*(p[2]<.03)])
        else:d=np.array([.55 if pt==.3 else .1*np.sign(p[0]),-.95*(1-yk),(.85*yk*(1 if pt==0 else .75) if p[2]>-.03 else .1)-(1-yk)*.35])
        d=d+r.normal(0,.13,3);d-=n*np.dot(d,n);d/=np.linalg.norm(d)+1e-9;w=S['w']*r.uniform(.75,1.2);c=r.integers(0,4);q=p.copy();dr=d+n*up;dr/=np.linalg.norm(dr);st=L/ns;b=len(P);off=r.uniform(.0012,.0065 if ns==3 else .0055 if pt==8 else .0105)
        if pt==8:st=np.linalg.norm(np.array([0,1.755,-.115])-p)*1.16/ns
        for k in range(ns+1):
            t=k/ns;m=off*min(1,.35+t*1.6);q2=top(q+n*0,m) if style!='curly' or k==0 else q;q2=curtain(q2,p) if style in('long','bob') else q2;nn=(q2-C0) if q2[1]>1.70 else np.array([q2[0],.02,q2[2]+.01]);nn=nn/np.linalg.norm(nn);sd=np.cross(dr,nn);sd/=np.linalg.norm(sd)+1e-9;ww=w*(1 if k<ns else .7)*(.45 if k==0 else 1)
            for e in(-.5,0,.5):P.append(q2+sd*ww*e+nn*(.0012 if e==0 else 0));N.append(nn+sd*e*.22);T.append((uvr[0]+uvr[2]*(c+.03+.94*(e+.5))/4,uvr[1]+uvr[3]*(.02+.96*t)))
            q=q2+dr*st;grav=.10 if ns==3 else (1.0 if pt!=8 else 0);dr=dr+np.array([0,-grav,0])*(1 if q[1]>1.55 else .6)+(r.normal(0,.55,3) if style=='curly' else r.normal(0,.03,3));
            if style in('long',) and q[1]<1.60:dr[2]+=.10*(1 if q[2]>-.02 else -.02)
            if pt==8:
                g_=np.array([0,1.757,-.108])-q;dr=g_
                if np.linalg.norm(g_)>.03:nq=q-C0;nq/=np.linalg.norm(nq);dr=g_/np.linalg.norm(g_);dr=dr-nq*np.dot(dr,nq);dr=dr if np.linalg.norm(dr)>.05 else np.array([0,.2,-1.])
            dr/=np.linalg.norm(dr)+1e-9
        for k in range(ns):
            for e in(0,1):a=b+k*3+e;I+=[(a,a+4,a+3),(a,a+1,a+4)]
    if style in('pony','bun'):
        o=np.array([0,1.757,-.112])
        for i in range(70):
            a=r.uniform(0,6.28);b=len(P);c=r.integers(0,4)
            for k in range(8):
                t=k/7
                if style=='pony':cc=o+np.array([.004*np.sin(t*4),-.20*t**1.35+.012*np.sin(t*3.1),-.052*np.sin(min(t*2.2,1.57))+.012*t]);R=.0065+.0165*np.sin(np.pi*min(1,t*.85+.10))
                else:an=t*4.6+i;cc=o+np.array([0,.006,-.018]);R=.021
                rd=np.array([np.cos(a),np.sin(a)*.4,np.sin(a)]) if style=='pony' else np.array([np.cos(an),np.sin(an)*np.cos(a),np.sin(an)*np.sin(a)]);rd/=np.linalg.norm(rd);tn=np.array([-np.sin(a),0,np.cos(a)]) if style=='pony' else np.cross(rd,[np.cos(a+1),np.sin(a),.3]);tn=tn/np.linalg.norm(tn)
                for e in(-.5,0,.5):P.append(cc+rd*R*r.uniform(.94,1.06)+tn*e*.017);N.append(rd+tn*e*.5);T.append((uvr[0]+uvr[2]*(c+.03+.94*(e+.5))/4,uvr[1]+uvr[3]*(.02+.96*t)))
            for k in range(7):
                for e in(0,1):q=b+k*3+e;I+=[(q,q+4,q+3),(q,q+1,q+4)]
    N=np.array(N);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;return dict(p=np.array(P),n=N,uv=np.array(T),i=np.array(I))
