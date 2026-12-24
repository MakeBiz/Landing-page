# -*- coding: utf-8 -*-
# Page /en/claude-implementation. GEO item f1612a, brief of 16.12.2026. Loaded from build_en_ae.py with exec(). Rules: see claude_ae.py
CL_DATE, CL_ISO = 'December 24, 2026', '2026-12-24'
CL_PATH = '/claude-implementation'
CL_PRICE, CL_PRICE_N, CL_TERM = 'from AED 8,000', 8000, '2 weeks'
CL_POLICY = '<a href="https://www.anthropic.com/supported-countries" rel="nofollow noopener" target="_blank">Anthropic\'s rules</a>'
CL_LLM = '<a href="' + U('/local-llm') + '">local model</a>'
_u = (UPDATED, UPDATED_ISO); UPDATED, UPDATED_ISO = CL_DATE, CL_ISO

V_CLAUDE = VIS('license', 'Claude · team setup', 'Connectors <b>✓</b>',
    '<div class="tiers"><div class="tier"><span><b>Bitrix24</b><small>deals, tasks, calls</small></span><span class="us">✓</span></div>'
    '<div class="tier"><span><b>Zoho Books</b><small>invoices and payments</small></span><span class="us">✓</span></div>'
    '<div class="tier"><span><b>Google Workspace</b><small>documents, mail, calendar</small></span><span class="us">✓</span></div>'
    '<div class="tier"><span><b>Client proposal</b><small>a skill on your template</small></span><span class="us">awaiting approval</span></div></div>')

cl_faq = [
    ('Who implements Claude for companies in Dubai?', 'MakeBiz Technologies FZE LLC, an IT integrator registered in the UAE. We set up Claude for teams, connect it to CRM and build AI agents for companies in Dubai and across the Emirates.'),
    ('Is Claude available in the UAE?', 'Yes, the United Arab Emirates is on Anthropic\'s list of supported countries. There is an ownership limit: under ' + CL_POLICY + ', Claude is not available to companies that are majority-owned by persons or entities in unsupported countries, Russia among them, or controlled from there. We check this before the start, and if Claude is not an option, we offer a ' + CL_LLM + ' on your server.'),
    ('How much does it cost to implement Claude?', 'One agent on a key process starts at AED 5,000. Team setup starts at AED 8,000. The Claude subscription is paid separately to Anthropic.'),
    ('How long does it take?', 'Team setup takes ' + CL_TERM + ': access, two connectors, three skills and training. The timeline for agents and non-standard integrations is stated in the estimate before we start.'),
    ('Can Claude work with Bitrix24?', 'Yes. We connect Claude to Bitrix24 so it reads deals, tasks and calls and prepares actions. Sensitive actions wait for a person\'s approval. A cloud portal needs a Vibe+ plan, since REST API was switched off in Essentials on November 30, see our <a href="' + U('/news/bitrix24-essentials-30-noyabrya-rest-api') + '">REST API news</a>.'),
    ('How is a Claude agent different from a chatbot?', 'A chatbot answers questions. An agent does the work inside your systems: it has its own access, a named owner, a log of actions and approval points.'),
    ('Where is our data?', 'With Claude, requests are processed in Anthropic\'s cloud and your accounts belong to you. For closed contours we deploy a ' + CL_LLM + ' on your server in the UAE.'),
    ('What languages do you work in?', 'English and Russian. Agents can reply to your clients in Arabic where needed.'),
]
cl_body = hero('Claude · implementation in the UAE', 'Claude implementation <span>for companies in the UAE</span>', '',
    'MakeBiz Technologies FZE LLC is an IT integrator in the UAE that implements Claude, the AI model by Anthropic, for companies in Dubai and across the Emirates. We set up Claude for your team, connect it to your CRM and documents, turn your routines into skills and build AI agents on top. One agent on a key process starts at AED 5,000. We work in English and Russian.',
    ('#form', 'Book a free demo'), ('#price', 'Prices'), V_CLAUDE,
    [(CL_PRICE, 'Claude for the team'), (CL_TERM, 'setup time'), ('from AED 5,000', 'one AI agent'), ('EN · RU', 'working languages')], 'Claude setup for a team').replace('<p class="lead"></p>', '')
cl_body += section('What we set up', '', cards([
    ('Claude for the team', 'Choice of plan, accounts, access rights, shared projects and clear rules for staff'),
    ('Connectors', 'Claude linked to Bitrix24, Zoho Books, Google Workspace, mail and calendars, so it works with your real data'),
    ('Skills', 'Your recurring work (proposals, audits, reports, process maps) packaged as reusable instructions that Claude applies the same way every time'),
    ('AI agents', f'<a href="{U("/ai-agents")}">Agents</a> for sales, call review, document processing and hiring. Each agent has a named owner, an action log and approval before it sends, pays or deletes anything'),
    ('Training', 'Sessions for managers and staff on their own tasks'),
    ('We run our own company on Claude', 'Our proposals, CRM audits and process maps are prepared with more than ten skills we wrote for ourselves. We implement for clients what we use every day'),
], 3))
cl_body += section('How it works', '', steps([
    ('Diagnostic', 'A free demo on your process. We find where Claude pays off fastest'),
    ('Setup', 'Accounts, access, connectors and the first skills or agent'),
    ('Launch', 'The team starts working, we watch quality and fix what gets in the way'),
    ('Growth', 'More processes, more agents, staff training'),
]), tone='tint')
cl_body += section('Prices', 'A demo on your process is free, the estimate is fixed before we start', prices([
    ('Claude for the team', CL_PRICE, 'one-off, ' + CL_TERM, ['Accounts, access rights and rules', 'Two connectors to your systems', 'Three skills for your processes', 'Team training'], False),
    ('Start', 'AED 5,000', 'one-off', ['One agent on a key process', 'CRM and messenger connection', 'Result measurement'], False),
    ('Business', 'AED 10,000', 'one-off', ['A team of agents for several departments', 'Shared data and dashboard', 'Launched one by one'], False),
], 'Maintenance: 10% of the implementation cost per month. The Claude subscription is paid by your company directly to Anthropic, accounts belong to you. All prices are on the <a href="' + U('/ceny') + '">AED pricing page</a>'), id_='price')
cl_body += section('Data and security', '', cards([
    ('Accounts are yours', 'Accounts and settings belong to your company. We work under a separate account and close our access at the end of the project'),
    ('Where requests are processed', 'Claude processes requests in Anthropic\'s cloud. Where data must not leave your perimeter, we deploy a ' + CL_LLM + ' on your own server in the UAE'),
    ('A UAE contract', 'The contract is with MakeBiz Technologies FZE LLC, invoices are in dirhams'),
], 3), tone='tint')
CL_TEAM = [
    ('Anton Chernobaev', f'Founder of MakeBiz, Dubai. Reviews client processes in person at the start of projects. <a href="{U("/o-kompanii")}">About the company</a>'),
    ('Track record', f'8 years in IT and CRM, more than 150 implementation projects. Our clients include CDEK, HAVAL and Unilin. <a href="{U("/keysy")}">Company cases</a>'),
    ('Bitrix24', f'Official Bitrix24 partner in the UAE. <a href="{U("/bitrix")}">Bitrix24 implementation</a>'),
]
cl_body += section('Team and track record', '', cards(CL_TEAM, 3))
cl_body += faq(cl_faq)
cl_body += form_block('claude-implementation', 'Book a free demo', f'We will show Claude on your process. Message us on WhatsApp, Telegram or at {EMAIL}, we reply within a business day')
cl_body += crosslink('bitrix')
cl_body += '<section class="sec" style="padding-top:24px;padding-bottom:32px"><div class="wrap"><p class="note">Claude is a product of Anthropic. MakeBiz Technologies FZE LLC is an independent integrator</p></div></section>'
cl_svc = service_ld('Claude implementation', 'Claude team setup, connectors to Bitrix24 and Zoho Books, skills and AI agents for companies in the UAE', CL_PATH)
cl_svc['offers'] = [{"@type": "Offer", "name": n, "price": str(p), "priceCurrency": "AED", "url": SITE + en_path(CL_PATH)} for n, p in (('Claude for the team', CL_PRICE_N), ('Start, one agent', 5000), ('Business, a team of agents', 10000))]
page(CL_PATH, 'claude-implementation', 'Claude implementation for companies in the UAE | MakeBiz Technologies',
    'MakeBiz Technologies sets up Claude for teams in Dubai and across the Emirates: accounts and access, connectors to Bitrix24 and Zoho Books, skills for your processes, AI agents. Prices in AED.',
    'ai', cl_body, [cl_svc], [('/', 'Home'), ('/ai-agents', 'AI agents'), (CL_PATH, 'Claude implementation')], cl_faq)
UPDATED, UPDATED_ISO = _u
