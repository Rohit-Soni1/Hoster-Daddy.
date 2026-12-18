"""Company, legal and support pages."""
import re
from core import Src, esc, price_span, tok, rich, CHAT, SALES_TEL, SALES_TEL2, EMAIL, ORIG, CLIENT, KB
from icons import ic
from components import *  # noqa
from pages_hosting2 import pagehero

DONT = ['Child Porn', 'Spam', 'Scam & Exploits', 'Viruses & Malware', 'Violence', 'Racial / Religious Intolerance']


def dont_accept():
    return section(head2('Things We Don’t Accept', 'We have some strict guidelines to follow for the projects we host.') +
                   '<div class="dont">' + ''.join(f'<span>{ic("x")}{d}</span>' for d in DONT) + '</div>', 'sec--dont')


def legal_nav(active):
    items = [('/company/privacy-policy/', 'Privacy Policy'), ('/company/refund-policy/', 'Refund Policy'), ('/company/tos/', 'Terms of Service'),
             ('/company/affiliate-terms-and-conditions/', 'Affiliate Terms and Conditions'), (ORIG + '/company/unlimited-hosting-policy.php', 'Unlimited Hosting Policy')]
    return '<nav class="seg seg--tabs legalnav" aria-label="Policies">' + ''.join(
        f'<a href="{u}" role="tab" aria-selected="{"true" if t == active else "false"}">{t}</a>' for u, t in items) + '</nav>'


def prose_from(s, a, b):
    """Turn verbatim lines into headings / paragraphs / lists by shape."""
    out, lst = [], []
    def flush():
        if lst:
            out.append('<ul>' + ''.join(f'<li>{x}</li>' for x in lst) + '</ul>')
            lst.clear()
    for n in range(a, b + 1):
        raw = s.raw(n).strip()
        if not raw or raw.startswith('[IMG') or raw == 'Back to Affiliates':
            continue
        nxt = s.raw(n + 1).strip() if n < len(s.L) else ''
        is_head = (len(raw) < 70 and not raw.endswith(('.', ';', ',')) and (raw.endswith(':') or len(nxt) > 70 or raw[0].isupper() and len(raw.split()) <= 6)
                   and not raw.startswith('✓'))
        if is_head and len(nxt) > 0 and len(raw) < 70 and (len(nxt) > len(raw) or raw.endswith(':')):
            flush()
            out.append(f'<h2>{s(n).rstrip(":")}</h2>')
        elif len(raw) < 140 and (len(nxt) < 200 or lst) and not raw.endswith(':') and (lst or (n > a and len(s.raw(n - 1).strip()) < 220 and s.raw(n - 1).strip().endswith(':'))):
            lst.append(s(n).lstrip('✓ '))
        else:
            flush()
            out.append(f'<p>{s(n)}</p>')
    flush()
    return ''.join(out)


def legal(page, active):
    s = Src(page)
    start = next(i for i in range(1, len(s.L) + 1) if s.raw(i).startswith('#1'))
    end = len(s.L)
    for t in ('Things We Don’t Accept', 'Back to Affiliates'):
        try:
            end = min(end, s.find(t, start) - 1)
        except KeyError:
            pass
    body = [f'<section class="pagehero"><div class="wrap">{legal_nav(active)}<h1 style="margin-top:28px">{s(start)}</h1></div></section>',
            section(f'<div class="prose legal">{prose_from(s, start + 1, end)}</div>', 'sec--legal'),
            dont_accept() if page != 'company_affiliate-terms-and-conditions' else '', support()]
    return (s.raw(start)[3:] + ' - HosterDaddy Private Limited', s.raw(start + 1)[:150], '\n'.join(body))


def privacy():
    return legal('company_privacy-policy', 'Privacy Policy')


def refund():
    return legal('company_refund-policy', 'Refund Policy')


def tos():
    return legal('company_tos', 'Terms of Service')


def aff_terms():
    return legal('company_affiliate-terms-and-conditions', 'Affiliate Terms and Conditions')


def about():
    s = Src('company_about-us')
    hist, cult = s.find('Our history'), s.find('Culture at HosterDaddy')
    mis, wwd, core = s.find('Mission'), s.find('What We Do?'), s.find('Our 7 core values')
    why, team, word = s.find('Why go with HosterDaddy?'), s.find('Our Support Team'), s.find('Our Word')
    reach, car = s.find('Reach us by email or chat.'), s.find('Careers at HosterDaddy')
    groups = []
    i = why + 1
    while i < team:
        t = s(i); j = i + 1; items = []
        while j < team and len(s.raw(j)) > 40:
            items.append(s(j)); j += 1
        groups.append((t, items)); i = j
    words = [(s(word + 2 + 3 * k), s(word + 3 + 3 * k)) for k in range(5)]
    body = [
        f'''<section class="hh" style="min-height:auto"><div class="hh__plane hh__sky"></div><div class="hh__plane hh__map" data-depth="0.12"><div class="map">{map_svg()}</div></div>
<div class="wrap hh__in" style="grid-template-columns:1fr"><div class="hh__copy"><p class="hh__eyebrow">{ic('sparkle')}Since 1st Jan, 2014</p><h1 style="max-width:16ch">{s(1)}</h1><p class="lead">{s(2)}</p></div></div>
<div class="hh__stats"><div class="wrap"><ul>{''.join(f'<li>{ic(a)}{b}</li>' for a, b in [('people', '9000+ Happy Customers'), ('sparkle', 'Founded 2014'), ('star', 'Highest Rated Web Host'), ('shield', '100% Independent'), ('server', 'Tier-3 and Tier-4 Datacenter')])}</ul></div></div></section>''',
        split(s(hist), [s(hist + 1), s(hist + 2)], f'<div class="card"><h3>{s(mis)}</h3><p>{s(mis + 1)}</p></div>'),
        split(s(cult), [s(cult + 1), s(cult + 2)], f'<div class="card"><h3>{s(wwd)}</h3><p>{s(wwd + 1)}</p><p style="margin-top:10px">{s(wwd + 2)}</p><p style="margin-top:10px">{s(wwd + 3)}</p><p style="margin-top:10px">{s(wwd + 4)}</p></div>', rev=True, tone='tint'),
        numbered([(s(k), '') for k in range(core + 1, core + 8)], s(core)),
        section(head2(s(why)) + '<div class="grid" style="--min:280px">' + ''.join(
            f'<div class="card"><h3>{t}</h3><ul class="chk chk--tight">' + ''.join(f'<li>{ic("check")}<span>{x}</span></li>' for x in it) + '</ul></div>' for t, it in groups) + '</div>', 'sec--why', '', 'tint'),
        split(s(team), [s(team + 1), s(team + 2)], f'<div class="zz__m"><img src="{s.img(reach - 1)[1]}" alt=""></div>'),
        numbered(words, s(word), tone='tint'),
        split(s(reach), [s(reach + 1)], '', ctas=btn('Contact Us', '/company/contact/', '', 'chat')),
        partners(),
        awards(short=False),
        cta_band(s(car), s(car + 1), None, s(car + 2), '/company/careers/'),
        reviews(),
        dont_accept(),
    ]
    return ('About HosterDaddy', s.raw(2), '\n'.join(body))


def clients():
    s = Src('company_clients')
    logos = ''.join(f'<li><img src="{s.img(n)[1]}" alt="{esc(s.img(n)[0])}" title="{esc(s.img(n)[0])}" loading="lazy"></li>' for n in range(1, len(s.L) + 1) if 'client-logo' in s.raw(n))
    body = [pagehero(s(1), s(2)), section(head2(s(3)) + f'<ul class="logos">{logos}</ul>'), reviews(), ratings(), support()]
    return ('Our Clients | HosterDaddy', s.raw(2), '\n'.join(body))


def reviews_page():
    s = Src('company_reviews')
    st = s.find('HosterDaddy Customer Testimonials & Feedback')
    cards, n = [], st + 1
    while n <= len(s.L):
        name = s(n)
        if n + 1 <= len(s.L) and s.raw(n + 1).startswith('[IMG'):
            org, n2 = '', n + 1
        else:
            org, n2 = s(n + 1), n + 2
        texts, m = [], n2 + 1
        while m <= len(s.L) and (len(s.raw(m)) > 45 or s.raw(m) in ('Love this service.',)) and not (m + 1 <= len(s.L) and s.raw(m + 1).startswith('[IMG')):
            texts.append(s(m)); m += 1
        cards.append(f'<figure class="rv"><div class="stars">{"".join(ic("star", "ic st on") for _ in range(5))}</div><blockquote>{"<br>".join(texts)}</blockquote>'
                     f'<figcaption><span><b>{name}</b><small>{org}</small></span></figcaption></figure>')
        n = m
    body = [pagehero('HosterDaddy Customer Testimonials & Feedback', 'Highest Rated Web Hosting Company'), ratings(),
            section(f'<div class="rvgrid">{"".join(cards)}</div>'), support()]
    return ('Reviews | HosterDaddy', 'Customer testimonials & feedback', '\n'.join(body))


def contact():
    s = Src('company_contact')
    blocks = [('Sales', [s(6), s(7)], s(8), ('Open Sales Ticket', ORIG + '/backstage/submitticket.php?step=2&deptid=1'), 'cart'),
              ('Technical Support', [], s(12), ('Open Support Ticket', ORIG + '/backstage/submitticket.php?step=2&deptid=3'), 'wrench'),
              (s(15), [], s(16), ('Open Billing Ticket', ORIG + '/backstage/submitticket.php?step=2&deptid=2'), 'key'),
              ('Abuse Complaint', [], s(20), ('Open Support Ticket', ORIG + '/backstage/submitticket.php?step=2&deptid=4'), 'shield')]
    cards = ''.join(f'''<div class="card">{ic(i, "ic ft-i__ic")}<h3>{t}</h3>{''.join(f'<p><a href="tel:{re.sub(r"[^0-9+]", "", p.split("(")[0])}">{p}</a></p>' for p in phones)}
<p><a href="mailto:{em}">{em}</a></p><div class="hero__ctas" style="margin-top:16px">{btn(tk[0], tk[1], 'btn--tint btn--s')}{btn('Live Chat', CHAT, 'btn--ghost btn--s', 'chat')}</div></div>''' for t, phones, em, tk, i in blocks)
    offices = ''.join(f'<div class="card"><span class="pill">{s(a)}</span><h3 style="margin-top:12px">{s(a + 1)}</h3><p>{s(a + 2)}<br>{s(a + 3)}<br>{s(a + 4)}</p>' + (f'<p style="margin-top:8px"><a href="tel:{re.sub(r"[^0-9+]", "", s.raw(a + 5))}">{s(a + 5)}</a></p>' if s.raw(a + 5).startswith('+') else '') + '</div>'
                      for a in (23, 29, 35))
    body = [pagehero(f'{s(1)} {s(2)} {s(3)} {s(4)}', ''), section(f'<div class="grid" style="--min:250px">{cards}</div>', 'sec--contact'),
            section(head2(s(22)) + f'<div class="grid" style="--min:260px">{offices}</div>', 'sec--off', '', 'tint'),
            section('<div class="grid" style="--min:220px">' + ''.join(f'<a class="card" href="{u}"><h3>{t}</h3><span class="lnk">Visit {ic("arrow")}</span></a>' for t, u in [('Forum', 'https://discord.hosterdaddy.com'), ('Blog', 'https://www.hosterdaddy.com/blog/'), ('Knowledge Base', KB)]) + '</div>'),
            reviews(), ratings()]
    return ('Contact Us | HosterDaddy', "We're available 24 hours a day, 7 days a week & 365 days a year.", '\n'.join(body))


def careers():
    s = Src('company_careers')
    jobs = []
    for start in (s.find('Technical Support Executive'), s.find('Digital Marketing Executive'), s.find('Techno Sales Executive')):
        n = start + 1; html = ''
        while n <= len(s.L) and not s.raw(n).endswith('Executive'):
            r = s.raw(n)
            if r in ('Responsibilities', 'Desired Skills and Experience', 'Compensation & Benefits'):
                html += f'</ul><p class="eyebrow" style="margin:18px 0 6px">{r}</p><ul class="chk chk--tight">'
            elif r.startswith('To apply'):
                html += f'</ul><p style="margin-top:16px"><b>{s(n)}</b></p><ul>'
            else:
                html += f'<li>{ic("check")}<span>{s(n)}</span></li>'
            n += 1
        jobs.append((s(start), '<ul>' + html + '</ul>'))
    tb = tabs_text([(t, []) for t, _ in jobs])
    body = [pagehero(s(1), s(2)),
            section('<div class="ttabs" data-tabs><div class="seg seg--tabs" role="tablist">' + ''.join(f'<button role="tab" aria-selected="{"true" if i == 0 else "false"}" data-tab="{i}">{t}</button>' for i, (t, _) in enumerate(jobs)) +
                    '<div class="ttabs__p">' + ''.join(f'<div class="tabp prose" data-pane="{i}"{"" if i == 0 else " hidden"}><h3>{t}</h3>{h}{btn("Apply via email", "mailto:careers@hosterdaddy.com", "", "mail")}</div>' for i, (t, h) in enumerate(jobs)) + '</div></div>'),
            support()]
    return ('Careers at HosterDaddy', s.raw(2), '\n'.join(body))


def datacenters():
    s = Src('company_datacenter-network')
    dcs = []
    for code in ('France [RBX]', 'Germany [LIM]', 'India [MUM]', 'USA [VIN]'):
        a = s.find(code, 18)
        img = s.img(a - 1)[1]
        items = []
        n = a + 2
        while n <= len(s.L) and not s.raw(n).startswith('[IMG') and s.raw(n) != 'Not Sure Which Location To Select?':
            items.append(s(n)); n += 1
        dcs.append(f'''<div class="dccard"><div class="photo"><img src="{img}" alt="Datacenter in {esc(code)}" loading="lazy"></div><div><h3>{s(a)}</h3><p class="eyebrow" style="margin:6px 0 10px">{s(a + 1)}</p>
<ul class="chk chk--tight">{''.join(f'<li>{ic("check")}<span>{x}</span></li>' for x in items)}</ul></div></div>''')
    ns = s.find('Not Sure Which Location To Select?')
    ex = s.find('Your Complete Server Expert')
    body = [pagehero(s(1), s(2)), dc_map(),
            section(head2(s(3)) + '<div class="tlds" style="margin:0 0 28px">' + ''.join(f'<span>{s(i)}</span>' for i in range(10, 18)) + f'</div><div class="dcs">{"".join(dcs)}</div>', 'sec--dcs'),
            expert_band(s(ns), s(ns + 1), s(ex), [s(i) for i in range(ex + 2, ex + 8)]),
            ratings()]
    return ('Our Datacenters and Network | HosterDaddy', s.raw(2), '\n'.join(body))


def ddos():
    s = Src('company_ddos-protection')
    layers = ''.join(f'<div class="layer"><span>{s(a)}</span><b>{s(a + 2)}</b><small>{s(a + 3)}</small></div>' for a in range(12, 37, 4))
    pa = s.find('Protection Against')
    dp = s.find('DDOS Protection', pa)
    waf = s.find('Web Application Firewall')
    body = [
        hero(s, [1], [2], ctas=[btn(s(3), '/dedicated-servers/', '', 'arrow'), btn('Talk To A Specialist', CHAT, 'btn--ghost', 'chat')], kind='ddos',
             bullets=['Layer 1–7 protection', 'Permanent mitigation option', 'Web Application Firewall']),
        zigzag([('shield', s(5), [s(6), s(7)]), (s.img(11)[1], s(8), [s(9), s(10)])]),
        section(head2('OSI layers we protect', '', 'center') + f'<div class="layers">{layers}</div>', 'sec--layers', '', 'dark'),
        checklist(s.lines(pa + 1, dp - 1), s(pa), cols=3),
        split(s(dp), [s(dp + 1)], f'<div class="zz__m"><img src="{s.img(dp + 4)[1]}" alt=""></div>', tone='tint'),
        zigzag([(s.img(dp + 6)[1], s(dp + 2), [s(dp + 3), s(dp + 5)]),
                (s.img(dp + 12)[1], '', [s(dp + 7), s(dp + 8)], '<ul class="chk chk--tight">' + ''.join(f'<li>{ic("check")}<span>{s(i)}</span></li>' for i in range(dp + 9, dp + 12)) + '</ul>'),
                ('bolt', s(dp + 13), [s(dp + 14), s(dp + 15), s(dp + 16)]),
                (s.img(waf + 1)[1], s(waf), [s(waf + 2), s(waf + 3), s(waf + 4)])]),
        reviews(), ratings(), support()]
    return ('DDOS Protection - up to 480gbps/s | HosterDaddy', s.raw(2), '\n'.join(body))


def events():
    s = Src('company_events')
    ev = [(s(26), s(27)), (s(28), s(29))]
    sprites = ''.join(f'<li><img src="/assets/img/img-assets/events/hd-events-logo-sprite-{k}.png" alt="Sponsored events" loading="lazy"></li>' for k in ('one', 'two', 'three'))
    body = [pagehero(s(1), s(2)), section(f'<p class="lead" style="max-width:70ch">{s(3)}</p>'),
            section('<div class="grid" style="--min:280px">' + ''.join(f'<div class="card">{ic("sparkle", "ic ft-i__ic")}<h3>{a}</h3><p>{b}</p></div>' for a, b in ev) + '</div>'),
            section(f'<ul class="logos logos--wide">{sprites}</ul>'), support()]
    return ('Sponsored Events | HosterDaddy', s.raw(2), '\n'.join(body))


AFF_COLS = [('HosterDaddy', 'hosterdaddy.svg'), ('BigRock', 'bigrock.png'), ('HostGator', 'hostgator.png'), ('GoDaddy', 'godaddy.png'), ('Bluehost', 'bluehost.png')]


def affiliates():
    s = Src('company_affiliates')
    P = lambda i: price_span(tok('company_affiliates', i))
    pay = ''.join(f'<li><span><b>{s(a)}</b><small>{s(a + 1)}</small></span>{s(a + 2)}</li>' for a in (8, 12, 15, 18, 21, 24, 27))
    rates = ''.join(f'<div class="card" style="text-align:center"><p class="ctb__p" style="color:var(--accent)!important">{s(a)}</p><h3>{s(a + 1)}</h3><p>{s(a + 2)}</p></div>' for a in (31, 34, 37))
    tst = ''.join(f'<figure class="rv"><blockquote>{s(a)}</blockquote><figcaption><span><b>{s(a + 1)}</b><small>{s(a + 2)}</small></span></figcaption></figure>' for a in (43, 46, 49, 52, 55))
    why = s.find('Why Promote HosterDaddy Affiliate Program?')
    hdr = ''.join(f'<th scope="col"><img src="/assets/img/img-assets/h2h-comparisons/{f}" alt="{n}" height="26"></th>' for n, f in AFF_COLS)
    yes, no = '<span class="yes">' + ic('check') + '</span>', '<span class="no">' + ic('x') + '</span>'
    rows = [('Registration Fees', ['Free'] * 5), ('Sign Up Bonus', [P(30), no, no, no, no]), ('Commission per sale', ['50%', '25%', 'As per the sale', '30%', '20%']),
            ('Cookie Duration', ['365 Days', '60 Days', '60 Days', '45 Days', '60 Days']), ('Payout Criteria', ['Min ' + P(40), 'Min ' + P(41), 'Min ' + P(42), 'Min ' + P(43), 'Min 2 referrals for the payment.']),
            ('Duration for Commission Approval (From date of client purchase)', ['After 30 days', 'After 60 days', 'After 90 days', 'After 60 days', 'After 55 days']),
            ('Payout Options', ['Bank Transfer / PayPal', 'PayPal', 'PayPal', 'PayPal', 'PayPal']), ('Affiliate Expert Advice', [yes, no, no, no, no])]
    table = '<div class="ct"><div class="ct__scroll"><table class="ctab"><thead><tr><th></th>' + hdr + '</tr></thead><tbody>' + ''.join(
        f'<tr><th scope="row">{r}</th>' + ''.join(f'<td>{v}</td>' for v in vals) + '</tr>' for r, vals in rows) + '</tbody></table></div></div>'
    hp = s.find('How to Promote HosterDaddy?')
    se = s.find('Steps to Earn Money Online?')
    eb = s.find('Eye Catching Banners', se)
    lrn = s.find('Learn')
    body = [
        f'''<section class="hero hero--co"><div class="wrap hero__in"><div class="hero__copy"><h1>{s(1)}</h1><p class="lead">{s(2)}</p>
<div class="hero__ctas">{btn(s(3), 'https://www.hosterdaddy.com/backstage/affiliates.php', '', 'arrow')}{btn('Login Here', CLIENT, 'btn--ghost', 'user')}</div><p class="hero__note">{s(4)}</p>
<p class="hero__price"><span>{s(5)}</span> <b>{s(6)}</b></p></div>
<div class="hero__vis"><div class="card"><p class="eyebrow">{s(7)}</p><ul class="payouts">{pay}</ul></div></div></div></section>''',
        section(head2(s(30), '', 'center') + f'<div class="grid" style="--min:240px">{rates}</div><p class="plans__note">{s(40)}<br>{s(41)}</p>', 'sec--rates'),
        section(head2(s(42)) + f'<div class="rvs" data-rvs>{tst}</div>', 'sec--rv', '', 'tint'),
        features([(s(why + 4 + 2 * k), s(why + 5 + 2 * k)) for k in range(6)], s(why), ' '.join(s(why + k) for k in (1, 2, 3)), icons=['check', 'sparkle', 'trophy', 'clock', 'refresh', 'eye']),
        section(head2(s(s.find('Top Web Hosting Affiliate Program Comparison')), '', 'center') + table, 'sec--compare', '', 'tint'),
        checklist(s.lines(hp + 4, se - 1), s(hp), f'{s(hp + 1)} {s(hp + 2)} {s(hp + 3)}', cols=2),
        numbered([(s(se + 1 + 2 * k), s(se + 2 + 2 * k)) for k in range(3)], s(se), tone='tint'),
        split(s(eb), [s(eb + 1), s(eb + 2), f'<small>{s(eb + 4)}</small>'], '', ctas=btn(s(eb + 3), '/company/banners/', '', 'arrow')),
        features(s.pairs(lrn + 4, lrn + 11), f'{s(lrn)} {s(lrn + 1)} {s(lrn + 2)}', icons=['code', 'sparkle', 'chat', 'people'], layout='list', tone='tint'),
        faq_text(s, s.find('FAQ') + 1),
        support(),
    ]
    return ('Affiliate Program - Earn Money With HosterDaddy', s.raw(2), '\n'.join(body))


def faq_text(s, a):
    """FAQ from verbatim lines: question lines end with '?'."""
    items, cur = [], None
    for n in range(a, len(s.L) + 1):
        r = s.raw(n).strip()
        if not r or r.startswith('View more') or 'Highest Rated' in r:
            continue
        if r.endswith('?'):
            cur = [s(n), []]; items.append(cur)
        elif cur:
            cur[1].append(s(n))
    out = ''.join(f'<details class="fq{" more" if i >= 8 else ""}"><summary>{q}{ic("down")}</summary><div class="fq__a">{"".join(f"<p>{p}</p>" for p in a_)}</div></details>' for i, (q, a_) in enumerate(items))
    tog = f'<button class="btn btn--ghost btn--s" data-more>{ic("down")}<span data-l="View Less">View more</span></button>' if len(items) > 8 else ''
    return section(f'<div class="fqs"><div class="fqs__h"><h2>FAQ</h2></div><div class="fqs__l ct--fold" data-fold>{out}{tog}</div></div>', 'sec--faq')


def banners():
    s = Src('company_banners')
    groups, n = [], 6
    while n <= len(s.L):
        r = s.raw(n)
        if re.match(r'^\d+x\d+ ', r):
            imgs = []
            m = n + 1
            while m <= len(s.L) and s.raw(m).startswith('[IMG'):
                imgs.append(s.img(m)[1]); m += 1
            groups.append((s(n), imgs)); n = m
        else:
            n += 1
    g = ''.join(f'<div class="card"><h3>{t}</h3><div class="bnr">' + ''.join(f'<a href="{u}" download><img src="{u}" alt="HosterDaddy affiliate banner {t}" loading="lazy"></a>' for u in imgs) + '</div></div>' for t, imgs in groups)
    body = [pagehero(s(1), f'{s(2)} {s(3)}'), section(f'<p class="lead">{s(4)}</p><div class="hero__ctas">{btn(s(5), "/company/affiliates/", "btn--ghost", "arrow")}</div>'),
            section(f'<div class="grid" style="--min:320px">{g}</div>'), support()]
    return ('Affiliate Banners | HosterDaddy', s.raw(2), '\n'.join(body))


def sitemap():
    from layout import MENU, FOOT
    cols = []
    for label, _, groups in MENU:
        links = [(h, t) for _, ls in groups for h, t, *_ in ls]
        cols.append((label, links))
    cols += [(h, links) for h, links in FOOT if h in ('Company', 'Support')]
    html = ''.join(f'<div class="card"><h3>{esc(h)}</h3><ul>' + ''.join(f'<li><a href="{u}">{esc(t)}</a></li>' for u, t in links) + '</ul></div>' for h, links in cols)
    body = [pagehero('Sitemap', 'Every page on HosterDaddy.'), section(f'<div class="grid" style="--min:240px">{html}</div>')]
    return ('Sitemap | HosterDaddy', 'Sitemap', '\n'.join(body))


ROUTES = {
    'company/about-us/index.html': about,
    'company/clients/index.html': clients,
    'company/reviews/index.html': reviews_page,
    'company/contact/index.html': contact,
    'company/careers/index.html': careers,
    'company/datacenter-network/index.html': datacenters,
    'company/ddos-protection/index.html': ddos,
    'company/events/index.html': events,
    'company/affiliates/index.html': affiliates,
    'company/affiliate-terms-and-conditions/index.html': aff_terms,
    'company/banners/index.html': banners,
    'company/privacy-policy/index.html': privacy,
    'company/refund-policy/index.html': refund,
    'company/tos/index.html': tos,
    'site-map/index.html': sitemap,
}
