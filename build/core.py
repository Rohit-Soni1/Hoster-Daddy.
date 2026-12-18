"""Core helpers: data access, verbatim text lookup, price spans, escaping."""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')
SITE = os.path.join(ROOT, 'site')

PARSED = json.load(open(os.path.join(DATA, 'parsed.json')))
TOKMAP = json.load(open(os.path.join(DATA, 'tokmap.json')))
_NARR = {}

CURRENCIES = ['USD', 'INR', 'EUR', 'GBP', 'AUD', 'CAD']
SYMBOL = {'USD': '$', 'INR': '₹', 'EUR': '€', 'GBP': '£', 'AUD': 'A$', 'CAD': 'C$'}
CUR_ID = {'USD': 1, 'INR': 3, 'EUR': 4, 'GBP': 5, 'AUD': 6, 'CAD': 7}

ORIG = 'https://www.hosterdaddy.com'
CLIENT = ORIG + '/backstage/clientarea.php'
KB = ORIG + '/backstage/knowledgebase.php'
CHAT = 'https://wa.me/919716077160/?text=Hello'
SALES_TEL = '+919429691094'
SALES_TEL2 = '+919716077160'
EMAIL = 'sales@hosterdaddy.com'


def esc(s):
    return html.escape(s or '', quote=True)


def narr(page):
    if page not in _NARR:
        _NARR[page] = open(os.path.join(DATA, 'narr', page + '.txt')).read().split('\n')
    return _NARR[page]


PRICE_RE = re.compile(r'([\d][\d,]*(?:\.\d+)?)⟦(\d+)⟧')


def price_span(vals, cls='pr'):
    """vals: dict currency->string (or plain string)."""
    if isinstance(vals, str):
        return '<span class="%s"><span class="cs">$</span><span class="pv">%s</span></span>' % (cls, esc(vals))
    v = {k: vals[k] for k in CURRENCIES if vals.get(k) is not None}
    # Rendered in INR by default, like hosterdaddy.com for Indian visitors; JS swaps to the chosen currency.
    dflt = 'INR' if v.get('INR') is not None else 'USD'
    sym = '₹' if dflt == 'INR' else '$'
    return ('<span class="%s" data-v=\'%s\'><span class="cs">%s</span><span class="pv">%s</span></span>'
            % (cls, esc(json.dumps(v, separators=(',', ':'))), sym, esc(v[dflt])))


def tok(page, idx):
    return TOKMAP[page][int(idx)]


def rich(page, text):
    """Escape text and turn ⟦i⟧ price markers into live currency spans."""
    out, last = [], 0
    for m in PRICE_RE.finditer(text):
        out.append(esc(text[last:m.start()]))
        out.append(price_span(tok(page, m.group(2))))
        last = m.end()
    out.append(esc(text[last:]))
    return ''.join(out)


class Src:
    """Verbatim text source bound to one original page."""

    def __init__(self, page):
        self.page = page
        self.L = narr(page)

    def raw(self, n):
        return self.L[n - 1]

    def __call__(self, n):
        t = self.L[n - 1]
        if t.startswith('#') and t[1:2].isdigit():
            t = t[3:]
        return rich(self.page, t)

    def lines(self, a, b):
        return [self(i) for i in range(a, b + 1) if self.L[i - 1].strip()]

    def pairs(self, a, b):
        ls = list(range(a, b + 1))
        return [(self(ls[i]), self(ls[i + 1])) for i in range(0, len(ls) - 1, 2)]

    def find(self, text, start=1):
        norm = lambda x: re.sub(r'^#\d ', '', x).strip()
        for i in range(start - 1, len(self.L)):
            if norm(self.L[i]) == norm(text):
                return i + 1
        raise KeyError(f'{self.page}: {text!r}')

    def tip_strip(self, n):
        return rich(self.page, re.sub(r'\s*\(\?:.*$', '', self.L[n - 1]))

    def img(self, n):
        m = re.match(r'\[IMG (.*?) \| (.*)\]', self.L[n - 1])
        return (m.group(1), local_img(m.group(2))) if m else ('', '')


def local_img(url):
    p = url.replace('https://cdn.hosterdaddy.com/', '')
    if os.path.exists(os.path.join(SITE, 'assets', 'img', p)):
        return '/assets/img/' + p
    return url


def cart(href, label=None):
    return href


LINKMAP = {
    '/': '/', '/web-hosting/': '/web-hosting/', '/reseller-hosting/': '/reseller-hosting/',
    '/application-hosting/': '/application-hosting/', '/linux-vps/': '/linux-vps/',
    '/windows-vps/': '/windows-vps/', '/cpanel-vps/': '/cpanel-vps/', '/vps/': '/vps/',
    '/dedicated-servers/': '/dedicated-servers/', '/colocation/': '/colocation/', '/docker/': '/docker/',
    '/domain-names/': '/domain-names/', '/ssl/': '/ssl/', '/vpn/': '/vpn/',
    '/teamspeak-servers/': '/teamspeak-servers/', '/games/minecraft/': '/games/minecraft/',
}


def href(u):
    """Map an original hosterdaddy.com URL to the local page when we rebuilt it."""
    if not u:
        return '#'
    if u.startswith('javascript:'):
        return CHAT
    p = u.replace(ORIG, '')
    if p in LINKMAP:
        return LINKMAP[p]
    if p.startswith('/company/') and p.endswith('.php'):
        return p
    return u
