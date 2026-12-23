from kit2 import *
import pre
w=[(crate(),{}),(crate(.9,.7,3),{}),(crateM(),{}),(barrel(),{}),(barrel('3f6a8a',open_=1),{}),(wbarrel(),{}),(rock(.5),{}),(rubble(),{}),(amph(0),{}),(amph(1),{}),(amph(2),{}),(sack(0,'c8641e'),{}),(sack(1),{}),(pallet(),{}),(stall(),dict(yaw=35)),(stall(goods=1,c1='2f6f7a'),{}),(stall(goods=2,c1='c08a2e'),{}),(stall(goods=3,c1='4a6a3a'),{}),(bench(),{}),(table(),{}),(shelf(),{}),(tires(),{}),(ladder(),{}),(bricks(),{})]
print([len(m.fin().F) for m,_ in w]);pre.sheet(w,'../qk/_x.jpg',cols=8,size=235,wall=False)
