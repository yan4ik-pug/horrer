// the ray over triangles: build time, memory, time of a ray, agreement with a plain search: node bt/trt.js map
const {chromium}=require('playwright');const path=require('path');const m=+process.argv[2];
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--disable-gpu-vsync']});const p=await b.newPage({viewport:{width:480,height:240}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://game.test/**',r=>{const u=new URL(r.request().url()).pathname;const f=/^\/(test|testA|testB|old)\.html$/.test(u)||u.startsWith('/n/')?path.join(__dirname,'..',u):path.join('/home/user/horrer',u);r.fulfill({path:f}).catch(()=>r.abort())});
await p.goto('https://game.test/testA.html');await p.waitForFunction(()=>window._T&&_T.BM,null,{timeout:40000});await p.evaluate(m=>{window.__hold=1;document.querySelector(`#mapSel [data-m="${m}"]`).click();document.querySelector('#modeSel [data-g="1"]').click();document.getElementById('go').click()},m);
await p.waitForFunction(()=>_T.BM.want<0||_T.BM.m,null,{timeout:60000,polling:100});
const d=await p.evaluate(()=>{const T=_T,m=T.BM.m,t=m.tr;if(!t)return'no tr';const mb=Object.values(t).reduce((s,v)=>s+(v&&v.byteLength||0),0)/1e6,o={mb:+mb.toFixed(1),things:t.OK.length,heaps:t.HT.length,cells:t.TI.length,wallTris:t.WI.length/3,libTris:t.LX.length/3};
// eyes: walkable squares
const N=m.na*m.nb_,E=[];for(let q=0;q<4000&&E.length<400;q++){const k=Math.random()*N*m.nl|0;const v=m.nH[k];if(!v)continue;const c=k%N;E.push([m.nx+((c/m.nb_|0)+.5)/2,(v-1)/20-3+1.6,m.nz+(c%m.nb_+.5)/2])}
const Q=[];for(const e of E)for(let k=0;k<25;k++){const a=Math.random()*6.283,s=(Math.random()-.5)*.6,c=Math.cos(s);Q.push([...e,-Math.sin(a)*c,s,-Math.cos(a)*c])}
let h=0,x=performance.now();const A=[];for(const q of Q){const r=T.v2tri(...q,0,150);A.push(r);if(r>=0)h++}o.us=+((performance.now()-x)/Q.length*1000).toFixed(1);x=performance.now();let bx=0,fr=0,bk=0;for(let i=0;i<Q.length;i++){const q=Q[i],r=T.v2ray(...q,150);if(r>=0){bx++;const s=A[i]<0?150:A[i];if(r<s-.3)fr++;if(s<r-.5)bk++}}o.boxus=+((performance.now()-x)/Q.length*1000).toFixed(1);o.rays=Q.length;o.hit=h;o.boxhit=bx;o.boxInAir=+(100*fr/bx).toFixed(2);o.seenNoBox=+(100*bk/Q.length).toFixed(2);
// a plain search over all things for some rays
let bad=0,mx=0;const G=T.THREE_||null;for(let i=0;i<Q.length;i+=101){const q=Q[i];let best=150;for(let k=0;k<t.OK.length;k++){}const s=t.TO,ti=t.TI;}
x=performance.now();for(let i=0;i<2000;i++){const q=Q[i];T.v2tri(q[0],q[1],q[2],0,-1,0,0,.3)}o.shortus=+((performance.now()-x)/2000*1000).toFixed(1);return o});
console.log(m,JSON.stringify(d),JSON.stringify([...new Set(errs)].slice(0,3)));await b.close()})()
