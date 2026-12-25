import re
def ed(f,subs):
    s=open(f).read()
    for q in subs:
        a,b=q[:2];n=q[2] if len(q)>2 else 1
        assert s.count(a)==n,(f,s.count(a),a[:100]);s=s.replace(a,b)
    open(f,'w').write(s)
# ---- steam out of round puffs
s=open('kitz.py').read();i=s.index('def steam(');j=s.index('def ctower(')
s=s[:i]+'''def steam(R=9.,H=34.,seed=0,sun=(-.58,.46,.52),hot='ffdcb4',cold='8f86a8',lean=(.55,.0,-.35),n=8,wd=.62,grow=(.72,.62)):
    """cloud over a cooling tower or a chimney: round heaps with painted evening light, darker where they meet"""
    import trimesh
    g=G();r=rnd(seed);S=np.array(sun)/np.linalg.norm(sun);a,b=hx(hot),hx(cold);E=[]
    for i in range(n):
        t=i/(n-1);q=R*(grow[0]+grow[1]*t)*(.92+.16*r.random());c=np.array([lean[0]*H*t**1.5,H*t,lean[2]*H*t**1.5]);E.append((c,q,2));m=5 if i>1 else 3;o=r.random()*6.28
        for k in range(m): an=o+k*6.283/m+.5*r.random();d=q*(wd+.24*r.random());s=q*(.40+.24*r.random());E.append((c+np.array([math.cos(an)*d,(r.random()-.32)*q*.75,math.sin(an)*d]),s,2 if s>.48*q else 1))
    for i,(c,q,u) in enumerate(E):
        m=trimesh.creation.icosphere(subdivisions=u,radius=1.);v=np.asarray(m.vertices);w=1+.05*np.sin(v@np.array([3.1,2.3,4.1])+i)+.035*np.sin(v@np.array([-5.3,6.1,4.7])+2*i);V=v*w[:,None]*q*np.array([1.,.92,1.])+c
        D=np.min([np.linalg.norm((V-e)/np.array([1.,.92,1.]),axis=1)/p for j,(e,p,_) in enumerate(E) if j!=i],0);F=np.asarray(m.faces);F=F[(D[F]>.96).any(1)]
        if not len(F): continue
        k=np.clip((D-.98)/.42,0,1);k=k*k*(3-2*k);l=np.clip(v@S*.62+.46,0,1)**1.15*(.35+.65*k);h=np.clip(v[:,1]*.5+.5,0,1);T=(b[None]*(.70+.34*h[:,None])*(1-l[:,None])+a[None]*l[:,None])*(.80+.20*k[:,None]);g.add(V,v,V[:,:2]*.1,F,'plain',T,k=-1.)
    return g
'''+s[j:]
assert "if st: g.join(steam(f(H)*.80,H*.72,seed+4),mv(0,H-2.,0))" in s;s=s.replace("if st: g.join(steam(f(H)*.80,H*.72,seed+4),mv(0,H-2.,0))","if st: g.join(steam(f(H)*.74,H*.74,seed+4),mv(0,H-2.,0))")
open('kitz.py','w').write(s)
# ---- crowns: the inside has the colour of the leaves (the core lies on the picture of gravel here), back of the board of honour
ed('kit6.py',[("def tree6(seed=0,h=6.,crown=2.1): return autt(2,seed,h,crown)",'''def tree6(seed=0,h=6.,crown=2.1):
    import kitf;L=kitf.LEA;kitf.LEA=L[:2]+((L[2][0],np.array([1.30,1.38,.62]),L[2][2]),)+L[3:]
    try: return autt(2,seed,h,crown)
    finally: kitf.LEA=L'''),
 ("g.box(-2.7,2.7,2.86,3.06,-.35,.5,'metal',hx('d8962e'),.03);","g.box(-2.7,2.7,2.86,3.06,-.35,.5,'metal',hx('d8962e'),.03);dec(g,'post1',-1.15,1.0,1.05,1.5,-.066,W,'z',-1);dec(g,'post2',.25,1.0,1.05,1.5,-.066,W,'z',-1);dec(g,'s_kask',1.55,1.25,1.1,.83,-.066,W,'z',-1);")])
# ---- lamps: the shade is dark outside and light inside (it was the other way round)
ed('kitp.py',[("L.lathe([(0,.10),(.05,.10),(.07,.05),(.20,-.05),(.215,-.08)],'metal',c,12);L.lathe([(.20,-.075),(.05,.04),(0,.05)],'plain',hx('e9e4d2'),12)","L.lathe([(.215,-.08),(.20,-.05),(.07,.05),(.05,.10),(0,.10)],'metal',c,12);L.lathe([(0,.045),(.05,.035),(.207,-.078)],'plain',hx('e9e4d2'),12)"),
 ("L.lathe([(0,-dn+.02),(.06,-dn),(.08,-dn-.14),(.25,-dn-.30),(.27,-dn-.34)],'metal',hx('4a5a56'),12);L.lathe([(.26,-dn-.335),(.07,-dn-.15),(0,-dn-.13)],'plain',hx('eae6d8'),12)","L.lathe([(.27,-dn-.34),(.25,-dn-.30),(.08,-dn-.14),(.06,-dn),(0,-dn+.02)],'metal',hx('4a5a56'),12);L.lathe([(0,-dn-.135),(.07,-dn-.155),(.262,-dn-.338)],'plain',hx('eae6d8'),12)")])
ed('atlf.py',[("return text(w,h,'ПРАЦЯ І СТАЛЬ',133,1.5,.8)","return text(w,h,'ПРАЦЯ І СТАЛЬ',133,.92,.8)")])
# ---- signs, light
ed('map6p.py',[("F(19.,-15.6,7.75,'w',dc('slog',8.2,2.4,'e8dcc4'))","F(19.,-17.,7.0,'w',dc('slog',12.6,3.78,'f0e4cc'))"),
 ("big(('chim',i),lambda H=H,R=R,i=i,c=c:chimney(H,R,i,c),x,z)","(big(('chim',i),lambda H=H,R=R,i=i,c=c:chimney(H,R,i,c),x,z),i in (0,2,5,6) and big(('chst',i),lambda R=R,i=i:steam(R*.72,26.,40+i,(-.58,.46,.52),'f0c8a4','7c7490',(.9,0.,-.5),7,.5,(.8,1.35)),x,z,0.,H+.6))"),
 ("from kitr import chimney,pylon\n","from kitr import chimney,pylon\nfrom kitz import steam\n")])
ed('map6q.py',[("M.put(('mimic',4.),lambda:mimic(4.,1.7),mv(-1.86,5.3,17.6 if 0 else 16.2,ry=R_(90)))","M.put(('mimic',2.6),lambda:mimic(2.6,1.7),mv(-1.86,5.3,19.6,ry=R_(90)))"),
 ("('cooler',-1.6,20.2,90,0),('potL',4.1,23.4,0,0)","('cooler',-1.6,23.3,90,0),('potL',4.1,23.4,0,0)"),
 ("('potL',26.6,24.4,0,0),('cooler',41.3,16.2,-90,0)],4.4)","('potL',26.6,24.4,0,0),('cooler',41.3,16.2,-90,0),('desk',32.8,21.8,90,1),('ochair',33.6,21.8,-85,0),('desk',36.6,17.4,-90,0),('ochair',35.8,17.4,95,1),('cabinet',30.9,24.7,180,1),('cabinet',31.8,24.7,180,2),('shelfm',28.6,11.4,0,1),('table7',38.4,13.2,90,0),('ochair',37.4,12.6,90,0),('ochair',37.4,13.9,90,1)],4.4)"),
 ("    _mp.land(M);_mp.windows(M);_mp.roofs(M);foundry(M);mill(M);machine(M);pumps(M);houses(M);store2(M);yards(M);marks6(M)\n","    _mp.land(M);_mp.windows(M);_mp.roofs(M);foundry(M);mill(M);machine(M);pumps(M);houses(M);store2(M);yards(M);marks6(M)\n    M.lamps=[(p,c,q*(1.30 if p[1]>5. else 1.16)) for p,c,q in M.lamps] # nobody likes dark halls\n")])
# ---- rooms: light ceilings, bricks less red, floor of clinker lighter, more light from the sky
ed('map6.py',[("CL1=spec('conc','cfccc4');CL2=spec('conc','d8d5cc',beam='x');CL3=spec('conc','d2cdc2',beam='y');CLM=spec('corr','8f9898')","CL1=spec('plaster','f2efe8');CL2=spec('plaster','f0ece2',beam='x');CL3=spec('conc','ece8de',beam='y');CLM=spec('corr','b4bcbc')"),
 ("IWA=spec('conc','b4aca0',","IWA=spec('conc','cfc8bc',"),("IWB=spec('conc','bcc0ba',","IWB=spec('conc','d0d4ce',"),
 ("TF=dict()","TF=dict(brick=(1.05,1.22,1.24),clink=(1.20,1.24,1.24))"),
 ("zen=np.array([.26,.38,.64])*1.,hor=np.array([.98,.74,.56])*.95,gnd=np.array([.40,.30,.24])*.7,amb=np.array([.12,.105,.10])","zen=np.array([.27,.38,.62])*1.1,hor=np.array([.98,.75,.58])*1.02,gnd=np.array([.42,.33,.27])*.78,amb=np.array([.155,.142,.135])")])
