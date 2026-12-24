// side view and top view of the knives with a grid of 1 cm: node ks.js tag "[[kt,skin],…]" [page]
const {chromium}=require('playwright');const path=require('path'),fs=require('fs');const S='/tmp/claude-0/s/820588600785/scratchpad';const [,,tag,LS,PG]=process.argv,L=JSON.parse(LS);
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader']});const p=await b.newPage({viewport:{width:900,height:300},deviceScaleFactor:1});p.on('pageerror',e=>console.log('ERR',e.message));
await p.route('https://game.test/**',r=>{const u=new URL(r.request().url()).pathname;const f=/^\/(test|testA|testB|old)\.html$/.test(u)||u.startsWith('/n/')?path.join(S,u):path.join('/home/user/horrer',u);r.fulfill({path:f}).catch(()=>r.abort())});
await p.goto('https://game.test/'+(PG||'testA.html'));await p.waitForTimeout(1500);
const out=await p.evaluate(async L=>{const T=_T,o=[];const KG=T.KGL||{6:['kuk',.4,.8],0:['kn0',.34,.67],1:['kn1',.36,.5],2:['kn2',.3,.5],3:['kn3',.22,.8],4:['kn4',.36,.61],5:['kn5',.34,.5],7:['kn6',.32,.58],8:['kn5',.34,.5]};
const cv=document.createElement('canvas');cv.width=1440;cv.height=L.length*420;const x=cv.getContext('2d');x.fillStyle='#222';x.fillRect(0,0,cv.width,cv.height);
const RR=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});RR.setSize(1440,420);RR.setPixelRatio(1);RR.setClearColor(0x2a2d33);
let r=0;for(const [kt,sk] of L){const [k,len,bf]=KG[kt],g=T.gG(k);g.computeBoundingBox();const bb=g.boundingBox,s=len/(bb.max.z-bb.min.z),im=new Image();await new Promise(q=>{im.onload=q;im.onerror=q;im.src='/sk/'+sk+'.jpg'});const tx=new THREE.Texture(im);tx.flipY=false;tx.needsUpdate=true;
 const ok=im.width>0,m=new THREE.Mesh(g,new THREE.MeshPhongMaterial({map:ok?tx:null,color:ok?0xffffff:0x9a9a9a,side:2,shininess:20})),G=new THREE.Group();m.scale.setScalar(s);m.position.set(-(bb.min.x+bb.max.x)/2*s,-(bb.min.y+bb.max.y)/2*s,-(bb.min.z+bf*(bb.max.z-bb.min.z))*s);G.add(m);
 const sc=new THREE.Scene();sc.add(G);sc.add(new THREE.HemisphereLight(0xffffff,0x888888,.75));const d=new THREE.DirectionalLight(0xffffff,.6);d.position.set(-1,1,.4);sc.add(d);
 const gr=new THREE.BufferGeometry(),P=[];for(let i=-32;i<=20;i++)P.push(0,-.09,i*.01,0,.09,i*.01);for(let i=-9;i<=9;i++)P.push(0,i*.01,-.32,0,i*.01,.2);gr.setAttribute('position',new THREE.Float32BufferAttribute(P,3));const li=new THREE.LineSegments(gr,new THREE.LineBasicMaterial({color:0x4a5a4a}));li.position.x=.2;sc.add(li);
 // from the left (the blade looks left), 0.30 m wide; below: from the top
 const z0=-.30,z1=.18,w=z1-z0,h=w*420/1440,cam=new THREE.OrthographicCamera(-w/2,w/2,h/2,-h/2,.01,5);cam.position.set(-1,0,(z0+z1)/2);cam.up.set(0,1,0);cam.lookAt(0,0,(z0+z1)/2);
 RR.setViewport(0,0,1440,420);RR.setScissorTest(false);RR.render(sc,cam);
 x.drawImage(RR.domElement,0,r*420);x.fillStyle='#fff';x.font='16px sans-serif';x.fillText('kt'+kt+' '+k+' skin '+sk+' len '+len,8,r*420+18);r++}
return cv.toDataURL('image/jpeg',.9)},L);fs.writeFileSync('qk/'+tag+'.jpg',Buffer.from(out.split(',')[1],'base64'));await b.close()})()
