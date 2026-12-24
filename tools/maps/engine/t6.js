const {chromium}=require('playwright');const path=require('path');const S='/tmp/claude-0/s/820588600785/scratchpad';
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader']});const p=await b.newPage({viewport:{width:480,height:270}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.route('https://game.test/**',r=>{const u=new URL(r.request().url()).pathname;const f=/^\/(test|testA|testB|old)\.html$/.test(u)||u.startsWith('/n/')?path.join(S,u):path.join('/home/user/horrer',u);r.fulfill({path:f}).catch(()=>r.abort())});
await p.goto('https://game.test/testA.html');await p.evaluate(()=>{_T.R.render=()=>{}});await p.waitForFunction(()=>_T.BM.m,null,{timeout:60000,polling:100});
console.log(await p.evaluate(process.argv[2]));await b.close()})()
