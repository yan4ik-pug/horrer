// the page starts without errors: node t118.js [page]
const {chromium}=require('playwright');const path=require('path');const PG=process.argv[2]||'test.html';
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader']});const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('requestfailed',r=>errs.push('FAIL '+r.url()));
await p.route('https://game.test/**',r=>{const u=new URL(r.request().url()).pathname;const f=/^\/(test|testA|testB|old)\.html$/.test(u)||u.startsWith('/n/')?path.join(__dirname,u):path.join('/home/user/horrer',u);r.fulfill({path:f}).catch(()=>r.abort())});
await p.goto('https://game.test/'+PG);await p.waitForFunction(()=>window._T,null,{timeout:20000}).catch(()=>errs.push('no start'));await p.waitForTimeout(1500);console.log(JSON.stringify(errs));await b.close()})()
