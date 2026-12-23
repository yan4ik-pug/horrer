import re,json,base64,sys
SRC='/tmp/claude-0/s/820588600785/scratchpad/base.html';H='/tmp/claude-0/s/820588600785/scratchpad/sk/'
s=open(SRC,encoding='utf8').read();n0=len(s)
def cut(a,b,new='',incl=False):
    """replace the text from the anchor a up to the anchor b"""
    global s
    assert s.count(a)==1,(a[:60],s.count(a));i=s.index(a);j=s.index(b,i+len(a));
    if incl: j+=len(b)
    s=s[:i]+new+s[j:]
def sub(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:90],c);s=s.replace(a,b)
# ---- models
i=s.index('const GLM={');j=s.index('\n',i);line=s[i:j];p=len('const GLM={');dec=json.JSONDecoder();G={}
while line[p]!='}':
    m=re.compile(r'\s*"?([A-Za-z0-9_]+)"?\s*:').match(line,p);k=m.group(1);o,p=dec.raw_decode(line,m.end());G[k]=o
    if line[p]==',': p+=1
rest=line[p+1:];print('models',list(G),'rest',rest[:200])
NEW='ak aug m4 m4s r870 p90 tpm xm awp g17 usp de kn0 kn1 kn2 kn3 kn4 kn5 kn6 kuk'.split();old=sum(len(json.dumps(v)) for v in G.values())
for k in NEW: d=json.load(open(H+f'g_{k}.json'));d['mn']=[round(x,6) for x in d['mn']];d['sc']=round(d['sc'],6);G[k]=d
BG={}
for f in ('bg1','bg2','bg3'): BG.update(json.load(open(H+f+'.json')))
import numpy as np
for k,q in (('de',.66),('g17',.92),('usp',.92)): c=np.frombuffer(base64.b64decode(BG[k]['c']),np.uint8);BG[k]['c']=base64.b64encode((c*q).astype(np.uint8).tobytes()).decode()
new='const GLM={'+',\n'.join(k+':'+json.dumps(v,separators=(',',':')) for k,v in G.items())+'}'+rest+'\n// light models of the guns for the bots, colours in the corners\nconst BGD='+json.dumps(BG,separators=(',',':'))+';'
s=s[:i]+new+s[j:];print('models bytes',old,'->',len(new))
# ---- old pictures of the skins
cut('const SKPAT={','\n','const SKPI={};')
cut('const SKIMG={"84"','const SKI={};','const SKIMG={},')
sub('const SKIMG={},const SKI={};','const SKIMG={},SKI={};')
s=s.replace('const SKPI={};\n','\n',1)
sub('const SKIMG={},SKI={};','')
sub("if(sk.pt=='img'){const im=SKPI[sk.id];if(im&&im.complete&&im.width)x.drawImage(im,0,0,w,h);return c}",'')
# ---- pictures for the menu
i=s.index('function modelThumb(type,sk){');j=s.index('function agentThumb(sk){',i);s=s[:i]+s[j:]
i=s.index('function thumb(sk,type){');j=s.index(" type=type||['rifle','pistol','knife','agent'][sk.w];",i)
THK=json.load(open(H+'thk.json'))
s=s[:i]+'''// pictures of the weapons and skins for the menu, drawn beforehand from the same models: 40 in a file
const THK='''+json.dumps(THK,separators=(',',':'))+''',THI={},THA=[];THK.forEach((k,i)=>{THI[k]=i});
function thAt(f,go){let a=THA[f];if(!a){const u='th/'+f+'.webp?v=1';let n=0;a=THA[f]={im:new Image(),q:[],ok:0};a.im.onload=()=>{a.ok=1;a.q.forEach(g=>g(a.im));a.q.length=0};a.im.onerror=()=>{if(n++<5)setTimeout(()=>{a.im.src=u+'&r='+n},600*n)};a.im.src=u}if(a.ok)go(a.im);else a.q.push(go)}
function thumb(sk,type){const i=THI[sk.id<2?MKEY[type||W[sk.g].m||W[sk.g].t]:sk.id];if(i!==undefined){const c=document.createElement('canvas');c.width=256;c.height=128;thAt(i/40|0,im=>{const n=i%40;c.getContext('2d').drawImage(im,n%8*256,(n>>3)*128,256,128,0,0,256,128)});return c}
 if(sk.w==3&&!type&&AG[sk.ag]){try{return agentThumb(sk)}catch(e){}}if(sk.w==4&&sk.id>1&&!DEF.includes(sk.id)){try{return gloveThumb(sk)}catch(e){}}if(!type&&sk.w<2&&sk.id>1)type=W[sk.g].m||W[sk.g].t;
 const c=document.createElement('canvas');c.width=168;c.height=84;const x=c.getContext('2d');x.fillStyle=x.createPattern(skinCanvas(sk),'repeat');
'''+s[j:]
sub("d.append(thumb(sk,sk.w<2&&!SKIMG[sk.id]?(W[sk.g].m||W[sk.g].t):undefined));","d.append(thumb(sk));")
sub("cv=thumb(sk,sk.w<2&&!SKIMG[sk.id]?(W[sk.g].m||W[sk.g].t):undefined);","cv=thumb(sk);")
# ---- keys
sub("rifle3:'m4',bull:'aug'","rifle3:'m4s',bull:'aug'");sub("FLIPK={m4:1,tpm:1,xm:1}","FLIPK={m4:1,m4s:1,tpm:1,xm:1}");sub("m4:[[-.1,.1,-.17,-.03,-.15,-.02]],aug:","m4:[[-.1,.1,-.17,-.03,-.15,-.02]],m4s:[[-.1,.1,-.17,-.03,-.15,-.02]],aug:")
# ---- geometry
cut("g.computeBoundingBox();if(k=='aug'){const keep=[]","else if(d.gr)d.gr.forEach","g.computeBoundingBox();")
sub("g.computeBoundingBox();else if(d.gr)","g.computeBoundingBox();if(d.gr)")
# ---- old materials
i=s.index('const GSC={};\nconst BK={');j=s.index('// процедурні скіни: візерунок рахується',i);s=s[:i]+s[j:]
s=s.replace('// процедурні скіни: візерунок рахується в просторі моделі, без натягнутих картинок','// рукавички: візерунок рахується в просторі моделі')
i=s.index('else if(st>=30){int a=st-30;float T=uTm;');j=s.index('else{pc=mix(uC1,uC2,smoothstep(.3,.8,n)*.35)',i);s=s[:i]+s[j:]
i=s.index('function glSkinMat(k,id){const ck=');j=s.index('function glMat(k){const {texs}',i);s=s[:i]+open(H+'gm.js').read()+s[j:]
i=s.index('const GMV={};function glMatV(k){');j=s.index('function glGun(k,mat,len,u0,vc,flip){',i);s=s[:i]+s[j:]
# ---- the weapon in the hands
s,c=re.subn(r"(?:dflt|skinFor\(wi\)==DEF\[1\])\?glMatV\('(\w+)'\):glSkinMat\('\1',skinFor\(wi\)\)",r"glSkinMat('\1',skinFor(wi))",s);assert c==11,c
sub("if((t=='rifle2'||t=='rifle3')&&GLM.m4){glGun('m4',glSkinMat('m4',skinFor(wi)),1.2,.47,0,1);if(t=='rifle3'){ring(.028,.3,gl,.84,.024);fz=-1.0}else{","if((t=='rifle2'||t=='rifle3')&&GLM.m4){if(t=='rifle3'){glGun('m4s',glSkinMat('m4s',skinFor(wi)),1.46,.47,0,1);fz=-1.0}else{glGun('m4',glSkinMat('m4',skinFor(wi)),1.2,.47,0,1);")
sub("const dflt=skinFor(wi)==DEF[0];\n","\n")
sub("km=equip[2]==DEF[2]?glMatV(k):glSkinMat(k,equip[2]),g=gG(k,km)","km=glSkinMat(k,equip[2]),g=gG(k)")
sub("for(const k in GLC)uG.add(GLC[k].g);for(const k in GSKG)uG.add(GSKG[k]);for(const k in BKG)uG.add(BKG[k]);for(const k in GSC){const v=GSC[k];(Array.isArray(v)?v:[v]).forEach(m=>uM.add(m))}for(const k in BGM){const v=BGM[k];(Array.isArray(v)?v:[v]).forEach(m=>uM.add(m))}for(const k in GMV)[].concat(GMV[k]).forEach(m=>uM.add(m));","for(const k in GLC)uG.add(GLC[k].g);for(const k in BGGC)uG.add(BGGC[k]);uM.add(BGVM);SKM.forEach(m=>uM.add(m));")
sub("$('bScope').classList.remove('on');buildGun();fireT=.25}","$('bScope').classList.remove('on');buildGun();skPre();fireT=.25}\n// the pictures of the other weapons are asked for early\nfunction skPre(){[prim,sec,5].forEach(i=>{const w=W[i],k=i==5?(KGL[SK[equip[2]].kt||0]||[])[0]:MKEY[w.m||w.t];if(k&&GLM[k])glSkinMat(k,skinFor(i))})}")
# ---- guns of the bots
i=s.index('const BGM={};\n');s=s[:i]+s[i+len('const BGM={};\n'):]
sub("bull:.75};\n","bull:.75,rifle3:.95};\n") if s.count("bull:.75};\n")==1 else None
i=s.index('let BGRT=0;const BGGC={}');j=s.index('function setBotGun(b){',i)
s=s[:i]+'''const BGGC={},BGVM=new THREE.MeshLambertMaterial({vertexColors:true,side:THREE.DoubleSide});
function botGunGeo(k){if(BGGC[k])return BGGC[k];const d=BGD[k],dec=s=>{const b=atob(s),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return u.buffer},P=new Uint16Array(dec(d.p)),N=new Int8Array(dec(d.n)),C=new Uint8Array(dec(d.c)),g=new THREE.BufferGeometry();
 g.setAttribute('position',new THREE.BufferAttribute(Float32Array.from(P,(v,i)=>d.mn[i%3]+v/65535*d.sc),3));g.setAttribute('normal',new THREE.BufferAttribute(Float32Array.from(N,v=>v/127),3));g.setAttribute('color',new THREE.BufferAttribute(Float32Array.from(C,v=>v/255),3));g.setIndex(new THREE.BufferAttribute(new Uint16Array(dec(d.i)),1));
 g.boundingBox=new THREE.Box3(new THREE.Vector3(...d.mn),new THREE.Vector3(...d.mx));g.boundingSphere=g.boundingBox.getBoundingSphere(new THREE.Sphere());return BGGC[k]=g}
function botGun(par,side,gp,k){gp=gp||[.04,-.2,-.5];par.userData.gp=gp;par.userData.side=side;k=k||(side?'ak':'m4');const T=Object.keys(MKEY).find(t=>MKEY[t]==k),len=BGL[T]||.8;if(!BGD[k])return;par.userData.gk=k;const g=botGunGeo(k),bb=g.boundingBox,sc=len/(bb.max.x-bb.min.x),o=new THREE.Mesh(g,BGVM);o.scale.setScalar(sc);
 const cx=(bb.min.x+bb.max.x)/2*sc,cy=(bb.min.y+bb.max.y)/2*sc,cz=(bb.min.z+bb.max.z)/2*sc;o.userData.bg=1;
 const G=new THREE.Group();G.position.set(gp[0],gp[1],gp[2]+(gp[3]?BGZ[T]||0:0));if(gp[3])G.rotation.y=gp[3];G.add(o);if(!FLIPK[k]){o.rotation.y=Math.PI/2;o.position.set(-cz,-cy,cx)}else{o.rotation.y=-Math.PI/2;o.position.set(cz,-cy,-cx)}G.userData.bg=1;par.add(G)}
'''+s[j:]
# ---- light and menu
sub("gunHold.position.copy(cam.position);gunHold.quaternion.copy(cam.quaternion);R.autoClear=false;","gunHold.position.copy(cam.position);gunHold.quaternion.copy(cam.quaternion);wuTick();R.autoClear=false;")
sub("PV.r.render(PV.s,PV.c)","wuStudio();PV.r.render(PV.s,PV.c)",2)
sub("IV.r.render(IV.s,IV.c)","wuStudio();IV.r.render(IV.s,IV.c)")
sub("netTick(dt)}catch(e){console.error(e)}dynRes(rd);","netTick(dt)}catch(e){console.error(e)}if(SKU.length)skUp();dynRes(rd);")
for w in ('SKIMG','SKSIDE','SKPI','GSC','GMV','BGM','glAO','glSkG','bkUV','glBkG','TXPX','txPix','GSKG','BKG'):
    c=len(re.findall(r'\b'+w+r'\b',s));
    if c: print('left',w,c,[s[m.start()-60:m.start()+60].replace('\n','|') for m in re.finditer(r'\b'+w+r'\b',s)][:3])
open('/tmp/claude-0/s/820588600785/scratchpad/new.html','w',encoding='utf8').write(s);print(n0,'->',len(s))
