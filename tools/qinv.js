// invisible walls in doorways: node qinv.js map  -> every door open, rays through the middle of the opening from both sides at several heights; what stops them within 1.6 m
const {chromium}=require('playwright');const path=require('path');const [,,m,PG]=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--disable-gpu-vsync']});const p=await b.newPage({viewport:{width:200,height:100},deviceScaleFactor:1});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://game.test/**',r=>{const u=new URL(r.request().url()).pathname;const f=/^\/(test|testA|testB|old)\.html$/.test(u)||u.startsWith('/n/')?path.join(__dirname,u):path.join('/home/user/horrer',u);r.fulfill({path:f}).catch(()=>r.abort())});
await p.goto('https://game.test/'+(PG||'testA.html'));await p.waitForFunction(()=>window._T&&_T.BM,null,{timeout:40000});await p.evaluate(m=>{window.__hold=1;document.getElementById('giftPop')?.remove();document.getElementById('menu').style.display='grid';document.querySelector(`#mapSel [data-m="${m}"]`).click();document.querySelector('#modeSel [data-g="1"]').click();document.getElementById('go').click()},+m);
await p.waitForFunction(()=>_T.BM.want<0||_T.BM.m,null,{timeout:60000,polling:100});await p.waitForTimeout(300);
const d=await p.evaluate(()=>{const T=_T,m=T.BM.m,B=m.BX,O=[];const V=T.cam.position.constructor;
m.dr.D.forEach((d,i)=>{const a=d.ai>.8?d.ai:d.ao>.8?-d.ao:0;const s=Math.sin(d.a0||0);});
m.dr.D.forEach((d,i)=>{const keys=Object.keys(d);if(i==0)O.push(keys.join(' '));const ang=(d.ai||0)>.8?d.ai:-(d.ao||0);T.v2dset(m,d,ang);const L=d.L,y0=d.y;let nx,nz;const c=Math.cos(d.r??d.th??0);
// normal of the doorway from the header row
const h=T.BM.m.h&&T.BM.m.h.dor?T.BM.m.h.dor[i]:null;const A=h?h.a:(d.ry??d.a??0);nx=Math.sin(A);nz=Math.cos(A);const tx=Math.cos(A),tz=-Math.sin(A);
let n=0,bad={};for(const side of[-1,1])for(const u of[-.3,-.15,0,.15,.3])for(const y of[.5,1,1.5]){const ox=d.x+tx*u*d.W/1.2-nx*side*1.3,oz=d.z+tz*u*d.W/1.2-nz*side*1.3;const t=T.v2ray(ox,y0+y,oz,nx*side,0,nz*side,2.6);n++;if(t>=0){const b=T.__rh?T.__rh.b:-1;const w=T.wallRay(new V(ox,y0+y,oz),new V(nx*side,0,nz*side),2.6);const k=T.RHT?T.RHT.b:'?';const key=k+':'+(w?w.object.v2s.k:'');bad[key]=(bad[key]||0)+1}}
if(Object.keys(bad).length)O.push([i,+d.x.toFixed(2),+d.y.toFixed(2),+d.z.toFixed(2),'W',d.W,d.u?'gate':'',bad,Object.keys(bad).map(k=>+k.split(':')[0]).filter(k=>k>=0).map(k=>[k,...Array.from(B.slice(k*12,k*12+11)).map(v=>+v.toFixed(2)),k<m.nb?'box':k<m.nd?'ramp':'leaf'].join(' '))])});return O});
d.forEach(x=>console.log(JSON.stringify(x)));console.log('errors',JSON.stringify([...new Set(errs)].slice(0,4)));await b.close()})()
