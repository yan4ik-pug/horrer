# agents before a camera: python3 bt/pl.py cx cz yaw  "[(ahead,right,look relative to the camera deg (180 = at the camera),agent,weapon,extra),…]"  -> list for art.js
import sys,math,json
cx,cz,yaw=map(float,sys.argv[1:4]);a=math.radians(yaw);f=(-math.sin(a),-math.cos(a));r=(math.cos(a),-math.sin(a));o=[]
for i,q in enumerate(eval(sys.argv[4])):
    d,s,l,ag,w=q[:5];e=q[5] if len(q)>5 else {};o.append(dict(k=i,x=round(cx+f[0]*d+r[0]*s,2),z=round(cz+f[1]*d+r[1]*s,2),y=e.pop('y',0),r=yaw+l,a=ag,w=w,**e))
print(json.dumps(o))
