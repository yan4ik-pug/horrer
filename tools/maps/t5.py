from kit3 import *
import pre,sys
w=[(car(),dict(yaw=40)),(car(),dict(yaw=205)),(car('sedan','8a3a2a',2),dict(yaw=140)),(car('sedan','8a3a2a',2),dict(yaw=-35)),(minaret(),dict(pitch=4)),(domeh(),{}),(badgir(),{}),(well(),{}),(gate(),{}),(generator(),{}),(gas(),{}),(jerry(),{}),(hay(),{}),(dish(),{}),(old('sandbags'),{}),(stall(),dict(yaw=20,pitch=6))]
print([len(m.fin().F) for m,_ in w]);pre.sheet(w,'../qk/_x.jpg',cols=6,size=310,wall=False)
