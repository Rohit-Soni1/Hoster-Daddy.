"""Application hosting, VPS family, dedicated, colocation, docker."""
from core import Src, esc, price_span, tok, CHAT, SALES_TEL, EMAIL, PARSED
from icons import ic
from components import *  # noqa


def _img(s, n):
    return s.img(n)[1]


def app_hosting():
    s = Src('application-hosting')
    why = s.find('Why use LiteSpeed + LiteMage?')
    mag = s.find('Magento Hosting Features')
    lsw = s.find('LiteSpeed Web Server + LSCache for WordPress')
    perf = s.find('A Perfect Host For Your WordPress Website')
    whyl = s.find('Why use LiteSpeed + LSCache ?')
    sup = s.find('Superior Features at Unbeatable Prices')
    exc = s.find('Exclusive Application Hosting Features')
    bars_items = [(s(lsw + 3 + 2 * i), s(lsw + 4 + 2 * i), float(s.raw(lsw + 4 + 2 * i))) for i in range(7)]
    body = [
        hero(s, [1], [2], ctas=[btn(s(3), '#plans', '', 'arrow'), btn('Talk To A Specialist', CHAT, 'btn--ghost', 'chat')], kind='app',
             bullets=['WordPress', 'Magento', 'LiteSpeed + LiteMage']),
        plans('application-hosting', s(22), featured=1, flags_list=['France', 'United States', 'India', 'Singapore']),
        litespeed(s, 6),
        numbered([(s(why + 2 + 3 * i), s(why + 3 + 3 * i)) for i in range(8)], s(why)),
        zigzag([(_img(s, mag + 1 + 3 * i), s(mag + 2 + 3 * i), [s(mag + 3 + 3 * i)]) for i in range(5)], s(mag), tone='tint'),
        compare_table('application-hosting', 0, 'Compare Application Hosting Plans', visible=16),
        ratings(),
        awards(),
        cta_band(s(387), s(388), None, 'View Plans', '#plans'),
        bars(bars_items, s(lsw), s(lsw + 17), s(lsw + 2)),
        zigzag([(_img(s, lsw + 18), s(lsw + 19), [s(lsw + 20)]), (_img(s, lsw + 21), s(lsw + 22), [s(lsw + 23)]),
                (_img(s, lsw + 24), s(lsw + 25), [])]),
        features(s.pairs(perf + 1, perf + 6), s(perf), icons=['gear', 'refresh', 'bolt'], layout='list'),
        features([(s(whyl + 2 + 3 * i), s(whyl + 3 + 3 * i)) for i in range(9)], s(whyl),
                 icons=['server', 'refresh', 'globe', 'lock', 'code', 'clock', 'box', 'eye', 'disk'], tone='tint'),
        cta_band(s(sup), s(sup + 1), None, s(sup + 2), '#plans'),
        features(s.pairs(exc + 1, exc + 22), s(exc), icons=['cloud', 'lock', 'bolt', 'key', 'code', 'chat', 'disk', 'globe', 'box', 'gear', 'gauge']),
        reviews(),
        faq('application-hosting'),
        support(),
    ]
    return ('Application Hosting - WordPress & Magento Hosting | HosterDaddy', s.raw(2), '\n'.join(body))


VPS_FLAGS = ['France', 'Germany', 'Netherlands', 'India', 'Singapore', 'Canada', 'United States']


def _addons(page, s, a):
    return addon_tables(page, [1, 2, 3, 4], s(a), s(a + 1) + '<br><small>' + 'You can buy the above control panel at the time of checkout.' + '</small>')


def linux_family(page, kind, title):
    s = Src(page)
    add = s.find('Addons and Control Panels') if page == 'linux-vps' else s.find('Addons of cPanel')
    osc = s.find('Your Choice Of Operating System', add + 3)
    cpc = s.find('Your Choice Of Control Panel', osc + 1)
    pri = s.find("You're Our Priority 24x7x365", cpc)
    notl = s.find('Not interested in Linux VPS?')
    inc = s.find('All Linux VPS Servers Include & Support')
    tired = s.find('Tired of Your VPS Provider?')
    man = s.find('Managed VPS Hosting', tired)
    wyg = s.find('What You Get With Your Efficient VPS Server')
    wem = s.find("We Manage Your VPS Server So You Don't Have To")
    best = s.find('Best VPS Hosting Price')
    ready = best + 3
    bld = s.find('Shared Hosting Plans') - 1
    os_items = [s(i) for i in range(osc + 4, cpc) if s.raw(i) and not s.raw(i).startswith('[IMG')]
    body = [
        hero(s, [1], [2, 3], bullets=(7, 8, 9, 10, 11), ctas=[btn(s(4), '#plans', '', 'arrow'), btn('Talk To A Specialist', CHAT, 'btn--ghost', 'chat')], kind=kind),
        server_table(page, [0], s(12), s(13), flags_list=VPS_FLAGS),
        _addons(page, s, add),
        zigzag([(_img(s, osc + 2), s(osc + 2 + 1), [s(osc + 4)], '<ul class="chk chk--tight">' + ''.join(f'<li>{ic("check")}<span>{x}</span></li>' for x in os_items[2:]) + '</ul>'),
                (_img(s, cpc), s(cpc + 1), [s(cpc + 2)])]) if False else
        zigzag([(_img(s, osc + 2), s(osc + 3), [s(osc + 4), s(osc + 5)], '<ul class="chk chk--tight">' + ''.join(f'<li>{ic("check")}<span>{s(i)}</span></li>' for i in range(osc + 6, cpc - 1)) + '</ul>'),
                (_img(s, cpc - 1), s(cpc), [s(cpc + 1)])]),
        section(f'''<div class="pri"><div class="pri__h"><h2>{s(pri)}</h2><p class="lead">{s(pri + 1)}</p></div><div class="pri__g">
{''.join(f'<div class="pri__i">{ic(i)}<h3>{s(pri + 3 + 2 * k)}</h3><p>{s(pri + 4 + 2 * k)}</p></div>' for k, i in enumerate(['clock', 'cloud', 'server']))}</div></div>''', 'sec--pri', '', 'dark'),
        ratings(),
        cta_band(s(notl), s(notl + 1) + ' ' + s(notl + 2), None, 'View Plans', '/windows-vps/', tone='tint'),
        checklist(s.lines(inc + 2, tired - 2), s(inc), s(inc + 1)),
        split(s(tired), [s(tired + 1)], f'<div class="zz__m"><img src="/assets/img/img-assets/migration1.svg" alt=""></div>', ctas=btn('Talk To A Specialist', CHAT, '', 'chat'), tone='tint'),
        checklist(s.lines(man + 2, wyg - 1), s(man), s(man + 1), cols=3),
        features(s.pairs(wyg + 1, wyg + 16), s(wyg), icons=['disk', 'gear', 'key', 'gauge', 'globe', 'bolt', 'sparkle', 'server']),
        compare_table(page, 5, s(wem), s(wem + 1), visible=20, sid='managed', tone='tint'),
        cta_band(s(best), s(best + 1) + ' ' + s(ready + 1), price_span(PARSED[page]['tables'][0]['rows'][1][7]['parts'][0][1]) if False else None, 'GET STARTED', '#plans'),
        reviews(),
        split(s(bld + 1), [s(bld)], '', ctas=btn(s(bld + 1), '/web-hosting/', 'btn--ghost') + ' ' + btn(s(bld + 4), '/dedicated-servers/', 'btn--ghost')) if False else
        section(f'<div class="grid" style="--min:320px"><div class="card"><h3>Shared Hosting Plans</h3><p>{s(bld)}</p><p style="margin-top:14px">{btn(s(bld + 1), "/web-hosting/", "btn--tint btn--s")}</p></div>'
                f'<div class="card"><h3>{s(bld + 2)}</h3><p>{s(bld + 3)}</p><p style="margin-top:14px">{btn(s(bld + 4), "/dedicated-servers/", "btn--tint btn--s")}</p></div></div>'),
        faq(page),
        support(),
    ]
    return (title, s.raw(3), '\n'.join(body))


def linux_vps():
    return linux_family('linux-vps', 'vps', 'Linux VPS Hosting - Cheap KVM VPS Server | HosterDaddy')


def cpanel_vps():
    return linux_family('cpanel-vps', 'cpanel', 'cPanel VPS Hosting - Managed KVM VPS | HosterDaddy')


def windows_vps():
    s = Src('windows-vps')
    add = s.find('Addons and Control Panels')
    inc = s.find('All Windows VPS Servers Include & Support')
    mig = s.find('Get Your Windows VPS Server Migrated for Free')
    why = s.find('Why You Should Choose Our Fully Managed Windows VPS')
    ih = s.find('Instant Help 24/7')
    kvm = s.find('Windows VPS on KVM')
    body = [
        hero(s, [1], [2, 3], ctas=[btn(s(4), '#plans', '', 'arrow'), btn('Talk To A Specialist', CHAT, 'btn--ghost', 'chat')], kind='win',
             bullets=['Remote Desktop Access', 'Windows Server 2019', 'Windows Server 2022']),
        server_table('windows-vps', [0], s(7), s(8), flags_list=VPS_FLAGS),
        addon_tables('windows-vps', [1, 2, 3, 4], s(add), s(add + 1)),
        cta_band(s(add + 20) + ' ' + s(add + 21), '', None, 'View Plans', '/linux-vps/', tone='tint'),
        checklist(s.lines(inc + 3, mig - 1), s(inc), s(inc + 1) + ' ' + s(inc + 2)),
        split(s(mig), [s(mig + 1)], '<div class="zz__m"><img src="/assets/img/img-assets/migration1.svg" alt=""></div>', ctas=btn(s(mig + 2), CHAT, '', 'refresh'), tone='tint'),
        features(s.pairs(why + 1, why + 16), s(why), icons=['server', 'cpu', 'key', 'gear', 'sparkle', 'refresh', 'gauge', 'bolt']),
        split(s(kvm), [s(kvm + 1), s(kvm + 2)], f'<div class="zz__m"><img src="{_img(s, kvm + 3)}" alt=""></div>', rev=True),
        cta_band(s(kvm + 4), s(kvm + 5).replace('Starting at', 'Starting at'), None, 'GET STARTED', '#plans', tone='dark'),
        reviews(),
        ratings(),
        faq('windows-vps'),
        support(s(ih)),
    ]
    return ('Buy Windows VPS / Windows RDP - KVM | HosterDaddy', s.raw(3), '\n'.join(body))


def vps_compare():
    s = Src('vps')
    cards = PARSED['vps']['cards']
    body = [
        hero(s, [1], [2], bullets=(9, 10, 11, 12, 13), ctas=[btn('Get Started', '#compare', '', 'arrow'), btn('Talk To A Specialist', CHAT, 'btn--ghost', 'chat')], kind='vps'),
        section(head2('Linux VPS vs Windows VPS', '', 'center') + '<div class="plans__bar">' + flags(VPS_FLAGS) + '</div><div class="plans plans--2">' + ''.join(
            f'''<article class="pc{' pc--feat' if i == 0 else ''}"><header class="pc__h"><h3>{esc(c['name'])}</h3></header>
<div class="pc__price"><p class="pc__dur">Starts from</p><p class="pc__final">{price_span(tok('vps', [21, 35][i]) if False else _vps_start(i))}<small>/mo</small></p></div>
<a class="btn btn--full{'' if i == 0 else ' btn--tint'}" href="{['/linux-vps/', '/windows-vps/'][i]}">View Plans</a><ul class="pc__f">{''.join(feat_html(f) for f in c['features'])}</ul></article>'''
            for i, c in enumerate(cards)) + '</div>' + PAY, 'sec--plans', 'plans'),
        compare_table('vps', 0, 'Linux VPS vs Windows VPS', visible=30),
        ratings(),
        support(),
    ]
    return ('Linux VPS vs Windows VPS | HosterDaddy', s.raw(2), '\n'.join(body))


def _vps_start(i):
    s = Src('vps')
    import re
    line = s.L[[20, 34][i]]
    m = re.search(r'⟦(\d+)⟧', line)
    return tok('vps', m.group(1))


DED_TABS = ['Netherlands', 'Finland', 'Germany', 'USA', 'India', 'United Kingdom', 'Singapore', 'France', 'Canada']


def dedicated():
    s = Src('dedicated-servers')
    cust = s.find('Need your custom server Configuration?')
    mgmt = s.find('Dedicated Server Management')
    mds = s.find('Managed Dedicated Server')
    look = s.find('A Look Inside HosterDaddy Dedicated Servers')
    mig = s.find('Get Your Dedicated Server Migrated From The Experts')
    why = s.find('Why Choose Dedicated Server')
    lf = s.find('Looking For The Managed Dedicated Servers?')
    tis = [0, 1, 2, (3, 'United States'), (4, 'India'), 5, 6, 7, 8]
    body = [
        hero(s, [1], [2], ctas=[btn(s(3), '#plans', '', 'arrow'), btn('Talk To A Specialist', CHAT, 'btn--ghost', 'chat')], kind='ded',
             bullets=['Instant Deploy (2hours)', 'Unmetered (1 GBPS)', 'Linux & Windows']),
        server_table('dedicated-servers', tis, s(6), '', tabs=DED_TABS),
        cta_band(s(cust), '', None, 'Talk To A Specialist', CHAT, tone='tint'),
        ratings(),
        dc_map(),
        partners(),
        split(s(mgmt), [s(mgmt + 1)], f'<div class="card"><h3>{s(mgmt + 2)}</h3><ul class="chk chk--tight">' + ''.join(f'<li>{ic("check")}<span>{s(i)}</span></li>' for i in range(mgmt + 3, mgmt + 8)) + '</ul></div>'),
        checklist(s.lines(mds + 2, look - 1), s(mds), s(mds + 1), tone='dark'),
        features(s.pairs(look + 1, look + 18) + [(s(look + 19), s(look + 20) + ' ' + s(look + 21))], s(look),
                 icons=['cpu', 'globe', 'server', 'gear', 'key', 'pin', 'wrench', 'shield', 'gauge', 'sparkle']),
        split(s(mig), [s(mig + 1)], '<div class="zz__m"><img src="/assets/img/img-assets/migration1.svg" alt=""></div>', ctas=btn(s(mig + 2), CHAT, '', 'refresh'), tone='tint'),
        features([(s(why + 2 + 3 * i), s(why + 3 + 3 * i)) for i in range(4)], s(why), icons=['gauge', 'cart', 'trophy', 'people'], layout='list'),
        reviews(),
        cta_band(s(lf), s(lf + 1), None, s(lf + 2), CHAT),
        faq('dedicated-servers'),
        support(),
    ]
    return ('Dedicated Bare Metal Servers | HosterDaddy', s.raw(2), '\n'.join(body))


def colocation():
    s = Src('colocation')
    ns = s.find('Not Sure Which Plan To Select?')
    tasks = s.find('Tasks Implemented By HosterDaddy For Efficient Server Management')
    qr = s.find('One of our best attributes : Quick Response!')
    sms = s.find('Server Management Services')
    sup = s.find('We are Always Here if You Need Us!')
    body = [
        hero(s, [1], [2], ctas=[btn(s(3), '#plans', '', 'arrow'), btn('Talk To A Specialist', CHAT, 'btn--ghost', 'chat')], kind='colo',
             bullets=['1U · 2U · 4U', 'Unlimited Bandwidth', '24/7 server monitoring']),
        plans('colocation', s(6), featured=1, note='Per server/month · billed ' + s(8).lower() + ' option available'),
        expert_band(s(ns), s(ns + 1), s(ns + 6), [s(i).lstrip('✓ ') for i in range(ns + 8, ns + 14)]),
        section(head2(s(tasks)) + '<div class="grid" style="--min:280px">' + ''.join(
            f'<div class="card"><h3>{s(a)}</h3><ul>' + ''.join(f'<li>{s(i)}</li>' for i in range(a + 1, b)) + '</ul></div>'
            for a, b in [(tasks + 1, tasks + 5), (tasks + 5, tasks + 10), (tasks + 10, tasks + 12)]) + '</div>', 'sec--tasks', '', 'tint'),
        split(s(qr), [s(qr + 1)], f'<div class="zz__m"><img src="/assets/img/img-assets/quick-response.svg" alt=""></div>'),
        prose(''.join(f'<p>{s(i)}</p>' for i in range(sms + 1, sms + 4)), s(sms)),
        reviews(),
        support(s(sup), '', s(sup + 1)),
    ]
    return ('Server Management & Colocation Plans | HosterDaddy', s.raw(2), '\n'.join(body))


def docker():
    s = Src('docker')
    stop = s.find('Stop Your Worries! You Can Rely On Us')
    mig = s.find('Get Docker Server Migrated for Free')
    you = s.find('You manage your business while we manage your cloud.')
    ben = s.find('Benefits of Fully Managed Docker Cloud')
    mu = s.find('Managed and Unmanaged Docker Cloud')
    mk = s.find('Make Your Docker Journey Successful')
    loc = s.find('Select Docker Cloud Server Location')
    sup = s.find('We are Always Here if You Need Us!')
    gy = s.find('Get Your Docker Cloud Server')
    body = [
        hero(s, [1], [2], ctas=[btn(s(3), '#plans', '', 'arrow'), btn('Talk To A Specialist', CHAT, 'btn--ghost', 'chat')], kind='docker',
             badge='Coming Soon!', bullets=['New Delhi · New York · San Francisco · London', 'Singapore · Frankfurt · Amsterdam · Toronto']),
        server_table('docker', [0, 1], s(6), '', tabs=[s(7), s(8)]),
        compare_table('docker', 2, s(stop), s(stop + 1), visible=20, tone='tint'),
        expert_band(s(stop + 2), s(stop + 3)),
        split(s(mig), [s(mig + 1)], '<div class="zz__m"><img src="/assets/img/img-assets/migration1.svg" alt=""></div>', ctas=btn(s(mig + 2), CHAT, '', 'refresh'), tone='tint'),
        cta_band(s(you), s(you + 1) + ' ' + s(you + 2) + ' ' + s(you + 3), None, 'GET STARTED', '#plans'),
        features([(s(ben + 2 + 3 * i), s(ben + 3 + 3 * i)) for i in range(4)], s(ben), icons=['clock', 'cpu', 'shield', 'gauge'], layout='list'),
        section(head2(s(mu)) + f'''<div class="grid" style="--min:300px"><div class="card"><h3>{s(mu + 1)}</h3><ul class="chk chk--tight">{''.join(f'<li>{ic("check")}<span>{s(i)}</span></li>' for i in range(mu + 2, mu + 6))}</ul></div>
<div class="card"><h3>{s(mu + 6)}</h3><ul class="chk chk--tight">{''.join(f'<li>{ic("x")}<span>{s(i)}</span></li>' for i in range(mu + 7, mu + 11))}</ul></div></div>''', 'sec--mu', '', 'tint'),
        features(s.pairs(mk + 1, mk + 16), s(mk), icons=['gear', 'chat', 'gauge', 'eye', 'wrench', 'lock', 'refresh', 'shield']),
        split(s(loc), [s(loc + 1)], '<div class="zz__m zz__m--ic">' + ic('globe') + '</div>'),
        support(s(sup), '', s(sup + 1)),
        cta_band(s(gy), s(gy + 1) + ' ' + s(gy + 2), None, 'GET STARTED', '#plans'),
        faq('docker'),
    ]
    return ('Fully Managed Docker Cloud Droplets | HosterDaddy', s.raw(2), '\n'.join(body))


ROUTES = {
    'application-hosting/index.html': app_hosting,
    'linux-vps/index.html': linux_vps,
    'cpanel-vps/index.html': cpanel_vps,
    'windows-vps/index.html': windows_vps,
    'vps/index.html': vps_compare,
    'dedicated-servers/index.html': dedicated,
    'colocation/index.html': colocation,
    'docker/index.html': docker,
}
