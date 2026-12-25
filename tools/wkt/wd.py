# small WebDriver client for WebKitGTK: import wd; b=wd.B(w,h); b.go(url); b.js('return 1'); b.shot('x.png'); b.quit()
import json,urllib.request,subprocess,time,os,base64,signal
OP=urllib.request.build_opener(urllib.request.ProxyHandler({}))
class B:
    def __init__(s,w=956,h=440,port=4455,disp=':97',args=(),env={}):
        s.x=subprocess.Popen(['Xvfb',disp,'-screen','0',f'{w+60}x{h+160}x24','+extension','GLX'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,start_new_session=True);time.sleep(.6)
        e=dict(os.environ,DISPLAY=disp,LIBGL_ALWAYS_SOFTWARE='1',NO_PROXY='*',no_proxy='*',GDK_BACKEND='x11',WEBKIT_DISABLE_SANDBOX_THIS_IS_DANGEROUS='1',**env)
        for k in ('HTTP_PROXY','HTTPS_PROXY','http_proxy','https_proxy','ALL_PROXY','all_proxy'): e.pop(k,None)
        s.p=subprocess.Popen(['WebKitWebDriver',f'--port={port}'],env=e,stdout=open('/tmp/claude-0/s/820588600785/scratchpad/wkt/drv.log','w'),stderr=subprocess.STDOUT,start_new_session=True);s.u=f'http://127.0.0.1:{port}';time.sleep(.6)
        r=s.rq('POST','/session',{'capabilities':{'alwaysMatch':{'webkitgtk:browserOptions':{'binary':'/usr/lib/x86_64-linux-gnu/webkit2gtk-4.1/MiniBrowser','args':['--automation',f'--geometry={w}x{h+80}',*args]}}}});s.s=r['sessionId']
        s.rq('POST',f'/session/{s.s}/timeouts',{'script':115000,'pageLoad':60000,'implicit':0})
    def rq(s,m,p,d=None,t=118):
        q=urllib.request.Request(s.u+p,data=None if d is None else json.dumps(d).encode(),method=m,headers={'Content-Type':'application/json'})
        try: r=json.loads(OP.open(q,timeout=t).read())
        except urllib.error.HTTPError as e: raise RuntimeError(e.read().decode()[:600])
        return r.get('value')
    def go(s,u): s.rq('POST',f'/session/{s.s}/url',{'url':u})
    def js(s,c,*a): return s.rq('POST',f'/session/{s.s}/execute/sync',{'script':c,'args':list(a)})
    def ajs(s,c,*a): return s.rq('POST',f'/session/{s.s}/execute/async',{'script':c,'args':list(a)})
    def shot(s,f): open(f,'wb').write(base64.b64decode(s.rq('GET',f'/session/{s.s}/screenshot')))
    def quit(s):
        try: s.rq('DELETE',f'/session/{s.s}',t=8)
        except Exception as e: print('quit',str(e)[:80])
        for q in (s.p,s.x):
            try: os.killpg(q.pid,signal.SIGTERM)
            except Exception: pass
