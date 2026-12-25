import re
f='map6.py';s=open(f).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# platforms and fences that stand in yards come after all yards
sub("    M=Map(41,base=-4.);Z=M.zone;A=M.air;S=M.solid;DOORS.clear();WIN.clear();ROOF.clear()\n","    M=Map(41,base=-4.);Z=M.zone;A=M.air;S=M.solid;DOORS.clear();WIN.clear();ROOF.clear();late=[]\n")
sub("    S(-34,-36,-31,-32,4.12,4.4,PLTB,PLT,PLTB);S(-34,-36,-33.88,-32,4.4,5.4,PLTB);S(-31.12,-36,-31,-32,4.4,5.4,PLTB)\n","    late.append(lambda:(S(-34,-36,-31,-32,4.12,4.4,PLTB,PLT,PLTB),S(-34,-36,-33.88,-32,4.4,5.4,PLTB),S(-31.12,-36,-31,-32,4.4,5.4,PLTB)))\n")
sub("    S(50.8,-36,53.8,-32,4.12,4.4,PLTB,PLT,PLTB);S(50.8,-36,50.92,-32,4.4,5.4,PLTB);S(53.68,-36,53.8,-32,4.4,5.4,PLTB);S(50.,6,53.,10,4.12,4.4,PLTB,PLT,PLTB);S(50.,6,50.12,10,4.4,5.4,PLTB);S(52.88,6,53.,10,4.4,5.4,PLTB)\n",
"    late.append(lambda:(S(50.8,-36,53.8,-32,4.12,4.4,PLTB,PLT,PLTB),S(50.8,-36,50.92,-32,4.4,5.4,PLTB),S(53.68,-36,53.8,-32,4.4,5.4,PLTB),S(50.,6,53.,10,4.12,4.4,PLTB,PLT,PLTB),S(50.,6,50.12,10,4.4,5.4,PLTB),S(52.88,6,53.,10,4.4,5.4,PLTB)))\n")
sub("    S(-28.4,6,-28,12,0,3.4,CBL);DW(-28.4,8.,-28,9.8,0,2.4,_G,0,fr=0)\n","    late.append(lambda:(S(-28.4,6,-28,12,0,3.4,CBL),DW(-28.4,8.,-28,9.8,0,2.4,_G,0,fr=0)))\n")
sub("D(-8,21.4,-7,23.2,4.4,2.4,LIN);S(-10.,21.2,-8,23.6,4.2,4.4,PLTB,PLT,PLTB);ST(-10.,13.8,-8,21.2,0.,4.4,'z')\n","D(-8,21.4,-7,23.2,4.4,2.4,LIN);late.append(lambda:(S(-10.,21.2,-8,23.6,4.2,4.4,PLTB,PLT,PLTB),ST(-10.,13.8,-8,21.2,0.,4.4,'z')))\n")
sub("    M.play=[q for q in M.ops if q['a']","    [q() for q in late]\n    M.play=[q for q in M.ops if q['a']")
# landing of the stair in the dispatcher's house: 1.4 m
sub("A(4.8,14,7,24,0,8.4,LIN,IWO,CL1,tag='st',bare=1);ST(4.8,14,7,21.4,4.4,0.,'z',CNF,IWO);S(4.8,13,7,14,4.,4.4,CL1,LIN,CL1)","A(4.8,14.4,7,24,0,8.4,LIN,IWO,CL1,tag='st',bare=1);ST(4.8,14.4,7,21.8,4.4,0.,'z',CNF,IWO);S(4.8,13,7,14.4,4.,4.4,CL1,LIN,CL1)")
# laboratory: door aside from the line between the two windows
sub("D(16.2,21.4,17.9,21.6,0,2.3,TLF,fr=0);DW(12.6,17.","D(19.,21.4,20.4,21.6,0,2.3,TLF,fr=0);DW(12.6,17.")
open(f,'w').write(s)
f='map6q.py';s=open(f).read()
sub("def T(M,L,y=None):\n    for q in L:\n        o=dict(q[5]) if len(q)>5 else {};o.setdefault('y',y);","def T(M,L,y=0.):\n    for q in L:\n        o=dict(q[5]) if len(q)>5 else {};o.setdefault('y',y);")
n=s.count("P=M.prop");s=s.replace("P=M.prop","P=_P(M)");print('P',n)
sub("def rl(M,x0,z0,x1,z1,y,e=1,kick=1):","_P=lambda M:lambda k,x,z,ry=0,**o:M.prop(k,x,z,ry,**{'y':0.,**o}) # on the ground, not on the floor of the tunnel below it\ndef rl(M,x0,z0,x1,z1,y,e=1,kick=1):")
sub("rl(M,4.72,14.05,4.72,23.95,4.4);sr(M,4.74,14.,4.74,21.4,4.4,0.)","rl(M,4.72,14.45,4.72,23.95,4.4);sr(M,4.74,14.4,4.74,21.8,4.4,0.)")
# wagons in front of the gates of the halls
sub("P('torp6',-7.6,-11.5,90,seed=0);P('loco6',4.4,-11.5,90,seed=0);P('hopw6',-8.4,-3.5,90,seed=0);P('ingw6',9.,-3.5,90,seed=0)","P('torp6',-11.6,-11.5,90,seed=0);P('loco6',4.4,-11.5,90,seed=0);P('hopw6',12.4,-3.5,90,seed=0);P('ingw6',-7.4,-3.5,90,seed=0)")
sub("P('monum',-18.6,54.2,0)","P('monum',-20.,53.7,90)")
# things in front of doors
sub("('barrel',-10.6,46.5,0,0,dict(col='8a3a2a')),('barrel',-11.3,46.6,0,0,dict(col='3a6a8a'))","('barrel',-10.5,44.4,0,0,dict(col='8a3a2a')),('barrel',-10.5,45.2,0,0,dict(col='3a6a8a'))")
sub("('gazv',30.2,11.5,0,0)","('gazv',28.7,11.5,0,0)");sub("('gazv',29.1,11.5,0,1)","('gazv',27.7,11.5,0,1)")
sub("T(M,[('dumpster',-52.4,-33.2,0,0),","T(M,[('dumpster',-54.9,-33.6,90,0),");sub("('cblock',-54.6,-34.6 if 0 else -35.2,4,0)","('cblock',-51.4,-35.3,4,0)")
sub("('swcab4',-38.6,-37.36,180,1)","('swcab4',-37.,-37.36,180,1)")
open(f,'w').write(s)
f='map6p.py';s=open(f).read()
sub("    F(5.9,48.6,5.0,'s',lambda s,p,u,v:","    rv=lambda w,h:(lambda s,p,u,v:p.det.append((u-w/2,u+w/2,v-.1,v+h))) # nothing by chance behind these\n    for x,z,y,sd,w,h in ((-28.,24.3,.1,'w',5.4,3.6),(-27.,24.3,.1,'e',5.4,3.6),(-55.,-52.6,.1,'e',4.6,2.4),(-55.,-47.4,.1,'e',4.6,2.4),(-37.,-37.,.1,'n',3.4,2.4),(-20.,-18.6,.1,'w',2.6,2.2)): F(x,z,y,sd,rv(w,h))\n    F(5.9,48.6,5.0,'s',lambda s,p,u,v:")
open(f,'w').write(s)
