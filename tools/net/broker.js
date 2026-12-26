// a small message server for tests: takes the place of the public ones. broker(ctxOrPage,{lag:ms,down:[parts of the addresses],drop:0..1})
const T={},K={};// kept words; address -> set of clients
const fit=(s,t)=>s===t||s.endsWith('/+')&&t.startsWith(s.slice(0,-1))&&!t.slice(s.length-1).includes('/');
module.exports=async function(ctx,o={}){const opt=Object.assign({lag:40,down:[],drop:0,n:0,bytes:0},o);
 await ctx.routeWebSocket(u=>/mqtt|shiftr/.test(u.href),ws=>{const url=ws.url();if(opt.down.some(d=>url.includes(d))){setTimeout(()=>ws.close({code:1006>4000?1006:4000}).catch(()=>{}),50);return}
  const C=T[url]=T[url]||new Set(),me={subs:new Set(),send:b=>setTimeout(()=>{try{ws.send(Buffer.from(b))}catch(e){}},opt.lag/2+Math.random()*opt.lag*.3),ws};let buf=Buffer.alloc(0);
  ws.onMessage(m=>{if(opt.off)return;buf=Buffer.concat([buf,Buffer.isBuffer(m)?m:Buffer.from(m,'binary')]);for(;;){if(buf.length<2)return;let n=0,k=1,s=0,b;do{if(k>=buf.length)return;b=buf[k++];n|=(b&127)<<s;s+=7}while(b&128);if(buf.length<k+n)return;const h=buf[0],d=buf.subarray(k,k+n),all=buf.subarray(0,k+n);buf=buf.subarray(k+n);
   if(h>>4==1){if(d.subarray(2,6).toString()!='MQTT'||d[6]!=4)throw Error('bad connect');C.add(me);me.send([0x20,2,0,0])}
   else if(h>>4==8){let q=2;const N=[];while(q<d.length){const l=d.readUInt16BE(q),t=d.subarray(q+2,q+2+l).toString();q+=3+l;me.subs.add(t);N.push(t)}me.send([0x90,2+N.length,d[0],d[1],...N.map(()=>0)]);for(const t in K[url]||{})if(N.some(s=>fit(s,t)))me.send(K[url][t])}
   else if(h>>4==12)me.send([0xD0,0]);
   else if(h>>4==14){C.delete(me)}
   else if(h>>4==3){const l=d.readUInt16BE(0),t=d.subarray(2,2+l).toString();opt.n++;opt.bytes+=all.length;if(Math.random()<opt.drop)continue;for(const c of C)if([...c.subs].some(s=>fit(s,t)))c.send(Buffer.concat([Buffer.from([0x30]),all.subarray(1)]));if(h&1){const R=K[url]=K[url]||{};if(d.length>2+l)R[t]=Buffer.from(all);else delete R[t]}}}});
  ws.onClose(()=>{C.delete(me);try{ws.close()}catch(e){}});
 });return opt};
