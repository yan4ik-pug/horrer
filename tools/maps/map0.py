"""«Пустеля»: a desert town"""
from place import *
TILE["pave"]=2.9
S1=spec('plaster','ecd2a2',b='brick',dmg=.45,st='house',plinth=('rubble',.7,STO2),top='adobe',acc=['3f8f92','4a7fae','9a7350'],pdoor=.26,shop=0,bal=.16)
S2=spec('plaster','e2bd8c',b='brick',dmg=.5,st='house',plinth=('ashlar',.62,STO),top='cornice',band=1,lint='stone',acc=['6d8f62','3f8f92','a8543c'],shop=.25,bal=.2)
S3=spec('plaster','f1e4c8',b='brick',dmg=.35,st='house',plinth=('plaster',.8,hx('b98f62')),top='cornice',band=1,acc=['4a7fae','3f8f92'],bal=.24,ori=.08)
S4=spec('plaster','d9a57a',b='brick',dmg=.5,st='house',plinth=('rubble',.55,STO2),top='adobe',acc=['3f8f92','e0d4b4'],bal=.14)
S5=spec('ashlar','f2e2c4',st='stone',plinth=('ashlar',.5,STO2),top='cren',lint='stone',kinds=['grille','plain'],acc=['9a7350','6d8f62'],parch=.8,bal=.05,pwin=.7,pdoor=.2)
S6=spec('plaster','e9c795',b='ashlar',dmg=.55,st='house',plinth=('ashlar',.9,STO),top='cren',lint='stone',kinds=['grille','shut'],acc=['9a7350','3f8f92'],parch=.7,bal=.08)
S7=spec('brick','e8d2b4',st='house',plinth=('rubble',.6,STO2),top='cornice',band=1,lint='stone',kinds=['shut','grille','closed'],acc=['6d8f62','9a7350'],shop=.15)
HOT=spec('plaster','e6b99a',b='brick',dmg=.3,st='house',plinth=('ashlar',.9,STO),top='cornice',band=1,lint='stone',kinds=['shut'],acc=['3f7f9a'],bal=.2,pdoor=0,shop=0,pwin0=.5,pwin=.95)
PAL=spec('ashlar','f6ead2',st='stone',plinth=('ashlar',.9,STO2),top='cren',lint='stone',kinds=['grille'],acc=['3f8f92'],parch=1.,pwin=.75,pdoor=.25,win=(1.1,1.7),fh=3.9)
FAR=[spec('plaster',c,st='far',top='plain',plinth=None) for c in ('ecd2a2','e2bd8c','f1e4c8','d9a57a','e9c795','f4ead6')]
G1=spec('pave','f0e2c8',b='sand');G2=spec('dirt','e8d4ae',b='sand');G3=spec('sand','ffffff');G4=spec('ashlar','f2e6d0',b='sand');G5=spec('pave','dcc8a8',b='sand');RF=spec('dirt','e9d2a6');ST=spec('ashlar','eadcc0',b='sand')
I1=spec('plaster','efe0c4',b='brick',dmg=.25);I2=spec('plaster','e6cfa6',b='brick',dmg=.35);I3=spec('brick','cdb79c');I4=spec('rubble','dcccb0');I5=spec('plaster','ead6b0',b='brick',dmg=.4)
FT=spec('tiles','e9e4da');FW=spec('wood','d6c8b6');CW_=spec('wood','c0ae98',beam='x');CP=spec('plaster','e8d8ba');CPb=spec('plaster','e8d8ba',beam='x');CZ=spec('wood','b8a690',beam='y')
CLO='old'
# passages with doors: v 0 boards with straps, 1 panels, 2 battens; st 0 closed, 1/-1 open at the start
_d=lambda c,v=0,st=0,k='W':dict(c=c,v=v,st=st,k=k)
DOORS={1:_d('3f7478',0),2:_d('7a5634',2,1),3:_d('3f7478',1,1),4:_d('7a5634',2),9:_d('6a4a30',1),10:_d('6a4a30',0),11:_d('7a5634',1,1),12:_d('6a4a30',0,1),13:_d('4a6f56',0),19:_d('4a6a86',0),20:_d('4a6a86',1,1),24:_d('7a5634',0)}
def near_of(M):
    B=np.array([q['b'] for q in M.play])
    def near(p):
        a=p.O+p.R*p.us[0]+(p.Up*p.vs[0] if p.kind!='w' else 0);b=p.O+p.R*p.us[-1]+(p.Up*p.vs[-1] if p.kind!='w' else 0);x0,x1=sorted((a[0],b[0]));z0,z1=sorted((a[2],b[2]));d=np.hypot(np.maximum(np.maximum(B[:,0]-x1,x0-B[:,2]),0),np.maximum(np.maximum(B[:,1]-z1,z0-B[:,3]),0)).min();return 1-d/9.
    return near
def layout():
    M=Map(5,base=-4.);r=np.random.default_rng(12);Z=M.zone;A=M.air;D=M.door
    # ---- background town: blocks of houses, lower to the east where the valley is
    M.zone(-112,-108,112,108,-4,spec('dirt','e0c79a'),RF)
    xs=np.cumsum(np.concatenate([[-104],r.uniform(8,15,40)]));xs=xs[xs<106];zs=np.cumsum(np.concatenate([[-100],r.uniform(8,14,40)]));zs=zs[zs<102]
    for i in range(len(xs)-1):
        for j in range(len(zs)-1):
            x0,x1,z0,z1=xs[i],xs[i+1],zs[j],zs[j+1];a,b=(x0+x1)/2,(z0+z1)/2
            if -64<a<62 and -60<b<64: continue
            if r.random()<.10: continue
            val=a>60 and -40<b<48;e=r.uniform(.5,1.6);H=r.uniform(-1.6,2.4) if val else r.uniform(5.,11.5) if max(abs(a)-62,abs(b)-62)<16 else r.uniform(6,14)
            Z(round(x0+e,1),round(z0+e,1),round(x1-.4,1),round(z1-.4,1),round(H,1),FAR[r.integers(6)],RF)
    # ---- the town of the game
    for q in [(-66,-60,62,64,7.,S1),
      (-14,22,-4,47,7.4,S2),(-34,22,-14,47,9.2,S1),(-34,5.5,-11,22,6.6,S3),(4.5,22,25,44,8.4,HOT),(25,33,44,46,7.2,S4),(11,1,25,22,8.2,S6),(25,1,42,33,10.4,S3),(42,30,54,38,7.8,S5),
      (22,-22,44,1,7.8,S2),(-4,-34,18,-8,7.,S4),(18,-34,26,-26,8.6,S1),(-30,-34,-10,-6,7.2,S7),(-30,-6,-11,5.5,5.6,S6),(-34,-42,-14,-34,8.6,S3),
      (-20,-62,20,-52,9.8,PAL),(-44,-62,-20,-48,6.8,S4),(20,-62,62,-48,9.,PAL),(12,-43,26,-34,7.4,S6),(56,-50,66,-14,6.6,S6),(54,-14,66,-2,9.6,S5),(59,-2,66,31,-3.2,S1),(54,31,66,60,7.6,S2),
      (-20,58,24,72,4.6,S5),(-40,53,-14,66,6.,S3),(16,52.5,40,66,6.6,S1),(38,54,66,66,7.4,S7),(-66,-36,-58,10,6.8,S6),(-66,3,-36,26,7.6,S2),(-66,24,-34,42,7.4,S1),(-66,40,-52,60,6.2,S4),(-60,56,-34,66,7.,S2),(-66,-52,-36,-34,8.4,S5),(-58,-8,-36,3,6.8,S4),(14,44,18,60,6.4,S3),(-18,44,-14,60,6.8,S7)]: Z(*q[:5],q[5],RF)
    # ---- upper floors and little houses on the roofs
    for q in [(-31,27,-21,41,12.4,S3),(-12.5,29,-5.5,39,10.4,S4),(-28,9,-16,19,9.8,S4),(9,27,21,39,11.8,HOT),(28,14.6,39,21,13.6,S1),(29,25,38,37,13.,S2),(13,12.4,23,20,11.4,S6),(28,-13,40,-4,10.9,S4),(1,-30,15,-14,10.4,S3),(-27,-26,-16,-12,10.2,S7),(-29,-40,-19,-34,11.6,S1),(-64,27,-55,38,10.8,S2),(-65,44,-57,56,9.4,S3),(-64,-30,-60,-6,9.6,S4),(-33,-8,-31.2,3,9.,S2),(-53,-7,-52,2,9.,S1),(58,-46,65,-20,9.6,S3),(-10,60,6,70,8.6,S2),(26,56,38,64,9.8,S1),(-36,58,-22,65,9.2,S4),(-34,-61,-23,-51,10.4,S6),(56,34,65,50,10.6,S4),(-64,-50,-40,-38,11.8,S6),(-14,-60,12,-54,13.,PAL)]: Z(*q[:5],q[5],RF)
    # ---- T start and market
    A(-14,44,16,58,0,None,G5);A(16,46,38,52.5,0,None,G2);A(38,38,56,54,0,None,G1)
    A(-4,22,4.5,42.5,0,None,G1);D(-2.4,42.5,2.9,44,0,4.6,G1,None,arch=1.7,pt=.3)
    # ---- middle yard with the fountain
    A(-11,-8,11,22,0,None,G1)
    # ---- hotel: hall, kitchen, stairs, upper rooms, balcony
    A(5.7,30,15,39,0,3.,FT,I1,CPb);A(5.7,23.2,15,29,0,3.,FT,I2,CP);D(4.5,33,5.7,34.6,0,2.4,FT,None,fr=1);D(8.4,29,9.8,30,0,2.3,FT,I1,fr=0);D(12.4,22,13.8,23.2,0,2.3,FT,None,ax='z') if 0 else D(7.4,22,8.9,23.2,0,2.35,FT,None,fr=(1,0))
    A(15,30,24.5,33,0,6.4,FT,I1,CP);M.ramp(15.6,30,22,33,0,3.4,'x',spec('wood','cdbda6'),steps=1);A(22,30,24.5,33,3.4,6.4,FW,I1,CP,fill=1);A(16.2,26,24.5,30,3.4,6.4,FW,I1,CP);D(15,27.2,16.2,28.8,3.4,2.3,FW,I1,fr=0);A(5.7,23.2,15,39,3.4,6.4,FW,I2,CW_)
    for z in (25,30.4,35.6): D(4.5,z,5.7,z+1.3,4.3,1.45,FW,None,fr=0,win=1)
    D(6.6,22,7.9,23.2,4.3,1.45,FW,None,fr=0,win=1);D(9.4,22,10.8,23.2,3.4,2.25,FW,None,fr=(1,0));M.solid(5.8,20.5,11,22,3.18,3.4,spec('ashlar',STO),spec('ashlar',STO),spec('ashlar',STO*.9))
    # ---- store between the middle and the long street, carpet shop
    D(11,9.6,12.6,11.4,0,2.7,FT,None,arch=.7);A(12.6,4.4,27,15,0,4.4,G5,I4,CZ);D(27,8.2,28.6,10.6,0,3.,G5,I4,fr=0);A(28.6,5,38.4,13.6,0,3.6,G5,I5,CZ);D(38.4,10,42,12.2,0,2.8,G2,None,arch=.7);M.solid(18.6,9.3,19.3,10.,0,4.4,S5);A(20.,7.6,23.6,11.4,4.4,None,None,S6,fill=0);A(32,7.8,34.6,10.4,3.6,None,None,S1,fill=0)
    D(-5.4,31.4,-4,32.9,0,2.4,FT,None);A(-12.6,27.4,-5.4,36.,0,3.2,FT,I2,CPb);D(-5.4,28.6,-4,30.,.95,1.4,FT,None,fr=0,win=1)
    # ---- long street, terrace over the valley
    D(44,33,49,38,0,4.4,G1,I4,arch=1.7,pt=.3);A(42,-12,54,33,0,None,G2);A(54,1.6,59,27,1.5,None,G4);A(54,27,59,31.4,0,None,G4);A(54,-2,59,1.6,0,None,G4);A(54,31.4,59,33,0,None,G2) if 0 else None
    M.ramp(54,27,59,31.4,1.5,0.,'z',ST,steps=1);M.ramp(54,-2,59,1.6,0.,1.5,'z',ST,steps=1);M.solid(58.6,-2,59,31.4,-3.,2.45,S5,S5);M.solid(54,1.6,54.35,27,0,1.95,S5,S5)
    # ---- place A on the terrace, gallery behind columns
    A(44,-16,54,-12,0,None,G4);M.ramp(44,-16,54,-12,1.5,0,'z',ST,steps=1);A(26,-42,56,-16,1.5,None,G4);A(26,-48,56,-42,1.5,5.4,G4,PAL,CPb)
    for x in (30.4,35.4,40.4,45.4,50.4): M.solid(x,-42.9,x+.9,-42,1.5,5.4,PAL)
    # ---- short way
    A(11,-6.5,16.5,-1,0,None,G1);M.ramp(11,-6.5,16.5,-1,0,1.5,'x',ST,steps=1);A(16.5,-8,23,1,1.5,None,G1);A(18,-26,23.6,-8,1.5,None,G1);D(23.6,-25.4,26,-21.6,1.5,3.2,G4,None,arch=1.2)
    # ---- defenders
    A(-14,-52,14,-34,0,None,G5);D(-9.4,-9.6,-4.6,-8,0,4.2,G1,None,arch=1.6,pt=.3);A(-10,-34,-4,-9.6,0,None,G1)
    A(14,-48,21,-43,0,None,G1);M.ramp(14,-48,21,-43,0,1.5,'x',G1);A(21,-48,26,-43,1.5,None,G1);A(-30,-48,-14,-42,0,None,G2);A(-36,-48,-30,-34,0,None,G2)
    # ---- place B, caravan yard
    A(-58,-34,-30,-8,0,None,G1);M.solid(-58,-34,-49,-27.5,0,1.,S5,G4);M.ramp(-49,-33.4,-47.5,-28.4,1.,0.,'x',ST,steps=1,side=S5);A(-58,-8,-51.6,-4,0,3.4,G1,I5,CPb) if 0 else None
    for x in (-57,-52.4): pass
    A(-36,-8,-30,6,0,None,G1);D(-30,.6,-11,5.4,0,3.9,G1,I4,arch=1.5,pt=.2,fr=1)
    # house between B and the middle
    A(-28.8,-28,-18,-14,0,3.1,FT,I2,CW_);D(-30,-22.2,-28.8,-20.6,0,2.4,FT,None);D(-18,-20,-10,-18.2,0,2.4,FT,I1);D(-30,-17.6,-28.8,-16,.95,1.4,FT,None,fr=0,win=1)
    # ---- tunnels of the west
    A(-34,47,-14,53,0,None,G2);A(-52,40,-34,56,0,None,G2);D(-50.2,24,-45,40,0,3.9,G2,I3,arch=1.7,pt=.1);A(-56,8,-38,24,0,4.6,G5,I5,CZ);D(-50.4,-8,-45.6,8,0,3.9,G2,I3,arch=1.7,pt=.1)
    for x in (-51.4,-43.6):
        for z in (12.6,18.6): M.solid(x,z,x+.8,z+.8,0,4.6,S5)
    D(-38,13.2,-36.6,15,0,2.5,G5,None);A(-36.6,12,-31,16.6,0,None,G1);A(-35,6,-31,12,0,None,G1)
    M.play=[q for q in M.ops if q['a'] and q['y1']>=SKY];M.near=near_of(M);M.far=lambda p:p.kind=='w' and M.near(p)<-3
    return M
def props(M):
    P=M.prop
    # ---- far things
    M.world(('uniq','hills'),lambda:hills());
    for x,z,h,q,y,c in ((-74,-70,30,1.9,0,'3f8f92'),(76,-66,27,1.7,0,'c9a24a'),(70,72,26,1.6,0,'3f8f92'),(-80,46,31,1.9,0,'6d8f62'),(4,-92,34,2.1,0,'3f8f92')): M.put(('minaret',h,q,c),lambda:minaret(h,q,0,'ecd9b4',c),mv(x,y,z))
    for x,z,y,R,h,c in ((-1,-57,13.,4.6,3.2,'3f8f92'),(42,-56,9.,3.8,2.6,'c9a24a'),(-52,-44,11.8,3.6,2.4,'3f8f92'),(-90,-20,9,6,5,'d9c7a0'),(88,20,-2,6.5,7,'3f8f92'),(30,-88,10,7,5,'6d8f62')): M.put(('dome',R,h,c),lambda:domeh(R,h,0,'e6cfa4',c),mv(x,y,z))
    for x,z,y in ((33,30,13.),(-24,35,12.4),(-60,-46,8.4),(20,9,11.4),(-58,30,10.8),(61,-30,9.6),(-22,-37,11.6)): M.put(('badgir',),lambda:badgir(2.4,4.6),mv(x,y,z))
    for x,z,s in ((-70,-30,0),(-72,10,1),(72,-34,2),(70,8,0),(76,24,1),(-20,76,2),(30,74,0),(-72,60,1),(8,-68,2),(-40,-66,0),(66,46,1),(84,-8,2)): P('palm',x,z,seed=s,s=1.5,y=(-4 if x>60 and -40<z<48 else 0.) ,cols=[])
    # roofs near the streets
    for k,x,z,a,sd in (('tank',-7,42,0,0),('tank',26.5,2.2,40,0),('tank',-13,20.5,0,0),('tank',30,-7,0,0),('tank',-29,-9,30,0),('tank',58.6,41,0,0),('tank',-17,45,0,0),('tank',-37,2,0,0),('dish',5.5,40,30,0),('dish',-5,24,200,0),('dish',12,20,140,0),('dish',26,-3,60,0),('dish',-27.6,-31,210,0),('dish',-12.5,-12,0,0),('dish',34,45,10,0),('dish',56,33,280,0),('antenna',-10,41,0,0),('antenna',22,24,0,1),('antenna',24,-14,0,0),('antenna',-29.5,3,0,1),('antenna',-35,25,0,0),('antenna',41,-3,0,1),('antenna',-16,-24,0,0)): P(k,x,z,a,seed=sd,cols=[],s=1.15)
    # ---- T start: closed gate, truck, boxes
    def g_(s,p,u,v): s.wput(p,u,0.,('gateT',),lambda:gate(4.4,4.3,1.6,0,'7a5434',tuple(np.round(p.s.t,3))),4.4,4.3,.45);p.det.append((u-2.7,u+2.7,0,4.9))
    P('pickup',-10.4,52.6,14,col='c9c2b2');P('crate',13.8,56.4,4,seed=0);P('crate',12.4,56.5,-6,seed=1);P('crateS',13.2,56.4,12,y=1.25,seed=1);P('barrel',11.2,57.2,0);P('barrel',10.6,56.8,30,col='4a6a72');P('crateL',-12.6,46.,3,seed=2);P('sack',-11.3,45.4,0);P('sack',-10.8,45.9,70,seed=1);P('pallet',-12.4,48.2,10);P('tires',7.2,57.1);P('jerry',-8.4,55.2,30);P('jerry',-8.1,55.5,60);P('palm',14.6,45.6,0,seed=1);P('planter',8.6,45.2,0);P('bench',10.8,45.0,0);P('cart',-3.6,55.6,200,seed=0);P('potL',-1.2,44.9,0);P('potL',3.8,44.9,0,seed=1)
    # ---- market
    P('stall',-2.75,38.9,90,seed=0);P('stall',-2.75,29.4,90,seed=2);P('stall',3.2,38.8,-90,seed=3);P('stall',3.2,26.6,-90,seed=1);P('basket',-1.2,36.9,0);P('basket',-1.0,40.8,0,seed=1);P('basket',1.6,37.3,0,seed=2);P('fruit',-1.7,31.3,20,seed=1);P('crateS',-3.3,35.2,8);P('amph',-3.4,33.9,0,seed=1);P('amph',-3.5,33.1,0,seed=2);P('amph',3.9,31.5,0,seed=0);P('sackO',-3.4,24.9,0,col='d8a92a');P('sackO',-3.2,24.3,0,col='8a2418',seed=1);P('crateL',3.5,23.8,2);P('barrel',-3.4,23.3,0,col='4a6a72');P('potL',4.0,36.0,0,seed=2)
    for i,(z0,z1,y,c,c2) in enumerate(((41.6,37.,5.3,'b5532f','e8d8b4'),(36.2,31.6,5.7,'d8b878',None),(30.6,26.2,5.2,'2f6f7a','e8d8b4'))): M.world(('uniq','sail',i),lambda z0=z0,z1=z1,y=y,c=c,c2=c2:sail([(-4.,y,z0),(4.5,y+.3,z0-.3),(4.5,y-.1,z1),(-4.,y+.35,z1+.2)],c,.6,c2,i))
    M.world(('uniq','fl',0),lambda:flags((-4,6.1,24),(4.5,6.3,24.6),.6,1));M.world(('uniq','fl',1),lambda:flags((-11,5.4,16),(11,6.2,12),1.1,2));M.world(('uniq','fl',2),lambda:flags((-11,5.2,0),(4.6,6.2,22),1.4,3));M.world(('uniq','cb',0),lambda:cable((-11,6.0,3),(11,6.6,6),.9))
    # ---- middle yard
    P('fountain',0,8);P('palm',-8.2,15.4,0,seed=0);P('palm',7.6,17.6,90,seed=2);P('planter',-8.2,14.4,0);P('planter',7.6,18.6,0,seed=1);P('crate2',7.9,4.4,8,seed=1);P('crate',6.4,3.7,-10,seed=2);P('crateS',7.8,4.4,30,y=1.6);P('barrel',9.,2.6,0);P('cart',-7.6,-3.4,-25,seed=1);P('stall',-9.3,9.6,90,seed=3);P('bench',4.2,12.8,-40);P('bench',-4.2,3.6,-40,seed=1);P('crate',-9.9,20.7,0,seed=1);P('barrel',-8.7,21.1,0,col='4a6a72');P('amph',10.3,-7.2,0,seed=2);P('amph',9.6,-7.4,0,seed=0);P('sack',4.,-7.2,0);P('sack',4.7,-7.3,50,seed=1);P('crateL',2.6,-7.1,3);P('potL',-3.4,-7.3,0,seed=2);P('bags',-3.6,18.2,0)
    # ---- hotel
    P('counter',12.9,36.2,-90);P('shelf',14.55,37.2,-90);P('shelf',14.55,35.4,-90,seed=1);P('table',8.0,36.9,20);P('chair',8.0,35.9,180);P('chair',7.1,37.2,80,seed=1);P('carpfl',9.4,32.2,90,seed=0);P('potL',6.4,38.2,0,seed=1);P('table',12.7,25.2,0,seed=1);P('shelf',9.9,23.6,0);P('crateS',14.3,28.3,10);P('sack',13.9,24.1);P('sack',14.4,24.7,60,seed=1);P('barrel',6.4,28.2,0,col='4a6a72')
    for x,z in ((9.6,34.),(10.4,26.)): M.lamp(x,3.,z,kind='hang',p=2.6)
    P('bed',12.8,25.0,0,y=3.4);P('bed',7.2,37.4,0,y=3.4,seed=1);P('shelf',14.5,33.4,-90,y=3.4);P('carpfl',10.,31.,0,y=3.4,seed=1);P('table',12.6,37.6,0,y=3.4);P('chair',12.4,36.7,180,y=3.4);P('crate',6.7,27.6,3,y=3.4);P('potL',14.2,29.6,0,y=3.4);P('carpfl',20.4,28.,90,y=3.4,seed=0);P('amph',23.8,26.8,0,y=3.4,seed=1);P('crateS',23.6,29.2,0,y=3.4);M.lamp(10.,6.4,29.,kind='hang',p=2.2);M.lamp(20.,6.4,28.,kind='hang',p=2.2);P('crateL',23.4,32.,90,y=0)if 0 else None
    for q in (('crate2',14.,13.9,0,0),('crate2',15.7,13.8,4,1),('crate',14.4,12.3,-6,2),('barrel',13.3,5.2,0,0),('wbarrel',14.1,5.1,0,1),('wbarrel',14.8,5.3,0,0),('shelf',20.2,14.7,180,0),('shelf',22.,14.7,180,1),('crateL',25.9,5.6,90,0),('crate',21.6,5.4,3,1),('sack',23.2,5.),('sack',23.8,5.2,60,1),('pallet',18.,6.2,10),('hay',26.2,13.,90),('hay',26.2,12.,94),('hay',26.2,12.5,88),('amph',12.95+.4,8.6,0,1),('table',30.2,6.,0,1),('crate2',37.2,6.4,0,2),('crate',35.6,5.9,6,0),('army',30.6,12.9,0,0),('army',30.6,12.9,6,1),('barrel',37.7,13.,0,0),('gas',29.2,12.9),('tires',33.4,12.9,0,1)): P(q[0],q[1],q[2],q[3] if len(q)>3 else 0,seed=q[4] if len(q)>4 else 0,**(dict(y=.45) if q[:3]==('hay',26.2,12.5) else dict(y=.64) if q[0]=='army' and q[4]==1 else {}))
    P('crate2',19.,10.6,2,seed=1) if 0 else None;M.lamp(16.,4.4,8.,kind='hang',p=2.6);M.lamp(36.6,3.6,11.,kind='hang',p=2.4)
    P('table',-11.4,29.,90,seed=0);P('shelf',-9.6,35.8,180);P('shelf',-11.6,35.8,180,seed=1);P('carpfl',-8.6,32.2,0,seed=1);P('sack',-6.2,35.);P('basket',-6.6,27.9,seed=1);P('amph',-12.1,33.4,seed=0);P('crateS',-12.1,31.6,5);M.lamp(-8.8,3.2,31.4,kind='hang',p=2.6)
    # ---- east street, yard, long
    P('cart',24.5,51.3,8,seed=0);P('crate',30.2,47.2,4,seed=1);P('crateS',29.,47.,20);P('barrel',34.6,51.8,0);P('barrel',35.3,51.4,0,col='b89a3a');P('hay',20.4,47.1,0);P('hay',20.5,47.1,6,y=.45);P('hay',21.6,47.2,90);P('potL',37.,46.9,0)
    P('sedan',52.6,49.8,60,col='4a6a72',seed=1);P('crate2',40.2,51.6,5,seed=0);P('crate',41.9,52.6,-8,seed=2);P('gen',54.6,41.,90);P('gas',55.3,42.4);P('gas',55.4,42.9,30,col='4a6a8a');P('tires',39.2,39.4,seed=1);P('tires',40.,39.1);P('crate',50.4,39.,0,seed=1);P('palm',54.6,38.9,0,seed=0);P('well',47.2,46.6,20);P('rubble',46.4,53.2,30);P('planks',42.6,38.8,0);P('army',55.2,46.3,90)
    P('sedan',44.0,16.4,4,col='8a3a2a',seed=2);P('scaf',42.8,5.2,90);P('crateL',43.05,6.4,90);P('pallet',42.8,3.7,0);P('bricks',42.8,3.8,0,y=.115);P('crate',53.1,24.6,0,seed=0);P('crate',53.1,23.3,4,seed=1);P('crateS',53.2,24.,10,y=1.25);P('barrel',43.,27.6,0,col='4a6a72');P('barrel',43.,26.9,0);P('barrel',43.6,27.2,0,col='b89a3a');P('bags',49.6,4.4,0);P('bags',49.6,4.4,0,y=0) if 0 else None;P('crate2',53.,-3.2,6,seed=2);P('crate',46.2,-4.6,-6,seed=0);P('sack',43.,12.);P('rubble',43.2,-9.,90,seed=1);P('planks',42.8,21.,90,seed=1);P('amph',53.5,10.8,seed=2);P('amph',53.4,11.5,seed=1);P('bench',57.9,20.,90);P('potL',58.,24.6,0,seed=2);P('potL',58.,4.2,0,seed=1);P('barrel',57.9,13.8);P('crateS',57.8,12.8,8)
    for i,(z,y) in enumerate(((22.,6.2),(8.,6.6))): M.world(('uniq','cb',4+i),lambda z=z,y=y:cable((42,y,z),(59.5,y-1.6,z+3),1.))
    M.world(('uniq','fl',5),lambda:flags((42,6.2,-3),(54,6.4,-8),.8,5));M.put(('laundry',0),lambda:laundry(3.4,0),mv(43.9,5.4,12.4,ry=R_(90)));P('mast',53.4,29.6)
    # ---- place A
    P('crate2',42.,-29.,8,seed=0);P('crate2',40.2,-29.4,-4,seed=1);P('crate',41.6,-29.,20,y=3.1,seed=2);P('crate',43.6,-31.4,2,seed=0);P('army',36.8,-36.6,20);P('army',36.8,-36.6,14,y=2.14,seed=1);P('barrel',50.8,-24.6,0);P('barrel',51.5,-24.9,0,col='4a6a72');P('barrel',51.,-25.4,0,col='b89a3a');P('crate2',54.6,-39.2,0,seed=2);P('crate',54.8,-37.6,6,seed=1);P('bags',32.4,-26.2,90);P('bags',47.6,-40.4,0,seed=0);P('palm',52.8,-19.,0,seed=2);P('planter',52.8,-18.,0);P('crateL',28.,-17.4,0,seed=1);P('crateS',29.3,-17.2,10);P('cart',29.6,-39.6,110,seed=1);P('stall',38.6,-17.7,180,seed=1);P('amph',55.2,-28.6,seed=0);P('amph',55.2,-29.4,seed=2);P('pallet',46.6,-33.4,30);P('sack',44.6,-33.2);P('potL',26.8,-41.,0);P('barrier',50.6,-33.4,80);P('mast',27.3,-36.4)
    P('sedan',34.6,-31.6,-62,col='8a8a84',seed=1);P('crate2',47.8,-22.4,2,seed=2);P('crate',49.3,-22.8,-7,seed=1);P('crateL',47.8,-20.5,0,seed=2);P('crate2',30.8,-21.4,0,seed=0);P('crateS',30.8,-21.4,20,y=3.1);P('barrel',39.2,-22.,0,col='4a6a72');P('planks',36.2,-41.2,0);P('barrier',44.6,-26.2,8);P('crate',28.2,-30.2,4,seed=2);P('barrel',27.6,-31.6,0);P('wbarrel',55.2,-33.6);P('wbarrel',55.2,-34.4,seed=1)
    for x in (33.,43.,53.): M.lamp(x,4.6,-48.,'s','lantern',p=1.8)
    P('army',29.,-46.6,90);P('crate',39.2,-47.1,5,seed=2);P('shelf',49.5,-47.7,0);P('carpfl',44.4,-45.6,90,seed=1);P('bench',34.6,-47.5,0)
    M.world(('uniq','sail',5),lambda:sail([(26,5.4,-34),(33.6,5.6,-34.4),(33.6,5.3,-29.6),(26,5.7,-29.4)],'c08a2e',.5,'efe3c6',5)) if 0 else None
    # ---- short way
    P('crate',17.6,-.2,0,seed=1);P('barrel',22.2,.2,0,col='4a6a72');P('barrel',21.6,.3,0);P('crate2',19.,-13.4,3,seed=1);P('crateS',19.,-13.2,16,y=3.1);P('sackO',23.,-9.4,0,col='6a7a34');P('sack',22.9,-10.2,0);P('potL',18.6,-25.4,0);P('amph',22.9,-18.8,seed=2);P('amph',23.,-19.5,seed=0);P('crateL',22.2,-2.0,90)
    M.world(('uniq','sail',6),lambda:sail([(18,5.3,-16.5),(23.6,5.6,-16.7),(23.6,5.3,-12.),(18,5.7,-11.8)],'b5532f',.45,'e8d8b4',6))
    # ---- defenders
    P('pickup',10.5,-48.5,86,col='6a7050',seed=1);P('army',-12.4,-50.2,0);P('army',-12.4,-50.2,6,y=.64,seed=1);P('army',-10.7,-50.4,4,col='6a6446');P('gen',-13.3,-39.6,90);P('gas',-13.4,-41.,0,col='4a6a8a');P('bags',-10.8,-36.2,0);P('bags',-.6,-37.,0);P('mast',9.9,-36.2);P('barrier',4.6,-38.6,20);P('barrier',7.2,-39.4,10);P('tires',13.1,-41.6);P('table',2.6,-50.4,0,seed=1);P('jerry',5.2,-51.2,20);P('jerry',5.6,-51.1,50);P('crate',8.6,-35.4,3,seed=1);P('palm',-12.8,-35.2,0,seed=1);P('barrel',12.9,-43.9) if 0 else None
    P('crate2',-5.2,-15.2,4,seed=2);P('crate2',-6.8,-14.9,-3,seed=2);P('crate',-7.98,-14.7,5,seed=1);P('crateS',-7.99,-14.72,-9,y=1.25,seed=2);P('crate',-9.2,-26.4,8,seed=0);P('crateS',-9.2,-25.2,0);P('barrel',-4.6,-30.6,0);P('leafD',-9.7,-11.,86,seed=1,col='6f8a80');P('leafD',-5.6,-9.3,8,seed=0,col='6f8a80') if 0 else None;P('sack',-9.4,-31.6);P('amph',-4.6,-20.2,seed=1)
    P('wbarrel',-17.4,-47.3);P('wbarrel',-16.7,-47.4,seed=1);P('crate',-22.2,-43.0,2,seed=2);P('crateL',-35.2,-46.6,90,seed=0);P('hay',-30.8,-40.2,90);P('hay',-30.8,-39.4,84);P('cart',-34.6,-39.2,95,seed=0);P('crate',18.,-43.8,0,seed=0) if 0 else None;P('barrel',25.4,-43.7,0)
    # ---- place B
    P('crate2',-45.4,-20.6,4,seed=1);P('crate2',-47.2,-20.4,-8,seed=2);P('crate',-45.6,-20.6,24,y=1.6,seed=0);P('crate',-43.6,-19.,10,seed=1);P('wbarrel',-57.2,-24.4);P('wbarrel',-57.2,-23.7,seed=1);P('wbarrel',-56.5,-24.1);P('hay',-52.4,-33.3,0,y=1.);P('hay',-52.3,-33.2,8,y=1.45);P('hay',-53.8,-33.3,4,y=1.);P('crate',-56.6,-32.8,6,y=1.,seed=2);P('cart',-37.6,-31.6,20,seed=1);P('well',-39.4,-12.4,10);P('bags',-50.6,-12.4,20);P('palm',-31.4,-32.6,0,seed=0);P('planter',-33.2,-32.9,0);P('stall',-56.6,-14.6,90,seed=2);P('army',-31.1,-26.8,90);P('barrel',-31.,-13.8,0);P('barrel',-31.1,-13.1,0,col='4a6a72');P('crateS',-31.2,-12.2,14);P('amph',-57.2,-9.4,seed=0);P('amph',-56.5,-9.2,seed=2);P('rubble',-37.4,-33.2,0,seed=2);P('sedan',-40.4,-26.6,75,col='b8a878',seed=0) if 0 else None;P('potL',-44.4,-8.9,0,seed=2);P('potL',-51.6,-8.9,0,seed=1);P('bench',-55.4,-17.9,0)
    P('crate2',-36.8,-22.4,4,seed=0);P('crate',-36.6,-20.8,-5,seed=1);P('crateS',-36.8,-22.4,24,y=1.6);P('pickup',-53.6,-21.6,8,col='7a5a4a',seed=0);P('barrier',-41.2,-26.4,70);P('barrier',-41.8,-29.,96);P('sackO',-34.4,-27.8,0,col='d8a92a');P('crateL',-48.4,-25.8,0,seed=1);P('barrel',-47.2,-27.2,0,col='b89a3a');P('barrel',-46.5,-27.4,0);P('crate',-34.,-10.4,6,seed=2)
    M.world(('uniq','sail',7),lambda:sail([(-58,5.,-27.8),(-49.6,5.4,-28.2),(-49.8,5.1,-33.9),(-58,5.5,-33.8)],'2f6f7a',.6,'e8d8b4',7));M.world(('uniq','fl',7),lambda:flags((-58,5.6,-18),(-30,6.0,-14),1.5,7))
    P('table',-22.,-26.6,0,seed=0);P('shelf',-19.0,-27.6,0);P('shelf',-26.8,-27.6,0,seed=1);P('crate',-19.2,-15.,5,seed=2);P('sack',-20.4,-14.7);P('barrel',-28.1,-14.8);P('carpfl',-23.8,-20.8,90);P('crateL',-28.,-25.4,90);M.lamp(-23.6,3.1,-21.,kind='hang',p=2.8);P('chair',-22.,-25.6,180)
    # ---- west: yard, tunnels, hall
    P('crate',-15.2,49.9,0,seed=0);P('barrel',-16.4,47.6,0,col='b89a3a');P('barrel',-17.1,47.7);P('crateL',-27.6,48.2,3,seed=1);P('sack',-26.2,47.6);P('amph',-20.8,52.4,seed=0);P('amph',-21.6,52.4,seed=1);P('pickup',-47.8,52.2,100,col='7a8a72',seed=2);P('crate2',-36.2,41.4,2,seed=0);P('crate',-37.9,41.3,-9,seed=1);P('hay',-51.2,44.4,90);P('hay',-51.2,44.4,96,y=.45);P('hay',-51.2,43.2,88);P('wbarrel',-35.,54.9);P('rubble',-37.4,55.,0,seed=1);P('palm',-43.6,41.,0,seed=2);P('cart',-41.2,54.4,5,seed=1);P('barrel',-51.4,41.,0)
    for z,s in ((36.,'e'),(29.,'w')): M.lamp(-50.2 if s=='e' else -45.,2.5,z,s,p=3.2)
    P('barrel',-49.7,33.,0,col='4a6a72');P('barrel',-49.7,32.3);P('crateS',-45.5,26.2,4)
    for x,z in ((-51.,15.9),(-43.2,15.9),(-47.2,21.6),(-47.2,10.6)): M.lamp(x,4.6,z,kind='hang',p=3.0)
    P('crate2',-54.9,22.6,0,seed=1);P('crate',-53.3,22.9,6,seed=0);P('crateS',-54.8,22.5,18,y=1.6);P('wbarrel',-55.4,9.2);P('wbarrel',-54.7,8.9,seed=1);P('wbarrel',-55.4,9.9,seed=1);P('crate',-39.,9.,0,seed=2);P('barrel',-38.9,22.8);P('barrel',-39.6,23.1,0,col='4a6a72');P('crateL',-47.2,15.8,20,seed=0);P('amph',-51.8,12.0,seed=1);P('amph',-43.9,20.2,seed=0);P('sack',-55.2,16.6);P('sack',-55.3,17.3,40,seed=1);P('rubble',-40.4,8.9,0,seed=0);P('tires',-55.3,13.4)
    M.lamp(-45.6,2.5,0.,'w',p=3.2);P('barrel',-50.,3.,0,col='7a4a34');P('sack',-46.1,-4.6)
    P('crate',-32.,15.7,0,seed=1);P('amph',-35.8,16.,seed=2);P('barrel',-34.4,6.8);P('crateL',-34.9,-1.2,90,seed=2);P('potL',-30.8,1.,0) if 0 else None;P('crate',-30.9,-7.,3,seed=0)
    for x,s in ((-25.,'s'),(-15.,'n')): M.lamp(x,2.6,.6 if s=='s' else 5.4,s,p=3.0)
    P('crateS',-28.,1.3,8);P('barrel',-20.4,4.9,0,col='4a6a72');P('sack',-13.4,1.2)
    print('furniture',M.furnish(seed=11))
def pre(M):
    """marks on the walls that must exist before the walls are dressed"""
    M.fix(1.,58.,0.,'n',lambda s,p,u,v:(s.wput(p,u,0.,('gateT',),lambda:gate(4.4,4.3,1.6,0,'7a5434',tuple(np.round(p.s.t,3))),4.4,4.3,.45),p.det.append((u-2.7,u+2.7,0,4.9))))
    M.fix(4.5,34.0,2.95,'w',lambda s,p,u,v:s.wput(p,u-.1,2.95,('sign','s_hotel'),lambda:sign('s_hotel',2.4,.8),lm=0))
    M.fix(-4.,34.4,1.2,'e',lambda s,p,u,v:(s.wput(p,u,1.0,('carp',1),lambda:carp('carp1',1.4,2.4),lm=0),p.det.append((u-.9,u+.9,.5,3.9))));M.fix(-4.,36.4,1.2,'e',lambda s,p,u,v:(s.wput(p,u,1.0,('carp',2),lambda:carp('carp2',1.4,2.4),lm=0),p.det.append((u-.9,u+.9,.5,3.9))))
    for x,z,y,sd,k,w in ((44.,-15,2.2,'n','A',1.7),(-49.,-34.,3.2,'s','B',2.),(-40.,-34.,2.,'s','B',1.6),(40.,-16.,2.6,'n','A',2.),(54.,33.,2.,'n','A',1.4),(-11.,2.,4.4,'e','B',.9),(11.,-3.,5.4,'w','A',1.2),(-38,20.,1.8,'w','B',1.2)): M.fix(x,z,y,sd,lambda s,p,u,v,k=k,w=w,y=y:(s.decal(p,u,y,w,w,k,None,hx('c8402a')),p.det.append((u-w/2-.1,u+w/2+.1,y-.1,y+w+.1))))
START=(0.,50.)
E_=dict(A=(43.,1.5,-32.),B=(-46.,0.,-16.8))

def head(M,N): return dict(st=dict(A=[43.,1.5,-32.,8.5],B=[-44.,0.,-19.,9.]),sp=dict(T=[[-8,48],[-4,49.5],[0,48],[4,49.5],[8,48],[-6,53],[1,53.5],[6,53],[10,51],[-1,50.8]],CT=[[-8,-46],[-4,-47.5],[0,-46],[4,-47.5],[8,-45],[-6,-42.5],[0,-42],[5,-43],[10,-41],[-2,-49]]),bz=dict(T=[-14,44,16,58],CT=[-14,-52,14,-36]),sun=[-.50,.70,.42])

if __name__=='__main__':
    import time,sys;t=time.time();M=layout();M.build();print('build',round(time.time()-t,2),len(M.panels),M.sol.shape);M.dress(3);print('dress',round(time.time()-t,2),'inst',len(M.inst),'lib',len(M.lib),'charts',len(M.charts));M.g.fin();n=len(M.g.F);k={}
    for q in M.inst: k[q['k'][0]]=k.get(q['k'][0],0)+len(M.lib[q['k']].F)
    print('arch',n,'props',sum(k.values()),sorted(k.items(),key=lambda x:-x[1])[:14]);import pickle
