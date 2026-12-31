// keeps the page of the game on the phone: it opens without internet; the big files are kept by the page itself (IndexedDB)
const C='shturm-2b1683ea73',CORE=["./", "app.webmanifest", "three.min.js?v=128", "fonts/rubik-cyrillic.woff2", "fonts/rubik-latin.woff2", "fonts/russoone-cyrillic.woff2", "fonts/russoone-latin.woff2", "app/icon-180.png?v=1", "app/icon-192.png?v=1", "d/av.jpg?v=1", "d/k.jpg?v=1", "d/kp.jpg?v=1", "maps/0.jpg?v=7", "maps/1.jpg?v=7", "maps/2.jpg?v=7", "maps/3.jpg?v=7", "maps/4.jpg?v=7", "maps/5.jpg?v=7", "maps/6.jpg?v=7", "files.json", "snd/v1.mp3?v=9c0aca", "snd/v2.mp3?v=9c0aca", "maps/w0.jpg?v=5", "maps/w1.jpg?v=5", "maps/w2.jpg?v=5", "maps/w3.jpg?v=5", "maps/w4.jpg?v=5", "maps/w5.jpg?v=5", "maps/w6.jpg?v=5"];
addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>Promise.all(CORE.map(u=>fetch(u,{cache:'no-cache'}).then(r=>r.ok&&c.put(u,r)).catch(()=>{})))).then(()=>skipWaiting())));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('shturm-')&&n!==C).map(n=>caches.delete(n)))).then(()=>clients.claim())));
addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);if(q.method!=='GET'||u.origin!==location.origin)return;
 // the page is given only at its own address: a link to a file (the program for Windows) has to bring the file
 const w=u.pathname.slice(new URL('./',location).pathname.length);if(/^pc\//.test(w)||q.mode==='navigate'&&w&&w!=='index.html')return;
 if(q.mode==='navigate'){e.respondWith((async()=>{const c=await caches.open(C),old=await c.match('./'),net=fetch('./',{cache:'no-cache'}).then(r=>{if(r.ok)c.put('./',r.clone());return r});if(!old)return net;return Promise.race([net.catch(()=>old),new Promise(r=>setTimeout(()=>r(old),4000))])})());return}
 if(/\/(d\/\d|th\/|sk\/|ag\/|m\/|t2\/|sky\/|tx\/|lm\/)/.test(u.pathname))return;
 e.respondWith((async()=>{const c=await caches.open(C);if(/files\.json$/.test(u.pathname))try{const r=await fetch(q,{cache:'no-cache'});if(r.ok)c.put(q,r.clone());return r}catch(x){const o=await c.match(q);if(o)return o;throw x}
  const o=await c.match(q);if(o)return o;const r=await fetch(q);if(r.ok)c.put(q,r.clone());return r})())});
