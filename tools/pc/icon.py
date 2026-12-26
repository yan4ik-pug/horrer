# the icon of the program from the icon of the app: python3 icon.py out_dir
import sys,os
from PIL import Image,ImageDraw
H=os.path.realpath(os.path.join(os.path.dirname(__file__),'../..'));O=sys.argv[1];S=Image.open(H+'/app/icon-512.png').convert('RGB')
def at(n):
    # small ones show the face larger, all have round corners
    k=512 if n>=64 else 440 if n>=32 else 400;x=(512-k)//2+(4 if k<512 else 0);y=(512-k)//2-(6 if k<512 else 0);im=S.crop((x,max(0,y),x+k,max(0,y)+k)).resize((n*4,n*4),Image.LANCZOS)
    m=Image.new('L',(n*4,n*4),0);ImageDraw.Draw(m).rounded_rectangle((0,0,n*4-1,n*4-1),radius=round(n*4*.18),fill=255);im.putalpha(m);return im.resize((n,n),Image.LANCZOS)
Z=[16,20,24,32,40,48,64,128,256];I={n:at(n) for n in Z};I[256].save(O+'/icon.ico',sizes=[(n,n) for n in Z],append_images=[I[n] for n in Z if n!=256]);I[256].save(O+'/icon.png')
# pictures of the installer: a strip at the top
W=Image.new('RGB',(150,57),(13,17,23));W.paste(at(48).convert('RGB'),(95,4),at(48).split()[3]);W.save(O+'/head.bmp')
