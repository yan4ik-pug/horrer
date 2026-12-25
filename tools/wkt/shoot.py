# frame times of the game in a real WebKit, standing and shooting: python3 shoot.py page map weapon stub(1 = nothing is drawn) port
import sys;sys.path.insert(0,'/tmp/claude-0/s/820588600785/scratchpad/wkt');import wd,time,json
pg,M,WP,ST,PO=(sys.argv[1:]+['testA.html','5','0','1','4455'][len(sys.argv)-1:])[:5];t0=time.time()
b=wd.B(956,440,int(PO),':'+str(90+int(PO)%10))
PRE="""window.__nodraw=0;window.GLC_={all:0,up:0,ub:0,draw:0};for(const P of [WebGL2RenderingContext,WebGLRenderingContext])for(const k of Object.getOwnPropertyNames(P.prototype)){const d=Object.getOwnPropertyDescriptor(P.prototype,k);if(typeof d.value!='function')continue;const f=d.value,dr=/^(draw|clear$)/.test(k),up=/^buffer(Sub)?Data$/.test(k);if(!dr&&!up)continue;P.prototype[k]=function(...a){if(dr){GLC_.draw++;if(window.__nodraw)return}else GLC_.up++;return f.apply(this,a)}}
const R=requestAnimationFrame.bind(window);window.FR=[];window.FI=[];let l=0;window.requestAnimationFrame=f=>R(t=>{const a=performance.now();if(l)FI.push(a-l);l=a;f(t);FR.push(performance.now()-a)})"""
try:
    # the hooks must be in place before the page's own scripts: a small copy of the page with them
    s=open('/tmp/claude-0/s/820588600785/scratchpad/'+pg,encoding='utf8').read();i=s.index('<script');n='/wkt/_p%s.html'%PO;open('/tmp/claude-0/s/820588600785/scratchpad'+n,'w',encoding='utf8').write(s[:i]+'<script>'+PRE+'</script><base href="/">'+s[i:])
    b.go('http://127.0.0.1:8765'+n);print('page',round(time.time()-t0,1))
    for i in range(60):
        r=b.js("return [!!window._T,!!(window._T&&_T.GNP&&_T.GNP.ok),crossOriginIsolated]")
        if r[1]: break
        time.sleep(.5)
    print('ready',round(time.time()-t0,1),r)
    print(b.js("""const M=arguments[0];document.getElementById('giftPop')?.remove();document.getElementById('menu').style.display='grid';document.querySelector(`#mapSel [data-m="${M}"]`).click();document.querySelector('#modeSel [data-g="1"]').click();window.__nodraw=arguments[1];document.getElementById('go').click();return _T.state""",int(M),int(ST)))
    for i in range(60):
        r=b.js("return [_T.state,!!_T.BM.m,_T.freezeT]")
        if r[0]=='play' and r[1]: break
        time.sleep(.5)
    print('play',round(time.time()-t0,1),r);time.sleep(1.5)
    print(b.js("""const T=_T,WP=arguments[0];T.freezeT=0;if(T.W[WP].ps)T.sec=WP;else T.prim=WP;T.slot=T.W[WP].ps?1:0;T.setW();window.__keep=setInterval(()=>{T.P.hp=100;T.P.alive=true;T.ammo[T.wi]=T.W[T.wi].mag;T.reserve[T.wi]=90;T.freezeT=0;T.roundT=99},100);return [T.state,T.wi,T.W[T.wi].t]""",int(WP)));time.sleep(2)
    for nm,fi,sec in (('still',0,4),('fire',1,6),('still',0,3),('fire',1,5)):
        b.js("_T.firing=!!arguments[0]",fi);time.sleep(.8);b.js("FR.length=0;FI.length=0;GLC_.up=GLC_.draw=0");time.sleep(sec)
        r=b.js("""const q=a=>{const s=a.slice().sort((x,y)=>x-y),n=s.length;return [n,(s.reduce((x,y)=>x+y,0)/n).toFixed(2),s[n>>1].toFixed(2),s[n*.95|0].toFixed(2),s[n*.99|0].toFixed(2),s[n-1].toFixed(1)].join(' ')};return ['js '+q(FR),'interval '+q(FI),(GLC_.up/FR.length).toFixed(1),(GLC_.draw/FR.length).toFixed(1)]""");print(nm,r)
    b.shot('/tmp/claude-0/s/820588600785/scratchpad/qk/_wk%s.png'%PO)
finally: b.quit();print('end',round(time.time()-t0,1))
