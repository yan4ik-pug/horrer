# the weapon in the hands: shadows on it, slides that move, a real sight on the «Вихор»
# 1. light
sub("if(WARM.g)warmEnd(0);if(gun.visible&&!VIC.on&&(!TI.on||ML.on)&&(state==='play'||state==='end')){gunHold.position.copy(cam.position);gunHold.quaternion.copy(cam.quaternion);wuTick();vcTick();R.autoClear=false;R.clearDepth();R.render(gunScene,VC);if(WARM.s)warmEnd(1)}preview()}",
 "if(WARM.g)warmEnd(0);if(gv){R.autoClear=false;R.clearDepth();R.render(gunScene,VC);if(WARM.s)warmEnd(1)}preview()}")
sub("_tr.r=null} R.autoClear=true;skyD.position.copy(cam.position);drawWorld();","_tr.r=null}\n const gv=gun.visible&&!VIC.on&&(!TI.on||ML.on)&&(state==='play'||state==='end');if(gv){gunHold.position.copy(cam.position);gunHold.quaternion.copy(cam.quaternion);wuTick();vcTick();gunShd()}\n R.autoClear=true;skyD.position.copy(cam.position);drawWorld();")
sub("WU.sC.value.setRGB(L.sun[0],L.sun[1],L.sun[2]).multiplyScalar(.04+1.02*f);","if(GL2)gsLit();WU.sC.value.setRGB(L.sun[0],L.sun[1],L.sun[2]).multiplyScalar(GL2&&V2SU.smP.value.z>.5?1.06:.04+1.02*f);")
sub("flash.visible=false;gun.add(WMG,HND,flash);klBuild(t=='knife'&&kt==3)}","flash.visible=false;gun.add(WMG,HND,flash);gunMats(gun);klBuild(t=='knife'&&kt==3);if(KL.on)gunMats(KL.g)}")
# 2. parts of the models: the slide [1], what is left out or what is a third part [2]; the last number: fine welding
sub("de:[[-.1,.1,-.15,.01,-.02,.07]],usp:[null,null,[-.0185,.0185,.0475,.0705,-.0565,-.0425]]","de:[[-.0145,.0145,-.1405,-.112,-.003,.0585],null,[-.005,.005,-.026,.016,.054,.078]],g17:[null,[-.0155,.0155,-.0205,.0245,-.1485,.0725],null,1],usp:[null,[-.024,.024,-.0078,.072,-.126,.0905],[-.0185,.0185,.0475,.0705,-.0565,-.0425]]")
sub("m4:[[-.1,.1,-.17,-.03,-.15,-.02]],m4s:","m4:[[-.1,.1,-.17,-.03,-.15,-.02],null,[-.0245,.0215,.1025,.1725,.0125,.0815]],m4s:")
sub("B_=B[2]?1e4:1e3","B_=k!='m4'&&(B[2]||B[3])?1e4:1e3")
sub("B.forEach((w,i)=>{if(!w||kd[q])return;","[2,1,0].forEach(i=>{const w=B[i];if(!w||kd[q])return;")
sub("for(let t=u.start;t<u.start+u.count;t+=3){const q=I[kf(fd(id[at(t)]))];","for(let t=u.start;t<u.start+u.count;t+=3){let kq=kf(fd(id[at(t)]));if(k=='de'&&!kq&&cutDe(X,at(t),at(t+1),at(t+2)))kq=2;const q=I[kq];")
sub("function cutG(k,g,o){","""// the slide of the «Орел» is one piece with its frame: it is told by its place, the barrel that goes into it stays
function cutDe(X,...V){let b=1;for(const i of V){const x=X[i*3],y=X[i*3+1],z=X[i*3+2];if(z<-.0308||y<-.0202)return 0;if(!(Math.abs(z+.0245)<.0004&&Math.abs(x)<.0153&&y>-.0005))b=0}return!b}
function cutG(k,g,o){""")
sub("[1,2].forEach(i=>{if(!C[i])return;","[1,2,3].forEach(i=>{if(!C[i]||i>2&&k!='de')return;")
sub("if(i==1)MAG=G;else PMP=G","if(i==1)MAG=G;else if(i==2)PMP=G;else{HAM=G;G.position.set(0,-.019,.063);m.position.y+=.019;m.position.z-=.063}")
sub("let MAG=null,PMP=null,SHL=null;","let MAG=null,PMP=null,SHL=null,HAM=null;")
sub("MAG=PMP=SHL=SHR=null;const w=W[wi]","MAG=PMP=SHL=SHR=HAM=null;const w=W[wi]")
sub("[MAG,PMP,SHL].forEach(g=>g&&g.traverse(o=>K.add(o)))","[MAG,PMP,SHL,HAM].forEach(g=>g&&g.traverse(o=>K.add(o)))")
sub("MGB={isk:","MGB={deagle:[-.082,.0285,.0225,.112,.0455,-.07],isk:")
# what the slides leave open
sub("if(MAG&&MGB[t]){","if(t=='deagle'){const s=flatMat('dr',[108,110,114],.34,1),d=flatMat('dd',[34,35,38],.5,.8);ex([[-.02,-.0204],[.0238,-.0204],[.0238,.014],[.0205,.0182],[-.02,.0182]],.0215,s,.002);box(.0305,.0016,.108,d,0,-.0213,.012)}\n if(t=='spistol')cyl(.0092,.13,flatMat('dr',[108,110,114],.34,1),0,.0102,-.09);\n if(MAG&&MGB[t]){")
sub("jlo:.045,isk:.05}","jlo:.045,isk:.05,pistol:.046,spistol:.042,deagle:.04},SLK={isk:.05,jlo:.045,pistol:.046,spistol:.042,deagle:.04}")
sub("if(VMT=='isk'&&!(ammo[wi]>0))bz=Math.max(bz,.05*(1-SS(.585,.61,u)));","if(SLK[VMT]&&!(ammo[wi]>0))bz=Math.max(bz,SLK[VMT]*(1-SS(.812,.835,u)));if(HAM)HAM.rotation.x=.75*Math.min(1,bz/.03);")
# 3. the sight
sub("if(t=='rifle2'){const rr=new THREE.MeshBasicMaterial({color:0xff2a2a}),bk=new THREE.MeshLambertMaterial({color:0x1a1a1a});box(.03,.014,.08,bk,0,RDY,-.02);box(.04,.046,.06,bk,0,RDY+.03,-.02);box(.03,.03,.004,rr,0,RDY+.032,-.051)}}","if(t=='rifle2')optic(.185,-.052);if(t=='spistol')opGlass(new THREE.PlaneGeometry(.0366,.0226),0,.059,-.0495,.0183)}")
sub("rifle2:[.0003,.16125,-.44,-.0014,.16125,.0475]","rifle2:[0,.185,-.1,0,.185,0]")
sub("const a=scoped?(w.m=='spistol'&&ADSK>.9&&!(reloadT>0)?2:1):w.t=='sniper'?1:0;","const a=scoped||w.t=='sniper'?1:0;")
sub("function buildGun(){","""// a body of revolution along the barrel: rows [z,r,z,r] from the back edge outside to the front and back inside, every row has edges of its own
function rev(S,n=40){const P=[],N=[],I=[];for(const [a,r,b,q] of S){const o=P.length/3,l=Math.hypot(b-a,q-r)||1,nz=(q-r)/l,nr=(a-b)/l;for(let j=0;j<=n;j++){const t=j/n*6.283185,c=Math.cos(t),s=Math.sin(t);P.push(c*r,s*r,a,c*q,s*q,b);N.push(c*nr,s*nr,nz,c*nr,s*nr,nz);if(j<n){const k=o+j*2;I.push(k,k+1,k+2,k+1,k+3,k+2)}}}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(new Float32Array(P.length/3*2),2));g.setIndex(I);return g}
// the glass of a sight. The point lies far away: it is seen only along the barrel and moves with the weapon, not with the glass
let OGM=null;function opGlass(g,x,y,z,r){if(!OGM)OGM=new THREE.ShaderMaterial({uniforms:{env:WU.env,op:{value:new THREE.Vector4()}},transparent:true,depthWrite:false,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,extensions:{shaderTextureLOD:true,derivatives:true},
 vertexShader:'varying vec3 vP,vE,vW,vN;void main(){vec4 q=modelViewMatrix*vec4(position,1.);mat3 m=mat3(modelViewMatrix);vE=-(modelViewMatrix[3].xyz*m)/dot(m[0],m[0]);vP=position;vW=(modelMatrix*vec4(position,1.)).xyz;vN=mat3(modelMatrix)*vec3(0.,.16,1.);gl_Position=projectionMatrix*q;}',
 fragmentShader:'uniform samplerCube env;uniform vec4 op;varying vec3 vP,vE,vW,vN;void main(){vec3 d=normalize(vP-vE);vec2 k=d.xy/max(.05,-d.z),q=(vP.xy-op.xy)/op.w;float R=length(k),w=max(length(fwidth(k))*.6,1e-5),s=max(.0021,1.5*w),e=max(abs(q.x),abs(q.y));if(op.z>.5)e=length(q);vec3 V=normalize(cameraPosition-vW),N=normalize(vN);float f=.05+.5*pow(1.-abs(dot(N,V)),3.);vec3 c=textureCubeLodEXT(env,reflect(-V,N),1.6).rgb;c=c*c*f+mix(vec3(.012,.03,.045),vec3(.04,.014,.03),smoothstep(-.7,.9,q.y))*.8;float a=.07+.5*smoothstep(.82,1.,e);c*=1.-.8*smoothstep(.8,1.,e);float o=1.-smoothstep(s-w,s+w,R);c+=vec3(1.,.07,.03)*exp(-R*R/(s*s*7.))*.5;c=mix(c,vec3(1.,.2,.12),o);gl_FragColor=vec4(sqrt(clamp(c,0.,1.))*mix(vec3(.55),vec3(1.),o),max(a,o));}'});
 const m=OGM.clone();m.uniforms.env=WU.env;m.uniforms.op={value:new THREE.Vector4(x,y,g.type=='CircleGeometry'?1:0,r)};g.translate(x,y,z);const o=new THREE.Mesh(g,m);o.renderOrder=5;gun.add(o);return o}
// a sight with a red point: tube, ring, foot on the rail, caps
function optic(y,z){const A=flatMat('oa',[33,34,37],.42,.65),B=flatMat('ob',[20,21,23],.62,.25),D=flatMat('oc',[7,7,8],.92,0),S=flatMat('od',[126,128,132],.3,1),R=.0288,r=.0246,a=z+.047,b=z-.047,put=(g,m,x,Y,Z,ry=0,rx=0)=>{const o=new THREE.Mesh(g,m);o.position.set(x,Y,Z);o.rotation.set(rx,ry,0);gun.add(o);return o};
 put(rev([[a,r+.0009,a,R+.0006],[a,R+.0006,a-.0013,R+.0019],[a-.0013,R+.0019,a-.0095,R+.0019],[a-.0095,R+.0019,a-.011,R],[a-.011,R,b+.015,R],[b+.015,R,b+.0135,R+.0016],[b+.0135,R+.0016,b+.0014,R+.0016],[b+.0014,R+.0016,b,R+.0004],[b,R+.0004,b,r+.0008]],48),A,0,y,0);
 put(rev([[b,r+.0008,b+.003,r],[b+.003,r,a-.003,r],[a-.003,r,a,r+.0009]],48),D,0,y,0);
 // the ring that holds the tube, its ears and screws
 put(rev([[z+.0125,R-.0002,z+.0125,R+.004],[z+.0125,R+.004,z+.0115,R+.005],[z+.0115,R+.005,z-.0115,R+.005],[z-.0115,R+.005,z-.0125,R+.004],[z-.0125,R+.004,z-.0125,R-.0002]],40),B,0,y,0);
 for(const s of [-1,1]){const e=ex([[-.0115,-.0052],[.0115,-.0052],[.0115,.0052],[-.0115,.0052]],.0085,B,.0012);e.position.set(s*(R+.0072),y,z);for(const q of [-1,1])put(new THREE.CylinderGeometry(.0024,.0024,.0118,10),S,s*(R+.0078),y,z+q*.0065)}
 // foot: a clamp on the rail and a neck with a hole
 const f=.1075;let e=ex([[-.034,f],[.034,f],[.034,f+.010],[.0305,f+.0135],[-.0305,f+.0135],[-.034,f+.010]],.0425,A,.0018);e.position.z=z;
 {const s=new THREE.Shape(),h=new THREE.Path(),t=y-R+.002;[[-.027,f+.012],[.027,f+.012],[.0135,t],[-.0135,t]].forEach((p,i)=>i?s.lineTo(...p):s.moveTo(...p));const m=f+.012+(t-f-.012)*.46;[[-.0125,m-.0085],[.0125,m-.0085],[.0072,m+.0085],[-.0072,m+.0085]].forEach((p,i)=>i?h.lineTo(...p):h.moveTo(...p));s.holes.push(h);const g=new THREE.ExtrudeGeometry(s,{depth:.0145,bevelEnabled:true,bevelThickness:.0015,bevelSize:.0012,bevelSegments:1,curveSegments:4});g.translate(0,0,-.00725);put(g,B,0,0,z,Math.PI/2)}
 for(const q of [-1,1])put(new THREE.CylinderGeometry(.0042,.0042,.0462,6),S,0,f+.0052,z+q*.0185).rotation.z=Math.PI/2;
 // caps: battery on the right, turn of the brightness on the left, setting on top
 const cap=(R0,h)=>rev([[h,0,h,R0-.0012],[h,R0-.0012,h-.0012,R0],[h-.0012,R0,0,R0]],24);
 put(cap(.0128,.0175),A,R-.004,y,z-.022,Math.PI/2);put(cap(.0045,.0182),D,R-.004,y,z-.022,Math.PI/2);put(cap(.0102,.0125),A,-R+.004,y,z-.022,-Math.PI/2);put(cap(.0086,.0108),A,0,y+R-.003,z-.022,0,-Math.PI/2);put(cap(.0036,.0114),S,0,y+R-.003,z-.022,0,-Math.PI/2);
 opGlass(new THREE.CircleGeometry(r+.0003,40),0,y,b+.006,r)}
function buildGun(){""")
