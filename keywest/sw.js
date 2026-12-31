// Тримає гру на телефоні: відкривається без інтернету. Після змін у файлах підніми номер версії.
const V='mile0-app-2',CORE=['./','manifest.webmanifest','three.min.js','map.js','models.js','world.js','houses.js','actors.js','audio.js','game.js','app/icon-180.png','app/icon-192.png','app/icon-512.png','app/dela-cyrillic.woff2','app/dela-latin.woff2','app/rubik-cyrillic.woff2','app/rubik-latin.woff2'];
addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(CORE.map(u=>new Request(u,{cache:'reload'})))).then(()=>skipWaiting())));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('mile0-app-')&&n!==V).map(n=>caches.delete(n)))).then(()=>clients.claim())));
addEventListener('fetch',e=>{const q=e.request;if(q.method!=='GET'||new URL(q.url).origin!==location.origin)return;e.respondWith(caches.open(V).then(c=>c.match(q.mode==='navigate'?'./':q,{ignoreSearch:true})).then(r=>r||fetch(q)))});
