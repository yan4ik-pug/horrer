# three skins of one weapon in one file: six WebP pictures one after another: python3 packx.py -> sk/x0.webp … x39.webp of the repo; cases: th/cs.webp
import struct,os,sys
from PIL import Image
R='/home/user/horrer/';z=[]
for n in range(40):
    b=b''
    for i in range(304+3*n,307+3*n):
        for t in ('','_m'):
            q=open(f'o/{i}{t}.webp','rb').read();assert q[:4]==b'RIFF' and struct.unpack('<I',q[4:8])[0]+8==len(q),(i,t);b+=q
    open(R+f'sk/x{n}.webp','wb').write(b);z.append(len(b))
print(len(z),'files',round(sum(z)/1048576,2),'MB','from',min(z)//1024,'to',max(z)//1024,'KB')
S=Image.new('RGB',(2000,387))
for i,k in enumerate('abcde'): S.paste(Image.open(f'cs/b_{k}.png').convert('RGB').crop((50,56,1090,1062)).resize((400,387),Image.LANCZOS),(i*400,0))
S.save(R+'th/cs.webp',quality=86,method=6);print('cases',os.path.getsize(R+'th/cs.webp')//1024,'KB')
