"""surfaces that poked through each other: the builders (same number of corners as before)"""
import re
def sub(f,a,b,n=1):
    s=open(f).read();assert s.count(a)==n,(f,s.count(a),a[:70]);open(f,'w').write(s.replace(a,b))
sub('kitf.py',"e=.10*math.sin(math.pi*v)*(L/6.)","e=.10*math.sin(math.pi*v)*min(L/6.,1.)")
# awning: the rods run beside the cloth; post = place of the stall's post where the strut starts
sub('kit1.py',"def awning(w=3.,d=1.5,drop=.55,c1='b5452f',c2='efe3c6',seed=0,stripe=.25,fr=.22):","def awning(w=3.,d=1.5,drop=.55,c1='b5452f',c2='efe3c6',seed=0,stripe=.25,fr=.22,post=None):")
sub('kit1.py',"for s in (-1,1): X=s*(w/2-.02);g.tube([(X,-.02,0),(X,-drop-.02,d)],.018,'metal',IRON,5);g.tube([(X,-drop-.35,0),(X,-drop*.62-.04,d*.62)],.014,'metal',IRON,4)","for s in (-1,1): X=s*(w/2+.022);g.tube([(X,-.02,0),(X,-drop-.02,d)],.018,'metal',IRON,5);g.tube([(X,-drop-.35,0) if post is None else (s*post[0],post[1],post[2]),(X,-drop*.62-.04,d*.62)],.014,'metal',IRON,4)")
sub('kit2.py',"A=awning(w+.4,d+.5,.52,c1,c2,seed);q=G();q.join(A,mv(0,2.62,-d/2-.12));g.join(q)","A=awning(w+.4,d+.5,.52,c1,c2,seed,post=(w/2+.03,-.95,.12));q=G();q.join(A,mv(0,2.665,-d/2-.12));g.join(q)")
# bed: mattress and blanket like a flat box, the blanket always above the sheet and over the edge of the bed
s=open('kitob.py').read();a=s.index("X=np.linspace(-w+.02,w-.02,5);Z=np.linspace(-l+.06,l-.04,6);P=np.array(");b=s.index("g.join(cush(seed+5,.80,.18,.36)",a)
s=s[:a]+"""X=(-w+.02,-w+.05,0,w-.05,w-.02);Z=np.linspace(-l+.06,l-.04,6);P=np.array([[(x,.302 if i in (0,4) else .30+(.14+.02*math.sin(i*2.1+j*1.7))*(1 if 0<j<5 else .25),z) for i,x in enumerate(X)] for j,z in enumerate(Z)]);g.sheet(P,'cloth',hx('d8ccb4'),flip=True)
    XB=(-w-.028,-w+.015,0,w-.015,w+.028);ZB=(-.25,.15,.57,l-.035,l+.025);HB=np.array([[(.24 if i in (0,4) else .26) if j==4 else .245 if i in (0,4) else .492+.012*math.sin(i*2.3+j*1.1)-(.012 if j==0 else 0) for i in range(5)] for j in range(5)]);hb=lambda i,z:float(np.interp(z,ZB,HB[:,i]))
    P=np.array([[(x,HB[j,i],z) for i,x in enumerate(XB)] for j,z in enumerate(ZB)]);g.sheet(P,'cloth',t,flip=True)
    for z in (-.05,.35,.75): P=np.array([[(x*(1.008 if i in (0,4) else 1.012),hb(i,z+q)+(.002 if i in (0,4) else .008),z+q) for i,x in enumerate(XB)] for q in (0,.07)]);g.sheet(P,'cloth',hx('d8b060'),flip=True)
    """+s[b:];open('kitob.py','w').write(s)
# tent: walls, flaps and the ridge pole stay under the fly sheet
sub('kitv.py',"for i,z in enumerate(zz)] for y in (0,y1*.55,y1+.02)]);g.sheet(P,'cloth',np.array([[c*v","for i,z in enumerate(zz)] for y in (0,y1*.55,y1-.11)]);g.sheet(P,'cloth',np.array([[c*v")
sub('kitv.py',"(sg*a*.97,y1,sg*L/2),(sg*a*.97,y1,-sg*L/2),'cloth',c*.55","(sg*a*.97,y1-.10,sg*L/2),(sg*a*.97,y1-.10,-sg*L/2),'cloth',c*.55")
sub('kitv.py',"[(sg*a,0,L/2),(sg*a*.55,0,L/2+.04),(sg*a*.30,h*.80,L/2+.02),(sg*a*.98,y1,L/2)] if sg<0 else [(sg*a*.55,0,L/2+.04),(sg*a,0,L/2),(sg*a*.98,y1,L/2),(sg*a*.30,h*.80,L/2+.02)]","[(sg*a*.98,0,L/2),(sg*a*.55,0,L/2+.04),(sg*a*.17,h*.80,L/2+.02),(sg*a*.94,y1-.04,L/2)] if sg<0 else [(sg*a*.55,0,L/2+.04),(sg*a*.98,0,L/2),(sg*a*.94,y1-.04,L/2),(sg*a*.17,h*.80,L/2+.02)]")
sub('kitv.py',"tb(g,(sg*a*.55,.02,L/2+.07),(sg*a*.31,h*.80,L/2+.05),.045","tb(g,(sg*a*.55,.02,L/2+.07),(sg*a*.15,h*.80,L/2+.05),.045")
sub('kitv.py',"V=[(a,0,-L/2),(-a,0,-L/2),(-a,y1,-L/2),(0,h-.04,-L/2),(a,y1,-L/2)]","V=[(a*.955,0,-L/2),(-a*.955,0,-L/2),(-a*.955,y1-.02,-L/2),(0,h-.12,-L/2),(a*.955,y1-.02,-L/2)]")
sub('kitv.py',"tb(g,(0,h-.05,-L/2-.12),(0,h-.05,L/2+.42),.026,'wood',LOG,5)","tb(g,(0,h-.085,-L/2-.12),(0,h-.085,L/2+.42),.024,'wood',LOG,5)")
# wagon: the hoops are under the cloth
sub('kitg.py',"f=lambda x:.98 if abs(x)<1.5 else 1.03","f=lambda x:1.045 if abs(x)<1.5 else 1.09")
# stable: rafters under the tiles
sub('map5q.py',"bar(g, (x, 3.12, 0.0), (x, 2.42, d + 0.3), 0.12, 0.14, 'wood', BED)","bar(g, (x, 3.12, 0.0), (x, 2.325, d + 0.3), 0.12, 0.14, 'wood', BED)")
# canopy: rail and struts under the sheet
sub('kitq.py',"g.box(-w/2,w/2,-.02,.10,d-.03,d+.03,'metal',STL)","g.box(-w/2,w/2,-.095,.022,d-.03,d+.03,'metal',STL)")
sub('kitq.py',"bar(g,(x,.18,0),(x,-.02,d),.06,.09,'metal',STL)","bar(g,(x,.125,0),(x,-.055,d),.06,.09,'metal',STL)")
print('ok')
