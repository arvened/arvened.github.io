"""Multilingual pages of eupriceindex.com.

Run from the repository root:  python3 tools/i18n/build.py
Writes, for every language, the home page, /brands/, /sample-report/ and /partners/:
English at the root (/, /brands/ ...), other languages under /de/, /fr/, /es/, /it/, /pl/.
Texts live in tools/i18n/texts.py. Method, privacy and crawler pages stay English only.
"""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from texts import LANGS, T, PAGES

R = pathlib.Path('.')
CSS = '''<style>:root{--fg:#1d1d1f;--mut:#6b6b70;--bg:#fff;--card:#f6f4f1;--line:#e3dfd9;--acc:#5a3a22}
@media(prefers-color-scheme:dark){:root{--fg:#eee;--mut:#a3a3a8;--bg:#161514;--card:#211f1d;--line:#34312e;--acc:#d9a77a}}
*{box-sizing:border-box}body{margin:0;font:16px/1.55 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--fg);background:var(--bg)}
main{max-width:760px;margin:0 auto;padding:24px 16px 48px}h1{font-size:1.6rem;line-height:1.25;margin:.2em 0}
h2{font-size:1.15rem;margin:2em 0 .5em}.mut{color:var(--mut);font-size:.9rem}a{color:var(--acc)}
nav{font-size:.9rem;margin-bottom:.4em}nav a{margin-right:14px;text-decoration:none}nav b a{color:var(--fg)}
.langs{font-size:.8rem;margin-bottom:1.5em;color:var(--mut)}.langs a{margin-right:8px;text-decoration:none}.langs b{margin-right:8px;color:var(--fg)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px;margin-top:1em}
.card{display:block;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:14px 16px;color:var(--fg);text-decoration:none}
a.card:hover{border-color:var(--acc)}.card h3{margin:0 0 .3em;font-size:1.05rem}.soon{opacity:.6}
.badge{display:inline-block;font-size:.72rem;font-weight:700;letter-spacing:.04em;text-transform:uppercase;padding:2px 8px;border-radius:4px;background:var(--acc);color:var(--bg)}
.badge.off{background:var(--line);color:var(--mut)}
table{border-collapse:collapse;width:100%;font-size:.92rem;margin:.6em 0}th,td{text-align:left;padding:6px 8px;border-bottom:1px solid var(--line)}th{font-weight:600}td.n,th.n{text-align:right;white-space:nowrap}.wrap{overflow-x:auto}
.cta{display:inline-block;background:var(--acc);color:var(--bg);padding:10px 16px;border-radius:6px;text-decoration:none;font-weight:600}
.tiers{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px;margin-top:1em}.tiers .card .p{font-size:1.4rem;font-weight:700}
footer{margin-top:3em;font-size:.85rem;color:var(--mut);border-top:1px solid var(--line);padding-top:1em}</style>'''

HOME_JS = '''<script>
// Cards come from /niches.json: a niche is LIVE when its data file says it was updated in the last 14 days.
(async()=>{const L=%s;const g=document.getElementById('niches');try{
 const cfg=await (await fetch('/niches.json',{cache:'no-store'})).json();
 const esc=t=>String(t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 const cards=await Promise.all(cfg.niches.map(async n=>{let up=null;const t=L.n[n.name]||[n.name,n.desc];
  if(n.data_url){try{const j=await (await fetch(n.data_url,{cache:'no-store'})).json();up=j.updated||null}catch(e){}}
  const live=up&&(Date.now()-Date.parse(up))<15*864e5;
  if(live&&n.url)return '<a class="card" href="'+esc(n.url)+'"><span class="badge">'+esc(L.live)+'</span><h3>'+esc(t[0])+'</h3><span class="mut">'+esc(t[1])+'<br>'+esc(L.upd)+' '+esc(up)+'</span></a>';
  return '<div class="card soon"><span class="badge off">'+esc(n.data_url?L.paused:L.soon)+'</span><h3>'+esc(t[0])+'</h3><span class="mut">'+esc(t[1])+'</span></div>'}));
 g.innerHTML=cards.join('')}catch(e){/* keep the static cards */}})();
</script>'''


def url(lang, page):
    base = '' if lang == 'en' else '/' + lang
    return f'{base}/' if page == 'home' else f'{base}/{page}/'


def build(lang, page):
    t = T[lang]
    nav = (f'<nav><b><a href="{url(lang, "home")}">EU Price Index</a></b>'
           f'<a href="{url(lang, "brands")}">{t["nav_brands"]}</a><a href="https://check.eupriceindex.com/"><b>{t["nav_check"]}</b></a><a href="{url(lang, "sample-report")}">{t["nav_sample"]}</a>'
           f'<a href="/chocolate/">{t["nav_choc"]}</a><a href="https://coffee.eupriceindex.com/">{t["nav_coffee"]}</a>'
           f'<a href="https://petfood.eupriceindex.com/">{t["nav_pet"]}</a><a href="https://beauty.eupriceindex.com/">{t["nav_beauty"]}</a><a href="/editorial-policy/">{t["nav_method"]}</a></nav>')
    langs = '<div class="langs">' + ''.join(
        f'<b>{l.upper()}</b>' if l == lang else f'<a href="{url(l, page)}" hreflang="{l}" lang="{l}">{l.upper()}</a>'
        for l in LANGS) + '</div>'
    foot = (f'<footer>EU Price Index · <a href="{url(lang, "brands")}">{t["nav_brands"]}</a> · '
            f'<a href="{url(lang, "sample-report")}">{t["nav_sample"]}</a> · <a href="{url(lang, "partners")}">{t["nav_partners"]}</a> · '
            f'<a href="/editorial-policy/">{t["foot_method"]}</a> · <a href="/bot/">{t["foot_bot"]}</a> · '
            f'<a href="/privacy/">{t["foot_privacy"]}</a> · <a href="mailto:partners@eupriceindex.com">partners@eupriceindex.com</a>'
            + ('' if lang == 'en' else f'<br><span class="mut">{t["foot_en_only"]}</span>') + '</footer>')
    title, desc, body = PAGES[page](lang)
    body = body.replace('{BRANDS}', url(lang, 'brands')).replace('{SAMPLE}', url(lang, 'sample-report'))
    alts = ''.join(f'<link rel="alternate" hreflang="{l}" href="https://eupriceindex.com{url(l, page)}">' for l in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="https://eupriceindex.com{url("en", page)}">'
    js = ''
    if page == 'home':
        import json
        js = HOME_JS % json.dumps(t['js'], ensure_ascii=False)
    html = f'''<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8">
<script>if(location.protocol==="http:"&&location.hostname!=="localhost")location.replace("https://"+location.host+location.pathname+location.search+location.hash)</script>
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="manifest" href="/manifest.webmanifest"><meta name="theme-color" content="#5a3a22"><link rel="icon" type="image/png" sizes="48x48" href="/assets/icon-48.png"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="EU Prices"><script>if("serviceWorker"in navigator)addEventListener("load",function(){{navigator.serviceWorker.register("/sw.js")}})</script>
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="https://eupriceindex.com{url(lang, page)}">{alts}
{CSS}</head><body><main>
{nav}
{langs}
{body}
{foot}
</main>{js}</body></html>
'''
    out = R / url(lang, page).lstrip('/') / 'index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)
    return url(lang, page)


if __name__ == '__main__':
    done = [build(l, p) for l in LANGS for p in PAGES]
    sm = (R / 'sitemap.xml').read_text()
    for u in done:
        loc = f'<url><loc>https://eupriceindex.com{u}</loc></url>'
        if loc not in sm:
            sm = sm.replace('</urlset>', loc + '\n</urlset>')
    (R / 'sitemap.xml').write_text(sm)
    print(len(done), 'pages')
