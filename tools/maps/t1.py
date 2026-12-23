from arch import *
A=spec('plaster','e8cfa0',b='brick',dmg=.4);B=spec('plaster','d8b080',b='brick',dmg=.4);F=spec('pave',b='sand');I=spec('plaster','f0e0c8')
M=Map(1);M.zone(-30,-30,30,30,8,A);M.zone(0,-30,30,30,6,B)
M.air(-10,-10,10,10,0,None,F);M.air(-20,-5,-11,5,0,3,F,I,I);M.door(-11,-1,-10,1,0,2.4,F,I,arch=.6);M.solid(-2,-2,2,2,0,1.,A)
M.build();print(len(M.panels))
for p in M.panels: print(p.kind,p.ax,p.sg,p.at,p.w.round(2),p.vs[0],p.vs[-1],p.m.shape,p.open,p.s.l,p.O,p.R)
b=greedy3(M.sol,M.X,M.Y,M.Z);print(len(b),b[:4])
