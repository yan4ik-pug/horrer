// the view of a weapon with a skin in the menu: node q6/insp.js W H "[ids]" (g6 = the first skins of weapon 6) -> q6/insp_id.jpg
const {chromium}=require('playwright');const path=require('path');const S=path.join(__dirname,'..'),[,,W_,H_,I_]=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader']});const p=await b.newPage({viewport:{width:+W_,height:+H_}});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',e=>{if(/error/.test(e.type()))errs.push('c:'+e.text().slice(0,500))});
await p.route('https://game.test/**',r=>{const u=new URL(r.request().url()).pathname;const f=/^\/(test|testA)\.html$/.test(u)||u.startsWith('/n/')?path.join(S,u):path.join('/home/user/horrer',u);r.fulfill({path:f}).catch(()=>{console.log('NO',u);r.abort()})});
await p.goto('https://game.test/testA.html');await p.waitForFunction(()=>window._T&&_T.GNP.ok,null,{timeout:40000});await p.evaluate(()=>{document.getElementById('giftPop')?.remove();_T.R.setPixelRatio(.15)});
let ids=/^g/.test(I_)?await p.evaluate(g=>_T.SK.filter(s=>s.w<2&&s.g==g&&s.id>62).map(s=>s.id).slice(-2),+I_.slice(1)):JSON.parse(I_);console.log(ids);
for(const i of ids){await p.evaluate(i=>_T.openInsp(_T.SK.find(s=>s.id==i),()=>false,()=>{}),i);await p.waitForTimeout(3500);await p.screenshot({path:path.join(__dirname,`insp_${i}.jpg`),type:'jpeg',quality:88})}
if(errs.length)console.log(JSON.stringify([...new Set(errs)].slice(0,3)));await b.close()})().catch(e=>{console.log('FAIL',e.message.slice(0,300));process.exit(1)})
