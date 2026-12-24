// loads the new map: times, shader errors, counts   node v2/t1.js
const {chromium}=require('playwright');const path=require('path');const S='/tmp/claude-0/s/820588600785/scratchpad';
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader']});const p=await b.newPage({viewport:{width:480,height:270}});p.on('pageerror',e=>console.log('ERR',e.message,(e.stack||'').split('\n').slice(0,4).join(' | ')));p.on('requestfailed',r=>console.log('FAIL',r.url()));p.on('console',m=>{if(m.type()=='error'||/GL|shader|warn/i.test(m.text()))console.log('C',m.text().slice(0,900))});
await p.route('https://game.test/**',r=>{const u=new URL(r.request().url()).pathname;const f=/^\/(test|testA|testB|old)\.html$/.test(u)||u.startsWith('/n/')?path.join(S,u):path.join('/home/user/horrer',u);r.fulfill({path:f}).catch(()=>r.abort())});
await p.goto('https://game.test/testA.html');const t=Date.now();await p.waitForFunction(()=>window._T&&_T.BM.m||_T.BM.bad[0],null,{timeout:60000,polling:100});console.log('ready',Date.now()-t);
console.log(await p.evaluate(()=>{const m=_T.BM.m;if(!m)return 'bad';const g=_T.R.getContext();return JSON.stringify({nv:m.nv,nt:m.nt,nc:m.nc,spots:_T.spots.length,sites:_T.sites.map(s=>[s.n,s.x,s.y,s.z,s.r]),sp:m.sp.t.slice(0,3),err:g.getError(),wp:m.W.length,nb:m.nb,BXN:m.BX.length/12,ci:m.CI.length})}));
await b.close()})()
