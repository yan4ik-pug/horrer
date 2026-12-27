# computers: the sun falls on people through the same sharp shadows
sub("c.onBeforeCompile=(sh,r)=>{ob.call(m,sh,r);sh.uniforms.pf=U;","c.onBeforeCompile=(sh,r)=>{ob.call(m,sh,r);sh.uniforms.pf=U;const SU=!touch&&GL2;")
sub("reflectedLight.directDiffuse*=pf.w;reflectedLight.indirectDiffuse*=pf.rgb;');","reflectedLight.directDiffuse*='+(SU?'sunAt(pf.w)':'pf.w')+';reflectedLight.indirectDiffuse*=pf.rgb;');if(SU){for(const k of ['shm','smM','smP'])sh.uniforms[k]=V2SU[k];sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\n'+V2SU.v).replace('#include <project_vertex>','#include <project_vertex>\\n'+V2SU.p);sh.fragmentShader=sh.fragmentShader.replace('uniform vec4 pf;','uniform vec4 pf;'+V2SU.f)}")
sub("c.customProgramCacheKey=()=>k0+'|pf4'+","c.customProgramCacheKey=()=>k0+'|pf5'+")
# where shadows of people are drawn
sub("function resCal(k){if(!touch&&BM.m&&k==0)v2hq(SET.q>1);","function resCal(k){if(!touch&&BM.m&&k==0){v2hq(SET.q>1);v2pon(SET.q>0)}")
sub("resTop=dynPR=n;SET.dq=+n.toFixed(2);","if(touch)v2pon(n>1.55);resTop=dynPR=n;SET.dq=+n.toFixed(2);")
sub("function applySet(){if(SET.q!=3)v2hq(SET.q>1);","function applySet(){if(SET.q!=3){v2hq(SET.q>1);v2pon(SET.q>(touch?1:0))}")
sub("m.npt=P.pitch;m.rl=reloadT;","m.npt=Math.max(-.6,Math.min(.6,P.pitch));m.rl=reloadT;") if 0 else None
