// Проверка схемы «английский в корне, русский в /ru» на запущенном сервере.
//   PORT=3200 INDEXNOW=off node timeweb-server.js &   затем   node .seo/en-root-test.mjs http://localhost:3200
const B = process.argv[2] || 'http://localhost:3200', O = 'https://makebiztechnologies.com';
const get = async (p) => { const r = await fetch(B + p, { redirect: 'manual' }); return { s: r.status, l: (r.headers.get('location') || '').replace(B, ''), t: await r.text() }; };
let bad = 0, n = 0; const ok = (c, m) => { n++; if (!c) { bad++; if (bad < 60) console.log('FAIL', m); } };
const sm = (await get('/sitemap.xml')).t;
const locs = [...sm.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1].replace(O, '') || '/');
ok(new Set(locs).size === locs.length, 'повторы в карте'); ok(!/\.com\/en(\/|<|")/.test(sm), '/en в карте');
const links = new Map(); let ru = 0, en = 0; const alt = new Map();
for (const p of locs) {
  const r = await get(p); ok(r.s === 200, `${p} ${r.s} ${r.l}`); if (r.s !== 200) continue;
  const isRu = /^\/ru(\/|$)/.test(p); isRu ? ru++ : en++;
  const h = r.t, one = (re) => (re.exec(h) || [])[1];
  ok(one(/<html[^>]*lang="(\w+)/) === (isRu ? 'ru' : 'en'), `${p} lang`);
  const cyr = (h.replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>|<[^>]+>/g, ' ').match(/[а-яё]/gi) || []).length;
  ok(isRu ? cyr > 500 : cyr < 60, `${p} кириллицы ${cyr}`);
  ok(one(/rel="canonical" href="([^"]+)"/) === O + p, `${p} canonical ${one(/rel="canonical" href="([^"]+)"/)}`);
  ok(one(/og:url" content="([^"]+)"/) === O + p, `${p} og:url ${one(/og:url" content="([^"]+)"/)}`);
  const hl = {}; for (const m of h.matchAll(/<link\b[^>]*hreflang="([^"]+)"[^>]*href="([^"]+)"/g)) hl[m[1]] = m[2];
  ok(hl.ru && hl.en && hl['x-default'] === hl.en && hl[isRu ? 'ru' : 'en'] === O + p, `${p} hreflang ${JSON.stringify(hl)}`); alt.set(p, hl);
  const sw = isRu ? /<a href="([^"]+)" hreflang="en"/.exec(h) : /<a href="([^"]+)" hreflang="ru"/.exec(h);
  ok(sw && O + sw[1] === hl[isRu ? 'en' : 'ru'], `${p} переключатель ${sw && sw[1]}`);
  for (const m of h.matchAll(/<script[^>]*ld\+json[^>]*>([\s\S]*?)<\/script>/g)) { try { JSON.parse(m[1]); } catch (e) { ok(false, `${p} JSON-LD`); } }
  ok(!/makebiztechnologies\.com\/en[\/"#]|href="\/en(?!\/rss\.xml)[\/"#]/.test(h), `${p} остался /en`);
  ok(!h.includes('/^\\/en(\\/|$)/'), `${p} скрипт узнаёт язык по /en`);
  for (const m of h.matchAll(/(?:href|src)="(\/(?!\/)[^"#?]*)/g)) if (!links.has(m[1])) links.set(m[1], p);
  for (const m of h.matchAll(/https:\/\/makebiztechnologies\.com(\/[^\s"'<>()#?\\]*)/g)) { const u = m[1].replace(/[.,;:]+$/, ''); if (!links.has(u)) links.set(u, p + ' (abs)'); }
  // ссылки внутри страницы не уводят на другой язык, кроме переключателя
  const cross = [...h.matchAll(/<a\b([^>]*)href="(\/(?!\/)[^"#?]*)"([^>]*)>/g)].filter((m) => !/hreflang/.test(m[1] + m[3]) && !/\.\w+$/.test(m[2]) && !/^\/(ru)?$/.test(m[2]) && /^\/ru(\/|$)/.test(m[2]) !== isRu);
  const logo = /<a\b[^>]*class="[^"]*(?:logo|brand)[^"]*"[^>]*href="([^"]+)"|<a\b[^>]*href="([^"]+)"[^>]*class="[^"]*(?:logo|brand)/.exec(h); ok(logo && (logo[1] || logo[2]) === (isRu ? '/ru' : '/'), `${p} логотип ${logo && (logo[1] || logo[2])}`);
  ok(!cross.length, `${p} ссылка на другой язык: ${cross.slice(0, 3).map((m) => m[2])}`);
}
for (const [p, hl] of alt) { const o = alt.get((hl[/^\/ru(\/|$)/.test(p) ? 'en' : 'ru'] || '').replace(O, '') || '/'); ok(o && o.ru === hl.ru && o.en === hl.en, `${p} пара не взаимна`); }
for (const [u, from] of links) { const r = await get(u); ok(r.s === 200, `ссылка ${u} на ${from}: ${r.s} ${r.l}`); }
for (const f of ['/llms.txt', '/llms-full.txt', '/en/llms-full.txt', '/rss.xml', '/en/rss.xml']) { const t = (await get(f)).t; ok(t.length > 500 && !/makebiztechnologies\.com\/en(\/(?!llms|rss)|[)\s<])/.test(t), `${f} остался /en`);
  for (const m of new Set([...t.matchAll(/https:\/\/makebiztechnologies\.com(\/[^\s"'<>()#?\\]*)/g)].map((m) => m[1].replace(/[.,;:]+$/, '')))) { const r = await get(m); ok(r.s === 200, `${f}: ${m} ${r.s} ${r.l}`); } }
// старые адреса: один шаг до живой страницы
if (process.argv[3]) for (const p of (await (await fetch(process.argv[3] + '/sitemap.xml')).text()).matchAll(/<loc>([^<]+)<\/loc>/g)) {
  const u = p[1].replace(O, '') || '/'; let r = await get(u); if (r.s === 301) { const to = r.l; r = await get(to); ok(r.s === 200, `старый ${u} -> ${to} ${r.s}`); } else ok(r.s === 200, `старый ${u} ${r.s}`); }
console.log(`адресов ${locs.length} (EN ${en}, RU ${ru}), ссылок ${links.size}, проверок ${n}, ошибок ${bad}`); process.exit(bad ? 1 : 0);
