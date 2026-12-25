// inspect view and inventory card of some skins: node insk.js tag W H "[ids]"
const {chromium}=require('playwright');const path=require('path'),fs=require('fs');const S=__dirname,[,,tag,W_,H_,I_]=process.argv,ids=JSON.parse(I_);
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader']});const p=await b.newPage({viewport:{width:+W_,height:+H_},hasTouch:true,isMobile:true});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://game.test/**',r=>{const u=new URL(r.request().url()).pathname;const f=/^\/(test|testA)\.html$/.test(u)||u.startsWith('/n/')?path.join(S,u):path.join('/home/user/horrer',u);r.fulfill({path:f}).catch(()=>r.abort())});
await p.addInitScript(ids=>{const s=JSON.parse(localStorage.shturm||'{}');s.inv=[...(s.inv||[0,1,19,78,79]),...ids];localStorage.shturm=JSON.stringify(s)},ids);
await p.goto('https://game.test/testA.html');await p.waitForFunction(()=>window._T&&_T.GNP.ok,null,{timeout:40000});await p.evaluate(()=>document.getElementById('giftPop')?.remove());
await p.waitForTimeout(500);await p.evaluate(()=>{const t=[...document.querySelectorAll('#tabs button')].find(b=>/ІНВ|Інв|інв/.test(b.textContent));t&&t.click()});await p.waitForTimeout(900);await p.screenshot({path:`qk/${tag}_inv.png`});
for(const i of ids){const ok=await p.evaluate(i=>{if(!_T.openInsp)return 'no openInsp';_T.openInsp(_T.SK.find(s=>s.id==i),()=>false,()=>{});return 1},i);await p.waitForTimeout(1600);await p.screenshot({path:`qk/${tag}_${i}.png`});console.log(i,ok)}
console.log(JSON.stringify(errs));await b.close()})()
