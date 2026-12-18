"""Re-scrape pages whose copy contains money amounts in all six currencies and
annotate their narrative text with ⟦index⟧ price markers (same scheme as tokmap.json).
Usage: python3 build/scrape_money_pages.py company/affiliates company/tos ..."""
import json
import os
import re
import subprocess
import sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')
RAW = os.path.join(DATA, 'raw')
CUR = ['USD', 'INR', 'EUR', 'GBP', 'AUD', 'CAD']
UA = 'Mozilla/5.0 (Macintosh) AppleWebKit/537.36 Chrome/130 Safari/537.36'
BLOCK = {'p', 'div', 'li', 'tr', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'br', 'section', 'ul', 'ol', 'table', 'option', 'button', 'label'}


class P(HTMLParser):
    def __init__(s):
        super().__init__()
        s.out, s.skip = [], 0

    def handle_starttag(s, t, a):
        if t in ('script', 'style', 'noscript', 'svg'):
            s.skip += 1
        if t in ('h1', 'h2', 'h3'):
            s.out.append('\n#' + t[1] + ' ')
        elif t in BLOCK:
            s.out.append('\n')

    def handle_endtag(s, t):
        if t in ('script', 'style', 'noscript', 'svg'):
            s.skip = max(0, s.skip - 1)
        if t in BLOCK:
            s.out.append('\n')

    def handle_data(s, d):
        if not s.skip:
            s.out.append(d)


def text(html):
    p = P()
    p.feed(html)
    L = [re.sub(r'\s+', ' ', l).strip() for l in ''.join(p.out).split('\n')]
    L = [l for l in L if l and l != '|']
    s0 = L.index('LOGIN') + 1 if 'LOGIN' in L else 0
    e = next((i for i, l in enumerate(L) if l.startswith('#3 Need help?') or l == 'Product disclaimer'), len(L))
    return L[s0:e]


num = re.compile(r'\d[\d,]*(?:\.\d+)?')
tokmap = json.load(open(os.path.join(DATA, 'tokmap.json')))
for path in sys.argv[1:]:
    key = path.replace('/', '_')
    T = {}
    for c in CUR:
        os.makedirs(os.path.join(RAW, c), exist_ok=True)
        f = os.path.join(RAW, c, key + '.html')
        if not os.path.exists(f):
            subprocess.run(['curl', '-sL', '-A', UA, '-o', f, f'https://www.hosterdaddy.com/{path}.php?select_currency={c}'], check=True)
        T[c] = '\n'.join(text(open(f, errors='ignore').read()))
    toks = {c: num.findall(T[c]) for c in CUR}
    if len({len(v) for v in toks.values()}) > 1:
        print('WARNING token count mismatch', key, {c: len(v) for c, v in toks.items()})
    rows = [{c: toks[c][i] for c in CUR} for i in range(len(toks['USD']))]
    tokmap[key] = rows
    k = [0]

    def rep(m):
        i = k[0]
        k[0] += 1
        return m.group(0) + ('⟦%d⟧' % i if len(set(rows[i].values())) > 1 else '')
    ann = num.sub(rep, T['USD'])
    open(os.path.join(DATA, 'narr', key + '.txt'), 'w').write(ann)
    print(key, 'prices:', sum(1 for r in rows if len(set(r.values())) > 1))
json.dump(tokmap, open(os.path.join(DATA, 'tokmap.json'), 'w'))
