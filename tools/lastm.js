// the map picked last is loaded first: node lastm.js page
const {chromium}=require('playwright');const path=require('path');const PG=process.argv[2]||'testA.html';
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader']});const c=await b.newContext({viewport:{width:956,height:440},deviceScaleFactor:1,hasTouch:true,isMobile:true});const p=await c.newPage();const E=[];let F=[];p.on('pageerror',e=>E.push(e.message));
await p.route('https://game.test/**',r=>{const u=new URL(r.request().url()).pathname;if(/^\/m\//.test(u))F.push(u);const f=/^\/(test|testA|testB)\.html$/.test(u)||u.startsWith('/n/')?path.join(__dirname,u):path.join('/home/user/horrer',u);r.fulfill({path:f}).catch(()=>r.abort())});
const go=async()=>{F=[];await p.goto('https://game.test/'+PG);await p.waitForFunction(()=>window._T&&_T.BM.m,null,{timeout:60000});await p.waitForTimeout(500);return p.evaluate(()=>({map:_T.BM.m.i,sel:document.querySelector('#mapSel .sel').dataset.m,n:document.querySelectorAll('#mapSel .sel').length}))};
console.log('first',JSON.stringify(await go()),F.join(' '));
await p.evaluate(()=>{document.getElementById('giftPop')?.remove();document.querySelector('#tabs [data-p=pPlay]').click();document.querySelector('#mapSel [data-m="4"]').click()});await p.waitForFunction(()=>_T.BM.m&&_T.BM.m.i==4,null,{timeout:60000});
console.log('again',JSON.stringify(await go()),F.join(' '));
await p.evaluate(()=>{const o=JSON.parse(localStorage.getItem('shturm'));o.set.mp=77;localStorage.setItem('shturm',JSON.stringify(o))});console.log('bad number',JSON.stringify(await go()),F.join(' '));console.log('errors',JSON.stringify(E));await b.close()})();
