"""«Завод»: steel works «Іскра» at sunset: foundry with an arc furnace and a casting pit, rolling mill, machine hall, pump station with a tunnel, canteen, scrap yard, cooling towers"""
import themef;themef.use()
from facx import *
from facx import _A
import place
from map6p import pre,SOFT
from map6q import props
DOORS={};CLO='ind'
# ---- walls outside
HA=spec('conc','dcd2c0',st='pan',acc=['4c6a5c','8a5a3a'],bay=6.,pgate=0,pdoor=.12);HB=spec('conc','cfd2cc',st='pan',acc=['3f6078','4c6a5c'],bay=6.,pgate=0,pdoor=.12)
MHB=spec('brick','ecd8ca',st='hal',acc=['4c6a5c'],bay=4.9,pdoor=.1);STB=spec('corr','a9bbc0',st='shed',acc=['b8472a','2f5d86'],pgate=.16,pdoor=.14)
PMB=spec('brick','e2ccbe',st='ind',acc=['2f5d86'],fh=4.6,bay=4.,pgate=0,pdoor=.1);RPB=spec('brick','dcc6ba',st='ind',acc=['8a4a34','4c6a5c'],pgate=.14,pdoor=.12)
DSB=spec('plaster','ead8b2',b='brick',dmg=.72,st='off',acc=['4c6a5c'],pan=1);CNB=spec('glz','ece8dc',st='til',acc=['2f7f86','d8962e','b8482c'],pdoor=.1);LBB=spec('plaster','cfd8d2',b='brick',dmg=.62,st='off',acc=['2f5d86'],pan=1)
GTB=spec('plaster','ecd2a4',b='brick',dmg=.72,st='off',acc=['8a4a34'],pan=1);GRB=spec('brick','d8c0b4',st='ind',pgate=.75,pdoor=0,acc=['8a5a3a','3f6078'],pwin0=0);UPB=spec('plaster','dcd0ba',b='brick',dmg=.5,st='off',acc=['4c6a5c'],pan=1)
CBL=spec('conc','d6d0c4');CBR=spec('brick','d2bcb0');QW=spec('conc','a8a49a');RFB=spec('asph','c2bdb6');RFM=spec('corr','9aa0a2')
FARP=[spec('plaster',c,st='off',fh=3.1,acc=['5a6a72']) for c in ('dcd8cc','cfd2ce','e2d3b8')];FARI=[spec('brick',c,st='hal',acc=['4c6a5c']) for c in ('d8c0b4','c4b0a8')];FARS=[spec('corr',c,st='shed',acc=['4a5a66']) for c in ('b4c0c4','a8b8a8','c8b8a4')];FARC=[spec('conc',c,st='pan',acc=['4c6a5c']) for c in ('d4ccbe','c4c4be')]
# ---- floors
ASP=spec('asph','f6f1ea',b='gravel');ASP2=spec('asph','e2dcd6',b='gravel');SLB=spec('slab','fff8ee',b='asph');GRV=spec('gravel','d8cabc',b='asph');GRR=spec('gravel','b89a86',b='asph');GRS=spec('gravel','8a9468');CLK=spec('clink','ffffff',b='asph');CNF=spec('conc','d2ccc0');CNK=spec('conc','aaa59a');PLT=spec('plate','ffffff');PLTB=spec('metal','5a6468');RIVF=spec('plate','d8ccc0');TLF=spec('glz','c4b498');TLB=spec('glz','a8bcc0');TLD=spec('glz','8fa4a8');WDF=spec('wood','c2a68c');LIN=spec('conc','b8a088')
# ---- rooms
IWA=spec('conc','cfc8bc',st='inn',b='brick',dmg=0.,bands=(1.5,'7a5a4a','4a3a34'));IWB=spec('conc','d0d4ce',st='inn',bands=(1.5,'5f7a7c','3a5054'));IWM=spec('glz','e2e6dc',st='inn',tall=1);IWS=spec('corr','c2ccca');IWP=spec('plaster','dfe4da',b='brick',dmg=.35,bands=(1.35,'7fa09a','4a6a64'));IWO=spec('plaster','ece2cc',b='brick',dmg=.3,bands=(1.2,'8fa8a0','4a6a62'));IWC=spec('glz','f0ece0');IWK=spec('glz','f2f2ec');IWW=spec('glz','d2e2e2');IWR=spec('brick','dccfc6',bands=(1.5,'c9cfc8','6a7a72'),bl='plaster');IWT=spec('conc','a8a498');IWX=spec('metal','6d7f7c');CNS=spec('conc','9a948a');CL1=spec('plaster','f2efe8');CL2=spec('plaster','f0ece2',beam='x');CL3=spec('conc','ece8de',beam='y');CLM=spec('corr','b4bcbc')
TF=dict(brick=(1.05,1.22,1.24),clink=(1.20,1.24,1.24))
def near_of(M):
    B=np.array([q['b'] for q in M.play])
    def near(p):
        a=p.O+p.R*p.us[0]+(p.Up*p.vs[0] if p.kind!='w' else 0);b=p.O+p.R*p.us[-1]+(p.Up*p.vs[-1] if p.kind!='w' else 0);x0,x1=sorted((a[0],b[0]));z0,z1=sorted((a[2],b[2]));d=np.hypot(np.maximum(np.maximum(B[:,0]-x1,x0-B[:,2]),0),np.maximum(np.maximum(B[:,1]-z1,z0-B[:,3]),0)).min();return 1-d/9.
    return near
WIN=[];ROOF=[]
_B,_R,_G,_Y,_S,_O='3f6078','7c3c34','4c6a58','a07c30','68727a','8a6a4a'
def layout():
    M=Map(41,base=-4.);Z=M.zone;A=M.air;S=M.solid;DOORS.clear();WIN.clear();ROOF.clear();late=[]
    def D(x0,z0,x1,z1,y,h,fl=CNF,wl=None,**k): k.setdefault('fr',3);return M.door(x0,z0,x1,z1,y,h,fl,wl,**k)
    def DW(x0,z0,x1,z1,y,h,c=_S,v=0,st=0,k='S',fl=CNF,**kw): kw.setdefault('fr',3);M.door(x0,z0,x1,z1,y,h,fl,None,**kw);DOORS[len(M.arches)-1]=dict(k=k,c=c,v=v,st=st)
    def WN(x0,z0,x1,z1,y,h,fr=0,gl=1,lit=0): M.door(x0,z0,x1,z1,y,h,CNF,None,arch=0.,pt=0.,win=1,fr=fr);WIN.append((x0,z0,x1,z1,y,h,gl,lit))
    def ST(x0,z0,x1,z1,y0,y1,ax,fl=PLT,sd=PLTB,steps=1,wall=1,bot=None):
        """stairs; what is under their high end is filled"""
        k={} if bot is None else dict(bot=bot);M.ramp(x0,z0,x1,z1,y0,y1,ax,fl,steps=steps,side=sd,**k)
        if not wall: return
        lo,hi=min(y0,y1),max(y0,y1);a,b=(x0,x1) if ax=='x' else (z0,z1);g=(hi-lo)/(b-a);d=round(1./g,2)
        for u,v,t in ((.06,d,hi-1.1),(0,.06,hi-.35)): p,q=(a+u,a+v) if y0>y1 else (b-v,b-u);S(*((p,z0,q,z1) if ax=='x' else (x0,p,x1,q)),lo,t,sd)
    def low(x0,z0,x1,z1,y=0.,h=.7,w=CNS,t=CNF): S(x0,z0,x1,z1,y,y+h,w,t)
    def room(x0,z0,x1,z1,y,h,w,fl,cl,t=.2,**k): S(x0,z0,x1,z1,y,y+h,w,RFM);A(x0+t,z0+t,x1-t,z1-t,y,y+h-.2,fl,w,cl,**k)
    # ================================================================ ground, what stands round the works
    Z(-200,-200,200,200,0,QW,ASP)
    for q in ((-108,-34,-72,12,13.,FARC[0]),(-104,-66,-70,-42,10.,FARI[0]),(66,-40,110,-6,12.,FARC[1]),(64,2,96,34,9.,FARS[0]),(100,6,128,40,14.,FARI[1]),(66,42,92,64,7.6,FARS[2]),(-62,-94,-34,-70,11.,FARI[1]),(34,-92,70,-70,9.,FARS[1]),(74,-66,108,-46,8.,FARI[0]),(-130,-30,-112,20,9.,FARS[2]),(-90,20,-70,44,7.,FARI[1]),(-92,50,-70,78,6.,FARS[0]),(-60,70,-42,84,6.,FARI[0])): Z(*q[:5],q[5],RFB)
    Z(-26,-74,26,-61,7.6,UPB,RFB)
    # ================================================================ foundry, place A
    Z(-56,-32,-19,6,15.,HA,RFM);A(-55,-31,-20,5,0,14.2,CLK,IWA,CLM,tag='A')
    for x in (-49.,-37.4,-26.): A(x-1.6,-26,x+1.6,0,14.2,None,None,CL1,fill=0);ROOF.append((x,-13.,26.,15.))
    S(-55,-31,-38,-23.4,0,1.5,CNS,PLT);S(-55,-23.4,-43.6,-18.6,0,1.5,CNS,PLT);S(-55,-18.6,-38,-12,0,1.5,CNS,PLT)
    M.ramp(-54.6,-12,-51.4,-8.8,1.5,0.,'z',CNF,side=CNS);M.ramp(-38,-17.6,-34.8,-14.4,1.5,0.,'x',CNF,side=CNS)
    room(-55,-31,-47.4,-26.2,1.5,3.1,IWX,PLT,CLM);D(-49.8,-26.4,-48.2,-26.2,1.5,2.2,PLT,fr=0);WN(-54.2,-26.4,-50.8,-26.2,2.5,1.4);WN(-47.6,-30.2,-47.4,-27.2,2.5,1.4)
    ST(-42.9,-31,-38,-29.2,1.5,4.4,'x');S(-38,-31,-20,-29,4.2,4.4,PLTB,PLT,PLTB)
    S(-22,-29,-20,-8.4,4.2,4.4,PLTB,PLT,PLTB);ST(-22,-8.4,-20,-1,4.4,0.,'z')
    A(-33,-30,-25,-22,-2.5,0,CNK,CNS,None,tag='pit',bare=1);M.ramp(-33,-23.6,-28.6,-22,0.,-2.5,'x',CNF,steps=1,side=CNS)
    D(-37,-32,-33.4,-31,0,3.6,CNF);DW(-24,-32,-22.4,-31,0,2.4,_B,0,1);D(-20,-14,-19,-9,0,4.05,CNF);DW(-20,1.4,-19,3.2,0,2.4,_G,3);D(-46,5,-41,6,0,4.6,CNF);DW(-26,5,-24.2,6,0,2.4,_R,0,1)
    D(-20,-21,-19,-19.2,4.4,2.4,PLT);D(-33.4,-32,-31.6,-31,4.4,2.4,PLT)
    late.append(lambda:(S(-34,-36,-31,-32,4.12,4.4,PLTB,PLT,PLTB),S(-34,-36,-33.88,-32,4.4,5.4,PLTB),S(-31.12,-36,-31,-32,4.4,5.4,PLTB)))
    # ================================================================ rolling mill, place B
    Z(19,-32,56,6,13.4,HB,RFM);A(20,-31,55,5,0,12.4,SLB,IWB,CLM,tag='B')
    for x in (26.,37.5,49.): A(x-1.6,-26,x+1.6,0,12.4,None,None,CL1,fill=0);ROOF.append((x,-13.,26.,13.4))
    S(20,-31,22.2,-17.6,4.2,4.4,PLTB,PLT,PLTB);ST(20,-17.6,22.2,-10.2,4.4,0.,'z')
    S(50,-31,55,-14,4.2,4.4,PLTB,PLT,PLTB);S(53,-14,55,5,4.2,4.4,PLTB,PLT,PLTB);S(49.4,2.4,53,5,4.2,4.4,PLTB,PLT,PLTB);ST(50.2,-14,52.4,-6.6,4.4,0.,'z')
    S(50.2,-20.6,55,-15.4,4.4,7.4,IWX,RFM);A(50.4,-20.4,54.8,-15.6,4.4,7.2,PLT,IWX,CLM);D(50.2,-19,50.4,-17.4,4.4,2.2,PLT,fr=0) if 0 else None;D(51.,-20.6,52.6,-20.4,4.4,2.2,PLT,fr=0);D(53.1,-15.6,54.7,-15.4,4.4,2.2,PLT,fr=0);WN(50.2,-19.6,50.4,-16.4,5.4,1.4);WN(50.8,-15.6,52.6,-15.4,5.4,1.4)
    # bridge over the line of rolls
    ST(37,-24.6,39.2,-21.8,0.,1.3,'z',PLT,PLTB,1,0);S(37,-21.8,39.2,-18.2,0,1.3,PLTB,PLT);ST(37,-18.2,39.2,-15.4,1.3,0.,'z',PLT,PLTB,1,0)
    D(19,-6,20,-1,0,4.05,CNF);DW(19,-25,20,-23.2,0,2.4,_G,0,1);D(19,-21,20,-19.2,4.4,2.4,PLT);DW(23.4,-32,25.2,-31,0,2.4,_B,0,1);D(38,-32,42,-31,0,3.6,CNF);DW(28.4,5,30.2,6,0,2.4,_R,3,1);D(44,5,48,6,0,4.05,CNF);D(50.6,5,52.4,6,4.4,2.4,PLT);D(51.4,-32,53.2,-31,4.4,2.4,PLT)
    late.append(lambda:(S(50.8,-36,53.8,-32,4.12,4.4,PLTB,PLT,PLTB),S(50.8,-36,50.92,-32,4.4,5.4,PLTB),S(53.68,-36,53.8,-32,4.4,5.4,PLTB),S(50.,6,53.,10,4.12,4.4,PLTB,PLT,PLTB),S(50.,6,50.12,10,4.4,5.4,PLTB),S(52.88,6,53.,10,4.4,5.4,PLTB)))
    # ================================================================ middle yard, pipe bridge
    A(-19,-32,19,6,0,None,ASP);A(-28,6,25,12,0,None,ASP);A(-19,-13.4,19,-9.6,0,None,GRV);A(-15.6,-5.4,19,-1.6,0,None,GRV)
    S(-19,-21.4,19,-18.8,4.12,4.4,PLTB,PLT,PLTB);S(2,-23.6,4,-21.4,4.2,4.4,PLTB,PLT,PLTB);ST(4,-23.6,11.4,-21.4,4.4,0.,'x')
    late.append(lambda:(S(-28.4,6,-28,12,0,3.4,CBL),DW(-28.4,8.,-28,9.8,0,2.4,_G,0,fr=0)))
    A(25,6,56,10,0,None,ASP2);S(56,6,56.4,10,0,3.4,CBL)
    # ================================================================ pump station, cellar, tunnel to the foundry, the mill and the house in the middle
    Z(-12,-43,12,-32,5.4,PMB,RFB);A(-11,-42,11,-33,0,4.7,TLD,IWP,CL2,tag='pump')
    D(1.6,-43,4.2,-42,0,2.7);DW(-12,-36.4,-11,-34.6,0,2.4,_B,0,1);DW(11,-41.2,12,-39.4,0,2.4,_B);D(5.,-33,7.8,-32,0,2.8);WN(-7.,-33,-4.6,-32,1.4,1.6,gl=2);WN(-1.6,-33,.8,-32,1.4,1.6,gl=2)
    A(-10.,-40.9,-7.8,-36.6,-2.5,0,CNF,IWT,None,tag='can',bare=1);M.ramp(-10.,-40.9,-7.8,-36.6,0.,-2.5,'z',CNF,steps=1,side=CNS)
    A(-10.,-36.6,2.,-33.4,-2.5,-.3,CNF,IWT,CL1,tag='cel',bare=1);A(-1.5,-33.4,1.5,14.4,-2.5,-.3,CNF,IWT,CL1,tag='tun',bare=1);A(-3.4,-30.2,3.4,-24.2,-2.5,-.3,CNF,IWT,CL1,tag='tun',bare=1)
    A(-25,-27.4,-3.4,-25,-2.5,-.3,CNF,IWT,CL1,tag='tun',bare=1);A(3.4,-29.6,24.4,-27.4,-2.5,-.3,CNF,IWT,CL1,tag='tun',bare=1)
    A(24.4,-29.6,28.7,-27.4,-2.5,0,CNF,IWT,None,tag='can',bare=1);M.ramp(24.4,-29.6,28.7,-27.4,-2.5,0.,'x',CNF,steps=1,side=CNS)
    # ================================================================ house of the dispatcher
    Z(-8,12,8,25,9.2,DSB,RFB);A(-7,13,7,24,0,4.,LIN,IWO,CL1,tag='dsp');A(-7,13,7,24,4.4,8.4,LIN,IWO,CL1,tag='dsp2')
    A(4.8,14.4,7,24,0,8.4,LIN,IWO,CL1,tag='st',bare=1);ST(4.8,14.4,7,21.8,4.4,0.,'z',CNF,IWO);S(4.8,13,7,14.4,4.,4.4,CL1,LIN,CL1)
    S(-2.2,13,-2.,24,0,4.,IWO);S(2.4,13,2.6,24,0,4.,IWO);D(-2.2,20.2,-2.,21.9,0,2.3,LIN,fr=0);D(2.4,20.2,2.6,21.9,0,2.3,LIN,fr=0)
    S(-1.6,13,-1.2,19,0,.95,IWO,CNF) if 0 else None
    A(-1.2,14.4,1.2,18.8,-2.5,0,CNF,IWT,None,tag='can',bare=1);M.ramp(-1.2,14.4,1.2,18.8,-2.5,0.,'z',CNF,steps=1,side=CNS)
    S(-2.,18.2,-1.86,24,4.4,8.4,IWO);D(-2.,21.,-1.86,22.6,4.4,2.3,LIN,fr=0)
    DW(-.9,24,.9,25,0,2.5,_G,3,1);DW(7,22,8,23.8,0,2.4,_G,3,1);DW(-6.,12,-4.2,13,0,2.4,_G,3,1) if 0 else DW(3.,12,4.7,13,0,2.4,_G,3,1)
    for x in (-5.8,-2.2,1.4): WN(x,12,x+1.9,13,5.3,1.5,gl=2)
    WN(7,16.4,8,18.3,5.3,1.5,gl=2) if 0 else None;WN(-5.6,24,-3.7,25,5.3,1.5,gl=2);WN(.6,24,2.5,25,5.3,1.5,gl=2);WN(-8,14.4,-7,16.2,5.3,1.5,gl=2);WN(-6.,24,-3.6,25,1.0,1.7,gl=2);WN(-6.2,12,-3.8,13,1.0,1.7,gl=2)
    D(-8,21.4,-7,23.2,4.4,2.4,LIN);late.append(lambda:(S(-10.,21.2,-8,23.6,4.2,4.4,PLTB,PLT,PLTB),ST(-10.,13.8,-8,21.2,0.,4.4,'z')))
    # ================================================================ repair shop
    Z(-28,12,-13,36.6,8.6,RPB,RFB);A(-27,13,-14,35.6,0,7.8,CLK,IWR,CLM,tag='rep');S(-27,28.2,-14,35.6,4.2,4.4,CL3,CNF,CL3);ST(-27,20.8,-25,28.2,0.,4.4,'z')
    A(-22.4,16,-18.6,24,7.8,None,None,CL1,fill=0);ROOF.append((-20.5,20.,8.,8.6))
    D(-24.6,12,-21.2,13,0,3.4);D(-14,24.6,-13,27.4,0,3.);D(-28,15.4,-27,18.6,0,3.3);DW(-18.4,35.6,-16.4,36.6,0,2.5,_R,0,1);WN(-28,31.4,-27,33.4,5.3,1.5,gl=2);WN(-14,31.4,-13,33.4,5.3,1.5,gl=2);WN(-23.,35.6,-21.,36.6,5.3,1.5,gl=2)
    # ================================================================ scrap yard, yards of the west side
    A(-55,6,-28,38,0,None,GRR);S(-55.4,6,-55,58,0,3.4,CBL);S(-55,38,-45.8,38.4,0,3.4,CBL);S(-41.2,38,-33.4,38.4,0,3.4,CBL);S(-30.2,38,-28,38.4,0,3.4,CBL)
    A(-55,38.4,-26.4,58,0,None,ASP2);A(-45.8,38,-41.2,38.4,0,None,GRR);A(-33.4,38,-30.2,38.4,0,None,ASP2);S(-55.4,58,-26,58.4,0,3.4,CBL)
    # ================================================================ lanes and yards in the middle of the south
    A(-13,12,-8,36.6,0,None,ASP2);A(-8,25,8,36.6,0,None,SLB);A(8,12,25,15,0,None,ASP);A(8,15,12.6,28,0,None,ASP);A(21.4,15,25,28,0,None,ASP);A(8,28,25,41,0,None,ASP);A(-28,36.6,25,41,0,None,ASP);S(-28.4,36.6,-28,41,0,3.4,CBL);DW(-28.4,38.7,-28,40.4,0,2.4,_G,0,1,fr=0)
    # laboratory in the middle of the east street
    Z(12.6,15,21.4,28,4.9,LBB,RFB);A(13.5,15.9,20.5,27.1,0,4.,TLF,IWK,CL1,tag='lab');S(13.5,21.4,20.5,21.6,0,4.,IWK);D(19.,21.4,20.4,21.6,0,2.3,TLF,fr=0);DW(12.6,17.,13.5,18.8,0,2.4,_B,3,1);DW(20.5,24.,21.4,25.8,0,2.4,_B,3,1);WN(15.2,15,18.8,15.9,1.1,1.7,gl=2);WN(15.2,27.1,18.8,28,1.1,1.7,gl=2)
    # ================================================================ canteen, kitchen, changing rooms, showers, rooms above
    Z(25,10,56,40,8.8,CNB,RFB);A(26,11,43,25,0,4.,TLF,IWC,CL2,tag='can1');A(43.6,11,55,21,0,4.,TLF,IWK,CL1,tag='kit');A(43.6,21.6,55,25,0,4.,TLF,IWC,CL1,tag='sto');A(26,25.6,46.2,28,0,4.,TLF,IWC,CL1,tag='cor');A(26,28.6,40,39,0,4.,TLF,IWW,CL1,tag='chg');A(40.6,28.6,55,39,0,4.,TLB,IWW,CL1,tag='shw');S(48.1,31.,48.3,37.,0,2.1,IWW)
    A(46.2,25.6,55,28,0,8.,TLF,IWC,CL1,tag='st',bare=1);ST(46.2,25.6,53.6,28,0.,4.4,'x',CNF,IWC);S(53.6,25.6,55,28,4.,4.4,CL1,TLF,CL1);S(46.2,25.6,53.54,28,0,0,IWC) if 0 else None
    A(26,11,55,25,4.4,8.,LIN,IWO,CL1,tag='of1');A(26,25.6,46.2,28,4.4,8.,LIN,IWO,CL1,tag='cor2',bare=1);A(26,28.6,46,39,4.4,8.,WDF,IWO,CL1,tag='of2');S(41.6,11,41.8,25,4.4,8.,IWO);D(41.6,20.6,41.8,22.4,4.4,2.3,LIN,fr=0)
    D(53.6,25,55,25.6,4.4,2.4,LIN,fr=0);D(28.,25,29.8,25.6,4.4,2.4,LIN);D(33.,28,35.,28.6,4.4,2.4,LIN);D(50.6,10,52.4,11,4.4,2.4,PLT)
    D(25,13.4,26,16.2,0,2.8);DW(33,10,35,11,0,2.5,_G,3,1);D(46,10,48.6,11,0,2.8);D(30,25,32,25.6,0,2.4);D(39.4,25,41.2,25.6,0,2.4);D(35,28,36.8,28.6,0,2.4);D(42.6,28,44.4,28.6,0,2.4);D(40,33.4,40.6,35.2,0,2.3);D(43,12.6,43.6,14.4,0,2.4);WN(43,16.4,43.6,20.2,1.05,1.3,gl=0);D(47,21,48.8,21.6,0,2.3);D(43,22.4,43.6,24.2,0,2.3)
    D(25,25.8,26,27.8,0,2.5);D(30.6,39,33.,40,0,2.7);DW(46.4,39,48.2,40,0,2.4,_G,3)
    for x in (28.,36.8): WN(x,39,x+2.2,40,5.3,1.6,gl=2)
    for z in (13.,20.6,31.): WN(25,z,26,z+2.2,5.3,1.6,gl=2)
    WN(37.,10,39.2,11,5.3,1.6,gl=2);WN(44.6,10,46.8,11,5.3,1.6,gl=2)
    # ================================================================ gate house, garage, lorry gate
    Z(-9,41,9,48.6,7.8,GTB,RFB);A(-8,42,8,47.6,0,4.,TLF,IWO,CL1,tag='gat');D(-3.4,47.6,-1.,48.6,0,2.7);D(1.4,47.6,3.8,48.6,0,2.7);D(-6.2,41,-3.8,42,0,2.6);D(3.4,41,5.8,42,0,2.6)
    Z(-26,41,-9,48,5.6,GRB,RFB);A(-25,42,-10,47,0,4.7,CNF,IWR,CL2,tag='gar');D(-22.4,47,-18.8,48,0,3.5);D(-15.2,41,-11.6,42,0,3.5)
    A(9,41,25,48,0,None,ASP);S(9,47.6,12,48,0,3.4,CBL);S(18.6,47.6,26.4,48,0,3.4,CBL);S(25,41,25.4,43.2,0,3.4,CBL);S(25,46,25.4,47.6,0,3.4,CBL);A(25,43.2,26.4,46,0,None,ASP)
    # ================================================================ square of the attackers, yard with trees
    A(-26,48,26,62,0,None,ASP);S(-26.4,48,-26,52,0,3.4,CBL);S(-26.4,55.4,-26,62,0,3.4,CBL);S(26,48,26.4,52,0,3.4,CBL);S(26,55.4,26.4,62,0,3.4,CBL);A(-26.4,52,-26,55.4,0,None,ASP);A(26,52,26.4,55.4,0,None,ASP);S(-26.4,62,26.4,62.4,0,3.4,CBR)
    A(25.4,40,55,58,0,None,SLB);S(55,40,55.4,58,0,3.4,CBL);S(26.4,58,55.4,58.4,0,3.4,CBL)
    for q in ((36.,43.,44.,50.),(35.,53.,53.4,56.6),(49.4,43.6,54.,48.),(28.6,53.4,33.,57.),(29.8,43.6,33.6,47.4)): S(*q,0,.16,CNS,GRS)
    # ================================================================ north: lanes, machine hall, store, yard of the defenders
    A(-56,-36,-20,-32,0,None,ASP2);S(-56.4,-36,-56,-32,0,3.4,CBL);A(20,-36,56,-32,0,None,ASP2);S(56,-36,56.4,-32,0,3.4,CBL)
    Z(-56,-58,-20,-36,12.6,MHB,RFB);A(-55,-57,-21,-37,0,11.6,TLB,IWM,CLM,tag='mach');A(-47,-52,-29,-48.4,11.6,None,None,CL1,fill=0);ROOF.append((-38.,-50.2,-18.,12.6))
    S(-55,-39.6,-31,-37,4.2,4.4,PLTB,PLT,PLTB);ST(-31,-39.4,-23.6,-37,4.4,0.,'x');S(-55,-39.6,-45.4,-37,4.4,7.4,IWX,RFM);A(-54.8,-39.4,-45.6,-37,4.4,7.2,PLT,IWX,CLM);D(-45.6,-38.9,-45.4,-37.3,4.4,2.2,PLT,fr=0);WN(-54.,-39.6,-51.,-39.4,5.4,1.4);WN(-49.6,-39.6,-46.6,-39.4,5.4,1.4)
    D(-21,-50.6,-20,-47.,0,3.6);D(-46.4,-37,-43.8,-36,0,2.8);DW(-23.2,-37,-21.5,-36,0,2.4,_B,0,1);D(-33.4,-37,-31.6,-36,4.4,2.4,PLT)
    Z(20,-58,56,-36,10.4,STB,RFM);A(21,-57,55,-37,0,9.4,CNF,IWS,CLM,tag='sto2');A(30,-50,46,-46.4,9.4,None,None,CL1,fill=0);ROOF.append((38.,-48.2,-16.,10.4))
    S(21,-57,39,-51.6,0,1.1,CBL,CNF);M.ramp(39,-56.6,42.4,-53.4,1.1,0.,'x',CNF,side=CNS);M.ramp(26,-51.6,29.4,-48.6,1.1,0.,'z',CNF,side=CNS)
    S(50,-46,55,-37,4.2,4.4,PLTB,PLT,PLTB);ST(52.8,-53.4,55,-46,0.,4.4,'z')
    D(20,-50.6,21,-47.,0,3.6);D(38.6,-37,42.2,-36,0,3.5);DW(27,-37,28.8,-36,0,2.4,_R,0,1);D(51.4,-37,53.2,-36,4.4,2.4,PLT)
    A(-20,-61,20,-43,0,None,ASP);A(-20,-43,-12,-32,0,None,ASP2);A(12,-43,20,-32,0,None,ASP2);S(-20.4,-61,-20,-58,0,3.4,CBL);S(20,-61,20.4,-58,0,3.4,CBL)
    [q() for q in late]
    M.play=[q for q in M.ops if q['a'] and q['y1']>=SKY and not (q['f']<0)];M.near=near_of(M);M.far=lambda p:p.kind=='w' and M.near(p)<-3
    return M
START=(3.,56.)
def head(M,N): return dict(st=dict(A=[-33.,0.,-12.,8.5],B=[36.,0.,-6.,8.5]),sp=dict(T=[[-8.,53.6],[-4.,55.],[0.,54.],[4.,55.2],[8.,53.8],[-10.,57.],[-5.,58.2],[0.,57.4],[5.,58.4],[10.,57.]],CT=[[-8.,-50.],[-4.,-48.8],[0.,-50.],[4.,-48.8],[8.,-50.],[-10.,-54.],[-5.,-54.8],[0.,-54.],[5.,-54.8],[10.,-54.]]),bz=dict(T=[-26,48,26,62],CT=[-20,-61,20,-43]),sun=LOOK['dir'])
LOOK=dict(sun=np.array([1.,.72,.44])*3.0,zen=np.array([.27,.38,.62])*1.1,hor=np.array([.98,.75,.58])*1.02,gnd=np.array([.42,.33,.27])*.78,amb=np.array([.155,.142,.135]),dir=(-.58,.46,.52),lt=(1.,.78,.52))
if __name__=='__main__':
    import time;t=time.time();M=layout();M.build();print('build',round(time.time()-t,2),len(M.panels),M.sol.shape,'arches',len(M.arches));pre(M);M.dress(3);print('dress',round(time.time()-t,2),'inst',len(M.inst),'charts',len(M.charts));props(M);print('props',round(time.time()-t,2));M.g.fin();import arch;arch.libsave()
