from knives import *
# ---------- plain weapons
def wood(w,m,c0='#4a2412',c1='#a5602c',seed=0,ax=0,sc=1.):
    p=w.p[m]*sc;q=p.copy();q=q+np.stack([fbm(p*V3(1.2,5,5),5,seed+i,3)-.5 for i in range(3)],1)*.05;r=np.hypot(q[:,1]*1.+.35,q[:,2]*1.6+.13)+q[:,0]*.05;g=np.abs((r*46)%1-.5)*2;f=fbm(p*V3(3.2,60,60),6,seed+5,4);l=fbm(p*V3(1,3,3),9,seed+7,3);t=np.clip(.30*g+.5*f+.45*l-.12,0,1);po=ss(.60,.72,fbm(p*V3(5,120,120),7,seed+9,2));c=mix(hx(c0)[None],hx(c1)[None],t);return (c*(1-.38*po[:,None])).astype(np.float32),np.stack([.3+.18*f,np.full(m.sum(),.04),np.zeros(m.sum())],1).astype(np.float32)
def steel(w,m,c='#2b2d32',ro=.36,me=.85,seed=0,br=.25):
    p=w.p[m];n=fbm(p*V3(1.4,9,9),46,seed,4);k=fbm(p,11,seed+1,4);return (hx(c)[None]*(1-br+2*br*n[:,None])*(.84+.32*k[:,None])).astype(np.float32),np.stack([ro+.18*(n-.5)+.1*(k-.5),np.full(m.sum(),me),np.zeros(m.sum())],1).astype(np.float32)
def poly_(w,m,c='#202226',ro=.62,seed=0,g=.2):
    p=w.p[m];n=fbm(p,170,seed,2);k=fbm(p,10,seed+1,3);return (hx(c)[None]*(1-g+2*g*n[:,None])*(.88+.24*k[:,None])).astype(np.float32),np.stack([ro+.16*(n-.5),np.full(m.sum(),.02),np.zeros(m.sum())],1).astype(np.float32)
def setm(r,s,m,q): r[m]=q[0];s[m]=q[1]
def blank(w): return np.zeros((w.N,3),np.float32)+.15,np.tile(V3(.5,.3,0),(w.N,1)).astype(np.float32)
DO=lambda **k:dict(dict(wear=.42,edge=.5,grime=.16),**k)
def P_ak(w):
    r,s=blank(w);u,v=w.u,w.v;A=w.cls('PQ');st=A&(u>.724);hg=A&(u<.44)&(v<.105);gp=w.cls('Q');mg=A&(v>.098)&(u<.6)&~gp;rc=A&~st&~hg&~gp&~mg
    setm(r,s,rc,steel(w,rc,'#33363c',.34,.85,1));setm(r,s,mg,steel(w,mg,'#2a2c30',.4,.8,2));setm(r,s,st,wood(w,st,'#4a200e','#b0622a',3));setm(r,s,hg,wood(w,hg,'#4a200e','#b0622a',4));setm(r,s,gp,wood(w,gp,'#3c1a0c','#8a4820',5,sc=1.2));return r,s,DO(ac='#3a3d43',acm=.85,acr=.35)
def two(cp,cq=None,met=(),mc='#2c2f34',ro=.6,ac='#33363c',**k):
    def f(w):
        r,s=blank(w);A=w.cls('P');Q=w.cls('Q');setm(r,s,A,poly_(w,A,cp,ro,1));setm(r,s,Q,poly_(w,Q,cq or cp,ro,2))
        for q in met: m=q(w)&w.cls('PQ');setm(r,s,m,steel(w,m,mc,.36,.8,3))
        return r,s,DO(ac=ac,acm=.8,acr=.36,**k)
    return f
P_m4=two('#25272b','#1d1f22',[lambda w:(w.v>.165)&(w.u<.58)&(w.u>.45)],'#4a4d53',.5)
P_m4s=two('#25272b','#1d1f22',[lambda w:(w.v>.135)&(w.u<.655)&(w.u>.54),lambda w:w.u<.21],'#3a3d42',.5)
P_awp=two('#4b5636',None,[],'#33363b',.62)
P_aug=two('#3b4634','#2b2f2a',[],'#33363b',.6)
P_p90=two('#24262a','#3a3226',[],'#33363b',.55)
P_tpm=two('#27292d','#33363b',[lambda w:(w.v>.3)],'#3a3d42',.56)
P_xm=two('#24262a','#1c1e21',[lambda w:(w.u>.45)&(w.u<.68)&(w.v<.085)],'#33363c',.58)
def P_r870(w): r,s=blank(w);A=w.cls('PQ');rc=A&(w.u>.45)&(w.u<.655);wd=A&~rc;setm(r,s,rc,steel(w,rc,'#2d3035',.32,.88,1));setm(r,s,wd,wood(w,wd,'#3a1c0c','#8f542a',3));return r,s,DO(ac='#33363c',acm=.85)
P_g17=two('#1d1f22',None,[lambda w:w.v<.127],'#3b3e44',.62,wear=.5)
P_usp=two('#24262a',None,[lambda w:(w.v<.245),lambda w:w.u<.46],'#363a41',.6,wear=.4)
def P_de(w): r,s=blank(w);A=w.cls('PQ');g=A&(w.v>.215)&(w.u>.62)&~((w.v<.29)&(w.u<.655));o=A&~g;setm(r,s,o,steelb_(w,o));setm(r,s,g,poly_(w,g,'#1a1b1e',.6,2));return r,s,DO(ac='#8d9299',wear=.2,edge=.8)
def steelb_(w,m): p=w.p[m];n=fbm(p*V3(1.6,22,8),40,3,4);k=fbm(p,9,4,3);return (hx('#a4a9b0')[None]*(.74+.4*n[:,None])*(.9+.2*k[:,None])).astype(np.float32),np.stack([.2+.2*n,np.full(m.sum(),.95),np.zeros(m.sum())],1).astype(np.float32)
DW={'ak':P_ak,'m4':P_m4,'m4s':P_m4s,'awp':P_awp,'aug':P_aug,'p90':P_p90,'tpm':P_tpm,'xm':P_xm,'r870':P_r870,'g17':P_g17,'usp':P_usp,'de':P_de}
# ---------- older knives
def D19(w): r,s=blank(w);b=w.cls('P');h=w.cls('Q');setm(r,s,b,steelb_(w,b));e=ss(.0,.012,w.v-.128);r[b]=(r*(1+.16*ss(.118,.126,w.v)[:,None]))[b];setm(r,s,h,poly_(w,h,'#3c4230',.7,2));return r,s,bo('PQ','#4a4e55',None,wear=.3,acr=.35)
def handle(w,r,s,c='#17171a'): m=w.cls('Q')if w.k in('kn0','kn5') else w.cls('K');r[m]=hx(c)*(.75+.5*fbm(w.p[m],60,3,3)[:,None]);s[m]=[.5,.1,0]
def D20(w):
    r,s=base(w,'#0a0a12','#1a1a2c',18,3,.32,.5);x=np.sin((w.u*1.2+w.v*1.6)*58+4*fbm(w.p,9,4,3));t=ss(.62,.8,x);r,s=glowto(r,s,t,'#5a5aff',.75);handle(w,r,s);return r,s,bo('PQ','#2a2a5a','#6a6aff',rk=.5)
def D21(w): n=fbm(warp(w.p,6,.09,3),6,4,5);r=ramp(eq(n),[(0,'#083a26'),(.4,'#0d6a44'),(.7,'#2aa870'),(1,'#a8ffd8')]).astype(np.float32);s=np.tile(V3(.16,.1,0),(w.N,1)).astype(np.float32);handle(w,r,s,'#14261e');return r,s,bo('PQ','#c8a040','#9affd0',rk=.25,rimg=0)
def D22(w):
    r,s=base(w,'#160306','#3a060c',12,3,.3,.5)
    def d(a): a.mat(.25,0,.9);a.fill('O .33 .1 .058','#ff2a3a',.35,blur=.02);a.fill('O .33 .1 .042',None,sh=a.rad(.32,.09,.05,[(0,'#ffb0a0'),(.5,'#ff3a40'),(1,'#a00a18')]));[a.fill(f'O {x} {y} {q}','#7a0812',.5) for x,y,q in ((.32,.09,.008),(.345,.11,.011),(.325,.12,.006))];a.mat(.35,0,.3);[splash(a,x,y,q,'#d8101e',i,2) for i,(x,y,q) in enumerate(((.52,.08,.022),(.18,.1,.018),(.08,.09,.012),(.45,.13,.013)))]
    r,s=lay(w,r,s,d);handle(w,r,s);return r,s,bo('PQ','#8a0f18','#ff2a3a',rk=.6)
def D23(w):
    r,s=gold(w,3)
    def d(a): engr(a,lambda a,c,h:[a.line(f'M .56 .1 L {.02+.02*i} {.04+i*.013}',.0035,c) for i in range(9)]);a.mat(.25,.6,.5);sun(a,.5,.1,.036,'#fff4b0','#ffc83a','#ff8a1e',False)
    r,s=lay(w,r,s,d);handle(w,r,s,'#2a1c0c');return r,s,bo('PQ','#e0a624','#ffe48a',rk=.4,rimg=0)
def D34(w): r,t=tigers(w,5,'#6a2ae0','#a86aff','#0c0a12',8.5,62,.5);s=np.tile(V3(.3,.3,0),(w.N,1)).astype(np.float32);s[:,2]=ss(.1,-.3,t)*.35;handle(w,r,s);return r,s,bo('PQ','#4a1ab0','#a060ff',rk=.5)
def carb(w,c='#2a2b30',cell=.0085):
    x=np.floor(w.u/cell).astype(int);y=np.floor(w.v/cell).astype(int);t=((x+y)%4<2);f=np.where(t,(w.u/cell)%1,(w.v/cell)%1);return (hx(c)[None]*(np.where(t,.7,1.25)*(.75+.5*np.sin(f*np.pi)))[:,None]).astype(np.float32),np.tile(V3(.2,.45,0),(w.N,1)).astype(np.float32)
def D35(w): r,s=carb(w);handle(w,r,s);return r,s,bo('PQ','#8d9197','#c8ccd2',rk=.3,rimg=0)
def D63(w): t=np.clip(w.u+.2*(fbm(w.p,6,3,3)-.5),0,1);return ramp(t,[(0,'#7a2cff'),(.45,'#e83ab0'),(.8,'#ff9a20'),(1,'#ffd040')]).astype(np.float32),np.tile(V3(.18,.8,0),(w.N,1)).astype(np.float32),bo('PQ')
def D64(w):
    r,s=base(w,'#1c0406','#4a0a0c',12,3,.32,.5)
    def d(a): a.mat(.3,.4,.15);serp(a,[(.36,.075),(.30,.095),(.24,.075),(.17,.09),(.1,.055),(.03,.02)],.026,.005,RED,spikes=-1,n=100);dhead(a,.345,.075,.04,RED);serp(a,[(.5,.055),(.6,.055),(.72,.06),(.84,.1),(.95,.175)],.012,.008,RED,n=90)
    r,s=lay(w,r,s,d);return r,s,bo('PQ',None,'#ff3a2a',rk=.5)
def D65(w): r,s=facet(w,9,3,ICEC,'#f0fbff',rot(w.p,20,1,.62,1),gl=.3);return r,s,bo('PQ',None,'#c8f0ff',rk=.3)
def D66(w): r,s=gold(w,5);return r,s,bo('PQ',None,'#fff0b0',rk=.35,rimg=0)
def D67(w): r,s=galaxy(w,s=9,star=1.);m=w.cls('K');r[m]*=.35;return r,s,bo('PQK','#6a3ae8','#a86aff',rk=.7)
def D68(w): r,s=fblade(w,9,edge=.16+.34*np.clip(.36-w.u,0,1)**1.5*2.1,up=.12);r,s=H_(w,r,s,'#24100a');return r,s,bo('PQK','#e8620e','#ff9a2a',rk=.6)
def D69(w):
    r,s=storm(w,'#0a1c06','#4ab012','#7aff1a','#d0ff7a',5,5,9,.004,'#f4ffd0')
    def d(a): a.mat(.2,0,.5);[splash(a,x,y,q,'#a6ff2a',i,3) for i,(x,y,q) in enumerate(((.4,.05,.022),(.28,.05,.018),(.15,.14,.016),(.56,.05,.02),(.68,.09,.018)))]
    r,s=lay(w,r,s,d);r[w.cls('K')]*=.6;return r,s,bo('PQK','#5ac81a','#8aff2a',rk=.5)
def gem(w,c0,c1,c2): r,s=facet(w,10,3,[c0,c1,c0,c2,c1],'#ffffff',rot(w.p,20,1,.7,1),gl=.25,la=.6);return r,s
def D70(w): r,s=gem(w,'#a80a1c','#e8203a','#ff7a88');r,s=H_(w,r,s);return r,s,bo('PQK','#c8a040','#ff5a6a',rk=.4)
def D71(w): r,s=gem(w,'#0c2aa8','#2a5af0','#8ab0ff');r,s=H_(w,r,s);return r,s,bo('PQK','#c8ccd4','#6a9aff',rk=.4)
def D72(w): r,s=storm(w,'#08040f','#2a1050','#7a3aff','#b088ff',11,3,7,.003);return r,s,bo('PQ','#1c1230','#7a3aff',rk=.7)
def D73(w): r,s=facet(w,9,7,ICEC,'#f0fbff',rot(w.p,20,1,.62,1),gl=.3);m=w.cls('Q');r[m]=mix(hx('#0d1826')[None],r[m]*.8,ss(.45,.6,fbm(w.p[m],16,4,3)));return r,s,bo('PQ','#4aa8ec','#a8e4ff',rk=.35)
def D74(w): c,d=reptile(w,34,3,[(0,'#14400e'),(.4,'#2f7a1a'),(.7,'#5cb028'),(1,'#a8e84a')],.7);s=np.tile(V3(.28,.25,0),(w.N,1)).astype(np.float32);r=c.astype(np.float32);m=w.cls('K');r[m]=hx('#1c140c')*(.75+.5*fbm(w.p[m],60,3,3)[:,None]);s[m]=[.6,.05,0];return r,s,bo('PQ','#c8a040','#8aff4a',rk=.3,rimg=0)
def D75(w):
    r,s=base(w,'#0a0a14','#1c1c30',12,3,.3,.5)
    def d(a): a.mat(.25,0,1.);circ(a,3,(.03,.02,.97,w.h-.02),44,'#ff3ad8','#ffc0f4',.0028,.018);circ(a,5,(.03,.02,.97,w.h-.02),14,'#28d8ff','#c0f6ff',.0028,.018)
    r,s=lay(w,r,s,d);return r,s,bo('PQK','#ff3ad8','#ff3ad8',rk=.6)
def D77(w):
    r,s=cam2(w,['#4a5a24','#20301a','#8a7a34','#2c2412'],9,3,(.42,.22,.14))
    def d(a): a.mat(.26,.85,0);orn(a,[(.8,.07,.024,180,1,1,6,1),(.87,.09,.026,0,1,-1,6,2),(.94,.085,.024,190,1,1,6,3),(.30,.075,.016,180,1,1,5,4),(.36,.08,.015,0,1,-1,5,5),(.5,.07,.02,180,1,1,6,6),(.66,.06,.02,10,1,-1,6,7),(.6,.045,.018,190,1,1,5,8)],'#d4a62a','#fff0a8')
    r,s=lay(w,r,s,d);return r,s,dict(ac='#c8982a',acm=.9,wear=.25,edge=.5)
def hot(w,seed=0):
    n=fbm(warp(w.p,6,.08,seed),8,seed+1,5);t=np.clip(w.u*1.15-.1+.34*(n-.5),0,1);r=ramp(t,[(0,'#7a0c04'),(.14,'#ff3a08'),(.3,'#ff9a1e'),(.42,'#ffe28a'),(.5,'#ffffff'),(.6,'#a8ecff'),(.75,'#3aa8ff'),(1,'#0c3aa0')]);c,g=crk(w,8,seed+4,.03,.07,.06);r=mix(r,np.where((t<.5)[:,None],hx('#2a0a04')[None],hx('#f4fcff')[None]),np.clip(c*.8*np.abs(t-.5)*2.4,0,1));return r.astype(np.float32),np.stack([np.full(w.N,.28),np.full(w.N,.3),np.clip(.5-np.abs(t-.28)*3,0,.4)],1).astype(np.float32),dict(ac='#ff6a1e',acm=.5,wear=.15,edge=.6)
D80=lambda w:hot(w,1);D81=lambda w:hot(w,2);D82=lambda w:hot(w,3)
def D83(w):
    n=fbm(w.p*V3(1,2,2),14,3,3);t=np.clip(1-w.v/w.h*1.02+.1*(n-.5)+(w.u-.6)*.5,0,1);b=np.floor(t*9)/9;r=ramp(b,[(0,'#5a0a30'),(.2,'#c02a10'),(.4,'#ff7a1e'),(.55,'#ffd84a'),(.7,'#6ae08a'),(.85,'#3aa8f0'),(1,'#1a3ab0')]);e=np.abs(t*9-np.round(t*9));r=mix(r,hx('#101014')[None],np.clip(1-e/.05,0,1)*.6);return r.astype(np.float32),np.tile(V3(.3,.3,0),(w.N,1)).astype(np.float32),dict(ac='#c02a10',acm=.5,wear=.15,edge=.6)
SK.update({19:('kn0',D19),20:('kn0',D20),21:('kn0',D21),22:('kn0',D22),23:('kn0',D23),34:('kn0',D34),35:('kn0',D35),63:('kn1',D63),64:('kn1',D64),65:('kn1',D65),66:('kn1',D66),67:('kn2',D67),68:('kn2',D68),69:('kn2',D69),70:('kn3',D70),71:('kn3',D71),72:('kn4',D72),73:('kn5',D73),74:('kuk',D74),75:('kn6',D75),77:('ak',D77),80:('ak',D80),81:('m4',D81),82:('usp',D82),83:('aug',D83)})
# ---------- animated: neutral paint with the mask of the painted places in the third channel
def anim(w): n=fbm(w.p*V3(1,3,3),30,3,3);r=np.zeros((w.N,3),np.float32)+.62*(.94+.12*n[:,None]);s=np.tile(V3(.3,.2,1.),(w.N,1)).astype(np.float32);return r,s,dict(pc='PQK' if w.k in ('kn1','kn5','kn6') else 'PQ',ac='#8d9197',acm=.9,wear=.0,edge=.45,grime=.0)
if __name__=='__main__':
    ids=sys.argv[1:];J=[]
    for a in ids:
        if a in DW: SK[a]=(a,DW[a]);J.append((a,a,1024))
        elif a[:2]=='a_': SK[a]=(a[2:],anim);J.append((a,a[2:],512))
        else: J.append((int(a),SK[int(a)][0],512 if SK[int(a)][0][0]=='k' else 1024))
    J.sort(key=lambda j:j[1])
    for i,k,z in J: t=time.time();make(i,f'o/{i}',z);print(i,k,round(time.time()-t,1),'s',os.path.getsize(f'o/{i}.jpg')//1024,'+',os.path.getsize(f'o/{i}_m.jpg')//1024,'KB',flush=True)
