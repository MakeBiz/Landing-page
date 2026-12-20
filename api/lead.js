// Vercel Serverless Function: принимает заявку с формы сайта и шлёт её в Telegram.
//
// БЕЗОПАСНОСТЬ: токен бота и chat_id НЕ хранятся в коде (репозиторий публичный).
// Их нужно задать в Vercel -> Settings -> Environment Variables:
//   TELEGRAM_BOT_TOKEN  -токен из @BotFather
//   TELEGRAM_CHAT_ID    -куда слать заявки (id группы продаж)
// После добавления переменных приложение нужно перезапустить.

// защита от потока заявок скриптом: с одного IP не больше 3 в минуту и 10 в час
const leadHits = new Map();
function leadIp(req) {
  const xf = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim();
  return xf || String(req.headers['x-real-ip'] || '').trim() || (req.socket && req.socket.remoteAddress) || 'unknown';
}
function leadAllowed(ip) {
  const now = Date.now();
  const arr = (leadHits.get(ip) || []).filter((t) => now - t < 3600e3);
  if (arr.filter((t) => now - t < 60e3).length >= 3 || arr.length >= 10) { leadHits.set(ip, arr); return false; }
  arr.push(now);
  leadHits.set(ip, arr);
  if (leadHits.size > 5000) for (const [k, v] of leadHits) if (!v.length || now - v[v.length - 1] > 3600e3) leadHits.delete(k);
  return true;
}

export default async function handler(req, res) {
  // CORS
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type');
  res.setHeader('Access-Control-Allow-Methods', 'POST, OPTIONS');
  if (req.method === 'OPTIONS') return res.status(204).end();
  if (req.method !== 'POST') return res.status(405).json({ ok: false, error: 'Method Not Allowed' });

  try {
    const data = typeof req.body === 'string' ? JSON.parse(req.body || '{}') : (req.body || {});

    // анти-спам honeypot: скрытое поле, которое заполняют только боты
    if (data._gotcha) return res.status(200).json({ ok: true });

    // [20.12.2026, Антон] заявки дубайского сайта идут в приёмник кабинета makebizdash.com
    // (лид в CRM кабинета, уведомление через @MakeBiz_Group_bot). Адрес и ключ в переменных
    // приложения Timeweb: MB_LEAD_URL и MB_LEAD_KEY. Если приёмник не принял, ниже запасной путь.
    const pageUrl = String(req.headers.referer || req.headers.referrer || data._url || '');
    if (!/^https?:\/\//i.test(pageUrl)) return res.status(200).json({ ok: true }); // не со страницы сайта: скрипт
    if (!leadAllowed(leadIp(req))) {
      return res.status(429).json({ ok: false, error: 'Слишком много заявок подряд. Попробуйте через несколько минут или напишите нам в WhatsApp' });
    }
    const MB_URL = process.env.MB_LEAD_URL;
    const MB_KEY = process.env.MB_LEAD_KEY;
    if (MB_URL && MB_KEY) {
      try {
        const ctl = new AbortController(); const timer = setTimeout(() => ctl.abort(), 15000);
        const body = { ...data, page: pageUrl };
        delete body._gotcha; delete body._url; delete body._site; delete body._ref;
        const mr = await fetch(MB_URL, {
          method: 'POST', signal: ctl.signal,
          headers: { 'content-type': 'application/json', 'x-lead-key': MB_KEY },
          body: JSON.stringify(body),
        });
        clearTimeout(timer);
        const mj = await mr.json().catch(() => ({}));
        if (mr.ok && mj && mj.ok) return res.status(200).json({ ok: true, via: 'makebizdash', id: mj.id });
        console.error('[lead] приёмник кабинета не принял: ' + mr.status + ' ' + JSON.stringify(mj).slice(0, 200));
      } catch (e) { console.error('[lead] приёмник кабинета недоступен: ' + (e && e.message ? e.message : e)); }
    }

    const TOKEN = process.env.TELEGRAM_BOT_TOKEN;
    const CHAT_ID = process.env.TELEGRAM_CHAT_ID;

    // Запасной путь. Пока переменные Telegram в этом приложении не заданы, заявка не теряется: пересылаем её
    // на сервер makebiz.life, он создаёт сделку в Битрикс24 и шлёт уведомление в Telegram.
    if (!TOKEN || !CHAT_ID) {
      try {
        const ctl = new AbortController(); const timer = setTimeout(() => ctl.abort(), 20000);
        const fr = await fetch('https://makebiz.life/api/lead', {
          method: 'POST', headers: { 'Content-Type': 'application/json' }, signal: ctl.signal,
          body: JSON.stringify({ ...data, _site: 'uae', _ref: String(req.headers.referer || req.headers.referrer || '') }),
        });
        clearTimeout(timer);
        const fj = await fr.json().catch(() => ({}));
        if (fj && fj.ok) return res.status(200).json({ ok: true, via: 'makebiz.life' });
      } catch (e) { /* падаем в исходный ответ ниже */ }
      return res.status(500).json({
        ok: false,
        error: 'Не заданы переменные окружения TELEGRAM_BOT_TOKEN и/или TELEGRAM_CHAT_ID в настройках приложения Timeweb.',
      });
    }

    // ==== определяем, с какого сайта и страницы пришла заявка ====
    // Главный источник истины: заголовок Referer (полный адрес страницы, откуда отправлена форма).
    // Запасной вариант: поле page из тела запроса (без языка сайта).
    const ref = req.headers['referer'] || req.headers['referrer'] || '';
    let refPath = '';
    try { refPath = new URL(ref).pathname || ''; } catch (e) { refPath = ''; }

    // язык / версия сайта
    let siteLabel;
    if (/^\/en(\/|$)/.test(refPath)) siteLabel = 'Зарубежный (EN)';
    else if (/^\/ru(\/|$)/.test(refPath)) siteLabel = 'Российский (копия /ru)';
    else if (refPath) siteLabel = 'Российский (основной)';
    else siteLabel = 'не определён';

    // ключ страницы: из адреса (убираем язык, слэши и .html), иначе из тела запроса
    let slug = refPath
      .replace(/^\/(en|ru)(?=\/|$)/, '')
      .replace(/^\/+/, '')
      .replace(/\/+$/, '')
      .replace(/\.html$/, '');
    if (!slug) slug = (data.page || 'index');

    const pageNames = {
      'index': 'Главная', 'ai-agents': 'AI-агенты', 'bitrix': 'Bitrix24',
      'vector': 'Vector (AI-продажи)', 'intdoc': 'IntDoc (AI-закупки)',
      'vps': 'Серверы и VPS', 'servers': 'Серверы', 'contacts': 'Контакты',
      'partners': 'Партнёрам', 'news': 'Новости', 'openclaw': 'OpenClaw',
      'company': 'О компании', 'keysy': 'Кейсы Keysy', 'keysy/case': 'Кейс Keysy',
      'calculator-agents': 'Калькулятор AI-агентов', 'calculator-agents-app': 'Калькулятор AI-агентов',
      'calculator': 'Калькулятор', 'privacy': 'Политика конфиденциальности', 'terms': 'Пользовательское соглашение',
    };
    const pageName = pageNames[slug] || slug || 'неизвестна';

    // тип формы (из тела запроса)
    const formNames = {
      client: 'Обсудить проект', servers: 'Заявка на сервер', openclaw: 'OpenClaw',
      partner: 'Стать партнёром', contactpage: 'Контакты', contact: 'Контактная форма',
      bitrix: 'Страница Bitrix', vector: 'Страница Vector', intdoc: 'Страница IntDoc',
    };
    const formLabel = data.form ? (formNames[data.form] || data.form) : '';

    // откуда человек перешёл на форму (например, из кейса Keysy): ?from=... в ссылке
    const origin = data.from || data.origin || '';

    // человекочитаемые подписи полей
    const titles = {
      name: 'Имя', company: 'Компания', role: 'Должность',
      phone: 'Телефон', telegram: 'Telegram', method: 'Способ связи', product: 'Продукт',
      automate: 'Что автоматизировать', comment: 'Комментарий', format: 'Формат',
      busy: 'Чем занимается', relevant: 'Был ли актуален',
    };

    // безопасный вывод и кликабельные ссылки
    const esc = (x) => String(x).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
    // ник в Telegram -> кликабельная ссылка t.me (нажал и открылся Telegram)
    const tgLink = (v) => { const u = String(v).trim().replace(/^@+/, '').replace(/[^A-Za-z0-9_]/g, ''); return u ? `<a href="https://t.me/${u}">@${u}</a>` : esc(v); };
    // телефон -> кликабельная ссылка wa.me (нажал и открылся WhatsApp с этим номером)
    const waLink = (v) => { const t = esc(String(v).slice(0, 1000)); const d = String(v).replace(/[^0-9]/g, ''); return d ? `<a href="https://wa.me/${d}">${t}</a>` : t; };

    const lines = ['🟦 <b>Новая заявка с сайта MakeBiz</b>', ''];
    lines.push(`<b>Сайт:</b> ${siteLabel}`);
    lines.push(`<b>Страница:</b> ${esc(pageName)}` + (pageNames[slug] ? ` (${esc(slug)})` : ''));
    if (formLabel) lines.push(`<b>Форма:</b> ${esc(formLabel)}`);
    if (origin) lines.push(`<b>Перешёл с:</b> ${esc(origin)}`);
    lines.push('');

    // ==== источник заявки: реклама, utm-метки, переход извне ====
    // Данные собирает /mb-attr.js на стороне сайта и кладёт в поле attr.
    // first -первое касание (откуда человек узнал о нас),
    // last  -последнее касание перед заявкой (по какой рекламе пришёл).
    const attrLines = (() => {
      const a = data.attr;
      if (!a || typeof a !== 'object') return [];
      const cut = (v, n) => esc(String(v == null ? '' : v).slice(0, n || 200));
      const named = {
        utm_source: 'Источник', utm_medium: 'Канал', utm_campaign: 'Кампания',
        utm_content: 'Объявление', utm_term: 'Ключевое слово',
        gclid: 'Google Ads (gclid)', gbraid: 'Google Ads (gbraid)', wbraid: 'Google Ads (wbraid)',
        yclid: 'Яндекс Директ (yclid)', ymclid: 'Яндекс Маркет (ymclid)',
        fbclid: 'Facebook (fbclid)', ttclid: 'TikTok (ttclid)', msclkid: 'Microsoft Ads (msclkid)',
      };
      const one = (t, label) => {
        if (!t || typeof t !== 'object') return [];
        const out = [];
        for (const [k, ru] of Object.entries(named)) {
          if (t[k]) out.push(`   ${ru}: ${cut(t[k])}`);
        }
        if (t.ref) out.push(`   Переход с: ${cut(t.ref, 300)}`);
        if (t.path) out.push(`   Страница входа: ${cut(t.path, 300)}`);
        if (t.ts) {
          const d = new Date(t.ts);
          if (!isNaN(d)) out.push(`   Когда: ${d.toISOString().slice(0, 16).replace('T', ' ')} UTC`);
        }
        return out.length ? [`<b>${label}:</b>`, ...out] : [];
      };
      const first = one(a.first, 'Первое касание');
      const last = one(a.last, 'Последнее касание');
      if (!first.length && !last.length) return [];
      return ['', ...first, ...last];
    })();

    // остальные поля заявки
    const skip = { _gotcha: 1, form: 1, page: 1, from: 1, origin: 1, attr: 1 };
    for (const [k, v] of Object.entries(data)) {
      if (skip[k] || !v) continue;
      let val;
      if (k === 'telegram') val = tgLink(v);
      else if (k === 'phone') val = waLink(v);
      else val = esc(String(v).slice(0, 1000));
      lines.push(`<b>${titles[k] || k}:</b> ${val}`);
    }
    lines.push(...attrLines);
    const text = lines.join('\n');

    const tgResp = await fetch(`https://api.telegram.org/bot${TOKEN}/sendMessage`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ chat_id: CHAT_ID, text, parse_mode: 'HTML', disable_web_page_preview: true }),
    });
    if (!tgResp.ok) {
      const t = await tgResp.text();
      return res.status(502).json({ ok: false, error: t });
    }
    return res.status(200).json({ ok: true });
  } catch (e) {
    return res.status(500).json({ ok: false, error: String(e) });
  }
}
