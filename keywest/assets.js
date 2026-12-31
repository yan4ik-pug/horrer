// Готові моделі й фототекстури: читання .bin (див. tools/assets/pack.py) та матеріали
const STD=[],TL=new T3.TextureLoader(),AS={n:0,done:0,err:[]};
const track=p=>{AS.n++;return p.then(r=>{AS.done++;return r})};
const retry=async(f,k=3)=>{for(;;)try{return await f()}catch(e){if(--k<=0){AS.err.push(String(e.message||e));throw e}await new Promise(r=>setTimeout(r,700))}};
function tex(u,srgb=true,rep=false){return track(retry(()=>new Promise((a,b)=>TL.load(u,t=>{t.flipY=false;if(srgb)t.encoding=T3.sRGBEncoding;if(rep)t.wrapS=t.wrapT=T3.RepeatWrapping;t.anisotropy=4;a(t)},undefined,()=>b(Error(u))))))}
async function bin(u){const B=await track(retry(async()=>{const r=await fetch(u);if(!r.ok)throw Error(u+' '+r.status);return r.arrayBuffer()})),n=new DataView(B).getUint32(0,true),h=JSON.parse(new TextDecoder().decode(new Uint8Array(B,4,n))),o=4+n,G={};
  for(const k in h.m){const m=h.m[k],g=new T3.BufferGeometry,q=new Int16Array(B,o+m.p,m.n*4),p=new Float32Array(m.n*3),s=m.s/32767;for(let i=0;i<m.n;i++)for(let j=0;j<3;j++)p[i*3+j]=q[i*4+j]*s+m.c[j];
    const N=new Int8Array(B,o+m.q,m.n*4),nn=new Int8Array(m.n*4);nn.set(N);const at=(k,a,c,z)=>g.setAttribute(k,new T3.BufferAttribute(a,c,z)),ib=(a,c)=>new T3.InterleavedBufferAttribute(new T3.InterleavedBuffer(a,4),c,0,true);at('position',p,3);g.setAttribute('normal',ib(nn,3));
    if(m.u!==undefined)at('uv',new Uint16Array(B,o+m.u,m.n*2),2,true);if(m.k!==undefined)g.setAttribute('color',ib(new Uint8Array(B,o+m.k,m.n*4),3));
    if(m.j!==undefined){at('skinIndex',new Uint8Array(B,o+m.j,m.n*4),4);at('skinWeight',new Uint8Array(B,o+m.w,m.n*4),4,true)}
    g.setIndex(new T3.BufferAttribute(new(m.b?Uint32Array:Uint16Array)(B,o+m.i,m.t),1));g.computeBoundingSphere();G[k]=g}
  return{h,g:G}}
const std=o=>{const m=new T3.MeshStandardMaterial({roughness:.8,metalness:0,...o});STD.push(m);return m};
