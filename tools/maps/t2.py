from kit1 import *
import pre
w=[(win(),dict(hole=(-.5,.5,0,1.4))),(win(1.,1.2,col=BLUE,shut=0,grille=2,lint='stone'),dict(hole=(-.5,.5,0,1.2))),(win(.9,1.3,shut=2,col=GREEN,lint='wood'),dict(hole=(-.45,.45,0,1.3))),(door(),dict(hole=(-.75,.75,0,2.3))),(door(1.6,2.9,arch=.8,col=BROWN,pointed=.3),dict(hole=(-.8,.8,0,2.9))),(niche(),dict(hole=(-1.1,1.1,0,3.0))),(balcony(),{}),(balcony(wood=1,col=BLUE),{}),(oriel(),{}),(awning(),{}),(lantern(),{}),(bulb(),{}),(pipe(),{}),(ebox(),{}),(viga(),{}),(roller(),dict(hole=(-1.3,1.3,0,2.5))),(sign('s_tea'),{}),(carp(),{})]
print([len(m.fin().F) for m,_ in w]);pre.sheet(w,'../qk/_x.jpg',cols=6,size=300)
