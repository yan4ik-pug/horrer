from kit3 import *
import pre,sys
w=[(car(),dict(yaw=40)),(car('sedan','8a3a2a',2),dict(yaw=140)),(car('sedan','6f7f86',4,load=0),dict(yaw=-60)),(car('pickup','4f6a4a',3),dict(yaw=200,pitch=18)),(fountain(),{}),(palm(),dict(zoom=1.2)),(palm(5.5,3,15,1.4),dict(zoom=1.2)),(cart(),{}),(tank(),{}),(dish(),{}),(antenna(),{}),(agave(),{}),(tuft(),{}),(bush(),{}),(scaffold(),{}),(laundry(),{}),(flags((-3,3,0),(3,3,0)),{}),(sail([(-3,3,-2),(3,3.3,-2),(3,2.8,2),(-3,3.1,2)]),{}),(old('ac'),{}),(old('mast'),{}),(old('sandbags'),{})]
print([len(m.fin().F) for m,_ in w]);pre.sheet(w,'../qk/_x.jpg',cols=7,size=270,wall=False)
