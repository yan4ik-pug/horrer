"""The person under the clothes: a man of 1.83 m, arms held as if carrying a rifle low."""
import numpy as np
from sdf import *
SH=np.array([.196,1.452,.012]);_u=np.array([.27,-.80,-.52]);_u/=np.linalg.norm(_u);_f=np.array([-.33,-.22,-.92]);_f/=np.linalg.norm(_f)
UA=.292;FA=.262;EL=SH+_u*UA;WR=EL+_f*FA;HD=WR+_f*.075
HIP=np.array([.098,.90,.0]);KN=np.array([.114,.487,-.012]);AN=np.array([.128,.088,.018])
mx=lambda a,s:np.array([a[0]*s,a[1],a[2]])
class Body:
    def __init__(b,w=1.,belly=0.,arm=1.):
        # height of the axis, half widths and depths: from the front and side pictures
        T=[(.83,.120,.080,.095,.005),(.90,.166,.098,.122,.0),(.97,.166,.100,.112,-.002),(1.05,.150,.100,.092,-.004),(1.13,.146,.106,.086,-.004),(1.21,.157,.114,.094,-.002),(1.29,.172,.124,.106,.0),(1.36,.180,.122,.114,.004),(1.42,.168,.102,.112,.010),(1.47,.122,.078,.094,.018),(1.515,.074,.060,.076,.024),(1.56,.060,.056,.064,.022),(1.64,.057,.054,.060,.012)]
        b.torso=Tube([(0,t[0],t[4]) for t in T],[(t[1]*w,t[1]*w,t[2]*w+belly*np.exp(-((t[0]-1.1)/.09)**2),t[3]*w) for t in T],ex=2.35)
        b.neck=Tube([(0,1.46,.024),(0,1.56,.018),(0,1.68,-.006)],[(.066,.066,.060,.070),(.060,.060,.058,.064),(.058,.058,.056,.060)])
        a=arm;b.arm={};b.leg={}
        for s in (1,-1):
            S,E,W=mx(SH,s),mx(EL,s),mx(WR,s);m=lambda A,B,t:A+(B-A)*t
            pts=[m(S,E,-.10),m(S,E,.12),m(S,E,.38),m(S,E,.62),m(S,E,.86),E,m(E,W,.10),m(E,W,.28),m(E,W,.55),m(E,W,.8),W,m(E,W,1.12)]
            r=[(.052,.052,.056,.056),(.061,.061,.064,.062),(.054,.054,.062,.058),(.047,.047,.056,.052),(.041,.041,.044,.046),(.043,.043,.043,.047),(.047,.047,.045,.046),(.049,.049,.046,.044),(.042,.042,.039,.037),(.033,.033,.029,.029),(.030,.030,.022,.023),(.031,.031,.021,.022)]
            q=[tuple(np.array(z)*a) for z in r];b.arm[s]=(Tube(pts[:6]+[m(S,E,1.04)],q[:6]+[tuple(np.array(q[5])*.8)],fwd=(0,.55,-.83)),Tube([m(E,W,-.06)]+pts[5:],[tuple(np.array(q[5])*.86)]+q[5:],fwd=(0,1,0)))
            H,K,A=mx(HIP,s),mx(KN,s),mx(AN,s);pts=[m(H,K,-.12),m(H,K,.05),m(H,K,.3),m(H,K,.6),m(H,K,.86),K,m(K,A,.14),m(K,A,.34),m(K,A,.62),m(K,A,.86),A,m(K,A,1.12)]
            r=[(.080,.080,.085,.100),(.088,.088,.090,.102),(.086,.086,.092,.090),(.072,.072,.080,.074),(.060,.060,.064,.058),(.056,.056,.060,.052),(.055,.055,.052,.058),(.058,.058,.046,.068),(.046,.046,.040,.050),(.037,.037,.036,.040),(.035,.035,.038,.042),(.035,.035,.04,.04)]
            b.leg[s]=Tube(pts,r)
    def armf(b,p,s,o=0.):
        E=mx(EL,s);return smin(smin(b.arm[s][0](p,o),b.arm[s][1](p,o),.03),ell(p,E+[.0,-.006,.008],(.040+o,.042+o,.042+o)),.03)
    def trunk(b,p,o=0.):
        d=b.torso(p,o)
        for s in (1,-1):
            S=mx(SH,s);d=smin(d,ell(p,S+[-.012*s,.004,.002],(.064+o,.062+o,.066+o)),.05);d=smin(d,cap(p,(.055*s,1.515,.03),(.15*s,1.485,.022),.034+o,.030+o),.05)
            d=smin(d,ell(p,(.078*s,1.335,-.088),(.085+o,.062+o,.042+o),rot(0,.25*s,0)),.04) # chest
            d=smin(d,ell(p,(.075*s,.925,.075),(.080+o,.085+o,.062+o)),.04)
        return d
    def limbs(b,p,o=0.,k=.03):
        d=None
        for s in (1,-1): x=np.minimum(b.armf(p,s,o),b.leg[s](p,o));d=x if d is None else np.minimum(d,x)
        return d
    def nude(b,p,o=0.):
        d=b.trunk(p,o)
        for s in (1,-1): d=smin(d,b.armf(p,s,o),.045);d=smin(d,b.leg[s](p,o),.05)
        return smin(d,b.neck(p,o),.04)
if __name__=='__main__':
    import time;t=time.time();b=Body();from rv import show
    v,F=mesh(b.nude,(-.45,.04,-.55),(.45,1.7,.25),.008,nrm=False);print(len(v),time.time()-t)
    print('E',EL,'W',WR,'H',HD);print(show([(v,F,(.72,.55,.45))],'b0.jpg',views=(0,45,90,180),px=430),time.time()-t)
