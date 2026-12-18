"""Page sections. Every string of copy comes from the original page via Src lines,
parsed.json (plans, tables, FAQs) or is the original's shared wording."""
import json
import re
from core import (esc, price_span, PARSED, CLIENT, CHAT, SALES_TEL, SALES_TEL2, EMAIL, ORIG, href, local_img, rich)
from icons import ic

# ---------------------------------------------------------------- basics

def btn(label, url, kind='', icon=None, attrs=''):
    i = ic(icon) if icon else ''
    return f'<a class="btn {kind}" href="{url}" {attrs}>{i}<span>{label}</span></a>'


def section(body, cls='', sid='', tone=''):
    a = f' id="{sid}"' if sid else ''
    t = f' data-tone="{tone}"' if tone else ''
    return f'<section class="sec {cls}"{a}{t}><div class="wrap">{body}</div></section>'


def head2(title, lead='', align='', eyebrow=''):
    eb = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ''
    ld = f'<p class="lead">{lead}</p>' if lead else ''
    return f'<div class="sh {align}">{eb}<h2>{title}</h2>{ld}</div>'


def flags(names):
    m = {'France': 'france', 'United States': 'usa', 'USA': 'usa', 'India': 'india', 'Singapore': 'singapore', 'Germany': 'germany',
         'Netherlands': 'netherlands', 'Canada': 'canada', 'Finland': 'finland', 'United Kingdom': 'uk', 'UK': 'uk'}
    return ('<div class="flags"><span>Our Server Locations</span>' + ''.join(
        f'<img src="/assets/img/images/countries/{m[n]}.png" alt="{n}" title="{n}" width="28" height="18">' for n in names) + '</div>')


# ---------------------------------------------------------------- heroes

def visual(kind):
    """Layered, code-drawn hero visual. Planes carry data-depth for parallax."""
    chips = {
        'web': [('lock', 'Free SSL'), ('shield', 'AntiDDOS'), ('gauge', 'LiteSpeed')],
        'reseller': [('people', 'White label'), ('gear', 'cPanel / WHM'), ('refresh', 'Free migration')],
        'app': [('code', 'WordPress'), ('bolt', 'LiteMage cache'), ('lock', 'Free SSL')],
        'vps': [('cpu', 'KVM'), ('disk', 'NVMe SSD'), ('shield', 'AntiDDOS')],
        'win': [('server', 'Windows RDP'), ('disk', 'NVMe SSD'), ('shield', 'AntiDDOS')],
        'cpanel': [('gear', 'cPanel/WHM'), ('cpu', 'KVM'), ('refresh', 'Free migration')],
        'ded': [('cpu', 'Bare metal'), ('globe', '9 countries'), ('bolt', '1 GBPS')],
        'colo': [('box', '1U · 2U · 4U'), ('bolt', 'Redundant power'), ('shield', 'Secure')],
        'docker': [('cube', 'Docker'), ('gear', 'Fully managed'), ('cloud', 'Droplets')],
        'domain': [('globe', '.com .in .net'), ('key', 'Transfer'), ('refresh', 'Renew')],
        'ssl': [('lock', '256-bit'), ('shield', 'Site seal'), ('check', 'Validated')],
        'vpn': [('key', 'AES-256'), ('eye', 'No logs'), ('globe', 'Locations')],
        'ts': [('mic', 'TS3'), ('shield', 'AntiDDOS'), ('bolt', 'Low ping')],
        'mc': [('cube', 'Minecraft'), ('shield', 'AntiDDOS'), ('bolt', 'Instant')],
        'ddos': [('shield', 'Mitigation'), ('gauge', 'Always on'), ('bolt', 'Filtered')],
        'co': [('sparkle', 'Since 2014'), ('people', 'Real people'), ('trophy', 'Awards')],
    }.get(kind, [('server', 'Hosting'), ('lock', 'SSL'), ('shield', 'Secure')])
    racks = ''.join(f'<div class="rk__u" style="--i:{i}"><i></i><i></i><i></i><b></b></div>' for i in range(5))
    ch = ''.join(f'<div class="chip chip--{i}" data-depth="{0.5 + i * 0.25}">{ic(a)}<span>{esc(b)}</span></div>' for i, (a, b) in enumerate(chips))
    return f'''<div class="vis vis--{kind}" aria-hidden="true">
<div class="vis__glow" data-depth="0.15"></div>
<div class="vis__grid" data-depth="0.25"></div>
<div class="rk" data-depth="0.45"><div class="rk__top"></div>{racks}<div class="rk__shadow"></div></div>
{ch}
</div>'''


def hero(src, title_lines, lead_lines=(), bullets=(), price=None, price_label='', ctas=(), kind='web', badge=None, note=None):
    t = ' '.join(src(n) if isinstance(n, int) else n for n in title_lines)
    ld = ''.join(f'<p class="lead">{src(n) if isinstance(n, int) else n}</p>' for n in lead_lines)
    bl = ''.join(f'<li>{ic("check")}<span>{src(n) if isinstance(n, int) else n}</span></li>' for n in bullets)
    pr = f'<p class="hero__price"><span>{price_label}</span> <b>{price}</b><small>/mo</small></p>' if price else ''
    bd = f'<p class="hero__badge">{badge}</p>' if badge else ''
    nt = f'<p class="hero__note">{note}</p>' if note else ''
    cs = ''.join(ctas)
    return f'''<section class="hero hero--{kind}"><div class="wrap hero__in">
<div class="hero__copy">{bd}<h1>{t}</h1>{ld}{('<ul class="ticks">' + bl + '</ul>') if bl else ''}{pr}<div class="hero__ctas">{cs}</div>{nt}</div>
<div class="hero__vis">{visual(kind)}</div>
</div></section>'''


def trust_strip(items):
    return '<div class="tstrip"><div class="wrap tstrip__in">' + ''.join(f'<span>{ic("check")}{x}</span>' for x in items) + '</div></div>'


# ---------------------------------------------------------------- plans

# Payment methods shown right under every set of plans (same image as the footer, from hosterdaddy.com).
PAY = ('<div class="paystrip"><p class="paystrip__h">Payment Methods</p><div class="paystrip__img">'
       '<img src="/assets/img/images/footer/payment-methods.png" alt="Payment Methods: Visa, Mastercard, UPI, Perfect Money, PayPal and cryptocurrencies" '
       'width="2302" height="338" loading="lazy"></div></div>')

# Reassurance row under every pricing heading (Hostinger pattern). Claims taken verbatim from HosterDaddy's own hero copy.
ASSURE = ('<ul class="assure">' + ''.join(f'<li>{ic(i)}<span>{t}</span></li>' for i, t in
          [('shield', '30-Day Money-Back Guarantee'), ('chat', '24/7 Priority Support'), ('lock', 'Free SSL with all plans')]) + '</ul>')

CYC_ORDER = ['monthly', 'quarterly', 'semiannually', 'annually', 'biennially', 'triennially']
CYC_LABEL = {'monthly': 'Monthly', 'quarterly': '3 Months', 'semiannually': '6 Months', 'annually': '1 Year', 'biennially': '2 Years', 'triennially': '3 Years'}


def _cyc_default(card):
    m = re.search(r'billingcycle=(\w+)', card.get('btn', ['', ''])[1] or '')
    return m.group(1) if m else 'monthly'


def feat_html(f):
    t = esc(f['t'])
    if f.get('mark'):
        t = t.replace(esc(f['mark']), f'<b>{esc(f["mark"])}</b>', 1)
    neg = f['t'].startswith('No ') or f['t'].startswith('Not ')
    extra = ''
    if 'stars' in f:
        extra = '<span class="stars" aria-label="%d of 5">' % f['stars'] + ''.join(
            ic('star', 'ic st' + (' on' if i < f['stars'] else '')) for i in range(5)) + '</span>'
    if f.get('link'):
        extra += f' <a class="demo" href="{esc(f["link"][1])}" target="_blank" rel="nofollow noopener">{esc(f["link"][0])}</a>'
    if f.get('lock'):
        extra += ic('lock', 'ic ic--s ok')
    return f'<li class="{"neg" if neg else ""}">{ic("x" if neg else "check")}<span>{t}{extra}</span></li>'


def plans(page, title='', lead='', tags=None, featured=None, flags_list=None, note=None, sid='plans', cols=None):
    cards = PARSED[page]['cards']
    tags = tags or {}
    has_cycles = any(c.get('cycles') for c in cards)
    cycles = []
    if has_cycles:
        cycles = [c for c in CYC_ORDER if any(r['cycle'] == c for cd in cards for r in cd.get('cycles', []))]
        default = _cyc_default(cards[0])
    out = []
    for i, c in enumerate(cards):
        feat = featured == i
        tag = tags.get(c['name']) or (c.get('note') or [None])[0]
        btn_label, btn_href = (c.get('btn') or ['Add to Cart', '#'])
        oos = 'Out of Stock' in btn_label
        if c.get('cycles'):
            rows = {r['cycle']: r for r in c['cycles']}
            data = {r['cycle']: {'save': r['save'], 'strike': r['strike'], 'final': r['final']} for r in c['cycles']}
            d = rows.get(default) or c['cycles'][-1]
            price_block = (f'<div class="pc__price" data-cycles=\'{esc(json.dumps(data, separators=(",", ":")))}\'>'
                           f'<p class="pc__strike">{price_span(d["strike"], "pr strike") if d["strike"] else "&nbsp;"}</p>'
                           f'<p class="pc__final">{price_span(d["final"], "pr big")}<small>/mo</small></p></div>')
            save_pill = f'<span class="pc__save">{esc(d["save"])}</span>' if d['save'] else '<span class="pc__save"></span>'
            fine = f'<p class="pc__dur">{esc(d["dur"])}</p>'
        else:
            old = f'<p class="pc__strike">{price_span(c["old"], "pr strike")}</p>' if c.get('old') else ''
            price_block = (f'<div class="pc__price">{old}<p class="pc__final">{price_span(c["price"], "pr big")}'
                           f'<small>{esc(c.get("per") or "/mo")}</small></p></div>')
            save_pill, fine = '', ''
        cta_cls = 'btn btn--full' + ('' if feat else ' btn--tint') + (' btn--off' if oos else '')
        cta = f'<a class="{cta_cls}" href="{esc(href(btn_href))}" data-cart>{esc(btn_label)}</a>'
        feats = ''.join(feat_html(f) for f in c['features'])
        out.append(f'''<article class="pc{' pc--feat' if feat else ''}">
<header class="pc__h"><h3>{esc(c['name'])}</h3>{save_pill}</header>
{f'<p class="pc__tag">{ic("sparkle", "ic ic--s")}{esc(tag)}</p>' if tag else ''}
{price_block}{cta}{fine}<hr class="pc__hr"><ul class="pc__f">{feats}</ul></article>''')
    seg = ''
    if len(cycles) > 1:
        seg = ('<div class="seg" role="radiogroup" aria-label="Billing cycle" data-cycle-seg>'
               + ''.join(f'<button role="radio" aria-checked="{"true" if c == default else "false"}" data-cycle="{c}">{CYC_LABEL[c]}</button>' for c in cycles)
               + '</div>')
    h = head2(title, lead, 'center') if title else ''
    fl = flags(flags_list) if flags_list else ''
    nt = f'<p class="plans__note">{note}</p>' if note else ''
    n = cols or len(cards)
    h += ASSURE
    return section(f'{h}<div class="plans__bar">{seg}{fl}</div><div class="plans plans--{n}">{"".join(out)}</div>{nt}{PAY}', 'sec--plans', sid)


# ---------------------------------------------------------------- tables

def cell_html(cell, cls=''):
    o = []
    for p in cell['parts']:
        k = p[0]
        if k == 't':
            o.append(esc(p[1]))
        elif k == 'del':
            o.append(f'<s>{esc(p[1])}</s>')
        elif k in ('t$', 'del$'):
            vals = dict(p[1])
            # split value and suffix (e.g. "2.99" "/mo")
            o.append(price_span(vals, 'pr strike' if k == 'del$' else 'pr'))
        elif k == 'ok':
            o.append(f'<span class="yes" aria-label="Included">{ic("check")}</span>')
        elif k == 'no':
            o.append(f'<span class="no" aria-label="Not included">{ic("x")}</span>')
        elif k == 'tip':
            o.append(f'<span class="tip" tabindex="0" data-tip="{esc(p[1])}">?</span>')
        elif k == 'btn':
            o.append(f'<a class="btn btn--s btn--tint" href="{esc(href(p[2]))}" data-cart>{esc(p[1])}</a>')
        elif k == 'img':
            alt = p[2] or ''
            o.append(f'<img class="cimg" src="{esc(local_img(p[1]) if p[1].startswith("http") else local_img("https://cdn.hosterdaddy.com" + p[1]))}" alt="{esc(alt)}" title="{esc(alt)}" height="20">')
    return ' '.join(o)


def _row_label(r):
    return ' '.join(p[1] for p in r[0]['parts'] if p[0] == 't')


def compare_table(page, ti, title='', lead='', visible=14, sid='compare', logos=None, tone=''):
    t = PARSED[page]['tables'][ti]
    rows = t['rows']
    head = rows[0]
    ncol = max(sum(c['span'] for c in r) for r in rows)
    th = ''.join(f'<th scope="col">{cell_html(c) if not logos else (logos[i] if i < len(logos) else "")}</th>' for i, c in enumerate(head))
    body = []
    for i, r in enumerate(rows[1:]):
        hidden = ' class="more"' if i >= visible else ''
        if len(r) == 1 and ncol > 1:
            body.append(f'<tr{hidden} data-group><th colspan="{ncol}" scope="colgroup">{cell_html(r[0])}</th></tr>')
            continue
        cells = [f'<th scope="row">{cell_html(r[0])}</th>'] + [f'<td colspan="{c["span"]}">{cell_html(c)}</td>' for c in r[1:]]
        body.append(f'<tr{hidden}>' + ''.join(cells) + '</tr>')
    more = len(rows) - 1 > visible
    tog = (f'<button class="btn btn--ghost btn--s ct__more" data-more>{ic("down")}<span data-l="Show fewer features">View More</span></button>' if more else '')
    h = head2(title or t['title'], lead, 'center')
    return section(f'{h}<div class="ct{" ct--fold" if more else ""}" data-fold><div class="ct__scroll"><table class="ctab"><thead><tr>{th}</tr></thead><tbody>{"".join(body)}</tbody></table></div>{tog}</div>', 'sec--compare', sid, tone)


def server_table(page, tis, title='', lead='', sid='plans', tabs=None, flags_list=None):
    """Plan tables like VPS / dedicated: header row + server rows. Rendered as rows that collapse to cards on phones."""
    groups = []
    for gi, ti in enumerate(tis):
        country = None
        if isinstance(ti, tuple):
            ti, country = ti
        t = PARSED[page]['tables'][ti]
        hdr = None
        rows_html = []
        for r in t['rows']:
            lab = _row_label(r)
            if lab.startswith('Server') or lab.startswith('Plan') and len(r) > 4 and not any(p[0] == 'btn' for c in r for p in c['parts']):
                hdr = [cell_html(c) for c in r]
                continue
            if hdr is None:
                continue
            if country and not any(p[0] == 'img' and p[2] == country for p in r[0]['parts']):
                continue
            cells = ''.join(f'<div class="sr__c" data-h="{esc(re.sub("<[^>]+>", "", hdr[i]) if i < len(hdr) else "")}">{cell_html(c)}</div>' for i, c in enumerate(r))
            rows_html.append(f'<div class="sr__row">{cells}</div>')
        hh = ''.join(f'<div class="sr__c">{h}</div>' for h in (hdr or []))
        name = tabs[gi] if tabs else ''
        groups.append((name, f'<div class="sr" style="--n:{len(hdr or [])}"><div class="sr__row sr__row--h">{hh}</div>{"".join(rows_html)}</div>'))
    if tabs:
        tb = ('<div class="seg seg--tabs" role="tablist">' + ''.join(
            f'<button role="tab" aria-selected="{"true" if i == 0 else "false"}" data-tab="{i}">{n}</button>' for i, (n, _) in enumerate(groups)) + '</div>')
        panes = ''.join(f'<div class="tabp" data-pane="{i}"{"" if i == 0 else " hidden"}>{g}</div>' for i, (_, g) in enumerate(groups))
        inner = f'<div data-tabs>{tb}{panes}</div>'
    else:
        inner = ''.join(g for _, g in groups)
    h = head2(title, lead, 'center') if title else ''
    fl = flags(flags_list) if flags_list else ''
    return section(f'{h}<div class="plans__bar">{fl}</div>{inner}{PAY}', 'sec--servers', sid)


def addon_tables(page, tis, title='Addons', lead=''):
    cards = []
    for ti in tis:
        t = PARSED[page]['tables'][ti]
        rows = t['rows']
        name = _row_label(rows[0])
        items = []
        for r in rows[1:]:
            if len(r) == 1:
                items.append(f'<li class="sub">{cell_html(r[0])}</li>')
                continue
            items.append(f'<li><span>{cell_html(r[0])}</span><span class="ad__p">{re.sub(r"\s*&lt;div class=&quot;mrth.*$", "", cell_html(r[1]))}</span></li>')
        cards.append(f'<div class="ad"><h3>{esc(name)}</h3><ul>{"".join(items)}</ul></div>')
    return section(head2(title, lead, 'center') + f'<div class="ads">{"".join(cards)}</div>', 'sec--addons')


# ---------------------------------------------------------------- content blocks

FEATURE_ICONS = ['lock', 'sparkle', 'disk', 'mail', 'gear', 'bolt', 'clock', 'code', 'globe', 'shield', 'refresh', 'people', 'server', 'cpu', 'gauge', 'key', 'box', 'chat']


def features(items, title='', lead='', icons=None, layout='bento', sid='', tone=''):
    out = []
    for i, it in enumerate(items):
        t, d = it[0], it[1]
        icn = (icons[i] if icons and i < len(icons) else FEATURE_ICONS[i % len(FEATURE_ICONS)])
        out.append(f'<div class="ft-i">{ic(icn, "ic ft-i__ic")}<h3>{t}</h3><p>{d}</p></div>')
    h = head2(title, lead) if title else ''
    return section(f'{h}<div class="feat feat--{layout}">{"".join(out)}</div>', 'sec--feat', sid, tone)


def zigzag(items, title='', lead='', sid='', tone=''):
    """items: (img_src or icon name, title, [paras], extra_html)"""
    out = []
    for i, it in enumerate(items):
        img, t, paras = it[0], it[1], it[2]
        extra = it[3] if len(it) > 3 else ''
        if img and (img.startswith('/') or img.startswith('http')):
            media = f'<div class="zz__m"><img src="{img}" alt="" loading="lazy"></div>'
        else:
            media = f'<div class="zz__m zz__m--ic">{ic(img or "sparkle")}</div>'
        ps = ''.join(f'<p>{p}</p>' for p in paras)
        out.append(f'<div class="zz__row{" zz__row--r" if i % 2 else ""}">{media}<div class="zz__t">{f"<h3>{t}</h3>" if t else ""}{ps}{extra}</div></div>')
    h = head2(title, lead, 'center') if title else ''
    return section(h + '<div class="zz">' + ''.join(out) + '</div>', 'sec--zz', sid, tone)


def split(title, paras, media_html, eyebrow='', ctas='', tone='', sid='', rev=False):
    ps = ''.join(f'<p>{p}</p>' for p in paras)
    return section(f'<div class="split{" split--r" if rev else ""}"><div class="split__t">{"<p class=eyebrow>" + eyebrow + "</p>" if eyebrow else ""}<h2>{title}</h2>{ps}{ctas}</div><div class="split__m">{media_html}</div></div>', 'sec--split', sid, tone)


def tabs_text(items, title='', lead='', sid=''):
    """items: (label, [paras])"""
    tb = ('<div class="seg seg--tabs" role="tablist">' + ''.join(
        f'<button role="tab" aria-selected="{"true" if i == 0 else "false"}" data-tab="{i}">{l}</button>' for i, (l, _) in enumerate(items)) + '</div>')
    panes = ''.join(f'<div class="tabp prose" data-pane="{i}"{"" if i == 0 else " hidden"}><h3>{l}</h3>' + ''.join(f'<p>{p}</p>' for p in ps) + '</div>'
                    for i, (l, ps) in enumerate(items))
    return section((head2(title, lead, 'center') if title else '') + f'<div class="ttabs" data-tabs>{tb}<div class="ttabs__p">{panes}</div></div>', 'sec--tabs', sid)


# ---------------------------------------------------------------- shared trust sections

RATINGS = [('google', 'Google', '4.4', '5'), ('nopilot1', 'Trustpilot', '3.3', '5'), ('hostsearch', 'HostSearch', '3.4', '5'),
           ('hostadvice', 'HostAdvice', '9.2', '10'), ('searchen', 'Searchen', '4.3', '5'), ('hostreview', 'HostReview', '4.1', '5')]


def ratings(tone=''):
    cells = ''.join(f'''<div class="rt"><img src="/assets/img/img-assets/star-ratings/review-logo-{k}.png" alt="{n}" height="26" loading="lazy">
<p class="rt__n"><b>{v}</b> / {m}</p><span class="stars">{''.join(ic('star', 'ic st on' if i < round(float(v) / float(m) * 5) else 'ic st') for i in range(5))}</span></div>''' for k, n, v, m in RATINGS)
    return section(head2('Highest Rated Web Hosting Company', '', 'center') + f'<div class="rts">{cells}</div>', 'sec--ratings', '', tone)


def priority(tone='dark'):
    items = [('clock', '24/7/365 Support', 'We ensure that you have a great experience while hosting your websites on our server. Whenever you need any technical assistance, our experts are available 24/7/365 to fix your technical issues.'),
             ('refresh', '30 Day Money Back', "While we are sure you’ll love our web hosting services, we know sometimes you can't evaluate the caliber until you try it. With us, you get the flexibility to cancel the plan within 30 days."),
             ('gauge', '99.95% Uptime', 'We know the availability of your website is your primary concern and so is ours. Our Tier-3 and Tier-4 data centers enables us to provide you the best uptime.')]
    cells = ''.join(f'<div class="pri__i">{ic(a)}<h3>{b}</h3><p>{c}</p></div>' for a, b, c in items)
    return section(f'''<div class="pri"><div class="pri__h"><h2>You're Our Priority 24x7x365</h2><p class="lead">We are not just another web hosting company. We strive to provide outstanding, brisk and steadfast hosting services which is backed by our technical experts round the clock.</p></div>
<div class="pri__g">{cells}</div></div>''', 'sec--pri', '', tone)


AWARDS = ['award-hostadvice1', 'award-hostreview-readers-choice', 'award-hostreview-2019', 'award-hostreview-2018', 'award-hostadvice-2019-1',
          'award-zacjohnson', 'award-hosting-advice1', 'wpblogging', 'award-inc1', 'award-whois']


def awards(short=True):
    imgs = ''.join(f'<li><img src="/assets/img/img-assets/about-us/awards/{a}.png" alt="HosterDaddy award" loading="lazy"></li>' for a in AWARDS)
    txt = ('Get the high-quality and best web hosting at HosterDaddy. We are always appreciated and awarded for Performance, Reliability, Security and Customer Service. '
           'Customers trust us because they believe that they are in safe hands with HosterDaddy and that’s the reason we have earned <a href="/company/about-us.php">these awards.</a>')
    title = 'An Award-Wining Web Host' if short else 'HosterDaddy Awards and Recommendations'
    return section(f'<div class="aw"><div class="aw__t"><h2>{title}</h2><p>{txt}</p></div><ul class="aw__m" data-marquee>{imgs}{imgs}</ul></div>', 'sec--aw')


# data centres: name, code, x, y in the 1077x304 map viewBox, used-for, regions
DCS = [
    ('USA', 'VIN', 'Vint Hill', 286, 101), ('Canada', 'BHS', 'Beauharnois', 306, 83), ('France', 'RBX', 'Roubaix', 506, 80),
    ('Netherlands', 'AMS', 'Amsterdam', 516, 70), ('Germany', 'LIM', 'Limburg', 528, 78), ('Finland', 'FIN', 'Helsinki', 560, 47),
    ('United Kingdom', 'UK', 'London', 494, 70), ('India', 'MUM', 'Mumbai', 706, 146), ('Singapore', 'CYX', 'Singapore', 835, 191),
    ('Australia', 'AU', 'Sydney', 1002, 236),
]


def map_svg():
    import os
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'site', 'assets', 'img', 'img-assets', 'maps', 'global-map.svg')
    s = open(p).read()
    s = s[s.index('<svg'):]
    s = re.sub(r'<style.*?</style>', '', s, flags=re.S)
    s = s.replace('<svg ', '<svg class="map__svg" aria-hidden="true" focusable="false" ', 1)
    pins = ''.join(f'<g class="pin" data-pin="{i}" transform="translate({x} {y})"><circle class="pin__halo" r="14"/><circle class="pin__ring" r="6"/><circle class="pin__dot" r="3"/></g>'
                   for i, (_, _, _, x, y) in enumerate(DCS))
    return s.replace('</svg>', pins + '</svg>')


def dc_map(customers=True, tone='dark', sid='network'):
    """Signature: the network lights up city by city as you scroll."""
    lis = ''.join(f'<li data-dc="{i}"><span class="dc__code">{c}</span><span class="dc__n">{n}</span><span class="dc__c">{city}</span></li>'
                  for i, (n, c, city, _, _) in enumerate(DCS))
    regions = ''.join(f'<span>{r}</span>' for r in ['USA', 'CANADA', 'EUROPE', 'INDIA', 'SINGAPORE', 'AUSTRALIA'])
    cust = ('<div class="net__stat"><p><b data-count="9627">9627</b></p><p>customers trust us to handle their hosting needs. Nurturing relationship with clients since 2014.</p>'
            '<a class="lnk" href="/company/clients.php">View More ' + ic('arrow') + '</a></div>') if customers else ''
    return f'''<section class="net" data-tone="{tone}" id="{sid}" data-net>
<div class="net__pin"><div class="wrap net__in">
<div class="net__copy"><h2>Our Global Data Center Locations</h2><div class="net__regions">{regions}</div>
<ol class="dc">{lis}</ol>{cust}
<a class="btn btn--light btn--s" href="/company/datacenter-network.php">Datacenters and Network {ic('arrow')}</a></div>
<div class="net__map"><div class="map">{map_svg()}</div></div>
</div></div></section>'''


PARTNERS = [('ovh', 'OVH'), ('virtualizor', 'Virtualizor'), ('cpanel', 'cPanel'), ('solusvm', 'Solusvm'), ('ms-spla-partner', 'Microsoft SPLA Partner'),
            ('apnic', 'Apnic'), ('lets-encrypt', 'Lets Encrypt'), ('cloudlinux', 'Cloudlinux')]


def partners():
    lg = ''.join(f'<li title="{n}"><img src="/assets/img/img-assets/our-partners/{k}.png" alt="{n}" loading="lazy"></li>' for k, n in PARTNERS)
    return section(f'<div class="prt"><div class="prt__t"><h2>Our Partners</h2><p>Corporate partners nationwide that we’re associated with.</p></div><ul class="prt__l">{lg}</ul></div>', 'sec--prt')


REVIEWS = [
    ('saransh-kankane', 'Saransh Kankane', 'Digital Search Engine', 'HosterDaddy solved my issue within a minute. We had a big problem before and they had always solved the problem. If you are looking to buy a web hosting go with HosterDaddy they offer 24 hours support. Their slogan is true "Your hosting our responsibility" they always help us whenever we had a problem. Big thumbs up to HosterDaddy.'),
    ('naresh-agarwal', 'Naresh Agarwal', 'zGlobal', "I have experience of buying Hosterdaddy's Reseller hosting plan for two years. I will call it as leading web hosting company of India due to following reason. 1: Affordable price 2: Extensive promotions and discounts 3: Maximum features offered 4: 24/7 available support team 5: Fast server speed their customer support team reply to every query and also call support is available. My page speed was higher than many other sites, server up time was very satisfactory."),
    ('soumik-roy', 'Soumik Roy', 'Web AtoZ', 'I am very satisfied with my dedicated server. Hosterdaddy staff are very friendly and always respond me on live chat whenever I need technical help with my server and VPS. I am using their service from very long time and the up-time of my service is very good. I never face any down time from last 6 years. Keep it up.'),
    ('sanjay-kumar', 'Sanjay Kumar', 'By Website Zone', 'Hosterdaddy company is a very good company, this web hosting services are very good and fast here, I use HosterDaddy hosting is very good, you can buy hosting from here with very affordable price, here customer support is very good, I will recommend everyone to buy from here.'),
    ('nitish-kumar', 'Nitish K.', 'DhanKalyan Society', "I want to share my personal experience about the hostersdaddy, most important thing is they don't waste time of their client. Give effective customer services and price are reasonable, Provides innovative ideas for updations. I am using Hostersdaddy since last 4 years. Right now I had 2 domain registered with them i.e dhankalyansociety.com kalyaninsurance.com . Customer service of hostersdaddy is very cooperative and give a good support if you need. Also they suggest you whatever you want to know and to do with hostersdaddy."),
    ('ayush-choudhary', 'Ayush Choudhary', 'The Viral Hub', 'I appreciate the efforts they put to provide in customer service, i am very satisfy with the quality of service i received from them.'),
    ('rajat-panwar', 'Rajat Panwar', 'Creator Aadmi', 'The best ever hosting service that i have ever experienced. they have one of the best staff,instant replies from staff, instant solutions of problem, overall i am having a good experience with hosterdaddy.'),
]


def reviews(title='Our Customer Stories', tone=''):
    cards = ''.join(f'''<figure class="rv"><div class="stars">{''.join(ic('star', 'ic st on') for _ in range(5))}</div><blockquote>{esc(t)}</blockquote>
<figcaption><img src="/assets/img/img-assets/reviews/clients/{k}.jpg" alt="" width="44" height="44" loading="lazy" onerror="this.src='/assets/img/img-assets/reviews/clients/avatar-male.jpg'"><span><b>{esc(n)}</b><small>{esc(c)}</small></span></figcaption></figure>'''
                    for k, n, c, t in REVIEWS)
    ctr = f'<div class="rvs__ctl"><button class="rbtn" data-rv="-1" aria-label="Previous">{ic("chev", "ic flip")}</button><button class="rbtn" data-rv="1" aria-label="Next">{ic("chev")}</button><a class="lnk" href="/company/reviews.php">Read More {ic("arrow")}</a></div>'
    return section(f'<div class="rvs__h"><h2>{title}</h2>{ctr}</div><div class="rvs" data-rvs>{cards}</div>', 'sec--rv', '', tone)


def faq(page, title='FAQ', sid='faq', show=8):
    items = PARSED[page]['faq']
    out = []
    for i, it in enumerate(items):
        a = ''.join(f'<p>{esc(p)}</p>' for p in it['a'])
        out.append(f'<details class="fq{" more" if i >= show else ""}"><summary>{esc(it["q"])}{ic("down")}</summary><div class="fq__a">{a}</div></details>')
    more = len(items) > show
    tog = f'<button class="btn btn--ghost btn--s" data-more>{ic("down")}<span data-l="View Less">View more</span></button>' if more else ''
    return section(f'<div class="fqs"><div class="fqs__h"><h2>{title}</h2><p>Can’t find an answer? <a href="{CHAT}">Chat with us</a> or call <a href="tel:{SALES_TEL}">+91 94296 91094</a>.</p></div><div class="fqs__l{" ct--fold" if more else ""}" data-fold>{"".join(out)}{tog}</div></div>', 'sec--faq', sid)


def support(title='We are Always Here if You Need Us!', sub='Need assistance with your web hosting?',
            text='We are happy to answer your queries about our service. Our skilled professionals are available 24/7/365 for any support you need.'):
    return section(f'''<div class="sup"><div class="sup__t"><h2>{title}</h2><p class="sup__s">{sub}</p><p>{text}</p></div>
<div class="sup__c"><a class="sup__i" href="{CHAT}">{ic('chat')}<span><b>Live Chat</b><small>REPLY TIME: INSTANT</small></span>{ic('arrow')}</a>
<a class="sup__i" href="mailto:{EMAIL}">{ic('mail')}<span><b>E-mail</b><small>FIRST REPLY: 15 MINUTES</small></span>{ic('arrow')}</a>
<a class="sup__i" href="tel:{SALES_TEL}">{ic('phone')}<span><b>+91 94296 91094</b><small>+91 97160 77 160</small></span>{ic('arrow')}</a></div></div>''', 'sec--sup')


def call_band():
    return (f'<div class="callb"><div class="wrap callb__in"><p>Call <a href="tel:{SALES_TEL}">+91 94296 91094,</a> <a href="tel:{SALES_TEL2}">+91 97160 77 160</a> or start a Sales Chat Now!</p>'
            f'{btn("Start a Sales Chat", CHAT, "btn--s btn--light", "chat")}</div></div>')


def cta_band(title, text='', price=None, label='GET STARTED', url='#plans', tone='dark'):
    pr = f'<p class="ctb__p">{price}<small>/mo</small></p>' if price else ''
    return section(f'<div class="ctb"><div><h2>{title}</h2>{"<p>" + text + "</p>" if text else ""}</div><div class="ctb__r">{pr}{btn(label, url, "btn--light" if tone == "dark" else "")}</div></div>', 'sec--cta', '', tone)


def moneyback(src, a, b, title_line=None):
    ps = ''.join(f'<p>{src(n)}</p>' for n in range(a, b + 1))
    t = src(title_line) if title_line else 'Get Started with HosterDaddy'
    return section(f'''<div class="mb"><div class="mb__seal"><span>30</span><small>Day<br>Money-Back<br>Guarantee</small></div>
<div class="mb__t"><h2>{t}</h2>{ps}<p class="mb__h">Need help to choose the right hosting plan? <a href="{CHAT}">Talk To A Specialist</a></p></div></div>''', 'sec--mb')


def litespeed(src, a):
    """LiteSpeed benchmark block starting at line a (heading)."""
    bars = [(src(a + 5), src(a + 6), src(a + 7), 2.42), (src(a + 9), src(a + 10), src(a + 11), 27.76), (src(a + 13), src(a + 14), src(a + 15), 37.47)]
    rows = ''.join(f'<div class="lsb__r{" win" if i == 0 else ""}"><p class="lsb__n"><b>{s1}</b><small>{s2}</small></p><div class="lsb__bar"><i style="--w:{v / 37.47 * 100:.1f}%"></i></div><p class="lsb__v">{v_}</p></div>'
                   for i, (v_, s1, s2, v) in enumerate(bars))
    return section(f'''<div class="lsb"><div class="lsb__t"><img src="/assets/img/images/custom/litespeed-logo.svg" alt="LiteSpeed" height="30"><h2>{src(a)}</h2><p>{src(a + 1)}</p></div>
<div class="lsb__c"><p class="lsb__h"><b>{src(a + 2)}</b> <small>{src(a + 3)}</small></p>{rows}</div></div>''', 'sec--ls', '', 'tint')


def addons_cards(items, title, tone=''):
    """items: (name, price_html, per, desc)"""
    out = ''.join(f'<div class="adc"><h3>{n}</h3><p class="adc__p">{p}<small>{per}</small></p><p>{d}</p><a class="lnk" href="{CHAT}">Contact Sales {ic("arrow")}</a></div>'
                  for n, p, per, d in items)
    return section(head2(title, '', 'center') + f'<div class="adcs">{out}</div>', 'sec--adc', '', tone)


def h2h(page, ti, logos, title, lead='', sid='h2h'):
    imgs = [''] + [f'<img src="{l}" alt="{n}" height="26">' for n, l in logos]
    return compare_table(page, ti, title, lead, visible=40, sid=sid, logos=imgs, tone='tint')


def prose(paras_html, title='', cls=''):
    return section((f'<h2>{title}</h2>' if title else '') + f'<div class="prose {cls}">{paras_html}</div>', 'sec--prose')


def checklist(items, title='', lead='', tone='', cols=3, sid=''):
    li = ''.join(f'<li>{ic("check")}<span>{x}</span></li>' for x in items)
    return section((head2(title, lead) if title else '') + f'<ul class="chk" style="--c:{cols}">{li}</ul>', 'sec--chk', sid, tone)


def numbered(items, title='', lead='', tone=''):
    """items: (title, desc)"""
    out = ''.join(f'<div><b class="n">{i + 1:02d}</b><div><h3>{t}</h3>{"<p>" + d + "</p>" if d else ""}</div></div>' for i, (t, d) in enumerate(items))
    return section((head2(title, lead) if title else '') + f'<div class="numlist numlist--2">{out}</div>', 'sec--num', '', tone)


def bars(items, title, caption, lead='', tone='tint'):
    """items: (label, value_text, value_float)"""
    mx = max(v for _, _, v in items)
    rows = ''.join(f'<div class="lsb__r{" win" if i == 0 else ""}"><p class="lsb__n"><b>{l}</b></p><div class="lsb__bar"><i style="--w:{v / mx * 100:.1f}%"></i></div><p class="lsb__v">{vt}</p></div>' for i, (l, vt, v) in enumerate(items))
    return section(f'<div class="lsb"><div class="lsb__t"><img src="/assets/img/images/custom/litespeed-logo.svg" alt="LiteSpeed" height="30"><h2>{title}</h2><p>{lead}</p></div><div class="lsb__c"><p class="lsb__h"><b>{caption}</b></p>{rows}</div></div>', 'sec--ls', '', tone)


def expert_band(title, text, extra_title='', extra_items=()):
    ex = ''
    if extra_title:
        ex = f'<div class="card"><h3>{extra_title}</h3><ul class="chk chk--tight">' + ''.join(f'<li>{ic("check")}<span>{x}</span></li>' for x in extra_items) + '</ul></div>'
    return section(f'''<div class="split"><div class="split__t"><h2>{title}</h2><p>{text}</p><p class="eyebrow" style="margin-top:22px">Talk to our Solution Experts</p>
<div class="hero__ctas" style="margin-top:8px">{btn('Live Chat', CHAT, '', 'chat')}{btn('+91 94296 91094', 'tel:' + SALES_TEL, 'btn--ghost', 'phone')}{btn('E-mail', 'mailto:' + EMAIL, 'btn--ghost', 'mail')}</div></div>
<div class="split__m">{ex}</div></div>''', 'sec--exp')


# ---------------------------------------------------------------- page-level enhancements (Hostinger patterns)

SUBNAV = [  # (section class, id, label) in the order they usually appear
    ('sec--plans', 'plans', 'Plans'), ('sec--servers', 'plans', 'Plans'), ('sec--compare', 'compare', 'Compare'),
    ('sec--addons', 'addons', 'Add-ons'), ('sec--feat', 'features', 'Features'), ('sec--zz', 'features', 'Features'),
    ('net', 'network', 'Data Centers'), ('sec--rv', 'reviews', 'Reviews'), ('sec--faq', 'faq', 'FAQ'),
]


def rating_bar():
    """Thin trust line under the hero, like Hostinger's Trustpilot strip. Same six ratings HosterDaddy publishes."""
    cells = ''.join(f'<li><span class="rb__n">{n}</span><b>{v}</b><small>/{m}</small>{ic("star", "ic st on")}</li>' for _, n, v, m in RATINGS)
    return (f'<div class="rb"><div class="wrap rb__in"><p class="rb__t">{ic("trophy", "ic ic--s")}Highest Rated Web Hosting Company</p>'
            f'<ul class="rb__l">{cells}</ul></div></div>')


def enhance(body):
    """Add the rating bar + sticky section bar after the hero, and the mobile price bar, on product pages."""
    if 'id="plans"' not in body:
        return body
    found, seen_ids = [], set()

    def tag(m):
        open_tag = m.group(0)
        for cls, sid, label in SUBNAV:
            if re.search(r'class="(?:[^"]* )?' + re.escape(cls) + r'(?: [^"]*)?"', open_tag):
                if ' id="' in open_tag:
                    sid = re.search(r' id="([^"]+)"', open_tag).group(1)
                elif sid in seen_ids:
                    return open_tag
                else:
                    open_tag = open_tag.replace('<section ', f'<section id="{sid}" ', 1)
                if sid not in seen_ids and label not in [l for _, l in found]:
                    seen_ids.add(sid)
                    found.append((sid, label))
                return open_tag
        return open_tag
    body = re.sub(r'<section [^>]*>', tag, body)
    order = [l for _, _, l in SUBNAV]
    found.sort(key=lambda x: order.index(x[1]))
    bar = ''
    if len(found) >= 3:
        bar = ('<div class="subnav" data-subnav><nav class="subnav__in" aria-label="On this page">'
               + ''.join(f'<a href="#{i}">{l}</a>' for i, l in found) + '</nav></div>')
    # first </section> closes the hero
    k = body.find('</section>')
    if k >= 0:
        k += len('</section>')
        body = body[:k] + rating_bar() + bar + body[k:]
    # mobile sticky bar: first plan price on the page (carries all currencies)
    m = re.search(r'<p class="pc__final">(<span class="pr big"[^>]*>.*?</span></span>)<small>([^<]*)</small>', body)
    if m:
        pr = m.group(1).replace('pr big', 'pr')
        body += (f'<div class="mbar" data-mbar><p><small>Starting at</small><b>{pr}</b><small>{m.group(2)}</small></p>'
                 f'<a class="btn" href="#plans">View Plans</a></div>')
    return body
