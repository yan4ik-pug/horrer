// the news of the home tab: node newsp.js W H out
const {chromium}=require('playwright');const path=require('path');const [,,W,H,OUT]=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader']});const c=await b.newContext({viewport:{width:+W,height:+H},deviceScaleFactor:1,hasTouch:true,isMobile:true});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://game.test/**',r=>{const u=new URL(r.request().url()).pathname;const f=/^\/(test|testA|testB|old|bef)\.html$/.test(u)||u.startsWith('/n/')?path.join(__dirname,u):path.join('/home/user/horrer',u);r.fulfill({path:f}).catch(()=>r.abort())});
await p.addInitScript(()=>localStorage.setItem('shturm',JSON.stringify({inv:[],equip:[0,1,64,78,136],money:800,gift6:1,gift7:1,gift8:1,gift9:1,gift10:1})));
await p.goto('https://game.test/testA.html');await p.waitForTimeout(3500);await p.evaluate(()=>{document.getElementById('giftPop')?.remove();document.getElementById('news').scrollIntoView({block:'start'})});await p.waitForTimeout(900);
console.log(await p.evaluate(()=>[...document.querySelectorAll('#news .card,#news>*')].map(e=>e.textContent.slice(0,90)).join(' || ').slice(0,900)));await p.screenshot({path:OUT,type:'jpeg',quality:85});console.log(errs);await b.close()})();
