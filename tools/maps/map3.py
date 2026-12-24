"""«Оаза»: white palace by a lake: garden with canals, bath with domes, tea house, caravan yard, jetty"""
import themeo;themeo.use()
from faco import *
from kitob import *
from kitw import VN,ss,fbm,ridge,rocky,rockwall,hfield,vnorm
import place
DOORS={};CLO='oas'
SND=spec('sand','ffffff');PVS=spec('pave','f2e4ca',b='sand');PVM=spec('pave','fbf4e8',b='sand');MRB=spec('ashlar','f6f0e4');TER=spec('terra','ffffff');ZLF=spec('zel','ffffff');ZLW=spec('zel','ffffff');GRS=spec('grass','ffffff');WDF=spec('wood','b48c62');RTE=spec('terra','e8d8c8');QUA=spec('ashlar','e6d8bc')
RIA=spec('plaster','f5ede0',b='brick',dmg=.07,st='riad');CARW=spec('plaster','e6bb8a',b='brick',dmg=.20,st='riad',tone='och',pdoor=.16,pf=0,pmash=.28);BTW=spec('plaster','eec9aa',b='brick',dmg=.10,st='riad',pdoor=.05,pf=.10,pwin0=.25);GDW=spec('plaster','e8c594',b='brick',dmg=.24,st='riad',tone='och',pdoor=0,pwin0=.12,pf=0);WWH=spec('plaster','f3e2c8',b='brick',dmg=.10,st='riad',pdoor=.14,pmash=.26);EWH=spec('plaster','f4ead9',b='brick',dmg=.08,st='riad',pdoor=.12,pmash=.24);VER=spec('plaster','f5ede0',st='riad',top='plain');PAL=spec('plaster','f6efe3',b='brick',dmg=.04,st='riad',pdoor=.05,bay=3.6)
IWZ=spec('plaster','f6eedf',bands=(1.25,'ffffff','c89a3e'),bl='zel');IWO=spec('plaster','ecd0a8',b='brick',dmg=.16,bands=(1.0,'c98a5c','7a4a34'));IWB=spec('plaster','f4e8d6',bands=(2.,'ffffff','2f8a8e'),bl='zel');IWK=spec('plaster','f0dfc2',b='brick',dmg=.12,bands=(1.2,'3f8a8a','28585c'));IWT=spec('plaster','e9c08e',bands=(1.1,'8a3a2c','c89a3e'));IWP=spec('plaster','f3e8d6')
CLW=spec('plaster','efe2cc',beam='x');CLC=spec('carv','dcb98a');CLZ=spec('plaster','f3ead8',beam='y');PLK=spec('wood','a8825c');SLB=spec('plaster','efe4d2')
def near_of(M):
    B=np.array([q['b'] for q in M.play])
    def near(p):
        a=p.O+p.R*p.us[0]+(p.Up*p.vs[0] if p.kind!='w' else 0);b=p.O+p.R*p.us[-1]+(p.Up*p.vs[-1] if p.kind!='w' else 0);x0,x1=sorted((a[0],b[0]));z0,z1=sorted((a[2],b[2]));d=np.hypot(np.maximum(np.maximum(B[:,0]-x1,x0-B[:,2]),0),np.maximum(np.maximum(B[:,1]-z1,z0-B[:,3]),0)).min();return 1-d/9.
    return near
CAN=(-.95,0.) # floor of the canals
WAT=[(-56.4,-13.,-52.6,3.2),(-52.6,.8,-35.,3.2),(-35.,.8,-18.,3.2),(-18.,.8,-6.,3.2),(-6.,-4.,6.,8.),(6.,.8,18.,3.2),(18.,.8,42.,3.2),(42.,.8,54.,3.2),(-1.2,-13.6,1.2,-4.),(-1.2,8.,1.2,17.6),(-48.,14.,-42.,28.),(-42.4,-23.4,-38.4,-19.4)]
LAWN=[]
for sx in (-1,1):
    for a,b,c,d in ((2.8,-14.2,12.2,-5.6),(7.4,-5.6,12.2,-1.),(2.8,9.6,12.2,18.2),(7.4,5.,12.2,9.6),(4.6,-56.4,14.2,-51.),(4.6,-47.4,14.2,-42.)): x0,x1=sorted((sx*a,sx*c));LAWN.append((x0,b,x1,d))
PIT=[(x,z) for x in (-51.,-38.6) for z in (12.2,17.2,22.2,27.2)]+[(-35.4,z) for z in (14.8,19.4,29.4)]
LAWN+=[(x-.8,z-.8,x+.8,z+.8) for x,z in PIT]+[(-55.6,43.6,-50.2,56.2),(-45.8,43.6,-40.4,56.2),(-45.2,-55.4,-22.,-53.2),(-45.2,-46.8,-41.,-44.8),(20.,-57.2,33.,-54.6),(39.4,-57.2,52.4,-54.6)]
def layout():
    M=Map(13,base=-4.);Z=M.zone;A=M.air;S=M.solid
    def D(*a,**k): k.setdefault('hs',1);k.setdefault('fr',0);return M.door(*a,**k)
    def WN(x0,z0,x1,z1,y=5.3,h=1.75,**k): D(x0,z0,x1,z1,y,h,WDF,None,win=1,col=0,**k)
    Z(-61,-61,54,64,0,GDW,SND);Z(54,-25,67,-20.5,0,QUA,QUA)
    DOORS.clear()
    def DR(x0,z0,x1,z1,y,h,c,v=0,fr=(4,5),st=0,ri=.62,fl=TER): M.door(x0,z0,x1,z1,y,h,fl,None,arch=ri,pt=.25,fr=fr,il='plaster');DOORS[len(M.arches)-1]=dict(k='R',c=c,v=v,st=st)
    # ---- walls round the site
    Z(-61,7,-57,41,5.8,RIA);Z(-59,36,-33,41,5.8,WWH,RTE);Z(-61,41,-57,64,4.4,GDW);Z(-61,58,-35,64,3.4,GDW);Z(-35,54,-16,64,3.6,GDW);Z(-16,60,24,62,3.,GDW);Z(24,56,54,62,3.6,GDW);Z(-61,-61,-46,-44,6.6,RIA);Z(-61,-44,-51,-30,5.6,BTW,RTE)
    Z(-46,-74,-20,-56,8.8,PAL,RTE);Z(-20,-80,20,-58,14.6,PAL,RTE);Z(20,-74,54,-58,8.8,PAL,RTE);Z(-20,-58,-16,-40,6.6,RIA);Z(16,-58,18,-40,6.6,RIA)
    # ---- houses
    Z(-18,24,18,45,9.2,CARW,RTE);Z(-33,-44,-18,45,9.2,WWH,RTE);Z(-35,36,-33,45,9.2,WWH,RTE);Z(18,-9,42,45,9.2,EWH,RTE);Z(-59,-30,-33,7,9.8,BTW,RTE);Z(-51,-44,-33,-30,5.6,BTW,RTE);Z(-18,-40,16,-20,10.,RIA,RTE);Z(16,-40,30,-26,5.4,RIA,RTE);Z(16,-26,30,-9,5.6,RIA,RTE);Z(30,-40,54,-36,5.4,RIA,RTE);Z(42,-9,54,-6,5.2,RIA,RTE);Z(42,10,54,14,5.2,EWH,RTE)
    Z(-18,-16,-14,20,4.4,VER,RTE);Z(14,-16,18,20,4.4,VER,RTE);Z(-18,20,18,24,4.4,VER,RTE);Z(-18,-20,18,-16,4.4,VER,PVM);Z(-57,7,-53.6,36,4.4,VER,RTE);Z(-53.6,32.6,-33,36,4.4,VER,RTE)
    # ---- open places
    A(-16,45,24,60,0,None,SND);A(-35,45,-16,54,0,None,SND);A(24,45,42,56,0,None,SND);A(42,14,54,56,0,None,PVS);A(-57,41,-35,58,0,None,SND);A(-53.6,7,-33,32.6,0,None,PVS);A(-14,-16,14,20,0,None,PVM);A(42,-6,54,10,0,None,PVS);A(30,-36,54,-9,0,None,PVM);A(18,-58,54,-40,0,None,PVS);A(-16,-58,16,-40,0,None,PVM);A(-46,-56,-20,-44,0,None,PVS);A(-24,-44,-20,-12,0,None,PVS);A(54,-25,67,-20.5,0,None,QUA)
    # arcades of the garden and of the orange court
    for q in ((-18,-16,-14,20),(14,-16,18,20),(-18,20,18,24),(-14,-20,14,-16),(-57,7,-53.6,36),(-53.6,32.6,-33,36)): A(*q,0,4.,MRB,IWP,CLZ if q[2]-q[0]<9 else CLW,tag='ver',bare=1)
    lo=(0,4.);up=(4.4,8.6)
    for q in ((-18,-20,18,-16),(-18,-16,-14,20),(14,-16,18,20),(-18,20,18,24)): A(*q,4.4,None,PVM,tag='roofw')
    for q in LAWN: A(*q,0,None,GRS)
    # ---- caravan house
    A(-9,30,9,39.4,0,None,PVS);D(-7.2,39.4,-3.6,45,0,3.9,PVS,CARW,rich=(0,1),il='plaster');D(3.6,24,7.2,30,0,3.9,PVS,CARW,rich=(1,0),il='plaster')
    for q in ((-17,25,-9.8,34),(-17,34.4,-9.8,44),(9.8,25,17,34),(9.8,34.4,17,44),(-2.8,40.2,8.8,44)): A(*q,*lo,TER,IWO,CLW)
    D(-9.8,31.2,-9,33.2,0,2.8,TER,IWO);D(-9.8,35.4,-9,37.4,0,2.8,TER,IWO);D(9,32.6,9.8,34.4 if 0 else 34.,0,2.6,TER,IWO);D(9,35.,9.8,36.8,0,2.8,TER,IWO);D(-14.6,34,-12.8,34.4,0,2.8,TER,IWO);D(12.6,34,14.4,34.4,0,2.8,TER,IWO);D(-3.6,41,-2.8,42.8,0,2.8,TER,IWO);D(8.8,41,9.8,42.8,0,2.8,TER,IWO);DR(12.4,24,14.4,25,0,2.9,'5a3a28',2,(5,5));DR(-15.6,24,-13.6,25,0,2.9,'5a3a28',2,(5,5),1);D(17,38.6,18,40.6,0,2.8,TER,IWO)
    S(-9,30,9,31.8,4.2,4.4,SLB,PLK,PLK);S(7.2,31.8,9,39.4,4.2,4.4,SLB,PLK,PLK);M.ramp(-.2,37.6,7.2,39.4,0.,4.4,'x',MRB,steps=1,side=CARW);S(5.4,37.6,7.14,39.4,0,3.3,CARW);S(7.14,37.6,7.2,39.4,0,4.2,CARW)
    for q in ((-17,25,-6,29.6),(-5.6,25,5.6,29.6),(6,25,17,29.6),(-17,30,-9.8,44),(9.8,30,17,44)): A(*q,*up,WDF,IWO,CLW)
    D(-1,29.6,1,30,4.4,2.6,WDF,IWO);D(-6,26.4,-5.6,28.2,4.4,2.6,WDF,IWO);D(5.6,26.4,6,28.2,4.4,2.6,WDF,IWO);D(-14.6,29.6,-12.8,30,4.4,2.6,WDF,IWO);D(12.6,29.6,14.4,30,4.4,2.6,WDF,IWO);D(9,33.6,9.8,35.4,4.4,2.6,WDF,IWO)
    for x in (-13.6,-8.8,-3.6,2.6,8.,12.4): WN(x,24,x+1.4,25)
    DR(-1.,24,1.,25,4.4,2.7,'5a3a28',2,(5,5),1,.6,WDF);DR(-19,6.9,-18,8.9,4.4,2.7,'6a4a30',0,(5,4),0,.6,WDF);DR(18,8.4,19,10.4,4.4,2.7,'3d6480',1,(4,5),1,.6,WDF)
    for x in (-15.,): WN(x,44,x+1.4,45)
    for x in (12.6,): WN(x,44,x+1.4,45)
    # ---- west houses
    A(-32,-43,-25,-31,*lo,TER,IWK,CLW);A(-32,-30.4,-25,-11,*lo,TER,IWO,CLW);A(-32,-9.4,-19,-2.6,*lo,TER,IWT,CLW);A(-32,4.2,-19,13,*lo,TER,IWO,CLW);A(-32,13.4,-19,27.6,*lo,TER,IWK,CLW);A(-32,28,-25.6,44,*lo,TER,IWO,CLW);A(-25.2,28,-19,44,0,8.6,TER,IWZ,CLW,bare=1)
    A(-35,-1.8,-18,3.2,0,4.,MRB,IWB,CLZ,tag='p1',bare=1)
    DR(-29.4,-44,-27.4,-43,0,2.8,'3d6480',1);DR(-25,-37,-24,-35,0,2.8,'6a4a30',0,(5,4));DR(-25,-26,-24,-24,0,2.8,'2f6a70',1,(5,4));D(-29.6,-31,-27.6,-30.4,0,2.8,TER,IWO);D(-27.6,-11,-25.6,-9.4,0,2.8,TER,IWO);D(-20,-16.8,-18,-13.6,0,3.4,PVS,None,rich=(0,0));D(-29,-2.6,-27,-1.8,0,2.8,TER,IWT);D(-24.4,3.2,-22.4,4.2,0,2.8,MRB,IWO);D(-27,13,-25,13.4,0,2.8,TER,IWO);DR(-19,8.,-18,10.,0,2.8,'47663f',1,(5,4));DR(-33,8.6,-32,10.6,0,2.8,'7a3a2a',0,(4,5));DR(-33,21.,-32,23.,0,2.8,'6a4a30',2,(4,5),1);DR(-19,16.6,-18,18.6,0,2.8,'6a4a30',0,(5,4));D(-30,27.6,-28,28,0,2.8,TER,IWK);D(-23.2,27.6,-21.2,28,0,2.8,TER,IWK);D(-25.6,39,-25.2,41,0,2.8,TER,IWO);DR(-23.4,44,-21.2,45,0,3.,'2f6a70',1,(5,4))
    S(-25.2,28,-19,30.4,4.2,4.4,SLB,WDF,SLB);M.ramp(-25.2,30.4,-23.2,37.8,4.4,0.,'z',MRB,steps=1,side=IWZ);S(-25.2,30.46,-23.2,32.2,0,3.3,IWZ);S(-25.2,30.4,-23.2,30.46,0,4.2,IWZ)
    A(-32,-9.4,-19,3.2,*up,WDF,IWT,CLW);A(-32,3.6,-19,13,*up,WDF,IWO,CLW);A(-32,13.4,-19,27.6,*up,WDF,IWZ,CLW)
    D(-35,-7.6,-32,-5.4,4.4,2.7,WDF,None);D(-26.6,3.2,-24.6,3.6,4.4,2.7,WDF,IWT);D(-30,13,-28,13.4,4.4,2.7,WDF,IWO);D(-23,27.6,-21,28,4.4,2.7,WDF,IWZ)
    for z in (9.4,14.6,19.,23.4): WN(-33,z,-32,z+1.4)
    for z in (-6.,5.6,11.,15.4,18.,22.): WN(-19,z,-18,z+1.4) if z>0 else WN(-19,-4.4,-18,-3.)
    # ---- east houses
    A(18,-1.8,42,3.2,0,4.,MRB,IWB,CLZ,tag='p2',bare=1)
    A(19,-8,29.6,-2.6,*lo,TER,IWT,CLW);A(30,-8,41,-2.6,*lo,TER,IWZ,CLW);A(19,4.2,25.2,27,*lo,TER,IWT,CLW);A(25.6,4.2,41,14.2,*lo,TER,IWZ,CLW);A(26,15,38,27,0,None,PVM);A(19,28,29.6,44,*lo,TER,IWO,CLW);A(30,28,41,44,0,8.6,TER,IWZ,CLW,bare=1)
    DR(21,-10,23.2,-8,0,3.,'6a4a30',0,(5,5),1);DR(34.,-9,36.2,-8,0,3.,'2f6a70',1);D(29.6,-6.2,30,-4.2,0,2.8,TER,IWT);D(22,-2.6,24,-1.8,0,2.8,TER,IWT);D(36,-2.6,38,-1.8,0,2.8,TER,IWZ);DR(18,9.,19,11.,0,2.8,'3d6480',1);D(28.8,3.2,30.8,4.2,0,2.8,MRB,IWZ);D(25.2,7.6,25.6,9.6,0,2.8,TER,IWT);D(25.2,18,26,20,0,2.8,TER,None);D(31,14.2,33,15,0,2.8,TER,None);D(38,19.2,42,22.8,0,3.9,PVM,EWH,rich=(0,1),il='plaster');D(33,27,35,28,0,2.8,TER,None);DR(35,44,37.2,45,0,3.,'6a4a30',0,(5,4));D(29.6,38,30,40,0,2.8,TER,IWO);D(27,27,29,28,0,2.8,TER,None);DR(20.6,44,22.6,45,0,2.9,'5a3a28',2,(5,4));DR(41,8,42,9.8,0,2.8,'47663f',1,(5,4))
    S(30,28,41,30.4,4.2,4.4,SLB,WDF,SLB);M.ramp(30,30.4,32,37.8,4.4,0.,'z',MRB,steps=1,side=IWZ);S(30,30.46,32,32.2,0,3.3,IWZ);S(30,30.4,32,30.46,0,4.2,IWZ)
    for q in ((26,15,38,16.8),(26,25.2,38,27),(26,16.8,27.8,25.2),(36.2,16.8,38,25.2)): S(*q,4.2,4.4,SLB,PLK,PLK)
    A(19,-8,41,3.2,*up,WDF,IWZ,CLW);A(19,4.2,25.2,27,*up,WDF,IWT,CLW);A(25.6,4.2,41,14.2,*up,WDF,IWT,CLW);A(39,15,41,27,*up,WDF,IWT,CLW,bare=1);A(19,28,29.6,44,*up,WDF,IWO,CLW)
    D(34.6,27,36.6,28,4.4,2.7,WDF,None);D(25.2,20.4,26,22.4,4.4,2.7,WDF,None);D(28.,14.2,30.,15,4.4,2.7,WDF,None);D(38,17.4,39,19.4,4.4,2.7,WDF,None);D(33,3.2,35,4.2,4.4,2.7,WDF,IWZ);D(25.2,9.,25.6,11.,4.4,2.7,WDF,IWT);D(29.6,28.2,30,30.2,4.4,2.7,WDF,IWO)
    S(29,-11.4,39,-9,4.2,4.4,SLB,PLK,PLK);DR(31,-9,33,-8,4.4,2.7,'2f6a70',1,(4,5),0,.6,PLK);DR(35.2,-9,37.2,-8,4.4,2.7,'2f6a70',1,(4,5),1,.6,PLK)
    for z in (-5.6,6.2,12.,16.2,23.2): WN(18,z,19,z+1.4)
    for z in (-5.4,-.6,6.,11.2,16.4,20.2,24.): WN(41,z,42,z+1.4)
    for x in (21.4,26.) if 0 else (22.,): WN(x,-9,x+1.4,-8)
    # ---- bath
    A(-57,-27,-35,5,0,9.2,MRB,IWB,SLB,tag='B',bare=1);D(-48.6,5,-44,7,0,5.2,MRB,IWB,rich=(1,1));D(-44.4,-31,-41.6,-27,0,3.6,MRB,IWB,rich=(0,1));A(-50,-42,-35,-31,0,4.8,TER,IWB,CLW,tag='dress');DR(-40,-44,-37.4,-42,0,3.4,'2f6a70',0,(4,5),1,.8)
    S(-37.6,-27,-35,5,4.2,4.4,SLB,MRB,SLB);S(-57,-27,-37.6,-24.4,4.2,4.4,SLB,MRB,SLB);M.ramp(-57,-24.4,-55.,-17.,4.4,0.,'z',MRB,steps=1,side=IWB);S(-57,-24.34,-55,-22.6,0,3.3,IWB);S(-57,-24.4,-55,-24.34,0,4.2,IWB)
    S(-49.2,-14.2,-42.8,-7.8,0,.45,ZLW,MRB)
    for x,z,r in ((-46.,-11.,4.2),(-53.4,-4.4,2.1),(-46.2,-20.8,2.1) if 0 else (-50.8,-20.4,2.1),(-41.,-2.6,2.1),(-41.,-20.4,2.1)): A(x-r,z-r,x+r,z+r,9.2,58.,None,IWP,None,tag='shaft',bare=1,fill=0)
    # ---- palace hall
    A(-13,-39,13,-21,0,9.4,MRB,IWZ,CLC,tag='hall',bare=1);D(-1.8,-40,1.8,-39,0,3.9,MRB,IWZ,rich=(1,1));D(-7.2,-21,-3.6,-20,0,3.7,MRB,IWZ,rich=(0,1));D(3.6,-21,7.2,-20,0,3.7,MRB,IWZ,rich=(0,1));D(-20,-23.9,-13,-21.4,0,3.2,MRB,IWZ);D(13,-36.4,17,-34,0,3.2,MRB,IWZ)
    for q in ((-11.,-39,-7.2,-21),(-13,-39,-11.,-31.4),(7.2,-39,13,-21),(-7.2,-39,7.2,-36.2)): S(*q,4.2,4.4,SLB,WDF,SLB)
    M.ramp(-13,-31.4,-11.,-24.,4.4,0.,'z',MRB,steps=1,side=IWZ);S(-13,-31.34,-11,-29.6,0,3.3,IWZ);S(-13,-31.4,-11,-31.34,0,4.2,IWZ);DR(-10.6,-21,-8.6,-20,4.4,2.7,'6a4a30',0,(5,4),0,.6,PVM);DR(8.6,-21,10.6,-20,4.4,2.7,'6a4a30',0,(5,4),1,.6,PVM)
    for x in (-4.4,-.8,3.) if 0 else (-3.7,-.7,2.3): WN(x,-21,x+1.4,-20,5.4,2.)
    # ---- guard hall, hall of columns
    A(17,-39,29,-27,0,4.4,TER,IWZ,CLW);DR(21.6,-40,23.8,-39,0,3.,'5a3a28',2);D(20.4,-27,22.6,-25,0,3.,TER,IWZ);A(17,-25,29,-10,0,4.9,MRB,IWZ,CLC,tag='cols',bare=1);D(14,-19.6,17,-16.4,0,3.3,MRB,IWZ);D(29,-23.6,30,-20.,0,3.9,MRB,IWZ,rich=(0,1));D(29,-15.8,30,-12.2,0,3.9,MRB,IWZ,rich=(0,1))
    # ---- place A: raised floor by the lake
    S(35,-27,48,-15.4,0,.9,ZLW,MRB);M.ramp(32.6,-23.4,35,-19.,0.,.9,'x',MRB,steps=1,side=ZLW);M.ramp(39.4,-15.4,43.8,-13.,.9,0.,'z',MRB,steps=1,side=ZLW);M.ramp(39.4,-29.4,43.8,-27,0.,.9,'z',MRB,steps=1,side=ZLW);D(34.,-40,38.4,-36,0,4.3,PVM,RIA,rich=(1,1));D(46.4,-9,50.,-6,0,3.9,PVS,RIA,rich=(1,1));D(43.,10,46.6,14,0,3.9,PVS,EWH,rich=(1,1))
    # ---- gates of the yards
    D(-20,-53.4,-16,-49.6,0,3.9,PVM,RIA,rich=(1,1));D(16,-53.4,18,-49.6,0,3.9,PVM,RIA,rich=(1,1));D(-55.2,36,-51.6,41,0,3.9,PVS,WWH,rich=(1,1))
    A(-24,-29.4,-20,-28.4,0,None,PVS) if 0 else None;S(-24,-30.2,-20,-29.2,0,5.4,WWH);D(-23.4,-30.2,-20.6,-29.2,0,3.5,PVS,WWH)
    # ---- water
    for q in WAT: A(*q,*CAN,ZLF,ZLW,None,tag='can',bare=1)
    S(-4.4,-2.4,4.4,6.4,-.95,.3,ZLW,MRB)
    for q in ((-1.7,-4.,1.7,-2.4),(-1.7,6.4,1.7,8.),(-6.,.3,-4.4,3.7),(4.4,.3,6.,3.7)): S(*q,-.2,.15,MRB)
    for q in ((-10.4,.8,-7.8,3.2),(7.8,.8,10.4,3.2),(-1.2,-9.8,1.2,-7.2),(-1.2,11.2,1.2,13.8),(-24.9,.8,-21.9,3.2),(28.3,.8,31.3,3.2),(44.,.8,52.,3.2),(-49.8,.8,-42.8,3.2),(-18.,.8,-14.,3.2),(14.,.8,18.,3.2),(-37.6,.8,-35.,3.2)): S(*q,-.2,0,MRB)
    for q in ((-56.4,-13,-52.6,-11.2,0.,-.95,'z'),(-48,14,-42,15.8,0.,-.95,'z'),(-48,26.2,-42,28,-.95,0.,'z'),(-42.4,-23.4,-38.4,-21.8,0.,-.95,'z'),(-1.2,-13.6,1.2,-11.8,0.,-.95,'z'),(-1.2,15.8,1.2,17.6,-.95,0.,'z')): M.ramp(*q,ZLF,steps=1)
    M.play=[q for q in M.ops if q['a'] and q['y1']>=SKY and not (q['f']<0)];M.near=near_of(M);M.far=lambda p:p.kind=='w' and M.near(p)<-3
    return M
START=(3.,52.)
def head(M,N): return dict(st=dict(A=[41.5,.9,-21.,8.5],B=[-46.,.45,-10.,9.]),sp=dict(T=[[-6.,50.],[-2.,51.4],[2.,50.4],[6.,51.6],[10.,50.2],[14.,51.8],[-9.,53.6],[0.,55.],[5.,55.6],[11.,55.]],CT=[[-8.,-46.],[-4.,-47.6],[0.,-46.4],[4.,-47.6],[8.,-46.],[-10.,-51.],[-5.,-52.6],[1.,-51.6],[6.,-52.4],[11.,-51.]]),bz=dict(T=[-16,45,24,60],CT=[-16,-58,16,-40]),sun=LOOK['dir'])
LOOK=dict(sun=np.array([1.,.84,.60])*2.7,zen=np.array([.24,.46,.82])*.95,hor=np.array([.88,.82,.72])*.92,gnd=np.array([.66,.52,.36])*.70,amb=np.array([.11,.10,.085]),dir=(-.52,.60,.44),lt=(1.,.97,.92))
from map3p import pre,props,SOFT,SEA
if __name__=='__main__':
    import time,sys;t=time.time();M=layout();M.build();print('build',round(time.time()-t,2),len(M.panels),M.sol.shape);pre(M);M.dress(3);print('dress',round(time.time()-t,2),'inst',len(M.inst),'charts',len(M.charts));props(M);print('props',round(time.time()-t,2));M.g.fin();k={}
    for q in M.inst: n=q['k'][:2] if q['k'][0] in('big','uniq') else q['k'][0];k[n]=k.get(n,0)+len(M.lib[q['k']].F)
    print('arch',len(M.g.F),'props',sum(k.values()),sorted(k.items(),key=lambda x:-x[1])[:40]);import arch;arch.libsave()
