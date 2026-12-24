# ten newer weapons, five for each side
S_='/tmp/claude-0/s/820588600785/scratchpad/'
K10=['plz','gdk','srn','obr','jlo','sps','srj','trn','isk','rys']
# --- pictures and names
sub("sniper:'awp',asniper:'asn'},FLIPK=","sniper:'awp',asniper:'asn',"+','.join(f"{k}:'{k}'" for k in K10)+"},FLIPK=")
sub("302,303,'asn'],THI={}","302,303,'asn',"+','.join(f"'{k}'" for k in K10)+"],THI={}")
sub("'.webp?v='+(f==5?2:1),h=","'.webp?v='+(f==5?3:1),h=")
sub("return thB(i/40|0,i%40,8,i<200?5:2);","return thB(i/40|0,i%40,8,5);")
sub("p=='th/5.webp'?2:","p=='th/5.webp'?3:")
# --- what they can do
sub("price:2600,d:'Автоматичний, магазин на 8'}];","""price:2600,d:'Автоматичний, магазин на 8'},
 // 14…18 for T, 19…23 for CT. nw: its model comes after the start, br: breaks open, mg: a pump with a magazine, lm: a pistol with a long magazine, op: a scope that shows the picture of the sight
 {n:'Автомат «Полоз»',mag:35,res:90,rate:.09,dmg:30,bd:28,spread:.0115,auto:true,rl:2.7,t:'rifle',m:'plz',nw:1,spd:.98,zoom:46,price:1800,d:'Дешевий, магазин на 35'},
 {n:'Гвинтівка «Гадюка»',mag:30,res:90,rate:.105,dmg:32,bd:30,spread:.0095,auto:true,rl:2.6,t:'rifle2',m:'gdk',nw:1,op:1,spd:.97,zoom:30,price:3000,d:'З оптикою, б\\'є далеко'},
 {n:'ПП «Сарана»',mag:30,res:90,rate:.058,dmg:18,spread:.026,auto:true,rl:1.9,t:'smg',m:'srn',nw:1,spd:1.1,zoom:62,price:1050,d:'Найшвидша черга, добра зблизька'},
 {n:'Дробовик «Обріз»',mag:2,res:24,rate:.28,dmg:18,pel:10,spread:.135,auto:false,rl:2.3,t:'shotgun',m:'obr',nw:1,br:1,spd:1.03,zoom:62,price:1100,d:'Два постріли, страшний впритул'},
 {n:'Пістолет «Жало»',mag:20,res:80,rate:.07,dmg:23,spread:.021,auto:true,rl:2.1,t:'pistol',m:'jlo',nw:1,ps:1,lm:1,spd:1.06,zoom:60,price:500,d:'Пістолет, що стріляє чергою'},
 {n:'Гвинтівка «Сапсан»',mag:25,res:75,rate:.09,dmg:30,bd:28,spread:.0105,auto:true,rl:3,t:'rifle2',m:'sps',nw:1,spd:1,zoom:45,price:2050,d:'Дешевий і легкий булпап'},
 {n:'ПП «Стриж»',mag:30,res:120,rate:.072,dmg:23,spread:.017,auto:true,rl:2.2,t:'smg',m:'srj',nw:1,spd:1.1,zoom:56,price:1500,d:'Точний, з ним швидко бігаєш'},
 {n:'Дробовик «Таран»',mag:5,res:25,rate:.88,dmg:22,pel:8,spread:.115,auto:false,rl:2.5,t:'shotgun',m:'trn',nw:1,mg:1,spd:.99,zoom:60,price:1300,d:'Короткий, з магазином на 5'},
 {n:'Пістолет «Іскра»',mag:20,res:80,rate:.14,dmg:30,spread:.0095,auto:false,rl:1.6,t:'pistol',m:'isk',nw:1,ps:1,spd:1.08,zoom:60,price:500,d:'Точний, магазин на 20'},
 {n:'Снайперка «Рись»',mag:10,res:50,rate:1.2,dmg:78,spread:.002,hip:.06,auto:false,rl:3.1,t:'sniper',m:'rys',nw:1,spd:1.04,zoom:22,price:1700,d:'Легка і дешева'}];""")
sub("// own weapons of the sides, as in the big shooters: rifles and the first pistol; the rest can be bought by both. 0 CT, 1 T","// own weapons of the sides, as in the big shooters: p the first pistol, q the other pistol, r rifles, m small ones, g shotguns, a snipers; the rest can be bought by both. 0 CT, 1 T")
sub("const SGN=[{p:12,r:[6,8,9]},{p:1,r:[0]}],COMG=","const SGN=[{p:12,q:[22],r:[6,8,9,19],m:[20],g:[21],a:[23]},{p:1,q:[18],r:[0,14,15],m:[16],g:[17],a:[]}],COMG=")
sub("ownS=i=>SGN.findIndex(q=>q.p==i||q.r.includes(i)),","ownS=i=>SGN.findIndex(q=>q.p==i||'qrmga'.split('').some(k=>q[k].includes(i))),")
sub("// the rifle of a side: the one that has a skin on, else the first\nconst myRf=s=>SGN[s].r.find(i=>eqW[i]!=null)??SGN[s].r[0];","// a weapon whose model has not come yet is not offered\nconst gunOk=i=>!W[i].nw||!!GLM[W[i].m]&&!!BGD[W[i].m];\n// the rifle of a side: the one that has a skin on, else the first\nconst myRf=s=>SGN[s].r.find(i=>eqW[i]!=null&&gunOk(i))??SGN[s].r[0];")
# --- the models come after the start
sub("const BGD=D.BGD;\n","""const BGD=D.BGD;
// the ten newer weapons lie in two files that are fetched right after the start: 10 for T, 11 for CT
const GNP={ok:0,n:0};function gnGet(){if(GNP.p)return;GNP.p=1;Promise.all([10,11].map(n=>GNP[n]||FF('d/'+n+'.json',1,{p:1}).then(b=>{const d=JSON.parse(new TextDecoder().decode(b));Object.assign(GLM,d.GLM);Object.assign(BGD,d.BGD);GNP[n]=1;GNP.n++}))).then(()=>{GNP.ok=1;PV.gk=null;if($('menu').style.display!='none')shop()}).catch(()=>{GNP.p=0;setTimeout(gnGet,3000)})}
BOOT.after.push(gnGet);
// their models are packed as differences of whole numbers; the triangles lie in the order body, magazine, moving part (ct)
function glNew(d){const b=atob(d.z),s=new Uint8Array(b.length);for(let i=0;i<s.length;i++)s[i]=b.charCodeAt(i);d.z=1;const R=RDU(unzip(s,d.n),0),n=d.vc,X=[R.w(n),R.w(n),R.w(n)],M=[R.b(n),R.b(n),R.b(n)],T=[R.w(n),R.w(n)],I=R.w(d.tc*3),p=new Float32Array(n*3),q=new Float32Array(n*3),u=new Float32Array(n*2);
 for(let i=0;i<n;i++){for(let j=0;j<3;j++){p[i*3+j]=d.mn[j]+X[j][i]/65535*d.sc;q[i*3+j]=(M[j][i]<<24>>24)/127}u[i*2]=T[0][i]/65535;u[i*2+1]=T[1][i]/65535}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('normal',new THREE.BufferAttribute(q,3));g.setAttribute('uv',new THREE.BufferAttribute(u,2));g.setIndex(new THREE.BufferAttribute(I,1));g.computeBoundingBox();return{g,tex:null,texs:[null]}}
""")
sub("function glGeo(k){if(GLC[k])return GLC[k];const d=GLM[k],dec=","function glGeo(k){if(GLC[k])return GLC[k];if(GLM[k].z)return GLC[k]=glNew(GLM[k]);const d=GLM[k],dec=")
# --- in the hands
sub("function glGun(k,mat,len,u0,vc,flip){const g=gG(k,mat),bb=g.boundingBox,s=len/(bb.max.x-bb.min.x),o=","// the newer weapons (ct) stand in metres round their own trigger, the older ones are fitted by length\nfunction glGun(k,mat,len,u0,vc,flip){const g=gG(k,mat),ct=GLM[k].ct,bb=g.boundingBox,s=ct?1/.72:len/(bb.max.x-bb.min.x),o=")
sub(" o.position.set((flip?1:-1)*(bb.min.z+bb.max.z)/2*s,"," if(ct)o.position.set(0,0,u0*s);else o.position.set((flip?1:-1)*(bb.min.z+bb.max.z)/2*s,")
sub("const C=PRTB[k]&&cutG(k,g,o);","const C=(ct||PRTB[k])&&cutG(k,g,o);")
sub("function cutG(k,g,o){let r=CUTS.get(g);if(r)return r;","function cutG(k,g,o){let r=CUTS.get(g);if(r)return r;{const ct=GLM[k].ct;if(ct){g.computeBoundingSphere();let a=0;r=ct.map(n=>{const q=new THREE.BufferGeometry();for(const n_ in g.attributes)q.setAttribute(n_,g.attributes[n_]);q.setIndex(new THREE.BufferAttribute(g.index.array.subarray(a*3,(a+n)*3),1));a+=n;q.boundingSphere=g.boundingSphere.clone();q.boundingBox=g.boundingBox;return q});CUTS.set(g,r);return r}}")
sub("\nk0:[[.1737,2.0354,","\n"+open(S_+'fp/hgpn.js').read()+",\nk0:[[.1737,2.0354,")
sub("12:[0,-.965,.26,.07]};","12:[0,-.965,.26,.07],14:[0,-.924,-.381,0],15:[0,-.965,-.262,0],16:[0,-.996,.087,0],18:[0,-1,0,0],19:[0,-.999,.05,0],20:[0,-.962,-.275,0],21:[0,-.997,.083,.05],22:[0,-.977,.213,.053],23:[0,-1,0,.038]};")
sub("function vmPlan(w,t){VMT=t;TRG=0;if(HR&&HR.S[2])HR.T=hTrack(HR,[[.3,0,0],[.37,0,.8,.014,.012,.01],[.45,2,.35,.012,-.006,.01],[.485,2,0,0,-.004],[.53,2,0,-.006,.022],[.62,2,0,-.006,.022,.054],[.74,2,0,-.006,.022,.054],[.86,2,0,-.006,.022],","""function vmPlan(w,t){VMT=t;TRG=0;if(HR&&HR.S[2]){const [X,Y]=t=='rys'?[-.004,.041]:[-.006,.022];HR.T=hTrack(HR,[[.3,0,0],[.37,0,.8,.014,.012,.01],[.45,2,.35,.012,-.006,.01],[.485,2,0,0,-.004],[.53,2,0,X,Y],[.62,2,0,X,Y,.054],[.74,2,0,X,Y,.054],[.86,2,0,X,Y],""")
sub("[1.08,0,.7,.014,.004,.012],[1.18,0,0]]);\n if(!HL||w.t=='knife')return;const k=wi,G=MGX[k];if(w.t=='shotgun'){","""[1.08,0,.7,.014,.004,.012],[1.18,0,0]])}
 if(!HL||w.t=='knife')return;const k=wi,G=MGX[k];
 // the barrels go down with the hand on them, two shells go in, the barrels snap back. The path is given for the closed weapon, hPin turns it with the barrels
 if(w.br){if(HL.S[1])HL.T=hTrack(HL,[[0,0,0],[.2,0,0],[.235,0,.9,-.03,-.03,.02],[.3,1,.4,-.1,-.24,-.06],[.385,1,0,-.05,-.07,.01],[.43,1,0,-.0133,.004,-.03],[.475,1,0,-.0133,.004,-.096],[.49,1,.35,-.0133,.012,-.086],[.535,1,.5,-.07,-.15,-.03],[.585,1,.1,-.05,-.1,-.01],[.635,1,0,.0133,.004,-.03],[.68,1,0,.0133,.004,-.096],[.695,1,.35,.0133,.012,-.086],[.745,0,.8,-.03,-.03,.02],[.785,0,0],[1,0,0]]);return}
 if(w.t=='shotgun'&&!w.mg){""")
sub("up=k==10,ps=w.ps,K=[at(0,0,0,0),","up=k==10,ps=w.ps&&!w.lm,tl=k&&k!=14?0:1,K=[at(0,0,0,0),")
sub(".085+md*.3,0,0,0,k?0:-14)",".085+md*.3,0,0,0,-14*tl)");sub(".06+md*.3,-.004,0,0,k?0:-10)",".06+md*.3,-.004,0,0,-10*tl)")
sub("}else K.push(at(.625,1,.8,0,-.024,-.03,.012));\n","}else K.push(at(.625,1,.8,0,-.024,-.03,.012));if(w.mg){K.push(at(.72,0,.8,0,-.022,-.03,.02),at(.79,0,0,0),at(1,0,0,0));HL.T=hTrack(HL,K);return}\n")
sub("let VMU=0,VMZ=0;const hw4=[1,0,0,0];function vmHands(w,u,bz){const z=gun.scale.x,kn=w.t=='knife';","""// a hand (metres) or a part of the weapon turned by a round a pin that goes across the weapon
function hPin(h,a,y,z){const m=h.m,q=hq0.setFromAxisAngle(hv0.set(1,0,0),a);m.position.y-=y;m.position.z-=z;m.position.applyQuaternion(q);m.position.y+=y;m.position.z+=z;m.quaternion.premultiply(q)}
function gPin(o,a,y,z){const c=Math.cos(a),s=Math.sin(a);o.quaternion.set(Math.sin(a/2),0,0,Math.cos(a/2));o.position.set(0,y-(y*c-z*s),z-(y*s+z*c))}
let SHR=null;const BRS=[.475,.68];
let VMU=0,VMZ=0;const hw4=[1,0,0,0];function vmHands(w,u,bz){const z=gun.scale.x,kn=w.t=='knife',BA=w.br&&u>0?.78*(SS(.09,.19,u)-SS(.8,.875,u)):0,pm=VMT=='shotgun'||w.mg;""")
sub("const a=v>0?.95*(SS(.485,.53,v)-SS(.86,.92,v)):0,y=.012;","const a=v>0?.95*(SS(.485,.53,v)-SS(.86,.92,v)):0,y=VMT=='rys'?0:.012;")
sub(" if(PMP&&!(HR&&HR.T))PMP.position.z=bz;\n"," if(PMP&&w.br)gPin(PMP,-.62*(ammo[wi]>0?1-SS(.1,.2,PMT):u>0?1-SS(.09,.19,u):1),-.0014,-.0111);else if(PMP&&!(HR&&HR.T))PMP.position.z=bz;\n")
sub("if(u>0&&T)hGo(HL,T,u,VMT=='shotgun'?bz*z:0);","if(u>0&&T){hGo(HL,T,u,pm?bz*z:0);if(BA)hPin(HL,-BA,-.0245,-.078)}")
sub("hv0.z+=d*.02+(VMT=='shotgun'?bz*z:0);","hv0.z+=d*.02+(pm?bz*z:0);")
sub("if(SHL){let q=0;if(u>0)for(const t of SHT)if(u>t-.06&&u<t+.012)q=1;","if(SHL){let q=0;if(u>0)for(const t of w.br?BRS:SHT)if(u>t-(w.br?.09:.06)&&u<t+(w.br?.004:.012))q=1;")
sub(" if(MAG){const g=MAG.userData.gen,ps=w.ps;let v="," if(MAG&&w.br){gPin(MAG,-BA,-.034,-.1083);if(SHR)SHR.forEach((m,i)=>{m.visible=!(u>.2&&u<BRS[i])})}\n else if(MAG){const g=MAG.userData.gen,ps=w.ps&&!w.lm;let v=")
# --- places, sights, the turn in the reload
sub("deagle:[.085,-.085,-.42,.06,.033,-.46]};","deagle:[.085,-.085,-.42,.06,.033,-.46],plz:[.115,-.118,-.476,.05,.083,-.34],gdk:[.115,-.122,-.464,.05,.0958,-.36],srn:[.11,-.11,-.455,.05,.0605,-.36],obr:[.11,-.14,-.46,.05,.03,-.4],jlo:[.085,-.075,-.43,.06,.0405,-.45],sps:[.115,-.115,-.462,.05,.1245,-.35],srj:[.112,-.122,-.462,.05,.0647,-.35],trn:[.112,-.128,-.475,.05,.082,-.38],isk:[.085,-.088,-.42,.06,.0325,-.46],rys:[.12,-.116,-.5,.045,.0778,-.34]};")
sub("smg:[0,.04025,-.27,0,.04125,.045]},SGV={};","smg:[0,.04025,-.27,0,.04125,.045],plz:[0,.0828,-.5826,0,.0813,.111],gdk:[0,.0958,-.13,0,.0958,.14],srn:[0,.0611,-.0951,0,.0597,.2038],obr:[0,.0222,-.4417,0,.0465,-.029],jlo:[0,.0403,-.1458,0,.041,.1167],sps:[0,.1247,-.1694,0,.1243,.125],srj:[0,.0647,-.3458,0,.0646,.1618],trn:[0,.0803,-.2507,0,.0831,.23],isk:[0,.0319,-.1535,0,.0328,.0819],rys:[0,.0778,-.3,0,.0778,.1]},SGV={};")
sub("RLP.spistol=RLP.deagle=RLP.pistol;","RLP.spistol=RLP.deagle=RLP.isk=RLP.pistol;RLP.gdk=RLP.rifle2;RLP.srn=RLP.srj=RLP.smg;RLP.sps=RLP.bull;RLP.rys=RLP.sniper;RLP.jlo=[-.031,.05,-.031,.28,.18,-.42];RLP.trn=[-.05,.07,-.04,.26,.18,-.5];RLP.obr=[-.055,.065,-.03,.22,.22,-.2];\n// how far the slide or the handle runs back with every shot\nconst KBK={rifle:.06,asniper:.06,plz:.06,gdk:.05,jlo:.045,isk:.05};")
sub("sg=w.t=='shotgun',E=u>0?SS(0,.11,u)*(1-SS(sg?.82:.88,1,u)):0,ps=w.ps?1:0;","sg=w.t=='shotgun'&&!w.mg&&!w.br,E=u>0?SS(0,.11,u)*(1-SS(sg?.82:.88,1,u)):0,ps=w.ps?1:0;")
sub("if(X(.88))KV.vz+=.8}else{if(X(.155))","if(X(.88))KV.vz+=.8}else if(w.br){if(X(.14))KV.vp-=1.1;if(X(.2))for(let i=ammo[wi];i<w.mag;i++)eject('shotgun',[i?-.0185:.0185,.03,-.1]);for(const t of BRS)if(X(t)){KV.vp-=.5;KV.vz-=.15}if(X(.872)){KV.vp+=2.2;KV.vz+=.4}}else{if(X(.155))")
sub("if(X(.79))KV.vz+=.9;if(X(.83))KV.vz-=.7}}bz=sg?(VMT=='shotgun'?.1*(SS(.85,.9,u)-SS(.92,.98,u)):0):","if(X(w.mg?.87:.79))KV.vz+=.9;if(X(w.mg?.95:.83))KV.vz-=.7}}bz=sg||w.mg||w.br?(VMT=='shotgun'||w.mg?.1*(SS(.85,.9,u)-SS(.92,.98,u)):0):")
sub("else{RLU=0;if(VMT=='shotgun'){bz=","else{RLU=0;if(VMT=='shotgun'||w.mg){bz=")
sub("}else if(VMT=='sniper'){const e=SS(.36,.46,PMT)","}else if(VMT=='sniper'||VMT=='rys'){const e=SS(.36,.46,PMT)")
sub("else if(VMT=='rifle'||VMT=='asniper')bz=.06*Math.max(0,1-Math.abs(PMT-.028)/.028)}","else if(KBK[VMT])bz=KBK[VMT]*Math.max(0,1-Math.abs(PMT-.028)/.028)}\n  // the slide stays behind when the magazine is empty\n  if(VMT=='isk'&&!(ammo[wi]>0))bz=Math.max(bz,.05*(1-SS(.585,.61,u)));")
# --- building
sub("asniper:['asn',1.42,.5,0,0,-.945]},WMG=","asniper:['asn',1.42,.5,0,0,-.945],...Object.fromEntries(Object.entries({plz:[.393,.986],gdk:[.357,.804],srn:[.418,.605,.005],obr:[.192,.518],jlo:[.096,.322],sps:[.418,.76],srj:[.356,.676],trn:[.328,.566,.012],isk:[.0805,.208],rys:[.397,1.045]}).map(([k,[x,m,y]])=>[k,[k,0,x,0,0,(x-m)/.72,(y||0)/.72]]))},\n // the part of a magazine that is hidden in the weapon: middle y,z, size, slope\n MGB={isk:[-.1083,.0567,.0264,.111,.0417,-.2142],trn:[-.1285,.1144,.0403,.128,.0847,-.0828],rys:[-.0611,-.1292,.0306,.1056,.0833,0]},WMG=")
sub("WMG.clear();MAG=PMP=SHL=null;const w=","WMG.clear();MAG=PMP=SHL=SHR=null;const w=")
sub(" if(q){glGun(q[0],"," if(q&&GLM[q[0]]){glGun(q[0],")
sub(" if(w.t=='shotgun'){const x=t=='ashot',y=x?-.0333:-.0222,z=x?-.0861:-.0389;"," if(MAG&&MGB[t]){const [y,z,a,b,c,r]=MGB[t],m=new THREE.Mesh(new THREE.BoxGeometry(a,b,c),flatMat('mg',[62,64,68],.34,.85));m.position.set(0,y,z);m.rotation.x=r;MAG.add(m)}\n if(MAG&&w.br){SHR=[-1,1].map(s=>{const m=cyl(.0155,.004,flatMat('br',[214,172,88],.26,1),s*.0185,0,-.0605);MAG.add(m);return m})}\n if(w.t=='shotgun'&&!w.mg){const x=t=='ashot',y=w.br?-.0056:x?-.0333:-.0222,z=w.br?.0306:x?-.0861:-.0389;")
sub("flash.position.set(0,.02,fz);","flash.position.set(0,q&&q[6]!=null?q[6]:.02,fz);")
sub("if(!c.length)return;f.visible=true;f.scale.setScalar(k);","if(!c.length)return;if(w.br)f.position.x=ammo[wi]&1?-.0185:.0185;f.visible=true;f.scale.setScalar(k);")
# --- cases
sub("function eject(t){if(t=='knife')return;","function eject(t,o){if(t=='knife')return;")
sub("V1.set(.03,.055,-.06).multiplyScalar(gun.scale.x)","V1.set(...(o||[.03,.055,-.06])).multiplyScalar(gun.scale.x)")
sub("V2.set(RN(1.5,2.4),RN(1.1,1.9),RN(.1,.7)).applyQuaternion(q);caseOut(","V2.set(o?RN(-.35,.35):RN(1.5,2.4),RN(1.1,1.9),o?RN(.7,1.3):RN(.1,.7)).applyQuaternion(q);caseOut(")
sub("else if((w.m||w.t)=='shotgun')CSP={t:.33,k:c,w:wi};else eject(c)}","else if((w.m||w.t)=='shotgun'||w.mg)CSP={t:.33,k:c,w:wi};else if(!w.br)eject(c)}")
# --- bots: length of the weapon, where the hands hold it
sub("bull:.75,rifle3:.95};","bull:.75,rifle3:.95,plz:.8,gdk:.72,srn:.52,obr:.47,jlo:.34,sps:.68,srj:.6,trn:.54,isk:.27,rys:.95};")
sub("deagle:[.03,.02,-.55,-.028,.11,.1,-.05,.09,2]},GRS=","deagle:[.03,.02,-.55,-.028,.11,.1,-.05,.09,2],plz:[.135,-.06,-.45,-.001,.139,.3,.061,-.125,0],gdk:[.135,-.04,-.41,-.019,.091,.19,.029,-.187,0],srn:[.125,-.08,-.34,.022,-.054,.07,.015,-.157,1],obr:[.13,-.07,-.5,.011,.145,.7,.03,-.08,0],jlo:[.03,-.024,-.5525,.013,.115,.16,-.006,.0975,2],sps:[.135,-.033,-.39,-.027,.014,.21,.038,-.149,0],srj:[.125,-.064,-.36,.004,.04,.19,.062,-.168,0],trn:[.13,-.04,-.35,-.021,.037,.08,.017,-.169,0],isk:[.03,.001,-.5175,-.012,.08,.22,-.031,.0625,2],rys:[.135,-.01,-.525,-.052,.198,.32,-.009,-.068,0]},GRS=")
sub("k=k||(side?'ak':'m4');const T=","k=k||(side?'ak':'m4');if(!BGD[k])k=side?'ak':'m4';const T=")
# --- kick, bullets, spread
sub("smg:[.95,1],pdw:[.85,.85]};","smg:[.95,1],pdw:[.85,.85],plz:[1.3,1.3],gdk:[1.25,1.2],srn:[.9,.95],obr:[2.6,4],jlo:[1,1.7],sps:[1.15,1.05],srj:[.9,.9],trn:[2.1,3],isk:[1,2.5],rys:[2.2,2.9]};")
sub("shotgun:[.22,.6],ashot:[.22,.6]},","shotgun:[.22,.6],ashot:[.22,.6],plz:[1.05,.975],gdk:[1.12,.98],srn:[.58,.84],obr:[.2,.5],jlo:[.6,.84],sps:[1.05,.975],srj:[.62,.87],trn:[.22,.6],isk:[.68,.89],rys:[1.9,.985]},")
sub("shotgun:.01,ashot:.01}[w.m||w.t]||.04;","shotgun:.01,ashot:.01,plz:.068,gdk:.07,srn:.03,obr:.012,jlo:.032,sps:.06,srj:.03,trn:.01,isk:.028,rys:.1}[w.m||w.t]||.04;")
sub("smg:.009,pdw:.008}[k]||.012,RH=","smg:.009,pdw:.008,plz:.0155,gdk:.0145,srn:.0095,obr:.05,jlo:.0155,sps:.0125,srj:.0085,trn:.04,isk:.0165,rys:.042}[k]||.012,RH=")
sub("smg:.007,pdw:.006}[k]||.004,n=","smg:.007,pdw:.006,plz:.0105,gdk:.009,srn:.009,jlo:.008,sps:.008,srj:.006}[k]||.004,n=")
sub("hurt(t,bw.t=='sniper'?(t.isP&&dist>25?","hurt(t,bw.t=='sniper'?(bw.dmg<100?50+Math.random()*28:t.isP&&dist>25?")
# --- the scope of «Гадюка» shows the picture of the sight like «Бульдог»
sub("d:'Компактний булпап з прицілом'}","op:1,d:'Компактний булпап з прицілом'}")
sub("const dotView=scoped&&w.m=='bull'&&cam.fov<SET.fov-6,","const dotView=scoped&&w.op&&cam.fov<SET.fov-6,")
sub("(w.t=='sniper'||w.m=='bull'&&cam.fov<SET.fov-6)","(w.t=='sniper'||w.op&&cam.fov<SET.fov-6)")
sub("&&T&&!W[wi].ps,bo=","&&T&&(!W[wi].ps||W[wi].lm),bo=")
# --- sounds
sub("  sil:{L:.34,cf:900,","""  plz:{L:.9,cf:1650,cd:.0062,c:1,b:[[470,1.1,.042,.95],[1250,1.2,.025,.72],[2950,1,.012,.48]],t:[172,52,.07,1],dr:2.4,tl:[.19,.33,3800,310],ec:[[.072,.2],[.13,.13],[.225,.08]],m:[[.05,2600,.13],[.08,1850,.09]]},
  gdk:{L:.92,cf:1800,cd:.0058,c:1.02,b:[[490,1.15,.041,.92],[1320,1.3,.024,.72],[3050,1,.011,.48]],t:[176,55,.066,.97],dr:2.4,tl:[.185,.33,4200,320],ec:[[.072,.19],[.13,.13],[.22,.08]],m:[[.048,2750,.1],[.077,2000,.07]]},
  srn:{L:.42,cf:2500,cd:.0036,c:.95,b:[[860,1.3,.021,.82],[2300,1.3,.014,.65]],t:[222,90,.034,.6],dr:1.95,tl:[.085,.22,4500,440],ec:[[.055,.12],[.1,.07]],m:[[.028,2900,.17],[.046,2200,.1]]},
  obr:{L:1.3,cf:850,cd:.013,c:1,b:[[210,.9,.1,1.15],[600,.9,.065,1],[1600,.8,.028,.5]],t:[115,34,.14,1.3],dr:3,tl:[.3,.46,2700,180],ec:[[.09,.28],[.17,.2],[.3,.12]]},
  jlo:{L:.45,cf:2250,cd:.004,c:.95,b:[[820,1.25,.024,.86],[2100,1.25,.015,.65]],t:[214,82,.038,.66],dr:2,tl:[.1,.24,4100,400],ec:[[.06,.14],[.11,.08]],m:[[.04,3000,.16],[.062,2500,.1]]},
  sps:{L:.85,cf:2000,cd:.005,c:1.02,b:[[580,1.2,.035,.88],[1550,1.3,.022,.73],[3400,1,.01,.47]],t:[180,60,.058,.88],dr:2.3,tl:[.165,.31,4400,330],ec:[[.07,.18],[.128,.12],[.215,.07]],m:[[.045,2650,.11]]},
  srj:{L:.5,cf:2400,cd:.0038,c:.95,b:[[830,1.3,.023,.83],[2150,1.3,.0145,.65]],t:[220,88,.036,.62],dr:2,tl:[.09,.23,4400,430],ec:[[.058,.13],[.105,.08]],m:[[.032,3200,.13],[.052,2400,.08]]},
  trn:{L:1.1,cf:1000,cd:.0105,c:.95,b:[[270,.9,.08,1.08],[720,.9,.05,.93],[1850,.85,.022,.48]],t:[130,40,.11,1.15],dr:2.7,tl:[.24,.42,3000,210],ec:[[.085,.25],[.16,.17],[.27,.1]]},
  isk:{L:.5,cf:2150,cd:.0042,c:1,b:[[890,1.2,.026,.88],[2050,1.2,.015,.65]],t:[216,82,.042,.7],dr:2.05,tl:[.11,.26,4200,400],ec:[[.062,.14],[.115,.08]],m:[[.046,2900,.16],[.072,3500,.1]]},
  rys:{L:1.35,cf:1250,cd:.0095,c:1.05,nw:.0013,b:[[340,.9,.066,1],[900,1,.04,.83],[2200,.9,.017,.5]],t:[132,40,.12,1.15],dr:2.7,tl:[.3,.42,3500,200],ec:[[.088,.25],[.165,.17],[.29,.11]]},
  sil:{L:.34,cf:900,""")
sub("sniper:'sniper',asniper:'asniper'},RJ=","sniper:'sniper',asniper:'asniper',"+','.join(f"{k}:'{k}'" for k in K10)+"},RJ=")
sub("else if(o.t=='shotgun'&&!o.auto)RLS.push(","else if(o.t=='shotgun'&&!o.auto&&!o.br)RLS.push(")
sub("if(w.m!='ashot'&&w.t=='shotgun'){for(let i=0;i<5;i++)","if(w.br){A('magOut',T*.1,.36,.78);A('shell',T*.46,.34);A('shell',T*.665,.34);A('bolt',T*.86,.46,.84)}else if(w.m!='ashot'&&w.t=='shotgun'&&!w.mg){for(let i=0;i<5;i++)")
sub("A('magIn',T*.55,.42,r);A('bolt',T*.8,.38,r)}}","A('magIn',T*.55,.42,r);w.mg?A('pump',T*.84,.36):A('bolt',T*.8,.38,r)}}")
# --- shop
sub("const gunSig=()=>(buyOpen?[1,SIDE,","const byPr=(a,b)=>(W[a].price||0)-(W[b].price||0),gunSig=()=>(buyOpen?[1,GNP.ok,SIDE,")
sub(" [['Штурмові гвинтівки',SGN[SIDE].r],['Снайперські гвинтівки',COMG[0]],['Пістолети-кулемети',COMG[1]],['Дробовики',COMG[2]]].forEach(([nm,ids])=>{hd(nm);ids.forEach("," const sd=SGN[SIDE];[['Штурмові гвинтівки',sd.r],['Снайперські гвинтівки',[...sd.a,...COMG[0]]],['Пістолети-кулемети',[...sd.m,...COMG[1]]],['Дробовики',[...sd.g,...COMG[2]]]].forEach(([nm,ids])=>{hd(nm);ids.filter(gunOk).sort(byPr).forEach(")
sub(" hd('Пістолети');[pst(SIDE),7].forEach(i=>{const w=W[i],own=sec==i,pr=i==7?w.price:0;"," hd('Пістолети');[pst(SIDE),...sd.q.filter(gunOk),7].forEach(i=>{const w=W[i],own=sec==i,pr=i==pst(SIDE)?0:w.price;")
# --- what the bots buy
sub(",SMG=[[2,1250],[10,2350],[3,1800],[13,2600]],PR=[300,300,200,400];",",PR=[300,300,200,400];")
sub("const RIF=SGN[tm?1-SIDE:SIDE].r.map(i=>[i,W[i].price]).sort((a,b)=>a[1]-b[1]),avg=","const sd=SGN[tm?1-SIDE:SIDE],PL=L=>L.filter(gunOk).map(i=>[i,W[i].price]).sort((a,b)=>a[1]-b[1]),RIF=PL(sd.r.filter(i=>W[i].price>2500)),SMG=PL([...sd.m,...sd.g,...COMG[1],...COMG[2],...sd.r.filter(i=>W[i].price<2500)]),PST=PL([...sd.q,7]),avg=")
sub("let snip=tb.some(b=>b.w==4||b.w==11);","let snip=tb.some(b=>b.w!=null&&W[b.w].t=='sniper');")
sub("hasP=b.w!=null&&![1,7,12].includes(b.w);","hasP=b.w!=null&&!isPs(b.w),pis=()=>{const c=PST[Math.random()*PST.length|0];if(c&&buy(c[1]))b.w=c[0]};")
sub("else if(Math.random()<.6&&buy(700))b.w=7}","else if(Math.random()<.6)pis()}")
sub("else if(eco){if(b.w==null&&Math.random()<.2&&buy(700))b.w=7}","else if(eco){if(b.w==null&&Math.random()<.25)pis()}")
sub("c=r[Math.random()*r.length|0]||RIF.find(x=>x[1]<=m);if(c&&buy(c[1]))b.w=c[0]}}else{const r=SMG.filter(x=>x[1]<=m-650),","c=r[Math.random()*r.length|0]||RIF.find(x=>x[1]<=m)||SMG.filter(x=>x[1]<=m).pop();if(c&&buy(c[1]))b.w=c[0]}}else if(!snip&&sd.a.some(gunOk)&&Math.random()<.14&&buy(W[sd.a[0]].price)){b.w=sd.a[0];snip=true}else{const r=SMG.filter(x=>x[1]<=m-650),")
# --- free fight: every bot has its own weapon for the whole match; arms race with all of them
sub("placeTeams();planRound();botBuy();","placeTeams();planRound();botBuy();if(mode==2&&!NET.want)bots.forEach(b=>{if(!b.on)return;const L=SGN[(AG[b.agI]||AG[2]).side];if(b.w==null||![...L.r,...L.m].includes(b.w)){const q=[...L.r,...L.m].filter(gunOk);b.w=q[Math.random()*q.length|0]}});")
sub("DMT=30,ARL=[0,6,8,9,2,10,3,13,4,7,12,1,5];","DMT=30,ARA=[0,6,15,8,9,14,19,10,20,2,16,13,3,21,17,4,23,7,18,22,12,1,5];let ARL=ARA;")
sub("function needNewMatch(){if(mode==2){dmK=0;arI=0;","function needNewMatch(){if(mode==2){dmK=0;arI=0;ARL=ARA.filter(gunOk);")
# --- the inspect view waits for the model
sub("function openInsp(sk,isOn,act){if(sk.w==4&&!HM){","function openInsp(sk,isOn,act){if(sk.w==4&&!HM||sk.w<2&&!gunOk(sk.g)){")
