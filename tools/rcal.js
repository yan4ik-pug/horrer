// the choice of the sharpness with a made-up phone: node rcal.js page
const {chromium,devices}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader']});const out=[];
 const c=await b.newContext({viewport:{width:956,height:440},deviceScaleFactor:3,isMobile:true,hasTouch:true});const p=await c.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
 const S='/tmp/claude-0/s/820588600785/scratchpad';await p.route('https://game.test/**',r=>{const u=new URL(r.request().url()).pathname;const f=/^\/(test|testA)\.html$/.test(u)||u.startsWith('/n/')?path.join(S,u):path.join('/home/user/horrer',u);r.fulfill({path:f}).catch(()=>r.abort())});
 await p.goto('https://game.test/'+process.argv[2]);await p.waitForFunction(()=>window._T&&_T.GNP.ok,null,{timeout:40000});
 const r=await p.evaluate(async()=>{const R=_T.R,g=R.getContext(),o=[];_T.BM.m=_T.BM.m||{};const old=R.render,rp=g.readPixels;let A=1,B=1;R.render=()=>{const p=R.getPixelRatio(),t=performance.now()+A+B*p*p;while(performance.now()<t);};g.readPixels=()=>{};
  for(const [a,b,n] of [[1,.5,'strong phone'],[1.5,1.2,'good'],[2,2.5,'middle'],[3,8,'weak'],[5,60,'very slow'],[9,.1,'slow processor']]){A=a;B=b;for(const k of [0,1,2])_T.resCal(k);o.push([n,a+'+'+b+'p²',_T.RCL_.a.toFixed(2),_T.RCL_.b.toFixed(2),'→',_T.dynPR.toFixed(2),_T.resTop.toFixed(2),R.domElement.width+'x'+R.domElement.height])}
  R.render=old;g.readPixels=rp;return[_T.resMax().toFixed(2),...o]});console.log(r.map(x=>JSON.stringify(x)).join('\n'));await b.close()})()
