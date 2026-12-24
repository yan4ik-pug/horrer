// picture of a skin case: node cbox.js front.png out.png '#edge' '#light' '#body' : a rugged box with metal corners, latches and glowing edges
const {chromium}=require('playwright');const path=require('path'),fs=require('fs');const [,,FR,OUT,EC,LC,BC,MC]=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader']});const p=await b.newPage({viewport:{width:400,height:300}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.route('https://game.test/**',r=>{const u=new URL(r.request().url()).pathname;if(u=='/')return r.fulfill({contentType:'text/html',body:'<script src="/three.js"></script>'});r.fulfill({path:u=='/three.js'?path.join(__dirname,'../n/node_modules/three/build/three.min.js'):path.resolve(FR)}).catch(()=>r.abort())});
await p.goto('https://game.test/');
const d=await p.evaluate(async({EC,LC,BC,MC})=>{const T=THREE,W=1140,H=1080,c=document.createElement('canvas'),R=new T.WebGLRenderer({canvas:c,antialias:true,alpha:true,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(W,H,false);R.outputEncoding=T.sRGBEncoding;R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.25;
 const S=new T.Scene(),X=new T.Group();S.add(X);const C=new T.PerspectiveCamera(27,W/H,.1,50);C.position.set(-1.42,.86,3.95);C.lookAt(-.045,-.055,-.12);
 // light: a small studio
 {const E=new T.Scene(),bx=(x,y,z,w,h,d,col,k)=>{const m=new T.Mesh(new T.BoxGeometry(w,h,d),new T.MeshBasicMaterial({color:new T.Color(col).multiplyScalar(k)}));m.position.set(x,y,z);E.add(m)};E.add(new T.Mesh(new T.SphereGeometry(20,16,12),new T.MeshBasicMaterial({color:0x10131a,side:T.BackSide})));bx(0,9,2,9,.3,5,'#ffffff',8);bx(-9,2,3,.3,6,7,LC,8);bx(-4,2,9,2.4,5,.3,'#ffffff',4);bx(6,-2,8,1.4,5,.3,LC,5);bx(9,1,4,.3,4,5,'#ffffff',2.4);bx(0,3,10,7,2,.3,'#ffffff',1.7);bx(0,-6,3,14,.2,8,EC,.7);S.environment=new T.PMREMGenerator(R).fromScene(E,.03).texture}
 const L=new T.DirectionalLight(0xffffff,1.3);L.position.set(-2,3,4);S.add(L);const L2=new T.PointLight(new T.Color(EC),2.2,6);L2.position.set(-1.6,-.6,1.6);S.add(L2);
 // worn metal
 const wear=(base,seed)=>{const q=document.createElement('canvas');q.width=q.height=512;const x=q.getContext('2d');x.fillStyle=base;x.fillRect(0,0,512,512);let s=seed;const rn=()=>(s=(s*16807)%2147483647)/2147483647;for(let i=0;i<2600;i++){x.fillStyle=`rgba(${rn()<.5?'255,255,255':'0,0,0'},${rn()*.07})`;const r=1+rn()*rn()*26;x.beginPath();x.ellipse(rn()*512,rn()*512,r,r*.5,rn()*3,0,7);x.fill()}for(let i=0;i<90;i++){x.strokeStyle=`rgba(255,255,255,${.05+rn()*.16})`;x.lineWidth=.6+rn();const a=rn()*512,e=rn()*512;x.beginPath();x.moveTo(a,e);x.lineTo(a+rn()*90-45,e+rn()*36-18);x.stroke()}const t=new T.CanvasTexture(q);t.wrapS=t.wrapT=T.RepeatWrapping;t.encoding=T.sRGBEncoding;return t};
 const mt=(col,ro,me,seed,rep=1)=>{const t=wear(col,seed);t.repeat.set(rep,rep);return new T.MeshStandardMaterial({map:t,roughness:ro,metalness:me})};
 const M1=mt(BC,.36,.62,7),M2=mt(MC,.30,.88,11),M3=mt('#16181d',.5,.5,5),GL=new T.MeshBasicMaterial({color:new T.Color(LC)}),GLe=[];
 const oct=(w,h,q)=>{const s=new T.Shape(),a=w/2,b=h/2;s.moveTo(-a+q,-b);s.lineTo(a-q,-b);s.lineTo(a,-b+q);s.lineTo(a,b-q);s.lineTo(a-q,b);s.lineTo(-a+q,b);s.lineTo(-a,b-q);s.lineTo(-a,-b+q);s.closePath();return s};
 const ext=(s,d,bv,m,z=0,x=0,y=0,g=X)=>{const e=new T.ExtrudeGeometry(s,{depth:d,bevelEnabled:bv>0,bevelThickness:bv,bevelSize:bv,bevelSegments:2,curveSegments:6});e.translate(x,y,z);const o=new T.Mesh(e,m);g.add(o);return o};
 const poly=P=>{const s=new T.Shape();P.forEach((q,i)=>i?s.lineTo(...q):s.moveTo(...q));s.closePath();return s};
 // body and lid: a tall box, the picture covers the whole front
 const D=.70,Y0=-.66,Y1=.30,Y2=.335,Y3=.62;
 ext(poly([[-.82+.12,Y0],[.82-.12,Y0],[.82,Y0+.12],[.82,Y1],[-.82,Y1],[-.82,Y0+.12]]),D,.026,M1,-D);ext(poly([[-.82,Y2],[.82,Y2],[.82,Y3-.13],[.69,Y3],[-.69,Y3],[-.82,Y3-.13]]),D,.026,M1,-D);ext(poly([[-.80,Y1-.01],[.80,Y1-.01],[.80,Y2+.01],[-.80,Y2+.01]]),D-.03,0,M3,-D+.015);
 // the plate of the lid with grooves
 {ext(poly([[-.26,Y2+.05],[.26,Y2+.05],[.22,Y3-.05],[-.22,Y3-.05]]),.022,.008,M2,.02);for(let i=-3;i<=3;i++)ext(oct(.030,.115,.008),.012,.004,i%2?GL:M3,.046,i*.060,(Y2+Y3)/2)}
 for(let i=0;i<4;i++){const o=ext(oct(.46,.050,.014),.018,.005,M2);o.rotation.y=-Math.PI/2;o.position.set(-.848,-.52+i*.095,-D/2)}
 for(let i=-1;i<=1;i++){const o=ext(oct(.20,D-.10,.03),.02,.008,M2);o.rotation.x=-Math.PI/2;o.position.set(i*.36,Y3+.024,-D/2)}
 // the frame and the picture
 const FW=1.50,FH=.88,FY=(Y0+Y1)/2-.005;{const o=oct(FW,FH,.13),h=oct(FW-.075,FH-.075,.112);o.holes.push(h);ext(o,.030,.012,M2,.024,0,FY)}
 const tx=await new Promise(q=>new T.TextureLoader().load('/f.png',q));tx.encoding=T.sRGBEncoding;tx.anisotropy=8;{const a=FW-.06,b_=FH-.06,g=new T.ShapeGeometry(oct(a,b_,.115)),P=g.attributes.position,U=g.attributes.uv;for(let i=0;i<P.count;i++)U.setXY(i,P.getX(i)/a+.5,P.getY(i)/b_+.5);const m=new T.Mesh(g,new T.MeshStandardMaterial({map:tx,roughness:.52,metalness:.0,envMapIntensity:.30,emissive:0xffffff,emissiveMap:tx,emissiveIntensity:.66}));m.position.set(0,FY,.040);X.add(m)}
 // corner guards
 for(const [sx,sy] of [[-1,-1],[1,-1],[-1,1],[1,1]]){const a=.846,yb=sy<0?Y0-.026:Y3+.026,P=[[a,yb-sy*.30],[a,yb-sy*.115],[a-.115,yb],[a-.34,yb],[a-.34,yb-sy*.085],[a-.155,yb-sy*.085],[a-.085,yb-sy*.155],[a-.085,yb-sy*.30]].map(q=>[q[0]*sx,q[1]]);ext(poly(sx*sy>0?P:P.slice().reverse()),D+.06,.012,M2,-D-.02);
  const r=new T.Mesh(new T.CylinderGeometry(.016,.016,.02,10),M3);r.rotation.x=Math.PI/2;r.position.set(sx*(a-.27),yb-sy*.043,.058);X.add(r);const r2=r.clone();r2.position.set(sx*(a-.043),yb-sy*.23,.058);X.add(r2)}
 // latches over the slit between the lid and the body
 for(const x of [-.47,.47]){ext(oct(.225,.34,.035),.040,.012,M2,.03,x,.335);ext(oct(.145,.15,.025),.026,.008,M3,.076,x,.290);ext(oct(.165,.070,.018),.052,.008,M2,.072,x,.435);ext(oct(.110,.020,.007),.008,0,GL,.106,x,.287)}
 // the handle on the side
 {const g=new T.Group();g.position.set(-.852,.12,-D/2);X.add(g);for(const z of [-.17,.17]){const o=new T.Mesh(new T.BoxGeometry(.06,.12,.065),M2);o.position.set(-.012,.0,z);g.add(o)}const q=new T.CatmullRomCurve3([new T.Vector3(-.03,.02,-.17),new T.Vector3(-.085,-.06,-.165),new T.Vector3(-.095,-.12,-.11),new T.Vector3(-.095,-.12,.11),new T.Vector3(-.085,-.06,.165),new T.Vector3(-.03,.02,.17)]);g.add(new T.Mesh(new T.TubeGeometry(q,30,.025,8),M3))}
 // glowing edges
 const ln=(P,r=.0075)=>{for(let i=0;i+1<P.length;i++){const a=new T.Vector3(...P[i]),b=new T.Vector3(...P[i+1]),d=b.clone().sub(a),l=d.length(),o=new T.Mesh(new T.CylinderGeometry(r,r,l,6),GL);o.position.copy(a).add(b).multiplyScalar(.5);o.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),d.normalize());X.add(o)}};
 {const z=.050,q=.125,a=FW/2-.002,b0=FY-FH/2+.002,b1=FY+FH/2-.002;ln([[-a+q,b0,z],[a-q,b0,z],[a,b0+q,z],[a,b1-q,z],[a-q,b1,z],[-a+q,b1,z],[-a,b1-q,z],[-a,b0+q,z],[-a+q,b0,z]],.0068);
  ln([[-.44,Y0-.030,.026],[.44,Y0-.030,.026]],.010);ln([[-.44,Y3+.030,.024],[.44,Y3+.030,.024]],.010);for(const s_ of [-1,1]){ln([[s_*.852,Y0+.33,.024],[s_*.852,Y3-.33,.024]],.009)}ln([[-.852,Y0+.33,-D-.02],[-.852,Y3-.33,-D-.02]],.008);ln([[-.78,Y0-.030,-D+.08],[-.78,Y0-.030,-.09]],.008);ln([[-.78,Y3+.030,-D+.10],[-.78,Y3+.030,-.10]],.008);ln([[-.848,(Y1+Y2)/2,-D+.02],[-.848,(Y1+Y2)/2,-.01]],.006);ln([[-.35,(Y1+Y2)/2,.018],[.35,(Y1+Y2)/2,.018]],.006)}
 const shot=()=>{const o=document.createElement('canvas');o.width=W;o.height=H;o.getContext('2d').drawImage(c,0,0);return o};
 R.setClearColor(0,0);R.render(S,C);const A=shot();
 // the same, only what glows
 const keep=[];S.traverse(o=>{if(o.isMesh&&o.material!==GL){keep.push([o,o.material]);o.material=new T.MeshBasicMaterial({color:0})}});R.render(S,C);const G=shot();keep.forEach(([o,m])=>o.material=m);
 X.scale.y=-1;X.position.y=2*(Y0-.034);S.traverse(o=>{if(o.isMesh)o.material.side=T.DoubleSide});R.render(S,C);const B=shot();
 const o=document.createElement('canvas');o.width=W;o.height=H;const x=o.getContext('2d');let g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,'#0a0c11');g.addColorStop(.62,'#12151c');g.addColorStop(.74,'#0b0d12');g.addColorStop(1,'#050609');x.fillStyle=g;x.fillRect(0,0,W,H);
 const gl=(X_,Y_,r,col,a,sy=1)=>{x.save();x.translate(X_,Y_);x.scale(1,sy);const q=x.createRadialGradient(0,0,0,0,0,r);q.addColorStop(0,col);q.addColorStop(1,'transparent');x.globalAlpha=a;x.fillStyle=q;x.fillRect(-r,-r,r*2,r*2);x.restore()};x.globalCompositeOperation='lighter';gl(W*.5,H*.36,760,EC,.62,.8);gl(W*.16,H*.90,470,EC,.75,.30);gl(W*.84,H*.92,520,EC,.85,.28);gl(W*.5,H*.97,600,LC,.35,.12);let s=9;const rn=()=>(s=(s*16807)%2147483647)/2147483647;for(let i=0;i<34;i++)gl(rn()*W,rn()*H*.7,90+rn()*230,EC,.05+rn()*.06,.6);x.globalCompositeOperation='source-over';
 x.save();x.globalAlpha=.55;x.filter='blur(5px) brightness(.9)';x.drawImage(B,0,0);x.restore();g=x.createLinearGradient(0,H*.88,0,H);g.addColorStop(0,'rgba(5,6,9,0)');g.addColorStop(1,'rgba(5,6,9,.7)');x.fillStyle=g;x.fillRect(0,H*.88,W,H*.12);
 x.drawImage(A,0,0);x.globalCompositeOperation='lighter';for(const [r,a] of [[4,.9],[14,.9],[40,.95],[90,.6]]){x.filter=`blur(${r}px)`;x.globalAlpha=a;x.drawImage(G,0,0)}x.filter='none';x.globalAlpha=1;
 return o.toDataURL('image/png')},{EC,LC,BC,MC});fs.writeFileSync(OUT,Buffer.from(d.split(',')[1],'base64'));await b.close()})()
