// the game on a computer (mouse, keys, wide screen), pictures of every page: node pc/desk.js W H TAG [fresh]
const {chromium}=require('playwright'),path=require('path');const [,,W='1920',H='1080',TAG='d',FR='']=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader']});const c=await b.newContext({viewport:{width:+W,height:+H},deviceScaleFactor:1});const p=await c.newPage();const E=[];p.on('pageerror',e=>E.push(e.message.slice(0,200)));
 await p.route('https://game.test/**',r=>{const u=new URL(r.request().url()).pathname;const f=/^\/(test|testA)\.html$/.test(u)||u.startsWith('/n/')?path.join(__dirname,'..',u):path.join('/home/user/horrer',u);r.fulfill({path:f}).catch(()=>r.abort())});
 await p.addInitScript(FR=>{window.SITE=1;if(!FR){localStorage.setItem('shturm',JSON.stringify({inv:Array.from({length:120},(_,i)=>i%9==8?239+(i*5)%40:63+(i*7)%360),equip:[0,1,64,78,136],money:99999,gold:900,gift6:1,gift7:1,gift8:1,gift9:1,gift10:1,xp:4000}));localStorage.shtAcc=JSON.stringify({n:'Тест',id:'90000001',a:1});sessionStorage.shtAsk=1}},FR);
 const s=n=>p.screenshot({path:path.join(__dirname,'shot',TAG+'_'+n+'.jpg'),type:'jpeg',quality:80});
 if(FR){await p.goto('https://game.test/testA.html?boot');await p.waitForTimeout(3500);await s('boot');await p.waitForTimeout(6000);await s('reg');console.log(JSON.stringify(E));await b.close();return}
 await p.goto('https://game.test/testA.html');await p.waitForFunction(()=>window._T&&_T.BM&&_T.BM.m,null,{timeout:60000});await p.waitForTimeout(900);await p.evaluate(()=>{document.getElementById('giftPop')?.remove();document.querySelectorAll('.sht').forEach(e=>e.classList.remove('on'))});
 for(const t of ['pHome','pPlay','pInv','pShop','pCases','pSet']){await p.evaluate(t=>document.querySelector('#tabs [data-p='+t+']').click(),t);await p.waitForTimeout(700);await s(t)}
 console.log(JSON.stringify(E));await b.close()})().catch(e=>{console.log('FAIL',e.message.slice(0,300));process.exit(1)});
