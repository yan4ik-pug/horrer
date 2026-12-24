"""views for cam5 from pairs [eye x,y,z, target x,y,z, fov]: python3 lookat.py "[[…],…]" """
import sys,json,math
O=[]
for a in json.loads(sys.argv[1]):
    x,y,z,X,Y,Z=a[:6];f=a[6] if len(a)>6 else 22;dx,dy,dz=X-x,Y-y,Z-z;O.append([x,round(y-1.6,2),z,round(math.degrees(math.atan2(-dx,-dz)),1),round(math.degrees(math.atan2(dy,math.hypot(dx,dz))),1),f])
print(json.dumps(O))
