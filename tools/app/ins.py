# puts the sources of the first screen, the account, the match screens into the page: python3 bt/ins.py
import re,os,json,base64,io,time
from PIL import Image,ImageFilter
B='/tmp/claude-0/s/820588600785/scratchpad/bt/';F='/home/user/horrer/index.html';H='/home/user/horrer/';s=open(F,encoding='utf8').read()
def tiny(p,w,h):
    o=io.BytesIO();Image.open(H+p).convert('RGB').filter(ImageFilter.GaussianBlur(18)).resize((w,h),Image.LANCZOS).save(o,'JPEG',quality=50,optimize=True);return base64.b64encode(o.getvalue()).decode()
R={'__TL__':tiny('d/k.jpg',40,20),'__TP__':tiny('d/kp.jpg',20,36),'__LOGO__':open(B+'../f1/logo.txt').read(),'__PACKS__':','.join(str(os.path.getsize(H+f'd/{i}.json')) for i in range(1,10)),'__AUTHOR__':open(B+'src/author.txt').read().strip(),'__VER__':time.strftime('%d.%m.%y %H:%M',time.gmtime(time.time()+7200))}
import hashlib
R['__VOT__']=open(B+'../vo/table.json').read().strip();R['__VOV__']=hashlib.sha1(b''.join(open(H+'snd/'+f,'rb').read() for f in sorted(os.listdir(H+'snd')))).hexdigest()[:6]
def put(n,a,b):
    global s
    t=open(B+'src/'+n,encoding='utf8').read().rstrip('\n')
    for k,v in R.items(): t=t.replace(k,v)
    i=s.index(a);j=s.index(b);assert s.count(a)==1 and s.count(b)==1;s=s[:i+len(a)]+'\n'+t+'\n'+s[j:]
put('boot.css','/*<boot.css>*/','/*</boot.css>*/');put('boot.html','<!--<boot.html>-->','<!--</boot.html>-->');put('hud.css','/*<hud.css>*/','/*</hud.css>*/');put('hud.html','<!--<hud.html>-->','<!--</hud.html>-->')
for n in ('acc.js','app.js','ml.js','lk.js','on.js','ban.js','pc.js','hud.js','vo.js','drp.js','rd.js'):
    if '//<<'+n in s: put(n,'//<<'+n,'//'+n+'>>')
open(F,'w',encoding='utf8').write(s);print(len(s))
