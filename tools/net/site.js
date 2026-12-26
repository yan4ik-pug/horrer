// the live site as a new visitor opens it: node net/site.js W H
const {chromium}=require('playwright'),path=require('path');const [,,W='956',H='440']=process.argv;(async()=>{const t0=Date.now(),T=()=>((Date.now()-t0)/1000).toFixed(1);
 const b=await chromium.launch({args:['--use-gl=swiftshader'],proxy:{server:process.env.HTTPS_PROXY}});const c=await b.newContext({viewport:{width:+W,height:+H},hasTouch:true,isMobile:true,deviceScaleFactor:1});const p=await c.newPage();const E=[],R=[],F=[];let n=0;
 p.on('pageerror',e=>E.push(e.message.slice(0,200)));p.on('requestfailed',r=>F.push(r.url().slice(0,90)+' '+(r.failure()||{}).errorText));p.on('response',r=>{n++;if(r.status()>=400)R.push(r.status()+' '+r.url().slice(0,90))});
 await p.goto('https://yan4ik-pug.github.io/horrer/',{timeout:40000});console.log(T(),'сторінка');
 // the first screen: account
 const S=()=>p.evaluate(()=>{const v=e=>e&&getComputedStyle(e).display!='none'&&e.getBoundingClientRect().width>0;return{boot:v(document.getElementById('boot')),reg:v(document.getElementById('reg')),menu:v(document.getElementById('menu')),ver:typeof ONV!='undefined'?ONV:'',sw:!!navigator.serviceWorker.controller,on:v(document.getElementById('onBtn'))}});
 for(let i=0;i<30;i++){await p.waitForTimeout(1500);const s=await S().catch(e=>({e:e.message.slice(0,80)}));if(s.reg||s.menu&&!s.boot){console.log(T(),JSON.stringify(s));break}if(i==29)console.log(T(),'довго',JSON.stringify(s))}
 await p.screenshot({path:path.join(__dirname,'shot/site1.jpg'),type:'jpeg',quality:80});console.log(T(),'запитів',n,'помилки',JSON.stringify(E),'відмови',JSON.stringify([...new Set(F)].slice(0,8)),JSON.stringify(R.slice(0,8)));await b.close()})().catch(e=>{console.log('FAIL',e.message.slice(0,300));process.exit(1)});
