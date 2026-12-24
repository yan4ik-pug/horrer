"""«База»: radar base on a snowy mountain: hangar with a fighter, rocket bunker in the rock, barrack, command house, workshop"""
import themeb;themeb.use()
from kitw import *
from facp import *
from facp import _A
usesnow()
SNW=spec('snow','ffffff');ASN=spec('asph','dfe3e8',b='snow');SLN=spec('slab','eceff2',b='snow');SNR=spec('snow','ffffff')
RKN=spec(None);CNF=spec('conc','c4c6c6');CNF2=spec('conc','a9adae');PLT=spec('plate','ffffff');PLTB=spec('metal','5a6468');WDF=spec('wood','b09a7c');LNF=spec('plain','8f8674');PRT=spec('conc','c9cac6');CBL=spec('conc','d2d3cf')
CMDW=spec('plaster','dfe0d6',b='brick',dmg=.3,st='off',acc=['4a6a7a'],pan=1,pdoor=0);BARW=spec('brick','ece9e2',st='off',acc=['4f6a56'],pdoor=0,win=(1.5,1.6),bay=3.);WRKW=spec('brick','e6e3da',st='ind',acc=['4a5f4a','4f6a78'],pgate=0,pdoor=0,pwin0=.55);GARW=spec('brick','dcd8cc',st='ind',acc=['4a5f4a'],pgate=0,pdoor=0,pwin0=.5);HNGW=spec('corr','93a4aa',st='shed',acc=['3a5a74'],pgate=0,pdoor=0,nocap=1);BOLW=spec('brick','d8b8a8',st='ind',acc=['5a4a40'],pgate=.2,pdoor=.2);STW=spec('plaster','c4c8ba',b='brick',dmg=.35,st='off',acc=['4a5f4a'],pdoor=.2);SUBW=spec('conc','c8cac6',st='ind',acc=['4a5f4a'],pgate=0,pdoor=.5,pwin0=0,bay=3.6)
IWA=spec('plaster','e4e6de',b='brick',dmg=.14,bands=(1.35,'8b9c86','56685a'));IWC=spec('plaster','e8e9e4',b='brick',dmg=.12,bands=(1.35,'92a8b6','52697c'));IWK=spec('brick','e6e3dc',bands=(1.5,'c6ccc4','66766c'),bl='plaster');IWH=spec('corr','c6ced0');IWB=spec('conc','c4c8c8',bands=(1.6,'7d8c82','c8a030'),bl='plaster');IWP=spec('conc','a8acac');IWT=spec('conc','b4b8b6');IWR=spec('metal','a8b4b0')
CL1=spec('conc','d2d4d0');CL2=spec('conc','dcdcd6',beam='x');CLM=spec('corr','aab4b4');CLB=spec('conc','a8acac',beam='x')
DISC=[]
CLO='mil'
# passages with doors: v 0 window and plate, 1 louvres, 2 ribs, 3 half glazed; st 0 closed, 1/-1 open at the start
_d=lambda c,v=0,st=0,k='S':dict(c=c,v=v,st=st,k=k)
_K,_B,_W,_H='4a6a7a','4f6a56','56684e','3f6078'
DOORS={1:_d(_H,2),2:_d(_H),4:_d(_H),5:_d(_K,3,1),6:_d(_K),7:_d(_K),33:_d(_W),34:_d(_W,0,1),35:_d(_W),45:_d(_B),46:_d(_B),47:_d(_B,3,1),66:_d('8a5a3a',1),19:_d(_K,2),30:_d(_W,2),
 8:_d('b8c0bc',3,1),9:_d('b8c0bc',3),10:_d('b8c0bc',3,1),11:_d('8a6a4a',1,0,'W'),12:_d('8a6a4a',1,1,'W'),13:_d('8a6a4a',1,0,'W'),15:_d('b8c0bc',3),16:_d('8a6a4a',1,1,'W'),17:_d('8a6a4a',1,0,'W'),18:_d('8a6a4a',1,1,'W'),
 31:_d(_W),36:_d(_W,1),37:_d(_W,2),48:_d('7a8a72',1,0,'W'),49:_d('7a8a72',1,1,'W'),50:_d('7a8a72',1,1,'W'),51:_d('7a8a72',1,0,'W'),52:_d('7a8a72',1,1,'W'),53:_d('7a8a72',1,0,'W'),54:_d('7a8a72',1,0,'W'),55:_d('7a8a72',1,1,'W'),57:_d('7a8a72',1,0,'W'),72:_d('5a6266',2)}
def near_of(M):
    B=np.array([q['b'] for q in M.play])
    def near(p):
        a=p.O+p.R*p.us[0]+(p.Up*p.vs[0] if p.kind!='w' else 0);b=p.O+p.R*p.us[-1]+(p.Up*p.vs[-1] if p.kind!='w' else 0);x0,x1=sorted((a[0],b[0]));z0,z1=sorted((a[2],b[2]));d=np.hypot(np.maximum(np.maximum(B[:,0]-x1,x0-B[:,2]),0),np.maximum(np.maximum(B[:,1]-z1,z0-B[:,3]),0)).min();return 1-d/9.
    return near
HA=(22.,-40.,50.,-16.)
def layout():
    M=Map(11,base=-4.);M.snow=1;M.gm=5;Z=M.zone;A=M.air;S=M.solid
    def D(*a,**k): k.setdefault('fr',3);return M.door(*a,**k)
    Z(-61,-61,57,61,0,CNF,SNW)
    # ---- mountain: bodies without a face, the rock itself is a model
    Z(-61,-61,-54,61,13.,RKN);Z(-61,-61,41,-58,13.,RKN);Z(-61,-15,-33,28,11.4,RKN);Z(-61,58,-29,61,13.,RKN)
    # ---- houses
    Z(-28,-42,-18,-15,8.4,BOLW,SNR);Z(-18,-42,12,-15,9.2,CMDW,SNR);Z(21,-41,51,-15,7.,HNGW,SNR);Z(-33,-9,-14,29,9.2,BARW,SNR);Z(8,3,35,29,9.2,WRKW,SNR);Z(-29,39,-10,58,6.8,GARW,SNR);Z(4,29,24,40,7.2,STW,SNR);Z(-14,28,-6,31,4.4,SUBW,SNR);Z(-23,-58,-16.4,-51.4,4.6,STW,SNR);Z(22,-50,30,-41,4.6,SUBW,SNR)
    # ---- yards
    A(-10,40,24,58,0,None,ASN);A(24,29,54,58,0,None,SLN);A(35,3,54,29,0,None,SLN);A(12,-15,54,3,0,None,SLN);A(8,-15,12,3,0,None,ASN);A(-14,-15,8,28,0,None,ASN);A(-6,28,4,40,0,None,ASN)
    A(-29,29,-14,39,0,None,ASN);A(-14,31,-6,39,0,None,ASN);A(-54,28,-33,58,0,None,SNW);A(-33,29,-29,58,0,None,SNW);A(-54,-42,-28,-15,0,None,SNW);A(-33,-15,-14,-9,0,None,ASN)
    A(-54,-58,-23,-42,0,None,SNW);A(-23,-51.4,-16.4,-42,0,None,ASN);A(-16.4,-58,16,-42,0,None,ASN);A(16,-58,22,-42,0,None,ASN);A(22,-58,30,-50,0,None,ASN);A(30,-58,54,-41,0,None,ASN);A(12,-42,21,-15,0,None,ASN);A(21,-42,22,-41,0,None,ASN);A(51,-41,54,-15,0,None,SNW)
    # ---- place A: hangar with an arched roof (a model); its walls end at 7
    A(*HA,0,30.,CNF,IWH,None,tag='A',bare=1);D(28,-16,46,-15,0,6.2,SLN,IWH,ax='z');D(21,-34.4,22,-31.8,0,3.,CNF,IWH);D(21,-21.6,22,-19.4,0,2.5,CNF,IWH);D(33.6,-41,37,-40,0,3.3,CNF,IWH);D(50,-27.4,51,-25,0,2.6,CNF,IWH)
    S(22,-40,50,-37.8,4.2,4.4,PLTB,PLT,PLTB);M.ramp(48.1,-37.8,50,-30.6,4.4,0.,'z',PLT,steps=1,side=PLTB);S(48.2,-37.86,50,-36.2,0,3.3,PLTB);S(48.1,-37.86,50,-37.8,3.3,4.2,PLTB)
    # ---- command house
    lo=(0,4.);up=(4.4,8.6)
    for q in ((-17,-41,-5,-30.4),(-1.6,-41,11,-30.4),(-17,-30,11,-27.6),(-17,-27.2,-4,-16),(-3.6,-27.2,11,-16)): A(*q,*lo,CNF if q[1]==-30 else LNF,IWC,CL1,bare=q[1]==-30);A(*q,*up,WDF,IWC,CL1,bare=q[1]==-30)
    A(-4.6,-41,-2,-30.4,0,8.6,CNF,IWC,CL1,bare=1);M.ramp(-4.6,-39,-2,-31.6,4.4,0.,'z',CNF,steps=1);S(-4.6,-41,-2,-37.4,0,3.3,IWC,CNF,CL1);S(-4.6,-41,-2,-38.94,3.3,4.4,IWC,CNF,CL1)
    D(3,-42,5.4,-41,0,2.6,CNF,None);D(11,-29.9,12,-27.7,0,2.5,CNF,None);D(-12,-16,-9.6,-15,0,2.5,CNF,None)
    for y in (0,4.4): D(-12,-30.4,-9.8,-30,y,2.4,CNF,IWC);D(-9,-27.6,-6.8,-27.2,y,2.4,CNF,IWC);D(5,-27.6,7.2,-27.2,y,2.4,CNF,IWC)
    D(-4.5,-30.4,-2.1,-30,0,2.6,CNF,IWC);D(2,-30.4,4.4,-30,0,2.4,CNF,IWC);D(6,-30.4,8.2,-30,4.4,2.4,CNF,IWC);D(-5,-40.9,-4.6,-39.1,4.4,2.4,WDF,IWC);D(-2,-40.9,-1.6,-39.1,4.4,2.4,WDF,IWC);D(9,-16,10.8,-15,4.4,2.4,WDF,None)
    for x in (-14.,-8.2,0.4,4.6): D(x,-16,x+1.8,-15,5.3,1.5,WDF,None,win=1)
    for x in (-13.,6.6): D(x,-42,x+1.8,-41,5.3,1.5,WDF,None,win=1)
    for z in (-36.4,-22.): D(11,z,12,z+1.8,5.3,1.5,WDF,None,win=1)
    # bridge to the workshop
    br=spec('metal','7f8d86');S(8.8,-15,11,3,4.12,4.4,br,PLT,br);S(8.8,-15,8.92,3,4.4,5.4,br);S(10.88,-15,11,3,4.4,5.4,br);S(8.6,-15,11.2,3,6.95,7.1,br,SNR,br)
    # ---- workshop
    A(9,4,25.6,28,0,8.8,CNF,IWK,CLM);S(9,4,25.6,6.2,4.2,4.4,PLTB,PLT,PLTB);M.ramp(9,6.2,10.9,13.4,4.4,0.,'z',PLT,steps=1,side=PLTB);S(9,6.14,10.8,7.8,0,3.3,PLTB);S(9,6.14,10.9,6.2,3.3,4.2,PLTB)
    A(26,4,34,15.6,0,4.,CNF,IWK,CL1);A(26,16,34,28,0,4.,CNF,IWK,CL1);A(26,4,34,28,4.4,8.8,WDF,IWK,CLM)
    D(8,16.4,9,21.4,0,4.2,CNF,IWK);D(15,3,20,4,0,4.,CNF,IWK);D(9,3,10.8,4,4.4,2.4,WDF,None);D(25.6,9,26,11.2,0,2.5,CNF,IWK);D(25.6,20,26,22.4,0,2.5,CNF,IWK);D(34,18.6,35,20.8,0,2.5,CNF,None);D(28.6,3,30.8,4,0,2.5,CNF,None);D(28.6,28,31,29,0,2.6,CNF,None);D(31.7,15.6,33.6,16,0,2.4,CNF,IWK);D(25.6,4.1,26,6.1,4.4,2.4,WDF,IWK)
    for z in (11.6,20.4): D(25.6,z,26,z+2.4,5.3,1.6,WDF,IWK,win=1)
    for z in (7.4,13.4,23.6): D(34,z,35,z+1.8,5.3,1.5,WDF,None,win=1)
    D(29,28,30.8,29,5.3,1.5,WDF,None,win=1);D(30,3,31.8,4,5.3,1.5,WDF,None,win=1);A(14.6,12,21.4,16,8.8,None,None,CL1,fill=0)
    # ---- barrack
    for q,k in (((-32,-8,-25,9.6),0),((-24.6,-8,-22.4,28),1),((-32,10,-25,28),0),((-22,-8,-15,9.6),0),((-22,22.2,-15,28),0)): A(*q,*lo,CNF if k else LNF,IWA,CL1,bare=k);A(*q,*up,WDF,IWA,CL1,bare=k)
    A(-22,10,-15,21.8,0,8.6,CNF,IWA,CL1,bare=1);M.ramp(-22,11.8,-20,19.2,4.4,0.,'z',CNF,steps=1);S(-22,10,-20.06,13.3,0,3.3,IWA,CNF,CL1);S(-22,10,-20,11.86,3.3,4.4,IWA,CNF,CL1);S(-20,10,-15,11.8,4.2,4.4,CL1,CNF,CL1)
    D(-24.6,-9,-22.4,-8,0,2.5,CNF,None);D(-29.6,28,-27.4,29,0,2.5,CNF,None);D(-15,16,-14,18.4,0,2.5,CNF,None)
    for y in (0,4.4): D(-25,-4,-24.6,-2,y,2.4,CNF,IWA);D(-25,14,-24.6,16.2,y,2.4,CNF,IWA);D(-22.4,0,-22,2,y,2.4,CNF,IWA);D(-22.4,23.6,-22,25.8,y,2.4,CNF,IWA)
    D(-22.4,19.4,-22,21.6,0,2.4,CNF,IWA);D(-22.4,10,-22,11.7,4.4,2.4,CNF,IWA)
    for z in (-5.2,3.4,24.2): D(-15,z,-14,z+1.8,5.3,1.5,WDF,None,win=1)
    D(-20,-9,-18.2,-8,5.3,1.5,WDF,None,win=1);D(-30,28,-28.2,29,5.3,1.5,WDF,None,win=1);D(-30,-9,-28.2,-8,5.3,1.5,WDF,None,win=1)
    # ---- garage
    A(-28,40,-11,57,0,6.2,CNF,IWK,CLM);D(-11,43,-10,48,0,4.4,CNF,IWK);D(-29,50.6,-28,55.6,0,4.4,CNF,IWK);D(-20,39,-17.8,40,0,2.6,CNF,IWK)
    # ---- place B: hall in the rock, pit with the rocket, tunnel from the middle yard
    A(-57,-14,-35,20,0,10.,CNF,IWB,CLB,tag='B',bare=1);A(-51,-8,-41,2,-2.5,0,CNF2,IWP,None,tag='pit',bare=1);A(-50,-7,-42,1,10.,58.,None,IWP,None,tag='shaft',bare=1,fill=0)
    D(-50,20,-44,28,0,4.6,ASN,IWB,ax='z',fr=0);D(-50,-15,-45.4,-14,0,4.,CNF,IWB,ax='z',fr=0)
    S(-37.6,-14,-35,10,4.2,4.4,PLTB,PLT,PLTB);S(-57,-14,-37.6,-11.8,4.2,4.4,PLTB,PLT,PLTB);M.ramp(-57,-11.8,-55.1,-4.6,4.4,0.,'z',PLT,steps=1,side=PLTB);S(-57,-11.86,-55.2,-10.2,0,3.3,PLTB);S(-57,-11.86,-55.1,-11.8,3.3,4.2,PLTB)
    S(-41,10,-40.8,20,0,8.5,IWR);S(-40.8,10,-35,10.2,0,8.5,IWR);S(-41,10,-35,20,8.5,8.7,IWR,PLT,CL1);S(-40.8,10.2,-35,20,4.2,4.4,CL1,LNF,CL1);D(-41,11.8,-40.8,14,0,2.4,CNF,None,fr=0);D(-37.5,10,-35.2,10.2,4.4,2.4,LNF,None,fr=0);D(-41,11.2,-40.8,18.8,5.4,1.6,LNF,None,win=1,fr=0)
    D(-35,2,-32,4,4.4,2.4,PLT,IWA)
    M.ramp(-51,-8,-49.2,-3.4,0.,-2.5,'z',CNF,steps=1,side=IWP);M.ramp(-42.8,-2.6,-41,2,-2.5,0.,'z',CNF,steps=1,side=IWP)
    A(-14,-5.2,-12,2.2,-2.5,0,CNF2,IWT,None,tag='well',bare=1);M.ramp(-14,-2.8,-12,2.2,-2.5,0.,'z',CNF,steps=1,side=IWT);A(-41,-5.2,-14,-2.8,-2.5,-.15,CNF2,IWT,CL1,tag='tun',bare=1)
    S(-12,-5.4,-11.8,2.2,0,.95,CBL);S(-14,-5.4,-12,-5.2,0,.95,CBL)
    S(-51.6,9.4,-42.8,10.1,0,3.3,PRT,PRT)
    # concrete doors of the bunker
    for x0,x1,y0 in ((-52.2,-50,0),(-44,-41.8,0),(-50,-44,4.6)): S(x0,28,x1,28.8,y0,6.6,PRT,SNR)
    for x0,x1,y0 in ((-52.,-50,0),(-45.4,-43.4,0),(-50,-45.4,4.)): S(x0,-15.8,x1,-15,y0,5.8,PRT,SNR)
    # ---- containers
    C=lambda *a,**k:cbox(M,*a,**k);C(-2.95,33.4,0,'x','5a6448',6.06,None);C(.85,37.4,0,'x','8a9088',6.06,'n_atl',-1);C(16.6,-27.6,0,'z','5a6448',6.06,None);C(16.6,-27.6,2.6,'z','a9b0ac',6.06,'n_atl');C(19.8,-6.4,0,'z','5a6448',6.06,None,1);C(41.4,-51.6,0,'z','a9b0ac',6.06,'n_atl');C(27.4,42.6,0,'z','5a6448',6.06,None,-1);C(38.1,30.4,0,'x','a9b0ac',6.06,'n_atl');C(37.7,30.4,2.6,'x','5a6448',6.06,None);C(44.4,30.9,0,'x','5a6448',6.06,None);C(43.8,30.9,2.6,'x','8a9088',6.06,None,-1);C(50.9,3.5,0,'x','a9b0ac',6.06,None);C(35.6,-44.5,0,'x','5a6448',6.06,None,-1);C(-25.5,-45.8,0,'z','8a9088',6.06,None)
    M.play=[q for q in M.ops if q['a'] and q['y1']>=SKY and not (q['f']<0)];M.near=near_of(M);M.far=lambda p:p.kind=='w' and M.near(p)<-3
    return M
def pre(M):
    F=M.fix;sg=lambda k,w,h,n=.0:(lambda s,p,u,v:(s.wput(p,u,v,('sgnP',k,w),lambda:sgnP(k,w,h),lm=0,li=1),p.det.append((u-w/2-.1,u+w/2+.1,v-.1,v+h+.1))))
    F(4.2,-42.,3.05,'n',sg('s_shtab',2.4,.96));F(-14.,17.2,2.95,'e',sg('s_kaz',2.7,.9));F(8.,18.9,4.75,'w',sg('s_mast',4.,1.));F(-10.,45.5,4.8,'e',sg('s_garg',3.,1.));F(21.,-33.1,3.5,'w',sg('s_ang',3.,1.));F(-29.,53.1,4.8,'w',sg('s_garg',3.,1.));F(-47.,28.8,5.0,'s',sg('s_bun',3.6,1.2));F(-47.7,-15.8,4.35,'n',sg('s_bun',3.3,1.1));F(12.,-28.8,2.95,'e',sg('s_shtab',2.4,.96));F(30.,29.,3.,'s',sg('s_mast',3.2,.8));F(-28.5,29.,2.95,'s',sg('s_kaz',2.7,.9))
    dc=lambda k,w,h=None,t=None:(lambda s,p,u,v:(s.decal(p,u,v,w,h or w,k,None,hx(t) if t else W),p.det.append((u-w/2-.1,u+w/2+.1,v-.1,v+(h or w)+.1))))
    for x,z,y,sd,k,w in ((8.,10.,2.4,'w','A',1.8),(35.,25.4,2.6,'e','A',1.7),(24.6,-15.,2.6,'s','A',2.2),(21.,-26.6,2.6,'w','A',1.8),(-14.,-1.6,99,'e','B',1.) if 0 else (-14.,6.4,2.6,'e','B',1.7),(-22.,-9.,99,'n','B',1.) if 0 else (-17.,-9.,2.5,'n','B',1.7),(-20.2,29.,2.5,'s','B',1.7),(-29.,42.4,2.6,'w','B',1.8),(24.,34.4,2.6,'e','A',1.8),(-42.9,28.8,2.4,'s','B',1.5),(-52.,8.,3.,'x','B',1.) if 0 else (-57.,11.6,2.6,'e','B',2.6),(50.,-20.6,3.,'w','A',2.6)): F(x,z,y,sd,dc(k,w))

# ---------------------------------------------------------------- kinds of this map with their bodies
b_=lambda *a:[a]
add('spr',lambda q,s:spruce(8.6+(s%3)*1.1,s%3),[(0,0,.2,.2,0,7.)],1);add('sprS',lambda q,s:spruce(5.4+(s%2)*.7,s%2),[(0,0,.14,.14,0,4.5)],1);TREE=dict(spr=.95,sprS=.62)
add('heli',lambda q,s:heli(),[(0,-3.6,1.25,2.9,.35,2.9),(0,.4,1.3,1.6,.45,3.4),(0,3.6,.72,1.8,1.35,2.9),(0,7.6,.34,2.6,2.1,3.0),(0,-1.4,.3,.3,2.9,4.0),(-1.6,.9,.35,.5,0,1.3),(1.6,.9,.35,.5,0,1.3),(0,-5.3,.2,.3,0,.9)],2)
add('jet',lambda q,s:jet(),[(0,-6.6,.42,1.6,1.45,2.7),(0,-3.4,.85,1.7,1.3,3.0),(0,1.4,1.3,3.3,1.42,2.85),(0,5.6,1.15,1.6,1.5,2.7),(-3.1,2.4,2.3,2.0,1.45,1.72),(3.1,2.4,2.3,2.0,1.45,1.72),(0,-4.7,.22,.35,0,1.4),(-1.45,1.9,.25,.4,0,1.45),(1.45,1.9,.25,.4,0,1.45)],2)
add('jladder',lambda q,s:jladder(),b_(0,.3,.34,.62,0,2.2),2);add('apc',lambda q,s:apc(),[(0,-.1,1.38,3.7,.3,2.1),(0,-.7,.8,1.1,2.1,2.75)],2)
T_=[(0,-2.9,1.2,.92,.35,2.62),(0,.95,1.22,2.6,.5,1.1)]
add('ttent',lambda q,s:atruck('tent',s,q) if q else atruck('tent',s),T_+[(0,.95,1.24,2.6,1.1,3.12)],2);add('tfuel',lambda q,s:atruck('fuel',s,q) if q else atruck('fuel',s),T_+[(0,1.1,1.15,2.5,1.1,2.9)],2);add('tplow',lambda q,s:atruck('plow',s),T_+[(0,.95,1.2,2.6,1.1,1.8),(0,-4.95,1.6,.5,.05,1.2)],2);add('tbox',lambda q,s:atruck('box',s,q) if q else atruck('box',s),T_+[(0,.95,1.24,2.6,1.1,3.3)],2);add('tbed',lambda q,s:atruck('bed',s),T_+[(0,.95,1.2,2.6,1.1,1.6)],2)
add('tugc',lambda q,s:tugc(),[(0,-.1,.94,1.7,.1,.95),(0,0,.8,.6,.95,1.95)],2);add('mtrol',lambda q,s:mtrol(),b_(0,-.2,.66,1.3,0,.95),2);add('radome',lambda q,s:radome(),[],2);add('hedge',lambda q,s:hedgehog(s%3),b_(0,0,.62,.62,0,1.2),2)
add('bagw',lambda q,s:bagwall(2.4,6,s%2),b_(0,0,1.24,.32,0,1.02),3);add('bagl',lambda q,s:bagwall(2.4,4,s%2),b_(0,0,1.24,.32,0,.70),3)
def _arc(R,a,n,y): return [(R*math.sin(t),-R*math.cos(t),R*a/n+.10,.30,0,y,-t) for t in np.linspace(-a+a/n,a-a/n,n)]
add('baga',lambda q,s:bagarc(1.8,-1.5,1.5,5,s%2),[(-1.68,-.45,.32,.75,0,.86),(1.68,-.45,.32,.75,0,.86),(0,-1.74,.95,.32,0,.86),(-1.2,-1.25,.42,.42,0,.86),(1.2,-1.25,.42,.42,0,.86)],3)
add('wire3',lambda q,s:wirecoil(3.),b_(0,0,1.5,.34,0,.84),1);add('tentA',lambda q,s:tentA(),[(0,0,2.55,3.8,0,1.75),(0,0,1.5,3.8,1.75,2.6)],3);add('hpipe',lambda q,s:heatpipe(6.),b_(0,0,3.,.42,0,.9),2);add('hpipe3',lambda q,s:heatpipe(3.),b_(0,0,1.5,.42,0,.9),2);add('hgate',lambda q,s:heatgate(5.4,4.4),[(-2.55,0,.4,.42,0,4.6),(2.55,0,.4,.42,0,4.6)],2)
add('htank',lambda q,s:htank(),[(0,0,3.4,1.2,.7,3.25),(-2.2,0,.3,1.0,0,.7),(2.2,0,.3,1.0,0,.7),(0,1.6,.4,.35,0,3.2)],2);add('fireb',lambda q,s:fireboard(),[],1);add('sock',lambda q,s:windsock(),b_(0,0,.1,.1,0,6.),2);add('lbox',lambda q,s:lbox(s%2),[],2);add('snowm',lambda q,s:snowmob(),b_(0,0,.5,1.45,0,.95),2);add('logs',lambda q,s:logs(),b_(0,0,1.25,.46,0,1.12),1);add('speak',lambda q,s:speaker(5.4),b_(0,0,.08,.08,0,5.),2)
add('wtower',lambda q,s:watchtower(),[(x,z,.16,.16,0,5.4) for x in (-1.6,1.6) for z in (-1.6,1.6)]+[(0,0,1.95,1.95,5.3,6.7),(0,0,2.1,2.1,8.2,8.9)],1);add('rtower',lambda q,s:rtower(),[(x,z,.34,.34,0,1.) for x in (-1.6,1.6) for z in (-1.6,1.6)]+[(x*1.42,z*1.42,.16,.16,1.,6.) for x in (-1,1) for z in (-1,1)]+[(0,0,1.7,1.7,5.6,5.9),(0,0,1.8,1.8,10.9,11.2)],2)
add('lmast9',lambda q,s:lampmast(9.),[(0,0,.32,.32,0,.3),(0,0,.13,.13,0,8.6)],2);add('bdish',lambda q,s:bigdish(),b_(0,0,1.4,1.4,0,4.),2)
add('rocket',lambda q,s:rocket(),[(0,0,.62,.62,0,9.6)],2);add('ltable',lambda q,s:ltable(),b_(0,0,1.25,1.25,0,1.15),2);add('gantry',lambda q,s:gantry(),b_(0,0,.82,.82,0,9.),2)
add('console',lambda q,s:console(s%3),b_(0,-.05,.92,.38,0,1.1),2);add('srack',lambda q,s:srack(s%3),b_(0,0,.31,.41,0,2.02),2);add('ptable',lambda q,s:ptable(),b_(0,0,1.25,.72,0,.80),1);add('bunk',lambda q,s:bunk(s%3),[(0,0,.45,.98,0,.62),(0,0,.45,.98,1.35,1.8)],1);add('nstand',lambda q,s:nstand(),b_(0,0,.24,.21,0,.6),1);add('stove',lambda q,s:stove(0,3.98),b_(0,0,.42,.42,0,1.1),2);add('engst',lambda q,s:engst(),b_(0,0,.7,1.5,0,1.55),2);add('toolc',lambda q,s:toolcart(0,q or 'a8302a'),b_(0,0,.4,.25,0,.95),2);add('workb',lambda q,s:workb(s%3),b_(0,0,1.18,.38,0,.92),1)
add('lump',lambda q,s:lump(2.6,2.0,.85,s%4),b_(0,0,.95,.7,0,.6),3);add('lumpS',lambda q,s:lump(1.5,1.2,.45,s%3),[],3);add('berm',lambda q,s:berm(5.,1.9,1.15,s%3),b_(0,0,2.0,.55,0,.85),3);add('bermS',lambda q,s:berm(3.4,1.4,.7,s%3),b_(0,0,1.2,.36,0,.5),3)
add('blast',lambda q,s:blast(4.4,4.6),b_(0,.12,2.2,.3,0,4.7),2);add('blastS',lambda q,s:blast(3.9,3.7),b_(0,.12,1.95,.3,0,3.8),2)
def nosnow(k): return k[:3] in('spr','lum','ber') or k in('radome','lbox','wire3','fireb','cone','post')
def opensky(M,x,z,y):
    i=int(np.searchsorted(M.X,x)-1);k=int(np.searchsorted(M.Z,z)-1);j=int(np.searchsorted(M.Y,y+.5)-1);a=M.air_[i,j,k];return a>=0 and M.ops[a]['y1']>=SKY-1 or M.air_[i,j,k]<0 and not M.sol[i,j:,k].any()
def _sn(f): return lambda q,s:snowy(f(q,s),.96,seed=s)
def P_(M,k,x,z,a=0.,y=None,**kw):
    """thing; under the open sky it carries snow"""
    if k not in place.KIND: raise KeyError(k)
    if not nosnow(k) and opensky(M,x,z,(groundy(M,x,z,kw.get('top',99.)) if y is None else y)):
        if k+'*' not in place.KIND: f,c,m=place.KIND[k];place.KIND[k+'*']=(_sn(f),c,m)
        k=k+'*'
    if k in TREE: q=TREE[k];g=groundy(M,x,z) if y is None else y;M.edge(x-q,z-q,x+q,z+q,g,g+3.)
    return M.prop(k,x,z,a,y=y,**kw)
# ---------------------------------------------------------------- mountain, valley, forest
ROCK=[(-29.,58.),(-54.,58.),(-54.,28.),(-33.,28.),(-33.,-15.),(-54.,-15.),(-54.,-58.),(46.,-58.)]
SHAFT=(-50.,-7.,-42.,1.)
def _pd(x,z,P=ROCK):
    """distance to the line of the rocks"""
    b=np.full(np.shape(x),1e9)
    for (x0,z0),(x1,z1) in zip(P[:-1],P[1:]): dx,dz=x1-x0,z1-z0;t=np.clip(((x-x0)*dx+(z-z0)*dz)/(dx*dx+dz*dz),0,1);b=np.minimum(b,np.hypot(x-x0-t*dx,z-z0-t*dz))
    return b
def _inside(x,z):
    """floor of the game"""
    return (x>-54)&(x<55.5)&(z>-58)&(z<60.2)&~((x<-33)&(z>-15)&(z<28))
def height(x,z,N=(VN(21),VN(22),VN(23))):
    d=_pd(x,z);en,es=np.maximum(-60-z,0),np.maximum(z-60,0);tn=ss(47+en*.4,25-en*1.5,x);ts=ss(-26+es*.5,-44-es*1.5,x);mx=np.where(z<-58,tn,np.where((x<-33)&(z<=58),1.,np.where((x<-29)|(z>58),ts,0.)));mx=np.where((x>=55),np.where(z<-58,tn,0.),mx)
    dv=np.hypot(np.maximum(x-56,0),np.maximum(z-61.5,0));dv=np.where((z<-58)&(x<=56),np.maximum(-58-z-3,0),dv);dv=np.where((x<-54)&(z<=61.5),np.maximum(-54-x,0),dv);dn=np.hypot(np.maximum(x-56,0),np.maximum(-61.5-z,0));dv=np.where(z<-58,dn,dv)
    m=9.6+82*(1-np.exp(-np.maximum(d-3,0)/84))*(1+.42*fbm(N[0],x/46,z/46,3))+np.minimum(d*.10,7.)*(ridge(N[1],x/27,z/27,3)*2.-1.)
    sx,sz=(SHAFT[0]+SHAFT[2])/2,(SHAFT[1]+SHAFT[3])/2;q=np.maximum(np.maximum(np.abs(x-sx),np.abs(z-sz))-5.6,0);m=np.where((z>-14)&(z<27)&(x>-60),np.clip(m,10.75,11.1+.85*q),m)
    v=-34*(1-np.exp(-np.maximum(dv-.5,0)/52))+1.9*fbm(N[2],x/17,z/17,3)*ss(3,22,dv)-.16
    # the road from the gate stays level for a while
    r=ss(13.,6.5,np.abs(x-6.5))*ss(112,84,z)*(z>58);v=v*(1-r)+(-.16)*r
    return m*mx+v*(1-mx)
def grid_(a,b,n0,n1,st,g=1.16,mx=17.):
    L=list(np.arange(n0,n1+.1,st));d=st
    while L[-1]<b: d=min(d*g,mx);L.append(L[-1]+d)
    d=st
    while L[0]>a: d=min(d*g,mx);L.insert(0,L[0]-d)
    return np.array(L)
def peaks(seed=0,R0=205.,R1=262.,H=74.,n=112):
    """ring of far summits"""
    N1,N2=VN(seed+40),VN(seed+41);a=np.linspace(0,2*np.pi,n+1);q=np.linspace(0,1,8);V=np.zeros((n+1,8,3));c,s_=np.cos(a),np.sin(a);e=.34+.66*ss(.25,.95,ridge(N1,c*2.1+5,s_*2.1+5,4));e*=1-.40*ss(.55,.95,np.sin(a+.6))
    for j,t in enumerate(q): R=R0+(R1-R0)*t+9*N2(c*6+9,s_*6+j*1.7+9);h=H*e*(t**.92)*(1+.34*(ridge(N2,c*7+20+j*.3,s_*7+20,3)*2-1)*(.25<t));V[:,j]=np.stack([s_*R,h-34,c*R],1)
    A,B=n+1,8;I,J=np.meshgrid(np.arange(n),np.arange(7),indexing='ij');I,J=I.ravel(),J.ravel();a_,b,d,f=I*B+J,(I+1)*B+J,(I+1)*B+J+1,I*B+J+1;F=np.concatenate([np.stack([a_,b,d],1),np.stack([a_,d,f],1)]);P=V.reshape(-1,3);nn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);w=(nn*(P[F].mean(1)*[1,0,1]*-1+[0,60,0])).sum(1)<0;F[w]=F[w][:,::-1];vn=vnorm(P,F);N3=VN(seed+44);sn=ss(.40,.62,vn[:,1]+.16*N3(P[:,0]/19,P[:,2]/19)+(P[:,1]-6)*.0028);g=rocky(P,F,sn,'a9b4c6',flat=.8);g.U*=.12;return g
def mountain(M):
    pcs=rockwall(ROCK,10.9,5,taper=(12,20),hole=((57.4,66.6,6.2),(130.,137.4,5.5)),thin=((77.,118.,1.5),(118.8,141.5,.85)),fh=height)
    for i,g in enumerate(pcs): M.put(('uniq','rockw',i),lambda g=g:g,mv())
    pg=G();pg.quad((-39.4,-.3,25.3),(-33.03,-.3,25.3),(-33.03,11.25,25.3),(-39.4,11.25,25.3),'rock','8a909c',n=(0,0,1.));M.put(('uniq','rockw',90),lambda:pg,mv())
    G_=grid_(-196,196,-72,64,4.6);H_2=grid_(-196,196,-72,72,4.6)
    def keep(x,z):
        d=_pd(x,z);ins=(x>-54)&(x<53)&(z>-58)&(z<57.5)&~((x<-33)&(z>-15)&(z<28));return ~ins&~((d<2.6)&((z<62)&(x<-26)|(z<-55)&(x<41)))&~((x>SHAFT[0]-.4)&(x<SHAFT[2]+.4)&(z>SHAFT[1]-.4)&(z<SHAFT[3]+.4))
    T,V,F=hfield(height,G_,H_2,keep,3,9,low=lambda p:10.3 if -61.5<p[0]<-32.5 and -15.5<p[2]<28.5 else -99.)
    for i,g in enumerate(T): M.put(('uniq','field',i),lambda g=g:g,mv())
    pk=peaks(2).fin();c=pk.V[pk.F].mean(1);an=np.arctan2(c[:,0],c[:,2])
    for i in range(8):
        k=(an>=-np.pi+i*np.pi/4)&(an<-np.pi+(i+1)*np.pi/4)
        if k.any(): f=pk.F[k];u,j=np.unique(f,return_inverse=True);o=G();o.add(pk.V[u],pk.N[u],pk.U[u],j.reshape(-1,3),'rock',pk.T[u]);o.fin();o.Sn=pk.Sn[u];M.put(('uniq','peaks',i),lambda o=o:o,mv())
    # forest: in tiles
    r=np.random.default_rng(8);C={};lib=[sprucefar(11.,i,.23,6,4).fin() for i in range(4)];big=[spruce(10.5,i).fin() for i in range(3)];N=VN(77);n=0
    for _ in range(9000):
        x,z=r.uniform(-150,170),r.uniform(-165,170)
        if _inside(x,z) or _inside(x+3,z) or _inside(x,z+3) or _inside(x-3,z) or _inside(x,z-3): continue
        d=float(min(_pd(np.array(x),np.array(z)),1e9));dv=math.hypot(max(x-56,0),max(z-61,0));y=float(height(np.array(x),np.array(z)));val=y<4.
        if val and (dv<9 or abs(x-6.5)<11 and z<112 and z>58) or not val and (d<6.5 or y>46): continue
        if (x>-54 and x<-38 and z>-12 and z<8): continue
        if N(x/24.,z/24.)<(-.10 if val else .02)+(.10 if dv>90 else 0): continue
        if any(math.hypot(x-a,z-b)<(4.2 if val else 4.8) for a,b in C.get('p',[])): continue
        C.setdefault('p',[]).append((x,z));k=(int((x+400)//44),int((z+400)//44));g=C.setdefault(k,G());L=lib[int(r.integers(4))];s_=float(r.uniform(.72,1.12));c=.84+.22*r.random();g.join(L,mv(x,y-.25,z,ry=float(r.uniform(0,6.28)),s=s_),t=(c,c,c));n+=1
        if n>=330: break
    C.pop('p')
    for k,g in C.items(): M.put(('uniq','forest')+k,lambda g=g:g,mv())
    print('trees',n,'field',len(F),'rocks',sum(len(g.F) for g in pcs))
# ---------------------------------------------------------------- everything that stands on the map
def rails(M,x0,z0,x1,z1,y,h=1.05,kick=1,body=1):
    """guard rail between two places, cut into pieces"""
    L=math.hypot(x1-x0,z1-z0);n=max(1,round(L/3.));l=round(L/n,3);a=math.atan2(-(z1-z0),x1-x0)
    for i in range(n): t=(i+.5)/n;M.put(('railx',l,h,kick),lambda:railing(l,h,0,None,min(1.5,l/2) if l>1.6 else l,kick),mv(x0+(x1-x0)*t,y,z0+(z1-z0)*t,ry=a))
    if body: e=.05;M.edge(min(x0,x1)-e,min(z0,z1)-e,max(x0,x1)+e,max(z0,z1)+e,y,y+h)
def shell_h(x,W_=30.2,y0=7.,rise=4.2): R=((W_/2)**2+rise**2)/(2*rise);return y0+rise-R+math.sqrt(R*R-(x-36.)**2)
def portalbox(x0,x1,y1,z0,z1,w=2.,top=2.):
    """concrete sides and lid of a gate, that go deep into the rock"""
    g=G();c=hx('c9cac6')
    for a,b in ((x0,x0+w),(x1-w,x1)): g.box(a,b,-.2,y1,z0,z1,'conc',c,skip='b')
    g.box(x0,x1,y1-top,y1,z0,z1,'conc',c);g.box(x0-.02,x1+.02,y1,y1+.12,z0,z1,'snow',W,.05,skip='b');return g
def signgate(w=11.,h=4.2,k='s_base',seed=0):
    """name of the base over its gate, to be read from both sides"""
    g=G();c=hx('5a665e')
    for x in (-w/2,w/2):
        for z in (-.16,.16): g.box(x-.07,x+.07,0,h+.95,z-.05,z+.05,'metal',c)
        for y in np.arange(.5,h+.8,.62): g.box(x-.05,x+.05,y,y+.05,-.14,.14,'metal',c*.9,skip='b')
        g.box(x-.25,x+.25,-.1,.22,-.32,.32,'conc',CON,.03)
    for y in (h,h+.92): g.box(-w/2,w/2,y-.05,y+.05,-.07,.07,'metal',c)
    b=w*.70;g.box(-b/2,b/2,h+.06,h+.86,-.05,.05,'metal',hx('3d5446'))
    dec(g,k,0,h+.05,b*.97,.84,.056);dec(g,k,0,h+.05,b*.97,.84,-.056,W,'z',-1)
    for i in range(6): x=-w/2+w*(i+.5)/6;abs(x)>b/2 and g.tube([(x-.4,h,0),(x+.4,h+.9,0)],.02,'metal',c,4)
    return g
def pump(seed=0):
    """fuel pump with a hose"""
    g=G();c=hx('c23a2a');g.box(-.36,.36,0,.12,-.26,.26,'conc',CON);g.box(-.3,.3,.12,1.55,-.2,.2,'metal',c,.03,skip='b');g.box(-.31,.31,1.55,1.68,-.21,.21,'metal',WHT,.02)
    for z,s in ((.205,1.),(-.205,-1.)): g.quad(*[(-.2,1.1,z),(.2,1.1,z),(.2,1.42,z),(-.2,1.42,z)][::1 if s>0 else -1],'plain',hx('d8dcd6'),n=(0,0,s));g.quad(*[(-.16,1.26,z*1.02),(.16,1.26,z*1.02),(.16,1.38,z*1.02),(-.16,1.38,z*1.02)][::1 if s>0 else -1],'plain',DRK,n=(0,0,s))
    g.tube([(.31,1.2,0),(.46,1.1,0),(.50,.5,.05),(.42,.28,.05),(.36,.6,.02),(.34,.95,0)],.022,'metal',DRK,5);g.box(.30,.38,.88,1.06,-.05,.05,'metal',DRK);return g
def target(seed=0):
    """board with papers of duty"""
    g=G();return g
add('pump',lambda q,s:pump(),b_(0,0,.3,.22,0,1.6),2)
def tracks(M,pts,w=.95,st=2.7):
    """two ruts of a car in the snow along a line"""
    from scipy.interpolate import CubicSpline
    P=np.array(pts,float);t=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(P,axis=0).T))]);C=CubicSpline(t,P);n=max(2,int(t[-1]/st));q=(np.arange(n)+.5)*t[-1]/n
    for (x,z),(dx,dz) in zip(C(q),C(q,1)):
        l=math.hypot(dx,dz);dx,dz=dx/l,dz/l
        for s in (-w,w): M.fdec(x-dz*s,z+dx*s,3.05,.50,'tread',math.degrees(math.atan2(-dz,dx)))
def gframe(w,h,d=.16):
    """steel frame of a big gate; along x, middle at z=0"""
    g=G();c=hx('5d675f')
    for x,s in ((-w/2,1),(w/2,-1)):
        a,b=sorted((x,x+s*.09));g.box(a,b,0,h,-d,d,'metal',c,.012,skip='b')
        for z in (-d*.45,d*.45): g.box(*sorted((x+s*.09,x+s*.115)),.02,h-.09,z-.035,z+.035,'metal',c*.86,skip='b')
        dec(g,'haz',0,.12,.26,1.0,x+s*.117,hx('ffffff'),'x',s,rot=1) if 0 else None
        for z,q in ((-d,-1),(d,1)): dec(g,'haz',(x+s*.045)*q,.05,.09,1.3,z,W,'z',q,rot=1)
    g.box(-w/2,w/2,h-.09,h,-d,d,'metal',c,.012);return g
def props(M):
    P=lambda *a,**k:P_(M,*a,**k);cframes(M);put=M.put;ry=lambda x,y,z,a=0,**k:mv(x,y,z,ry=R_(a),**k);uq=lambda n,f:put(('uniq',n),f,mv())
    def big(k,f,x,z,a=0.,y=0.,s=1.,t=None,snow=1): put(('big',k),(lambda:snowy(f())) if snow else f,mv(x,y,z,ry=R_(a),s=s),t=t)
    mountain(M)
    # ---- roof of the hangar
    uq('hroof',lambda:G_at(shellroof(30.2,26.6,7.02,4.2,over=.35),36.,0,-28.));uq('gabS',lambda:G_at(gable(30.2,6.96,4.2),36.,0,-15.02));uq('gabN',lambda:G_at(gable(30.2,6.96,4.2),36.,0,-40.98,180))
    for z in (-38.4,-34.2,-30.,-25.8,-21.6,-17.4): put(('rib',),lambda:archrib(28.1,7.62,3.55),mv(36.,0,z))
    for i in range(10):
        a,b=20.9+30.2*i/10,20.9+30.2*(i+1)/10;h0=min(shell_h(max(a,20.95)),shell_h(min(b,51.05)));h1=shell_h(min(max(36.,a),b));M.col.append(dict(x=(a+b)/2,z=-28.,hx=(b-a)/2,hz=13.3,a=0.,y0=h0-.1,y1=h1+.3,m=2,f=3))
    # ---- far marks: white ball and dishes on the mountain, chimney, boiler
    for x,z,s_,k in ((-86.,-84.,1.7,'radome'),(-14.,-97.,1.1,'radome')): y=float(height(np.array(x),np.array(z)));big(k,lambda:radome(),x,z,20,y-1.2,s_)
    y=float(height(np.array(-101.),np.array(18.)));big('mastR',lambda:rtower(16.,1),-101.,18.,30,y-1.,1.5);big('bdish',lambda:bigdish(),-9.,-29.,-40,9.2);M.col.append(dict(x=-9.,z=-29.,hx=1.4,hz=1.4,a=0.,y0=9.2,y1=13.,m=2,f=2))
    big('chim',lambda:chimney(19.,1.15,0,'c8b8a8'),-23.6,-31.,0,8.3);big('ant',lambda:radar(0,7.),6.4,-36.,0,9.2);big('ant2',lambda:radar(1,5.5),-26.,2.,40,9.2)
    # ---- borders: net in the east, concrete plates in the south
    for z in np.arange(-56.5,58,3.): put(('fence*',int(abs(z))%3),lambda z=z:fence(3.,2.7,int(abs(z))%3),mv(54.12,0,z,ry=R_(-90)))
    for x in np.arange(46.6,54,3.): put(('fence*',0),lambda:fence(3.,2.7,0),mv(x,0,-58.1,ry=0))
    M.edge(54.06,-58.2,54.3,58.2,-1,14);M.edge(40.9,-58.3,54.3,-58.06,-1,14);M.col.append(dict(x=54.12,z=0.,hx=.02,hz=0.,a=0.,y0=0,y1=0,m=2,f=0)) if 0 else None
    for x in np.arange(-8.5,54,3.):
        if not 1.4<x<11.6: put(('cfence*',int(x)%3),lambda x=x:snowy(cfence(3.,2.5,int(x)%3)),mv(x,0,58.14,ry=math.pi));M.col.append(dict(x=x,z=58.14,hx=1.5,hz=.09,a=0.,y0=0.,y1=2.55,m=0,f=3))
    M.edge(-10.2,58.05,54.3,58.35,-1,14);sg_=sgate
    put(('sgate',),lambda:sg_(9.6,2.5),mv(6.5,0,58.16));put(('signg',),lambda:snowy(signgate()),mv(6.5,0,58.3));P('booth',14.2,56.3,180);M.put(('bargate7',),lambda:bargate(7.6,0,0.),mv(12.3,0,57.1,ry=math.pi))
    # ---- gates of the bunker
    uq('por1',lambda:portalbox(-52.2,-41.8,6.6,23.,28.02));uq('por2',lambda:portalbox(-52.,-43.4,5.8,-15.02,-14.06,2.,1.8));P('blast',-53.9,19.86,180,y=0);P('blastS',-42.6,-13.86,0,y=0)
    [M.put(('uniq','backs',i),lambda i=i:backs(i),mv()) for i in range(14)];put(('gfr',6.),lambda:gframe(6.,4.6),mv(-47.,0,28.));put(('gfr',4.6),lambda:gframe(4.6,4.),mv(-47.7,0,-15.))
    for y in (4.,8.6):
        for z in (-5.,1.2,7.6,13.,19.2,25.4): M.lamp(-23.5,y,z,kind='tube',p=2.5)
        for x in (-14.4,-9.,-3.3,1.6,7.2): M.lamp(x,y,-28.8,kind='tube',p=2.5)
    for q in (('bench',-22.62,-5.2,-90,0,0),('cooler',-22.6,4.6,-90,0,0),('bench',-24.38,20.4,90,0,1),('cabinet',-24.36,9.,90,0,0),('army',-22.8,12.6,90,4.4,0),('bench',-24.38,3.,90,4.4,1),('cabinet',-22.66,-6.4,-90,4.4,2),('locker',-24.32,26.4,90,4.4,1),('bench',-16.,-27.82,180,0,0),('cabinet',3.6,-27.86,180,0,1),('cooler',.6,-29.8,0,0,0),('bench',9.4,-27.82,180,4.4,1),('cabinet',-15.8,-29.74,0,4.4,0),('army',.4,-29.6,0,4.4,1)): P(q[0],q[1],q[2],q[3],y=q[4],seed=q[5])
    # ---- T yard
    for q in (('ttent',-6.9,50.6,8),('tbox',20.6,52.4,-172,1),('hedge',2.6,55.4,20,0),('hedge',5.9,54.6,50,1),('hedge',9.4,55.3,5,2),('cblock',.4,41.6,4),('cblock',2.2,41.5,-3,1),('crate2',-8.8,41.4,4,1),('crate',-8.9,43.1,-6,0),('army',-8.8,44.7,84,0),('barrel',22.9,43.,0,0),('barrel',22.2,42.7,0,1),('pal0',19.4,41.2,2),('pal2',18.,41.2,-3),('berm',17.8,56.8,3,0),('berm',-5.2,56.7,-4,1),('bermS',-9.,54.4,88,1),('bermS',22.9,47.4,92,2),('bagw',12.6,48.4,4),('bagw',10.,48.6,-3,1),('crateL',13.2,42.6,2,1),('gen',16.,41.3,0),('lumpS',2.9,56.8,0,1),('lumpS',10.6,57.,0,2),('lmast9',-7.6,57.4,180),('lmast9',23.4,44.6,-90),('speak',11.8,40.6,0),('drum',21.,45.4,96,1)): P(q[0],q[1],q[2],q[3],seed=q[4] if len(q)>4 else 0)
    P('army',-8.8,44.7,80,y=.64,seed=1)
    # ---- the pass, middle yard
    for q in (('hedge',2.6,30.2,30,0),('bermS',-5.,38.8,4,0),('barrel',-5.3,30.6,0,0),('barrel',-5.4,31.3,0,1),('lump',2.8,35.,60,1),
        ('rtower',-3.4,4.6,0),('gen',-3.4,4.6,90),('apc',-5.6,20.4,72),('tbox',5.7,-8.4,2,0),('bagw',2.6,14.8,4,0),('bagw',.1,14.9,-3,1),('bagl',4.7,13.9,58,0),('baga',4.6,1.2,0,0),('bagw',-9.4,9.,88,1),('bagw',-9.3,11.5,94,0),('crate2',-12.6,10.8,4,1),('crate',-12.7,12.5,-6,2),('barrel',-13.2,13.8,0,0),('crate2',6.5,24.6,3,0),('crate',6.7,26.3,-8,1),('pal1',6.9,14.,0),('hedge',-1.4,-3.2,20,1),('hedge',-7.6,-5.8,45,2),('dumpster',-12.9,25.6,90,1),('lump',-12.2,21.8,80,2),('berm',-8.7,26.6,-8,2),('bermS',3.,26.6,6,0),('bermS',6.6,9.6,90,1),('hpipe',-5.1,-14.25,0),('hpipe3',-.55,-14.25,0),('hpipe3',2.45,-14.25,0),('drum',-9.6,-13.8,10),('cblock',-8.6,1.6,80),('cblock',-8.7,-.3,96,1),('lmast9',6.9,22.4,-90),('lmast9',-13.2,3.,90),('cyl',-13.4,8.6,90,1),('jerry',3.9,16.2,30),('lumpS',-10.8,6.8,0,0),('lumpS',1.2,24.4,40,2)): P(q[0],q[1],q[2],q[3],seed=q[4] if len(q)>4 else 0)
    M.edge(-5.05,2.95,-1.75,6.25,0,2.4);P('crate',-12.6,10.7,20,y=1.6,seed=0)
    # ---- lane, boiler
    for q in (('dumpster',-31.6,-10.2,0),('barrel',-29.6,-9.8,0,0),('barrel',-28.9,-9.9,0,1),('pal0',-26.6,-14.1,0),('pal1',-25.2,-14.1,4),('hedge',-20.4,-12.2,30,2),('cblock',-16.4,-12.6,90),('bagw',-23.6,-10.8,90,0),('berm',-29.4,-13.9,3,1),('logs',-21.4,-14.3,0),('lumpS',-18.,-9.9,0,1),('crateL',-17.8,-14.,3,2)): P(q[0],q[1],q[2],q[3],seed=q[4] if len(q)>4 else 0)
    # ---- north yard
    for q in (('tentA',-33.4,-36.4,90),('tentA',-33.6,-27.6,90),('wtower',-50.6,-38.4,0),('ttent',-41.6,-27.,-12,1),('spr',-51.9,-31.6,0,0),('spr',-52.4,-22.8,0,1),('sprS',-44.8,-40.4,0,1),('spr',-40.4,-17.,0,2),('sprS',-37.8,-16.4,0,0),('logs',-39.2,-32.,90),('snowm',-38.2,-21.4,50),('crate2',-28.95,-32.4,1,0),('army',-28.5,-30.6,90,0),('barrel',-39.,-38.8,0,0),('barrel',-39.6,-38.4,0,1),('bagw',-46.4,-22.,4,0),('bagw',-49.,-21.8,-4,1),('hedge',-44.2,-19.6,40,0),('hedge',-52.4,-17.6,10,1),('lmast9',-42.4,-15.9,180),('berm',-48.6,-29.8,75,0),('berm',-36.4,-22.6,-20,2),('lump',-29.6,-20.6,30,3),('gen',-29.4,-23.2,90),('jerry',-30.5,-22.8,20),('speak',-28.6,-16.2,0),('cblock',-45.2,-31.6,20)): P(q[0],q[1],q[2],q[3],seed=q[4] if len(q)>4 else 0)
    # ---- road in the north
    for q in (('tplow',-34.6,-50.4,84),('spr',-51.6,-54.6,0,2),('sprS',-52.,-49.4,0,0),('spr',-46.8,-56.2,0,0),('sprS',-41.6,-56.4,0,1),('spr',-29.6,-56.2,0,1),('sprS',-25.2,-55.8,0,0),('snowm',-46.,-45.4,-70),('hedge',-29.4,-46.4,30,0),('hedge',-28.4,-49.4,5,1),('bagw',-41.8,-46.4,86,0),('bagw',-41.9,-49.,92,1),('berm',-37.,-55.4,4,0),('berm',-34.,-43.4,-3,1),('bermS',-24.4,-43.4,0,2),('lump',-50.6,-45.,20,0),('crate2',-31.,-43.3,4,1),('barrel',-29.4,-43.,0,1),('cone',-40.6,-52.6,0),('cone',-40.8,-49.6,0),('logs',-37.,-43.1,0)): P(q[0],q[1],q[2],q[3],seed=q[4] if len(q)>4 else 0)
    # ---- CT
    for q in (('apc',11.4,-55.3,88),('ttent',-10.6,-55.6,-90,0),('ttent',26.2,-54.3,-86,1),('bagw',-1.4,-44.,4,0),('bagw',9.4,-44.1,-3,1),('hedge',-14.6,-46.,30,1),('hedge',19.6,-46.,10,2),('army',-15.6,-43.2,0,0),('crate2',-13.6,-43.3,-4,1),('crate',-4.2,-57.,3,2),('barrel',17.4,-57.2,0,0),('barrel',18.1,-57.3,0,1),('drum',20.,-57.,8,1),('berm',3.4,-57.1,2,0),('berm',32.6,-57.2,-4,1),('bermS',-14.8,-57.2,3,2),('lmast9',1.6,-57.4,0),('lmast9',21.2,-52.2,-60),('gen',15.6,-43.2,0),('cyl',13.8,-43.,0,2),('cone',14.8,-49.,0),('cone',17.6,-48.8,0),('dumpster',-20.8,-43.2,0),('barrel',-19.,-43.,0,1),('pal1',-22.,-45.4,90),('lumpS',7.4,-43.2,0,1),('speak',18.6,-42.4,0),('lump',-21.6,-50.2,0,1) if 0 else ('cblock',-17.4,-46.6,85)): P(q[0],q[1],q[2],q[3],seed=q[4] if len(q)>4 else 0)
    # ---- road in the north-east, strip behind the hangar
    for q in (('tfuel',43.6,-46.,-94),('crate2',52.6,-55.,4,0),('crate',52.8,-53.2,-6,1),('barrel',50.9,-55.4,0,0),('bagw',37.4,-49.4,88,0),('bagw',37.5,-51.9,94,1),('hedge',37.6,-54.6,40,0),('hedge',48.6,-43.2,15,1),('berm',47.6,-56.6,3,2),('lump',38.6,-42.7,0,0),('cblock',31.2,-52.4,90),('pal0',43.8,-42.,0),('pal3',42.4,-42.1,4),('barrel',53.,-39.6,0,1),('crateL',53.,-31.4,90,0),('cyl',51.5,-20.4,90,0),('lumpS',52.8,-35.6,0,2),('lumpS',52.6,-23.,0,0),('hedge',52.4,-17.2,30,2)): P(q[0],q[1],q[2],q[3],seed=q[4] if len(q)>4 else 0)
    # ---- alley of the hangar
    for q in (('dumpster',19.8,-38.6,90),('barrel',20.4,-36.2,0,0),('barrel',19.8,-36.,0,1),('crate2',13.2,-34.8,3,0),('pipes',13.1,-20.,90,0),('pal1',20.2,-23.9,0),('pal0',20.2,-29.6,90),('drum',13.,-37.6,90,1),('bagw',14.2,-17.,8,0),('lumpS',12.9,-25.4,0,1),('bermS',19.4,-17.2,80,0),('hgate',16.6,-22.4,0) if 0 else ('cone',18.6,-33.,0)): P(q[0],q[1],q[2],q[3],seed=q[4] if len(q)>4 else 0)
    # ---- apron, landing place
    for q in (('jet',45.4,-6.6,96),('jladder',40.7,-7.9,6),('tugc',31.6,-5.4,-70),('mtrol',28.2,-4.4,-74),('mtrol',24.8,-3.6,-78),('tfuel',26.6,-11.6,82,1) if 0 else ('bagw',24.6,-10.4,86,0),('bagw',24.8,-7.8,94,1),('hedge',30.8,-11.6,30,0),('hedge',34.4,-1.6,10,1),('cone',38.2,-12.,0),('cone',38.4,-1.4,0),('cone',51.8,-13.2,0),('crate2',13.4,-13.2,4,1),('army',13.2,-11.6,90,0),('drum',22.6,2.1,0,1),('ibc',24.2,2.2,0),('pal2',12.6,1.9,2),('barrel',13.4,-9.8,0,0),('lmast9',22.4,-14.2,0),('lmast9',53.3,6.4,-120),('berm',52.4,-.4,86,0),('bermS',29.4,2.2,3,1),('lump',50.6,-14.,10,2),('crate',9.3,1.9,0,1) if 0 else ('cone',21.8,-1.4,0)): P(q[0],q[1],q[2],q[3],seed=q[4] if len(q)>4 else 0)
    P('heli',44.6,15.6,-14)
    for i in range(14): a=i*math.pi/7;P('lbox',44.6+8.9*math.sin(a),15.9+8.9*math.cos(a),0,seed=i) if 35.4<44.6+8.9*math.sin(a)<53.6 else None
    for q in (('sock',53.1,28.,30),('barrel',36.,5.4,0,0),('barrel',36.6,4.4,0,1),('crate2',36.3,14.2,2,0),('crate',36.2,12.4,5,1),('army',36.1,17.,90,0),('cyl',35.5,24.,90,1),('pal1',52.8,24.8,90),('pal0',52.7,26.4,88),('bagw',38.8,27.2,4,0),('hedge',49.6,27.4,20,1),('bermS',52.6,20.,90,1),('gen',36.2,22.2,90),('cblock',46.6,4.2,6)): P(q[0],q[1],q[2],q[3],seed=q[4] if len(q)>4 else 0)
    # ---- fuel yard
    for z in (52.6,47.6,42.6): P('htank',47.4,z,0)
    for q in (('tfuel',38.2,48.6,4,0),('pump',42.2,50.2,90),('pump',42.2,45.2,90),('drum',28.4,31.,0,0) if 0 else ('drum',26.2,34.6,90,0),('drum',26.2,36.2,84,1),('barrel',31.6,35.,0,0),('barrel',32.3,34.6,0,1),('barrel',32.,35.8,0,0),('pal3',25.2,48.4,0),('pal1',25.2,50.,4),('crate2',30.8,56.4,4,1),('crate',32.6,56.6,-5,0),('bagw',36.6,37.4,4,0),('bagw',39.2,37.2,-4,1),('hedge',44.6,34.,30,0),('hedge',33.4,43.4,10,2),('berm',40.6,57.,2,1),('berm',52.8,36.4,88,2),('bermS',26.,56.8,4,0),('lump',52.4,57.,0,1),('cyl',25.1,40.6 if 0 else 53.,90,2),('lmast9',53.2,56.6,-150),('lmast9',24.9,31.,60),('cblock',43.8,38.2,90),('cblock',43.8,40.,88,1),('cone',35.6,53.6,0),('cone',35.8,44.2,0),('ibc',33.8,30.,0,1),('hpipe',50.2,34.,0)): P(q[0],q[1],q[2],q[3],seed=q[4] if len(q)>4 else 0)
    # ---- alley to the west, west yard
    for q in (('dumpster',-8.,38.,0),('dumpster',-10.2,38.1,0,1),('crate2',-12.9,32.2,4,0),('barrel',-11.2,31.8,0,0),('drum',-24.6,38.2,0,1),('pal0',-26.8,38.2,3),('hedge',-16.2,34.2,20,0),('bagw',-22.2,33.8,90,0),('hpipe',-18.,29.75,0) if 0 else ('cone',-19.4,37.,0),('bermS',-26.,30.,3,1),('lumpS',-15.8,30.2,0,1),('lmast9',-6.8,31.8,90) if 0 else ('cyl',-14.6,38.4,0,1),
        ('ttent',-37.8,49.8,30,1),('spr',-51.8,55.6,0,0),('spr',-52.,44.6,0,1),('sprS',-48.4,56.,0,1),('spr',-52.2,33.6,0,2),('sprS',-35.6,56.2,0,0),('spr',-36.2,30.4,0,0),('baga',-43.2,38.6,-160,0) if 0 else ('bagw',-43.4,38.6,4,0),('bagw',-46.,38.4,-4,1),('hedge',-40.,33.4,20,0),('hedge',-52.6,38.8,40,1),('snowm',-46.2,52.4,60),('logs',-38.8,56.6,0),('crate2',-31.2,45.6,4,0),('crate',-31.4,47.2,-5,1),('barrel',-30.,47.9,0,0),('berm',-41.2,43.4,30,0),('berm',-47.4,47.,-60,1),('lump',-33.6,36.4,0,3),('lump',-46.8,31.,40,2) if 0 else ('cblock',-37.8,37.6,30),('lmast9',-30.2,56.6,150),('lmast9',-42.,29.6,30),('speak',-53.2,29.6,0)): P(q[0],q[1],q[2],q[3],seed=q[4] if len(q)>4 else 0)
    # ======== rooms
    # ---- hangar
    P('jet',36.6,-27.4,180,y=0);P('jladder',37.9,-21.7,-90,y=0)
    for q in (('toolc',33.,-24.4,20),('engst',28.6,-30.6,12),('workb',22.5,-25.2,90,0),('workb',22.5,-28.4,90,1),('locker',22.35,-17.4,90,0),('locker',22.35,-31.6 if 0 else -19.2,90,1) if 0 else ('cyl',22.4,-23.2,90,1),('tugc',44.2,-21.6,-150),('mtrol',44.8,-29.6,10),('crate2',47.9,-18.4,3,0),('crate',46.2,-17.7,-6,1),('army',48.7,-20.4,90,0),('drum',49.3,-22.6,90),('barrel',49.2,-29.4,0,0),('barrel',49.4,-30.1,0,1) if 0 else ('cone',42.2,-32.4,0),('cone',31.4,-20.,0),('cone',42.,-21.6,0),('rack',28.6,-36.9,0,0) if 0 else ('rackS',28.6,-37.1,0,0),('rackS',31.6,-37.1,0,2),('crate2',24.2,-36.6,4,2),('crate',42.8,-36.8,3,0),('crate2',44.6,-37.,-3,1),('ibc',46.6,-39.2,0),('gas',23.,-21.4,0) if 0 else ('jerry',30.2,-32.4,40),('bagw',27.6,-19.2,10,0),('bagw',25.2,-19.6,-5,1),('pal1',24.4,-34.,90)): P(q[0],q[1],q[2],q[3],y=0,seed=q[4] if len(q)>4 else 0)
    rails(M,22.,-37.8,48.1,-37.8,4.4);put(('srailH',),lambda:srail(7.2,4.4),mv(48.06,0,-34.2));M.edge(48.0,-37.8,48.1,-30.6,0,5.4)
    for q in (('crate',30.4,-39.34,1,0),('crateS',31.7,-39.52,-9,1),('army',26.4,-39.5,0,0),('locker',40.4,-39.72,0,1),('cabinet',42.,-39.74,0,0),('crate',44.4,-39.35,0,2)): P(q[0],q[1],q[2],q[3],y=4.4,seed=q[4] if len(q)>4 else 0)
    for x in (28.6,36.,43.4):
        for z in (-35.,-27.,-19.): M.lamp(x,shell_h(x)-.95,z,kind='hall',p=4.4)
    for x,z in ((25.,-38.9),(34.,-38.9),(43.,-38.9)): M.lamp(x,4.2,z,kind='tube',p=2.6)
    # ---- workshop
    P('apc',19.4,11.4,176,y=0,seed=1);P('tbed',13.6,20.4,186,y=0)
    for q in (('workb',24.95,18.,-90,0),('engst',21.6,21.4,70),('toolc',17.,15.6,30),('toolc',16.4,24.6,-60),('hoist',0,0,0) if 0 else ('tires',10.2,26.8,0),('tires',11.4,27.,0,1),('crate2',24.4,26.6,3,1),('crate',22.6,27.,-7,0),('drum',9.5,23.6,90,1),('barrel',24.8,13.2,0,0),('barrel',24.7,14.,0,1),('cone',17.2,6.8,0),('cone',21.8,7.,0),('cyl',9.5,14.6 if 0 else 15.,90,0),('locker',18.6,27.6,180,0),('locker',16.8,27.6,180,1)): P(q[0],q[1],q[2],q[3],y=0,seed=q[4] if len(q)>4 else 0)
    rails(M,10.95,6.2,25.6,6.2,4.4);put(('srailW',),lambda:srail(7.2,4.4),mv(10.94,0,9.8));M.edge(10.88,6.2,10.98,13.4,0,5.4)
    for x in (13.4,21.4):
        for z in (9.2,16.4,24.): M.lamp(x,8.8,z,kind='hall',p=4.)
    for x in (13.,21.): M.lamp(x,4.2,5.1,kind='tube',p=2.4)
    P('crate',20.6,4.66,2,y=4.4,seed=0);P('crateS',22.,4.6,-8,y=4.4,seed=2)
    # bridge
    for x in (8.86,10.94):
        for z in np.arange(-15,3.1,3.): put(('bpost',),lambda:bpost(1.55),mv(x,5.4,z+(.06 if z<-14 else -.06 if z>2.5 else 0)))
    # ---- barrack
    put(('srailB',),lambda:srail(7.4,4.4),mv(-20.05,0,15.5));M.edge(-20.1,11.8,-20.,19.2,0,5.4);rails(M,-20.,11.74,-15.,11.74,4.4)
    for x,y,z in ((-18.5,8.6,14.),(-18.5,8.6,19.)): M.lamp(x,y,z,kind='tube',p=3.6)
    M.lamp(-17.6,4.2,10.9,kind='tube',p=2.4)
    # ---- command house: stairs, staff
    for y in (8.6,): M.lamp(-3.3,y,-37.4,kind='tube',p=3.4);M.lamp(-3.3,y,-32.6,kind='tube',p=3.2)
    for x,z,a in ((-1.4,-25.9,180),(.6,-25.9,180),(2.6,-25.9,180)) if 0 else ((-1.2,-21.4,0),(.8,-21.4,0),(4.6,-21.4,0),(6.6,-21.4,0)): P('console',x,z,a,y=4.4,seed=int(abs(x)));P('ochair',x+.1,z+.95,a+170,y=4.4,seed=int(x)%2)
    put(('mapb',5.6),lambda:mapboard(0,5.6,2.6),mv(2.6,4.4,-27.16,ry=0));P('ptable',-10.4,-21.8,0,y=4.4);put(('mapb',4.),lambda:mapboard(1,4.,2.3),mv(-16.96,4.4,-21.8,ry=R_(90)));P('ptable',4.6,-35.6,90,y=4.4) if 0 else None
    for x,z,a in ((-12.4,-21.8,90),(-8.4,-21.8,-90),(-10.9,-23.1,0),(-9.9,-20.5,180)): P('chair',x,z,a+180,y=4.4,seed=1)
    rg=np.random.default_rng(8)
    for x in (-14.4,-12.7,-11.,-9.3): P('shelfm',x,-35.42,180,y=0,seed=int(-x)%2);P('shelfm',x,-35.94,0,y=0,seed=int(-x*3)%2)
    for x,z,a in ((2.,-33.9,4),(6.6,-34.2,-6),(2.4,-37.9,2),(6.8,-38.,88)): place.GRP['tabl'](M,x,z,a,0,rg)
    for x in (-12.6,-10.4,-8.2): P('desk',x,-22.02,0,y=0,seed=int(-x)%2);P('ochair',x+.1,-22.9,20,y=0,seed=0);P('desk',x,-21.2,180,y=0,seed=int(-x*3)%2);P('ochair',x-.15,-20.3,200,y=0,seed=1)
    put(('mapb',4.4),lambda:mapboard(2,4.4,2.2),mv(1.2,0,-27.16));P('nstand',4.2,-25.9,10,y=0)
    for z in (-23.8,-22.4,-21.):
        for x in (-1.2,0.,1.3,2.5): P('chair',x+float(rg.uniform(-.08,.08)),z,180+float(rg.uniform(-9,9)),y=0,seed=int(x)%2)
    # ---- garage
    P('tplow',-22.6,52.6,-84,y=0,seed=1) if 0 else P('ttent',-21.,52.9,-88,y=0,seed=1);P('snowm',-14.6,54.6,20,y=0);P('snowm',-16.4,54.8,8,y=0)
    for q in (('workb',-24.,40.6,0,0),('workb',-14.8,40.6,0,1),('toolc',-26.6,44.4,90),('tires',-27.2,41.,0),('tires',-27.2,42.2,0,1),('drum',-27.4,47.4,90),('barrel',-11.6,41.,0,0),('barrel',-12.3,40.7,0,1),('crate2',-18.2,46.,4,1),('crate',-18.4,44.4,-6,2),('locker',-22.,56.6,180,0) if 0 else ('cone',-14.4,50.2,0),('rackS',-25.4,56.3,180,1),('rackS',-22.4,56.3,180,3),('cyl',-27.55,45.2,90,1)): P(q[0],q[1],q[2],q[3],y=0,seed=q[4] if len(q)>4 else 0)
    # ======== bunker
    P('ltable',-46.,-3.,0,y=-2.5);P('rocket',-46.,-3.,45,y=-1.4);P('gantry',-48.25,-3.,0,y=-2.5)
    for a in ((-49.2,-8.,-41.,-8.),(-51.,2.,-42.8,2.),(-51.,2.,-51.,-8.),(-41.,-8.,-41.,2.)): rails(M,*a,0.)
    put(('srailP',),lambda:srail(4.6,2.5),mv(-49.16,-2.5,-5.7));M.edge(-49.2,-8.,-49.1,-3.4,-2.5,1.05);put(('srailP',),lambda:srail(4.6,2.5),mv(-42.84,-2.5,-.3,ry=math.pi));M.edge(-42.9,-2.6,-42.8,2.,-2.5,1.05)
    rails(M,-37.6,-11.8,-37.6,10.,4.4);rails(M,-55.1,-11.8,-37.6,-11.8,4.4);put(('srailG',),lambda:srail(7.2,4.4),mv(-55.06,0,-8.2));M.edge(-55.12,-11.8,-55.02,-4.6,0,5.4)
    for x in (-37.4,):
        for z in (-6.6,-1.,4.6): P_col(M,x,z,4.2)
    for x in (-51.6,-46.,-41.6): P_col(M,x,-11.9,4.2)
    for q in (('console',-39.9,11.4,90,0) if 0 else ('crate2',-54.6,8.8,3,0),('crate2',-54.8,10.6,-3,1),('crate',-52.9,9.,10,2),('army',-54.9,13.6,90,0),('bagl',-50.4,11.,4,0),('crate2',-44.2,11.1,-3,2),('drum',-56.4,17.6,90),('drum',-56.4,15.8,86,1),('forklift',-52.4,15.6,-30),('pal1',-56.2,-1.,90),('pal0',-56.2,.6,88),('mtrol',-43.4,14.,95) if 0 else ('ibc',-41.8,18.9,0),('hedge',-45.,5.2,20,1),('crate2',-53.6,4.8,2,1),('crate',-39.,-9.4 if 0 else 7.6,4,1),('crate2',-39.2,5.8,-3,2),('barrel',-36.,-4.6,0,0),('barrel',-36.,-3.8,0,1),('cyl',-35.4,-7.6,-90,1),('crateL',-36.1,7.6 if 0 else 1.2,90,0),('crate2',-53.4,-12.9 if 0 else -2.4,3,2),('bench2',-35.5,-10.8 if 0 else -11.2,-90,0)): P(q[0],q[1],q[2],q[3],y=0,seed=q[4] if len(q)>4 else 0)
    for q in (('crate',-35.67,6.4,2,1),('crateS',-35.46,5.2,-8,2),('crate',-35.67,-7.,1,0),('army',-35.6,-9.6,90,0),('crate',-44.8,-13.34,1,2),('crateS',-43.6,-13.52,12,0),('crate',-52.4,-13.34,-1,1),('locker',-48.2,-13.7,0,0)): P(q[0],q[1],q[2],q[3],y=4.4,seed=q[4] if len(q)>4 else 0)
    for x,z in ((-54.,-1.),(-54.,8.),(-38.6,-10.),(-46.,7.),(-46.,15.),(-54.,16.),(-38.4,2.)): M.lamp(x,10.,z,kind='hall',p=4.8)
    for x,z in ((-52.,-13.),(-46.,-13.),(-40.,-13.),(-36.3,-7.),(-36.3,0.),(-36.3,7.)): M.lamp(x,4.2,z,kind='tube',p=2.7)
    for x,z,a in ((-49.7,24.,0),(-44.3,24.,0)): M.lamp(x,3.4,z,side='e' if x<-47 else 'w',kind='wall',p=3.)
    M.lamp(-49.96,2.9,-14.5,side='e',kind='wall',p=2.6);M.lamp(-45.44,2.9,-14.5,side='w',kind='wall',p=2.6)
    # control room over the hall, servers under it
    for z in (12.6,14.8,17.): P('console',-40.1,z,-90,y=4.4,seed=int(z)%3) if 0 else P('console',-40.05,z,90,y=4.4,seed=int(z)%3);P('ochair',-39.,z+.1,-100,y=4.4,seed=int(z)%2)
    for z in (11.4,12.1,12.8,15.4,16.1,16.8,17.5): P('srack',-35.5,z,-90,y=4.4,seed=int(z*10)%3)
    for z in (15.6,16.3,17.,17.7,18.4): P('srack',-37.7,z,90,y=0,seed=int(z*10)%3);P('srack',-38.55,z,-90,y=0,seed=int(z*7)%3)
    for z in (11.,11.7,12.4): P('srack',-35.45,z,-90,y=0,seed=int(z*10)%3)
    M.lamp(-38.,4.2,13.,kind='tube',p=2.8);M.lamp(-36.4,4.2,17.6,kind='tube',p=2.4);M.lamp(-38.,8.5,13.,kind='tube',p=2.8);M.lamp(-38.,8.5,17.4,kind='tube',p=2.8)
    # tunnel
    for x in (-38.,-32.,-26.,-20.,-15.4): M.lamp(x,-.15,-4.,kind='tube',p=2.5)
    for x in np.arange(-38.9,-15,4.): put(('ctray4',),lambda:ctray(4.),mv(x,-.75,-5.17));put(('tpipe',),lambda:tpipe(4.),mv(x,-.55,-2.82))
    M.lamp(-13.,-.7,-5.16,side='s',kind='wall',p=2.2)
    # ======== pictures on the ground
    f=M.fdec;f(44.6,15.9,13.6,13.6,'heli',14);f(36.6,-26.4,5.6,5.6,'A',0) if 0 else f(36.4,-19.4,3.4,3.4,'A',0);f(-46.4,13.8,3.4,3.4,'B',0);f(6.5,53.,6.,2.,'stop',0)
    for z in np.arange(-13,3,2.4): f(37.,z,.16,1.8,'liney',0);
    for q in (((-29.6,53.1),(-33.,53.),(-36.,51.4),(-38.6,48.6),(-43.,43.4),(-49.4,36.),(-47.6,29.2)),((-47.9,-16.2),(-50.6,-20.),(-51.,-26.),(-46.6,-33.),(-43.6,-41.),(-45.4,-47.6),(-39.,-51.6),(-31.,-51.2),(-24.,-50.6)),((-53.4,-51.4),(-46.,-51.2),(-38.8,-50.8)),((-39.,-22.6),(-37.6,-19.),(-32.,-17.6),(-29.,-19.4)),((52.4,-41.4),(52.5,-32.),(52.6,-22.),(52.4,-15.4))): tracks(M,q)
    drifts(M);ices(M)
    # ======== furniture of the rooms
    wl=lambda *S_:tuple(i for i,q in enumerate(M.ops) if q['a'] and not any(q['w']>=0 and M.specs[q['w']] is s for s in S_))
    n=[M.furnish(BARR,seed=5,dens=.93,skip=wl(IWA),lampd=6.,lp=2.7,lamp='tube',gap=(.05,.5)),M.furnish(STAB,seed=6,dens=.86,skip=wl(IWC),lampd=6.,lp=2.9,lamp='tube',gap=(.1,.8)),M.furnish(WORKL,seed=7,dens=.86,skip=wl(IWK),lampd=7.,lp=3.3,lamp='tube',gap=(.1,.9))];print('furniture',n)
place.GRP.update({
 'bunk+':lambda M,x,z,a,y,r:(M.prop('bunk',*_A(x,z,a)(-.28,0),a,y=y,seed=int(r.integers(3))),M.prop('nstand',*_A(x,z,a)(.52,-.76),a+float(r.uniform(-4,4)),y=y)),
 'srack3':lambda M,x,z,a,y,r:[M.prop('srack',*_A(x,z,a)(d,0),a,y=y,seed=int(r.integers(3))) for d in (-.68,0,.68)],
 'cons+':lambda M,x,z,a,y,r:(M.prop('console',x,z,a,y=y,seed=int(r.integers(3))),M.prop('ochair',*_A(x,z,a)(float(r.uniform(-.3,.3)),.95),a+180+float(r.uniform(-40,40)),y=y,seed=int(r.integers(2)))),
 'army2':lambda M,x,z,a,y,r:(M.prop('army',x,z,a+float(r.uniform(-3,3)),y=y,seed=int(r.integers(2))),r.random()<.7 and M.prop('army',x,z,a+float(r.uniform(-9,9)),y=y+.64,seed=1)),
 'tabl':lambda M,x,z,a,y,r:(M.prop('table',x,z,a,y=y,seed=int(r.integers(2))),M.prop('chair',*_A(x,z,a)(-.35,.66),a+180+float(r.uniform(-20,20)),y=y,seed=0),M.prop('chair',*_A(x,z,a)(.4,.7),a+180+float(r.uniform(-20,20)),y=y,seed=1))})
BARR=[('bunk+',.8,1.02),('bunk+',.8,1.02),('bunk+',.8,1.02),('bunk+',.8,1.02),('locker',.82,.28),('locker',.82,.28),('tabl',.75,.46),('bench',.82,.22),('stove',.6,.62),('army2',.76,.36),('shelfm',.82,.24)]
STAB=[('desk+',.78,.42),('desk+',.78,.42),('cabinet',.44,.26),('locker',.82,.28),('srack3',1.02,.45),('cons+',.96,.48),('cooler',.2,.2),('shelfm',.82,.24),('shelfm',.82,.24),('bench',.82,.22),('army2',.76,.36)]
WORKL=[('workb',1.22,.44),('rack',1.45,.58),('rack',1.45,.58),('drums2',.62,.34),('crates2',.66,.66),('cyl',.64,.35),('toolc',.5,.3),('locker',.82,.28),('pal',.64,.54),('crateL',.78,.78),('tires',.45,.45),('army2',.76,.36)]
def backs(i=0):
    """walls of houses beside the rock, seen where the rock leans back; small pieces, so that none is missed"""
    g=G()
    if i==13: g.box(-23.,-16.4,-.2,4.6,-58.03,-57.97,'plaster',hx('c4c8ba'),skip='fb');return g
    z0=-9.+37.6*i/13;g.box(-33.03,-32.97,-.2,9.2,z0,z0+37.6/13,'brick',hx('ece9e2'),skip='rb'+('' if i in(0,12) else 'kf'));return g
def G_at(g,x,y,z,a=0.):
    g.fin();sn=getattr(g,'Sn',None);o=G();o.join(g,mv(x,y,z,ry=R_(a)));o.fin()
    if sn is not None: o.Sn=sn
    return o
def tpipe(L=4.):
    """two pipes on a wall behind; along x, wall at z=0 is behind +z"""
    g=G()
    for y,r,c in ((0,.10,'b8bcb8'),(-.30,.07,'a8442e')): g.tube([(-L/2,y,-.16),(L/2,y,-.16)],r,'metal',hx(c),8)
    for x in (-L/4,L/4): g.box(x-.03,x+.03,-.42,.14,-.28,0,'metal',STL,skip='')
    return g
def drifts(M):
    """snow against the walls of the yards"""
    r=np.random.default_rng(4);n=0
    for p in M.panels:
        if p.kind!='w' or not p.open or p.s is None or p.s.l is None or p.s.l=='cont' or M.near(p)<=.9 or p.H<2.: continue
        gr,ov=ground(M,p)
        for u0,u1,a0,a1,_,tp in gr:
            if abs(a0-a1)>.01 or abs(a0)>.05: continue
            u=u0+r.uniform(0,.8)
            while u<u1-1.6:
                L=min((2.4,3.6,5.)[int(r.integers(3))],u1-u)
                if L<1.8: break
                L=2.4 if L<3. else 3.6 if L<4.6 else 5.
                if u+L<=u1+.01 and r.random()<.74 and not any(u+.1<h[1] and u+L-.1>h[0] and h[2]<a0+.6 for h in p.holes) and not any(u+.2<h[1] and u+L-.2>h[0] and h[2]<a0+.6 and h[1]-h[0]>.7 for h in p.det) and all(not solid_at(M,M.pt(p,u+q*L,a0+.4,.5)) for q in (.1,.5,.9)):
                    c=M.pt(p,u+L/2,a0,.4);
                    if opensky(M,c[0],c[2],a0): k=int(r.integers(3));M.put(('drift',L,k),lambda:drift(L,1.05,.34+.12*k,k),onw(p,u+L/2,a0,0.));n+=1
                u+=L*.9+r.uniform(0,1.4)
    print('drifts',n)
def ices(M):
    r=np.random.default_rng(5);n=0
    for p in M.panels:
        if p.kind!='w' or not p.open or p.s is None or not p.s.st or M.near(p)<=.3: continue
        for u0,u1 in runs_top(M,p,p.H):
            if p.H<4: continue
            u=u0+.3
            while u<u1-3.1:
                if r.random()<.42: k=int(r.integers(2));M.put(('ice',k),lambda:icicles(3.,k,.34+.14*k),onw(p,u+1.5,p.H-.04,.17));n+=1
                u+=3.05
    print('ice',n)
START=(6.,47.)
SOFT={'big','jladder','lbox','spr','sprS','spr*','drift','ice','rib','ctray4','tpipe','lump','lumpS','berm','bermS','ladder','mapb','tent','signg','sgate','cfence*','fence*','railx','srailH','srailW','srailB','srailP','srailG','wire3','hedge*'}
def head(M,N): return dict(st=dict(A=[36.4,0.,-26.,8.5],B=[-46.,-1.25,-3.,9.]),sp=dict(T=[[2.4,44.6],[5.6,44.],[9.,44.4],[15.8,44.6],[-4.6,44.8],[0.,48.8],[4.,49.6],[7.6,49.2],[15.6,50.6],[16.8,47.2]],CT=[[-8.,-47.4],[-4.2,-48.6],[-.4,-48.2],[3.6,-49.4],[7.4,-48.4],[11.,-49.6],[-6.,-51.4],[1.2,-53.],[14.6,-46.],[18.,-52.]]),bz=dict(T=[-10,40,24,58],CT=[-16.4,-58,22,-42]),sun=LOOK['dir'])
LOOK=dict(sun=np.array([1.,.90,.76])*2.35,zen=np.array([.26,.43,.78])*.95,hor=np.array([.74,.83,.95])*.92,gnd=np.array([.62,.68,.78])*.75,amb=np.array([.09,.105,.13]),dir=(.50,.62,.60),lt=(.96,.98,1.))
if __name__=='__main__':
    import time,sys;t=time.time();M=layout();M.build();print('build',round(time.time()-t,2),len(M.panels),M.sol.shape);pre(M);M.dress(3);print('dress',round(time.time()-t,2),'inst',len(M.inst),'charts',len(M.charts));props(M);print('props',round(time.time()-t,2));M.g.fin();k={}
    for q in M.inst: n=q['k'][:2] if q['k'][0] in('big','uniq') else q['k'][0];k[n]=k.get(n,0)+len(M.lib[q['k']].F)
    print('arch',len(M.g.F),'props',sum(k.values()),sorted(k.items(),key=lambda x:-x[1])[:40]);import arch;arch.libsave()
