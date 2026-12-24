"""pictures of doors: brv.py tag map cols W H "door side dist pitch fov dx|js" ...   (side 1 = street side)"""
import sys,json,math,subprocess,os
S='/tmp/claude-0/s/820588600785/scratchpad'
tag,m,cols,W,H=sys.argv[1:6];D=json.load(open(f'/home/user/horrer/m/{m}.json'))['h']['dor'];V=[]
for a in sys.argv[6:]:
    q,_,js=a.partition('|');q=q.split();i=int(q[0]);s=float(q[1]);d=float(q[2]);pt=float(q[3]) if len(q)>3 else 0;fov=float(q[4]) if len(q)>4 else 60;dx=float(q[5]) if len(q)>5 else 0;dy=float(q[6]) if len(q)>6 else 0
    o=D[i];nx,nz=math.sin(o['a']),math.cos(o['a']);x=o['p'][0]+nx*s*d+nz*dx;z=o['p'][2]+nz*s*d-nx*dx;tx,tz=o['p'][0]-x,o['p'][2]-z
    V.append([round(x,3),o['p'][1]+dy,round(z,3),round(math.degrees(math.atan2(-tx,-tz)),2),pt,fov,js.replace('#',str(i))])
r=subprocess.run(['timeout','118','node','cam5.js',tag,m,cols,W,H,json.dumps(V),open(S+'/qk/brk.js').read()],cwd=S,capture_output=True,text=True);print((r.stdout+r.stderr).strip()[-600:])
