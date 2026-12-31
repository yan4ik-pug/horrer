// Фізичні матеріали: один шейдер, у вершинах записано метал і шорсткість; довкілля для відбитків
const PBRK={0:[0,.38],1:[.12,.24],2:[.0,.35],3:[.95,.16],4:[0,.82],5:[0,.6]};
let ENV=null;
function mkEnv(R){const s=new T3.Scene,sk=new T3.Mesh(new T3.SphereGeometry(50,32,24),new T3.ShaderMaterial({side:T3.BackSide,vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:`varying vec3 d;float h(float x){return fract(sin(x*127.1)*43758.5);}void main(){vec3 v=normalize(d);float a=atan(v.z,v.x);vec3 c=mix(vec3(.82,.9,.95),vec3(.13,.32,.68),pow(max(v.y,0.),.55));
  c+=vec3(1.,.93,.8)*(pow(max(dot(v,normalize(vec3(.5,.75,.4))),0.),260.)*60.+pow(max(dot(v,normalize(vec3(.5,.75,.4))),0.),12.)*.35);
  float cl=smoothstep(.35,.8,sin(a*3.+v.y*6.)*.5+.5+.25*sin(a*7.-v.y*13.))*smoothstep(.05,.3,v.y)*(1.-smoothstep(.5,.9,v.y));c=mix(c,vec3(1.05),cl*.6);
  float k=floor(a*5.);float hh=.04+.13*h(k+3.);if(v.y<hh&&v.y>-.02)c=mix(vec3(.05,.075,.04),vec3(.34,.33,.3),step(.5,h(k)))*(.7+.4*h(k+9.));if(v.y<=0.)c=mix(vec3(.23,.23,.22),vec3(.1,.1,.1),clamp(-v.y*1.6,0.,1.));gl_FragColor=vec4(c,1.);
#include <encodings_fragment>
}`}));s.add(sk);const g=new T3.PMREMGenerator(R);ENV=g.fromScene(s,0,.1,100).texture;g.dispose();return ENV}
// mr: атрибут (метал, шорсткість)
function pbrMat(o={}){const m=new T3.MeshStandardMaterial({vertexColors:true,roughness:1,metalness:1,envMap:ENV,envMapIntensity:1,...o});m.onBeforeCompile=s=>{s.vertexShader='attribute vec2 mr;varying vec2 vMr;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvMr=mr;');s.fragmentShader='varying vec2 vMr;\n'+s.fragmentShader.replace('#include <roughnessmap_fragment>','float roughnessFactor=roughness*vMr.y;').replace('#include <metalnessmap_fragment>','float metalnessFactor=metalness*vMr.x;')};return m}
