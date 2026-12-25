# mean colour of every surface of the maps, for dust and marks: name:[r,g,b] 0..255
import glob,os,numpy as np
from PIL import Image
L=[]
for f in sorted(glob.glob('/home/user/horrer/t2/*.webp')):
    im=Image.open(f).convert('RGB');w,h=im.size;a=np.asarray(im.crop((0,0,w//2,h)).resize((64,64),Image.BOX)).astype(float).mean((0,1));L.append((os.path.basename(f)[:-5],*[int(round(v)) for v in a]))
print('{'+','.join(f"{n}:0x{r:02x}{g:02x}{b:02x}" for n,r,g,b in L)+'}')
