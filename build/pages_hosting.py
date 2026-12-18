"""Home + shared hosting family. Copy is pulled verbatim by line number from data/narr/<page>.txt."""
from core import Src, esc, price_span, tok, CHAT, SALES_TEL, ORIG, local_img
from icons import ic
from components import *  # noqa

H2H_WEB = [('HosterDaddy', '/assets/img/img-assets/h2h-comparisons/hosterdaddy.svg'), ('Host Gator', '/assets/img/img-assets/h2h-comparisons/hostgator.png'),
           ('Blue Host', '/assets/img/img-assets/h2h-comparisons/bluehost.png'), ('Godaddy', '/assets/img/img-assets/h2h-comparisons/godaddy.png'),
           ('Bigrock', '/assets/img/img-assets/h2h-comparisons/bigrock.png')]
H2H_RES = [('HosterDaddy', '/assets/img/img-assets/h2h-comparisons/hosterdaddy.svg'), ('Host Gator', '/assets/img/img-assets/h2h-comparisons/hostgator.png'),
           ('Blue Host', '/assets/img/img-assets/h2h-comparisons/bluehost.png'), ('BigRock', '/assets/img/img-assets/h2h-comparisons/bigrock.png'),
           ('Reseller Club', '/assets/img/img-assets/h2h-comparisons/resellerclub.png')]
TLDS = ['.com', '.com.co', '.net', '.org', '.biz', '.pw', '.in', '.co.in', '.uk', '.in.net', '.asia', '.co.uk', '.xyz', '.us', '.ru', '.eu']


def domain_search(label='Search'):
    opts = ''.join(f'<option value="{t}">{t}</option>' for t in TLDS)
    return (f'<form class="dsearch" data-domain method="post" action="{ORIG}/backstage/cart.php?a=add&domain=register&currency=1">'
            f'<label class="vh" for="sld">Domain name</label><input id="sld" type="text" name="sld" placeholder="www. Domain Name" required>'
            f'<label class="vh" for="tld">Extension</label><select id="tld" name="tld" class="btn btn--ghost btn--s" style="padding:0 12px">{opts}</select>'
            f'<button class="btn" type="submit" name="submit" value="Search">{ic("globe")}<span>{label}</span></button></form>')


def home():
    s = Src('home')
    hero = f'''<section class="hh">
<div class="hh__plane hh__sky"></div>
<div class="hh__plane hh__map" data-depth="0.12"><div class="map">{map_svg()}</div></div>
<div class="wrap hh__in">
<div class="hh__copy">
<p class="hh__eyebrow">{ic('sparkle')}{s(1)}</p>
<h1>{s(2)} <em>{s(3)}</em></h1>
<p class="lead">{s(4)} {s(8)} {s(9)}</p>
<ul class="ticks">{''.join(f'<li>{ic("check")}<span>{s(n)}</span></li>' for n in (5, 6, 7))}</ul>
<p class="hh__price"><span>{s(10)}</span> {s(11)}<span>/mo</span></p>
<div class="hero__ctas">{btn(s(13), '#plans', '', 'arrow')}{btn(s(14), CHAT, 'btn--ghost', 'refresh')}</div>
</div>
<div class="hh__stage" aria-hidden="true">
<div class="vis__glow" data-depth="0.2"></div>
<div class="rk" data-depth="0.4"><div class="rk__top"></div>{''.join(f'<div class="rk__u" style="--i:{i}"><i></i><i></i><i></i><b></b></div>' for i in range(6))}<div class="rk__shadow"></div></div>
<div class="chip chip--0" data-depth="0.8">{ic('lock')}<span>Free SSL</span></div>
<div class="chip chip--1" data-depth="1.05">{ic('shield')}<span>AntiDDOS</span></div>
<div class="chip chip--2" data-depth="0.9">{ic('gauge')}<span>99.95% Uptime</span></div>
<div class="hh__card" data-depth="1.3"><p>Pro · 3 Years at</p><p>{price_span(tok('home', 58) if False else PARSED['home']['cards'][1]['cycles'][-1]['final'])}<small> /mo</small></p><div class="bar"><i></i></div><p style="margin-top:8px">Free Domain · Free SSL · cPanel</p></div>
</div>
</div>
<div class="hh__stats"><div class="wrap"><ul>{''.join(f'<li>{ic(i)}{s(n)}</li>' for i, n in [('people', 16), ('sparkle', 17), ('star', 18), ('shield', 19), ('server', 20)])}</ul></div></div>
</section>'''
    sol_items = [(270, '/web-hosting/', 'cloud'), (273, '/windows-vps/', 'server'), (276, '/reseller-hosting/', 'people'), (279, '/colocation/', 'box'),
                 (282, '/application-hosting/', 'code'), (285, '/docker/', 'cube'), (288, '/application-hosting/', 'cart'), (291, '/dedicated-servers/', 'cpu'),
                 (295, '/application-hosting/', 'bolt'), (298, '/domain-names/', 'globe'), (301, '/windows-vps/', 'server'), (304, '/ssl/', 'lock')]
    sol = ''.join(
        f'<a href="{u}">{ic(i)}<h3>{s(n)}</h3><p>{" ".join(s(k) for k in range(n + 1, (294 if n == 291 else n + 2)))}</p><span class="lnk">View Plans {ic("arrow")}</span></a>'
        for n, u, i in sol_items)
    body = [
        hero,
        plans('home', s(21), 'Buy now and renew at the discounted price!', tags={'Pro': 'Free Domain', 'Pro+': 'Free Domain'}, featured=1,
              flags_list=['France', 'United States', 'India', 'Singapore']),
        compare_table('home', 0, 'Compare Unlimited Web Hosting Plans', visible=16),
        call_band(),
        section(head2(s(269)) + f'<div class="sol">{sol}</div>', 'sec--sol'),
        priority(),
        ratings(),
        awards(),
        dc_map(),
        partners(),
        split(s(314), [s(315)], f'<div class="zz__m"><img src="/assets/img/img-assets/migration1.svg" alt="" onerror="this.remove()"></div>',
              ctas=btn('Talk To A Specialist', CHAT, '', 'chat'), tone='tint'),
        section(f'''<div class="split"><div class="split__t"><h2>{s(317)}</h2><p>{s(318)}</p>
<p style="margin-top:28px;font-weight:600;color:var(--ink)">{s(320)}</p>{domain_search()}
<div class="tlds">{''.join(f'<span>{t} <s>{s(a)}</s> <b>{s(b)}</b></span>' for t, a, b in [('.com', 339, 340), ('.in', 342, 343), ('.org', 345, 346)])}</div></div>
<div class="split__m"><div class="yt"><iframe src="https://www.youtube-nocookie.com/embed/gyNdaRvbWYU" title="Web Hosting Vs Domain Name" loading="lazy" allow="accelerometer; encrypted-media; picture-in-picture" allowfullscreen></iframe></div></div></div>''', 'sec--domain'),
        reviews(),
        cta_band(s(383), '', None, 'View Plans', '/web-hosting/'),
        h2h('home', 1, H2H_WEB, s(386)),
        call_band(),
        faq('home'),
        tabs_text([(s(452), s.lines(453, 456)), (s(457), s.lines(458, 460)), (s(461), s.lines(462, 463)), (s(464), s.lines(465, 467))]),
        support(),
    ]
    assert len(body) == 19, len(body)
    # Hostinger-style flow: hero -> (rating bar, section bar) -> product chooser -> plans -> compare -> promise ->
    # migration -> network -> social proof -> domains -> head-to-head -> FAQ -> long-form -> final CTA -> support.
    # Content is unchanged; only the order moves. The second, duplicate call band is dropped (phone now lives in the top bar).
    body = [body[i] for i in (0, 4, 1, 2, 3, 5, 10, 8, 12, 6, 7, 9, 11, 14, 16, 17, 13, 18)]
    return ('Highest Rated Web Hosting Company - Web Hosting Company',
            'Buy domain names, SSD hosting, Managed WordPress, VPS, Dedicated with award-winning 24/7 support. Get web hosting from HosterDaddy and grow your business online.',
            '\n'.join(body))


def web_hosting():
    s = Src('web-hosting')
    body = [
        hero(s, [2, 3], [4, 5], bullets=(9, 10, 11, 12, 13), ctas=[btn('View Plans', '#plans', '', 'arrow'), btn('Talk To A Specialist', CHAT, 'btn--ghost', 'chat')],
             kind='web', badge=s(1)),
        plans('web-hosting', s(14), tags={'Pro': 'Free Domain', 'Pro+': 'Free Domain'}, featured=1, flags_list=['France', 'United States', 'India', 'Singapore']),
        compare_table('web-hosting', 0, s(199), visible=16),
        litespeed(s, 236),
        call_band(),
        priority(),
        ratings(),
        awards(),
        dc_map(),
        partners(),
        h2h('web-hosting', 1, H2H_WEB, s(285)),
        zigzag([('/assets/img/img-assets/domain-name-register-for-free.svg', s(307), [s(308)]),
                ('/assets/img/img-assets/migration1.svg', s(310), [s(311), s(312)])]),
        features(s.pairs(315, 334), s(313), s(314), icons=['lock', 'sparkle', 'disk', 'mail', 'gear', 'bolt', 'clock', 'code', 'globe', 'shield']),
        moneyback(s, 341, 342, 340),
        reviews(),
        cta_band(s(380), s(381), price_span(tok('web-hosting', 240)), 'GET STARTED', '#plans'),
        addons_cards([(s(386), price_span('0.4'), '', s(389)), (s(391), price_span('3'), '', s(394)), (s(396), price_span('25'), s(398), s(399)),
                      (s(401), price_span('15'), s(403), s(404)), (s(406), price_span('15'), s(408), s(409))], s(385)),
        faq('web-hosting'),
        support(s(411), s(412), s(413)),
    ]
    return ('Unlimited Web Hosting Plans - Cheap cPanel Hosting | HosterDaddy', s.raw(5), '\n'.join(body))


def reseller():
    s = Src('reseller-hosting')
    lines = s.L
    def find(t, start=1):
        for i in range(start - 1, len(lines)):
            if lines[i].replace('#2 ', '').replace('#3 ', '') == t.replace('#2 ', '').replace('#3 ', ''):
                return i + 1
        raise KeyError(t)
    ls = find('#2 LiteSpeed Web Server + LiteMage Cachefor Wordpress & Magento')
    h2 = find('#2 Complete comparison with competitors')
    why = find('#2 Why Choose HosterDaddy Reseller Hosting?')
    gs = find('#2 Get Started with HosterDaddy')
    ez = find('Easy way to start your web hosting business today!')
    rb = find('Reseller Backup', ez)
    fm = find('Fully Managed', rb + 1)
    ra = find('Resell Addons', fm + 1)
    wh = find('WHM', ra + 1)
    sup = find('#3 Get Easy Solutions 24/7')
    mig = find('Free Migration', h2 + 10)
    ssl = find('Free SSL Certificate', mig + 2)
    dom = find('Free Domain Reseller', ssl + 2)
    body = [
        hero(s, [1], [2], bullets=(6, 7, 8, 9, 10), ctas=[btn('View Plans', '#plans', '', 'arrow'), btn('Talk To A Specialist', CHAT, 'btn--ghost', 'chat')], kind='reseller'),
        plans('reseller-hosting', s(11), featured=1, flags_list=['France', 'United States', 'India', 'Singapore']),
        compare_table('reseller-hosting', 0, 'Compare Our Best Reseller Hosting Plans', visible=16),
        litespeed(s, ls),
        priority(),
        ratings(),
        awards(),
        dc_map(),
        partners(),
        h2h('reseller-hosting', 1, H2H_RES, s(h2), s(h2 + 1)),
        zigzag([('/assets/img/img-assets/migration1.svg', s(mig), [s(mig + 1), s(mig + 2)]),
                ('/assets/img/img-assets/free-ssl1.svg', s(ssl), [s(ssl + 1)]),
                ('/assets/img/img-assets/free-domain1.svg', s(dom), [s(dom + 1)])]),
        features(s.pairs(why + 2, why + 23), s(why), s(why + 1), icons=['globe', 'people', 'disk', 'gear', 'server', 'bolt', 'sparkle', 'pin', 'shield', 'mail', 'code']),
        moneyback(s, gs + 2, gs + 3),
        cta_band(s(ez), s(ez + 1), None, 'GET STARTED', '#plans'),
        zigzag([('/assets/img/img-assets/reseller-hosting/backup-and-restore.png', s(rb), [s(rb + 1), s(rb + 2)]),
                ('/assets/img/img-assets/reseller-hosting/managed-reseller-hosting.png', s(fm), [s(fm + 1)]),
                ('/assets/img/img-assets/reseller-hosting/make-more-profit.png', s(ra), [s(ra + 1)]),
                ('/assets/img/img-assets/reseller-hosting/whm-your-reseller-cockpit.png', s(wh), [s(wh + 1), s(wh + 2)])]),
        reviews(),
        faq('reseller-hosting'),
        support(s(sup), s(sup + 1), s(sup + 2)),
    ]
    return ('Whitelabled Unlimited Reseller Hosting | HosterDaddy', s.raw(2), '\n'.join(body))
