# picture of a place in a real WebKit: python3 pic.py page map out.png "[x,y,z,yaw,pitch]" port
import sys;sys.path.insert(0,'/tmp/claude-0/s/820588600785/scratchpad/wkt');import wd,time,json
pg,M,out,C,PO=sys.argv[1:6];C=json.loads(C);b=wd.B(956,440,int(PO),':'+str(90+int(PO)%10));t0=time.time()
try:
    b.go('http://127.0.0.1:8765/'+pg)
    for i in range(60):
        r=b.js("return !!(window._T&&_T.GNP&&_T.GNP.ok)")
        if r: break
        time.sleep(.5)
    b.js("const g=document.getElementById('giftPop');g&&g.remove();document.querySelector('#mapSel [data-m=\"%s\"]').click();document.querySelector('#modeSel [data-g=\"1\"]').click();document.getElementById('go').click()"%M)
    for i in range(80):
        r=b.js("return _T.state=='play'&&!!_T.BM.m")
        if r: break
        time.sleep(.5)
    b.js("window._EA=[];const g=_T.R.getContext();let e,n=0;while((e=g.getError())&&n++<9)_EA.push(e);_T.P.x=%f;_T.P.y=%f;_T.P.z=%f;_T.P.yaw=%f;_T.P.pitch=%f"%(C[0],C[1],C[2],C[3]*3.14159265/180,C[4]*3.14159265/180));time.sleep(2.5);b.shot(out)
    print(round(time.time()-t0,1),b.js("const g=_T.R.getContext();return [_EA,g.getError(),g.getContextAttributes().antialias,g.getParameter(g.SAMPLES),_T.dynPR,_T.BM.ms,_T.RCL_.a,_T.RCL_.b]"))
finally: b.quit()
