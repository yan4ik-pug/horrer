// ---- the finishing of the picture on computers: darkness in corners, beams of the sun, glow, sharp edges
// the world is drawn into a picture of its own (four points in each), then finished on the screen; the gun is drawn on top as before.
// A: half of the size, corners (r), beams (g), distance (ba); B: the row of smaller and smaller pictures of what shines
const V2PP={on:0,no:0,w:0,h:0,rt:null,P:null,T:[],F:[],S:[],ao:1,bm:1,gl:.45,sh:.07};
function v2fx(on){on=on&&!touch&&!V2PP.no&&SET.fx!==false&&window.WebGL2RenderingContext&&R.capabilities.isWebGL2?1:0;if(on===V2PP.on)return;V2PP.on=on;if(!on)v2fxEnd()}
function v2fxEnd(){const X=V2PP,g=GL2;if(X.rt){X.rt.depthTexture&&X.rt.depthTexture.dispose();X.rt.dispose();X.rt=null}X.T.forEach(t=>g.deleteTexture(t));X.F.forEach(f=>g.deleteFramebuffer(f));X.T=[];X.F=[];X.S=[];X.w=X.h=0}
const V2XF='#version 300 es\nprecision highp float;precision highp int;precision highp sampler2D;precision highp sampler2DShadow;\n';
function v2fxProg(){const V='#version 300 es\nout vec2 v;void main(){v=vec2(gl_VertexID&1,gl_VertexID>>1)*2.;gl_Position=vec4(v*2.-1.,0.,1.);}',C=(f,d='')=>v2prog(V,V2XF+d+f);
 // corners: ten looks around every point; beams: sixteen steps from the eye, where does the sun reach
 return{a:C(`uniform sampler2D dt;uniform sampler2DShadow sh;uniform mat4 SM;uniform mat3 cm;uniform vec3 ey;uniform vec4 pj,k,r;out vec4 o;
float D(ivec2 q){return pj.w/(texelFetch(dt,q,0).r*2.-1.+pj.z);}
vec3 W(ivec2 q,float d){return vec3(((vec2(q)+.5)*k.zw*2.-1.)*pj.xy*d,-d);}
vec3 U(ivec2 q){return W(q,D(q));}
void main(){ivec2 z=ivec2(r.xy)-1,q=min(ivec2(gl_FragCoord.xy)*2,z);float d=D(q);vec3 p=W(q,d);float n0=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))),ao=1.;
if(d<r.w*.5){vec3 a=p-U(max(q-ivec2(2,0),ivec2(0))),b=U(min(q+ivec2(2,0),z))-p,c=p-U(max(q-ivec2(0,2),ivec2(0))),e=U(min(q+ivec2(0,2),z))-p,n=normalize(cross(abs(a.z)<abs(b.z)?a:b,abs(c.z)<abs(e.z)?c:e));
 const float R=.7;float pr=min(R*r.z/d,130.),s=0.;if(pr>3.){for(int i=0;i<10;i++){float t=(float(i)+.5)/10.,w=(n0+t*3.)*6.2831853;vec3 v=U(clamp(q+ivec2(vec2(cos(w),sin(w))*t*pr),ivec2(0),z))-p;float vv=dot(v,v),f=max(R*R-vv,0.);s+=f*f*f*max((dot(v,n)-.008-.0015*d)/(vv+.012),0.);}
 ao=1.-min(s*(.13/(R*R*R*R*R*R)),1.);ao=.42+.58*ao*(2.-ao);ao=mix(1.,ao,smoothstep(3.,8.,pr)*smoothstep(60.,30.,d));}}
vec3 w=cm*p;float L=length(p),l=min(L,k.y);vec3 A=(SM*vec4(ey,1.)).xyz,B=mat3(SM)*(w*(l/L));A.z-=.0006;float j=fract(n0+.5),g=0.;for(int i=0;i<16;i++)g+=textureLod(sh,A+B*((float(i)+j)/16.),0.);
// a way that lies wholly in the sun only gets a thin veil, light among shadows makes the beams
g/=16.;float f=clamp(d/r.w,0.,1.)*255.;o=vec4(ao,1.-exp(-g*(1.-.8*g)*l*k.x),floor(f)/255.,fract(f));}`),
 b:C(`uniform sampler2D a;uniform ivec2 d;out vec4 o;void main(){ivec2 q=ivec2(gl_FragCoord.xy),m=textureSize(a,0)-1;vec4 c=texelFetch(a,q,0);float z=c.b+c.a/255.,W=.2,t=.0012+z*.03;vec2 s=c.rg*W;const float G[5]=float[5](.2,.19,.15,.10,.06);for(int i=1;i<5;i++)for(int k=-1;k<2;k+=2){vec4 e=texelFetch(a,clamp(q+d*i*k,ivec2(0),m),0);float w=G[i]*max(0.,1.-abs(e.b+e.a/255.-z)/t);s+=e.rg*w;W+=w;}o=vec4(s/W,c.ba);}`),
 // what shines: only the bright part; then smaller and smaller, and back again
 h:C(`uniform sampler2D a;in vec2 v;uniform vec2 d;out vec4 o;vec3 f(vec2 u){vec3 c=texture(a,u).rgb;float m=max(c.r,max(c.g,c.b));return c*smoothstep(.80,1.,m)/(1.+m);}void main(){o=vec4((f(v+d*vec2(.5,1.5))+f(v+d*vec2(-1.5,.5))+f(v+d*vec2(-.5,-1.5))+f(v+d*vec2(1.5,-.5)))*.45,1.);}`),
 d:C(`uniform sampler2D a;in vec2 v;uniform vec2 d;out vec4 o;void main(){o=vec4((texture(a,v).rgb*4.+texture(a,v+d).rgb+texture(a,v-d).rgb+texture(a,v+vec2(d.x,-d.y)).rgb+texture(a,v+vec2(-d.x,d.y)).rgb)/8.,1.);}`),
 u:C(`uniform sampler2D a;in vec2 v;uniform vec2 d;uniform float w;out vec4 o;void main(){vec2 e=d*2.;o=vec4((texture(a,v+vec2(e.x,0.)).rgb+texture(a,v-vec2(e.x,0.)).rgb+texture(a,v+vec2(0.,e.y)).rgb+texture(a,v-vec2(0.,e.y)).rgb+2.*(texture(a,v+d).rgb+texture(a,v-d).rgb+texture(a,v+vec2(d.x,-d.y)).rgb+texture(a,v+vec2(-d.x,d.y)).rgb))/12.*w,1.);}`),
 // everything together
 z:C(`uniform sampler2D c,dt,a,b;uniform vec4 pj,r,k;uniform vec3 sc,sd;uniform mat3 cm;in vec2 v;out vec4 o;
void main(){ivec2 q=ivec2(gl_FragCoord.xy),m=ivec2(r.xy)-1;vec4 C=texelFetch(c,q,0);vec3 x=C.rgb,e=texelFetch(c,max(q-ivec2(1,0),ivec2(0)),0).rgb,f=texelFetch(c,min(q+ivec2(1,0),m),0).rgb,g=texelFetch(c,max(q-ivec2(0,1),ivec2(0)),0).rgb,h=texelFetch(c,min(q+ivec2(0,1),m),0).rgb;
 vec3 mn=min(x,min(min(e,f),min(g,h))),mx=max(x,max(max(e,f),max(g,h))),w=-sqrt(clamp(min(mn,1.-mx)/max(mx,vec3(.004)),0.,1.))*k.w;x=clamp((x+(e+f+g+h)*w)/(1.+4.*w),0.,1.);
 float z=clamp(pj.w/(texelFetch(dt,q,0).r*2.-1.+pj.z)/r.w,0.,1.);vec2 p=gl_FragCoord.xy*.5-.5,t=fract(p),s=vec2(0.);ivec2 i=ivec2(floor(p)),n=textureSize(a,0)-1;float W=0.;for(int j=0;j<4;j++){ivec2 y=ivec2(j&1,j>>1);vec4 l=texelFetch(a,clamp(i+y,ivec2(0),n),0);float u=(y.x==1?t.x:1.-t.x)*(y.y==1?t.y:1.-t.y)/(.0006+abs(l.b+l.a/255.-z))+1e-5;s+=l.rg*u;W+=u;}s/=W;
 float L=dot(x,vec3(.3,.59,.11)),ao=mix(1.,s.x,k.x*(1.-C.a)*(1.-.5*L*L));x*=mix(vec3(1.),vec3(ao)*mix(vec3(1.06,1.0,.93),vec3(1.),ao),1.);
 vec3 d=normalize(cm*vec3((v*2.-1.)*pj.xy,-1.));float cs=dot(d,sd),ph=min(.55+.3*pow(1.36/max(1.36-1.2*cs,.05),1.5),4.);x=mix(x,sc,min(s.y*ph*k.y,.4)*mix(1.,.3,step(.999,z)));
 vec3 bl=texture(b,v).rgb*k.z;x=1.-(1.-x)*(1.-min(bl,vec3(1.)));
 x=mix(x,x*x*(3.-2.*x),.12);x=clamp(mix(vec3(dot(x,vec3(.3,.59,.11))),x,1.08),0.,1.);vec2 y=v-.5;x*=1.-dot(y,y)*.26;x+=(fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5)/255.;o=vec4(x,1.);}`)}}
function v2fxSize(w,h){const X=V2PP,g=GL2;if(X.w===w&&X.h===h&&X.rt)return;v2fxEnd();X.w=w;X.h=h;const o={minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,format:THREE.RGBAFormat,stencilBuffer:false,generateMipmaps:false};X.rt=new THREE.WebGLMultisampleRenderTarget(w,h,o);X.rt.samples=Math.min(4,g.getParameter(g.MAX_SAMPLES));const d=X.rt.depthTexture=new THREE.DepthTexture(w,h,THREE.UnsignedIntType);d.minFilter=d.magFilter=THREE.NearestFilter;
 const a=Math.ceil(w/2),b=Math.ceil(h/2),S=[[a,b],[a,b]];for(let k=0,x=a,y=b;k<6&&Math.min(x,y)>6;k++){S.push([x,y]);x=Math.ceil(x/2);y=Math.ceil(y/2)}X.S=S;const hf=g.getExtension('EXT_color_buffer_float');
 g.activeTexture(g.TEXTURE8);S.forEach(([x,y],k)=>{const t=g.createTexture(),f=g.createFramebuffer(),l=k>1?g.LINEAR:g.NEAREST;g.bindTexture(g.TEXTURE_2D,t);g.texStorage2D(g.TEXTURE_2D,1,k>1&&hf?g.R11F_G11F_B10F:g.RGBA8,x,y);for(const [n,v] of [[g.TEXTURE_MIN_FILTER,l],[g.TEXTURE_MAG_FILTER,l],[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE]])g.texParameteri(g.TEXTURE_2D,n,v);g.bindFramebuffer(g.FRAMEBUFFER,f);g.framebufferTexture2D(g.FRAMEBUFFER,g.COLOR_ATTACHMENT0,g.TEXTURE_2D,t,0);X.T.push(t);X.F.push(f)});g.bindTexture(g.TEXTURE_2D,null);g.bindFramebuffer(g.FRAMEBUFFER,null);R.resetState()}
// before the world is drawn: true if it goes into the picture of its own
function v2fx0(){const X=V2PP,m=V2.m;if(!X.on||!m||!m.sht||!V2M.visible)return false;const c=R.domElement;if(c.width<64||c.height<64)return false;try{v2fxSize(c.width,c.height);if(!X.P)X.P=v2fxProg()}catch(e){console.warn(e);X.no=1;v2fx(0);return false}R.setRenderTarget(X.rt);return true}
function v2fx1(){const X=V2PP,m=V2.m,g=GL2,w=X.w,h=X.h,P=X.P,K=V2LK[m.i],p=cam.projectionMatrix.elements,e=cam.matrixWorld.elements,cm=[e[0],e[1],e[2],e[4],e[5],e[6],e[8],e[9],e[10]],pj=[1/p[0],1/p[5],p[10],p[14]],far=cam.far;R.setRenderTarget(null);
 const ct=R.properties.get(X.rt.texture).__webglTexture,dt=R.properties.get(X.rt.depthTexture).__webglTexture,tx=(n,t)=>{g.activeTexture(g.TEXTURE0+n);g.bindTexture(g.TEXTURE_2D,t)},go=(k,q,t)=>{const s=k<0?[w,h]:X.S[k];g.bindFramebuffer(g.FRAMEBUFFER,k<0?null:X.F[k]);g.viewport(0,0,s[0],s[1]);g.useProgram(q.p);if(t)tx(0,t);if(q.u.a)g.uniform1i(q.u.a,0)},tri=()=>g.drawArrays(g.TRIANGLES,0,3);
 for(const c of [g.BLEND,g.CULL_FACE,g.DEPTH_TEST,g.SCISSOR_TEST,g.STENCIL_TEST,g.SAMPLE_ALPHA_TO_COVERAGE])g.disable(c);g.depthMask(false);g.colorMask(true,true,true,true);g.bindVertexArray(V2.va0);
 // corners and beams. Inside, where the eye is used to the dark, the air is thicker: there the beams from the windows are seen
 const a=Math.min(1,Math.max(0,V2EY.a)),dn=(K.bm??1)*X.bm;let q=P.a;go(0,q);tx(1,dt);g.uniform1i(q.u.dt,1);g.uniform1i(q.u.sh,10);g.uniformMatrix4fv(q.u.SM,false,m.SM);g.uniformMatrix3fv(q.u.cm,false,cm);g.uniform3f(q.u.ey,e[12],e[13],e[14]);g.uniform4fv(q.u.pj,pj);g.uniform4f(q.u.k,(.0042+.032*(1-a)*(1-a))*dn,46*a+15*(1-a),1/w,1/h);g.uniform4f(q.u.r,w,h,h/2*p[5],far);tri();
 q=P.b;go(1,q,X.T[0]);g.uniform2i(q.u.d,1,0);tri();go(0,q,X.T[1]);g.uniform2i(q.u.d,0,1);tri();
 // glow
 const n=X.S.length;q=P.h;go(2,q,ct);g.uniform2f(q.u.d,1/w,1/h);tri();q=P.d;for(let k=3;k<n;k++){go(k,q,X.T[k-1]);g.uniform2f(q.u.d,.5/X.S[k][0],.5/X.S[k][1]);tri()}
 q=P.u;g.enable(g.BLEND);g.blendEquation(g.FUNC_ADD);g.blendFunc(g.ONE,g.ONE);for(let k=n-1;k>2;k--){go(k-1,q,X.T[k]);g.uniform2f(q.u.d,.5/X.S[k][0],.5/X.S[k][1]);g.uniform1f(q.u.w,.85);tri()}g.disable(g.BLEND);
 // all of it on the screen
 q=P.z;go(-1,q,X.T[0]);tx(1,dt);tx(2,ct);tx(3,X.T[2]);g.uniform1i(q.u.dt,1);g.uniform1i(q.u.c,2);g.uniform1i(q.u.b,3);g.uniform4fv(q.u.pj,pj);g.uniform4f(q.u.r,w,h,0,far);g.uniform4f(q.u.k,X.ao,1,X.gl*(K.gl??1),X.sh);const s=K.s3,b=Math.max(...s);g.uniform3f(q.u.sc,Math.sqrt(s[0]/b),Math.sqrt(s[1]/b),Math.sqrt(s[2]/b));g.uniform3f(q.u.sd,...m.sun);g.uniformMatrix3fv(q.u.cm,false,cm);tri();
 g.depthMask(true);g.bindVertexArray(null);for(let k=0;k<4;k++)tx(k,null);g.activeTexture(g.TEXTURE0);R.resetState()}
