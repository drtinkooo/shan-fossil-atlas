"""Browser checks. Usage: python tests/check.py [URL]   (default: the local index.html)"""
import pathlib, sys
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding='utf-8')
URL = sys.argv[1] if len(sys.argv) > 1 else (pathlib.Path(__file__).resolve().parent.parent / 'index.html').as_uri()
OWN = URL.split('#')[0].rsplit('/', 1)[0]
failed = 0
def ok(name, cond, info=''):
    global failed
    failed += not cond
    print('PASS' if cond else 'FAIL', name, info)
with sync_playwright() as p:
    try: b = p.chromium.launch()
    except Exception: b = p.chromium.launch(channel='chrome')  # fall back to installed Chrome
    g = b.new_page(viewport={'width': 1440, 'height': 950}); errs = []; other = []; bad = []
    g.on('pageerror', lambda e: errs.append(str(e)))
    g.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    g.on('request', lambda r: other.append(r.url) if not r.url.startswith((OWN, 'data:')) else None)
    g.on('response', lambda r: bad.append(r.url) if r.status >= 400 else None)
    g.goto(URL); g.wait_for_selector('.card')
    D = g.evaluate("JSON.parse(document.getElementById('data').textContent)")
    count = lambda: g.inner_text('#count')
    S, T = len(D['sites']), len(D['taxa'])
    ok('starts with everything shown', count().startswith(f'{S} of {S}'), count())
    files = [i['f'] for t in D['taxa'] for i in t['imgs']]
    miss = g.evaluate("f=>Promise.all(f.map(x=>new Promise(k=>{const i=new Image;i.onload=()=>k(0);i.onerror=()=>k(x);i.src='images/'+x+'.jpg'}))).then(r=>r.filter(Boolean))", files)
    ok('images load', not miss, f'{len(files)} {miss}')
    g.fill('#q', 'padaukpin'); ok('search finds a place', 0 < g.locator('.card').count() < T, count())
    g.fill('#q', 'zzzz'); ok('empty search explains itself', g.locator('.empty').count() == 1)
    g.click('#clr'); ok('clear filters', count().startswith(f'{S} of {S}'))
    for c in g.eval_on_selector_all('.chip', 'c=>c.map(x=>x.dataset.p)'):
        g.click(f'.chip[data-p={c}]'); n = int(count().split()[0]); ok('period ' + c, n > 0 and n == g.locator('#map .mk').count(), count()); g.click(f'.chip[data-p={c}]')
    g.check('#pho'); ok('photo filter', g.locator('.card').count() == g.locator('.card img').count() > 0); g.click('#clr')
    wrong = []
    for i in [t['id'] for t in D['taxa']]:
        g.locator(f'.card[data-t="{i}"]').dispatch_event('click'); g.wait_for_selector('#dlg[open] #dname')
        if 'undefined' in g.inner_text('#dlg'): wrong.append(i)
        g.click('#dx'); g.wait_for_selector('#dlg:not([open])', state='attached')
    ok('fossil sheets', not wrong, f'{T} {wrong}')
    wrong = []
    for i in [s['id'] for s in D['sites']]:
        g.locator(f'[data-k="s:{i}"]').dispatch_event('click'); t = g.inner_text('#panel')
        if 'undefined' in t or len(t) < 60: wrong.append(i)
    ok('site panels', not wrong, f'{S} {wrong}')
    g.click('#vW'); ok('world view', g.locator('#map .mk').count() == sum(r['lat'] is not None for r in D['global']))
    g.set_viewport_size({'width': 360, 'height': 780}); g.wait_for_timeout(300)
    ok('fits a phone screen', g.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    ok('no script errors', not errs, errs[:3]); ok('no failed requests', not bad, bad[:3]); ok('loads nothing from other sites', not other, other[:3])
    b.close()
print('All checks passed' if not failed else f'{failed} check(s) failed'); sys.exit(failed > 0)
