# one file per skin: the colour picture and right after it the surface picture. python3 pack.py from to [names]
import sys,os
a,b=sys.argv[1:3];os.makedirs(b,exist_ok=True)
N=sys.argv[3:] or sorted(f[:-4] for f in os.listdir(a) if f.endswith('.jpg') and not f.endswith('_m.jpg'))
t=0
for n in N:
    x=open(f'{a}/{n}.jpg','rb').read();y=open(f'{a}/{n}_m.jpg','rb').read()
    assert x[:2]==b'\xff\xd8' and y[:3]==b'\xff\xd8\xff' and x[-2:]==b'\xff\xd9' and b'\xff\xd9\xff\xd8' not in x and b'\xff\xd9\xff\xd8' not in y,n
    open(f'{b}/{n}.jpg','wb').write(x+y);t+=len(x)+len(y)
print(len(N),t)
