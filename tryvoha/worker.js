// Посередник для Cloudflare Workers: бере тривоги із siren.pp.ua і дозволяє сторінці їх прочитати.
// siren.pp.ua сам не надсилає заголовок CORS, тому браузер напряму його відповідь не віддає.
export default {
  async fetch(req) {
    const h = {'access-control-allow-origin': '*', 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store'};
    if (req.method !== 'GET') return new Response(null, {status: req.method === 'OPTIONS' ? 204 : 405, headers: h});
    try {
      const r = await fetch('https://siren.pp.ua/api/v3/alerts', {cf: {cacheTtl: 5, cacheEverything: true}});
      if (!r.ok) throw Error('siren ' + r.status);
      // age: скільки секунд знімку даних на самому джерелі
      return new Response(JSON.stringify({age: Number(r.headers.get('x-snapshot-age')) || 0, alerts: await r.json()}), {headers: h});
    } catch (e) {
      return new Response(JSON.stringify({error: String(e.message || e)}), {status: 502, headers: h});
    }
  }
};
