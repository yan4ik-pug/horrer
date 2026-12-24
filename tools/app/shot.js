// first screen, account, menu: node bt/shot.js page tag W H "[[ms|'js to wait for','js to run before the picture'],…]" [query]
const {chromium}=require('playwright');const path=require('path');const [,,PG='test.html',tag='bo',W='580',H='276',st='[[600]]',q='?boot&reg']=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader']});const c=await b.newContext({viewport:{width:+W,height:+H},deviceScaleFactor:2,hasTouch:true,isMobile:true});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()=='error')errs.push('C '+m.text().slice(0,200))});p.on('requestfailed',r=>errs.push('FAIL '+r.url()));
let slow=+process.env.SLOW||0;
await p.route('https://game.test/**',async r=>{const u=new URL(r.request().url()).pathname;if(slow&&/\/d\/\d/.test(u))await new Promise(z=>setTimeout(z,slow*Math.random()));const f=/^\/(test|testA|testB|old)\.html$/.test(u)||u.startsWith('/n/')?path.join(__dirname,'..',u):path.join('/home/user/horrer',u);r.fulfill({path:f}).catch(()=>r.abort())});
await p.goto('https://game.test/'+PG+q,{waitUntil:'commit'});let i=0;for(const [w,js] of eval(st)){if(typeof w=='number')await p.waitForTimeout(w);else await p.waitForFunction(w,null,{timeout:30000}).catch(e=>errs.push('wait '+w));if(js){const r=await p.evaluate(js);if(r!==undefined&&r!==null)console.log(i,JSON.stringify(r))}
await p.screenshot({path:path.join(__dirname,'../qk/'+tag+'_'+(i++)+'.png')})}
console.log(JSON.stringify(errs));await b.close()})()
