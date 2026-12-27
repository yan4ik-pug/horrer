// ---- light on the weapon in the hands: the sharp shadow of the map falls on it; on computers also the shadow of the weapon and the hands on themselves (0) and a soft one of the sky above (1)
const GS={k:[1.5,.34,.2,.26],N:1024,r:.72,on:0,d:null,gn:-1,rt:[],tx:[0,1].map(()=>new THREE.Texture()),M:[0,1].map(()=>({value:new THREE.Matrix4()})),C:null,S:null,b:null,sg:{value:0},v:null,L:[]};
const GSF=`uniform highp sampler2DShadow shm,gs0,gs1;uniform mat4 smM,gm0,gm1;uniform vec4 smP;uniform float sg;
vec2 gunSh(vec3 N){if(sg<.5)return vec2(1.);float s=1.,k=1.;vec3 e=(smM*vec4(cameraPosition+(vW-cameraPosition)*.5+N*smP.x*.5,1.)).xyz;vec2 b=abs(e.xy-.5);
if(smP.z>.5&&max(b.x,b.y)<.49){e.z-=smP.w;s=TAPS;}
`,GS1='texture(shm,e)',GS4='(texture(shm,e+vec3(.35,.92,0.)*smP.y)+texture(shm,e+vec3(-.92,.35,0.)*smP.y)+texture(shm,e+vec3(-.35,-.92,0.)*smP.y)+texture(shm,e+vec3(.92,-.35,0.)*smP.y))*.25',
 GSO=`vec3 o=(gm0*vec4(vW+N*.0028,1.)).xyz;o.z-=.0008;const vec3 t=vec3(1./1024.,-1./1024.,0.);s*=(texture(gs0,o)+texture(gs0,o+t.xxz*vec3(1.2,.5,0.))+texture(gs0,o+t.yxz*vec3(.5,1.2,0.))+texture(gs0,o+t.yyz*vec3(1.2,.5,0.))+texture(gs0,o+t.xyz*vec3(.5,1.2,0.)))*.2;
o=(gm1*vec4(vW+N*.007,1.)).xyz;o.z-=.003;k=0.;for(int i=0;i<8;i++){float a=float(i)*2.4+.6,r=sqrt((float(i)+.5)/8.)*.03;k+=texture(gs1,o+vec3(cos(a)*r,sin(a)*r,-r*.35));}k=mix(.28,1.,k*.125);
`;
// the material of the menu becomes the material of the match: same pictures, its own light
function gunMat(m){if(!GL2||!m||!m.uniforms||!m.uniforms.srf)return m;let c=m.userData.gv;if(c)return c;const f=GSF.replace('TAPS',touch?GS1:GS4)+(touch?'':GSO)+'return vec2(s,k);}\n';
 c=new THREE.ShaderMaterial({uniforms:Object.assign({},m.uniforms,{shm:V2SU.shm,smM:V2SU.smM,smP:V2SU.smP,gs0:{value:GS.tx[0]},gs1:{value:GS.tx[1]},gm0:GS.M[0],gm1:GS.M[1],sg:GS.sg}),vertexShader:m.vertexShader,side:m.side,extensions:{shaderTextureLOD:true,derivatives:true},
  fragmentShader:m.fragmentShader.replace('void main(){',f+'void main(){').replace('vec3 am=mix(gd,sk,N.y*.5+.5);','vec2 gz=gunSh(N);vec3 am=mix(gd,sk*gz.y,N.y*.5+.5);e*=(.4+.6*gz.y)*(.72+.28*gz.x);').replace('float nl=max(dot(N,sD),0.);','float nl=max(dot(N,sD),0.)*gz.x;')});
 c.userData={w:1,of:m,f:m.userData.f};return m.userData.gv=c}
const gunMats=o=>o.traverse(q=>{if(q.isMesh&&!Array.isArray(q.material))q.material=gunMat(q.material)});
// a picture of depths with one point, "no shadow": stands in where nothing was drawn
function gsNone(){const g=GL2,S=GS,n=BM.gn|0;if(S.d&&S.gn===n)return S.d;S.gn=n;S.on=0;const t=S.d=g.createTexture();R.state.activeTexture(g.TEXTURE14);R.state.bindTexture(g.TEXTURE_2D,t);g.texImage2D(g.TEXTURE_2D,0,g.DEPTH_COMPONENT16,1,1,0,g.DEPTH_COMPONENT,g.UNSIGNED_SHORT,new Uint16Array([65535]));for(const [k,v] of [[g.TEXTURE_MIN_FILTER,g.NEAREST],[g.TEXTURE_MAG_FILTER,g.NEAREST],[g.TEXTURE_COMPARE_MODE,g.COMPARE_REF_TO_TEXTURE],[g.TEXTURE_COMPARE_FUNC,g.LEQUAL]])g.texParameteri(g.TEXTURE_2D,k,v);S.tx.forEach(x=>gsSet(x,t));return t}
function gsSet(x,t){const p=R.properties.get(x);p.__webglTexture=t;p.__webglInit=true}
function gsLit(){const g=GL2,p=R.properties.get(V2SU.shm.value),t=gsNone();if(V2SU.smP.value.z<.5||!p.__webglTexture)gsSet(V2SU.shm.value,t);GS.sg.value=1}
// before the world is drawn: the weapon, seen from the sun and from the sky
function gunShd(){if(!GL2||touch)return;const S=GS,on=V2PS.on&&V2.m?1:0,g=GL2;if(!on){if(S.on){S.on=0;S.tx.forEach(x=>gsSet(x,gsNone()))}return}
 if(!S.C){S.C=new THREE.OrthographicCamera(-S.r,S.r,S.r,-S.r,0,3);S.C.layers.set(7);S.b=new THREE.MeshBasicMaterial({colorWrite:false,side:THREE.DoubleSide});S.B=new THREE.Matrix4().set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1);S.v=new THREE.Vector3()}
 const L=S.L;L.length=0;gunHold.traverseVisible(o=>{if(!o.isMesh)return;const m=o.material;if(Array.isArray(m)||m.transparent)return;let d=S.b;if(m.uniforms&&m.uniforms.wq){d=m.userData.dm;if(!d)d=m.userData.dm=new THREE.ShaderMaterial({uniforms:{pw:m.uniforms.pw,wq:m.uniforms.wq},vertexShader:m.vertexShader,fragmentShader:'void main(){gl_FragColor=vec4(1.);}',colorWrite:false,side:THREE.DoubleSide})}o.layers.enable(7);L.push(o,m,d)});
 for(let i=0;i<L.length;i+=3)L[i].material=L[i+2];const C=S.C,c=S.v.set(.04,-.08,-.42).applyQuaternion(cam.quaternion).add(cam.position),I=R.info.autoReset,a=R.autoClear;R.autoClear=false;
 for(let k=0;k<2;k++){let t=S.rt[k];if(!t){t=S.rt[k]=new THREE.WebGLRenderTarget(S.N,S.N,{minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter,format:THREE.RedFormat,stencilBuffer:false});const d=t.depthTexture=new THREE.DepthTexture(S.N,S.N,THREE.UnsignedShortType);d.minFilter=d.magFilter=THREE.LinearFilter}
  if(k){C.position.set(c.x,c.y+1.5,c.z);C.up.set(0,0,1)}else{C.position.copy(WU.sD.value).multiplyScalar(1.5).add(c);C.up.set(0,1,0)}C.lookAt(c);C.updateMatrixWorld(true);S.M[k].value.multiplyMatrices(S.B,C.projectionMatrix).multiply(C.matrixWorldInverse);
  R.setRenderTarget(t);R.clear(true,true,false);R.render(gunScene,C);if(!k)R.info.autoReset=false;
  const p=R.properties.get(t.depthTexture).__webglTexture;if(R.properties.get(S.tx[k]).__webglTexture!==p){gsSet(S.tx[k],p);R.state.activeTexture(g.TEXTURE14);R.state.bindTexture(g.TEXTURE_2D,p);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_COMPARE_MODE,g.COMPARE_REF_TO_TEXTURE);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_COMPARE_FUNC,g.LEQUAL)}}
 R.setRenderTarget(null);R.info.autoReset=I;R.autoClear=a;S.on=1;for(let i=0;i<L.length;i+=3)L[i].material=L[i+1];L.length=0}
