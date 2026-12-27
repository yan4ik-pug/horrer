// surfaces lie in one stack of pictures (colour + height), so the whole world is drawn with one program
const V2VS=`#version 300 es
precision highp float;layout(location=0) in vec3 p;layout(location=1) in vec4 n;layout(location=2) in vec2 u;layout(location=3) in vec2 l;layout(location=4) in vec4 c;layout(location=5) in vec4 t;layout(location=6) in vec4 m;
uniform mat4 VP,SM;uniform vec2 S[16];uniform float tm;uniform vec4 sp;out vec3 vP,vN,vS;out vec4 vU,vL,vC,vT,vM;
void main(){vec3 N=vec3(n.xy,1.-abs(n.x)-abs(n.y));if(N.z<0.)N.xy=(1.-abs(N.yx))*vec2(N.x<0.?-1.:1.,N.y<0.?-1.:1.);vN=N;int f=int(m.z+.5);vec2 q=u/512.;float a=S[int(m.x+.5)].x,b=S[int(m.y+.5)].x;vU=vec4(q.x*a,-q.y*a,q.x*b,-q.y*b);
vL=vec4(l,n.z,-n.w);vC=c;vT=vec4(t.rgb*1.30102,t.a);vM=vec4(m.xy,(f&64)!=0?-1.:float(f&15)/15.,(f&32)!=0?1.:0.);vec3 P=p;
#ifdef LEAF
vM.z=0.;if((f&15)!=0)P.xz+=vec2(sin(tm*1.1+p.x*.35+p.z*.22),cos(tm*.9+p.z*.4))*(.008+.035*smoothstep(2.,6.,p.y));
#else
if((f&65)==65){float h=t.a;vT.a=0.;P.xz+=h*h*vec2(sin(tm*6.3+p.x*6.+p.z*3.),cos(tm*7.7+p.z*7.-p.x*4.))*.07;P.y+=h*.10*sin(tm*9.1+p.x*19.+p.z*15.);}
#endif
vP=P;vS=(SM*vec4(P+N/max(length(N),.01)*sp.x,1.)).xyz;gl_Position=VP*vec4(P,1.);}`,V2FS=`#version 300 es
precision highp float;precision highp sampler2DArray;uniform sampler2DArray tx;uniform sampler2D tl,tg,td;uniform highp sampler2DShadow sh,sm;uniform vec4 sp,sb;in vec3 vS;uniform vec2 S[16],G[16];uniform vec3 ey,sd,sc,fc,k0,k1,ts;uniform vec4 fg,tu;uniform vec4 pl[2];uniform vec3 pc[2];in vec3 vP,vN;in vec4 vU,vL,vC,vT,vM;out vec4 o;
vec3 film(vec3 x){x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);x=mix(vec3(dot(x,vec3(.2126,.7152,.0722))),x,tu.z);return pow(clamp(x,0.,1.),vec3(fg.w));}
void main(){float a=floor(vM.x+.5),b=floor(vM.y+.5);vec3 N=normalize(vN)*(gl_FrontFacing?1.:-1.),V=ey-vP;float ds=length(V);V/=ds;int ia=int(a),ib=int(b);vec2 Sa=S[ia],ua=vU.xy,ub=vU.zw;float ow=step(.5,vM.w);bool two=abs(a-b)>.5;
#ifdef HQ
// near things are looked at through the relief: the ray goes on into the surface until it meets it
vec2 gx=dFdx(ua),gy=dFdy(ua);vec3 px=dFdx(vP),py=dFdy(vP),r1=cross(py,N),r2=cross(N,px);float dj=dot(px,r1);vec3 gu=(r1*gx.x+r2*gy.x)/dj,gv=(r1*gx.y+r2*gy.y)/dj;float Dm=Sa.y*.0022/Sa.x;
{float nv=max(dot(N,V),.0),k=Dm*smoothstep(11.,6.,ds)*smoothstep(.02,.25,nv);if(k>.0015){vec2 d=-vec2(dot(gu,V),dot(gv,V))/max(nv,.25)*k/7.,q=ua;float h=1.,H=textureGrad(tx,vec3(q,a),gx,gy).a,h0=1.,H0=H;for(int i=0;i<7&&H<h;i++){h0=h;H0=H;h-=1./7.;q+=d;H=textureGrad(tx,vec3(q,a),gx,gy).a;}float e0=h0-H0,e1=H-h;q-=d*(e1/max(e0+e1,1e-4))*step(1e-5,1.-h);ub+=(q-ua)*S[ib].x/Sa.x;ua=q;}}
vec4 A=textureGrad(tx,vec3(ua,a),gx,gy);
#else
vec4 A=texture(tx,vec3(ua,a));
#endif
#ifdef LEAF
float al=(A.a-.45)/max(fwidth(A.a),.02)+.5;
#ifdef A2C
if(al<.07)discard;
#else
if(al<.5)discard;
#endif
#endif
vec4 B=A;if(two)B=texture(tx,vec3(ub,b));
vec3 lm=texture(tl,vL.xy).rgb,g=texture(tg,vL.xy).rgb;g=mix(g,vC.rgb,ow);vec3 gi=g*g*2.*tu.x;gi=mix(vec3(dot(gi,vec3(.3,.59,.11))),gi,tu.w)+tu.y*vec3(.85,.95,1.1);float sv=mix(lm.r,vC.a,ow),dt=mix(lm.b,1.,ow),mk=mix(lm.g,vT.a,ow);
// near: the sharp shadow; far: the soft one of the picture of light, which does not flicker there
if(ds<sp.z){vec3 e=vS;
#ifdef LEAF
e.z-=sp.w*9.;
#else
e.z-=sp.w;
#endif
#ifdef SOFT
float s=(texture(sh,e+vec3(.35,.92,0.)*sp.y)+texture(sh,e+vec3(-.92,.35,0.)*sp.y)+texture(sh,e+vec3(-.35,-.92,0.)*sp.y)+texture(sh,e+vec3(.92,-.35,0.)*sp.y))*.25;
#else
float s=texture(sh,e);
#endif
#ifdef PPL
vec3 b=vec3(vS.xy*sb.xy+sb.zw,e.z);vec2 r=abs(b.xy-.5);float R=max(r.x,r.y);if(R<.49){
#ifdef SOFT
const float j=.0006;float t=(texture(sm,b+vec3(.35,.92,0.)*j)+texture(sm,b+vec3(-.92,.35,0.)*j)+texture(sm,b+vec3(-.35,-.92,0.)*j)+texture(sm,b+vec3(.92,-.35,0.)*j))*.25;
#else
float t=texture(sm,b);
#endif
s=min(s,mix(t,1.,smoothstep(.40,.49,R)));}
#endif
vec2 q=abs(e.xy-.5);sv=mix(s,sv,max(smoothstep(.49,.499,max(q.x,q.y)),smoothstep(sp.z*.55,sp.z,ds)));}
gi*=mix(ts,vec3(1.),sv);
float w=two?smoothstep(-.12,.12,mk-.25-.55*A.a+(B.a-.5)*.25)*step(.02,mk):0.;
float nl=dot(N,sd);vec2 r=mix(mix(vL.zw*.6,vec2(0.,-.75),(1.-abs(N.y))*(1.-ow*.6)),vL.zw,sv*step(0.,nl))*.0022;
#ifdef HQ
float dh=(textureGrad(tx,vec3(ua+r,a),gx,gy).a-A.a)*Sa.y;
float nr=1.;
#else
// far away neither the relief nor the grain is looked at
float nr=smoothstep(44.,30.,ds),dh=0.;if(nr>0.)dh=(texture(tx,vec3(ua+r,a)).a-A.a)*Sa.y*nr;
#endif
if(two&&nr>0.)dh=mix(dh,(texture(tx,vec3(ub+r,b)).a-B.a)*S[ib].y*nr,w);
vec3 c=mix(A.rgb*vT.rgb,B.rgb*mix(vec3(1.),vT.rgb,.35),w)*mix(.74,1.,dt);c*=c;vec2 gg=mix(G[ia],G[ib],w);
#ifdef LEAF
dh=0.;float L=(max(nl,0.)*.8+max(-nl,0.)*.45+.12)*sv;gi*=1.15;gg.y=0.;
#else
if(nr>0.)c*=1.+(texture(td,ua/Sa.x*1.9).r-.5)*gg.x*nr;float L=clamp(nl-dh,0.,1.5)*smoothstep(-.02,.1,nl)*sv;
#endif
gi*=clamp(1.-dh*.9,.5,1.5)*mix(.6,1.,dt);vec3 q=vM.z<0.?c*3.:c*(sc*L+gi);
#ifdef HQ
// real slope of the relief for the gloss
vec3 Nb=N;if(ds<26.){float e=max(length(gx),length(gy))+.0007,hx=textureGrad(tx,vec3(ua+vec2(e,0.),a),gx,gy).a-A.a,hy=textureGrad(tx,vec3(ua+vec2(0.,e),a),gx,gy).a-A.a;Nb=normalize(N-(gu*hx+gv*hy)*(Dm/e)*smoothstep(26.,14.,ds));}
#else
vec3 Nb=normalize(N-(sd-N*nl)*dh*.6);
#endif
float z=max(vM.z,gg.y*(.35+.9*A.a)*(1.-w*.4));
if(z>.03){float f=.04+.8*pow(1.-max(dot(Nb,V),0.),5.);vec3 R=reflect(-V,Nb);float oc=min(1.,dot(gi,vec3(.8)));q+=mix(k0,k1,1.-exp(-max(R.y,0.)*5.))*oc*f*z*step(.01,vM.z+gg.y*.5)+sc*sv*smoothstep(0.,.2,nl)*pow(max(dot(R,sd),0.),14.+200.*z)*z*z*1.6;}
q*=fg.z;for(int i=0;i<2;i++){vec3 d=pl[i].xyz-vP;float e=length(d),t=max(1.-e*pl[i].w,0.);q+=c*pc[i]*(t*t*(.25+.75*max(dot(N,d)/max(e,.01),0.)));}
q=film(q);float sf=max(-dot(V,sd),0.);sf*=sf;sf*=sf;q=mix(q,fc+sc*.09*sf*sf,smoothstep(fg.x,fg.y,ds));q+=(fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5)/255.;
#ifdef A2C
o=vec4(q,min(al,1.));
#else
// nothing in the fourth number: here corners may be darkened
o=vec4(q,0.);
#endif
}`;
// the sea: two moving nets of waves, the sky in them, the sun, foam along the walls
const V2WV=`#version 300 es
precision highp float;layout(location=0) in vec2 p;layout(location=1) in vec4 a;uniform mat4 VP;uniform float y;out vec3 vP;out vec4 vA;void main(){vP=vec3(p.x/64.,y,p.y/64.);vA=a;gl_Position=VP*vec4(vP,1.);}`,V2WF=`#version 300 es
precision highp float;precision highp sampler2DArray;uniform sampler2DArray tx;uniform vec3 ey,sd,sc,fc,k0,k1,wc;uniform vec4 fg,tu;uniform float tm,ly;in vec3 vP;in vec4 vA;out vec4 o;
vec3 film(vec3 x){x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);x=mix(vec3(dot(x,vec3(.2126,.7152,.0722))),x,tu.z);return pow(clamp(x,0.,1.),vec3(fg.w));}
void main(){vec2 q=vP.xz;vec3 V=ey-vP;float ds=length(V);V/=ds;vec4 A=texture(tx,vec3(q/7.+tm*vec2(.016,.009),ly)),B=texture(tx,vec3(q.yx/19.+tm*vec2(-.006,.008),ly));
vec2 s=((A.rg-.5)*.34+(B.rg-.5)*.46)*mix(1.,.45,smoothstep(8.,90.,ds));vec3 N=normalize(vec3(-s.x,1.,-s.y));float nv=max(dot(N,V),0.),F=.02+.60*pow(1.-nv,5.);vec3 R=reflect(-V,N);R.y=abs(R.y);
vec3 sk=mix(k0,k1,1.-exp(-(R.y+.10)*6.))*mix(.18,1.,vA.y),c=wc*(sc*vA.x*(.55+.5*A.a)+k1*1.6*vA.y)*(.7+.6*B.a);float rs=max(dot(R,sd),0.);
float f=smoothstep(.70,.95,A.a*.42+B.a*.38+vA.z*.42)*vA.z,T=0.,a=1.;vec3 cs=vec3(0.);
#ifdef CLEAR
if(vA.w>.004){/* the deeper the look goes through the water, the less of the bottom is left; net of light on the bottom */T=pow(vA.w,1./max(nv,.16))*(1.-F);f*=.35;a=mix(1.-T,1.,f*.75);vec2 h=q-V.xz/max(V.y,.3)*.45;float k=texture(tx,vec3(h/2.3+tm*vec2(.021,-.013),ly)).a,j=texture(tx,vec3(h.yx/3.1-tm*vec2(.017,.012),ly)).a;cs=sc*vA.x*T*.30*pow(max(1.-abs(k-j)*2.6,0.),5.);}
#endif
c=mix(c*(1.-F)*(1.-T)+sk*F+cs+sc*vA.x*(pow(rs,320.)*5.+pow(rs,36.)*.10),(sc*vA.x*.45+k1*vA.y*.9),f*.75)/max(a,.05);
c=film(c*fg.z);c=mix(c,fc,smoothstep(fg.x,fg.y,ds));c+=(fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5)/255.;o=vec4(c,mix(a,1.,smoothstep(fg.x,fg.y,ds)));}`;
function v2prog(vs,fs,df=''){const g=GL2,p=g.createProgram(),sh=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s.replace('\n','\n'+df));g.compileShader(o);g.attachShader(p,o);return o},a=sh(g.VERTEX_SHADER,vs),b=sh(g.FRAGMENT_SHADER,fs);g.linkProgram(p);if(!g.getProgramParameter(p,g.LINK_STATUS))throw Error('шейдер: '+(g.getShaderInfoLog(a)||'')+(g.getShaderInfoLog(b)||'')+(g.getProgramInfoLog(p)||''));
 const u={};for(let i=0,n=g.getProgramParameter(p,g.ACTIVE_UNIFORMS);i<n;i++){const k=g.getActiveUniform(p,i).name;u[k.replace('[0]','')]=g.getUniformLocation(p,k)}return{p,u}}
const v2get=(p,v)=>FF(p,v,{p:3,on:n=>{V2.by[p]=n}}).then(b=>{V2.by[p]=b.byteLength;return b}),v2img=async(p,v,q)=>{const l=new Blob([await(q||v2get(p,v))],{type:/webp$/.test(p)?'image/webp':'image/jpeg'});if(window.createImageBitmap)try{return await createImageBitmap(l,{colorSpaceConversion:'none',premultiplyAlpha:'none'})}catch(e){}const t=new Image(),u=URL.createObjectURL(l);t.src=u;try{await t.decode()}catch(e){FF.del(p);throw e}finally{URL.revokeObjectURL(u)}return t};
const v2fr=()=>new Promise(r=>setTimeout(r,0));
function v2t2(im,un){const g=GL2,t=g.createTexture();g.activeTexture(g.TEXTURE0+un);g.bindTexture(g.TEXTURE_2D,t);for(const k of [g.UNPACK_FLIP_Y_WEBGL,g.UNPACK_PREMULTIPLY_ALPHA_WEBGL])g.pixelStorei(k,false);g.pixelStorei(g.UNPACK_COLORSPACE_CONVERSION_WEBGL,g.NONE);g.pixelStorei(g.UNPACK_ALIGNMENT,4);g.texImage2D(g.TEXTURE_2D,0,g.RGBA8,g.RGBA,g.UNSIGNED_BYTE,im);for(const [k,v] of [[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR],[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE]])g.texParameteri(g.TEXTURE_2D,k,v);im.close&&im.close();return t}
function v2grain(){const g=GL2,N=256,A=new Float32Array(N*N),O=new Float32Array(N*N);let s=9;const rn=()=>(s=s*16807%2147483647)/2147483647-.5,T=new Float32Array(N*N);
 // noise of three sizes, each without its slow part, so that it fades into nothing far away
 for(const [r,w] of [[1,1],[2,1.5],[5,2.2]]){for(let i=0;i<N*N;i++)T[i]=rn();const bl=(a,r)=>{for(let ax=0;ax<2;ax++){const st=ax?N:1,b=a.slice();for(let j=0;j<N;j++){const o=ax?j:j*N;let q=0;for(let k=-r;k<=r;k++)q+=b[o+((k+N)%N)*st];for(let i=0;i<N;i++){a[o+i*st]=q/(2*r+1);q+=b[o+((i+r+1)%N)*st]-b[o+((i-r+N)%N)*st]}}}};bl(T,r);const B=T.slice();bl(B,r*3);let e=0;for(let i=0;i<N*N;i++){T[i]-=B[i];e+=T[i]*T[i]}e=w/Math.sqrt(e/N/N);for(let i=0;i<N*N;i++)O[i]+=T[i]*e}
 const U=new Uint8Array(N*N);for(let i=0;i<N*N;i++)U[i]=Math.max(0,Math.min(255,127.5+O[i]*16));const t=g.createTexture();g.activeTexture(g.TEXTURE11);g.bindTexture(g.TEXTURE_2D,t);g.pixelStorei(g.UNPACK_FLIP_Y_WEBGL,false);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);g.pixelStorei(g.UNPACK_ALIGNMENT,1);g.texImage2D(g.TEXTURE_2D,0,g.R8,N,N,0,g.RED,g.UNSIGNED_BYTE,U);g.generateMipmap(g.TEXTURE_2D);for(const [k,v] of [[g.TEXTURE_MIN_FILTER,g.LINEAR_MIPMAP_LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR],[g.TEXTURE_WRAP_S,g.REPEAT],[g.TEXTURE_WRAP_T,g.REPEAT]])g.texParameteri(g.TEXTURE_2D,k,v);g.pixelStorei(g.UNPACK_ALIGNMENT,4);V2.td=t}
async function v2tex(L,step){const g=GL2,N=1024;if(!V2.tex){V2.tex=g.createTexture();g.activeTexture(g.TEXTURE15);g.bindTexture(g.TEXTURE_2D_ARRAY,V2.tex);g.texStorage3D(g.TEXTURE_2D_ARRAY,11,g.RGBA8,N,N,16);for(const [k,v] of [[g.TEXTURE_MIN_FILTER,g.LINEAR_MIPMAP_LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR],[g.TEXTURE_WRAP_S,g.REPEAT],[g.TEXTURE_WRAP_T,g.REPEAT]])g.texParameteri(g.TEXTURE_2D_ARRAY,k,v);const x=g.getExtension('EXT_texture_filter_anisotropic');if(x)g.texParameteri(g.TEXTURE_2D_ARRAY,x.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(touch?4:8,g.getParameter(x.MAX_TEXTURE_MAX_ANISOTROPY_EXT)));
  v2grain();V2.fb=g.createFramebuffer();V2.va0=g.createVertexArray();V2.pt=v2prog('#version 300 es\nout vec2 v;void main(){v=vec2(gl_VertexID&1,gl_VertexID>>1)*2.;gl_Position=vec4(v*2.-1.,0.,1.);}','#version 300 es\nprecision highp float;uniform sampler2D t;in vec2 v;out vec4 o;void main(){o=vec4(textureLod(t,vec2(v.x*.5,v.y),0.).rgb,textureLod(t,vec2(v.x*.5+.5,v.y),0.).r);}');R.resetState()}
 let ch=0;/* files come together, but are unpacked one by one: a phone has little memory */const U=n=>'t2/'+n+'.webp',im=L.map((n,k)=>V2.lay[k]===n?null:V2.im[n]||v2get(U(n),V2TV[n]||1));im.forEach(q=>q&&q.catch(()=>{}));for(let k=0;k<L.length;k++){if(!im[k]){step();continue}const b=await v2img(U(L[k]),V2TV[L[k]]||1,im[k]);await v2fr();const t=v2t2(b,14);g.bindFramebuffer(g.FRAMEBUFFER,V2.fb);g.framebufferTextureLayer(g.FRAMEBUFFER,g.COLOR_ATTACHMENT0,V2.tex,0,k);g.viewport(0,0,N,N);for(const c of [g.BLEND,g.CULL_FACE,g.DEPTH_TEST,g.SCISSOR_TEST,g.STENCIL_TEST])g.disable(c);g.colorMask(true,true,true,true);g.useProgram(V2.pt.p);g.uniform1i(V2.pt.u.t,14);g.bindVertexArray(V2.va0);g.drawArrays(g.TRIANGLES,0,3);g.bindFramebuffer(g.FRAMEBUFFER,null);g.deleteTexture(t);R.resetState();V2.lay[k]=L[k];ch=1;step()}
 if(ch){g.activeTexture(g.TEXTURE15);g.bindTexture(g.TEXTURE_2D_ARRAY,V2.tex);g.generateMipmap(g.TEXTURE_2D_ARRAY);R.resetState()}}
function v2free(m){if(!m)return;const g=GL2;if(m.dr){for(const b of V2BK.L.slice())if(m.dr.D.includes(b.d))v2bfree(b);for(const b of m.dr.xb||[])g.deleteBuffer(b)}g.deleteVertexArray(m.vao);g.deleteBuffer(m.vb);g.deleteBuffer(m.ib);g.deleteTexture(m.tl);g.deleteTexture(m.tg);if(m.sht){V2SU.smP.value.z=0;g.deleteTexture(m.sht);g.deleteFramebuffer(m.shf);m.sht=null}if(m.wn){g.deleteVertexArray(m.wv);g.deleteBuffer(m.wb);g.deleteBuffer(m.wi)}if(m.dr){g.deleteVertexArray(m.dr.va);g.deleteBuffer(m.dr.vb);g.deleteBuffer(m.dr.ib)}m.ok=0}
// how a corner of 32 bytes is read
// the two programs of the map: with the relief that is looked into, with four samples of the shadow (computers) or the light ones
let V2H=touch?0:1;const v2pair=()=>{const h=touch?0:V2H?2:1,k=h*2+V2PS.on,P=V2.ph=V2.ph||[];if(!P[k]){const q=(h?'#define SOFT\n':'')+(h>1?'#define HQ\n':'')+(V2PS.on?'#define PPL\n':'');P[k]=[v2prog(V2VS,V2FS,q),v2prog(V2VS,V2FS,q+'#define LEAF\n'+(V2.ms?'#define A2C\n':''))]}return P[k]};
function v2hq(on){on=touch?0:on?1:0;if(on===V2H)return;V2H=on;if(V2.pr)V2.pr=v2pair()}
function v2att(){const g=GL2;[[3,g.FLOAT,false,0],[4,g.BYTE,true,12],[2,g.SHORT,false,16],[2,g.UNSIGNED_SHORT,true,20],[4,g.UNSIGNED_BYTE,true,20],[4,g.UNSIGNED_BYTE,true,24],[4,g.UNSIGNED_BYTE,false,28]].forEach(([n,t,z,o],k)=>{g.enableVertexAttribArray(k);g.vertexAttribPointer(k,n,t,z,32,o)})}
const V2V=[10,7,5,4,4,5,2],V2TV={wood:2,pwood:2,oak:2,plaster:2,pave:2,dirt:2,conc:2,asph:2,slab:2,moss:2,pavem:2,castle:2}; // versions of the files of every map and of the surfaces
// brings a map: files, surfaces, corners; the menu lives on meanwhile
// how much of the map has come: the size of every file is known beforehand
const V2Z=/*<v2z>*/{m:[],t:{},l:[]}/*</v2z>*/,v2prg=()=>V2.m?1:Math.min(.99,.72*Math.min(1,Object.values(V2.by).reduce((s,n)=>s+n,0)/V2.z)+.28*V2.pg);
async function v2load(i){let n=0;V2.by={};V2.im={};V2.pg=0;V2.z=(V2Z.m[i]||[1]).reduce((s,n)=>s+n,0);(V2Z.l[i]||[]).forEach((q,k)=>{if(V2.lay[k]!==q){V2.z+=V2Z.t[q];(V2.im[q]=v2get('t2/'+q+'.webp',V2TV[q]||1)).catch(()=>{})}});const st=()=>{n++;if(V2.want===i)V2.pg=n/20},br=(()=>{let t=performance.now();return async()=>{if(performance.now()-t>9){await v2fr();t=performance.now()}}})();const J=v2get('m/'+i+'.json',V2V[i]).then(b=>JSON.parse(new TextDecoder().decode(b))),IL=v2img('m/'+i+'l.jpg',V2V[i]),IG=v2img('m/'+i+'g.jpg',V2V[i]);IL.catch(()=>{});IG.catch(()=>{});const o=await J;st();const h=o.h;
 await br();const raw=atob(o.d),Z=new Uint8Array(raw.length);for(let k=0;k<Z.length;k++)Z[k]=raw.charCodeAt(k);await v2fr();const B=new Uint8Array(await new Response(new Blob([Z]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer());const l=Math.hypot(...h.sun),sun=h.sun.map(v=>v/l),m=v2body(h,B);v2nav(h,B,m);await br();
 const G=await v2geo(h,B,sun,br);st();m.tr=await v2trb(m,G.tr,h,br);G.tr=null;await br();const a=await IL,b=await IG;st();if(V2.want!==i)return null;await v2tex(h.lay,st);if(V2.want!==i)return null;
 const g=GL2;if(!V2.pr){V2.ms=g.getContextAttributes().antialias;V2.pr=v2pair()}Object.assign(m,{i,h,sun,RO:G.RO,bb:G.bb,nc:G.nc,nt:G.nt,nv:G.nv,vao:g.createVertexArray(),vb:g.createBuffer(),ib:g.createBuffer(),R0:new Int32Array(G.nc*2),R1:new Int32Array(G.nc*2),n0:0,n1:0,cl:-2,row:-1});
 m.tl=v2t2(a,13);await v2fr();m.tg=v2t2(b,12);R.resetState();await v2fr();g.bindVertexArray(m.vao);g.bindBuffer(g.ARRAY_BUFFER,m.vb);g.bufferData(g.ARRAY_BUFFER,G.buf,g.STATIC_DRAW);v2att();g.bindBuffer(g.ELEMENT_ARRAY_BUFFER,m.ib);g.bufferData(g.ELEMENT_ARRAY_BUFFER,G.IX,g.STATIC_DRAW);g.bindVertexArray(null);
 if(G.dr){const d=m.dr=G.dr;let k=m.nd;d.xb=[];d.wd=Math.max(0,h.lay.indexOf('wood'));m.dlf=[];m.co=new Int16Array(G.nc).fill(-1);for(const q of d.D){for(const l of q.L){l.k=k++;m.dlf.push([q,l])}if(q.g>=0)m.co[q.g]=q.i}d.va=g.createVertexArray();d.vb=g.createBuffer();d.ib=g.createBuffer();g.bindVertexArray(d.va);g.bindBuffer(g.ARRAY_BUFFER,d.vb);g.bufferData(g.ARRAY_BUFFER,d.nv*32,g.DYNAMIC_DRAW);v2att();g.bindBuffer(g.ELEMENT_ARRAY_BUFFER,d.ib);g.bufferData(g.ELEMENT_ARRAY_BUFFER,d.X,g.STATIC_DRAW);d.X=null;g.bindVertexArray(null);for(const q of d.D)for(const l of q.L)if(!l.M.F){v2frac(l.M,q,d);await br()}R.resetState()}
 const SS=new Float32Array(32);h.lay.forEach((n,k)=>{SS[k*2]=1/h.tile[k];SS[k*2+1]=(V2D[n]??.01)/(.0022*h.tile[k])});m.SS=SS;m.GR=new Float32Array(32);h.lay.forEach((n,k)=>{m.GR[k*2]=V2G[n]??.5;m.GR[k*2+1]=V2GL[n]||0});m.sea=h.sea;
 if(h.s.wP){const P=v2sec(h,B,'wP'),A=v2sec(h,B,'wA'),I=v2sec(h,B,'wI'),n=h.s.wP[1];m.wt=0;for(let k=3*n;k<4*n&&!m.wt;k++)if(A[k])m.wt=1;const w=m.wt?'pt2':'pw';V2[w]=V2[w]||v2prog(V2WV,V2WF,m.wt?'#define CLEAR\n':'');m.wp=V2[w];const b=new Int16Array(n*4),u=new Uint8Array(b.buffer);for(let k=0;k<n;k++){b[k*4]=P[k];b[k*4+1]=P[n+k];for(let j=0;j<4;j++)u[k*8+4+j]=A[j*n+k]}m.wv=g.createVertexArray();m.wb=g.createBuffer();m.wi=g.createBuffer();g.bindVertexArray(m.wv);g.bindBuffer(g.ARRAY_BUFFER,m.wb);g.bufferData(g.ARRAY_BUFFER,b,g.STATIC_DRAW);g.enableVertexAttribArray(0);g.vertexAttribPointer(0,2,g.SHORT,false,8,0);g.enableVertexAttribArray(1);g.vertexAttribPointer(1,4,g.UNSIGNED_BYTE,true,8,4);g.bindBuffer(g.ELEMENT_ARRAY_BUFFER,m.wi);g.bufferData(g.ELEMENT_ARRAY_BUFFER,I,g.STATIC_DRAW);g.bindVertexArray(null);m.wn=I.length;m.wl=h.lay.indexOf('water')}
 R.resetState();st();return m}
// from these distances things are drawn simpler
const V2N=[14,45];
// lists in sight: known for every 4 m of the map, then what the camera really looks at
const V2P=new Float32Array(24),V2MT=new THREE.Matrix4(),V2Q=new THREE.Vector3();
function v2see(m,c){const e=c.matrixWorld.elements,k=(Math.floor(e[12]/4)+128)*256+Math.floor(e[14]/4)+128;if(k!==m.cl){m.cl=k;const r=m.pc.get(k);m.row=r==null?-1:r}const E=V2MT.multiplyMatrices(c.projectionMatrix,c.matrixWorldInverse).elements,F=V2P;for(let j=0;j<6;j++){const a=j>>1,s=j&1?-1:1;for(let i=0;i<4;i++)F[j*4+i]=E[i*4+3]+s*E[i*4+a]}
 const o=m.row*m.pw,B=m.bb,O=m.RO,A=m.R0,L=m.R1,X=e[12],Y=e[13],Z=e[14],zo=c.projectionMatrix.elements[5]/1.303,N_=V2LK[m.i].n||V2N,D1=(N_[0]*zo)**2,D2=(N_[1]*zo)**2;let a=0,l=0;for(let c=0;c<m.nc;c++){if(m.row>=0&&!(m.pv[o+(c>>3)]>>(c&7)&1))continue;if(m.co&&m.co[c]>=0){const d=m.dr.D[m.co[c]];if(!d.a&&!d.hl&&!v2din(d.c,X,Y,Z))continue}const b=c*6;let v=1;for(let j=0;j<24;j+=4)if((F[j]>0?B[b+3]:B[b])*F[j]+(F[j+1]>0?B[b+4]:B[b+1])*F[j+1]+(F[j+2]>0?B[b+5]:B[b+2])*F[j+2]+F[j+3]<0){v=0;break}if(!v)continue;const dx=Math.max(B[b]-X,0,X-B[b+3]),dy=Math.max(B[b+1]-Y,0,Y-B[b+4]),dz=Math.max(B[b+2]-Z,0,Z-B[b+5]),d=dx*dx+dy*dy+dz*dz,q=c*10+(d<D1?0:d<D2?4:6),r=c*10+(d<D2?2:8);
  if(O[q+1]){if(a&&A[a-2]+A[a-1]===O[q])A[a-1]+=O[q+1];else{A[a++]=O[q];A[a++]=O[q+1]}}if(O[r+1]){if(l&&L[l-2]+L[l-1]===O[r])L[l-1]+=O[r+1];else{L[l++]=O[r];L[l++]=O[r+1]}}}m.n0=a;m.n1=l;
 const R_=m.dr;if(!R_)return;v2bsee(c);const G=R_.bb,T=R_.R,U=R_.R0;let n=0,w=0;for(let f=0;f<R_.D.length;f++){const c=m.nc+f;if(m.row>=0&&!(m.pv[o+(c>>3)]>>(c&7)&1))continue;const b=f*6;let v=1;for(let j=0;j<24;j+=4)if((F[j]>0?G[b+3]:G[b])*F[j]+(F[j+1]>0?G[b+4]:G[b+1])*F[j+1]+(F[j+2]>0?G[b+5]:G[b+2])*F[j+2]+F[j+3]<0){v=0;break}if(!v)continue;const d=R_.D[f],q=(d.x-X)**2+(d.y+1-Y)**2+(d.z-Z)**2,t=b+(q<D1?0:q<D2?2:4);R_.V[n++]=f;if(w&&U[w-2]+U[w-1]===T[t])U[w-1]+=T[t+1];else{U[w++]=T[t];U[w++]=T[t+1]}}R_.nV=n;R_.n0=w}
const V2M=new THREE.Mesh((()=>{const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(9),3));return g})(),new THREE.MeshBasicMaterial());V2M.frustumCulled=false;V2M.renderOrder=-9;V2M.matrixAutoUpdate=false;V2M.visible=false;V2M.userData.keep=V2M.userData.nobake=1;scene.add(V2M);const V2LP=new Float32Array(8),V2LC=new Float32Array(6);
function v2lamp(k,l){const n=k*4,j=k*3,I=l.intensity;if(I<=0){V2LC[j]=V2LC[j+1]=V2LC[j+2]=0;return}V2Q.setFromMatrixPosition(l.matrixWorld);V2LP[n]=V2Q.x;V2LP[n+1]=V2Q.y;V2LP[n+2]=V2Q.z;V2LP[n+3]=1/l.distance;V2LC[j]=l.color.r*I;V2LC[j+1]=l.color.g*I;V2LC[j+2]=l.color.b*I}
V2M.onAfterRender=(r,s,c)=>{const m=V2.m;if(!m||!m.vao)return;const g=GL2,S=R.state,old=g.getParameter(g.VERTEX_ARRAY_BINDING),e=c.matrixWorld.elements,L=LOOK[m.i],F=scene.fog;v2see(m,c);const dr=m.dr;if(dr)for(let k=0;k<dr.nV;k++){const d=dr.D[dr.V[k]];if(d.dy)v2dput(m,d)}v2lamp(0,mlight);v2lamp(1,FXL);g.bindVertexArray(m.vao);
 const sq=(v,k)=>[v.r*v.r*k,v.g*v.g*k,v.b*v.b*k];for(let f=0;f<2;f++){const A=f?m.R1:m.R0,n=f?m.n1:m.n0,p=V2.pr[f],u=p.u;if(!n)continue;S.useProgram(p.p);if(p.m!==m){p.m=m;g.uniform1i(u.tx,15);g.uniform1i(u.tl,13);g.uniform1i(u.tg,12);g.uniform1i(u.sh,10);if(u.sm)g.uniform1i(u.sm,9);g.uniformMatrix4fv(u.SM,false,m.SM);g.uniform4f(u.sp,Math.max(m.sX,m.sY)/V2SN*1.5,1.15/V2SN,m.sht?70:0,.012/m.sZ);g.uniform2fv(u.S,m.SS);g.uniform1i(u.td,11);g.uniform2fv(u.G,m.GR);g.uniform3f(u.sd,...m.sun);g.uniform3f(u.sc,...V2LK[m.i].s3);g.uniform4f(u.tu,...V2LK[m.i].tu);g.uniform3f(u.k0,...sq(SKYU.hor.value,1.1));g.uniform3f(u.k1,...sq(SKYU.mid.value,1.1))}
  g.uniformMatrix4fv(u.VP,false,V2MT.elements);g.uniform3f(u.ey,e[12],e[13],e[14]);g.uniform3f(u.fc,F.color.r,F.color.g,F.color.b);g.uniform4f(u.fg,F.near,F.far,m.ex,V2LK[m.i].gm);if(u.sb)g.uniform4fv(u.sb,V2PS.sb);{const a=V2EY.a,t=V2LK[m.i].ts||V2TS;g.uniform3f(u.ts,1+(t[0]-1)*a,1+(t[1]-1)*a,1+(t[2]-1)*a)}g.uniform4fv(u.pl,V2LP);g.uniform3fv(u.pc,V2LC);g.uniform1f(u.tm,PSTM.value%1000);if(f){S.setCullFace(0);if(V2.ms)g.enable(g.SAMPLE_ALPHA_TO_COVERAGE)}for(let k=0;k<n;k+=2)g.drawElements(g.TRIANGLES,A[k+1],g.UNSIGNED_INT,A[k]*4);if(f&&V2.ms)g.disable(g.SAMPLE_ALPHA_TO_COVERAGE);if(!f&&dr&&dr.n0){g.bindVertexArray(dr.va);for(let k=0;k<dr.n0;k+=2)g.drawElements(g.TRIANGLES,dr.R0[k+1],g.UNSIGNED_INT,dr.R0[k]*4);g.bindVertexArray(m.vao)}if(!f&&dr&&V2BK.L.length){v2bdraw(g);g.bindVertexArray(m.vao)}}
 if(m.wn&&!m.wt)v2wat(m,c);
 g.bindVertexArray(old)};
// water; the clear one is drawn after everything solid, so that the bottom, legs and boats show through
function v2wat(m,c){const g=GL2,S=R.state,F=scene.fog,e=c.matrixWorld.elements,sq=(v,k)=>[v.r*v.r*k,v.g*v.g*k,v.b*v.b*k];{const p=m.wp,u=p.u,K=V2LK[m.i];S.useProgram(p.p);if(p.m!==m){p.m=m;g.uniform1i(u.tx,15);g.uniform1f(u.y,m.sea);g.uniform1f(u.ly,m.wl);g.uniform3f(u.sd,...m.sun);g.uniform3f(u.sc,...K.s3);g.uniform4f(u.tu,...K.tu);g.uniform3f(u.wc,...K.wc);g.uniform3f(u.k0,...sq(SKYU.hor.value,1.25));g.uniform3f(u.k1,...sq(SKYU.mid.value,1.25))}
  g.uniformMatrix4fv(u.VP,false,V2MT.elements);g.uniform3f(u.ey,e[12],e[13],e[14]);g.uniform3f(u.fc,F.color.r,F.color.g,F.color.b);g.uniform4f(u.fg,F.near,F.far,m.ex,K.gm);g.uniform1f(u.tm,PSTM.value%1000);g.bindVertexArray(m.wv);g.drawElements(g.TRIANGLES,m.wn,g.UNSIGNED_SHORT,0)}}
const V2W=new THREE.Mesh(V2M.geometry,new THREE.MeshBasicMaterial({transparent:true,depthWrite:false}));V2W.frustumCulled=false;V2W.renderOrder=-8;V2W.matrixAutoUpdate=false;V2W.visible=false;V2W.userData.keep=V2W.userData.nobake=1;scene.add(V2W);
V2W.onAfterRender=(r,s,c)=>{const m=V2.m;if(!m||!m.vao||!m.wn)return;const g=GL2,old=g.getParameter(g.VERTEX_ARRAY_BINDING);v2wat(m,c);g.bindVertexArray(old)};
