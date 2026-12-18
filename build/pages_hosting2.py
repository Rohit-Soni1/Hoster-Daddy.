"""Domains, SSL, VPN, voice & game servers, offers, utility pages."""
from core import Src, esc, price_span, tok, CHAT, SALES_TEL, ORIG, CLIENT
from icons import ic
from components import *  # noqa
from pages_hosting import domain_search


def _tld_chips(s, rows):
    return '<div class="tlds">' + ''.join(f'<span>{s(t)} <s>{s(a)}</s> <b>{s(b)}</b></span>' for t, a, b in rows) + '</div>'


def domains():
    s = Src('domain-names')
    st = s.find('Get Your Business Online in 3 Easy Steps')
    perks = s.find('Perks of Owning a Domain')
    have = s.find("Already have the perfect domain name? That's great!")
    sup = s.find('We are Always Here if You Need Us!')
    free = s.find('Register your Free Domain with PRO and PRO+ plan')
    hero_html = f'''<section class="hero hero--domain"><div class="wrap hero__in">
<div class="hero__copy"><h1>{s(1)}</h1><p class="lead">{s(3)}</p><div style="margin-top:28px">{domain_search()}</div>
{_tld_chips(s, [(21, 22, 23), (24, 25, 26), (27, 28, 29)])}
<div class="hero__ctas">{btn(s(2), '#pricing', 'btn--ghost', 'arrow')}</div></div>
<div class="hero__vis">{visual('domain')}</div></div></section>'''
    cards = ''.join(f'<div class="card"><span class="pill">{s(a)}</span><p style="margin-top:12px">{s(a + 1)}</p><p style="margin-top:12px"><b>{s(a + 2)}</b></p>'
                    f'<ul class="chk chk--tight"><li>{ic("check")}<span>{s(a + 3)}</span></li><li>{ic("check")}<span>{s(a + 4)}</span></li></ul></div>'
                    for a in (free + 2, free + 8, free + 14))
    body = [
        hero_html,
        section(head2(s(free), s(free + 1), 'center') + f'<div class="grid" style="--min:280px">{cards}</div>', 'sec--tld'),
        numbered(s.pairs(st + 1, st + 6), s(st), tone='tint'),
        cta_band(s(st + 7) + ' ' + s(st + 8), '', None, s(st + 9), '/web-hosting/'),
        compare_table('domain-names', 0, s(s.find('Domain Names – Register, Renew & Transfer!')), s(s.find('Domain Names – Register, Renew & Transfer!') + 1), visible=12, sid='pricing'),
        features(s.pairs(perks + 1, perks + 12), s(perks), icons=['trophy', 'eye', 'gauge', 'sparkle', 'shield', 'mail']),
        split(s(have), [s(have + 1)], f'<div class="card"><h3>{s(have + 3)}</h3><p>{s(have + 4)}</p><p style="margin-top:10px">{s(have + 5)}</p><p style="margin-top:10px">{s(have + 6)}</p></div>',
              ctas=btn(s(have + 2), ORIG + '/backstage/cart.php?a=add&domain=transfer&currency=1', '', 'refresh'), tone='tint'),
        support(s(sup), s(sup + 1), s(sup + 2)),
        cta_band(s(s.find('Register your Free Domain With Pro & Pro+ plan')), '', None, 'GET STARTED', '/web-hosting/'),
        faq('domain-names'),
    ]
    return ('Domain Names - Register, Renew & Transfer | HosterDaddy', s.raw(3), '\n'.join(body))


def ssl():
    s = Src('ssl')
    rs = s.find('Reasons Why SSL is Essential for Any Website')
    cs = s.find('Choose an SSL certificate for your site')
    wi = s.find('Why Do We Insist on Having an SSL?')
    sup = s.find('We are Always Here if You Need Us!')
    pk = s.find('Perk Up Your Sale With SSL')
    hy = s.find('Host Your Website with Free SSL Certificate')
    body = [
        hero(s, [1], [2], ctas=[btn('View SSL Plans', '#plans', '', 'arrow'), btn('Talk To A Specialist', CHAT, 'btn--ghost', 'chat')], kind='ssl',
             bullets=['Comodo / Sectigo / GeoTrust', '256-bit Encryption', 'Site Seal']),
        plans('ssl', 'SSL Certificates', featured=1),
        features(s.pairs(rs + 1, rs + 12), s(rs), icons=['lock', 'trophy', 'gauge', 'cart', 'shield', 'check'], tone='tint'),
        compare_table('ssl', 0, s(s.find('Complete SSL Plans & Feature Details')), visible=20),
        split(s(cs + 2), [s(cs + 3)], f'<div class="zz__m"><img src="{s.img(cs + 4)[1]}" alt=""></div>', eyebrow=s(cs), ctas=btn(s(cs + 1), '#plans', '', 'lock')),
        features([(s(wi + 3 + 3 * i), s(wi + 4 + 3 * i)) for i in range(6)], s(wi), s(wi + 1), icons=['trophy', 'shield', 'cart', 'gauge', 'sparkle', 'check'], tone='tint'),
        support(s(sup), s(sup + 1), s(sup + 2)),
        split(s(pk), [s(pk + 1)], f'<div class="zz__m"><img src="{s.img(pk + 2)[1]}" alt=""></div>', rev=True),
        reviews(),
        ratings(),
        cta_band(s(hy), '', price_span(tok('ssl', 73)), 'GET STARTED', '/web-hosting/'),
        faq('ssl'),
    ]
    return ('SSL Certificates - Comodo, GeoTrust, Sectigo | HosterDaddy', s.raw(2), '\n'.join(body))


def _game_like(page, kind, title, desc_idx=3):
    s = Src(page)
    ben = next(i for i in range(1, len(s.L)) if s.raw(i).startswith('#2 Benefits of'))
    bw = s.find('BUILD YOUR WEBSITE TODAY')
    dv = s.find('Dedicated VPS Server Plans')
    sup = s.find('We are Always Here if You Need Us!')
    tr = s.find('Try Our cPanel Reseller Hosting at just')
    plans_title = next(s(i) for i in range(6, 20) if s.raw(i).startswith('#2'))
    nben = (bw - ben - 1) // 3
    body = [
        hero(s, [1], [2, 3], ctas=[btn(s(4), '#plans', '', 'arrow'), btn('Talk To A Specialist', CHAT, 'btn--ghost', 'chat')], kind=kind),
        plans(page, plans_title, featured=1),
        features([(s(ben + 2 + 3 * i), s(ben + 3 + 3 * i)) for i in range(nben)], s(ben), icons=['bolt', 'shield', 'gear', 'clock'], layout='list', tone='tint'),
        cta_band(s(bw), s(bw + 1), None, s(bw + 2), '/web-hosting/'),
        split(s(dv), [s(dv + 1), s(dv + 2), s(dv + 3)], '<div class="zz__m zz__m--ic">' + ic('server') + '</div>', ctas=btn(s(dv + 4), '/linux-vps/', '', 'arrow')),
        support(s(sup), s(sup + 1), s(sup + 2)),
        reviews(),
        cta_band(s(tr), '', price_span(tok(page, __import__('re').search(r'⟦(\d+)⟧', s.raw(tr + 1)).group(1))), 'GET STARTED', '/reseller-hosting/'),
        ratings(),
    ]
    return (title, s.raw(desc_idx), '\n'.join(body))


def teamspeak():
    return _game_like('teamspeak-servers', 'ts', 'TeamSpeak 3 Servers - 100% DDOS Protected | HosterDaddy')


def minecraft():
    return _game_like('games_minecraft', 'mc', 'Minecraft Servers - 100% DDOS Protection | HosterDaddy')


def vpn():
    s = Src('vpn')
    ben = s.find('Benefits of Using VPN')
    bw = s.find('BUILD YOUR WEBSITE TODAY')
    ph = s.find('You keep all your secrets on the phone - secure them with HosterDaddy VPN')
    sf = s.find('VPN Security Features')
    sup = s.find('We are Always Here if You Need Us!')
    tr = s.find('Try Our cPanel Reseller Hosting at just')
    body = [
        hero(s, [1], [2, 3], ctas=[btn(s(4), '#plans', '', 'arrow'), btn('Talk To A Specialist', CHAT, 'btn--ghost', 'chat')], kind='vpn'),
        zigzag([('key', s(6), [s(7), s(8), s(9)], btn('CONTACT SALES', CHAT, 'btn--tint btn--s')), ('lock', s(11), [s(12), s(13), s(14)], btn('CONTACT SALES', CHAT, 'btn--tint btn--s'))]),
        plans('vpn', s(16), featured=2),
        features([(s(ben + 2 + 3 * i), s(ben + 3 + 3 * i)) for i in range(4)], s(ben), icons=['globe', 'bolt', 'eye', 'key'], layout='list', tone='tint'),
        cta_band(s(bw), s(bw + 1), None, s(bw + 2), '/web-hosting/'),
        split(s(ph), [s(ph + 1), s(ph + 2), s(ph + 3)], '<div class="zz__m zz__m--ic">' + ic('phone') + '</div>', ctas=btn('CONTACT SALES', CHAT, '', 'chat')),
        split(s(sf), [s(sf + 1), s(sf + 2), s(sf + 3), s(sf + 4)], '<div class="zz__m zz__m--ic">' + ic('shield') + '</div>', ctas=btn(s(sf + 5), '#plans', '', 'arrow'), rev=True, tone='dark'),
        support(s(sup), s(sup + 1), s(sup + 2)),
        reviews(),
        cta_band(s(tr), '', price_span(tok('vpn', 33)), 'GET STARTED', '/reseller-hosting/'),
        ratings(),
    ]
    return ('Anonymous VPN - No Logs, AES-256 | HosterDaddy', s.raw(3), '\n'.join(body))


def offers():
    s = Src('offers')
    links = ['/web-hosting/', '/reseller-hosting/', '/windows-vps/', '/linux-vps/', '/application-hosting/', '/dedicated-servers/']
    cards = []
    i = s.find('Unlimited Hosting')
    for k, u in enumerate(links):
        name, t1, t2, t3, desc, pct = s(i), s(i + 1), s(i + 2), s(i + 3), s(i + 4), s(i + 5)
        cards.append(f'''<article class="pc"><header class="pc__h"><h3>{name}</h3><span class="pc__tag">{pct}% OFF</span></header>
<div class="tlds" style="margin:0">{''.join(f'<span>{x}</span>' for x in (t1, t2, t3))}</div><p style="color:var(--ink-2)">{desc}</p>
<p class="pc__dur">{s(i + 7)}</p><a class="btn btn--full btn--tint" href="{u}">{s(i + 8)}</a></article>''')
        i += 9
    body = [
        f'''<section class="hh" style="min-height:auto"><div class="hh__plane hh__sky"></div><div class="wrap hh__in" style="grid-template-columns:1fr">
<div class="hh__copy" style="text-align:center;margin:auto"><p class="hh__eyebrow">{ic('sparkle')}{s(1)} {s(2)}</p>
<h1 style="max-width:none;margin:auto">{s(3)} <em>{s(4)}</em> {s(5)}</h1><p class="lead" style="margin:22px auto 0">{s(7)} · {s(8)}</p>
<div class="hero__ctas" style="justify-content:center">{btn(s(9), '#offers', '', 'arrow')}</div></div></div></section>''',
        section(f'<div class="plans plans--3">{"".join(cards)}</div>', 'sec--plans', 'offers'),
        section(f'<div class="ctb"><div><h2>HosterDaddy Coupon Code Partners</h2><p>Browse our all-time discount coupons and codes before you make a purchase.</p></div>{btn("Grab coupons", "/offers/coupon-code-partners.php", "", "arrow")}</div>', 'sec--cta', '', 'tint'),
        support(),
    ]
    return ('Promotional Offers | HosterDaddy', 'Summer sale is on', '\n'.join(body))


def coupons():
    s = Src('offers_coupon')
    logos = ''.join(f'<li><img src="{s.img(n)[1]}" alt="{esc(s.img(n)[0])}"></li>' for n in range(4, 8))
    body = [pagehero(s(1), s(3)), section(f'<ul class="logos">{logos}</ul>'), support()]
    return ('HosterDaddy Coupon Code Partners', s.raw(3), '\n'.join(body))


def control_panels():
    s = Src('control-panels')
    a = s.find('Virtualizor')
    b = s.find('SolusVM')
    c = s.find('Multicraft')
    def card(i, end, status, url):
        feats = [s(k) for k in range(i, end) if k > s.find('Features:', i)]
        st = f'<span class="pc__tag" style="background:#FBEAEA;color:#8F1D1D">{status}</span>' if status else ''
        cta = btn('Login', url, 'btn--full') if url else ''
        return (f'<article class="pc"><header class="pc__h"><h3>{s(i)}</h3>{st}</header><p class="eyebrow" style="margin:0">{s(i + 1)}</p><p style="color:var(--ink-2)">{s(i + 2)}</p>{cta}'
                f'<ul class="pc__f">' + ''.join(f'<li>{ic("check")}<span>{f}</span></li>' for f in feats) + '</ul></article>')
    body = [pagehero(s(2), s(1)),
            section(f'<div class="plans plans--3">{card(a, b, "", CLIENT)}{card(b, c, s(b + 3), "")}{card(c, len(s.L) + 1, s(c + 3), "")}</div>', 'sec--plans'),
            support()]
    return ('Control Panels | HosterDaddy', s.raw(1), '\n'.join(body))


def ip_page():
    s = Src('ip')
    body = [f'''<section class="e404"><div class="wrap"><p class="eyebrow">{s(3)}</p><b id="myip" style="font-size:clamp(2.6rem,9vw,5.5rem)">…</b>
<p class="lead" style="margin:22px auto 0">{s(4)}</p><p style="margin:14px auto 0;max-width:60ch;color:var(--ink-2)">{s(5)}</p>
<div class="hero__ctas" style="justify-content:center">{btn('HosterDaddy Homepage', '/', '', 'arrow')}</div></div></section>
<script>fetch('https://api.ipify.org?format=json').then(r=>r.json()).then(d=>{{document.getElementById('myip').textContent=d.ip}}).catch(()=>{{document.getElementById('myip').textContent='Unavailable'}})</script>''',
            quicklinks()]
    return ('IP Address Lookup | HosterDaddy', s.raw(4), '\n'.join(body))


def quicklinks():
    items = [('/web-hosting/', 'Web Hosting', 'cloud'), ('/reseller-hosting/', 'Reseller Hosting', 'people'), ('/vps/', 'VPS Hosting', 'server'), ('/application-hosting/', 'Application Hosting', 'code')]
    return section('<div class="sol">' + ''.join(f'<a href="{u}" style="grid-column:auto">{ic(i)}<h3>{t}</h3><span class="lnk">Read More {ic("arrow")}</span></a>' for u, t, i in items) + '</div>')


def not_found():
    s = Src('cloud-hosting')
    body = [f'''<section class="e404"><div class="wrap"><b>{s(1)}</b><h1 style="font-size:var(--t-2xl);margin-top:12px">{s(2)}</h1>
<p class="lead" style="margin:16px auto 0">{s(3)}</p><div class="hero__ctas" style="justify-content:center">{btn(s(5), '/', '', 'arrow')}</div></div></section>''', quicklinks()]
    return ('Page Not Found | HosterDaddy', s.raw(3), '\n'.join(body))


def pagehero(title, lead='', eyebrow=''):
    eb = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ''
    return f'<section class="pagehero"><div class="wrap">{eb}<h1>{title}</h1>{"<p class=lead>" + lead + "</p>" if lead else ""}</div></section>'


ROUTES = {
    'domain-names/index.html': domains,
    'ssl/index.html': ssl,
    'vpn/index.html': vpn,
    'teamspeak-servers/index.html': teamspeak,
    'games/minecraft/index.html': minecraft,
    'offers/index.html': offers,
    'offers/coupon-code-partners/index.html': coupons,
    'control-panels/index.html': control_panels,
    'ip/index.html': ip_page,
    '404.html': not_found,
    'cloud-hosting/index.html': not_found,
    'cloud-servers/index.html': not_found,
}
