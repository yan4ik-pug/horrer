// painted skins: every weapon and knife has a colour picture and a surface picture (roughness, metal, glow), light comes from the map and from a small mirrored world
const WU={env:{value:null},sD:{value:new THREE.Vector3(.45,.75,.35).normalize()},sC:{value:new THREE.Color(.95,.9,.8)},sk:{value:new THREE.Color(.5,.54,.6)},gd:{value:new THREE.Color(.24,.21,.17)},cD:{value:new THREE.Vector3(0,.3,1).normalize()},cC:{value:new THREE.Color(.3,.3,.31)},fl:{value:new THREE.Color(0,0,0)},ex:{value:1}};
const WVS=`varying vec2 vUv;varying vec3 vN,vW;
void main(){vUv=uv;vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;vN=mat3(modelMatrix)*normal;gl_Position=projectionMatrix*viewMatrix*w;}`;
const WFS=`uniform sampler2D map,srf;uniform samplerCube env;uniform vec3 sD,sC,sk,gd,cD,cC,fl;uniform float ex;varying vec2 vUv;varying vec3 vN,vW;
//DEF
vec3 fc(vec3 x){return (x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);}
vec3 film(vec3 x){float m=max(x.r,max(x.g,x.b))+1e-4;vec3 k=x*(fc(vec3(m)).x/m);x=mix(fc(x),k,.62);return sqrt(clamp(x,0.,1.));}
float ggx(float nh,float a){float d=nh*nh*(a-1.)+1.;return a/(3.1416*d*d);}
void main(){vec3 t=texture2D(map,vUv).rgb,s=texture2D(srf,vUv).rgb,gl=vec3(0.);
//ANIM
vec3 a=t*t;float ro=clamp(s.r,.09,1.),me=s.g;vec3 V=normalize(cameraPosition-vW),N=normalize(vN);if(dot(N,V)<0.)N=-N;float nv=clamp(dot(N,V),.03,1.);
vec3 F=mix(vec3(.045),a*1.05+.01,me),D=a*(1.-me*.68);vec3 e=textureCubeLodEXT(env,reflect(-V,N),ro*5.2).rgb;e=e*e*(1.+2.2*e*e);
vec4 r=ro*vec4(-1.,-.0275,-.572,.022)+vec4(1.,.0425,1.04,-.04);float k=min(r.x*r.x,exp2(-9.28*nv))*r.x+r.y;vec2 AB=vec2(-1.04,1.04)*k+r.zw;
vec3 am=mix(gd,sk,N.y*.5+.5);vec3 c=D*am+e*(F*AB.x+AB.y)*(am*.55+.45*dot(am,vec3(.33)));
float al=max(ro*ro*ro*ro,.0016);vec3 H=normalize(sD+V);float nl=max(dot(N,sD),0.);c+=sC*nl*(D+F*min(ggx(max(dot(N,H),0.),al)*.25,6.));
H=normalize(cD+V);nl=max(dot(N,cD),0.);c+=cC*nl*(D+F*min(ggx(max(dot(N,H),0.),al)*.25,4.));
c+=D*fl*max(dot(N,V),0.);c+=a*s.b*2.6+gl;gl_FragColor=vec4(film(c*ex),1.);}`;
// moving skins: the effect is counted in the space of the model and shown only on the painted places (third channel of the surface picture)
const ANF=`uniform vec3 uC1,uC2,uC3;uniform float uTm,uSeed,uAx,uS,uH;varying vec3 vOP;
float h3(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fbm(vec3 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*n3(p);p=p*2.03+vec3(1.7,9.2,3.1);a*=.5;}return s;}
vec2 vor(vec3 p){vec3 i=floor(p),f=fract(p);float d1=8.,d2=8.;for(int z=-1;z<=1;z++)for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec3 g=vec3(float(x),float(y),float(z));vec3 o=vec3(h3(i+g),h3(i+g+13.1),h3(i+g+27.3));float d=length(g+o-f);if(d<d1){d2=d1;d1=d;}else if(d<d2)d2=d;}return vec2(d1,d2);}`;
const WAN=[`float g=smoothstep(.45,.5,fbm(P*1.5));float pu=.5+.5*sin(T*3.);pc=mix(uC1,uC2,g);sEm=g*(.3+1.4*pu);`,
`float h=fract(q.x*1.2-T*.25+n*.2);pc=.5+.5*cos(6.2832*(h+vec3(0.,.33,.67)));sEm=.35;sMet=.5;sRgh=.25;`,
`float f=fbm(P*1.3+vec3(0.,-T*.35,T*.1));float c=smoothstep(.45,.75,f);pc=mix(uC1,mix(uC2,uC3,c),smoothstep(.35,.5,f));sEm=c*1.6;`,
`float l=smoothstep(.05,0.,abs(fbm(P*2.+vec3(T*1.7,0.,T*.5))-.5));float fl=step(.3,fract(sin(floor(T*12.)*43.7)*91.3));pc=mix(uC1,uC2,l);sEm=l*2.5*fl;`,
`float s=sin(q.x*uS*6.-T*4.);pc=mix(uC1,uC2,smoothstep(-.2,.2,s));sEm=smoothstep(.6,1.,s)*.6;`,
`pc=uC1*(.6+.4*fbm(P*.7))+uC2*.3*smoothstep(.5,.8,fbm(P*.5+2.));float h=h3(floor(P*9.));float tw=step(.94,h)*(.5+.5*sin(T*(2.+h*6.)+h*30.));pc+=uC3*tw*1.5;sEm=tw*2.+.1;`,
`vec2 p=q.xy*uS*vec2(6.,3.);float cl=floor(p.x);float sp=.6+h3(vec3(cl,1.,2.))*1.4;float y=fract(p.y*.25+T*sp*.3+h3(vec3(cl,3.,4.)));float ch=step(.5,h3(vec3(cl,floor(p.y*2.),floor(T*6.))));float tr=pow(y,6.);pc=uC1+uC2*tr*(.4+.6*ch);sEm=tr*1.8;`,
`float b=smoothstep(.06,0.,abs(fract(q.x*.8-T*.4)-.5));pc=mix(uC1,uC2,.3+.2*n)+uC3*b;sEm=b*2.;sMet=.6;`,
`float k=.5+.5*sin(T*1.5);pc=mix(uC1,uC2,clamp(mix(n,k,.7),0.,1.));sEm=k*.3;sMet=.6;sRgh=.25;`,
`float v=sin(q.x*uS*3.+T)+sin(q.y*uS*4.-T*1.3)+sin((q.x+q.y)*uS*2.+T*.7)+sin(length(q.xy*uS*3.)-T*2.);pc=.5+.5*cos(v*1.2+vec3(0.,2.,4.));pc=mix(pc,uC2,.3);sEm=.5;`,
`float f=fbm(vec3(q.x*uS*2.,q.y*uS*3.-T*1.6,q.z*uS)+uSeed);float fl=f-ty*.4+.15;float k=smoothstep(.35,.6,fl);pc=mix(uC1,mix(uC2,uC3,smoothstep(.55,.8,fl)),k);sEm=k*1.5;`,
`pc=mix(uC1,uC2,fbm(P*.9));float g=h3(floor(P*20.)+floor(T*4.));float sp=step(.97,g);pc+=sp*uC3*2.;sEm=sp*3.;sMet=.8;sRgh=.2;`,
`float sl=.5+.5*sin(q.y*uS*40.-T*6.);float fl=.85+.15*sin(T*23.)*sin(T*7.);pc=uC2*(.4+.6*sl)*fl+uC1;sEm=.9*sl*fl;sRgh=.1;sMet=.1;`,
`vec2 v=vor(P*1.6+vec3(0.,-T*.5,0.));float bub=smoothstep(.12,.0,v.x);pc=mix(uC1,uC2,fbm(P+T*.1));pc=mix(pc,uC3,bub);sEm=bub*1.5+.2;`,
`float ph=fract(T*1.1);float hb=exp(-ph*18.)+.6*exp(-max(0.,ph-.18)*18.)*step(.18,ph);pc=mix(uC1,uC2,smoothstep(.4,.6,fbm(P*1.2)));pc+=uC2*hb*.4;sEm=hb*2.;`,
`float w=sin(q.x*uS*2.+fbm(P*.6+vec3(T*.2))*6.);float b=smoothstep(.3,1.,w);pc=mix(uC1,mix(uC2,uC3,.5+.5*sin(T+q.x*3.)),b);sEm=b*1.1;`,
`vec2 bl=floor(q.xy*uS*vec2(3.,8.));float r=h3(vec3(bl,floor(T*5.)));vec3 bs=mix(uC1,uC2,step(.5,fbm(P)));pc=r>.88?uC3:r>.8?vec3(1.)-bs:bs;sEm=step(.8,r)*1.4;`,
`float sw=smoothstep(.08,0.,abs(fract(q.x*.6+q.y*.3-T*.3)-.5));pc=mix(uC1,uC2,fbm(P*1.5)*.6)+uC3*sw;sEm=sw*1.5;sMet=.9;sRgh=.18;`,
`vec2 d=fract(q.xy*uS*.35)-.5;float r=length(d);float an=atan(d.y,d.x);float sw=sin(an*3.+r*18.-T*2.);pc=mix(uC1,uC2,smoothstep(.2,1.,sw)*max(0.,1.-r*1.6));float s=step(.985,h3(floor(P*14.)));pc+=s*uC3;sEm=.3+s*2.+smoothstep(.5,1.,sw)*.5;`,
`vec2 p=q.xy*uS*4.+vec2(T*.8,T*.4);float ch=mod(floor(p.x)+floor(p.y),2.);pc=mix(uC1,uC2,ch);sEm=ch*.2;`,
`float r=length(q.xy*uS*2.-vec2(uS));float ri=.5+.5*sin(r*8.-T*4.);pc=mix(uC1,uC2,smoothstep(.3,.7,ri));sEm=ri*.5;`,
`vec2 p=q.xy*uS*5.;vec2 f=fract(p)-.5;float h=h3(vec3(floor(p),1.));float pu=.5+.5*sin(T*3.+h*6.28);float d=smoothstep(.25*pu+.06,.05*pu,length(f));pc=mix(uC1,uC2,d);sEm=d*1.6*pu;`,
`vec2 p=q.xy*uS*vec2(10.,2.);float cl=floor(p.x);float y=fract(p.y+T*(1.5+h3(vec3(cl,5.,1.)))+h3(vec3(cl,2.,2.)));float dr=smoothstep(.0,.12,y)*smoothstep(.3,.12,y)*step(.5,h3(vec3(cl,7.,3.)));pc=mix(uC1,uC2,.25+.2*n)+uC3*dr;sEm=dr*1.2;`,
`float a1=fbm(P*.9+vec3(T*.15)),b1=fbm(P*1.3+5.-vec3(T*.12));pc=mix(uC1,uC2,smoothstep(.46,.5,a1));pc=mix(pc,uC3,smoothstep(.55,.59,b1));sRgh=.6;`,
`float w=q.y/max(.001,uH)+.08*sin(q.x*uS*3.-T*3.);pc=w>.5?vec3(.1,.37,.82):vec3(1.,.84,0.);pc*=.85+.15*sin(q.x*uS*3.-T*3.+1.);sEm=.12;`];
function wMat(map,srf,sk,geo){const U=Object.assign({map:{value:map},srf:{value:srf}},WU);let vs=WVS,fs=WFS,key='wpn';
 if(sk){const s=psStyle(sk),bb=geo.boundingBox||(geo.computeBoundingBox(),geo.boundingBox),sz=bb.getSize(new THREE.Vector3()),mx=Math.max(sz.x,sz.y,sz.z)||1,a=Math.min(WAN.length,sk.an)-1;
  Object.assign(U,{uTm:PSTM,uC1:{value:s.c1},uC2:{value:s.c2},uC3:{value:s.c3},uSeed:{value:s.seed},uAx:{value:sz.z>sz.x?1:0},uS:{value:s.S},uH:{value:sz.y/mx},uBm:{value:bb.min.clone()},uBs:{value:1/mx}});
  vs='uniform vec3 uBm;uniform float uBs;varying vec3 vOP;'+WVS.replace('vUv=uv;','vUv=uv;vOP=(position-uBm)*uBs;');
  fs=WFS.replace('//DEF',ANF).replace('//ANIM','{vec3 q=uAx>.5?vOP.zyx:vOP;vec3 P=q*uS+uSeed;float n=fbm(P),T=uTm,ty=q.y/max(.001,uH),sEm=0.,sMet=.12,sRgh=.42;vec3 pc=uC1;{'+WAN[a]+'}\nfloat mk=smoothstep(.45,.9,s.b);t=mix(t,clamp(pc,0.,1.)*clamp(t.g/.62,.25,1.3),mk);s=vec3(mix(s.r,sRgh,mk*.85),mix(s.g,min(sMet,.8),mk),0.);gl=pc*pc*sEm*mk*1.1;}');key+=a}
 const m=new THREE.ShaderMaterial({uniforms:U,vertexShader:vs,fragmentShader:fs,side:THREE.DoubleSide,extensions:{shaderTextureLOD:true}});m.userData.w=1;return m}
// the mirrored world: sky, bright horizon, dark ground, a few lamps
function mkEnv(top,hor,gnd,sun,sd,lamps){const n=64,F=[];for(let f=0;f<6;f++){const c=document.createElement('canvas');c.width=c.height=n;const x=c.getContext('2d'),I=x.createImageData(n,n),d=I.data;
 for(let j=0;j<n;j++)for(let i=0;i<n;i++){const u=(i+.5)/n*2-1,v=(j+.5)/n*2-1,l=1/Math.sqrt(1+u*u+v*v),p=f==0?[1,-v,-u]:f==1?[-1,-v,u]:f==2?[u,1,v]:f==3?[u,-1,-v]:f==4?[u,-v,1]:[-u,-v,-1],X=p[0]*l,y=p[1]*l,Z=p[2]*l,az=Math.atan2(Z,X),o=(j*n+i)*4;let k=1,t;
  if(y>0){t=1-Math.exp(-y*4.5);const b=.5+.5*Math.sin(az*3+1)*Math.sin(az*7);if(y<.06+.16*b)k=.34+.1*b}else t=1-Math.exp(y*5);
  const s=Math.max(0,X*sd[0]+y*sd[1]+Z*sd[2]),q=Math.pow(s,24)*.8+Math.pow(s,200)*2;let L=0;for(const w of lamps){const g=1-Math.max(Math.abs(Math.atan2(Math.sin(az-w[0]),Math.cos(az-w[0])))/w[2],Math.abs(y-w[1])/w[3]);if(g>0)L+=w[4]*Math.min(1,g*3)}
  for(let e=0;e<3;e++){const C=(y>0?hor[e]*(1-t)+top[e]*t:hor[e]*.5*(1-t)+gnd[e]*t)*k+sun[e]*q+L;d[o+e]=Math.min(255,Math.sqrt(Math.max(0,C))*204)}d[o+3]=255}x.putImageData(I,0,0);F.push(c)}const t=new THREE.CubeTexture(F);t.generateMipmaps=true;t.minFilter=THREE.LinearMipmapLinearFilter;t.needsUpdate=true;return t}
const WLP=[[1.2,.45,.5,.22,1.6],[-2.2,.5,.35,.2,1.1]];
// one picture pair per skin, loaded when the skin is first shown; the oldest unused ones are thrown away
const SKT=new Map(),SKM=new Map(),SKU=[],SKPH=[[70,72,78],[120,90,0]].map(c=>{const t=new THREE.DataTexture(new Uint8Array([...c,255]),1,1,THREE.RGBAFormat);t.needsUpdate=true;return t});
function skTx(f){let e=SKT.get(f);if(!e){e={f,a:null,b:null,ms:[],t:0};SKT.set(f,e);['','_m'].forEach((x,i)=>{const im=new Image(),u='sk/'+f+x+'.jpg?v=1';let n=0;
  im.onload=()=>{const go=()=>{if(e.dead)return;const t=new THREE.Texture(im);t.flipY=false;t.anisotropy=4;t.needsUpdate=true;e[i?'b':'a']=t;SKU.push(t);if(e.a&&e.b)e.ms.forEach(m=>{m.uniforms.map.value=e.a;m.uniforms.srf.value=e.b})};im.decode?im.decode().then(go,go):go()};
  im.onerror=()=>{if(n++<5)setTimeout(()=>{im.src=u+'&r='+n},600*n)};im.src=u});setTimeout(skTrim,6000)}e.t=performance.now();return e}
function skMat(f,sk,k){const key=sk?f+'|'+sk.id:f,e=skTx(f);let m=SKM.get(key);if(m)return m;const ok=e.a&&e.b;m=wMat(ok?e.a:SKPH[0],ok?e.b:SKPH[1],sk,sk&&glGeo(k).g);m.userData.f=f;m.userData.k=key;e.ms.push(m);SKM.set(key,m);return m}
function skTrim(){if(SKT.size<=9)return;const use=new Set(),f=o=>{if(o.material)[].concat(o.material).forEach(m=>{if(m.userData.f)use.add(m.userData.f)})},now=performance.now();gunScene.traverse(f);IV.g.traverse(f);PV.g.traverse(f);
 for(const e of [...SKT.values()].sort((a,b)=>a.t-b.t)){if(SKT.size<=7)break;if(use.has(e.f)||now-e.t<5000)continue;SKT.delete(e.f);e.dead=1;[e.a,e.b].forEach(t=>t&&t.dispose());e.ms.forEach(m=>{SKM.delete(m.userData.k);m.dispose()})}}
// pictures go to the video memory one per frame
function skUp(){const t=SKU.shift();if(t)try{R.initTexture(t)}catch(e){}}
function glSkinMat(k,id){const sk=SK[id];if(!sk||id<2||DEF.includes(id))return glMatV(k);return skMat(sk.an?'a_'+k:''+id,sk.an?sk:null,k)}
function glMatV(k){return skMat(k=='kn0'?'19':k,null,k)}
function gG(k){return glGeo(k).g}
// light of the weapon in the hands: the sun and the sky of the map, darker inside, the flash of the shot
const WUE=[];function wuTick(){const L=LOOK[mapI],f=GUNL.f,l=x=>x*x,hx=c=>[l((c>>16&255)/255),l((c>>8&255)/255),l((c&255)/255)];if(WU.m!==mapI||!WU.env.value){WU.m=mapI;const s=WU.sD.value.copy(sun.position).normalize();
  if(!WUE[mapI]){const t=hx(L.mid),h=hx(L.hor);WUE[mapI]=mkEnv(t.map(v=>v*1.15+.06),h.map(v=>v*1.35+.1),L.gnd.map(v=>l(v)*.42),L.sun.slice(0,3).map(v=>v*1.5),[s.x,s.y,s.z],WLP)}WU.env.value=WUE[mapI];WU.st=0}
 const a=.42+.24*f;WU.sC.value.setRGB(L.sun[0],L.sun[1],L.sun[2]).multiplyScalar(.04+1.02*f);WU.sk.value.setRGB(...L.sky).lerp(GUNL.w,.5).multiplyScalar(a);WU.gd.value.setRGB(...L.gnd).lerp(GUNL.w,.25).multiplyScalar(a*.5);
 WU.cD.value.set(-.35,.5,.8).applyQuaternion(cam.quaternion).normalize();WU.cC.value.setRGB(.96,.98,1).multiplyScalar(.36);const q=gunFlash.intensity*.55;WU.fl.value.setRGB(q,q*.62,q*.3)}
// light of the menu: a studio
let WUS=null;function wuStudio(){if(!WUS)WUS=mkEnv([.55,.72,1.],[1.15,1.05,.95],[.16,.13,.1],[1.6,1.45,1.2],[.45,.75,-.35],WLP);WU.m=-1;WU.env.value=WUS;WU.sD.value.set(.4,.75,-.6).normalize();WU.sC.value.setRGB(1.05,1,.92);WU.sk.value.setRGB(.6,.64,.7);WU.gd.value.setRGB(.32,.3,.28);WU.cD.value.set(0,.3,-1).normalize();WU.cC.value.setRGB(.42,.42,.44);WU.fl.value.setRGB(0,0,0)}
