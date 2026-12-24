"""«Порт»: docks, stacks of containers, stores, cranes, a ship"""
import themep;themep.use()
from facp import *
from facp import _A
TILE['slab']=6.4
BR='c9b0a4'
IND1=spec('brick','e6d2c8',st='ind',acc=['4c6a5c','3f5f78']);IND2=spec('brick','d2bdb6',st='ind',acc=['3f5f78','7a4a38'],pgate=.3);IND3=spec('brick','f0dccb',st='ind',acc=['4c6a5c'],pgate=.34);INDT=spec('brick','dcc6ba',st='ind',acc=['4c6a5c'],bay=3.4,pgate=0,pdoor=0,pwin0=0)
SHB=spec('corr','8fb0c4',st='shed',acc=['2f5d86']);SHG=spec('corr','c2c8c4',st='shed',acc=['b8472a','2f5d86']);SHR=spec('corr','a86a58',st='shed',acc=['4a4e52']);SHC=spec('corr','dfe6ea',st='shed',acc=['2f7a9a'],pgate=.3)
OFA=spec('plaster','e4dccb',b='brick',dmg=.35,st='off',acc=['2f5d86'],pan=1);OFB=spec('plaster','cfd4cc',b='brick',dmg=.4,st='off',acc=['4c6a5c'],pan=1);OFC=spec('plaster','dcc4a4',b='brick',dmg=.4,st='off',acc=['8a4a34'])
FARP=[spec('plaster',c,st='off',fh=3.1,acc=['5a6a72']) for c in ('dcd8cc','cfd2ce','e2d3b8','c9b8a8','d4dce0')];FARI=[spec('brick',c,st='ind') for c in ('d8c0b4','c4b0a8')];FARS=[spec('corr',c,st='shed',acc=['4a5a66']) for c in ('b4c0c4','a8b8a8','c8b8a4')]
SHIPB=spec('metal','22324a');SHIPW=spec('metal',WHT*1.05,st='ship');SHIPD=spec('metal','8a4a3a',b='plate');BULW=spec('metal','d8d8d2');HATCH=spec('metal','4f7a68');COAM=spec('metal','c8c8c0')
ASP=spec('asph','f4f2ee',b='gravel');ASP2=spec('asph','dcdcdc',b='gravel');SLB=spec('slab','ffffff',b='asph');SLB2=spec('slab','eceae4',b='gravel');GRV=spec('gravel','ffffff',b='asph');CNF=spec('conc','d4d0c6');CNF2=spec('conc','bcc0be');QW=spec('conc','a8a49a');RFB=spec('asph','c8c4bc');RFM=spec('corr','a8aeb0');PLT=spec('plate','ffffff');PLTB=spec('metal','5a6468');WDF=spec('wood','b8a894');CBL=spec('conc','dcd8cc')
IW1=spec('plaster','dfe3dc',b='brick',dmg=.2,bands=(1.35,'7fa09a','4a6a64'));IW2=spec('plaster','e8e2d2',b='brick',dmg=.15,bands=(1.2,'8fa8c0','4a6480'));IW3=spec('brick','e2d8d0',bands=(1.5,'c9cfc8','6a7a72'),bl='plaster');IW4=spec('corr','c8d0d0');IW5=spec('plaster','eef2f2',bands=(1.6,'a8c8d4','4a7a90'));CL1=spec('conc','cfccc4');CL2=spec('conc','d8d5cc',beam='x');CLM=spec('corr','9aa4a4')
CLO='ind'
# passages with doors: v 0 window and plate, 1 louvres, 2 ribs, 3 half glazed; st 0 closed, 1/-1 open at the start
_d=lambda c,v=0,st=0,k='S':dict(c=c,v=v,st=st,k=k)
_B,_R,_G,_Y,_S,_O='3f6078','7c3c34','4c6a58','a07c30','68727a','8a6a4a'
DOORS={2:_d(_Y,2),4:_d(_B),9:_d(_B,0,1),10:_d(_B,1),7:_d(_B,0,1),15:_d(_R,2,1),18:_d(_R),20:_d(_R,1),25:_d(_R,3,1),19:_d(_S,3),27:_d(_G,2,1),29:_d(_G),30:_d(_G,3,1),26:_d(_G,3),31:_d(_O,1,0,'W'),32:_d(_O,1,1,'W'),33:_d(_O,1,0,'W'),34:_d(_O,1,1,'W'),
 44:_d(_Y),48:_d(_Y,1,1),49:_d(_Y),50:_d(_Y,2,1),46:_d(_S,3),52:_d(_S,0,1)}
def near_of(M):
    B=np.array([q['b'] for q in M.play])
    def near(p):
        a=p.O+p.R*p.us[0]+(p.Up*p.vs[0] if p.kind!='w' else 0);b=p.O+p.R*p.us[-1]+(p.Up*p.vs[-1] if p.kind!='w' else 0);x0,x1=sorted((a[0],b[0]));z0,z1=sorted((a[2],b[2]));d=np.hypot(np.maximum(np.maximum(B[:,0]-x1,x0-B[:,2]),0),np.maximum(np.maximum(B[:,1]-z1,z0-B[:,3]),0)).min();return 1-d/9.
    return near
def layout():
    M=Map(9,base=-4.);r=np.random.default_rng(4);Z=M.zone;A=M.air;S=M.solid
    def D(*a,**k): k.setdefault('fr',3);return M.door(*a,**k)
    # ---- land and the far pier
    Z(-170,-170,45.4,170,0,QW,ASP);Z(104,-170,136,-84,0,QW,ASP)
    # ---- city and works in the distance
    for x0,x1,z0,z1,k,h0,h1,p in ((-166,-70,-60,100,'p',14,30,.55),(-166,-70,-166,-62,'i',8,15,.6),(-66,44,82,166,'p',13,30,.62),(-66,-22,-166,-70,'i',7,13,.55)):
        x=x0
        while x<x1-14:
            w=r.uniform(13,26);z=z0
            while z<z1-12:
                d=r.uniform(12,22)
                if r.random()<p and x+w<x1 and z+d<z1:
                    H=round(r.uniform(h0,h1),1);sp=(FARP[r.integers(5)] if k=='p' else (FARI+FARS)[r.integers(5)])
                    if k=='p': (w2,d2)=(w*.95,min(d,13)) if r.random()<.5 else (min(w,13),d)
                    else: w2,d2=w,d
                    Z(round(x,1),round(z,1),round(x+w2,1),round(z+d2,1),H,sp,RFB)
                z+=d+r.uniform(4,10)
            x+=w+r.uniform(5,11)
    # ---- houses round the game
    for q in ((-54,53,-12,68,8.2,SHR),(-70,42,-52,68,9.8,IND2),(-58,3.4,-35,42,8.4,SHC),(-30,3.4,-12,42,9.6,IND1),(9,20,25,40,9.6,OFA),(-60.4,-36,-30,-6,12.,SHB),(-30,-26,-28,-8,7.6,IND2),(-28,-26,-10,-8,10.2,IND2),(-30,-42,-10,-26,8.8,IND3),(-2,-44,14,-14,8.,SHG),(14,-44,31,-38,7.,IND1),(-60,-62,-44,-36,9.4,IND1),(-44,-62,-16,-48,8.2,SHG),(-72,-10,-58,4,7.2,SHR),(-74,-36,-60.4,-10,9.,IND3),(-70,4,-58,42,8.8,IND1),(-5.6,-12.2,-2.2,-8.6,7.6,INDT)): Z(*q[:5],q[5],RFM if any(q[5] is k for k in (SHB,SHR,SHC,SHG)) else RFB)
    Z(-24,-20,-14,-12,12.6,IND2,RFB);Z(12,24,22,33,12.4,OFA,RFB);Z(-27,28,-16,38,12.2,IND1,RFB);Z(-56,20,-44,34,10.6,SHC,RFM);Z(-1,-38,8,-24,10.,SHG,RFM);Z(-68,46,-56,62,13.4,IND2,RFB)
    # ---- T start: yard of the lorries, west street
    A(-12,40,27,58,0,None,ASP);A(27,20,45.4,58,0,None,SLB);A(-52,42,-12,53,0,None,ASP2)
    S(-12,58,3.4,58.3,0,2.6,CBL);S(12.6,58,45.4,58.3,0,2.6,CBL)
    # ---- middle: rails
    A(-12,-8,9,30.6,0,None,GRV);A(-10,-14,9,-8,0,None,GRV);A(-12,31.4,9,40,0,None,GRV)
    Z(-12,30.6,9,31.4,5.4,spec('brick','dcc6ba',st='ind',pgate=0,pdoor=0,pwin0=0,bay=99),RFB)
    for x0,x1 in ((-3.8,1.4),(2.6,7.4)): D(x0,30.6,x1,31.4,0,4.5,GRV,None,arch=1.25,pt=.05,fr=1,fl_='conc')
    D(-10.6,30.6,-8.6,31.4,0,2.6,GRV,None)
    # ---- containers yard, short lane, quay road
    A(9,-14,33,20,0,None,ASP);A(33,-14,45.4,20,0,None,SLB)
    # ---- place A, north
    A(14,-38,45.4,-14,0,None,SLB);A(31,-44,45.4,-38,0,None,SLB);A(14,-58,45.4,-44,0,None,ASP);A(-16,-58,14,-44,0,None,ASP);S(-16,-58.3,45.4,-58,0,2.6,CBL)
    A(-10,-44,-2,-14,0,None,ASP2);A(-30,-48,-16,-42,0,None,ASP2);A(-44,-48,-30,-36,0,None,ASP2)
    # ---- slip yard between the hall, the cold store and the middle
    A(-58,-6,-12,3.4,0,None,ASP);A(-28,-8,-12,-6,0,None,ASP);A(-35,3.4,-30,42,0,None,ASP2)
    # ---- walls against long lines of fire
    S(-12.6,-8.,-12.,-1.4,0,3.6,spec('brick','dcc6ba',st='ind',pgate=0,pdoor=0,pwin0=0,bay=3.3),CBL)
    # ---- place B: hall where boats are repaired
    A(-58.8,-34.8,-31,-7,0,10.2,CNF,IW4,CLM,tag='B');D(-50.4,-7,-44,-6,0,4.8,CNF,IW4);D(-35.2,-7,-33.4,-6,0,2.5,CNF,IW4);D(-41,-36,-37,-34.8,0,3.6,CNF,IW4);D(-31,-20.6,-27,-18,0,2.9,CNF,IW3)
    for z in (-31.4,-20.4,-9.4): A(-55,z-1.3,-35,z+1.3,10.2,None,None,CL1,fill=0)
    # platforms between the quay and the deck
    for za in (12.,-37.6): A(45.2,za,47.06,za+1.6,2.6,None,PLT,None,None,fill=0)
    # gangway at 4.4
    S(-31.9,-34.8,-31,-7.4,4.2,4.4,PLTB,PLT,PLTB) if 0 else S(-32.8,-34.8,-31,-7.8,4.2,4.4,PLTB,PLT,PLTB);S(-58.8,-34.8,-32.8,-33,4.2,4.4,PLTB,PLT,PLTB);S(-58.8,-33,-57,-31.4,4.2,4.4,PLTB,PLT,PLTB);M.ramp(-58.8,-31.4,-57,-24.4,4.4,0.,'z',PLT,steps=1,side=PLTB);S(-58.8,-31.46,-57.1,-29.8,0,3.3,PLTB);S(-58.8,-31.46,-57,-31.4,3.3,4.2,PLTB);D(-31,-23.4,-27,-21.6,4.4,2.4,PLT,IW3)
    # ---- brick store between B and the middle: two floors
    A(-27,-22.8,-11,-9,0,4.,CNF,IW3,CL2);A(-18,-25,-11,-22.8,0,4.,CNF,IW3,CL2);A(-27,-25,-18,-22.8,0,9.,CNF,IW3,CL1,bare=1);M.ramp(-25,-25,-18,-22.8,4.4,0.,'x',PLT,steps=1,side=PLTB);A(-27,-25,-25,-22.8,4.4,9.,WDF,IW3,CL1,bare=1);A(-27,-22.8,-11,-9,4.4,9.,WDF,IW3,CLM);A(-18,-25,-11,-22.8,4.4,9.,WDF,IW3,CLM)
    S(-25.06,-25,-23.4,-22.9,0,3.3,PLTB,PLT,PLTB);S(-25.06,-25,-25,-22.8,3.3,4.2,PLTB,PLT,PLTB);S(-27,-25,-25,-22.8,4.2,4.4,PLTB,PLT,PLTB)
    D(-11,-19.6,-10,-16.8,0,2.9,CNF,IW3);D(-20.4,-9,-18.4,-8,0,2.5,CNF,IW3);D(-16.8,-9,-15.2,-8,0,2.4,CNF,IW3)
    for z in (-21.4,-13.4): D(-11,z,-10,z+1.8,5.3,1.5,WDF,None,win=1)
    for x in (-24.6,-16.): D(x,-9,x+1.8,-8,5.3,1.5,WDF,None,win=1)
    # ---- store 4 (T side): high hall, rooms, upper floor, bridge over the rails
    A(-29,4.4,-13,24.6,0,8.8,CNF,IW1,CLM);A(-29,25,-13,41,0,4.,CNF,IW1,CL2);A(-29,24.6,-13,41,4.4,8.8,WDF,IW2,CLM);M.ramp(-29,17.6,-27,24.6,0.,4.4,'z',PLT,steps=1,side=PLTB);S(-29,23.,-27.1,24.6,0,3.3,PLTB)
    D(-30,9.6,-29,12.2,0,2.8,CNF,IW1);D(-13,14,-12,17.4,0,3.4,CNF,IW1);D(-22.4,3.4,-19.2,4.4,0,3.4,CNF,IW1);D(-20,41,-18.2,42,0,2.5,CNF,IW1);D(-17.6,24.6,-15.6,25,0,2.5,CNF,IW1);D(-30,33,-29,34.8,0,2.4,CNF,IW1)
    for z in (30.2,36.): D(-13,z,-12,z+1.8,5.3,1.5,WDF,None,win=1)
    D(-24,41,-22.2,42,5.3,1.5,WDF,None,win=1);D(-30,28.4,-29,30.2,5.3,1.5,WDF,None,win=1);A(-25.4,9,-16.6,12.4,8.8,None,None,CL1,fill=0)
    br=spec('metal','8c9a98');D(-13,25.6,-12,27.4,4.4,2.4,WDF,None);D(9,25.6,10,27.4,4.4,2.4,WDF,None);S(-12,25,9,28,4.12,4.4,br,PLT,br);S(-12,25,9,25.12,4.4,5.4,br);S(-12,27.88,9,28,4.4,5.4,br);S(-12,24.8,9,28.2,6.95,7.1,br,RFM,br)
    # ---- office of the port
    A(10,31,20.6,33.2,0,8.8,CNF,IW2,CL1,bare=1);M.ramp(11.6,31,18.6,33.2,0.,4.4,'x',CNF,steps=1);A(10,33.2,24,39,0,4.,CNF,IW2,CL1);A(20.6,31,24,33.2,0,4.,CNF,IW2,CL1,bare=1);A(18.6,31,20.6,33.2,4.4,8.8,CNF,IW2,CL1,bare=1);A(20.6,31,24,33.2,4.4,8.8,CNF,IW2,CL1,bare=1);A(10,33.2,24,39,4.4,8.8,CNF,IW2,CL1);A(10,21,17.6,30.6,0,4.,CNF,IW2,CL1);A(18,21,24,30.6,0,4.,CNF,IW2,CL1);A(10,21,24,30.6,4.4,8.8,CNF,IW2,CL1)
    S(17.,31,18.66,33.1,0,3.3,IW2,CNF,CL1);S(18.6,31,18.66,33.2,3.3,4.2,IW2,CNF,CL1);S(18.6,31,20.6,33.2,4.2,4.4,CL1,CNF,CL1)
    D(13,39,15.2,40,0,2.6,CNF,None);D(24,34.4,25,36.2,0,2.5,CNF,None);D(9,35,10,36.8,0,2.5,CNF,None);D(12.6,20,14.4,21,0,2.5,CNF,None);D(10.05,30.6,11.55,31,0,2.4,CNF,None);D(17.6,25,18,26.6,0,2.4,CNF,None);D(21.4,30.6,23.2,31,0,2.4,CNF,None);D(21.2,30.6,23.,31,4.4,2.4,CNF,None)
    for z in (22.6,27.,35.6): D(24,z,25,z+1.8,5.3,1.5,CNF,None,win=1)
    for x in (11.4,20.6): D(x,20,x+1.8,21,5.3,1.5,CNF,None,win=1);D(x,39,x+1.8,40,5.3,1.5,CNF,None,win=1)
    D(9,35.4,10,37.2,5.3,1.5,CNF,None,win=1)
    # ---- cold store: loading hall and the chamber
    A(-57,27,-36,41,0,5.6,CNF,IW1,CL2);A(-57,4.4,-36,26.4,0,5.2,CNF2,IW5,CL1)
    D(-48.6,41,-44.8,42,0,3.6,CNF,None);D(-39.4,41,-37.6,42,0,2.5,CNF,None);D(-51,26.4,-47.6,27,0,3.2,CNF2,None);D(-41.4,26.4,-39.6,27,0,2.5,CNF2,None);D(-52.4,3.4,-49.2,4.4,0,3.2,CNF2,None);D(-39.8,3.4,-38,4.4,0,2.5,CNF2,None);D(-36,14,-35,15.8,0,2.5,CNF2,None);D(-36,33.6,-35,36,0,2.9,CNF,None)
    for x in (-50.4,-43.2):
        for z in (10.4,18.8): S(x,z,x+.6,z+.6,0,5.2,CL1)
        S(x,33.6,x+.6,34.2,0,5.6,CL1)
    # ---- customs: floor of the loading side is 1.1 higher
    A(-1,-34,13,-15,0,6.4,CNF,IW4,CLM);S(5.4,-34,13,-15,0,1.1,CBL,CNF);M.ramp(3,-28.6,5.4,-25,0.,1.1,'x',CNF);D(-2,-29,-1,-26,0,3.,CNF,None);D(.4,-15,2.4,-14,0,2.5,CNF,None);D(13,-31.6,14,-28,1.1,3.4,CNF,None);D(13,-22.6,14,-19,1.1,3.4,CNF,None);A(2,-26,8,-22.6,6.4,None,None,CL1,fill=0)
    S(14,-33.4,17.2,-16.8,0,1.1,CBL,CNF);M.ramp(14,-37,17.2,-33.4,0.,1.1,'z',CNF);M.ramp(14,-16.8,17.2,-14.8,1.1,0.,'z',CNF,steps=1)
    # ---- ship: body, deck, hatches, houses
    Z(47,-36,62,14,2.6,SHIPB,SHIPD);Z(48.8,-46,60.2,-36,2.6,SHIPB,SHIPD);S(47,-46,62,-36,2.24,2.6,SHIPB,SHIPD,SHIPB);Z(49,14,60,31,8.,SHIPB,SHIPD);S(47.4,14,61.6,31,2.3,8.,SHIPW,SHIPD,SHIPB);S(48.6,16,60.4,29,8.,13.4,SHIPW,SHIPD,SHIPW);S(49.6,17,59.4,25,13.4,16.2,SHIPW,SHIPD,SHIPW);Z(50.6,31,58.4,35,2.6,SHIPB,SHIPD);Z(50.6,-49.5,58.4,-46,2.6,SHIPB,SHIPD);S(48.4,-49.5,60.6,-46,2.24,5.,SHIPW,SHIPD,SHIPB)
    A(47,-46,62,14,2.6,None,SHIPD,fill=0);S(46.4,17.4,62.6,20.8,13.4,16.2,SHIPW,SHIPD,BULW)
    for x0,x1 in ((46.8,47.06),(61.94,62.2)):
        for z0,z1 in (((-46,-37.6),(-36,12),(13.6,14)) if x0<50 else ((-46,14),)): S(x0,z0,x1,z1,2.3,3.62,BULW)
    for z0,z1 in ((-43.8,-34.),(-29.6,-19.),(-15.,-5.),(-1.2,8.6)): S(50.2,z0,58.8,z1,2.6,3.7,COAM,HATCH)
    for z0,z1,ya,yb,za in ((13.6,20.6,2.6,0.,12.),(-36.,-29.,2.6,0.,-37.6)): M.ramp(43.6,z0,45.2,z1,ya,yb,'z',PLT,steps=1,side=PLTB);S(43.6,za,47.06,za+1.6,2.34,2.6,PLTB,PLT,PLTB)
    S(43.6,-36.12,45.2,-36.,0,2.34,PLTB);S(43.6,13.48,45.2,13.6,0,2.34,PLTB)
    # ---- containers
    C=lambda *a,**k:cbox(M,*a,**k)
    # wall between the middle and the yard
    C(10.4,-3.2,0,'z','blue',6.06,'n_atl');C(10.4,-3.2,2.6,'z','red',6.06,'n_kyt',-1);C(10.4,9.6,0,'z','green',12.19,'n_pivd');C(10.4,9.6,2.6,'z','orange',12.19,'n_ms',-1);C(10.4,6.5,5.2,'z','grey',6.06)
    # across the streets, against long lines of fire
    C(-6.96,-36.,0,'x','wine',6.06,'n_shto');C(-5.25,-23.6,0,'x','blue',6.06,'n_yak',-1);C(-5.25,-23.6,2.6,'x','grey',6.06,'n_ms');C(14.5,-47.4,0,'z','orange',6.06,'n_chai');C(14.5,-47.4,2.6,'z','teal',6.06,'n_ves');C(27.6,-11.,0,'x','wine',6.06,'n_ln')
    # rows of the yard
    C(16.3,1.4,0,'z','red',12.19,'n_ves');C(16.3,-1.7,2.6,'z','teal',6.06,'n_mor');C(16.3,4.6,2.6,'z','yellow',6.06,'n_chai',-1);C(16.3,12.8,0,'z','grey',6.06,'n_yak')
    C(21.8,-2.4,0,'z','orange',6.06,'n_kyt');C(24.24,-2.4,0,'z','blue',6.06,'n_shto');C(21.8,-2.4,2.6,'z','white',6.06,'n_ln');C(24.24,-2.4,2.6,'z','green',6.06,'n_ves',-1);C(24.24,-2.4,5.2,'z','red',6.06,'n_atl');C(21.8,10.,0,'z','teal',12.19,'n_shto',-1);C(24.24,10.,0,'z','wine',12.19,'n_atl');C(24.24,10.,2.6,'z','blue',12.19,'n_pivd');C(21.8,13.,2.6,'z','orange',6.06,'n_yak')
    C(30.2,.2,0,'z','green',12.19,'n_mor');C(30.2,.2,2.6,'z','red',12.19,'n_ms',-1);C(30.2,-2.9,5.2,'z','grey',6.06,'n_kyt');C(30.2,12.6,0,'z','blue',6.06,None,1,2,100);C(30.2,12.6,2.6,'z','yellow',6.06,'n_ln')
    # quay road
    C(34.5,15.2,0,'x','red',6.06,'n_shto');C(34.5,15.2,2.6,'x','grey',6.06,'n_chai',-1);C(40.6,-.6,0,'x','teal',6.06,'n_atl',-1);C(40.6,-.6,2.6,'x','orange',6.06,'n_ves');C(35.,40.4,0,'z','green',12.19,'n_kyt');C(35.,37.3,2.6,'z','blue',6.06,'n_mor');C(39.6,47.2,0,'x','teal',6.06,'n_ves');C(39.6,47.2,2.6,'x','grey',6.06,'n_atl',-1)
    # place A
    C(36.6,-14.6,0,'x','blue',6.06,'n_pivd');C(36.6,-14.6,2.6,'x','yellow',6.06,'n_yak',-1);C(39.8,-35.,0,'z','red',6.06,'n_ln');C(23.6,-36.7,0,'x','grey',12.19,'n_ms');C(20.5,-36.7,2.6,'x','orange',6.06,'n_shto');C(20.8,-24.4,0,'z','green',6.06,None,-1,1,108);C(20.8,-24.4,2.6,'z','wine',6.06,'n_atl')
    # north yards
    C(17.6,-54.6,0,'z','blue',6.06,'n_ves');C(17.6,-54.6,2.6,'z','red',6.06,'n_mor');C(20.04,-54.6,0,'z','yellow',6.06,'n_chai');C(26.6,-47.,0,'x','teal',6.06,'n_yak');C(26.6,-47.,2.6,'x','grey',6.06,'n_kyt',-1);C(36.4,-52.8,0,'x','orange',12.19,'n_pivd');C(39.4,-52.8,2.6,'x','green',6.06,'n_ln');C(-14.1,-50.6,0,'z','grey',6.06,'n_shto')
    # T side
    C(24.,49.4,0,'z','orange',12.19,'n_atl');C(24.,52.4,2.6,'z','blue',6.06,'n_mor',-1);C(-14.,50.4,0,'x','teal',6.06,'n_yak',-1) if 0 else C(-22.,51.6,0,'x','teal',12.19,'n_yak',-1);C(-19.,51.6,2.6,'x','red',6.06,'n_ves')
    # on the ship
    C(54.5,-26.9,3.80,'x','red',6.06,'n_kyt');C(54.5,-24.44,3.80,'x','blue',6.06,'n_mor',-1);C(54.5,-26.9,6.40,'x','green',6.06,'n_ves');C(54.5,-11.4,3.80,'x','orange',6.06,'n_yak');C(54.5,2.,3.80,'x','grey',6.06,'n_pivd',-1);C(54.5,4.44,3.80,'x','teal',6.06,'n_atl')
    M.play=[q for q in M.ops if q['a'] and q['y1']>=SKY and not (q['f']<0)];M.near=near_of(M);M.far=lambda p:p.kind=='w' and M.near(p)<-3
    return M
def pre(M):
    F=M.fix;sg=lambda k,w,h,n=.0:(lambda s,p,u,v:(s.wput(p,u,v,('sgnP',k,w),lambda:sgnP(k,w,h),lm=0,li=1),p.det.append((u-w/2-.1,u+w/2+.1,v-.1,v+h+.1))))
    F(17.,40.,3.05,'s',sg('s_off',4.4,1.1));F(-20.,42.,3.2,'s',sg('s_sklad',3.6,1.2));F(-30.,-13.6,6.4,'n',sg('s_doc',1,1)) if 0 else None;F(-47.2,-6.,6.1,'s',sg('s_doc',5.4,1.8));F(-46.7,42.,4.6,'s',sg('s_cold',4.2,1.4));F(-2.,-34.,4.8,'w',sg('s_mit',3.6,1.2)) if 0 else F(-2.,-34.,5.1,'w',sg('s_mit',3.6,1.2));F(14.,-25.4,5.,'e',sg('s_mit',4.5,1.5));F(9.,33.4,4.0,'w',sg('s_off',3.6,.9));F(25.,30.6,3.2,'e',sg('s_port',5.,1.5))
    dc=lambda k,w,h=None,t=None:(lambda s,p,u,v:(s.decal(p,u,v,w,h or w,k,None,hx(t) if t else W),p.det.append((u-w/2-.1,u+w/2+.1,v-.1,v+(h or w)+.1))))
    for x,z,y,sd,k,w in ((14.,-35.6,2.4,'e','A',1.8),(25.,24.4,2.6,'e','A',1.7),(25.,-38.,3.4,'s','A',2.),(-10.,-24.,2.6,'e','B',1.7),(-10.,-9.4,2.9,'e','B',1.6),(-53.6,-6.,2.2,'s','B',2.),(-12.,3.,99,'e','B',1.) if 0 else (-35.,24.,1.9,'e','B',1.5),(-35.,8.,1.9,'e','B',1.5),(-30.,-38.6,2.2,'w','B',1.6),(-58.8,-14.,2.6,'e','B',2.4),(9.,22.6,2.6,'n','A',1.),(18.,20.,2.5,'n','A',1.7),(-12.,8.,2.6,'e','B',1.7)): F(x,z,y,sd,dc(k,w))
    for x,z,y,sd,k,w,h in ((-10.,-36.,4.6,'e','num07',2.,2.6),(14.,-41.,99,'e','num12',1.,1.) if 0 else (-31.,-13.,5.8,'w','num12',3.4,2.6),(-13.,8.4,4.4,'w','num07',2.6,2.6)): F(x,z,y,sd,dc(k,w,h,'e8e4da'))
def props(M):
    P=M.prop;cframes(M);w=M.world
    # ---- far things
    w(('uniq','hills'),lambda:hills(170.,236.,24.,7,72,('8a9a78','6f8478')) if 0 else hillsW())
    big=lambda k,f,x,z,a=0.,y=0.,s=1.,t=None:M.put(('big',k),f,mv(x,y,z,ry=R_(a),s=s),t=t)
    big('sts1',lambda:sts(0,0.,'b8472a',15.,16.,34.,11.,25.,('blue','n_atl'),'n_ves',15.,16.),34.9,-25.);big('sts2',lambda:sts(1,1.32,'2f5d86',15.,16.,34.,11.,25.,None,'n_ms'),34.9,33.)
    big('sts2',lambda:sts(1,1.32,'2f5d86',15.,16.,34.,11.,25.,None,'n_ms'),34.9,-92.);big('sts3',lambda:sts(2,0.,'2f5d86',15.,16.,34.,11.,25.,('red','n_kyt'),'n_ves'),34.9,-128.);big('sts2',None,34.9,96.) if 0 else None
    for zc in (-25.,33.):
        for x in (27.4,42.4):
            for z in (zc-8,zc+8): M.col.append(dict(x=x,z=z,hx=.46,hz=2.9,a=0.,y0=0.,y1=1.75,m=2,f=3));M.col.append(dict(x=x,z=z,hx=.6,hz=.74,a=0.,y0=0.,y1=14.,m=2,f=3))
    for x,z,a in ((108.,-104.,0.),(108.,-138.,0.)): big('sts3',lambda:sts(2,0.,'2f5d86',15.,16.,34.,11.,25.,('red','n_kyt'),'n_ves'),x+8,z,180)
    big('por1',lambda:portal(0,'d8a62a',.5,.95),37.,78.,200);big('por2',lambda:portal(1,'4a7a6a',-.4,.8),30.,-72.,40.);big('por1',lambda:portal(0,'d8a62a',.5,.95),37.,122.,60)
    big('car0',lambda:cargo(0,118.,'2a3f5a'),152.,30.,14,-4.5);big('car1',lambda:cargo(1,104.,'7a2a24',1,0),118.,-44.,100,-4.5) if 0 else big('car1',lambda:cargo(1,104.,'7a2a24',1,0),89.,-128.,0,-4.5);big('car2',lambda:cargo(2,118.,'3a5a4a'),190.,-46.,76,-4.5);big('tug',lambda:tug(0),84.,24.,150,-3.3);big('tug1',lambda:tug(1,'c79a2c'),76.,-62.,40,-3.3);big('tug',lambda:tug(0),58.,60.,185,-3.3)
    big('mole',lambda:mole(110.,10.,3.,0),150.,96.,68,-1.9);big('mole2',lambda:mole(60.,10.,3.,1),116.,-52.,20,-1.9);big('light',lambda:lighthouse(18.),128.,48.,0,.8);big('light2',lambda:lighthouse(11.),88.,-42.,0,.6)
    big('silo',lambda:silo(5,2,4.4,26.),-34.,-92.,0);big('silo',lambda:silo(5,2,4.4,26.),-96.,-30.,90);big('chim',lambda:chimney(48.),-80.,-66.);big('chim',lambda:chimney(48.),-63.,-74.);big('chim2',lambda:chimney(38.,1.8,1,'b0a090'),-84.,64.)
    for x,z,k in ((-2.,-86.,0),(18.,-86.,1),(-2.,-108.,1),(18.,-108.,0),(-88.,14.,1),(-88.,36.,0)): big('ot%d'%k,lambda:otank(8.6,11.,('dcdcd4','c4d0d4')[k],k),x,z,30*k)
    for x,z,a,k in ((10.,-70.,0,0),(46-28,-66.5,0,1),(118.,-118.,90,0),(126.,-150.,90,1),(20.,76.,0,1),(36.,70.,90,0) if 0 else (-8.,74.,0,0)): big('stk%d'%k,lambda:stackfar(5,3,3+k,k),x,z,a)
    for x,z in ((-74.,-90.),(-40.,-124.),(-6.,-150.)): big('pyl',lambda:pylon(),x,z,40)
    # ---- the ship
    big('hull',lambda:hull(104.,15.4,5.55,1.05,2.4,'22324a','7a2f26',0,40,.66,'s_name',1.05,'s_home',.80,0.),54.5,-14.8,0,-2.95);big('fdeck',lambda:fdeck(),54.5,-14.8,0,-2.95)
    big('radar',lambda:radar(0,8.),54.5,20.,0,16.2);big('funnel',lambda:funnel(),54.5,27.2,0,13.4);big('lboat',lambda:lifeboat(),62.4,24.,0,9.7);big('lboat',lambda:lifeboat(),46.6,24.,180,9.7);big('dcr',lambda:dcrane(),54.5,-31.8,90,2.6);big('dcr',lambda:dcrane(),54.5,-17.,-90,2.6);big('windl',lambda:windlass(),54.5,-53.,0,5.05);[M.col.append(dict(x=54.5,z=z,hx=.95,hz=.95,a=0.,y0=2.6,y1=9.5,m=2,f=3)) for z in (-31.8,-17.)]
    for z0,z1 in ((-46,-37.6),(-36,12)): pass
    for x,s in ((47.3,1),(61.7,-1)):
        for z in np.arange(-44,13,3.): z<11 and not(-39<z<-35 and x<50) and M.put(('stan',),stanch,mv(x-.24*s,2.6,z,ry=R_(90*s)))
    for z0,z1 in ((-43.8,-34.),(-29.6,-19.),(-15.,-5.),(-1.2,8.6)): M.put(('hatch',round(z1-z0,2)),lambda:hatchm(8.6,z1-z0),mv(54.5,2.6,(z0+z1)/2))
    # ---- quay: kerb, bollards, tyres, rails of the cranes, ladders
    for z in np.arange(-56,58,4.): M.put(('kerb',),kerb,mv(45.2,0,z)) if not(-38<z<-28.5 or 11<z<21) else None
    for i,z in enumerate(np.arange(-55,57,9.)): (not(-39<z<-28 or 10<z<22)) and P('bollard',44.5,z,0,seed=i%2)
    for z in np.arange(-56,58,4.): P('tire1',45.62,z+.7,0,y=-1.35,cols=[],s=1.15) if 0 else M.put(('fender',),fender,mv(45.4,0,z+1.7))
    for x in (27.4,42.4):
        for z0,z1 in ((-58,58),) if x>30 else ((-38,58),): 
            for z in np.arange(z0+3,z1,6.): M.put(('crail',),crail,mv(x,0,z))
    M.edge(45.3,-58.3,45.5,58.3,-4,2.3)
    for a,b in ((-58.3,-37.6),(-36,12.),(13.6,58.3)): M.edge(45.3,a,45.5,b,-4,12)
    for z in (-37.6,-36.,12.,13.6): M.edge(45.4,z-.06,47,z+.06,2.4,9)
    M.edge(46.8,-46,47.06,-37.6,2.6,10);M.edge(46.8,-36,47.06,12,2.6,10);M.edge(46.8,13.6,47.06,14,2.6,10);M.edge(61.94,-46,62.2,14,2.6,10);M.edge(43.3,-37.72,47.,-37.6,2.4,9);M.edge(43.48,-36,43.6,-29,-.5,3.8);M.edge(43.48,13.6,43.6,20.6,-.5,3.8);M.edge(43.3,11.88,47,12.,2.4,9)
    for x0,x1,z in ((-12,45.4,58.1),(-16,45.4,-58.1)): M.edge(x0,z-.15,x1,z+.15,2.6,12)
    for za,ya,yb in ((17.1,2.6,0.),(-32.5,2.6,0.)): M.put(('srail',),srail,mv(43.66,0,za));M.put(('srail',),srail,mv(45.14,0,za))
    for z in (12.8,-36.8): M.put(('prail',),lambda:railing(3.3,1.05,0,None,1.1),mv(45.3,2.6,z+(-.76 if z>0 else -.76)));M.put(('prail',),lambda:railing(3.3,1.05,0,None,1.1),mv(45.3,2.6,z+.76)) if 0 else None;M.put(('prail2',),lambda:railing(1.6,1.05,0,None,.8),mv(43.66,2.6,z,ry=R_(90)));M.put(('prail3',),lambda:railing(1.7,1.05,0,None,.85),mv(46.2,2.6,z+.76))
    # ---- rails, wagons
    for x,z0,z1 in ((-7.2,-8,30),(-1.2,-8,58),(4.8,-8,58)):
        for z in np.arange(z0+6,z1+5.9,12.): M.put(('track',int(z)%3,z>44),lambda z=z:track(12.,int(z)%3,1),mv(x,-.10 if z<40 else -.17,z))
    P('bstop',-7.2,-7.4,180);P('bstop',-1.2,-7.6,180);P('bstop',4.8,-7.4,180);P('boxcar',-7.2,17.8,0,seed=0);P('cistern',-7.2,1.6,0,col='4a5458');P('boxcarO',-1.2,8.8,0,seed=1);P('flatcar',-1.2,21.2,0);P('boxcar',4.8,3.6,0,col='4a5a52',seed=1);P('cistern',4.8,15.4,0,col='8a8a7a');P('boxcar',-1.2,-1.4,0,col='6a4436',seed=1) if 0 else None;P('boxcar',4.8,50.4,0,col='7a3f2c',seed=0) if 0 else None
    cprop(M,-1.2,19.2,1.23,0,'yellow','n_chai');P('crate2',1.2,9.2,8,seed=1);P('crateS',-3.3,8.,-10,seed=0);P('crate',-3.4,9.4,4,seed=2)
    P('pal1',-10.9,24.6,4);P('pal0',-10.8,26.2,-3);P('drum',7.9,-4.6,90,seed=0);P('drum',7.8,-5.9,84,seed=1);P('pipes',7.6,24.,90,seed=0);P('barrel',-11.2,10.9,0,col='3a6a8a');P('barrel',-10.6,10.5,0,col='8a3a2a');P('planks',-10.6,-2.,90);P('cblock',7.4,-11.6,90);P('cblock',2.2,-12.8,4);P('cblock',.2,-12.8,-3,seed=1);P('pal2',-9.,-12.4,90);P('ibc',-9.1,-10.8,88,seed=1);P('crate2',-.6,33.6,5,seed=0);P('pal3',-10.6,36.8,0);P('pal1',-10.7,38.2,4);P('dumpster',7.9,33.4,90);P('booth',-7.2,38.2,180) if 0 else None;P('lmast',7.6,28.9,180);P('lmast',-9.4,-3.6,90) if 0 else None;P('crate',1.8,26.4,4,seed=1);P('crateL',1.9,24.6,90,seed=0)
    # ---- T start
    lorry(M,-6.2,51.4,0,'b03a2a','blue','n_shto');lorry(M,17.,49.6,180,'2f5a7a','red','n_kyt');P('booth',14.3,56.2,180);M.put(('bargate7',),lambda:bargate(7.6,0,0.),mv(12.9,0,57.2,ry=math.pi));P('barrier',1.4,55.2,8);P('barrier',9.6,54.6,-6);P('cone',3.6,54.4,0);P('cone',6.4,54.9,0);P('cone',8.1,53.6,0)
    M.put(('sgate',),lambda:sgate(9.2,2.5),mv(8.,0,58.15));P('pal0',22.,41.2,2);P('pal2',20.6,41.2,-3);P('forklift',10.4,43.2,-70);P('drum',24.8,41.4,20,seed=2);P('ibc',26.2,42.8,90);P('crates',0,0) if 0 else None;P('crate2',-9.6,42.4,6,seed=0);P('crate',-9.8,43.9,-6,seed=2);P('barrel',26.4,57.3,0,col='c79a2c');P('barrel',27.1,57.2,0,col='3a6a8a');P('sedan',31.4,54.8,96,col='6a7a84',seed=0);P('pickup',37.6,55.4,-86,col='c9c2b2',seed=0);P('lmast',26.4,45.2,-90);P('lmast',-10.9,56.9,140);P('dumpster',-10.8,54.6,90,seed=1);P('cblock',29.6,43.6,90);P('cblock',29.6,45.4,88,seed=1);P('crateL',.6,43.2,2,seed=1)
    # ---- west street
    P('pal2',-48.8,52.2,3);P('pal1',-50.4,52.2,-2);P('pal0',-50.8,50.6,90);P('forklift',-42.8,45.8,-150);P('dumpster',-33.9,52.,0);P('crate2',-31.2,43.6,3,seed=1);P('crate',-29.4,43.6,-8,seed=0);P('drum',-26.8,43.,90);P('drum',-26.8,44.6,82,seed=2);P('sedan',-37.4,51.6,88,col='8a3a2a',seed=1);P('barrel',-51.2,43.2,0,col='8a3a2a');P('barrel',-50.6,42.7,0,col='4a5a4a');P('cone',-42.,43.4,0);P('cone',-51.,46.4,0);P('ibc',-16.2,43.2,0);P('ibc',-14.8,43.2,3,seed=1);P('barrier',-33.2,47.6,96);P('barrier',-33.4,49.8,84);P('lmast',-28.6,52.2,180) if 0 else None
    # ---- lane, slip yard
    P('crateL',-33.9,20.6,90,seed=0);P('barrel',-34.4,22.2,0,col='3a6a8a');P('pal1',-30.8,26.6,90);P('pipes',-31.,18.4,90,seed=1);P('dumpster',-34.,38.6,90);P('bench',-30.4,8.4,-90);P('tires',-34.4,6.6,0);P('drum',-30.7,31.,4,seed=1)
    P('buoy',-56.6,-4.6,0,seed=0);P('buoy',-54.8,-4.4,30,seed=1);P('anchor',-56.9,2.2,20,rx=-14);P('coil',-52.6,-4.7,0,seed=0);P('coil',-36.6,2.4,100,seed=1);boatprop(M,-31.4,-1.4,-84,0,'8a5a34');P('propel',-40.8,-4.9,0);P('pal3',-40.,2.6,0);P('cyl',-43.,-5.4,0);P('crate2',-46.2,2.4,3,seed=2);P('crate',-44.6,2.5,-8,seed=1);P('pipes',-24.6,2.6,0,seed=0);P('crateL',-22.6,-7.2,0,seed=2);P('ibc',-26.4,-7.3,0);P('barrel',-17.4,2.8,0,col='c79a2c');P('barrel',-16.7,2.6,0,col='3a6a8a');P('cblock',-14.6,-2.4,60);P('cblock',-15.2,-3.6,30,seed=1);P('forklift',-17.4,-4.8,40,col='b8472a');P('lmast',-12.8,2.6,60)
    # ---- place B
    boatprop(M,-44.6,-20.8,180,0,'2f6a8a')
    for z in (-34.,-26.,-14.8,-7.6):
        for x in (-58.4,): P_col(M,x,z,10.2)
        if z not in (-7.6,): P_col(M,-33.1,z,4.2)
    for z in (-31.4+2.6,-26.,-17.4,-14.8,-34.3,-7.5): M.put(('truss28',),lambda:truss(27.8,1.5),mv(-44.9,10.2,z))
    M.put(('hoist',),lambda:hoist(27.6,0,4.,4.6),mv(-44.9,8.5,-12.6))
    for q in (('bench2',-57.9,-18.4,90,0),('bench2',-57.9,-15.8,90,1),('cyl',-58.2,-13.4,90,1),('locker',-58.3,-10.6,90,0),('crate2',-49.6,-13.2,4,0),('crate',-51.4,-13.,-8,1),('pal1',-36.2,-26.4,6),('pal2',-36.2,-28.,-3),('drum',-35.8,-24.6,0,0),('ibc',-40.6,-10.8,4,0),('ibc',-39.2,-10.7,-3,1),('crateL',-52.6,-27.6,90,1),('pipes',-47.6,-33.2,0,1) if 0 else ('planks',-52.,-8.6,0,0),('barrel',-38.4,-32.4,0,0),('barrel',-37.7,-32.6,0,1),('cone',-49.,-24.4),('cone',-40.2,-24.8),('pal0',-54.6,-22.4,90),('pal3',-54.6,-20.8,88),('crate2',-39.,-15.4,-4,2),('army',-41.,-15.,4,0),('propel',-51.8,-31.4,20)): P(q[0],q[1],q[2],q[3] if len(q)>3 else 0,seed=q[4] if len(q)>4 else 0)
    P('crate',-49.7,-13.2,20,y=1.6,seed=2);P('army',-41.,-15.,10,y=.64,seed=1);P('hoist',0,0) if 0 else None
    # rails of the gangway
    for z in np.arange(-33.4,-9.5,3.): 
        if not(-24.6<z+1.5<-21.) or 1: M.put(('rail3',),lambda:railing(3.),mv(-32.78,4.4,z+1.5-1.2,ry=R_(90)))
    for x in np.arange(-56.9,-34,3.): M.put(('rail3',),lambda:railing(3.),mv(x+1.5+.0,4.4,-33.02))
    M.edge(-32.9,-33.,-32.78,-7.8,4.4,5.45);M.edge(-57.,-33.12,-32.8,-33.,4.4,5.45);M.edge(-57.08,-33,-57.,-31.4,4.4,5.45);M.put(('rail1',),lambda:railing(1.8,1.05,0,None,.9),mv(-31.9,4.4,-7.86));M.edge(-32.8,-7.92,-31,-7.8,4.4,5.45);M.put(('srailB',),lambda:srail(7.,4.4),mv(-57.06,0,-27.9));M.edge(-57.1,-31.4,-57.,-24.4,0,5.4)
    for x,z in ((-52.,-20.),(-37.,-20.),(-52.,-11.),(-37.,-29.)): M.lamp(x,10.2,z,kind='hall',p=4.6)
    # ---- brick store
    M.put(('rail7',),lambda:railing(7.,1.05),mv(-21.5,4.4,-22.84));M.edge(-25,-22.9,-18,-22.8,4.4,5.45);M.put(('rail22',),lambda:railing(2.2,1.05,0,None,1.1),mv(-18.04,4.4,-23.9,ry=R_(90)));M.edge(-18.1,-25,-18.,-22.8,4.4,5.45)
    for q in (('rackS',-22.6,-12.6,0,0),('rackS',-19.8,-12.6,0,1),('rack',-16.4,-15.,90,2) if 0 else ('pal1',-14.4,-14.8,3),('crate2',-24.,-16.6,4,1),('forklift',-16.2,-21.,60),('pal0',-13.,-11.8,90),('drum',-25.9,-10.4,0,1)): P(q[0],q[1],q[2],q[3] if len(q)>3 else 0,seed=q[4] if len(q)>4 else 0)
    for q in (('crate2',-13.,-18.6,3,0),('crate',-13.,-16.9,-6,1),('crate2',-21.4,-12.6,2,2),('pal2',-25.,-14.,90),('crateL',-17.6,-19.4,90,0),('rackS',-22.,-20.4,0,1) if 0 else ('drum',-25.8,-18.2,0,2)): P(q[0],q[1],q[2],q[3] if len(q)>3 else 0,y=4.4,seed=q[4] if len(q)>4 else 0)
    # ---- store 4
    for x,z,a,sd in ((-24.6,8.6,0,0),(-21.8,8.6,0,1),(-24.6,14.4,0,2),(-21.8,14.4,0,3),(-18.8,14.4,0,0),(-24.6,20.,0,1),(-21.8,20.,0,2)): P('rack',x,z,a,seed=sd)
    P('forklift',-16.6,10.6,160);P('pal0',-17.6,20.4,4);P('pal1',-16.,20.6,-4);P('crate2',-14.2,22.6,2,seed=1);P('crate',-14.2,6.4,0,seed=0);P('barrel',-28.4,5.2,0,col='3a6a8a');P('barrel',-27.7,5.,0,col='8a3a2a')
    for x in np.arange(-25.6,-13,2.8): M.put(('rail28',),lambda:railing(2.78,1.05,0,None,1.4),mv(x,4.4,24.66))
    M.edge(-27,24.6,-13,24.72,4.4,5.45);M.put(('srailS',),lambda:srail(7.,4.4),mv(-27.05,0,21.1,ry=math.pi));M.edge(-27.1,17.6,-27.,24.6,0,5.4)
    for x in (-25.6,-20.6,-15.8): P_col(M,x,33.,4.)
    # bridge: posts, windows
    for z in (25.06,27.94):
        for x in np.arange(-12,9.1,3.): M.put(('bpost',),lambda:bpost(1.55),mv(x+(.06 if x<-11 else -.06 if x>8.5 else 0),5.4,z))
    for q in (('rackS',-20.4,32.6,0,1),('crate2',-23.2,36.4,5,0),('crate',-23.4,34.8,-8,2),('crate2',-16.9,29.2,-4,1),('pal1',-16.6,37.9,3,0),('pal2',-25.8,31.4,88,0),('drum',-18.2,38.6,20,1),('crateL',-26.4,27.4,90,0)): P(q[0],q[1],q[2],q[3],y=4.4,seed=q[4])
    for x,z,a,sd in ((14.4,25.4,180,0),(14.4,26.18,0,1),(16.,25.4,180,2),(16.,26.18,0,3),(20.6,24.6,-90,1),(21.38,24.6,90,0),(15.4,36.2,-90,2),(16.18,36.2,90,3)): P('desk',x,z,a,y=4.4,seed=sd);P('ochair',*_A(x,z,a)(.1,.8 if a in(0,180) else .8),a+170+sd*9,y=4.4,seed=sd%2)
    for q in (('crate2',12.3,29.,4,1),('cabinet',19.,29.2,180,0),('cabinet',19.9,29.2,180,1),('crate2',21.4,36.9,-6,2),('crate',21.6,35.3,8,0)): P(q[0],q[1],q[2],q[3],y=4.4,seed=q[4])
    # ---- office, cold store, customs
    P('counter',14.6,35.6,0,seed=0) if 0 else P('desk',20.4,36.4,-90,seed=0);P('ochair',21.4,36.6,-80);P('bench',10.6,37.6,90);P('potL',23.4,38.3,0,seed=1);P('cooler',10.3,34.2,90)
    for i,z in enumerate((8.4,13.6,21.6)):
        for j,x in enumerate((-54.6,-47.4,-40.2)): P('rack',x,z,0,seed=(i+j)%4) if (i,j)!=(1,2) else P('pal2',x,z,4)
    P('pal0',-44.4,9.,4);P('pal2',-52.4,17.4,90);P('pal1',-45.4,24.4,2);P('forklift',-42.4,16.6,75);P('crate2',-37.6,22.2,4,seed=1);P('pal3',-37.2,10.4,0)
    for x,z,a,k in ((-54.8,38.6,90,'pal1'),(-54.8,36.8,90,'pal0'),(-52.6,30.,0,'crate2'),(-46.4,36.,8,'pal2'),(-44.8,36.2,-3,'pal1'),(-38.,30.4,0,'crateL'),(-41.,37.4,0,'drum'),(-55.6,30.6,0,'ibc')): P(k,x,z,a)
    for q in (('pal0',9.6,-31.2,0,1.1),('pal2',11.,-31.2,4,1.1),('rack',9.4,-33.2,0,1.1),('rack',6.9,-33.2,0,1.1),('forklift',7.6,-19.2,-60,1.1),('crate2',11.8,-25.6,3,1.1),('crate',11.8,-24.,-7,1.1),('pal1',8.4,-16.2,2,1.1),('pal2',9.9,-16.2,-3,1.1),('locker',-.6,-19.,90,0),('locker',-.6,-21.,90,0),('drum',.6,-32.6,30,0),('ibc',2.,-32.8,0,0),('crateL',3.9,-18.6,90,0),('pal3',4.,-32.2,0,0)): P(q[0],q[1],q[2],q[3],y=q[4])
    M.put(('rail29',),lambda:railing(2.95,1.05,0,None,1.5),mv(5.46,1.1,-30.4,ry=R_(90)));M.put(('rail29',),lambda:railing(2.95,1.05,0,None,1.5),mv(5.46,1.1,-20.,ry=R_(90)))
    # ---- yard of containers
    for q in (('pal0',13.,16.8,4),('pal1',18.6,17.6,0),('drum',12.6,-8.8,20,1),('drum',11.2,-9.,0,0),('cblock',18.9,-7.4,4,0),('cblock',22.8,-9.4,88,1),('crate2',18.9,8.4,3,1),('crateL',27.2,5.4,90,0),('barrel',26.2,-5.8,0,0),('barrel',26.8,-6.2,0,1),('cone',14.,-6.8),('cone',19.4,2.6),('ibc',13.,1.6,90,1),('cyl',18.2,-3.4,90,0),('pipes',21.,-12.9,0,0),('pal2',31.8,18.6,0),('dumpster',26.4,18.8,0),('forklift',14.2,-10.6,-100),('crate2',32.3,-8.4,0,2)): P(q[0],q[1],q[2],q[3] if len(q)>3 else 0,seed=q[4] if len(q)>4 else 0)
    P('lmast',12.7,18.8,60);P('lmast',32.4,7.6,-90) if 0 else None
    # ---- quay road, place A
    for q in (('pal1',34.6,8.6,4),('pal0',36.2,8.7,-3),('drum',43.6,6.,90,0),('coil',44.2,3.4,30,0),('coil',44.3,-7.4,80,1),('cblock',34.,3.4,90,0),('cblock',34.,-4.4,86,1),('crate2',44.,24.6,3,0),('crate',44.1,28.2,-6,1),('pipes',41.4,52.4,90,1),('ibc',33.,26.,0,0),('ibc',34.4,26.1,3,1),('cone',38.4,22.),('cone',40.2,28.4),('pal2',26.2,21.4,0),('barrel',26.,28.6,0,0),('bags',38.6,8.4,90) if 0 else ('barrier',39.8,8.6,84)): P(q[0],q[1],q[2],q[3] if len(q)>3 else 0,seed=q[4] if len(q)>4 else 0)
    lorry(M,31.6,-25.6,0,'c79a2c','teal','n_mor')
    for q in (('crate2',37.4,-23.6,6,0),('crate2',39.1,-23.8,-3,1),('crate',37.6,-25.4,12,2),('pal1',25.4,-20.4,4),('pal0',25.4,-18.8,-3),('pal2',26.8,-19.,90),('drum',35.4,-31.8,30,0),('drum',36.8,-32.2,80,1),('forklift',23.8,-30.6,-150),('ibc',18.6,-19.2,0,0),('ibc',18.6,-17.8,4,1),('cblock',43.9,-20.6,90,0),('cblock',43.9,-24.4,90,1),('coil',44.2,-26.6,0,0),('barrel',19.2,-31.4,0,0),('barrel',18.6,-30.9,0,1),('cone',34.4,-20.2),('cone',29.,-36.),('crateL',40.2,-29.4,4,1),('pal3',34.8,-37.,0),('crate',26.4,-26.4,-8,1)): P(q[0],q[1],q[2],q[3] if len(q)>3 else 0,seed=q[4] if len(q)>4 else 0)
    P('crate',38.2,-23.7,20,y=1.6,seed=1)
    # ---- CT
    P('pickup',-7.2,-46.6,-80,col='6a7050',seed=1);P('sedan',9.6,-46.8,84,col='2f4a6a',seed=2);P('barrier',-4.2,-49.8,8);P('barrier',2.8,-50.,-6);P('booth',12.6,-56.,0);P('lmast',-3.,-57.2,0);P('lmast',30.6,-57.2,0);P('dumpster',7.6,-57.,0);P('army',-13.4,-46.6,90);P('army',-13.4,-46.6,84,y=.64,seed=1);P('crate2',-12.,-55.8,4,seed=1);P('crate',-10.4,-56.,-8,seed=2);P('pal1',4.4,-45.,0);P('gen',-15.1,-55.4,90);P('cone',12.4,-51.4,0);P('cone',14.6,-51.2,0);P('crate2',24.4,-56.6,2,seed=0);P('pal0',22.6,-56.6,0);P('drum',32.4,-45.4,20);P('cblock',37.8,-42.2,4);P('cblock',35.9,-42.3,-3,seed=1);P('barrel',44.2,-47.2,0,col='c79a2c');P('forklift',28.2,-51.4,110)
    P('crate2',-8.9,-33.2,3,seed=2);P('crate',-8.8,-31.5,-5,seed=0);P('barrel',-2.7,-21.6,0,col='3a6a8a');P('barrel',-2.8,-20.8,0,col='8a3a2a');P('pal2',-9.2,-39.6,90);P('cblock',-7.,-16.2,20)
    P('dumpster',-18.8,-43.,0);P('crateL',-28.8,-47.,0,seed=1);P('pal1',-35.4,-46.9,0);P('pal0',-37.,-47.,3);P('crate2',-42.9,-38.,2,seed=0);P('pickup',-40.6,-44.6,20,col='b8b4a8',seed=2);P('drum',-31.2,-37.4,90,seed=1);P('barrel',-43.2,-46.8,0,col='4a5a4a')
    # ---- deck of the ship
    for q in (('crate2',48.6,2.4,0,1),('drum',60.6,-9.,0,0),('coil',48.4,-14.,30,0),('coil',60.6,4.6,0,1),('crateL',60.4,-24.,90,1),('army',48.5,-9.4,90,0),('pal0',48.7,-24.8,90),('barrel',60.8,-31.6,0,0),('barrel',60.2,-31.9,0,1),('crate',60.5,-17.4,4,2),('cyl',48.4,-32.6,90,1),('pal1',60.4,11.2,0),('coil',51.,-44.8,0,1)): P(q[0],q[1],q[2],q[3] if len(q)>3 else 0,y=2.6,seed=q[4] if len(q)>4 else 0)
    # ---- marks on the ground
    f=M.fdec
    for z in np.arange(-56,58,8.): f(33.6,z,.16,6.,'liney',0) if not(-38<z<-14 or 12<z<18 or 36<z<48) else None
    for x in (39.4,40.6,41.8) : pass
    for z in (-10.,22.,44.): f(39.,z,.9,2.6,'arrow',90) if 0 else f(38.6,z,2.8,2.1,'arrow',90)
    f(7.6,49.,5.4,2.,'stop',0);f(5.,-52.4,5.4,2.,'stop',180);f(-26.,47.6,3.2,2.4,'arrow',180);f(-7.,-28.,2.6,2.,'arrow',-90);f(-32.6,28.,2.4,1.8,'arrow',90)
    for i in range(7): f(-8.4+i*3.1,41.,.18,4.,'line',0) if 0 else f(9.+i*.9,56.6,.45,2.4,'line',0)
    for x,z in ((21.,-30.),(27.6,-28.),(37.8,-28.4)): f(x,z,2.4,2.4,'A' if 0 else 'num%s'%('07' if x<25 else '12'),0,t=hx('d8a62a'))
    f(35.4,-26.4,5.6,5.6,'A',0);f(-44.6,-10.6,3.6,3.6,'B',0)
    for x0,z0,x1,z1 in ((14.4,-13.6,14.4,-8.),(19.4,-6.6,19.4,16.),(27.8,-6.,27.8,7.)): f((x0+x1)/2,(z0+z1)/2,.14,abs(z1-z0),'liney',0)
    for x in np.arange(-10,45,2.1): f(x,44.4 if 0 else -56.9,.14,2.2,'line',0) if 18<x<30 else None
    M.furnish(HALL,seed=5,dens=.62,skip=tuple(i for i,q in enumerate(M.ops) if q['a'] and q['f']>=0 and M.specs[q['f']] is WDF or q['a'] and (q['w']>=0 and M.specs[q['w']] is IW2)),lampd=8.,lp=3.6,lamp='tube');print('furniture',M.furnish(OFFI,seed=6,dens=.72,lampd=6.,lp=3.,lamp='tube'))
# ---------------------------------------------------------------- parts of this map
def hillsW():
    """hills over the land side, none over the sea"""
    g=hills(176.,238.,26.,7,84,('93a07c','7c8c78')).fin();c=g.V[g.F].mean(1);k=(c[:,0]<50)|(c[:,0]<140)&(c[:,2]<-150);F=g.F[k];u,i=np.unique(F,return_inverse=True);o=G();o.add(g.V[u],g.N[u],g.U[u],i.reshape(-1,3),'gravel',g.T[u]);return o
def cprop(M,x,z,y,a,col,brand):
    """container that is only a thing (on a wagon, a lorry); along z"""
    M.put(('cont6',col,brand),lambda:container(6.06,col,1,brand),mv(x,y,z,ry=R_(a+90)));M.col.append(dict(x=x,z=z,hx=3.03,hz=1.22,a=R_(a+90),y0=y,y1=y+2.59,m=2,f=3))
def lorry(M,x,z,a,c,col,brand):
    """head at -z for a=0; the middle of the load at x,z"""
    A=_A(x,z,a);M.prop('trailer',*A(0,0),a);M.prop('tractor',*A(0,-6.9),a,col=c);M.put(('cont12',col,brand),lambda:container(12.19,col,1,brand,lod=1),mv(x,1.35,z,ry=R_(a+90)));M.col.append(dict(x=x,z=z,hx=6.1,hz=1.22,a=R_(a+90),y0=1.35,y1=3.94,m=2,f=3))
def boatprop(M,x,z,a,s,c): M.prop('boat',x,z,a,seed=s,col=c)
def P_col(M,x,z,h): M.put(('hcol',h),lambda:hcol(h),mv(x,0,z));M.col.append(dict(x=x,z=z,hx=.19,hz=.16,a=0.,y0=0.,y1=h,m=2,f=3))
def bpost(h):
    g=G();g.box(-.05,.05,0,h,-.05,.05,'metal',hx('7a8886'),skip='tb');return g
def kerb():
    g=G();g.box(-.18,.16,0,.26,-2,2,'conc',CON,.03,skip='b');dec(g,'haz',0,.03,3.9,.2,-.184,W,'x',-1)
    for s in (-1,1): uv=atl('haz',rot=1);g.add(np.array([(-.15,.263,s*1+1),(.13,.263,s*1+1),(.13,.263,s*1-1),(-.15,.263,s*1-1)],float),np.tile((0,1.,0),(4,1)),uv,[(0,1,2),(0,2,3)],'atl',W,k=2.)
    return g
def fender():
    g=G()
    for z in (-1.4,0): L=tire(1,.52,.30);g.join(L,mv(.02,-1.05,z,rz=-math.pi/2));[g.tube([(.05,.02,z+q),(.12,-.6,z+q*.8)],.02,'metal',DRK,3) for q in (-.2,.2)]
    return g
def crail():
    g=G()
    for s in (-1,1): g.box(s*.11-.035,s*.11+.035,-.05,.012,-3,3,'metal',STL*.7,skip='bkf')
    g.box(-.035,.035,-.05,.028,-3,3,'metal',GAL*1.1,skip='bkf',k=.4);g.box(-.075,.075,-.05,.004,-3,3,'plain',DRK*.6,skip='bkflr');return g
def srail(L=7.,H=2.6):
    """rail of stairs along z: high end at -z"""
    g=G();n=max(3,round(L/1.2));y=lambda t:H*(1-t)
    for i in range(n+1): t=i/n;z=-L/2+L*t;g.tube([(0,y(t),z),(0,y(t)+1.05,z)],.02,'metal',YEL,5)
    for h in (1.05,.55): g.tube([(0,y(0)+h,-L/2),(0,y(1)+h,L/2)],.021 if h>1 else .015,'metal',YEL,5)
    return g
def hatchm(w,l,h=1.1):
    """ribs round a hatch and the folding covers on it; y=0 is the deck"""
    g=G();c=hx('b8b8b0');cv=hx('4f7a68');n=round(l/1.25)
    for s in (-1,1):
        for i in range(n+1): z=-l/2+l*i/n;z=min(max(z,-l/2+.03),l/2-.03);x=s*w/2;g.add([(x,0,z),(x+s*.30,0,z),(x+s*.12,h-.06,z),(x,h-.06,z)],np.tile((0,0,1.),(4,1)),[(0,0),(.3,0),(.12,h),(0,h)],[(0,1,2),(0,2,3)] if s>0 else [(0,2,1),(0,3,2)],'metal',c);g.add([(x,0,z-.02),(x+s*.30,0,z-.02),(x+s*.12,h-.06,z-.02),(x,h-.06,z-.02)],np.tile((0,0,-1.),(4,1)),[(0,0),(.3,0),(.12,h),(0,h)],[(0,2,1),(0,3,2)] if s>0 else [(0,1,2),(0,2,3)],'metal',c);q=[(x+s*.30,0,z),(x+s*.30,0,z-.02),(x+s*.12,h-.06,z-.02),(x+s*.12,h-.06,z)];g.quad(*(q if s>0 else q[::-1]),'metal',c*1.1)
        g.box(*sorted((s*w/2,s*(w/2+.14))),h-.10,h-.03,-l/2-.14,l/2+.14,'metal',c*1.05);g.box(-w/2,w/2,h-.10,h-.03,*sorted((s*l/2,s*(l/2+.14))),'metal',c*1.05)
        m=round(w/1.4)
        for i in range(1,m): x=-w/2+w*i/m;g.box(x-.012,x+.012,0,h-.08,*sorted((s*l/2,s*(l/2+.16))),'metal',c,skip='b')
    k=max(3,round(l/2.6));p=l/k
    for i in range(k):
        z0,z1=-l/2+p*i+.04,-l/2+p*(i+1)-.04;g.box(-w/2+.04,w/2-.04,h,h+.055,z0,z1,'metal',cv*(.94+.12*(i%2)),.02,skip='b')
        for x in (-w*.36,-w*.12,w*.12,w*.36): g.box(x-.05,x+.05,h+.055,h+.085,z0+.1,z1-.1,'metal',cv*.85,skip='b')
        for s in (-1,1): g.box(*sorted((s*(w/2-.02),s*(w/2+.10))),h-.02,h+.10,(z0+z1)/2-.12,(z0+z1)/2+.12,'metal',YEL*.9,.01)
    return g
def stanch():
    g=G();g.quad((-.06,0,0),(.06,0,0),(.06,.95,-.0),(-.06,.95,0),'metal',WHT*.8,n=(0,0,1.)) if 0 else None;g.add([(0,0,.42),(0,0,0),(0,.95,0)],np.tile((1.,0,0),(3,1)),[(0,0),(.42,0),(.42,.95)],[(0,1,2)],'metal',WHT*.85);g.add([(0,0,.42),(0,0,0),(0,.95,0)],np.tile((-1.,0,0),(3,1)),[(0,0),(.42,0),(.42,.95)],[(0,2,1)],'metal',WHT*.85);return g
def fdeck():
    """raised deck of the bow and the one at the stern"""
    h=hull(104.,15.4,5.55,1.05,2.4,'22324a','7a2f26',0,40,.66,'s_name',1.05,'s_home',.80,0.);g=G();deckplate(g,104.,15.4,7.95,h._half,.80,.992,'metal',hx('8a4a3a'),12);deckplate(g,104.,15.4,5.55,h._half,0.,.10,'metal',hx('8a4a3a'),6);return g
def funnel():
    g=G();g.box(-2.,2.,0,5.4,-1.9,1.9,'metal',hx('2f5d86'),.5);g.box(-2.03,2.03,2.4,3.6,-1.93,1.93,'metal',WHT,.5);[g.lathe([(.32,5.3),(.32,6.6),(.26,6.6),(.26,5.6)],'metal',DRK*1.4,10,c=(x,z)) for x,z in ((-.7,-.5),(.7,-.5),(0,.7))];dec(g,'n_yak',0,2.6,2.6,.8,1.935,hx('2f5d86'));dec(g,'n_yak',0,2.6,2.6,.8,-1.935,hx('2f5d86'),'z',-1);return g
def dcrane():
    """crane of the ship, boom along +x lies low"""
    g=G();c=hx('d8b45a');g.lathe([(1.05,0),(1.05,6.2),(1.35,6.5),(1.35,6.9),(0,6.9)],'metal',WHT,16);g.box(-1.6,1.3,6.9,9.6,-1.3,1.3,'metal',c,.08);g.quad((1.31,7.6,-1.),(1.31,7.6,.2),(1.31,9.1,.2),(1.31,9.1,-1.),'plain',GLS,n=(1.,0,0),k=.9)
    for z in (-.8,.8): bar(g,(1.,7.5,z),(12.4,10.2,z*.5),.35,.6,'metal',c,4)
    for x in (4,8,12): t=(x-1)/11.4;bar(g,(x,7.5+2.7*t,-.8+.4*t),(x,7.5+2.7*t,.8-.4*t),.2,.3,'metal',c)
    g.tube([(-1.,9.6,0),(12.2,10.6,0)],.04,'metal',DRK,4);g.tube([(12.3,10.1,0),(12.3,5.,0)],.03,'metal',DRK,4);g.box(12.,12.6,4.3,5.,-.25,.25,'metal',YEL,.05);return g
def windlass():
    g=G();c=hx('4a6a5c');[g.box(x-.12,x+.12,0,1.3,-.5,.5,'metal',c) for x in (-2.2,-.8,.8,2.2)]
    for x in (-1.5,1.5): L=G();L.lathe([(0,-.6),(.62,-.6),(.62,-.5),(.34,-.48),(.34,.48),(.62,.5),(.62,.6),(0,.6)],'metal',STL,14);g.join(L,mv(x,.85,0,rz=math.pi/2))
    g.box(-.6,.6,0,1.1,-.6,.5,'metal',c*1.1,.05);[g.tube([(x,.9,-.4),(x*1.6,.25,-6.)],.09,'metal',DRK,5) for x in (-1.5,1.5)];return g
def sgate(w=9.,h=2.4):
    """sliding gate of a yard"""
    g=G();c=hx('3f6a8a')
    for y in (.12,h): g.box(-w/2,w/2,y-.05,y+.05,-.05,.05,'metal',c)
    n=int(w/.16)
    for i in range(n+1): x=-w/2+w*i/n;g.box(x-.016,x+.016,.12,h,-.016,.016,'metal',c,skip='tb')
    for x in np.linspace(-w/2,w/2,5): g.box(x-.05,x+.05,.05,h+.05,-.05,.05,'metal',c*.9)
    for x in (-w/2-.3,w/2+.3): g.box(x-.25,x+.25,0,h+.5,-.25,.25,'conc',CON,.03)
    dec(g,'s_port',0,.9,3.4,1.05,.06);return g
def _lines(a,b,near,step,g=1.45,mx=70.):
    """lines close together near the game, far apart away from it"""
    L=list(np.arange(near[0],near[1]+.01,step));d=step
    while L[-1]<b: d=min(d*g,mx);L.append(min(b,L[-1]+d))
    d=step
    while L[0]>a: d=min(d*g,mx);L.insert(0,max(a,L[0]-d))
    return [round(float(q),2) for q in L]
SEA=dict(y=-1.9,X=[45.4,45.9,46.4,46.9,47.6,50.,54.5,59.,61.4,62.2,62.8]+_lines(64.,460.,(64.,68.),2.),Z=_lines(-460.,460.,(-69.,40.),1.75),on=lambda x,z:(x>45.4)&~((x>104)&(x<136)&(z<-84)&(z>-170)))
START=(0.,50.)
SOFT={'big','hoist','truss28'}
def head(M,N): return dict(st=dict(A=[35.4,0.,-26.,8.5],B=[-44.6,0.,-19.,9.5]),sp=dict(T=[[-2,46],[2,45],[7,46.4],[11,46.4],[-1,49.6],[3,50.4],[7.6,51.4],[11.6,51.],[0,54],[20.6,54.4]],CT=[[-10,-51.6],[-6.4,-52.6],[-2,-53],[2,-53.4],[6,-53],[-8.6,-49.2],[-1.6,-47.2],[2.6,-47],[6.4,-50],[10.6,-51.4]]),bz=dict(T=[-12,42,27,58],CT=[-16,-58,14,-46]),sun=LOOK['dir'],sea=-1.9)
LOOK=dict(sun=np.array([1.,.93,.82])*2.30,zen=np.array([.30,.48,.82])*.95,hor=np.array([.80,.86,.92])*.90,gnd=np.array([.30,.33,.36])*.8,amb=np.array([.09,.10,.11]),dir=(.52,.72,.40),lt=(.94,.97,1.))
if __name__=='__main__':
    import time,sys;t=time.time();M=layout();M.build();print('build',round(time.time()-t,2),len(M.panels),M.sol.shape);pre(M);M.dress(3);print('dress',round(time.time()-t,2),'inst',len(M.inst),'charts',len(M.charts));props(M);print('props',round(time.time()-t,2));M.g.fin();n=len(M.g.F);k={}
    for q in M.inst: k[q['k'][:2] if q['k'][0]=='big' else q['k'][0]]=k.get(q['k'][:2] if q['k'][0]=='big' else q['k'][0],0)+len(M.lib[q['k']].F)
    print('arch',n,'props',sum(k.values()),sorted(k.items(),key=lambda x:-x[1])[:30]);import arch;arch.libsave()
