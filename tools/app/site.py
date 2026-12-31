# the game as an app on its own address: builds the folder that is published on the branch gh-pages: python3 site.py out_dir
import os,re,sys,json,shutil,hashlib,subprocess
H=os.path.realpath(os.path.join(os.path.dirname(__file__),'../..')) if os.path.exists(os.path.join(os.path.dirname(__file__),'../../index.html')) else '/home/user/horrer'
A=os.path.dirname(os.path.realpath(__file__));SRC=A+'/src' if os.path.exists(A+'/src') else A;O=sys.argv[1];os.makedirs(O,exist_ok=True)
DIR=['app','d','th','sk','ag','m','t2','sky','tx','fonts','snd']
for n in os.listdir(O):
    if n!='.git' and n not in DIR+['maps','pc']: (shutil.rmtree if os.path.isdir(O+'/'+n) else os.remove)(O+'/'+n)
def put(a,b):
    if os.path.exists(b) and os.path.getsize(a)==os.path.getsize(b) and open(a,'rb').read()==open(b,'rb').read(): return
    os.makedirs(os.path.dirname(b),exist_ok=True);shutil.copyfile(a,b)
want=set()
for d in DIR:
    for r,_,F in os.walk(H+'/'+d):
        for f in F: q=os.path.relpath(r+'/'+f,H);want.add(q);put(H+'/'+q,O+'/'+q)
for i in range(7): want.add(f'maps/{i}.jpg');put(H+f'/maps/{i}.jpg',O+f'/maps/{i}.jpg')
for f in os.listdir(H+'/maps'):
    if re.fullmatch(r'w\d\.jpg',f): want.add('maps/'+f);put(H+'/maps/'+f,O+'/maps/'+f)
for r,_,F in os.walk(O):
    if '.git' in r or os.path.relpath(r,O).split(os.sep)[0]=='pc': continue
    for f in F:
        q=os.path.relpath(r+'/'+f,O)
        if q not in want: os.remove(O+'/'+q)
put(A+'/three.min.js',O+'/three.min.js')
s=open(H+'/index.html',encoding='utf8').read()
def sub(a,b,rx=0):
    global s
    n=len(re.findall(a,s,re.S)) if rx else s.count(a);assert n==1,(n,a[:80]);s=re.sub(a,lambda m:b,s,flags=re.S) if rx else s.replace(a,b)
sub('https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js','three.min.js?v=128')
sub("{const l=document.createElement('link');l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family=Russo+One&family=Rubik:wght@400;600&display=swap';document.head.append(l)}\n",'')
sub(r'<meta name="claude:search"[^>]*>\n','',1)
CY='U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116';LA='U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD'
ff=''.join(f"@font-face{{font-family:'{n}';font-weight:{w};font-display:swap;src:url(fonts/{f}-{k}.woff2) format('woff2');unicode-range:{u}}}" for n,w,f in (('Rubik','400 700','rubik'),('Russo One','400','russoone')) for k,u in (('cyrillic',CY),('latin',LA)))
SP=sorted(f for f in os.listdir(H+'/app') if re.fullmatch(r's_\d+x\d+_\d[lp]\.jpg',f));sp=''
for f in SP:
    w,h,r,o=re.fullmatch(r's_(\d+)x(\d+)_(\d)([lp])\.jpg',f).groups()
    sp+=f'<link rel="apple-touch-startup-image" media="(device-width:{w}px) and (device-height:{h}px) and (-webkit-device-pixel-ratio:{r}) and (orientation:{"landscape" if o=="l" else "portrait"})" href="app/{f}">\n'
DS='Шутер 5 на 5: великі карти, скіни, кейси. Додай на екран телефона і грай без інтернету.'
# an old service worker gives this page at the address of the installer too: then it brings the file and nothing else
PF='https://raw.githubusercontent.com/yan4ik-pug/horrer/gh-pages/pc/Shturm-Setup.exe'
heal='''<script>if(/\\/pc\\/./.test(location.pathname)){document.write('<body style="margin:0;min-height:100vh;box-sizing:border-box;padding:24px;display:grid;place-content:center;justify-items:center;gap:14px;text-align:center;background:#0d1117;color:#f4ead8;font:17px/1.5 system-ui,sans-serif"><b style="font-size:26px">Файл завантажується</b><span>Відкрий Shturm-Setup.exe у папці «Завантаження». Гра стане окремою програмою, без браузера.</span><a href="'''+PF+'''" style="padding:12px 26px;border-radius:8px;background:#ff6a1a;color:#1b0f05;font-weight:600;text-decoration:none">Завантажити ще раз</a><plaintext style="display:none">');location.href="'''+PF+'''"}</script>
'''
sub('<title>Штурм: Пустеля</title>\n',f'''<title>Штурм: Пустеля</title>
{heal}<meta name="description" content="{DS}">
<meta property="og:title" content="Штурм: Пустеля"><meta property="og:description" content="{DS}"><meta property="og:type" content="website"><meta property="og:image" content="https://yan4ik-pug.github.io/horrer/d/k.jpg?v=1">
<link rel="manifest" href="app.webmanifest"><link rel="icon" href="app/icon-192.png?v=1"><link rel="apple-touch-icon" href="app/icon-180.png?v=1">
<meta name="theme-color" content="#07090c"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="Штурм">
{sp}<script>window.SITE=1</script>
<style>{ff}</style>
''')
open(O+'/index.html','w',encoding='utf8').write(s)
json.dump({'name':'Штурм: Пустеля','short_name':'Штурм','description':DS,'lang':'uk','display':'fullscreen','display_override':['fullscreen','standalone'],'orientation':'landscape','background_color':'#07090c','theme_color':'#07090c','categories':['games'],'icons':[{'src':f'app/icon-{n}.png?v=1','sizes':f'{n}x{n}','type':'image/png','purpose':p} for n,p in ((192,'any'),(512,'any'),(512,'maskable'))]},open(O+'/app.webmanifest','w',encoding='utf8'),ensure_ascii=False,indent=1)
L={q:os.path.getsize(O+'/'+q) for q in sorted(want) if re.match(r'(d/\d+\.json|th/|sk/|ag/|m/|t2/|sky/|tx/|lm/)',q)};json.dump(L,open(O+'/files.json','w'),separators=(',',':'))
# core of the page: everything it names itself
core=['./','app.webmanifest','three.min.js?v=128']+[f'fonts/{f}-{k}.woff2' for f in ('rubik','russoone') for k in ('cyrillic','latin')]+sorted(set(re.findall(r'(?:app/icon-\d+\.png|d/\w+\.jpg|maps/\d\.jpg)\?v=\d+',s)))+['files.json']+[f'snd/{f}?v='+re.search(r"\.mp3\?v=(\w+)",s).group(1) for f in sorted(os.listdir(O+'/snd'))]
wv=re.search(r"maps/w'\+mapI\+'\.jpg\?v=(\d+)",s).group(1);core+=[f'maps/{f}?v={wv}' for f in sorted(os.listdir(O+'/maps')) if f[0]=='w']
h=hashlib.sha1(b''.join(open(O+'/'+(q.split('?')[0] if q!='./' else 'index.html'),'rb').read() for q in core)).hexdigest()[:10]
open(O+'/sw.js','w',encoding='utf8').write(open(SRC+'/sw.js',encoding='utf8').read().replace('__VER__',h).replace('__CORE__',json.dumps(core)));open(O+'/.nojekyll','w').close()
shutil.copyfile(H+'/tools/store/privacy.html',O+'/privacy.html')
# the list for the program on the computer (tools/pc): every file with the number git gives its content
pc={};
for r,_,F in os.walk(O):
    if '.git' in r.split(os.sep) or os.path.relpath(r,O).split(os.sep)[0]=='pc': continue
    for f in F:
        q=os.path.relpath(r+'/'+f,O).replace(os.sep,'/')
        if q in ('sw.js','.nojekyll','pc.json') or re.match(r'app/s_',q): continue
        b=open(O+'/'+q,'rb').read();pc[q]=[hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest(),len(b)]
pc=dict(sorted(pc.items()));json.dump({'id':hashlib.sha1(json.dumps(pc).encode()).hexdigest(),'files':pc},open(O+'/pc.json','w'),separators=(',',':'))
print(h,len(want),'files',round(sum(os.path.getsize(O+'/'+q) for q in want)/1048576,1),'MB core',len(core))
