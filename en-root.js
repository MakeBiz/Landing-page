// Английский в корне, русский в /ru (решение Антона 25.12.2026).
//
// Сборщики, новости, журнал и кейсы по-прежнему пишут файлы как раньше: русский без префикса, английский в en/.
// Здесь только перевод адресов при отдаче: снаружи /x это английская страница, /ru/x русская.
// Включается файлом .en-root в корне репозитория. Откат: переименовать .en-root и опубликовать.
//
//   внутри (файлы)      снаружи (сайт)
//   /en, /en/bitrix     /, /bitrix
//   /, /bitrix          /ru, /ru/bitrix
//   картинки, css, /api, /demo и прочее без языка не меняются

const ORIGIN = 'https://makebiztechnologies.com';
const NO_LANG = /^\/(api|demo|terra-demo|v2|v2b|_to_delete|site-v2|\.well-known)(\/|$)/;
// Адреса с такими расширениями это файлы, а не страницы
const FILE_EXT = /\.(?!html$)[a-z0-9]{2,5}$/i;

const plain = (p) => NO_LANG.test(p) || FILE_EXT.test(p);

// Сервер отдаёт сюда свои 301 (/vector -> /ai-agents/zvonki), чтобы ссылки на страницах сразу вели на конечный адрес
let resolve = () => null;
export function setResolver(fn) { resolve = fn; }

// внутренний адрес -> адрес на сайте
export function toPublic(p) {
  p = p.replace(/^(\/en){2,}(?=\/|$)/, '/en');     // в разметке части посадочных адрес собран как /en/en/...
  if (plain(p)) return p;
  if (p === '/en' || p === '/en/') return '/';
  if (p.startsWith('/en/')) return p.slice(3);
  if (p === '/ru' || p.startsWith('/ru/')) return p;
  return p === '/' ? '/ru' : '/ru' + p;
}

// адрес на сайте -> { redirect } (старый адрес) или { path } (внутренний)
// ruOnly(p): у русской страницы свой адрес, которого нет в английской версии (/ceny, /keysy, /o-kompanii)
export function toInternal(p, ruOnly) {
  if (plain(p)) return { path: p };
  if (p === '/en' || p === '/en/') return { redirect: '/' };
  if (p.startsWith('/en/')) return { redirect: p.slice(3) };
  if (p === '/ru') return { path: '/' };
  if (p === '/ru/') return { redirect: '/ru' };
  if (p.startsWith('/ru/')) return { path: p.slice(3) };
  if (p === '/') return { path: '/en' };
  const c = p.replace(/\/+$/, '').replace(/\.html$/, '') || '/';
  if (ruOnly(c)) return { redirect: '/ru' + c };
  return { path: '/en' + p };
}

const split = (u) => { const m = /^([^?#]*)(.*)$/s.exec(u); return [m[1] || '/', m[2]]; };
const mapPath = (u) => { const [p, t] = split(u); return toPublic(plain(p) ? p : resolve(p) || p) + t; };

// Узлы компании и основателя одни на обе версии, их адрес это корень сайта
const SHARED_ID = /^https:\/\/makebiztechnologies\.com\/#(organization|founder|logo|localbusiness)$/;
const mapAbs = (s) => {
  if (SHARED_ID.test(s) || !s.startsWith(ORIGIN + '/')) return s;
  return ORIGIN + mapPath(s.slice(ORIGIN.length));
};
function mapLd(v, shared) {
  if (typeof v === 'string') return v.startsWith(ORIGIN + '/') ? mapAbs(v) : mapText(v);
  if (Array.isArray(v)) return v.map((x) => mapLd(x, false));
  if (v && typeof v === 'object') {
    const own = typeof v['@id'] === 'string' && SHARED_ID.test(v['@id']);
    const org = own || (/Organization/.test(String(v['@type'])) && v.url === ORIGIN + '/');
    const out = {};
    for (const k of Object.keys(v)) out[k] = org && k === 'url' && v[k] === ORIGIN + '/' ? v[k] : mapLd(v[k], own);
    return out;
  }
  return v;
}
const ABS_RE = /https:\/\/makebiztechnologies\.com(\/[^\s"'<>()\]\\]*)/g;
export function mapText(s) {
  return s.replace(ABS_RE, (m, p) => {
    if (SHARED_ID.test(m)) return m;
    const tail = /[.,;:!]+$/.exec(p);              // точка в конце предложения не часть адреса
    const core = tail ? p.slice(0, -tail[0].length) : p;
    return ORIGIN + mapPath(core) + (tail ? tail[0] : '');
  });
}

// Скрипты страниц (плашка cookie, вопросы) узнают язык по адресу: русский теперь только под /ru
export function mapLangJs(h) {
  return h.replaceAll('/^\\/en(\\/|$)/.test(location.pathname)', '!/^\\/ru(\\/|$)/.test(location.pathname)').replaceAll("PRE=EN?'/en'", "PRE=EN?''");
}

// Строка «Читать по-русски» над шапкой английских страниц: только тем, у кого браузер на русском.
// Рисует скрипт, чтобы в тексте страницы для поисковиков не было кириллицы. Закрыл или перешёл: больше не показываем
const RU_HINT = `<script>(function(){try{if(localStorage.getItem('mb_ru_hint'))return}catch(e){}
var l=navigator.languages||[navigator.language||''];if(!l.some(function(x){return /^ru\\b/i.test(x)}))return;
var a=document.querySelector('link[hreflang="ru"]');if(!a)return;var s=document.currentScript,d=document.createElement('div');d.id='mb-ru-hint';d.lang='ru';
d.style.cssText='display:flex;align-items:center;justify-content:center;gap:14px;padding:9px 48px 9px 16px;position:relative;background:#0E3B24;color:#EAF1FF;font-size:15px;line-height:1.35';
var t=document.createElement('a');t.href=new URL(a.href).pathname;t.textContent='\u0427\u0438\u0442\u0430\u0442\u044c \u043f\u043e-\u0440\u0443\u0441\u0441\u043a\u0438';t.style.cssText='color:#fff;font-weight:600;text-decoration:underline;text-underline-offset:3px;padding:4px 0';
var b=document.createElement('button');b.type='button';b.setAttribute('aria-label','\u0417\u0430\u043a\u0440\u044b\u0442\u044c');b.textContent='\u00d7';b.style.cssText='position:absolute;right:6px;top:50%;transform:translateY(-50%);width:36px;height:36px;border:0;background:none;color:#fff;font-size:22px;cursor:pointer';
function off(){try{localStorage.setItem('mb_ru_hint','1')}catch(e){}}t.onclick=off;b.onclick=function(){off();d.remove()};d.appendChild(t);d.appendChild(b);s.parentNode.insertBefore(d,s)})()</script>`;

export function mapHtml(h) {
  const keep = [];
  h = h.replace(/(<script\b[^>]*application\/ld\+json[^>]*>)([\s\S]*?)(<\/script>)/g, (m, a, body, z) => {
    let out;
    try { out = JSON.stringify(mapLd(JSON.parse(body), false)).replace(/</g, '\\u003c'); } catch (e) { out = mapText(body); }
    keep.push(a + out + z);
    return '\u0000LD' + (keep.length - 1) + '\u0000';
  });
  h = mapLangJs(mapText(h));
  h = h.replace(/\b(href|action)="(\/(?!\/)[^"]*)"/g, (m, a, u) => a + '="' + mapPath(u) + '"');
  // «остальным языкам» показываем английскую
  const en = /<link\b[^>]*hreflang="en"[^>]*href="([^"]+)"/.exec(h);
  if (en) h = h.replace(/(<link\b[^>]*hreflang="x-default"[^>]*href=")[^"]+(")/g, (m, a, z) => a + en[1] + z);
  if (/<html[^>]*lang="en"/.test(h)) h = h.replace(/<header class="hdr"/, () => RU_HINT + '<header class="hdr"');
  return h.replace(/\u0000LD(\d+)\u0000/g, (m, i) => keep[+i]);
}

export function mapSitemap(s) {
  return s.replace(/<url>[\s\S]*?<\/url>/g, (u) => {
    u = mapText(u);
    const en = /hreflang="en" href="([^"]+)"/.exec(u);
    return en ? u.replace(/(hreflang="x-default" href=")[^"]+/g, '$1' + en[1]) : u;
  });
}

export function mapLlms(s) {
  return mapText(s).replace('Russian (main version) and English', 'English (main version) and Russian');
}

// Страница 404 выбирает язык скриптом по адресу: теперь русская только под /ru, остальное английское
export function mapNotFound(h, isRu) {
  h = mapLangJs(h).replaceAll("/^\\/en(\\/|$)/.test(p) ? '/en'", "!/^\\/ru(\\/|$)/.test(p) ? '/en'")
    .replace("pre + a.getAttribute('data-nav')", "(pre === '/en' ? '' : pre) + a.getAttribute('data-nav')")
    .replace("pre === '/en' ? '/en' : '/ru'", "pre === '/en' ? '/' : '/ru'");
  return isRu ? h : h.replace('<html lang="ru">', '<html lang="en">').replace('href="/keysy"', 'href="/cases"').replace('data-nav="/keysy"', 'data-nav="/cases"');
}
