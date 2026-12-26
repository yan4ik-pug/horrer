// a site for the tests of the program: node srv.js port folder ; /ctl?v=2&down=0&bad=regex&raw=1 changes what it gives
const http=require('http'),fs=require('fs'),path=require('path'),crypto=require('crypto');const [,,PORT,DIR]=process.argv,sha=b=>crypto.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');
const st={v:1,down:0,bad:null,raw:1,list:1,n:0,hits:{}};const read=p=>fs.readFileSync(path.join(DIR,p)),P0=JSON.parse(read('pc.json'));
// version 2: another page, another small map file and one new file; version 3: only the page
const over=v=>{const o={};if(v>1){o['index.html']=Buffer.from(String(read('index.html')).replace(/<title>[^<]*/,'<title>Штурм v'+v));o['maps/0.jpg']=read('maps/1.jpg');o['d/new'+v+'.json']=Buffer.from('{"v":'+v+'}')}return o};
const list=v=>{const o=over(v),f={...P0.files};for(const p in o)f[p]=[sha(o[p]),o[p].length];return{id:v==1?P0.id:'v'+v+'x'.repeat(30),files:f}};
http.createServer((q,r)=>{const u=new URL(q.url,'http://x');if(u.pathname=='/ctl'){for(const [k,x] of u.searchParams)st[k]=k=='bad'?(x?new RegExp(x):null):+x;const s={...st,bad:String(st.bad)};st.n=0;st.hits={};r.end(JSON.stringify(s));return}
 if(st.down){q.socket.destroy();return}st.n++;let m=/^\/(s|r\/[^/]+)\/(.*)$/.exec(decodeURIComponent(u.pathname));if(!m||(m[1]!='s'&&!st.raw)){r.statusCode=404;r.end('no');return}const p=m[2]||'index.html',k=m[1][0];st.hits[k]=(st.hits[k]||0)+1;
 let b;try{b=p=='pc.json'?(st.list?Buffer.from(JSON.stringify(list(st.v))):null):over(st.v)[p]||read(p)}catch(e){b=null}if(!b){r.statusCode=404;r.end('no');return}if(k=='s'&&st.bad&&st.bad.test(p))b=Buffer.concat([b.subarray(0,b.length>>1),Buffer.from('<broken>')]);r.setHeader('content-length',b.length);r.end(b)}).listen(+PORT,'127.0.0.1',()=>console.log('site on',PORT));
