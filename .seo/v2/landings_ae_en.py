# -*- coding: utf-8 -*-
# makebiztechnologies.com landing pages, wave 1, EN (23.10.2026). Included from build_en_ae.py via exec() before the chrome block
# Prices only from /en/pricing. HubSpot: hubspot.com/pricing/sales on 23.10.2026
LA_DATE = 'October 23, 2026'

def la_tbl(head, rows, note=''):
    th = ''.join('<th>' + esc(h) + '</th>' for h in head)
    tr = ''
    for r in rows:
        tr += '<tr><td><b>' + r[0] + '</b></td><td class="pt-p">' + r[1] + '</td>' + ''.join('<td>' + c + '</td>' for c in r[2:]) + '</tr>'
    n = ('<p class="note">' + note + '</p>') if note else ''
    return '<div class="ptw gl"><table class="ptab"><thead><tr>' + th + '</tr></thead><tbody>' + tr + '</tbody></table></div>' + n

def la_mid(h3, text, btn):
    return ('<section class="sec dark"><div class="wrap"><div class="cross"><div><h3>' + esc(h3) + '</h3><p>' + esc(text)
            + '</p></div><a class="btn" href="#form">' + esc(btn) + '</a></div></div></section>')

def LA(path, text): return '<a href="' + U(path) + '">' + text + '</a>'

LA_PRICES = [
    ('Standard CRM setup', 'from AED 10,000', 'up to 20 users, launch from 14 days'),
    ('Work beyond the standard', 'AED 200 per hour', 'estimate in AED fixed before start'),
    ('WhatsApp or another messenger', 'AED 500', 'provider subscription separate'),
    ('Accounting integration', 'from AED 10,000', 'Zoho Books, QuickBooks, Odoo'),
    ('BI analytics', 'from AED 1,000', 'after the list of metrics'),
    ('Support after launch', 'from AED 1,250', 'a month, 5-hour package'),
    ('Bitrix24 license', 'from AED 180', 'a month, cloud Basic billed annually, bitrix24.ae price'),
]
def la_prices(keys=None, extra=None):
    rows = [r for r in LA_PRICES if keys is None or r[0] in keys]
    if extra: rows = extra + rows
    return la_tbl(['Work', 'Price', 'Terms'], rows, 'Prices as of ' + LA_DATE + ', excluding VAT. All prices on the ' + LA('/ceny', 'pricing page'))

def la_page(d):
    b = hero(d['eyebrow'], d['h1'], d['lead'], d['answer'], ('#form', d['cta']), ('#price', 'Pricing'), d['vis'], d['chips'], d['alt'])
    b += d['sections'][0]
    b += section(d['table_title'], d.get('table_sub', ''), d['table'], id_='price', tone='tint')
    b += la_mid(*d['mid'])
    for s in d['sections'][1:]: b += s
    if d.get('cases'): b += section('Cases', 'Real MakeBiz projects', case_cards(d['cases']), tone='tint')
    b += contract_block() + faq(d['faq']) + form_block(d['slug'], d['form'][0], d['form'][1]) + crosslink('ai')
    page(d['path'], d['slug'], d['title'], d['desc'], 'bitrix', b,
         [service_ld(d['svc'][0], d['svc'][1], en_path(d['path']), d['svc'][2])],
         [('/', 'Home'), ('/bitrix', 'Bitrix24'), (d['path'], d['crumb'])], d['faq'])

# ---------------------------------------------------------------- 1. Bitrix24 vs HubSpot
la_page(dict(path='/bitrix-vs-hubspot', slug='bitrix-vs-hubspot', crumb='Bitrix24 vs HubSpot',
    title='Bitrix24 vs HubSpot for a UAE company | MakeBiz',
    desc='Bitrix24 vs HubSpot in the UAE: pricing model, scope, WhatsApp, VAT. Bitrix24 Standard for 50 users is AED 364 a month vs paying for every seat.',
    eyebrow='CRM comparison · UAE', h1='Bitrix24 vs <span>HubSpot</span>',
    lead='Both are good systems. The difference is the pricing model, what is included and how many extra tools you end up buying around the CRM',
    answer='The main difference for a UAE company: Bitrix24 is priced per company (Standard for up to 50 users is AED 364 a month billed annually, bitrix24.ae price), while HubSpot Sales Hub is priced per seat (Professional from $90 per seat a month plus a required $1,500 onboarding, hubspot.com prices as of ' + LA_DATE + '). The bigger the team, the bigger the gap. MakeBiz Technologies implements Bitrix24, setup from AED 10,000.',
    cta='Compare on your numbers', vis=V_BOARD,
    chips=[('AED 364', 'Standard, 50 users, a month'), ('$90+', 'HubSpot Pro per seat'), ('$1,500', 'HubSpot Pro onboarding'), ('Partner', 'Bitrix24')],
    alt='Bitrix24 and HubSpot comparison',
    sections=[
        section('When to choose which', 'Honestly, each system has its strength', cards([
            ('Bitrix24 fits', 'A team of 10 or more, you need tasks, documents, telephony and chats in one system, a predictable company-wide price and an on-premise option'),
            ('HubSpot fits', 'Marketing and content come first, the sales team is small, you rely on English-language marketing integrations and per-seat pricing is not a concern'),
        ], 2)),
        section('Example for 25 sales reps', 'Illustrative figures from vendor price lists as of ' + LA_DATE + '. Rate 3.6725',
            '<div class="card"><p>Bitrix24 Standard covers up to 50 users: AED 364 a month billed annually, about AED 4,370 a year for the whole company. HubSpot Sales Hub Professional: from $90 per seat a month, for 25 seats that is from $2,250 a month, about AED 8,260, plus a one-time $1,500 onboarding. Our Bitrix24 setup starts at AED 10,000. We will run the exact comparison for your team on a call</p></div>'),
        section('How we move you off HubSpot', '', steps([
            ('Export', 'Companies, contacts, deals and history from HubSpot'),
            ('Field mapping', 'We map fields and stages and leave clutter behind'),
            ('Migration and check', 'We migrate and reconcile counts and amounts'),
            ('Training', 'We switch the team over and stay on support for the first weeks'),
        ]), tone='tint'),
        section('More on switching', '', '<div class="card"><p>The migration steps are on the ' + LA('/bitrix-migration', 'switching to Bitrix24') + ' page. For another popular CRM, see ' + LA('/bitrix-vs-zoho', 'Bitrix24 vs Zoho') + '. License prices in AED with the check date are on the ' + LA('/bitrix-licenses', 'Bitrix24 pricing') + ' page</p></div>'),
    ],
    table_title='Side by side', table_sub='Vendor data as of ' + LA_DATE + '. Features depend on the plan',
    table=la_tbl(['Point', 'Bitrix24', 'HubSpot Sales Hub'], [
        ('Pricing model', 'per company, plan by number of users', 'per seat'),
        ('Example price', 'Standard up to 50 users: AED 364 a month billed annually', 'Professional: from $90 per seat a month'),
        ('Required onboarding', 'none', '$1,500 (Professional), $3,500 (Enterprise)'),
        ('Tasks, documents, chats', 'in one system', 'focus on CRM and marketing'),
        ('On-premise version', 'yes, from AED 13,184 a year', 'no, cloud only'),
        ('WhatsApp', 'via connectors, our setup AED 500', 'via integrations'),
    ], 'Bitrix24: bitrix24.ae, HubSpot: hubspot.com/pricing/sales, checked ' + LA_DATE + '. USD/AED 3.6725'),
    mid=('We will calculate the total cost for your team', 'Tell us the number of users and the features you need, we compare both systems over three years in AED', 'Get the comparison'),
    cases=['cdek-b2b', 'unilin-crm', 'performia-crm'],
    faq=[
        ('Which is cheaper for a UAE company, Bitrix24 or HubSpot?', 'For a team of 10 or more it is usually Bitrix24: it is priced per company, while HubSpot charges per seat plus a required onboarding on Professional and Enterprise. For a small marketing team the gap is smaller.'),
        ('Can you move data from HubSpot to Bitrix24?', 'Yes: companies, contacts, deals and history. We estimate scope after the export, the work is AED 200 per hour.'),
        ('Does Bitrix24 support 5% VAT invoices?', 'Yes, products with tax and the invoice template are part of the standard setup. For accounting we connect your accounting system.'),
        ('Who helps with the license?', 'We are an official Bitrix24 partner in the UAE: we pick the plan and handle the purchase.'),
    ],
    form=('Let us compare Bitrix24 and HubSpot for you', 'Tell us your team size and what matters. We reply within a business day'),
    svc=('Bitrix24 implementation instead of HubSpot', 'Comparison and migration to Bitrix24 for UAE companies', 10000)))

# ---------------------------------------------------------------- 2. Audit
la_page(dict(path='/bitrix-audit', slug='bitrix-audit', crumb='Bitrix24 audit',
    title='Bitrix24 portal audit in Dubai and the UAE | MakeBiz',
    desc='Bitrix24 audit: permissions, pipelines, automation, WhatsApp, reports. First review free, work AED 200 per hour, fixes in a support package from AED 1,250.',
    eyebrow='Bitrix24 · portal audit', h1='Bitrix24 <span>portal audit</span>',
    lead='We find out why the CRM does not work as intended: where leads get lost, who sees what they should not and which reports are wrong',
    answer='MakeBiz Technologies, an official Bitrix24 partner in the UAE, audits live portals: permissions, pipelines and fields, automation rules, WhatsApp and telephony, reports. The first 30-60 minute review is free, an in-depth audit is AED 200 per hour, and fixes can run inside a support package from AED 1,250 a month. Prices as of ' + LA_DATE + '.',
    cta='Book a review', vis=V_TICKETS,
    chips=[('Free', 'first review'), ('AED 200/h', 'in-depth audit'), ('from AED 1,250', 'fixes in a package'), ('Partner', 'Bitrix24')],
    alt='Bitrix24 portal audit',
    sections=[
        section('What we check', '', cards([
            ('Permissions', 'Who sees the client base, who can export or delete. More in our news on ' + LA('/news/prava-dostupa-v-crm-kto-chto-vidit', 'CRM access rights')),
            ('Pipelines and fields', 'Do the stages match the real customer path, are there dead fields'),
            ('Lead sources', 'WhatsApp, website, calls: do they all land in the CRM with a source'),
            ('Automation', 'What fires, what broke long ago or runs twice'),
            ('Invoices and VAT', 'Templates, products, tax, the link to accounting'),
            ('Reports', 'Do reports count what management thinks they count'),
        ], 3)),
        section('How the audit works', '', steps([
            ('Free review', '30-60 minutes on a video call, we spot the main issues'),
            ('Access and checks', 'A separate user account, we review settings and data'),
            ('Report', 'Issues by priority, what to fix and how many hours'),
            ('Fixes', 'On your own or with us, by the hour or in a support package'),
        ])),
        section('Signs it is time for an audit', '', cards([
            ('Reps work outside the CRM', 'Deals live in spreadsheets and personal WhatsApp'),
            ('Management does not trust reports', 'CRM numbers do not match accounting'),
            ('Your admin has left', 'Nobody knows how or why the automation was set up'),
            ('Before the team grows', 'New hires will inherit today’s mistakes'),
        ], 2), tone='tint'),
    ],
    table_title='What the audit costs', table_sub='You pay for hours, not a template',
    table=la_tbl(['Format', 'Price', 'Terms'], [
        ('First portal review', 'free', '30-60 minutes on a video call'),
        ('In-depth audit', 'AED 200 per hour', 'scope named after the review'),
        ('Fixes in a support package', 'from AED 1,250', 'a month, 5 hours; 10 hours AED 2,300, 20 hours AED 4,200'),
        ('Hour beyond the package', 'AED 250', 'as used'),
    ], 'Prices as of ' + LA_DATE + ', excluding VAT. Packages in detail on the ' + LA('/bitrix-support', 'support page')),
    mid=('We will find where your portal loses leads', 'Free 30-60 minute review, no data access needed at the first step', 'Book a review'),
    cases=['cdek-b2b', 'unilin-crm', 'performia-crm'],
    faq=[
        ('How much does a Bitrix24 audit cost?', 'The first review is free. An in-depth audit is AED 200 per hour, scope named after the review. Fixes can run inside a support package from AED 1,250 a month.'),
        ('Do you need access to the portal?', 'Not for the first review, screen sharing is enough. For the in-depth audit we use a separate account and remove access afterwards.'),
        ('Can you audit a portal set up by another partner?', 'Yes, that is common. We do not rebuild from scratch, we fix what gets in the way.'),
        ('What do we get?', 'A prioritised list of issues, how to fix each one, and an estimate in hours and AED.'),
    ],
    form=('Book a portal review', 'Tell us what is not working. We reply within a business day'),
    svc=('Bitrix24 audit', 'Audit of a live Bitrix24 portal for UAE companies', None)))

# ---------------------------------------------------------------- 3. Training
la_page(dict(path='/bitrix-training', slug='bitrix-training', crumb='Training',
    title='Bitrix24 team training in Dubai, EN and RU | MakeBiz',
    desc='Corporate Bitrix24 training on your own portal, in English or Russian: sales reps, managers, admin. AED 200 per hour or inside a support package.',
    eyebrow='Bitrix24 · training', h1='Bitrix24 <span>team training</span>',
    lead='We train on your portal and your deals, in English or Russian, with separate sessions for reps, managers and the admin',
    answer='MakeBiz Technologies trains UAE teams to work in Bitrix24 online or in Dubai: deals, WhatsApp and tasks for reps, reports and control for managers, permissions and automation for the admin. Training is AED 200 per hour or part of a support package from AED 1,250 a month, and intro training is included in the standard setup from AED 10,000.',
    cta='Order training', vis=V_TICKETS,
    chips=[('AED 200/h', 'training'), ('EN and RU', 'languages'), ('3 roles', 'rep, manager, admin'), ('Partner', 'Bitrix24')],
    alt='Bitrix24 team training',
    sections=[
        section('Who we train and on what', '', cards([
            ('Sales reps', 'Deals, tasks, WhatsApp and calls from the CRM, VAT invoices from the record'),
            ('Managers', 'Pipeline, reports, targets, running a weekly meeting from the CRM'),
            ('Admin', 'Users and permissions, fields, stages, automation'),
            ('New hires', 'A short onboarding course with recorded sessions'),
        ], 2)),
        section('How training works', '', steps([
            ('Review', 'We look at the portal and where the team slips'),
            ('Programme', 'Sessions by role and language'),
            ('Sessions', 'Online or in Dubai, on your portal'),
            ('Follow-up', 'Two weeks later we check the work and close gaps'),
        ])),
        section('Why mixed teams learn separately', '', '<div class="card"><p>Many Dubai teams work in several languages. Training everyone together means half the room listens to a translation. We split groups by role and language and give a CRM working guide in English and Russian. Role-based access is covered in our news on ' + LA('/news/prava-dostupa-v-crm-kto-chto-vidit', 'who sees what in the CRM') + '</p></div>', tone='tint'),
    ],
    table_title='What training costs', table_sub='You pay for hours',
    table=la_tbl(['Format', 'Price', 'Terms'], [
        ('Intro training at launch', 'included', 'in the standard setup from AED 10,000'),
        ('Corporate training', 'AED 200 per hour', 'programme by role, EN or RU'),
        ('Training in a support package', 'from AED 1,250', 'a month, 5 hours for training and improvements'),
    ], 'Prices as of ' + LA_DATE + ', excluding VAT'),
    mid=('We will build a programme for your team', 'Team size, roles and languages, and we propose a programme and count the hours', 'Get a programme'),
    cases=['performia-crm', 'unilin-crm', 'cdek-b2b'],
    faq=[
        ('How much does Bitrix24 training cost in the UAE?', 'Corporate training is AED 200 per hour or part of a support package from AED 1,250 a month. Intro training is included in the standard setup.'),
        ('What language are sessions in?', 'English or Russian, groups are split by language.'),
        ('Can you train in our Dubai office?', 'Yes, we meet in Dubai or run sessions online.'),
        ('Will you train our admin?', 'Yes: permissions, fields, stages and automation. Complex changes stay with us in the support package.'),
    ],
    form=('We will train your team', 'Tell us the team size and languages. We reply within a business day'),
    svc=('Bitrix24 training', 'Corporate Bitrix24 training for UAE companies', None)))

# ---------------------------------------------------------------- 4. Car rental
la_page(dict(path='/bitrix-car-rental', slug='bitrix-car-rental', crumb='CRM for car rental',
    title='CRM for a car rental company in Dubai | MakeBiz',
    desc='CRM for car rental in Dubai on Bitrix24: leads from WhatsApp and the website, bookings, deposits, returns. Setup from AED 10,000, WhatsApp AED 500.',
    eyebrow='CRM · car rental', h1='CRM for <span>car rental</span>',
    lead='Leads from WhatsApp and the website, bookings by date, deposits, handover and return in one system instead of reps’ chats',
    answer='MakeBiz Technologies sets up CRM for car rental companies in Dubai on Bitrix24: leads from WhatsApp, the website and aggregators, bookings by date and car class, deposit and payment, handover and return with photos, repeat rentals. Standard setup from AED 10,000, WhatsApp connection AED 500, rental-specific work AED 200 per hour. Prices as of ' + LA_DATE + '.',
    cta='Discuss a rental CRM', vis=V_CHAT,
    chips=[('from AED 10,000', 'setup'), ('AED 500', 'WhatsApp'), ('AED 200/h', 'custom work'), ('Partner', 'Bitrix24')],
    alt='CRM for car rental',
    sections=[
        section('What we set up for rental', '', cards([
            ('One lead pipeline', 'WhatsApp, website, calls and aggregators with source and owner'),
            ('Bookings by date', 'Car class, dates, pick-up point, reminders to the client'),
            ('Deposit and payment', 'Payment stages, invoice with 5% VAT, deposit refund'),
            ('Handover and return', 'Checklist and photos in the record, fines and extra charges'),
            ('Repeat clients', 'Rental history and an offer for the next visit'),
            ('Reports', 'Utilisation, revenue by car class and lead source'),
        ], 3)),
        section('Where rental companies lose money', '', cards([
            ('Slow WhatsApp replies', 'The client messages three companies and books with whoever answers first'),
            ('Bookings in a chat', 'Two bookings for one car and an awkward call'),
            ('Deposits in a spreadsheet', 'Nobody sees what to refund and what to hold'),
            ('No repeat sales', 'The tourist left, the resident is forgotten'),
        ], 2), tone='tint'),
        section('Answer first on WhatsApp', '', '<div class="card"><p>If lead volume is high, an ' + LA('/ai-agents/rop', 'AI agent') + ' (from AED 5,000) can send the first reply and confirm dates, and the rep takes over a ready lead. How it works is in our news on ' + LA('/news/ai-agent-v-whatsapp-vhodyashchie-zayavki', 'an AI agent on WhatsApp') + '. Channel setup is on the ' + LA('/bitrix-messengers', 'WhatsApp in Bitrix24') + ' page</p></div>'),
    ],
    table_title='What a rental CRM costs', table_sub='Our work, the Bitrix24 license is separate',
    table=la_prices(['Standard CRM setup', 'Work beyond the standard', 'WhatsApp or another messenger', 'Support after launch', 'Bitrix24 license'],
        extra=[('Bookings, deposits, handover and return', 'AED 200 per hour', 'scope after the survey, estimate before start')]),
    mid=('We will show a rental pipeline in a demo', 'Fleet size and lead sources, we show how it looks in the CRM and give a price', 'Book a demo'),
    cases=['apartika-crm', 'cdek-b2b', 'performia-crm'],
    faq=[
        ('Does Bitrix24 work for car rental?', 'Yes. Leads, bookings, payments and returns are set up as a pipeline and separate processes with car and date fields.'),
        ('How much does a rental CRM cost in Dubai?', 'Standard setup from AED 10,000, WhatsApp AED 500, rental-specific work AED 200 per hour after a survey. The Bitrix24 license is separate, from AED 180 a month.'),
        ('Can deposits be tracked in the CRM?', 'Yes, as a separate stage and fields in the deal, with a refund reminder.'),
        ('Can you connect several WhatsApp numbers?', 'Yes, each number is connected to the CRM and the chat stays in the client record.'),
    ],
    form=('Let us discuss your rental CRM', 'Tell us your fleet size and where leads come from. We reply within a business day'),
    svc=('CRM for car rental', 'Bitrix24 implementation for car rental companies in the UAE', 10000)))

# ---------------------------------------------------------------- 5. Logistics
la_page(dict(path='/bitrix-logistics', slug='bitrix-logistics', crumb='CRM for logistics',
    title='CRM for a logistics company in the UAE | MakeBiz',
    desc='CRM for logistics and freight forwarding in the UAE on Bitrix24: rate requests, quotes, shipments, B2B clients, accounting link. Setup from AED 10,000.',
    eyebrow='CRM · logistics', h1='CRM for a <span>logistics company</span>',
    lead='Rate requests, quotes, shipments and corporate clients in one system instead of email threads and spreadsheets',
    answer='MakeBiz Technologies implements CRM for logistics and freight forwarding companies in the UAE on Bitrix24: rate requests from email and WhatsApp, quotes from a template, shipments by stage, contracts with B2B clients and a link to your accounting system. Standard setup from AED 10,000, integration with Zoho Books, QuickBooks or Odoo from AED 10,000. Our cases include CDEK: corporate B2B on Bitrix24.',
    cta='Discuss a logistics CRM', vis=V_SYNC,
    chips=[('from AED 10,000', 'setup'), ('from AED 10,000', 'accounting link'), ('B2B', 'CDEK case'), ('Partner', 'Bitrix24')],
    alt='CRM for a logistics company',
    sections=[
        section('What we set up for logistics', '', cards([
            ('Rate requests', 'Emails and messages become a request with route and cargo'),
            ('Quotes from a template', 'Rate, terms and timing from the record, in English and Russian'),
            ('Shipments by stage', 'A separate shipment process with statuses and owners'),
            ('Corporate clients', 'Contracts, several contacts, shipment history'),
            ('Accounting link', 'VAT invoices and payments, see ' + LA('/bitrix-integrations', 'accounting integrations')),
            ('Reports', 'Request to shipment conversion, margin by client'),
        ], 3)),
        section('Where logistics loses money', '', cards([
            ('Unanswered rate request', 'The client waits a day for a quote and goes to whoever replied in an hour'),
            ('Rates buried in email', 'Nobody knows what price the client got last time'),
            ('Shipment without an owner', 'The client hears about a delay before the rep does'),
            ('No view of margin', 'Revenue is there, profitable clients are not visible'),
        ], 2), tone='tint'),
        section('More', '', '<div class="card"><p>How to link sales and money is on the ' + LA('/bitrix-distribution', 'CRM for trading and distribution') + ' page. A single view of clients and margin comes from ' + LA('/bi-analitika', 'BI analytics') + ' from AED 300 a month. What calls reveal that never reaches the CRM is in our news on ' + LA('/news/chto-teryaetsya-mezhdu-zvonkom-i-kartochkoy-sdelki', 'calls and the CRM record') + '</p></div>'),
    ],
    table_title='What a logistics CRM costs', table_sub='Our work, the Bitrix24 license is separate',
    table=la_prices(['Standard CRM setup', 'Work beyond the standard', 'Accounting integration', 'BI analytics', 'Support after launch', 'Bitrix24 license']),
    mid=('We will map the path from request to shipment', 'Tell us how rate requests and shipments run today, we return a CRM map and an estimate in AED', 'Get a map'),
    cases=['cdek-b2b', 'unilin-crm', 'haval-vector'],
    faq=[
        ('Does Bitrix24 work for a logistics company?', 'Yes. Requests and quotes run in the sales pipeline, shipments in a separate process with their own statuses, and invoices and payments come from accounting.'),
        ('How much does a logistics CRM cost in the UAE?', 'Standard setup from AED 10,000, accounting integration from AED 10,000, BI from AED 300 a month. The exact estimate is fixed after a survey.'),
        ('Can rate requests come from email?', 'Yes, the mailbox is connected to the CRM and an email creates a request with an owner.'),
        ('Do you work with our TMS or WMS?', 'If the system has an API, we scope the data exchange in the survey at AED 200 per hour.'),
    ],
    form=('Let us discuss your logistics CRM', 'Tell us what you move and which accounting system you use. We reply within a business day'),
    svc=('CRM for logistics', 'Bitrix24 implementation for logistics and freight forwarding companies in the UAE', 10000)))

# ---------------------------------------------------------------- 6. Education
la_page(dict(path='/bitrix-education', slug='bitrix-education', crumb='CRM for education',
    title='CRM for a training centre or school in the UAE | MakeBiz',
    desc='CRM for training centres and schools in the UAE on Bitrix24: enquiries, trial lessons, payments, groups, WhatsApp. Setup from AED 10,000.',
    eyebrow='CRM · education', h1='CRM for a <span>training centre</span>',
    lead='Enquiries, trial lessons, payments and groups in one system: the admin sees whom to call back, the owner sees enrolment and money',
    answer='MakeBiz Technologies sets up CRM for training centres, courses and private schools in the UAE on Bitrix24: enquiries from WhatsApp and the website, booking a trial lesson, contract and instalment payments, groups and timetable, course renewals. Standard setup from AED 10,000, WhatsApp AED 500. Our cases include Performia: sales, training and finance in one system.',
    cta='Discuss a school CRM', vis=V_BOARD,
    chips=[('from AED 10,000', 'setup'), ('AED 500', 'WhatsApp'), ('Case', 'Performia'), ('Partner', 'Bitrix24')],
    alt='CRM for a training centre',
    sections=[
        section('What we set up for education', '', cards([
            ('Enrolment', 'Enquiries from WhatsApp, the website and social media with a source'),
            ('Trial lesson', 'Booking, reminder, attendance mark'),
            ('Contract and payment', 'Instalments, payment reminders, VAT invoice'),
            ('Groups', 'Group lists and timetable as a separate process'),
            ('Renewals', 'Automation reminds about the course end and offers the next one'),
            ('Reports', 'Enrolment by source, trial to contract conversion, revenue'),
        ], 3)),
        section('Where schools lose students', '', cards([
            ('Enquiry without a call', 'A parent left a number in the evening, by morning it is forgotten'),
            ('Trial without a next step', 'They came, liked it, nobody offered a contract'),
            ('Payments in a spreadsheet', 'Arrears show up only at month end'),
            ('No renewals', 'The course ended and the student moved to a competitor'),
        ], 2), tone='tint'),
        section('More', '', '<div class="card"><p>Evening and weekend replies to parents on WhatsApp can come from an ' + LA('/ai-agents/rop', 'AI agent') + ', and the admin gets ready bookings in the morning. Channel setup is on the ' + LA('/bitrix-messengers', 'WhatsApp in Bitrix24') + ' page. See how a training and finance project works in the ' + LA('/keysy/performia-crm', 'Performia case') + '</p></div>'),
    ],
    table_title='What a school CRM costs', table_sub='Our work, the Bitrix24 license is separate',
    table=la_prices(['Standard CRM setup', 'Work beyond the standard', 'WhatsApp or another messenger', 'BI analytics', 'Support after launch', 'Bitrix24 license'],
        extra=[('Groups, timetable, instalments', 'AED 200 per hour', 'scope after the survey, estimate before start')]),
    mid=('We will show an enrolment pipeline in a demo', 'Number of students and courses, we show how it looks and give a price', 'Book a demo'),
    cases=['performia-crm', 'apartika-crm', 'cdek-b2b'],
    faq=[
        ('Does Bitrix24 work for a training centre?', 'Yes. Enrolment runs in a pipeline, groups and timetable in a separate process, instalments with their own stages and reminders.'),
        ('How much does a school CRM cost in the UAE?', 'Standard setup from AED 10,000, WhatsApp AED 500, custom work AED 200 per hour after a survey. The Bitrix24 license is separate.'),
        ('Can payment reminders be automatic?', 'Yes, automation messages the parent or sets a task for the admin before the due date.'),
        ('Do you have an example project?', 'Yes, the Performia case: sales, training, finance and end-to-end analytics in one system.'),
    ],
    form=('Let us discuss your school CRM', 'Tell us how many courses you run and where students come from. We reply within a business day'),
    svc=('CRM for a training centre', 'Bitrix24 implementation for training centres and schools in the UAE', 10000)))

# ---------------------------------------------------------------- 7. Recruitment
la_page(dict(path='/bitrix-recruitment', slug='bitrix-recruitment', crumb='CRM for recruitment',
    title='CRM for a recruitment agency in the UAE | MakeBiz',
    desc='CRM for recruitment agencies in the UAE on Bitrix24: clients, jobs, candidates, selection stages, an AI agent for screening. Setup from AED 10,000.',
    eyebrow='CRM · recruitment', h1='CRM for a <span>recruitment agency</span>',
    lead='Clients, jobs and candidates are linked: recruiters see the selection stage, the owner sees filled positions and revenue',
    answer='MakeBiz Technologies sets up CRM for recruitment agencies and in-house HR teams in the UAE on Bitrix24: clients and contracts, jobs as a separate process, candidates by selection stage, interviews and offers, invoices to clients. Standard setup from AED 10,000, and an HR agent from AED 5,000 can run first-round screening. Prices as of ' + LA_DATE + '.',
    cta='Discuss an agency CRM', vis=V_AGENTS,
    chips=[('from AED 10,000', 'setup'), ('from AED 5,000', 'HR agent'), ('Jobs', 'and candidates'), ('Partner', 'Bitrix24')],
    alt='CRM for a recruitment agency',
    sections=[
        section('What we set up for recruitment', '', cards([
            ('Clients and contracts', 'Hiring companies, terms, contacts'),
            ('Jobs', 'A separate process with statuses from open to filled'),
            ('Candidates', 'Selection stages, CV, interviews, offer'),
            ('Job to candidate link', 'Every job shows all candidates and their stage'),
            ('Client invoices', 'A VAT invoice when a position is filled'),
            ('Reports', 'Time to fill, stage conversion, revenue by client'),
        ], 3)),
        section('Where an AI agent saves recruiter time', '', '<div class="card"><p>The ' + LA('/ai-agents/hr', 'HR agent') + ' runs a first interview in a Telegram bot, scores the answers and hands the recruiter a shortlist. Recruiters spend time on strong candidates, not on a first call to everyone. Why such projects sometimes stall and how to avoid it is in our news on ' + LA('/news/pochemu-vnedrenie-ai-agentov-buksuet', 'AI agent rollout mistakes') + '</p></div>'),
        section('Typical mistakes', '', cards([
            ('Candidates in email', 'CVs get lost, one candidate lands with two recruiters'),
            ('Jobs without a status', 'The client asks for an update and the recruiter digs through chats'),
            ('No history', 'A strong candidate from a past job is forgotten'),
            ('Open access', 'Everyone sees candidates’ personal data, more in our news on ' + LA('/news/prava-dostupa-v-crm-kto-chto-vidit', 'access rights')),
        ], 2), tone='tint'),
    ],
    table_title='What a recruitment CRM costs', table_sub='Our work, the Bitrix24 license is separate',
    table=la_prices(['Standard CRM setup', 'Work beyond the standard', 'Support after launch', 'Bitrix24 license'],
        extra=[('Jobs and candidates, links and stages', 'AED 200 per hour', 'scope after the survey'), ('HR agent for screening', 'from AED 5,000', 'maintenance 10% of the cost a month')]),
    mid=('We will show the HR agent on your jobs', 'A free 30-40 minute demo, then we price the CRM and the agent in AED', 'Book a demo'),
    cases=['performia-crm', 'cdek-b2b', 'unilin-crm'],
    faq=[
        ('Does Bitrix24 work for a recruitment agency?', 'Yes. Clients and deals live in the CRM, jobs and candidates in separate linked processes.'),
        ('How much does a recruitment CRM cost in the UAE?', 'Standard setup from AED 10,000, custom work AED 200 per hour, HR agent from AED 5,000. The Bitrix24 license is separate.'),
        ('How is candidate data protected?', 'Access is set by role: a recruiter sees their own candidates, the manager sees everyone.'),
        ('What does the HR agent do?', 'It runs a first interview in a Telegram bot, scores the answers and passes a shortlist to the recruiter.'),
    ],
    form=('Let us discuss your agency CRM', 'Tell us how many recruiters and jobs a month. We reply within a business day'),
    svc=('CRM for recruitment', 'Bitrix24 implementation for recruitment agencies in the UAE', 10000)))

# ================================================================ Wave 2 (11.11.2026), EN
# Prices only from /en/pricing on 11.11.2026; topics and sources as in the wave 2 block of landings_ae.py. British spelling in new text
LA_DATE2 = 'November 11, 2026'
_LA_UPD = (UPDATED, UPDATED_ISO)
UPDATED, UPDATED_ISO = LA_DATE2, '2026-11-11'

def la2_tbl(rows, extra_note=''):
    return la_tbl(['Work', 'Price', 'Terms'], rows, 'Prices as of ' + LA_DATE2 + ', excluding VAT' + extra_note + '. ' + LA('/ceny', 'All prices'))
LA2_SETUP = ('Standard CRM setup', 'from AED 10,000', 'up to 20 users, from 14 days')
def LA2_HOUR(what): return (what, 'AED 200 per hour', 'estimate before start')
LA2_WA = ('WhatsApp or another messenger', 'AED 500', 'provider subscription separate')
LA2_SUP = ('Support after launch', 'from AED 1,250', 'a month, 5 hours')
LA2_BI = ('BI analytics', 'from AED 300', 'a month; Standard AED 700, Pro AED 1,000')
LA2_LIC = ('Bitrix24 licence', 'from AED 180', 'a month, Basic for 5 users, billed annually')
def la2_card(text): return '<div class="card"><p>' + text + '</p></div>'

# ---------------------------------------------------------------- 8. AI-powered CRM
la_page(dict(path='/bitrix-ai-crm', slug='bitrix-ai-crm', crumb='AI-powered CRM',
    title='AI-powered CRM in Dubai: Bitrix24 with AI | MakeBiz',
    desc='AI-powered CRM on Bitrix24 for UAE companies: CoPilot transcribes calls and fills in fields, an AI agent replies on WhatsApp. One agent from AED 5,000.',
    eyebrow='CRM · artificial intelligence', h1='AI-powered CRM <span>for UAE business</span>',
    lead='What AI does inside Bitrix24, what agents add and what it costs',
    answer='An AI-powered CRM for a UAE company has two layers: the Bitrix24 assistant CoPilot transcribes calls, writes summaries and fills in deal fields, while MakeBiz AI agents reply to customers on WhatsApp and score calls. CRM setup from AED 10,000, one AI agent from AED 5,000, speech analytics from AED 1,000 a month. Prices as of ' + LA_DATE2 + '.',
    cta='Discuss an AI-powered CRM', vis=V_AGENTS,
    chips=[('from AED 5,000', 'one AI agent'), ('from AED 10,000', 'CRM setup'), ('AED 1,000/mo', 'speech analytics'), ('Partner', 'Bitrix24')],
    alt='AI-powered CRM on Bitrix24',
    sections=[
        section('What the Bitrix24 built-in AI does', 'Bitrix24 helpdesk, November 6, 2026', cards([
            ('Call transcript', 'Searchable text in the language of the call'),
            ('Call summary', 'The key points in the deal timeline'),
            ('Fields from the call', 'Empty fields are filled, filled ones only get a suggested change'),
            ('Script check', 'The call is scored against your sales script'),
            ('Follow-up activity', 'The next activity with a short call outcome'),
            ('Chat review', 'Chats in leads, deals, contacts and companies'),
        ], 3)),
        section('Where built-in AI is not enough', '', cards([
            ('CoPilot in the record', 'Helps with one call or chat, within plan limits'),
            ('An agent in the chat', 'The ' + LA('/ai-agents/rop', 'AI sales head') + ' replies on its own if the rep is silent for 15 minutes'),
            ('Every team call', LA('/ai-agents/zvonki', 'Speech analytics') + ' scores every call, rep by rep'),
            ('Agent or rule', 'The difference is in our news on ' + LA('/news/chem-ai-agent-otlichaetsya-ot-robota-v-crm', 'agents and rules')),
        ], 2)),
        section('Limits, plan and data', '', la2_card('Regular Bitrix24 plans have monthly AI limits, Vibe+ plans do not (Bitrix24 blog, August 17, 2026). Agents reach a cloud portal through the REST API, which per the Bitrix24 documentation now comes with Vibe+ plans, not Essentials. CoPilot runs on third-party models such as OpenAI; if data must stay with you, we deploy agents on your server, including in the UAE. Plan prices: ' + LA('/bitrix-licenses', 'Bitrix24 licences')), tone='tint'),
        section('Example: a sales team of 8', '', la2_card('An illustration, not a case. 8 reps, leads from WhatsApp and calls. CRM setup AED 10,000 plus the AI sales head on the Start package for AED 5,000, who answers in the evening and at weekends. Total AED 15,000 one-off, AED 500 a month maintenance and the licence. Speech analytics, if needed: AED 1,000 a month.')),
    ],
    table_title='What an AI-powered CRM costs', table_sub='Our work and the licence',
    table=la2_tbl([LA2_SETUP, LA2_HOUR('CoPilot setup: fields, script, rights'), ('AI agent, Start package', 'AED 5,000', 'one-off, maintenance 10% a month'), ('Speech analytics', 'from AED 1,000', 'a month for 5,000 minutes'), LA2_WA, LA2_LIC]),
    mid=('We will show AI on your calls and chats', 'A free 30-40 minute demo with prices', 'Book a demo'),
    cases=['haval-vector', 'cdek-b2b', 'apartika-crm'],
    faq=[
        ('Does Bitrix24 have built-in AI?', 'Yes, CoPilot: in the CRM it transcribes and summarises calls, fills in fields and scores calls. Usage depends on the plan.'),
        ('How much does an AI-powered CRM cost in the UAE?', 'CRM setup from AED 10,000, an AI agent from AED 5,000 plus 10% a month, speech analytics from AED 1,000 a month, licence separate.'),
        ('How is an AI agent different from CoPilot?', 'CoPilot helps an employee in the record. An agent works on its own: replies, leads the dialogue to a booking and sets a task for the rep.'),
        ('Which languages does the AI work in?', 'CoPilot uses the language of the call, our agents reply in English and Russian.'),
    ],
    form=('Let us show you an AI-powered CRM', 'Tell us your team size. We reply within a business day'),
    svc=('AI-powered CRM', 'Bitrix24 implementation with CoPilot and AI agents for UAE companies', 10000)))

# ---------------------------------------------------------------- 9. Bitrix24 development
la_page(dict(path='/bitrix-development', slug='bitrix-development', crumb='Bitrix24 development',
    title='Bitrix24 development in Dubai: API and integrations | MakeBiz',
    desc='Bitrix24 development for UAE companies: REST API, webhooks, apps, exchange with your website and in-house systems. AED 200 per hour, estimate before start.',
    eyebrow='Bitrix24 · development', h1='Bitrix24 <span>development</span>',
    lead='When the standard setup is not enough: links to your website and in-house systems, custom automation and apps inside the portal',
    answer='MakeBiz Technologies, an official Bitrix24 partner in the UAE, extends portals where the standard setup is not enough: REST API and webhook integrations, exchange with your website and in-house systems, custom apps and automation steps. AED 200 per hour with the estimate in AED fixed before start; accounting integration from AED 10,000. Prices as of ' + LA_DATE2 + '.',
    cta='Discuss development', vis=V_SYNC,
    chips=[('AED 200/hr', 'development'), ('from AED 10,000', 'accounting link'), ('REST API', 'webhooks, apps'), ('Partner', 'Bitrix24')],
    alt='Bitrix24 development and integrations',
    sections=[
        section('What we build', '', cards([
            ('Website exchange', 'Leads, orders and statuses without retyping'),
            ('In-house systems', 'Warehouse, ERP, TMS or your own database, both ways'),
            ('Custom automation steps', 'Actions the standard Bitrix24 set does not have'),
            ('Event handlers', 'A deal changes stage, the external system gets the data'),
            ('App inside the portal', 'Your own tab or widget inside Bitrix24'),
            ('Exports and reports', 'CRM data to BI and spreadsheets on a schedule'),
        ], 3)),
        section('Bitrix24 plan and REST API', 'apidocs.bitrix24.com, checked ' + LA_DATE2, la2_card('Ongoing REST API access in the cloud now comes with Vibe+ plans, not Essentials. Existing subscriptions may keep access for a transition period, and a 15-day Professional Vibe+ trial is available for testing. The cloud limit is 2 requests per second with a burst of up to 50, on Enterprise 5 and 250. On-premise, your server sets the load. So we check the plan before the estimate and for heavy exchanges consider ' + LA('/bitrix-korobka', 'on-premise Bitrix24') + '; see our news on ' + LA('/news/oblako-ili-svoy-server-dlya-crm-v-oae', 'cloud or own server'))),
        section('How we work', '', steps([
            ('Review', 'What to connect, which data, which direction'),
            ('Map and estimate', 'Objects, fields, events, hours and price in AED'),
            ('Build and test', 'Test data first, then live data'),
            ('Launch and support', 'Exchange documentation, then a support package'),
        ]), tone='tint'),
        section('Example: website and warehouse', '', la2_card('An illustration, not a case. Website leads land in a deal with their source, and warehouse stock shows in the CRM. At, say, 30 hours, that is AED 6,000. If invoices and payments are involved, it is an ' + LA('/bitrix-integrations', 'accounting integration') + ' from AED 10,000, and ' + LA('/bi-analitika', 'BI analytics') + ' from AED 300 a month gives the combined view.')),
    ],
    table_title='What development costs', table_sub='You pay for hours',
    table=la2_tbl([('Task review', 'free', '30-60 minutes by video call'), ('Development and integrations', 'AED 200 per hour', 'estimate in AED before start'), ('Accounting integration', 'from AED 10,000', 'Zoho Books, QuickBooks, Odoo, 1C'), ('Support after launch', 'from AED 1,250', 'a month, 5 hours; 10 hours AED 2,300, 20 hours AED 4,200'), ('Hour beyond a package', 'AED 250', 'as used')], '. The Bitrix24 licence is separate'),
    mid=('We will scope the work before it starts', 'Describe what needs to connect, we return an exchange map and an estimate in AED', 'Get an estimate'),
    cases=['cdek-b2b', 'unilin-crm', 'apartika-crm'],
    faq=[
        ('How much does Bitrix24 development cost?', 'AED 200 per hour with the estimate in AED fixed before start. Accounting integration from AED 10,000.'),
        ('Do we need a specific plan for an integration?', 'A cloud portal needs REST API access, which per the Bitrix24 documentation comes with Vibe+ plans, not Essentials.'),
        ('Do you work on a portal set up by another partner?', 'Yes. We review what has been done first and do not rebuild what works.'),
        ('Do you work with on-premise Bitrix24?', 'Yes, cloud and on-premise. Our cases include on-premise Bitrix24 at Unilin linked with 1C and ERP.'),
    ],
    form=('Let us discuss your Bitrix24 development', 'Tell us what needs to connect with what. We reply within a business day'),
    svc=('Bitrix24 development', 'Bitrix24 customisation, REST API integrations and apps for UAE companies', None)))

# ---------------------------------------------------------------- 10. Travel agency
la_page(dict(path='/bitrix-travel', slug='bitrix-travel', crumb='CRM for travel agencies',
    title='CRM for a travel agency in Dubai on Bitrix24 | MakeBiz',
    desc='CRM for travel agencies and tour operators in Dubai on Bitrix24: WhatsApp enquiries, options, bookings, payments, repeat trips. Setup from AED 10,000.',
    eyebrow='CRM · travel', h1='CRM for a <span>travel agency</span>',
    lead='Enquiries, options, bookings, payments and repeat trips in one system instead of personal phones',
    answer='MakeBiz Technologies sets up CRM for travel agencies and tour operators in Dubai on Bitrix24: enquiries from WhatsApp, the website and social media, options and quotes, supplier bookings, payments, pre-trip reminders and repeat sales. Standard setup from AED 10,000, WhatsApp AED 500, custom work AED 200 per hour. Prices as of ' + LA_DATE2 + '.',
    cta='Discuss a travel agency CRM', vis=V_CHAT,
    chips=[('from AED 10,000', 'setup'), ('AED 500', 'WhatsApp'), ('AED 200/hr', 'custom work'), ('Partner', 'Bitrix24')],
    alt='CRM for a travel agency',
    sections=[
        section('What we set up for a travel agency', '', cards([
            ('Enquiries in one pipeline', 'WhatsApp, website, calls and social media with source and owner'),
            ('Options and quote', 'Dates, travellers and budget in the record, a quote from a template'),
            ('Bookings and suppliers', 'Hotels, flights and transfers as a process with statuses'),
            ('Payments', 'Deposit and balance with due dates and reminders'),
            ('Before the trip', 'Documents, payment and departure date tracked in the record'),
            ('Repeat trips', 'Travel history and an offer for next season'),
        ], 3)),
        section('Where a travel agency loses sales', '', cards([
            ('A reply after an hour', 'The client asked three agencies and booked with the first to answer'),
            ('A quote in a chat', 'Options and prices are scattered across chats'),
            ('Payments without control', 'The balance date passed and the booking is at risk'),
            ('The client after the trip', 'Came back happy, booked the next trip elsewhere'),
        ], 2)),
        section('First reply and the right plan', '', la2_card('Night enquiries can go to an ' + LA('/ai-agents/rop', 'AI agent') + ' that clarifies dates, budget and travellers and hands over a ready enquiry; see our news on ' + LA('/news/ai-agent-v-whatsapp-vhodyashchie-zayavki', 'an AI agent on WhatsApp') + '. WhatsApp integration comes with the Basic plan, invoices, estimates and web forms from Standard (bitrix24.ae, checked ' + LA_DATE2 + '). A similar path from enquiry to booking, in property rental, is in the ' + LA('/keysy/apartika-crm', 'Apartico case')), tone='tint'),
        section('Example: an agency with 6 agents', '', la2_card('An illustration, not a case. 6 agents, enquiries mostly from WhatsApp. Setup AED 10,000, WhatsApp AED 500, and bookings and payments at, say, 20 hours, or AED 4,000: AED 14,500 one-off in total. Basic covers 5 users, so a team of 6 needs Standard for up to 50 users at AED 364 a month billed annually.')),
    ],
    table_title='What a travel agency CRM costs', table_sub='Our work and the licence',
    table=la2_tbl([LA2_SETUP, LA2_HOUR('Bookings, suppliers, payments'), LA2_WA, ('AI agent for enquiries', 'from AED 5,000', 'maintenance 10% a month'), LA2_SUP, LA2_LIC]),
    mid=('We will show a travel pipeline in a demo', 'Tell us your destinations, we show the CRM and the price', 'Book a demo'),
    cases=['apartika-crm', 'performia-crm', 'cdek-b2b'],
    faq=[
        ('Does Bitrix24 work for a travel agency?', 'Yes. Enquiries run in a pipeline, bookings and payments in their own processes.'),
        ('How much does a travel agency CRM cost in Dubai?', 'Standard setup from AED 10,000, WhatsApp AED 500, custom work AED 200 per hour after a survey. The Bitrix24 licence is separate, from AED 180 a month.'),
        ('Can clients get a reply at night?', 'Yes, an AI agent from AED 5,000 can reply first and clarify details, and agents get ready enquiries in the morning.'),
        ('Will you connect our booking systems?', 'If it has an API, we scope the exchange at AED 200 per hour. A cloud portal needs a plan with REST API access.'),
    ],
    form=('Let us discuss your travel agency CRM', 'Tell us your team size. We reply within a business day'),
    svc=('CRM for travel agencies', 'Bitrix24 implementation for travel agencies and tour operators in the UAE', 10000)))

# ---------------------------------------------------------------- 11. Event management
la_page(dict(path='/bitrix-events', slug='bitrix-events', crumb='CRM for event companies',
    title='CRM for an event management company in Dubai | MakeBiz',
    desc='CRM for event management companies in Dubai on Bitrix24: enquiries, budgets, venues and vendors, project tasks, payments in instalments. From AED 10,000.',
    eyebrow='CRM · events', h1='CRM for an <span>event management company</span>',
    lead='Enquiry, budget, venue and vendors, team tasks and payments for every event in one system',
    answer='MakeBiz Technologies sets up CRM for event management companies in Dubai on Bitrix24: event enquiries, budgets and proposals, venues and vendors, a project with tasks and deadlines for every event, payments in instalments and feedback afterwards. Standard setup from AED 10,000, custom work AED 200 per hour, WhatsApp AED 500. Prices as of ' + LA_DATE2 + '.',
    cta='Discuss an event CRM', vis=V_BOARD,
    chips=[('from AED 10,000', 'setup'), ('AED 200/hr', 'custom work'), ('Projects', 'and tasks'), ('Partner', 'Bitrix24')],
    alt='CRM for an event management company',
    sections=[
        section('What we set up for events', '', cards([
            ('Enquiries', 'Date, format, guests and budget from the first contact'),
            ('Budget and proposal', 'Lines from the catalogue, a proposal from a template'),
            ('Venues and vendors', 'A supplier base with terms and work history'),
            ('A project per event', 'Team tasks with deadlines, a checklist and owners'),
            ('Payments in instalments', 'Advance and balance by date, a debt reminder'),
            ('After the event', 'Feedback, closing documents, a repeat order'),
        ], 3)),
        section('Where an event company loses money', '', cards([
            ('A budget in a spreadsheet', 'A vendor raised the price, the client got the old version'),
            ('An enquiry without a reply', 'While the budget was prepared, the client chose a faster agency'),
            ('Tasks in chats', 'A week before the event nobody knows who books the equipment'),
            ('Margin not visible', 'What remains after vendors is counted by hand'),
        ], 2)),
        section('Projects, plan and analytics', '', la2_card('Each event works best as a separate project with tasks and owners, linked to the deal. On bitrix24.ae unlimited projects, invoices and estimates come from the Standard plan, task time tracking from Professional (checked ' + LA_DATE2 + '). Revenue and margin by event and client come together in ' + LA('/bi-analitika', 'BI analytics') + ' from AED 300 a month; see our news on ' + LA('/news/tri-dashborda-rukovoditelya-prodazh', 'three dashboards')), tone='tint'),
        section('Example: 10 events a month', '', la2_card('An illustration, not a case. About 10 corporate events a month, a team of 12. Setup AED 10,000, WhatsApp AED 500, and budgets and event projects at, say, 25 hours, or AED 5,000: AED 15,500 one-off in total. Standard for up to 50 users costs AED 364 a month billed annually. A similar flow of sales, handover and payments in instalments, in education, is in the ' + LA('/keysy/performia-crm', 'Performia case'))),
    ],
    table_title='What an event CRM costs', table_sub='Our work and the licence',
    table=la2_tbl([LA2_SETUP, LA2_HOUR('Budgets, vendors, event projects'), LA2_WA, LA2_BI, LA2_SUP, LA2_LIC]),
    mid=('We will map your event process in the CRM', 'Tell us what events you run, we show the map and the price', 'Get a map'),
    cases=['performia-crm', 'apartika-crm', 'cdek-b2b'],
    faq=[
        ('Does Bitrix24 work for an event management company?', 'Yes. Enquiries and budgets run in the pipeline, each event is a project with tasks.'),
        ('How much does an event CRM cost in Dubai?', 'Standard setup from AED 10,000, custom work AED 200 per hour after a survey, WhatsApp AED 500. The Bitrix24 licence is separate.'),
        ('Can we see margin per event?', 'Yes, income and vendor costs are tracked per event; BI analytics from AED 300 a month sums them up.'),
        ('Will there be payment reminders?', 'Yes, the advance and balance have due dates. An automation rule sets the task; bitrix24.ae lists sales automation from Professional.'),
    ],
    form=('Let us discuss your event CRM', 'Tell us what events you run. We reply within a business day'),
    svc=('CRM for event management companies', 'Bitrix24 implementation for event management companies in the UAE', 10000)))

# ---------------------------------------------------------------- 12. Marketing agency
la_page(dict(path='/bitrix-agency', slug='bitrix-agency', crumb='CRM for agencies',
    title='CRM for a marketing agency in Dubai on Bitrix24 | MakeBiz',
    desc='CRM for marketing and digital agencies in Dubai on Bitrix24: leads, proposals, retainers, projects and tasks, hours per client. Setup from AED 10,000.',
    eyebrow='CRM · agencies', h1='CRM for a <span>marketing agency</span>',
    lead='Leads, proposals, retainers and tasks in one system: which client brings money and which eats hours',
    answer='MakeBiz Technologies sets up CRM for marketing, digital and creative agencies in Dubai on Bitrix24: leads and proposals, monthly retainers as recurring deals, projects and tasks for each client, hours tracking and a profitability report. Standard setup from AED 10,000, custom work AED 200 per hour, BI analytics from AED 300 a month. Prices as of ' + LA_DATE2 + '.',
    cta='Discuss an agency CRM', vis=V_TICKETS,
    chips=[('from AED 10,000', 'setup'), ('AED 200/hr', 'custom work'), ('from AED 300/mo', 'BI analytics'), ('Partner', 'Bitrix24')],
    alt='CRM for a marketing agency',
    sections=[
        section('What we set up for an agency', '', cards([
            ('Leads and briefs', 'Website, WhatsApp and social media leads with the brief in the record'),
            ('Proposals', 'A proposal from a template right from the deal'),
            ('Retainers', 'Monthly contracts as recurring deals on a schedule'),
            ('Client projects', 'Team tasks for each client with deadlines'),
            ('Hours and budget', 'Hours spent on a client versus what they pay for'),
            ('Reports', 'Revenue, team workload and profit by client'),
        ], 3)),
        section('Where an agency loses money', '', cards([
            ('Hours not tracked', 'The client pays a fixed fee and nobody counts the hours'),
            ('A verbal renewal', 'The contract ended, no invoice went out, the work goes on for free'),
            ('Tasks in chats', 'Client edits arrive in five places and half get lost'),
            ('Leads without a reply', 'While the proposal was in progress, the client signed elsewhere'),
        ], 2)),
        section('The right Bitrix24 plan for an agency', '', la2_card('Recurring deals come with the Basic plan, unlimited projects, invoices and estimates from Standard, task time tracking from Professional (bitrix24.ae, checked ' + LA_DATE2 + '). So we pick the plan by how the agency earns: if clients pay for hours, you need Professional; for a fixed package Standard may be enough. Plan prices in AED: ' + LA('/bitrix-licenses', 'Bitrix24 licences') + '. Who sees client amounts is in our news on ' + LA('/news/prava-dostupa-v-crm-kto-chto-vidit', 'access rights')), tone='tint'),
        section('Example: an agency of 15 people', '', la2_card('An illustration, not a case. 15 staff, 12 clients on retainer. Setup AED 10,000 plus retainers, projects and hours tracking at, say, 20 hours, or AED 4,000: AED 14,000 one-off in total. Time tracking needs Professional for up to 100 users, AED 731 a month billed annually. BI analytics from AED 300 a month shows profit by client.')),
    ],
    table_title='What an agency CRM costs', table_sub='Our work and the licence',
    table=la2_tbl([LA2_SETUP, LA2_HOUR('Retainers, projects, hours tracking'), LA2_BI, LA2_WA, LA2_SUP, LA2_LIC]),
    mid=('We will show the profitability of your clients', 'Tell us how many retainer clients you have, we show the map and the price', 'Get a map'),
    cases=['performia-crm', 'cdek-b2b', 'unilin-crm'],
    faq=[
        ('Does Bitrix24 work for a marketing agency?', 'Yes. Leads and proposals run in a pipeline, retainers as recurring deals, client work in projects and tasks.'),
        ('How much does an agency CRM cost in Dubai?', 'Setup from AED 10,000, custom work AED 200 per hour, BI analytics from AED 300 a month, licence separate.'),
        ('Can we track hours per client?', 'Yes, with task time tracking, which per bitrix24.ae comes from the Professional plan.'),
        ('How do we not forget to invoice a retainer?', 'A recurring deal is created on schedule and appears as a new deal for the responsible manager.'),
    ],
    form=('Let us discuss your agency CRM', 'Tell us your team size. We reply within a business day'),
    svc=('CRM for marketing agencies', 'Bitrix24 implementation for marketing and digital agencies in the UAE', 10000)))

UPDATED, UPDATED_ISO = _LA_UPD

# ================================================================ Wave 3 (25.11.2026), EN
# Prices only from /en/pricing on 25.11.2026. Plans: bitrix24.ae/en/prices checked 25.11.2026
LA_DATE3 = 'November 25, 2026'
_LA_UPD3 = (UPDATED, UPDATED_ISO)
UPDATED, UPDATED_ISO = LA_DATE3, '2026-11-25'

def la3_tbl(rows, extra_note=''):
    return la_tbl(['Work', 'Price', 'Terms'], rows, 'Prices as of ' + LA_DATE3 + ', excluding VAT' + extra_note + '. All prices on the ' + LA('/ceny', 'pricing page'))
LA3_PLANS = 'Per bitrix24.ae plans as of ' + LA_DATE3 + ': '

# ---------------------------------------------------------------- 13. Insurance broker
la_page(dict(path='/bitrix-insurance', slug='bitrix-insurance', crumb='CRM for insurance brokers',
    title='CRM for insurance brokers in the UAE on Bitrix24 | MakeBiz',
    desc='CRM for insurance brokers and agencies in the UAE on Bitrix24: enquiries, insurer quotes, policies, renewals, claims. Setup from AED 10,000.',
    eyebrow='CRM · insurance', h1='CRM for an <span>insurance broker</span>',
    lead='Quotes, policies, renewals and claims in one system, not in email and spreadsheets',
    answer='MakeBiz Technologies sets up CRM for insurance brokers and agencies in the UAE on Bitrix24: enquiries from WhatsApp and calls, insurer quotes compared in one record, policies with expiry dates, early renewals and claims. Standard setup from AED 10,000, WhatsApp AED 500, policy and renewal processes AED 200 per hour. Prices as of ' + LA_DATE3 + '.',
    cta='Discuss a broker CRM', vis=V_BOARD,
    chips=[('from AED 10,000', 'setup'), ('AED 500', 'WhatsApp'), ('AED 200/hr', 'policies and renewals'), ('Partner', 'Bitrix24')],
    alt='CRM for an insurance broker',
    sections=[
        section('What we set up for an insurance broker', '', cards([
            ('Enquiries in one pipeline', 'WhatsApp, website, calls and partners with source and owner'),
            ('Insurer quotes', 'Requests to several insurers and a comparison in the deal record'),
            ('Policy base', 'Line of business, insurer, premium, term and client documents'),
            ('Renewals', 'A renewal deal opens in advance, the agent calls before the policy ends'),
            ('Claims', 'A separate process: notice, documents, status with the insurer, payout'),
            ('Commission', 'Premium and broker commission per policy and per agent'),
        ], 3)),
        section('Where a broker loses money', '', cards([
            ('Renewal on the last day', 'Another broker called first'),
            ('Quotes in the inbox', 'Insurer replies sit in emails, compared by hand'),
            ('A corporate client', 'Group medical was sold, motor and property were never offered'),
            ('A claim without status', 'The client asks about the payout, nobody knows'),
        ], 2)),
        section('Plan, calls and data', '', la2_card(LA3_PLANS + 'a broker usually needs Standard with invoices and web forms, automated reminders by stage come with Professional. Policies and claims run in smart processes, explained in our ' + LA('/journal/bitrix24-smart-processes', 'journal guide') + '. The client record keeps only the data a policy needs, see our news on ' + LA('/news/pdpl-i-crm-kakie-dannye-ne-sobirat', 'PDPL and CRM') + '. Client calls can be checked with ' + LA('/ai-agents/zvonki', 'speech analytics')), tone='tint'),
        section('Example: a broker with 10 people', '', la2_card('An illustration, not a case. 8 brokers and 2 back-office staff. Setup AED 10,000, WhatsApp AED 500, policies, renewals and claims at, say, 25 hours, or AED 5,000: AED 15,500 one-off. Licence: Standard AED 364 a month billed annually, Professional with reminders AED 731.')),
    ],
    table_title='What an insurance broker CRM costs', table_sub='Our work, the Bitrix24 licence is separate',
    table=la3_tbl([LA2_SETUP, LA2_HOUR('Policies, renewals, claims'), LA2_WA, ('Call speech analytics', 'from AED 1,000', 'a month for 5,000 minutes'), LA2_SUP, LA2_LIC]),
    mid=('We will show a broker pipeline in a demo', 'Tell us your lines of business, we show the CRM and the price', 'Book a demo'),
    cases=['performia-crm', 'haval-vector', 'cdek-b2b'],
    faq=[
        ('Does Bitrix24 work for an insurance broker?', 'Yes. Enquiries and sales run in a pipeline, policies and claims in their own processes, renewals open before expiry.'),
        ('How much does an insurance broker CRM cost in the UAE?', 'Standard setup from AED 10,000, WhatsApp AED 500, policy and renewal processes AED 200 per hour after a survey. The Bitrix24 licence is separate, from AED 180 a month.'),
        ('Can we stop missing renewals?', 'Yes. A renewal deal appears in advance, the agent gets a task, and the manager sees which policies expire this month.'),
        ('Will you connect insurer systems?', 'If the insurer has an API, we scope the exchange at AED 200 per hour. A cloud portal needs a plan with REST API access.'),
    ],
    form=('Let us discuss your broker CRM', 'Tell us your team size and lines of business. We reply within a business day'),
    svc=('CRM for insurance brokers', 'Bitrix24 implementation for insurance brokers and agencies in the UAE', 10000)))

# ---------------------------------------------------------------- 14. Property management
la_page(dict(path='/bitrix-property-management', slug='bitrix-property-management', crumb='CRM for property management',
    title='CRM for a property management company in Dubai | MakeBiz',
    desc='CRM for property management companies in Dubai on Bitrix24: landlords, units, tenants, lease renewals, payments, maintenance requests. From AED 10,000.',
    eyebrow='CRM · property management', h1='CRM for <span>property management</span>',
    lead='Landlords, units, tenants, leases and maintenance in one system',
    answer='MakeBiz Technologies sets up CRM for property management companies in Dubai on Bitrix24: landlords and units, tenants and lease dates, early renewal or move-out, payment schedules, maintenance with contractors and an owner report. Standard setup from AED 10,000, WhatsApp AED 500, processes for your portfolio AED 200 per hour. Prices as of ' + LA_DATE3 + '.',
    cta='Discuss a property CRM', vis=V_BOARD,
    chips=[('from AED 10,000', 'setup'), ('AED 500', 'WhatsApp'), ('from AED 300/mo', 'BI reports'), ('Partner', 'Bitrix24')],
    alt='CRM for a property management company',
    sections=[
        section('What we set up for a property manager', '', cards([
            ('Landlords and units', 'Owner, management agreement, fee, contacts'),
            ('Tenants and leases', 'Lease term, rent, deposit and documents in the unit record'),
            ('Renewal or move-out', 'Offer a renewal or prepare viewings in advance'),
            ('Payments', 'A payment schedule, including several cheques, with due date reminders'),
            ('Maintenance requests', 'AC, plumbing, electrics: request, contractor, deadline, photos'),
            ('Owner report', 'Income, costs and unit status monthly'),
        ], 3)),
        section('Where a property manager loses time', '', cards([
            ('Dates in a spreadsheet', 'The lease ended and nobody offered a renewal on time'),
            ('Requests in chats', 'The tenant messaged three people about the AC, a fix took a week'),
            ('The owner asks', 'The report is built by hand from statements'),
            ('The unit sits empty', 'Viewings started only after the tenant left'),
        ], 2)),
        section('Plan and the sales side', '', la2_card(LA3_PLANS + 'e-signature for lease documents comes with Standard. If the company also sells or lets through brokers, broker pipelines follow our page on ' + LA('/bitrix-real-estate', 'Bitrix24 for real estate agencies') + '. Night requests from tenants can go to an ' + LA('/ai-agents/rop', 'AI agent') + ', and owner reports and portfolio occupancy come from ' + LA('/bi-analitika', 'BI analytics') + '. Similar unit tracking, in short-term rental, is in the ' + LA('/keysy/apartika-crm', 'Apartico case')), tone='tint'),
        section('Example: 300 units and 6 staff', '', la2_card('An illustration, not a case. 300 units, 6 staff, requests mostly on WhatsApp. Setup AED 10,000, WhatsApp AED 500, units, leases and maintenance at, say, 30 hours, or AED 6,000: AED 16,500 one-off. Owner reports in BI from AED 300 a month. Licence: Standard AED 364 a month billed annually.')),
    ],
    table_title='What a property management CRM costs', table_sub='Our work, the Bitrix24 licence is separate',
    table=la3_tbl([LA2_SETUP, LA2_HOUR('Units, leases, maintenance'), LA2_WA, LA2_BI, LA2_SUP, LA2_LIC]),
    mid=('We will show portfolio tracking in a demo', 'Tell us your portfolio size, we show the CRM and the price', 'Book a demo'),
    cases=['apartika-crm', 'performia-crm', 'cdek-b2b'],
    faq=[
        ('How is this different from a real estate agency CRM?', 'An agency sells and lets through portals and brokers. A property manager runs units after the deal: tenants, payments and maintenance.'),
        ('How much does a property management CRM cost in Dubai?', 'Standard setup from AED 10,000, WhatsApp AED 500, processes for your portfolio AED 200 per hour after a survey. The Bitrix24 licence is separate, from AED 180 a month.'),
        ('Can we run maintenance with contractors?', 'Yes. A request gets a contractor, a deadline and photos, the manager sees overdue ones.'),
        ('Will you build an owner report?', 'Yes. Income and costs per unit in BI analytics from AED 300 a month or in CRM reports.'),
    ],
    form=('Let us discuss your property management CRM', 'Tell us your number of units and staff. We reply within a business day'),
    svc=('CRM for property management', 'Bitrix24 implementation for property management companies in the UAE', 10000)))

# ---------------------------------------------------------------- 15. Facility management
la_page(dict(path='/bitrix-facility-management', slug='bitrix-facility-management', crumb='CRM for facility management',
    title='CRM for a facility management company in the UAE | MakeBiz',
    desc='CRM for facility management, cleaning and AC maintenance companies in the UAE on Bitrix24: requests, service contracts, technician visits. From AED 10,000.',
    eyebrow='CRM · facility management', h1='CRM for <span>facility management</span>',
    lead='Requests, service contracts, planned visits and technician jobs in one system',
    answer='MakeBiz Technologies sets up CRM for facility management, cleaning and AC maintenance companies in the UAE on Bitrix24: requests from WhatsApp and calls, annual contracts with a visit schedule, technician jobs in the mobile app, extra work estimates and renewals. Standard setup from AED 10,000, WhatsApp AED 500, job and visit processes AED 200 per hour. Prices as of ' + LA_DATE3 + '.',
    cta='Discuss a service CRM', vis=V_TICKETS,
    chips=[('from AED 10,000', 'setup'), ('AED 500', 'WhatsApp'), ('AED 200/hr', 'jobs and contracts'), ('Partner', 'Bitrix24')],
    alt='CRM for a facility management company',
    sections=[
        section('What we set up for a service company', '', cards([
            ('Client requests', 'WhatsApp, calls and the website form in one queue with a response time'),
            ('Service contracts', 'Site, scope, visit schedule, end date'),
            ('Technician jobs', 'A job on the phone: address, task, before and after photos, sign-off'),
            ('Extra work estimates', 'The client gets an estimate and approves it in chat'),
            ('Invoices and payments', 'An invoice per contract or job, payment tracking'),
            ('Contract renewals', 'A renewal deal in advance with the year\'s visit history'),
        ], 3)),
        section('Where a service company loses money', '', cards([
            ('A request in a personal chat', 'The dispatcher was off sick, the request waited three days'),
            ('A planned visit was missed', 'The contract was paid, the visit never happened'),
            ('Extra work without an estimate', 'Work beyond the contract, nothing to invoice'),
            ('No view of technicians', 'Jobs, repeat visits and delays are invisible'),
        ], 2)),
        section('Plan, mobile and calls', '', la2_card(LA3_PLANS + 'invoices and estimates come with Standard, automatic jobs from the visit schedule with Professional. Technicians use the Bitrix24 mobile app, set up for field work as in our ' + LA('/journal/bitrix24-mobile-app-field-sales', 'journal guide') + '. Client calls go through ' + LA('/bitrix-telephony', 'telephony in Bitrix24') + ', and response times and repeat visits come from ' + LA('/bi-analitika', 'BI analytics')), tone='tint'),
        section('Example: 20 technicians and 4 in the office', '', la2_card('An illustration, not a case. 20 technicians, 4 dispatchers, 150 service contracts. Setup AED 10,000, WhatsApp AED 500, contracts, visits and jobs at, say, 30 hours, or AED 6,000: AED 16,500 one-off. Licence: Standard AED 364 a month billed annually, Professional AED 731.')),
    ],
    table_title='What a service company CRM costs', table_sub='Our work, the Bitrix24 licence is separate',
    table=la3_tbl([LA2_SETUP, LA2_HOUR('Contracts, visits, technician jobs'), LA2_WA, LA2_BI, LA2_SUP, LA2_LIC]),
    mid=('We will show requests and jobs in a demo', 'Tell us your team size, we show the CRM, the mobile app and the price', 'Book a demo'),
    cases=['unilin-crm', 'cdek-b2b', 'haval-vector'],
    faq=[
        ('Does Bitrix24 work for a facility management company?', 'Yes. Requests go to a queue with a deadline, service contracts and visits run in their own processes, technicians work from the mobile app.'),
        ('How much does a service company CRM cost in the UAE?', 'Standard setup from AED 10,000, WhatsApp AED 500, job and contract processes AED 200 per hour after a survey. The Bitrix24 licence is separate, from AED 180 a month.'),
        ('Can technicians work from a phone?', 'Yes. The job, address, photos and sign-off are in the Bitrix24 mobile app, no separate app is needed.'),
        ('Does it fit cleaning and AC maintenance?', 'Yes: request, contract, visit, extra work, invoice. Fields and schedules are set up for you.'),
    ],
    form=('Let us discuss your service company CRM', 'Tell us your number of technicians and contracts. We reply within a business day'),
    svc=('CRM for facility management', 'Bitrix24 implementation for facility management, cleaning and maintenance companies in the UAE', 10000)))

# ---------------------------------------------------------------- 16. IT company
la_page(dict(path='/bitrix-it-services', slug='bitrix-it-services', crumb='CRM for IT companies',
    title='CRM for an IT company in Dubai on Bitrix24 | MakeBiz',
    desc='CRM for IT companies, integrators and software resellers in the UAE: deals and quotes, licence and subscription renewals, support contracts. From AED 10,000.',
    eyebrow='CRM · IT services', h1='CRM for an <span>IT company</span>',
    lead='Quotes, renewals, support contracts and requests in one system',
    answer='MakeBiz Technologies sets up CRM for IT companies, integrators and software resellers in the UAE on Bitrix24: quotes, licence and subscription renewals, support contracts with hours, requests with a response time and projects. Standard setup from AED 10,000, custom work AED 200 per hour, accounting integration from AED 10,000. Prices as of ' + LA_DATE3 + '.',
    cta='Discuss a CRM for IT', vis=V_SYNC,
    chips=[('from AED 10,000', 'setup'), ('AED 200/hr', 'custom work'), ('from AED 10,000', 'accounting integration'), ('Partner', 'Bitrix24')],
    alt='CRM for an IT company',
    sections=[
        section('What we set up for an IT company', '', cards([
            ('Deals and quotes', 'Licences and services in one quote from the record'),
            ('Renewals', 'A renewal deal opens before the subscription ends'),
            ('Support contracts', 'Hour package and time logged per request'),
            ('Client requests', 'Email, WhatsApp and forms in one queue'),
            ('Implementation projects', 'A won deal becomes a project with tasks and deadlines'),
            ('Vendors and purchasing', 'Licence orders from the distributor and margin per deal'),
        ], 3)),
        section('Where an IT company loses revenue', '', cards([
            ('A renewal with a competitor', 'Another partner sent the renewal first'),
            ('Support hours not counted', 'Work done, overage never billed'),
            ('The project after the sale', 'Delivery heard about the deal a week later'),
            ('Margin in a spreadsheet', 'Buy and sell prices in different files'),
        ], 2)),
        section('Plan, time tracking and integrations', '', la2_card(LA3_PLANS + 'recurring deals for subscriptions come with Basic, quotes and invoices with Standard, employee hours tracking with Professional. Support runs in smart processes, see our ' + LA('/journal/bitrix24-smart-processes', 'journal guide') + '. Billing system exchange is ' + LA('/bitrix-development', 'Bitrix24 development') + ', invoices and payments an ' + LA('/bitrix-integrations', 'accounting integration')), tone='tint'),
        section('Example: an integrator with 12 people', '', la2_card('An illustration, not a case. 4 sales managers, 8 engineers, 200 clients on subscriptions and support. Setup AED 10,000, renewals, support and requests at, say, 20 hours, or AED 4,000: AED 14,000 one-off. Licence: Standard AED 364 a month billed annually, Professional with hours tracking AED 731.')),
    ],
    table_title='What an IT company CRM costs', table_sub='Our work, the Bitrix24 licence is separate',
    table=la3_tbl([LA2_SETUP, LA2_HOUR('Renewals, support contracts, requests'), ('Accounting integration', 'from AED 10,000', 'Zoho Books, QuickBooks, Odoo, 1C'), LA2_BI, LA2_SUP, LA2_LIC]),
    mid=('We will show renewals and support in a demo', 'Tell us what you sell, we show the CRM and the price', 'Book a demo'),
    cases=['cdek-b2b', 'unilin-crm', 'performia-crm'],
    faq=[
        ('Does Bitrix24 work for an IT company?', 'Yes. Sales run in a pipeline, subscriptions in recurring deals, support and projects in their own processes.'),
        ('How much does a CRM for an IT company cost in the UAE?', 'Standard setup from AED 10,000, custom work AED 200 per hour, accounting integration from AED 10,000. The Bitrix24 licence is separate, from AED 180 a month.'),
        ('Can we track hours on support contracts?', 'Yes. Time per request comes off the client package, overage creates an invoice task.'),
        ('Will you connect the CRM to our billing system?', 'If it has an API, we scope the exchange at AED 200 per hour. A cloud portal needs a plan with REST API access.'),
    ],
    form=('Let us discuss your IT company CRM', 'Tell us what you sell and how many clients are on support. We reply within a business day'),
    svc=('CRM for IT companies', 'Bitrix24 implementation for IT companies, integrators and software resellers in the UAE', 10000)))

UPDATED, UPDATED_ISO = _LA_UPD3

# ================================================================ Wave 4 (09.12.2026), EN
# Sources and prices: see the RU block in landings_ae.py (Google results 09.12.2026, /ceny, bitrix24.ae/prices checked 09.12.2026)
LA_DATE4 = 'December 9, 2026'
_LA_UPD4 = (UPDATED, UPDATED_ISO)
UPDATED, UPDATED_ISO = LA_DATE4, '2026-12-09'

def la4_tbl(rows, extra_note=''):
    return la_tbl(['Work', 'Price', 'Terms'], rows, 'Prices as of ' + LA_DATE4 + ', excluding VAT' + extra_note + '. All prices on the ' + LA('/ceny', 'pricing page'))
LA4_PLANS = 'Per bitrix24.ae plans as of ' + LA_DATE4 + ': '
LA4_INT = ('Accounting system integration', 'from AED 10,000', 'Zoho Books, QuickBooks, Odoo')
LA4_REST = 'An exchange with a cloud portal needs a Vibe+ plan, since REST API was switched off in Essentials on November 30, see our ' + LA('/news/bitrix24-essentials-30-noyabrya-rest-api', 'REST API news')

# ---------------------------------------------------------------- 17. Accounting firms
la_page(dict(path='/bitrix-accounting-firms', slug='bitrix-accounting-firms', crumb='CRM for accounting firms',
    title='CRM for accounting firms in the UAE on Bitrix24 | MakeBiz',
    desc='CRM for accounting, audit and tax firms in the UAE on Bitrix24: retainer clients, period tasks, document collection, invoices. Setup from AED 10,000.',
    eyebrow='CRM · accounting and audit', h1='CRM for an <span>accounting firm</span>',
    lead='Retainer clients, period tasks and documents in one system',
    answer='MakeBiz Technologies sets up CRM for accounting, audit and tax firms in the UAE on Bitrix24: new client enquiries, service agreements, recurring tasks per client and period, document collection over WhatsApp and email, and retainer invoices. Standard setup from AED 10,000, WhatsApp AED 500, processes for your practice AED 200 per hour. Prices as of ' + LA_DATE4 + '.',
    cta='Discuss a practice CRM', vis=V_BOARD,
    chips=[('from AED 10,000', 'setup'), ('AED 500', 'WhatsApp'), ('AED 200/hr', 'practice processes'), ('Partner', 'Bitrix24')],
    alt='CRM for an accounting firm',
    sections=[
        section('What we set up for an accounting firm', '', cards([
            ('New clients', 'Website, WhatsApp and referrals, retainer price and agreement'),
            ('Client onboarding', 'Document checklist, ledger access, an assigned accountant'),
            ('Period tasks', 'Month-end close and reporting open on their own per client'),
            ('Document collection', 'A WhatsApp request, files attached to the client record'),
            ('Retainer invoices', 'Recurring invoices, debt visible in the record'),
            ('Team workload', 'Clients and tasks per accountant this week'),
        ], 3)),
        section('Where a practice loses time and money', '', cards([
            ('Documents on the last day', 'Statements arrive the day before the deadline'),
            ('Deadlines in someone head', 'An accountant is on leave and nobody remembers the filing'),
            ('Work beyond the retainer', 'Extra tasks are done for free'),
            ('Unpaid retainer', 'A client is served for a third month without paying'),
        ], 2)),
        section('Plan, accounting and data', '', la2_card(LA4_PLANS + 'a practice usually needs Standard with invoices and e-signature, while task automation and time tracking come with Professional. Your team sets filing dates, the CRM reminds. Client data for tax is covered in our news on ' + LA('/news/dannye-crm-dlya-korporativnogo-naloga-oae', 'corporate tax data') + ', the ledger exchange is an ' + LA('/bitrix-integrations', 'accounting integration') + '. ' + LA4_REST), tone='tint'),
        section('Example: a practice with 6 accountants', '', la2_card('An illustration, not a case. 6 accountants and about 100 retainer clients. Setup AED 10,000, WhatsApp AED 500. Onboarding, period tasks and invoices at, say, 20 hours (AED 4,000): AED 14,500 one-off. Licence: Professional for 100 users AED 731 a month billed annually.')),
    ],
    table_title='What an accounting firm CRM costs', table_sub='Our work, the Bitrix24 licence is separate',
    table=la4_tbl([LA2_SETUP, LA2_HOUR('Onboarding, period tasks, invoices'), LA2_WA, LA4_INT, LA2_SUP, LA2_LIC]),
    mid=('We show how the CRM runs practice clients', 'Tell us how many clients you have, we show the scheme and the price', 'Book a demo'),
    cases=['performia-crm', 'cdek-b2b', 'unilin-crm'],
    faq=[
        ('Does Bitrix24 work for an accounting firm?', 'Yes. New clients run in a pipeline, service in a separate process, period tasks open automatically.'),
        ('How much does an accounting firm CRM cost in the UAE?', 'Standard setup from AED 10,000, WhatsApp AED 500, practice processes AED 200 per hour after a survey. The Bitrix24 licence is separate, from AED 180 a month.'),
        ('Can the CRM connect to Zoho Books or QuickBooks?', 'Yes, accounting system integration starts at AED 10,000. A cloud portal needs a Vibe+ plan with REST API.'),
        ('Will the CRM count work beyond the retainer?', 'Yes, extra tasks are marked separately, and Professional tracks task time for the invoice.'),
    ],
    form=('Let us discuss your practice CRM', 'Tell us how many accountants and retainer clients you have. We reply within a business day'),
    svc=('CRM for accounting firms', 'Bitrix24 implementation for accounting, audit and tax firms in the UAE', 10000)))

# ---------------------------------------------------------------- 18. Consulting
la_page(dict(path='/bitrix-consulting', slug='bitrix-consulting', crumb='CRM for consulting firms',
    title='CRM for consulting firms in Dubai on Bitrix24 | MakeBiz',
    desc='CRM for consulting firms in Dubai on Bitrix24: referrals, proposals, projects, hours against budget, milestone invoices. Setup from AED 10,000.',
    eyebrow='CRM · consulting', h1='CRM for a <span>consulting firm</span>',
    lead='From the first meeting to a paid milestone in one system',
    answer='MakeBiz Technologies sets up CRM for management, finance and IT consultants in Dubai on Bitrix24: enquiries and referrals, proposals from templates, projects with milestones, team hours against budget and milestone invoices. Standard setup from AED 10,000, processes for your practice AED 200 per hour, BI reports from AED 300 a month. Prices as of ' + LA_DATE4 + '.',
    cta='Discuss a consulting CRM', vis=V_BOARD,
    chips=[('from AED 10,000', 'setup'), ('AED 200/hr', 'projects and hours'), ('from AED 300/mo', 'BI reports'), ('Partner', 'Bitrix24')],
    alt='CRM for a consulting firm',
    sections=[
        section('What we set up for consulting', '', cards([
            ('Enquiries and referrals', 'Website, LinkedIn, partner or referral as the source'),
            ('Proposals', 'A proposal from a template in the deal, versions and approval'),
            ('Projects by milestone', 'A signed deal becomes a project with milestones'),
            ('Hours and budget', 'Consultants log time, the manager sees an overrun early'),
            ('Milestone invoices', 'An invoice per closed milestone, payment control in the client record'),
            ('Repeat projects', 'A task to go back to the client after the project ends'),
        ], 3)),
        section('Where consulting loses margin', '', cards([
            ('No time tracking', 'The budget ran out but the work goes on'),
            ('A proposal sent and forgotten', 'The client waited for a call and chose another firm'),
            ('The client in a partner inbox', 'The partner leaves with the history'),
            ('No repeat work', 'Nobody goes back to the client after the project'),
        ], 2)),
        section('Plan and reports', '', la2_card(LA4_PLANS + 'task time tracking and task automation come with Professional, invoices and e-signature with Standard. A proposal is built from the deal by template, explained in our ' + LA('/journal/bitrix24-quote-from-deal', 'journal guide') + '. Consultant workload and project margin go into ' + LA('/bi-analitika', 'BI reports') + '. If you run an agency model with retainers, see ' + LA('/bitrix-agency', 'CRM for agencies')), tone='tint'),
        section('Example: a team of 15 consultants', '', la2_card('An illustration, not a case. 3 partners and 12 consultants. Setup AED 10,000. Projects, time tracking and milestone invoices at, say, 15 hours (AED 3,000): AED 13,000 one-off. Licence: Professional AED 731 a month billed annually, BI reports on the Standard plan AED 700 a month.')),
    ],
    table_title='What a consulting CRM costs', table_sub='Our work, the Bitrix24 licence is separate',
    table=la4_tbl([LA2_SETUP, LA2_HOUR('Projects, hours, milestone invoices'), LA2_BI, LA4_INT, LA2_SUP, LA2_LIC]),
    mid=('We show the path from meeting to payment', 'We show the scheme and the price', 'Book a demo'),
    cases=['performia-crm', 'cdek-b2b', 'apartika-crm'],
    faq=[
        ('Does Bitrix24 work for a consulting firm?', 'Yes. The sale runs in a pipeline, the project in tasks with milestones, team hours are logged in tasks, and invoices are built from the deal.'),
        ('How much does a consulting CRM cost in Dubai?', 'Standard setup from AED 10,000, projects and time tracking AED 200 per hour after a survey, BI reports from AED 300 a month. The Bitrix24 licence is separate.'),
        ('Can we see a project budget overrun?', 'Yes, team hours are compared with the milestone budget, and the project manager sees the gap before the milestone closes.'),
        ('Which plan is needed for time tracking?', 'Per bitrix24.ae plans, task time tracking is in Professional, AED 731 a month billed annually.'),
    ],
    form=('Let us discuss your practice CRM', 'Tell us how many consultants you have and how you run projects. We reply within a business day'),
    svc=('CRM for consulting firms', 'Bitrix24 implementation for consulting firms in the UAE', 10000)))

# ---------------------------------------------------------------- 19. Manufacturing
la_page(dict(path='/bitrix-manufacturing', slug='bitrix-manufacturing', crumb='CRM for manufacturers',
    title='CRM for manufacturing companies in the UAE | MakeBiz',
    desc='CRM for manufacturers in the UAE on Bitrix24: RFQs, quotes with specifications, dealers and export, order status, ERP exchange. Setup from AED 10,000.',
    eyebrow='CRM · manufacturing', h1='CRM for a <span>manufacturing company</span>',
    lead='RFQs, quotes, dealers and orders in one system connected to accounting',
    answer='MakeBiz Technologies sets up CRM for manufacturers in the UAE on Bitrix24: requests for quotation, quotes with specifications, samples, orders with production and shipment status, export in AED and USD, and exchange with ERP or accounting. Standard setup from AED 10,000, accounting integration from AED 10,000, processes for your cycle AED 200 per hour. Prices as of ' + LA_DATE4 + '.',
    cta='Discuss a manufacturing CRM', vis=V_SYNC,
    chips=[('from AED 10,000', 'setup'), ('from AED 10,000', 'accounting exchange'), ('AED and USD', 'in one portal'), ('Unilin', 'in our cases')],
    alt='CRM for a manufacturing company',
    sections=[
        section('What we set up for a manufacturer', '', cards([
            ('RFQs', 'Website, email and trade shows, with product and volume'),
            ('Quote with specification', 'Products, client prices and delivery terms'),
            ('Samples and trials', 'Sample sent, feedback, decision'),
            ('Dealers and distributors', 'Partner records, orders and a regional plan'),
            ('Order status', 'Production, shipment and payment in the deal'),
            ('Export', 'Deals in AED and USD, documents from templates'),
        ], 3)),
        section('Where a manufacturer loses orders', '', cards([
            ('An RFQ with no reply', 'The buyer chose the plant that replied first'),
            ('Only the plant knows the status', 'The manager calls production to answer'),
            ('Dealers outside the system', 'Partner orders sit in messengers'),
            ('Prices in different files', 'A quote used an old price list'),
        ], 2)),
        section('Accounting, ERP and field sales', '', la2_card('Stock and cost stay in ERP or accounting, connected by an exchange, as in the ' + LA('/keysy/unilin-crm', 'Unilin case') + ', a flooring manufacturer: regional managers work from phones, data flows into one system with 1C and ERP. Field sales are covered in our ' + LA('/journal/bitrix24-mobile-app-field-sales', 'mobile app guide') + ', two currencies in our news on ' + LA('/news/vyruchka-v-aed-i-usd-v-bitrix24', 'AED and USD') + '. ' + LA4_REST), tone='tint'),
        section('Example: a plant with a dealer network', '', la2_card('An illustration, not a case. 10 sales managers, dealers in the UAE and export. Setup AED 10,000 and accounting exchange from AED 10,000. Specifications, dealers and order statuses at, say, 20 hours (AED 4,000): from AED 24,000 one-off, licence separate.')),
    ],
    table_title='What a manufacturing CRM costs', table_sub='Our work, the Bitrix24 licence is separate',
    table=la4_tbl([LA2_SETUP, LA2_HOUR('Specifications, dealers, order status'), LA4_INT, LA2_BI, LA2_SUP, LA2_LIC]),
    mid=('We show the order path from RFQ to shipment', 'We show the CRM scheme and the price', 'Book a demo'),
    cases=['unilin-crm', 'cdek-b2b', 'performia-crm'],
    faq=[
        ('Does Bitrix24 work for a manufacturing company?', 'Yes. Sales, dealers and orders run in the CRM, stock and cost stay in ERP, connected by an exchange.'),
        ('How much does a manufacturing CRM cost in the UAE?', 'Standard setup from AED 10,000, accounting integration from AED 10,000, processes for your cycle AED 200 per hour after a survey. The Bitrix24 licence is separate.'),
        ('Can we run deals in dollars and dirhams?', 'Yes, one portal holds deals in AED and USD.'),
        ('How do we work with dealers?', 'Dealers are partner companies with orders and a plan. Partner access is scoped in the survey.'),
    ],
    form=('Let us discuss your manufacturing CRM', 'Tell us what you make and how you sell. We reply within a business day'),
    svc=('CRM for manufacturers', 'Bitrix24 implementation for manufacturers in the UAE', 10000)))

# ---------------------------------------------------------------- 20. Solar
la_page(dict(path='/bitrix-solar', slug='bitrix-solar', crumb='CRM for solar companies',
    title='CRM for solar companies in the UAE on Bitrix24 | MakeBiz',
    desc='CRM for solar energy companies in the UAE on Bitrix24: enquiries, site surveys, system quotes, installation, maintenance. Setup from AED 10,000.',
    eyebrow='CRM · solar energy', h1='CRM for a <span>solar company</span>',
    lead='From enquiry and roof survey to installation and maintenance in one system',
    answer='MakeBiz Technologies sets up CRM for solar energy companies in the UAE on Bitrix24: enquiries from homes and businesses via WhatsApp and the website, site surveys, a system quote, contract and staged payments, installation, approvals and connection, and maintenance contracts. Standard setup from AED 10,000, WhatsApp AED 500, project stages AED 200 per hour. Prices as of ' + LA_DATE4 + '.',
    cta='Discuss a solar CRM', vis=V_BOARD,
    chips=[('from AED 10,000', 'setup'), ('AED 500', 'WhatsApp'), ('AED 200/hr', 'project stages'), ('Partner', 'Bitrix24')],
    alt='CRM for a solar company',
    sections=[
        section('What we set up for a solar company', '', cards([
            ('Enquiries in one pipeline', 'Homes and businesses, source and owner'),
            ('Site survey', 'Engineer task, roof photos and bills in the record'),
            ('Quote', 'System size, equipment and price from a template in the deal'),
            ('Project by stage', 'Contract, payments, installation, approvals, connection'),
            ('Crews', 'Installer tasks in the mobile app, photos and sign-off'),
            ('Maintenance', 'Cleaning and inspection contracts with planned visits'),
        ], 3)),
        section('Where a solar company loses projects', '', cards([
            ('A survey with no follow-up', 'The client never got a quote'),
            ('A project stuck at approval', 'Nobody sees the stage or owner'),
            ('A stage payment forgotten', 'The second payment was never chased'),
            ('No repeat sales', 'Nobody offered maintenance'),
        ], 2)),
        section('Plan and field work', '', la2_card(LA4_PLANS + 'a company with crews usually needs Professional for task automation and online booking of surveys, while invoices and e-signature come with Standard. Installers work in the Bitrix24 mobile app, see our ' + LA('/journal/bitrix24-mobile-app-field-sales', 'journal guide') + '. Project stages and maintenance run in ' + LA('/journal/bitrix24-smart-processes', 'smart processes') + ', and first questions on WhatsApp can go to an ' + LA('/ai-agents/rop', 'AI agent')), tone='tint'),
        section('Example: an installation company', '', la2_card('An illustration, not a case. 4 sales managers, 2 survey engineers and 3 crews. Setup AED 10,000, WhatsApp AED 500. Surveys, stages, crews and maintenance at, say, 20 hours (AED 4,000): AED 14,500 one-off. Licence: Professional AED 731 a month billed annually.')),
    ],
    table_title='What a solar company CRM costs', table_sub='Our work, the Bitrix24 licence is separate',
    table=la4_tbl([LA2_SETUP, LA2_HOUR('Surveys, project stages, maintenance'), LA2_WA, ('AI agent on WhatsApp', 'from AED 5,000', 'one-off, maintenance 10% a month'), LA2_SUP, LA2_LIC]),
    mid=('We show the project path from enquiry to connection', 'We show the CRM and the price', 'Book a demo'),
    cases=['apartika-crm', 'unilin-crm', 'cdek-b2b'],
    faq=[
        ('Does Bitrix24 work for a solar company?', 'Yes. The sale runs in a pipeline, the project and maintenance in separate processes, and engineers and crews work in the mobile app.'),
        ('How much does a solar company CRM cost in the UAE?', 'Standard setup from AED 10,000, WhatsApp AED 500, project stages AED 200 per hour after a survey. The Bitrix24 licence is separate, from AED 180 a month.'),
        ('Can we run maintenance contracts?', 'Yes. The contract holds the site, the scope and the schedule; planned visits go to the crew on their own and the renewal opens in advance.'),
        ('Can the quote be built in the CRM?', 'Yes, equipment and work are deal products and the quote uses a template. Engineering design stays in your tool, attached as a file.'),
    ],
    form=('Let us discuss your solar company CRM', 'Tell us how many managers and crews you have and who you sell to. We reply within a business day'),
    svc=('CRM for solar companies', 'Bitrix24 implementation for solar energy companies in the UAE', 10000)))

# ---------------------------------------------------------------- 21. Security systems
la_page(dict(path='/bitrix-security-systems', slug='bitrix-security-systems', crumb='CRM for security systems',
    title='CRM for security system companies in the UAE | MakeBiz',
    desc='CRM for CCTV and access control installers in the UAE on Bitrix24: surveys, quotes, projects, maintenance contracts, service calls. From AED 10,000.',
    eyebrow='CRM · security systems', h1='CRM for <span>security systems</span>',
    lead='Surveys, quotes, installation, maintenance and service calls in one system',
    answer='MakeBiz Technologies sets up CRM for companies that design and install CCTV, access control and alarm systems in the UAE: enquiries from WhatsApp and calls, site surveys, quotes from templates, installation projects by stage, annual maintenance contracts and service calls with a response time. Standard setup from AED 10,000, WhatsApp AED 500, processes AED 200 per hour. Prices as of ' + LA_DATE4 + '.',
    cta='Discuss an installer CRM', vis=V_BOARD,
    chips=[('from AED 10,000', 'setup'), ('AED 500', 'WhatsApp'), ('AED 200/hr', 'projects and calls'), ('Partner', 'Bitrix24')],
    alt='CRM for a security systems company',
    sections=[
        section('What we set up for a security company', '', cards([
            ('Enquiries', 'WhatsApp, website, calls and tenders in one pipeline'),
            ('Survey and quote', 'Engineer task, site photos, a quote from a template'),
            ('Installation project', 'Installation, commissioning and handover'),
            ('Maintenance contracts', 'An annual contract with a visit schedule and early renewal'),
            ('Service calls', 'A repair request with a response time'),
            ('Upsell', 'System expansion and equipment replacement from the site history'),
        ], 3)),
        section('Where a company loses money', '', cards([
            ('A quote sent and forgotten', 'The client waited for a call and chose another contractor'),
            ('A maintenance contract expired', 'The renewal came too late'),
            ('A call with no deadline', 'The technician arrived two days later and the client is unhappy'),
            ('Site history in chats', 'Nobody knows what is installed where'),
        ], 2)),
        section('Plan, calls and data', '', la2_card(LA4_PLANS + 'a company with technicians usually needs Professional with task automation, invoices and e-signature come with Standard. Sites and maintenance contracts run in ' + LA('/journal/bitrix24-smart-processes', 'smart processes') + ', technicians work in the mobile app. Client calls land in the record through telephony, see our news on ' + LA('/news/telefoniya-v-oae-dlya-crm', 'telephony in the UAE') + '. A similar contract-and-visit model is described on ' + LA('/bitrix-facility-management', 'CRM for facility management')), tone='tint'),
        section('Example: installation and maintenance', '', la2_card('An illustration, not a case. 3 sales managers, 2 engineers and 6 technicians, about 80 sites on maintenance. Setup AED 10,000, WhatsApp AED 500. Quotes, projects, contracts and calls at, say, 18 hours (AED 3,600): AED 14,100 one-off. Licence: Professional AED 731 a month billed annually.')),
    ],
    table_title='What a security systems CRM costs', table_sub='Our work, the Bitrix24 licence is separate',
    table=la4_tbl([LA2_SETUP, LA2_HOUR('Quotes, projects, contracts, calls'), LA2_WA, ('Call speech analytics', 'from AED 1,000', 'a month for 5,000 minutes'), LA2_SUP, LA2_LIC]),
    mid=('We show a site path from enquiry to maintenance', 'We show the CRM and the price', 'Book a demo'),
    cases=['cdek-b2b', 'unilin-crm', 'haval-vector'],
    faq=[
        ('Does Bitrix24 work for a security systems installer?', 'Yes. The sale runs in a pipeline, installation and maintenance in separate processes, and technicians get jobs in the mobile app.'),
        ('How much does a CRM for a security systems company cost?', 'Standard setup from AED 10,000, WhatsApp AED 500, processes AED 200 per hour after a survey. The Bitrix24 licence is separate, from AED 180 a month.'),
        ('Can we control the response time on calls?', 'Yes. A call has a deadline under the contract, the job goes to a technician, and the manager sees overdue calls.'),
        ('Can we keep the equipment history of a site?', 'Yes, the site record holds the installed systems, work dates and photos, so it shows what is due for replacement.'),
    ],
    form=('Let us discuss your company CRM', 'Tell us what you install and how many technicians you have. We reply within a business day'),
    svc=('CRM for security systems', 'Bitrix24 implementation for security system installation and maintenance companies in the UAE', 10000)))

UPDATED, UPDATED_ISO = _LA_UPD4

# ================================================================ Wave 5 (23.12.2026), EN
# Sources and prices: see the RU block in landings_ae.py (Google results 23.12.2026, /ceny and /bitrix-licenses on 23.12.2026)
LA_DATE5 = 'December 23, 2026'
_LA_UPD5 = (UPDATED, UPDATED_ISO)
UPDATED, UPDATED_ISO = LA_DATE5, '2026-12-23'

def la5_tbl(rows, extra_note=''):
    return la_tbl(['Work', 'Price', 'Terms'], rows, 'Prices as of ' + LA_DATE5 + ', excluding VAT' + extra_note + '. All prices on the ' + LA('/ceny', 'pricing page'))
LA5_AGENT = ('AI agent on WhatsApp', 'from AED 5,000', 'one-off, maintenance 10% a month')
LA5_SPEECH = ('Call speech analytics', 'from AED 1,000', 'a month for 5,000 minutes')

# ---------------------------------------------------------------- 22. Law firms
la_page(dict(path='/bitrix-law-firms', slug='bitrix-law-firms', crumb='CRM for law firms',
    title='CRM for law firms in Dubai on Bitrix24 | MakeBiz',
    desc='CRM for law firms and legal consultants in Dubai on Bitrix24: enquiries, consultations, matters, documents, deadlines, invoices. Setup from AED 10,000.',
    eyebrow='CRM · law firms', h1='CRM for a <span>law firm</span>',
    lead='Enquiries, matters, documents and invoices in one system with access rights',
    answer='MakeBiz Technologies sets up CRM for law firms and legal consultants in Dubai on Bitrix24: enquiries from the website, WhatsApp and referrals, consultation booking, engagement letter and retainer, matters as a separate process with stages and deadlines, documents from templates, invoices and time tracking. Standard setup from AED 10,000, WhatsApp AED 500, processes for your practice AED 200 per hour. Prices as of ' + LA_DATE5 + '.',
    cta='Discuss a practice CRM', vis=V_BOARD,
    chips=[('from AED 10,000', 'setup'), ('AED 500', 'WhatsApp'), ('AED 200/hr', 'matters and documents'), ('Partner', 'Bitrix24')],
    alt='CRM for a law firm',
    sections=[
        section('What we set up for a law firm', '', cards([
            ('Enquiries', 'Website, WhatsApp, calls and referrals in one queue with the source'),
            ('Consultation', 'Booking a lawyer slot, a reminder to the client, notes in the record'),
            ('Engagement and retainer', 'Engagement letter from the deal, retainer invoice, payment check'),
            ('Matters', 'A separate process with stages, a responsible lawyer and deadlines'),
            ('Documents', 'Letters and powers of attorney from templates'),
            ('Time and invoices', 'Lawyer time on tasks, client invoices by hours or stages'),
        ], 3)),
        section('Where a practice loses clients and money', '', cards([
            ('An enquiry left unanswered', 'A WhatsApp message in the evening, another firm by morning'),
            ('A deadline in one calendar', 'The lawyer is on leave and nobody remembers the matter deadline'),
            ('Hours not recorded', 'Only half the work reached the invoice'),
            ('Everyone sees everything', 'Client matters and documents are open to any employee'),
        ], 2)),
        section('Access, data and deadlines', '', la2_card('Matters run in ' + LA('/journal/bitrix24-smart-processes', 'smart processes') + ' with their own fields and rights: a lawyer sees their matters, a partner sees all. See our news on ' + LA('/news/prava-dostupa-v-crm-kto-chto-vidit', 'access rights') + ' and on ' + LA('/news/pdpl-i-crm-kakie-dannye-ne-sobirat', 'PDPL') + '. The lawyer sets deadlines, the CRM reminds. For a project model, see ' + LA('/bitrix-consulting', 'CRM for consulting firms')), tone='tint'),
        section('Example: a practice with 8 lawyers', '', la2_card('An illustration, not a case. 8 lawyers and about 40 new enquiries a month. Setup AED 10,000, WhatsApp AED 500. Consultations, the matter process, document templates and time tracking at, say, 20 hours (AED 4,000): AED 14,500 one-off. Licence: Professional for 100 users AED 731 a month billed annually.')),
    ],
    table_title='What a law firm CRM costs', table_sub='Our work, the Bitrix24 licence is separate',
    table=la5_tbl([LA2_SETUP, LA2_HOUR('Matters, document templates, time tracking'), LA2_WA, LA4_INT, LA2_SUP, LA2_LIC]),
    mid=('We show how the CRM runs practice matters', 'Tell us about your practice, we show the scheme and the price', 'Book a demo'),
    cases=['performia-crm', 'cdek-b2b', 'apartika-crm'],
    faq=[
        ('Does Bitrix24 work for a law firm?', 'Yes. Enquiries and engagements run in a pipeline, matters in a separate process with deadlines and rights, documents are built from templates.'),
        ('How much does a law firm CRM cost in Dubai?', 'Standard setup from AED 10,000, WhatsApp AED 500, practice processes AED 200 per hour after a survey. The Bitrix24 licence is separate, from AED 180 a month.'),
        ('Can access to matters be restricted?', 'Yes, rights are set by role: a lawyer sees their matters, an assistant only assigned ones, a partner the whole practice.'),
        ('Can we bill by the hour?', 'Yes, lawyer time is recorded on matter tasks, and the client invoice is built from it by hours or by stages.'),
    ],
    form=('Let us discuss your practice CRM', 'Tell us how many lawyers you have and what matters you handle. We reply within a business day'),
    svc=('CRM for law firms', 'Bitrix24 implementation for law firms and legal consultants in Dubai', 10000)))

# ---------------------------------------------------------------- 23. Developers
la_page(dict(path='/bitrix-developers', slug='bitrix-developers', crumb='CRM for developers',
    title='CRM for real estate developers in the UAE: off-plan | MakeBiz',
    desc='CRM for real estate developers in the UAE on Bitrix24: projects and units, reservations, brokers and commissions, payment plans, handover. From AED 10,000.',
    eyebrow='CRM · real estate developers', h1='CRM for a <span>real estate developer</span>',
    lead='Units, reservations, brokers and payment plans in one sales system',
    answer='MakeBiz Technologies sets up CRM for real estate developers in the UAE on Bitrix24: projects, phases and units with statuses, leads from the website, portals and brokers, unit reservation, the sale agreement and buyer payment plan, broker commissions and handover. Standard setup from AED 10,000, sales processes AED 200 per hour, an AI agent on WhatsApp from AED 5,000. Prices as of ' + LA_DATE5 + '.',
    cta='Discuss a developer CRM', vis=V_BOARD,
    chips=[('from AED 10,000', 'setup'), ('AED 200/hr', 'units and payment plans'), ('from AED 5,000', 'AI agent on WhatsApp'), ('Partner', 'Bitrix24')],
    alt='CRM for a real estate developer',
    sections=[
        section('What we set up for a developer', '', cards([
            ('Projects and units', 'Phases, floors, types, price and status: available, reserved, sold'),
            ('Leads', 'Website, portals, WhatsApp and brokers in one queue with the source'),
            ('Reservation', 'A unit is held for a set period, then returns to sale'),
            ('Brokers', 'Partner agencies and commission per sale'),
            ('Payment plan', 'The buyer payment schedule, reminders and payment control'),
            ('Handover', 'Inspection, handover act, transfer to service'),
        ], 3)),
        section('Where a developer loses sales', '', cards([
            ('Inventory in a spreadsheet', 'Two sales managers promise the same unit'),
            ('A broker left waiting', 'No update on the buyer they brought'),
            ('A missed instalment', 'The next payment is late and nobody reminded the buyer'),
            ('A launch without a queue', 'Hundreds of launch-day leads, nobody to sort them'),
        ], 2)),
        section('Brokers, currencies and launches', '', la2_card('Partner agencies work with their own deals, and sales sees who brought each buyer. Agencies should see ' + LA('/bitrix-real-estate', 'Bitrix24 for real estate agencies') + ' and our ' + LA('/journal/dubai-broker-pipeline-off-plan-secondary', 'broker pipeline guide') + '. Payments in AED and USD are covered in our news on ' + LA('/news/vyruchka-v-aed-i-usd-v-bitrix24', 'two currencies') + '. At launch an ' + LA('/ai-agents/rop', 'AI agent') + ' takes the first line on WhatsApp'), tone='tint'),
        section('Example: a 300-unit project', '', la2_card('An illustration, not a case. 8 sales managers, 20 partner agencies. Setup AED 10,000, WhatsApp AED 500, inventory, reservations, payment plans and commissions at, say, 30 hours (AED 6,000): AED 16,500 one-off. Licence: Professional AED 731 a month billed annually.')),
    ],
    table_title='What a developer CRM costs', table_sub='Our work, the Bitrix24 licence is separate',
    table=la5_tbl([LA2_SETUP, LA2_HOUR('Units, reservations, payment plans, brokers'), LA2_WA, LA5_AGENT, LA4_INT, LA2_LIC]),
    mid=('We show inventory and payment plans in the CRM', 'Tell us about your projects, we show the scheme and the price', 'Book a demo'),
    cases=['apartika-crm', 'cdek-b2b', 'performia-crm'],
    faq=[
        ('Does Bitrix24 work for a developer?', 'Yes. Units are kept as a catalogue with statuses, the sale runs in a pipeline, reservations and payment plans in separate processes, and brokers work with their own deals.'),
        ('How much does a developer CRM cost in the UAE?', 'Standard setup from AED 10,000, sales processes AED 200 per hour after a survey, an AI agent from AED 5,000. The Bitrix24 licence is separate, from AED 180 a month.'),
        ('Can we track broker commissions?', 'Yes, each deal has an agency and a rate, and a report shows accrued and paid amounts.'),
        ('How is this different from an agency CRM?', 'An agency sells others\' properties, a developer sells its own inventory with reservations, payment plans and brokers.'),
    ],
    form=('Let us discuss your sales team CRM', 'Tell us how many projects and units are on sale and whether you work with brokers. We reply within a business day'),
    svc=('CRM for real estate developers', 'Bitrix24 implementation for real estate developers in the UAE: units, reservations, brokers, payment plans', 10000)))

# ---------------------------------------------------------------- 24. E-commerce
la_page(dict(path='/bitrix-ecommerce', slug='bitrix-ecommerce', crumb='CRM for e-commerce',
    title='CRM for e-commerce in the UAE on Bitrix24 | MakeBiz',
    desc='CRM for online stores in the UAE on Bitrix24: website and WhatsApp orders, delivery, cash on delivery, returns, repeat sales. Setup from AED 10,000.',
    eyebrow='CRM · e-commerce', h1='CRM for an <span>online store</span>',
    lead='Orders, delivery, cash on delivery and returns in one system',
    answer='MakeBiz Technologies sets up CRM for online stores in the UAE on Bitrix24: orders from the website and WhatsApp, order confirmation, delivery statuses, cash on delivery control, returns and exchanges, a customer base and repeat sales. Standard setup from AED 10,000, WhatsApp AED 500, store connection AED 200 per hour, an AI agent from AED 5,000. Prices as of ' + LA_DATE5 + '.',
    cta='Discuss a store CRM', vis=V_BOARD,
    chips=[('from AED 10,000', 'setup'), ('AED 500', 'WhatsApp'), ('AED 200/hr', 'store connection'), ('Partner', 'Bitrix24')],
    alt='CRM for an online store',
    sections=[
        section('What we set up for an online store', '', cards([
            ('Orders', 'Website and WhatsApp orders land in the CRM with products and amount'),
            ('Confirmation', 'A message to the buyer before dispatch'),
            ('Delivery', 'Courier status in the order, a task when delivery is late'),
            ('Cash on delivery', 'Courier cash is matched to orders, the gap is visible'),
            ('Returns', 'Request, reason, decision and refund'),
            ('Repeat sales', 'Customer segments, reminders and campaigns'),
        ], 3)),
        section('Where a store loses money', '', cards([
            ('A WhatsApp order lost', 'Nobody replied and the order went elsewhere'),
            ('Refused deliveries', 'An unconfirmed order, a wasted courier trip'),
            ('Courier cash not matched', 'Missing cash shows up a month later'),
            ('One-time buyers', 'The customer base is not used and there are no repeat sales'),
        ], 2)),
        section('Store and accounting connection', '', la2_card('Orders come from your platform through a Market app, if one exists, or the API. ' + LA4_REST + '. Accounting exchange is an ' + LA('/bitrix-integrations', 'accounting integration') + '. An ' + LA('/ai-agents/rop', 'AI agent') + ' can answer on WhatsApp about stock and order status. WhatsApp message prices are in our ' + LA('/news/skolko-stoit-whatsapp-business-v-oae', 'news')), tone='tint'),
        section('Example: a store with 3 operators', '', la2_card('An illustration, not a case. 3 operators. Setup AED 10,000, WhatsApp AED 500, store connection, delivery, cash matching and returns at, say, 15 hours (AED 3,000): AED 13,500 one-off. Licence: Standard for 50 users AED 364 a month billed annually.')),
    ],
    table_title='What an online store CRM costs', table_sub='Our work, the Bitrix24 licence is separate',
    table=la5_tbl([LA2_SETUP, LA2_HOUR('Store connection, delivery, returns'), LA2_WA, LA5_AGENT, LA4_INT, LA2_LIC]),
    mid=('We show the order path from WhatsApp to payment', 'Tell us about your store, we show the scheme and the price', 'Book a demo'),
    cases=['cdek-b2b', 'apartika-crm', 'unilin-crm'],
    faq=[
        ('Does Bitrix24 work for an online store?', 'Yes. Orders run as deals with products, delivery statuses and returns in separate stages, and buyers build up a base for repeat sales.'),
        ('How much does an online store CRM cost in the UAE?', 'Standard setup from AED 10,000, WhatsApp AED 500, store connection AED 200 per hour. An AI agent from AED 5,000. The Bitrix24 licence is separate, from AED 180 a month.'),
        ('Can my website be connected?', 'Yes, through a ready Market app for your platform or through the API. A cloud portal needs a Vibe+ plan with REST API.'),
        ('How do we control cash on delivery?', 'Each such order gets a payment status, and matching with the courier shows what has not arrived.'),
    ],
    form=('Let us discuss your store CRM', 'Tell us your store platform and how many orders you get a day. We reply within a business day'),
    svc=('CRM for e-commerce', 'Bitrix24 implementation for online stores in the UAE: orders, delivery, cash on delivery, returns', 10000)))

# ---------------------------------------------------------------- 25. Holiday homes
la_page(dict(path='/bitrix-holiday-homes', slug='bitrix-holiday-homes', crumb='CRM for holiday homes',
    title='CRM for holiday home operators in Dubai | MakeBiz',
    desc='CRM for short-term rental operators in Dubai on Bitrix24: owners, units, bookings, guests on WhatsApp, cleaning, owner reports. Setup from AED 10,000.',
    eyebrow='CRM · short-term rentals', h1='CRM for <span>holiday homes</span>',
    lead='Owners, units, bookings, guests, cleaning and owner reports in one system',
    answer='MakeBiz Technologies sets up CRM for holiday home operators in Dubai on Bitrix24: owner acquisition and management agreements, units with statuses, bookings from your booking system, guests on WhatsApp, cleaning and repairs between stays, and monthly owner reports. Standard setup from AED 10,000, WhatsApp AED 500, processes AED 200 per hour. Prices as of ' + LA_DATE5 + '.',
    cta='Discuss a holiday homes CRM', vis=V_BOARD,
    chips=[('from AED 10,000', 'setup'), ('AED 500', 'WhatsApp'), ('Apartika', '1,000+ properties in one CRM'), ('Partner', 'Bitrix24')],
    alt='CRM for holiday homes',
    sections=[
        section('What we set up for holiday homes', '', cards([
            ('Owners', 'An acquisition pipeline, income estimate and management agreement'),
            ('Units', 'Address, photos, access and status'),
            ('Bookings', 'Check-ins and check-outs from your booking system in the unit record'),
            ('Guests', 'Pre-arrival questions, instructions and reviews on WhatsApp, guest history'),
            ('Cleaning and repairs', 'A cleaner task after check-out, photos, repair requests'),
            ('Owner report', 'Bookings, income and costs per unit'),
        ], 3)),
        section('Where an operator loses money', '', cards([
            ('Cleaning not done', 'The guest arrived before the cleaner and the rating dropped'),
            ('Owners in Excel', 'The monthly report takes a week'),
            ('Guest questions at night', 'A guest writes at 2 am and nobody answers'),
            ('No pipeline for new units', 'Owner enquiries get lost in the inbox'),
        ], 2)),
        section('Bookings, guests and real experience', '', la2_card('Bookings stay in the booking system; the CRM pulls check-ins through its API, if available, and builds tasks around them. A similar system is in the ' + LA('/keysy/apartika-crm', 'Apartika case') + ': over a thousand rental properties in one CRM and an AI agent that qualifies enquiries. An ' + LA('/ai-agents/rop', 'AI agent') + ' can answer guests on WhatsApp, cleaning runs in ' + LA('/journal/bitrix24-smart-processes', 'smart processes') + '. For long-term lettings see ' + LA('/bitrix-property-management', 'property management')), tone='tint'),
        section('Example: an operator with 60 units', '', la2_card('An illustration, not a case. 60 units, 4 guest service staff and cleaning contractors. Setup AED 10,000, WhatsApp AED 500. Units, owners, cleaning and reports at, say, 20 hours (AED 4,000): AED 14,500 one-off, an AI agent for guests from AED 5,000. Licence: Standard AED 364 a month billed annually.')),
    ],
    table_title='What a holiday homes CRM costs', table_sub='Our work, the Bitrix24 licence is separate',
    table=la5_tbl([LA2_SETUP, LA2_HOUR('Units, owners, cleaning, reports'), LA2_WA, LA5_AGENT, LA2_SUP, LA2_LIC]),
    mid=('We show units, bookings and cleaning in one CRM', 'Tell us about your units, we show the scheme and the price', 'Book a demo'),
    cases=['apartika-crm', 'cdek-b2b', 'performia-crm'],
    faq=[
        ('Does the CRM replace the booking system?', 'No, it stays. The CRM runs owners, guests, cleaning and reports and pulls check-ins through the API, if available.'),
        ('How much does a holiday homes CRM cost in Dubai?', 'Standard setup from AED 10,000, WhatsApp AED 500, processes AED 200 per hour after a survey, an AI agent from AED 5,000. The Bitrix24 licence is separate, from AED 180 a month.'),
        ('Can we send reports to owners?', 'Yes, a unit report is built from bookings, income and costs for the month and sent to the owner from a template.'),
        ('How do cleaners and technicians work?', 'Through the Bitrix24 mobile app: they see tasks per unit, mark them done and attach photos.'),
    ],
    form=('Let us discuss a CRM for your units', 'Tell us how many units you run and which booking system you use. We reply within a business day'),
    svc=('CRM for holiday homes', 'Bitrix24 implementation for holiday home operators in Dubai: owners, units, bookings, guests, cleaning', 10000)))

# ---------------------------------------------------------------- 26. Car dealers
la_page(dict(path='/bitrix-car-dealers', slug='bitrix-car-dealers', crumb='CRM for car dealers',
    title='CRM for car dealers in Dubai on Bitrix24 | MakeBiz',
    desc='CRM for car dealers and showrooms in Dubai on Bitrix24: leads, test drives, trade-in, finance, call monitoring. Setup from AED 10,000.',
    eyebrow='CRM · car dealers', h1='CRM for a <span>car dealer</span>',
    lead='Leads, test drives, trade-in and finance in one pipeline, every call checked',
    answer='MakeBiz Technologies sets up CRM for car dealers and showrooms in Dubai on Bitrix24: leads from the website, portals, calls and WhatsApp, test drive booking, pipelines for new and used cars, trade-in, finance and insurance, handover and service. Standard setup from AED 10,000, WhatsApp AED 500, speech analytics from AED 1,000 a month. Prices as of ' + LA_DATE5 + '.',
    cta='Discuss a dealer CRM', vis=V_BOARD,
    chips=[('from AED 10,000', 'setup'), ('AED 500', 'WhatsApp'), ('HAVAL', '300,000+ call minutes a month'), ('Partner', 'Bitrix24')],
    alt='CRM for a car dealer',
    sections=[
        section('What we set up for a car dealer', '', cards([
            ('Leads', 'Website, portals, calls and WhatsApp in one queue'),
            ('Test drive', 'Booking, a reminder, a follow-up task'),
            ('Pipelines', 'New, used, trade-in, corporate'),
            ('Finance', 'Bank and insurer stages, documents in the record'),
            ('Handover and service', 'After handover the client moves to service'),
            ('Call monitoring', 'Every call is scored against the script, ' + LA('/ai-agents/zvonki', 'speech analytics')),
        ], 3)),
        section('Where a dealer loses buyers', '', cards([
            ('A reply a day later', 'The buyer is already at the showroom next door'),
            ('A test drive with no call', 'No next contact after the drive'),
            ('Trade-in on the side', 'The valuation lives outside the deal'),
            ('Nobody listens to calls', 'A handful checked out of hundreds'),
        ], 2)),
        section('Call monitoring across a dealer network', '', la2_card('In the ' + LA('/keysy/haval-vector', 'HAVAL case') + ' speech analytics checks over 300,000 minutes of dealership calls a month against 40+ criteria, and weak calls go to a senior manager. The project is in Russia; the approach works for a UAE dealer too. Calls reach the record through telephony, see our news on ' + LA('/news/telefoniya-v-oae-dlya-crm', 'UAE telephony') + '. For rentals see ' + LA('/bitrix-car-rental', 'CRM for car rental')), tone='tint'),
        section('Example: a showroom with 10 sales staff', '', la2_card('An illustration, not a case. 10 sales staff. Setup AED 10,000, WhatsApp AED 500, test drives, trade-in and finance at, say, 15 hours (AED 3,000): AED 13,500 one-off. Speech analytics AED 1,000 a month. Licence: Professional AED 731 a month billed annually.')),
    ],
    table_title='What a car dealer CRM costs', table_sub='Our work, the Bitrix24 licence is separate',
    table=la5_tbl([LA2_SETUP, LA2_HOUR('Test drive, trade-in, finance'), LA2_WA, LA5_SPEECH, LA2_SUP, LA2_LIC]),
    mid=('We review the buyer path in your showroom', 'Show us how a lead goes from the call to handover and we tell you where buyers are lost', 'Book a review'),
    cases=['haval-vector', 'apartika-crm', 'cdek-b2b'],
    faq=[
        ('Does Bitrix24 work for a car dealer?', 'Yes. Leads, test drives, trade-in and finance are set up with pipelines and fields, calls and chats are saved in the deal, service runs in a separate pipeline.'),
        ('How much does a car dealer CRM cost in Dubai?', 'Standard setup from AED 10,000, WhatsApp AED 500, custom work AED 200 per hour. Speech analytics from AED 1,000 a month. The Bitrix24 licence is separate, from AED 180 a month.'),
        ('Can we run several showrooms?', 'Yes, each showroom has its own pipeline and management sees all.'),
        ('How do we check sales calls?', 'Speech analytics scores every call against your script and shows the weak ones, as in the HAVAL network.'),
    ],
    form=('Let us discuss a CRM for your showroom', 'Tell us how many sales staff you have and where leads come from. We reply within a business day'),
    svc=('CRM for car dealers', 'Bitrix24 implementation for car dealers and showrooms in Dubai', 10000)))

UPDATED, UPDATED_ISO = _LA_UPD5
