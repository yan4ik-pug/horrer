import sys;sys.path.insert(0,'/tmp/claude-0/s/820588600785/scratchpad/wkt');import wd,time
b=wd.B()
try:
    b.go('about:blank');print(b.js('return [navigator.userAgent,innerWidth,innerHeight,devicePixelRatio]'))
    print(b.js("const c=document.createElement('canvas'),g=c.getContext('webgl2');if(!g)return 'no webgl2';const x=g.getExtension('WEBGL_debug_renderer_info');return [g.getParameter(g.VERSION),x&&g.getParameter(x.UNMASKED_RENDERER_WEBGL),g.getParameter(g.MAX_TEXTURE_SIZE)]"))
    print(b.js("try{const a=new AudioContext();return [a.state,a.sampleRate]}catch(e){return String(e)}"))
finally: b.quit()
