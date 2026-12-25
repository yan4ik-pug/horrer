"""plan of a map with a grid and all colliders, for placing things: python3 planp.py map6 x0 z0 x1 z1 px_per_m [y] [from the pickle map6_1.pk]"""
import sys,pickle,math,numpy as np
from PIL import Image,ImageDraw,ImageFont
nm=sys.argv[1];x0,z0,x1,z1,k=map(float,sys.argv[2:7]);y=float(sys.argv[7]) if len(sys.argv)>7 else 0.
M,N,*_=pickle.load(open(nm+'_1.pk','rb'));W,H=int((x1-x0)*k),int((z1-z0)*k);im=np.full((H,W,3),30,np.uint8)
XX,ZZ=np.meshgrid(x0+(np.arange(W)+.5)/k,z0+(np.arange(H)+.5)/k)
ix=np.clip(np.searchsorted(M.X,XX)-1,0,len(M.X)-2);iz=np.clip(np.searchsorted(M.Z,ZZ)-1,0,len(M.Z)-2)
def sol(h): iy=min(max(int(np.searchsorted(M.Y,h)-1),0),len(M.Y)-2);return M.sol[ix,iy,iz] if M.sol.shape==(len(M.X)-1,len(M.Y)-1,len(M.Z)-1) else M.sol[iy,ix,iz]
def lay(h,c):
    global im
    im[h]=c
s0=sol(y+.9);sf=sol(y-.1);sl=sol(y+.3);up=sol(y+4.3);pit=~sf&~s0
im[~s0]=(92,96,88);im[pit]=(60,50,90);im[~s0&sl]=(120,110,70);im[~s0&up]=(np.array((92,96,88))*.72).astype(np.uint8);im[s0]=(190,180,165)
I=Image.fromarray(im);d=ImageDraw.Draw(I);f=ImageFont.load_default(size=11);P=lambda x,z:((x-x0)*k,(z-z0)*k)
for x in range(int(math.ceil(x0/5)*5),int(x1)+1,5): d.line([P(x,z0),P(x,z1)],fill=(50,60,80) if x%10 else (30,90,160));d.text(P(x+.1,z0),str(x),fill=(255,255,0),font=f);d.text((P(x+.1,0)[0],H-13),str(x),fill=(255,255,0),font=f)
for z in range(int(math.ceil(z0/5)*5),int(z1)+1,5): d.line([P(x0,z),P(x1,z)],fill=(50,60,80) if z%10 else (30,90,160));d.text(P(x0+.1,z),str(z),fill=(255,255,0),font=f);d.text((W-26,P(0,z)[1]),str(z),fill=(255,255,0),font=f)
def poly(b,c):
    a=b.get('a',0.);co,si=math.cos(a),math.sin(a);d.polygon([P(b['x']+u*b['hx']*co+v*b['hz']*si,b['z']-u*b['hx']*si+v*b['hz']*co) for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))],outline=c)
for b in M.col:
    if b['y1']>y+.2 and b['y0']<y+1.8: poly(b,(255,170,60) if b['f']==3 else (90,220,255))
for q in M.ops:
    if 'r' in q or q.get('k')=='ramp': pass
for i,a in enumerate(M.arches):
    try: b=a['b'];c=P((b[0]+b[2])/2,(b[1]+b[3])/2);d.text(c,'%d'%i,fill=(120,255,120),font=f)
    except Exception: pass
for a in N['W']:
    if abs(a[1]-y)<1.2: q=P(a[0],a[2]);d.ellipse([q[0]-2,q[1]-2,q[0]+2,q[1]+2],fill=(250,80,60))
I.save('../qk/_plan.png');print(I.size)
