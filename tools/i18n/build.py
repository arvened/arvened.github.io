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
CSS = '''<style>:root{--fg:#1b1a2e;--mut:#5f5d75;--bg:#ffffff;--card:#f5f4fc;--line:#e2e0f2;--acc:#4a35c8;--c-coffee:#7a4a24;--c-choc:#5e2d1f;--c-beauty:#a8203c;--c-pet:#a8510b;--c-cheese:#4f7a28;--c-tea:#1d7556;--c-tools:#48617a}
@media(prefers-color-scheme:dark){:root{--fg:#eeedf7;--mut:#a6a4bb;--bg:#12111c;--card:#1c1a2b;--line:#2f2c45;--acc:#a99dff;--c-coffee:#e0ac78;--c-choc:#d69a84;--c-beauty:#ff8aa1;--c-pet:#f5a356;--c-cheese:#b3d98a;--c-tea:#6fd3a8;--c-tools:#a8bdd2}}
.n-coffee{--nc:var(--c-coffee)}.n-choc{--nc:var(--c-choc)}.n-beauty{--nc:var(--c-beauty)}.n-pet{--nc:var(--c-pet)}.n-cheese{--nc:var(--c-cheese)}.n-tea{--nc:var(--c-tea)}.n-tools{--nc:var(--c-tools)}
nav a.nc{color:var(--nc)}nav a.nc:before{content:"";display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--nc);margin-right:5px;vertical-align:1px}
.card.nc{border-top:4px solid var(--nc)}.card.nc .badge{background:var(--nc)}.card.nc .badge.off{background:var(--line);color:var(--mut)}.card.nc h3{color:var(--nc)}a.card.nc:hover{border-color:var(--nc)}
*{box-sizing:border-box}body{margin:0;font:16px/1.55 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--fg);background:var(--bg)}
main{max-width:760px;margin:0 auto;padding:24px 16px 48px}h1{font-size:1.6rem;line-height:1.25;margin:.2em 0}
h2{font-size:1.15rem;margin:2em 0 .5em}.mut{color:var(--mut);font-size:.9rem}a{color:var(--acc)}
nav{font-size:.9rem;margin-bottom:.6em;display:flex;flex-wrap:wrap;align-items:center;gap:8px}nav a{text-decoration:none;white-space:nowrap}nav b a{color:var(--fg)}
nav .navcta{background:var(--acc);color:var(--bg);padding:7px 12px;border-radius:18px;font-weight:600}nav>b{margin-right:auto}
nav details.more{position:relative}nav summary{list-style:none;cursor:pointer;padding:6px 10px;border:1px solid var(--line);border-radius:18px;color:var(--fg)}nav summary::-webkit-details-marker{display:none}nav summary:after{content:" ▾";font-size:.8em}
nav details.more>div{position:absolute;right:0;top:calc(100% + 6px);z-index:20;display:flex;flex-direction:column;min-width:210px;background:var(--bg);border:1px solid var(--line);border-radius:12px;padding:6px;box-shadow:0 6px 20px rgba(0,0,0,.18)}nav details.more>div a{padding:10px 12px;border-radius:8px}nav details.more>div a:hover{background:var(--card)}
.shop{margin-top:2em}.shop h2{margin-top:0}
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
 const NC={'Chocolate':'choc','Coffee':'coffee','Cheese':'cheese','Tea':'tea','Beauty & perfume':'beauty','Pet food':'pet','Tools':'tools'};
const cards=await Promise.all(cfg.niches.map(async n=>{let up=null;const t=L.n[n.name]||[n.name,n.desc];const k=NC[n.name]?' nc n-'+NC[n.name]:'';
  if(n.data_url){try{const j=await (await fetch(n.data_url,{cache:'no-store'})).json();up=j.updated||null}catch(e){}}
  const live=up&&(Date.now()-Date.parse(up))<15*864e5;
  if(live&&n.url)return '<a class="card'+k+'" href="'+esc(n.url)+'"><span class="badge">'+esc(L.live)+'</span><h3>'+esc(t[0])+'</h3><span class="mut">'+esc(t[1])+'<br>'+esc(L.upd)+' '+esc(up)+'</span></a>';
  return '<div class="card soon'+k+'"><span class="badge off">'+esc(n.data_url?L.paused:L.soon)+'</span><h3>'+esc(t[0])+'</h3><span class="mut">'+esc(t[1])+'</span></div>'}));
 g.innerHTML=cards.join('')}catch(e){/* keep the static cards */}})();
</script>'''


HOME_CSS = '''<style>.game{margin:.4em 0 1.6em}.indy{display:flex;align-items:center;gap:12px;margin:0 0 14px}.indy img{width:52px;height:52px;flex:none;border-radius:50%;box-shadow:0 2px 8px rgba(0,0,0,.18);transition:transform .25s ease;transform-origin:50% 90%}.verdict:empty{display:none}.ex{font-size:.88rem;margin:-.4em 0 .9em}.indy .bub{position:relative;margin:0;background:var(--bg);border:1px solid var(--line);border-radius:14px;padding:8px 12px;font-size:.95rem;line-height:1.35}.indy .bub:before{content:'';position:absolute;left:-7px;top:50%;margin-top:-6px;border:6px solid transparent;border-right-color:var(--line);border-left:0}.indy.hop img{animation:hop .7s ease}.indy.sad img{animation:shake .6s ease}@keyframes hop{0%,100%{transform:translateY(0)}30%{transform:translateY(-14px) rotate(-6deg)}55%{transform:translateY(0) rotate(4deg)}75%{transform:translateY(-5px)}}@keyframes shake{0%,100%{transform:rotate(0)}25%{transform:rotate(-8deg)}50%{transform:rotate(7deg)}75%{transform:rotate(-4deg)}}@media(prefers-reduced-motion:reduce){.indy img{transition:none}.indy.hop img,.indy.sad img{animation:none}}.kick{display:inline-block;font-size:.75rem;font-weight:700;letter-spacing:.05em;text-transform:uppercase;color:var(--acc)}
.game h1{font-size:1.9rem;margin:.15em 0 .3em}.q{margin:0 0 1em}
.gcard{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px}.gcard.nc{border-top:4px solid var(--nc)}.nk{display:inline-block;font-size:.72rem;font-weight:700;letter-spacing:.04em;text-transform:uppercase;padding:2px 8px;border-radius:4px;background:var(--nc);color:var(--bg)}.nk{margin-top:.7em}.nk:empty{display:none}
.gtop{display:flex;justify-content:space-between;gap:8px;font-size:.85rem}.prod{font-size:1.25rem;font-weight:700;line-height:1.3;margin:.5em 0 .8em}
.sl{display:block;margin-bottom:1em}.sl[hidden]{display:none}.sl output{float:right;font-size:1.6rem;font-weight:800;color:var(--nc,var(--acc));line-height:1}
.sl input{display:block;width:100%;margin:.9em 0 .2em;height:36px;accent-color:var(--nc,var(--acc))}
.res .bars{display:grid;gap:10px;margin-bottom:.8em}.res .bars div{position:relative;display:flex;justify-content:space-between;align-items:baseline;gap:8px;padding-bottom:10px}
.res .bars b{font-size:1.2rem}.res .bars b.big{font-size:2rem;color:var(--nc,var(--acc))}
.res .bars i{position:absolute;left:0;bottom:0;height:6px;border-radius:3px;background:var(--line);transition:width .6s ease}.res .bars div:last-child i{background:var(--nc,var(--acc))}
.verdict{font-weight:700;font-size:1.05rem;margin:.2em 0}.res p{margin:.35em 0}
.gcard .cta{width:100%;border:0;font:inherit;font-weight:700;font-size:1rem;padding:14px;cursor:pointer;margin-top:.4em}
.brand{background:var(--acc);color:var(--bg);border-radius:14px;padding:18px 16px;margin:0 0 1em;transition:opacity .4s,transform .4s}
.brand h2{margin:0 0 .3em;font-size:1.4rem}.brand a{color:var(--bg)}.brand .cta{background:var(--bg);color:var(--acc);font-size:1.05rem}.brand .free{font-size:.92rem;margin-bottom:0}.brand .diff{font-size:.95rem}.brand .cnt{font-size:.85rem;opacity:.85}
.brand.wait{display:none}.brand.pop{animation:pop .5s ease}@keyframes pop{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
.tabs{display:flex;gap:6px;margin:.6em 0}.tabs button{font:inherit;font-size:.9rem;padding:8px 14px;border-radius:20px;border:1px solid var(--line);background:var(--bg);color:var(--fg);cursor:pointer}
.tabs button[aria-selected=true]{background:var(--fg);color:var(--bg);border-color:var(--fg)}.tabs button.nc[aria-selected=true]{background:var(--nc);border-color:var(--nc)}.tabs button.nc[aria-selected=false]{color:var(--nc);border-color:var(--nc)}
.map svg{display:block;width:100%;max-width:460px;margin:0 auto}.map text{font:600 11px system-ui,sans-serif;fill:var(--fg);pointer-events:none}.map text.v{font-weight:400;font-size:10px}
.map rect{cursor:pointer;stroke:var(--bg);stroke-width:2}.map rect.on{stroke:var(--fg)}.map circle{fill:var(--line)}
.leg{display:flex;align-items:center;justify-content:center;gap:8px;font-size:.8rem;color:var(--mut);margin-top:6px}
.leg .bar{width:120px;height:8px;border-radius:4px;background:linear-gradient(90deg,hsl(172 60% 38%),var(--line),hsl(14 78% 52%))}
#mi{font-weight:600;min-height:1.6em}
@media(prefers-reduced-motion:reduce){.brand.pop{animation:none}.res .bars i{transition:none}}</style>'''

GAME_JS = '''<script>
(function(){
var D=JSON.parse(document.getElementById('gdata').textContent),S=D.s,L=D.lang;
var $=function(i){return document.getElementById(i)};
var fmt=function(t,o){return t.replace(/\\{(\\w+)\\}/g,function(m,k){return o[k]!=null?o[k]:m})};
var cn;try{cn=new Intl.DisplayNames([L],{type:'region'})}catch(e){}
var cname=function(c){try{return cn?cn.of(c):c}catch(e){return c}};
var eur=function(v){try{return new Intl.NumberFormat(L,{style:'currency',currency:'EUR'}).format(v)}catch(e){return '€'+v}};
var day=function(d){try{return new Intl.DateTimeFormat(L,{day:'numeric',month:'long',year:'numeric'}).format(new Date(d+'T12:00:00Z'))}catch(e){return d}};
var pct=function(p){return (p>0?'+':p<0?'−':'±')+Math.abs(p).toFixed(1).replace('.0','')+'%'};
/* ---- game ---- */
var R=D.r.slice(),rest=R.slice(1);for(var i=rest.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),x=rest[i];rest[i]=rest[j];rest[j]=x}
R=[R[0]].concat(rest);var k=0,done=false,gs=$('gs'),go=$('go'),gb=$('gb'),gr=$('gr');
function show(){var r=R[k];done=false;$('gc').className='gcard nc n-'+r.ni;$('gk').textContent=D.nl[r.ni]||'';$('gi').textContent=fmt(S.of,{i:k+1,n:R.length});
 $('gn').textContent=fmt(r.k==='shops'?S.hint_s:S.hint_c,{n:r.n});$('gp').textContent=r.t;$('ge').textContent=fmt(r.k==='shops'?S.e_s:S.e_c,{n:r.n});
 gs.disabled=false;gs.value=25;go.textContent='+25%';gr.hidden=true;$('gl').hidden=false;gb.textContent=S.check;
 iy.className='indy';ii.style.transform='';ib.textContent=k?S.i_next:S.i_hi}
var iy=$('iy'),ii=$('ii'),ib=$('ib');
gs.addEventListener('input',function(){go.textContent='+'+gs.value+'%'});
gb.addEventListener('click',function(){
 if(done){k=(k+1)%R.length;show();gs.focus();return}
 var r=R[k],g=Math.round((r.hi/r.lo-1)*100),y=+gs.value;done=true;gs.disabled=true;$('gl').hidden=true;
 $('gy').textContent='+'+y+'%';$('gx').textContent='+'+g+'%';
 $('gby').style.width='0';$('gbx').style.width='0';
 var vt=Math.abs(y-g)<=10?S.close:(y<g?S.more:S.less);$('gv').textContent='';
 ii.style.transform='';iy.className='indy';void iy.offsetWidth;iy.className='indy '+(Math.abs(y-g)<=10?'hop':'sad');ib.textContent=vt;
 var o={lo:eur(r.lo),hi:eur(r.hi),lc:cname(r.lc),hc:cname(r.hc)};
 $('ga').textContent=fmt(r.k==='shops'?S.ans_s:S.ans_c,o);$('gd').textContent=fmt(S.checked,{date:day(r.d)});
 gr.hidden=false;gb.textContent=S.next;
 requestAnimationFrame(function(){requestAnimationFrame(function(){var m=Math.max(150,g,y);$('gby').style.width=(y/m*100)+'%';$('gbx').style.width=(g/m*100)+'%'})});
 var b=$('brand');if(b.classList.contains('wait')){b.classList.remove('wait');b.classList.add('pop')}
});
$('brand').classList.add('wait');show();
/* ---- map: only countries that 5+ shops back ---- */
var G={FI:[5,0],SE:[4,1],EE:[5,1],IE:[0,2],DK:[3,2],LV:[5,2],BE:[1,3],NL:[2,3],DE:[3,3],PL:[4,3],LT:[5,3],
 FR:[1,4],LU:[2,4],CZ:[3,4],SK:[4,4],PT:[0,5],ES:[1,5],AT:[3,5],HU:[4,5],RO:[5,5],IT:[2,6],SI:[3,6],HR:[4,6],BG:[5,6],MT:[2,7],GR:[5,7],CY:[6,7]};
var M=D.m,cur='beauty',svg=$('map'),NS='http://www.w3.org/2000/svg',sel=null;
function el(t,a){var e=document.createElementNS(NS,t);for(var q in a)e.setAttribute(q,a[q]);return e}
function col(p){if(Math.abs(p)<1)return 'var(--line)';var s=Math.min(Math.abs(p)/15,1),l=62-s*22;return p<0?'hsl(172 60% '+l+'%)':'hsl(14 78% '+(l+6)+'%)'}
function info(c){var n=c[2];$('mi').textContent=fmt(n!=null?S.m_info:S.m_info0,{c:cname(c[0]),p:pct(c[1]),n:n})}
function draw(){var m=M[cur],shown={},bx=[9,9,0,0];svg.textContent='';
 m.c.forEach(function(c){if(G[c[0]]&&c[1]!=null&&(c[2]==null||c[2]>=5)){shown[c[0]]=c;var q=G[c[0]];bx=[Math.min(bx[0],q[0]),Math.min(bx[1],q[1]),Math.max(bx[2],q[0]),Math.max(bx[3],q[1])]}});
 if(bx[2]-bx[0]<3){bx[0]=Math.max(0,bx[0]-1);bx[2]=bx[2]+1}
 svg.setAttribute('viewBox',(bx[0]*50)+' '+(bx[1]*50)+' '+((bx[2]-bx[0]+1)*50+4)+' '+((bx[3]-bx[1]+1)*50+4));
 Object.keys(G).forEach(function(code){var x=G[code][0]*50+2,y=G[code][1]*50+2,c=shown[code];
  if(!c&&(G[code][0]<bx[0]||G[code][0]>bx[2]||G[code][1]<bx[1]||G[code][1]>bx[3]))return;
  if(!c){svg.appendChild(el('circle',{cx:x+23,cy:y+23,r:3}));return}
  var g=el('g',{tabindex:'0',role:'button','aria-label':cname(code)+' '+pct(c[1])}),r=el('rect',{x:x,y:y,width:46,height:46,rx:8,fill:col(c[1])});
  var t1=el('text',{x:x+23,y:y+20,'text-anchor':'middle'}),t2=el('text',{x:x+23,y:y+35,'text-anchor':'middle','class':'v'});
  t1.textContent=code;t2.textContent=pct(c[1]);g.appendChild(r);g.appendChild(t1);g.appendChild(t2);
  var pick=function(){if(sel)sel.classList.remove('on');r.classList.add('on');sel=r;info(c)};
  g.addEventListener('click',pick);g.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();pick()}});
  svg.appendChild(g)});
 sel=null;var ks=Object.keys(shown).sort(function(a,b){return shown[a][1]-shown[b][1]});$('mi').textContent=ks.length>1?fmt(S.m_def,{hc:cname(ks[ks.length-1]),hp:pct(shown[ks[ks.length-1]][1]),lc:cname(ks[0]),lp:pct(shown[ks[0]][1])}):S.m_tap;$('mu').textContent=fmt(S.m_upd,{date:day(m.u)});$('ms').href=m.page}
Array.prototype.forEach.call(document.querySelectorAll('.tabs button'),function(b){b.addEventListener('click',function(){
 cur=b.getAttribute('data-n');Array.prototype.forEach.call(document.querySelectorAll('.tabs button'),function(o){o.setAttribute('aria-selected',o===b?'true':'false')});draw()})});
function cnt(){var t=M.beauty.tot;$('bc').textContent=t?fmt(S.d_count,{date:day(M.beauty.u),s:t[0],c:t[1]}):''}
draw();cnt();
/* live refresh from the public indexes; the built-in snapshot stays if anything fails */
Object.keys(M).forEach(function(n){var ctl=window.AbortController?new AbortController():null;var to=setTimeout(function(){ctl&&ctl.abort()},4000);
 fetch(M[n].data,{cache:'no-store',signal:ctl?ctl.signal:undefined}).then(function(r){return r.json()}).then(function(j){clearTimeout(to);
  if(!j||!j.updated||!Array.isArray(j.countries)||j.updated<M[n].u)return;
  var old={};M[n].c.forEach(function(c){old[c[0]]=c[2]});
  var c=j.countries.filter(function(x){return x&&x.published===true&&typeof x.index_pct==='number'}).map(function(x){
   var s=x.shops_matched!=null?x.shops_matched:x.matched_shops!=null?x.matched_shops:(j.updated===M[n].u?old[x.code]:null);return [x.code,x.index_pct,s==null?null:s]});
  var all=j.countries.every(function(x){return typeof x.shops_collected==='number'});
  if(n==='beauty'&&all&&j.countries.length)M.beauty.tot=[j.countries.reduce(function(a,x){return a+x.shops_collected},0),j.countries.length];
  else if(n==='beauty'&&j.updated!==M.beauty.u)M.beauty.tot=null;
  if(c.length){M[n].c=c;M[n].u=j.updated;if(n===cur)draw()}if(n==='beauty')cnt()}).catch(function(){})});
})();
</script>'''

def url(lang, page):
    base = '' if lang == 'en' else '/' + lang
    return f'{base}/' if page == 'home' else f'{base}/{page}/'


def build(lang, page):
    t = T[lang]
    nav = (f'<nav><b><a href="{url(lang, "home")}">EU Price Index</a></b>'
           f'<a class="navcta" href="https://check.eupriceindex.com/">{t["nav_check"]}</a>'
           f'<details class="more"><summary>{t["nav_menu"]}</summary><div>'
           f'<a href="{url(lang, "brands")}">{t["nav_plans"]}</a><a href="{url(lang, "sample-report")}">{t["nav_sample"]}</a>'
           f'<a class="nc n-choc" href="/chocolate/">{t["nav_choc"]}</a><a class="nc n-coffee" href="https://coffee.eupriceindex.com/">{t["nav_coffee"]}</a>'
           f'<a class="nc n-pet" href="https://petfood.eupriceindex.com/">{t["nav_pet"]}</a><a class="nc n-beauty" href="https://beauty.eupriceindex.com/">{t["nav_beauty"]}</a>'
           f'<a href="/editorial-policy/">{t["nav_method"]}</a></div></details></nav>')
    langs = '<div class="langs">' + ''.join(
        f'<b>{l.upper()}</b>' if l == lang else f'<a href="{url(l, page)}" hreflang="{l}" lang="{l}">{l.upper()}</a>'
        for l in LANGS) + '</div>'
    foot = (f'<footer>EU Price Index · <a href="{url(lang, "brands")}">{t["nav_plans"]}</a> · '
            f'<a href="{url(lang, "sample-report")}">{t["nav_sample"]}</a> · <a href="{url(lang, "partners")}">{t["nav_partners"]}</a> · '
            f'<a href="/editorial-policy/">{t["foot_method"]}</a> · <a href="/bot/">{t["foot_bot"]}</a> · '
            f'<a href="/privacy/">{t["foot_privacy"]}</a> · <a href="/terms/">Terms</a> · <a href="/refund/">Refunds</a> · <a href="mailto:partners@eupriceindex.com">partners@eupriceindex.com</a>'
            + ('' if lang == 'en' else f'<br><span class="mut">{t["foot_en_only"]}</span>') + '</footer>')
    title, desc, body = PAGES[page](lang)
    body = body.replace('{BRANDS}', url(lang, 'brands')).replace('{SAMPLE}', url(lang, 'sample-report'))
    alts = ''.join(f'<link rel="alternate" hreflang="{l}" href="https://eupriceindex.com{url(l, page)}">' for l in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="https://eupriceindex.com{url("en", page)}">'
    js = ''
    if page == 'home':
        import json
        js = GAME_JS + HOME_JS % json.dumps(t['js'], ensure_ascii=False)
    html = f'''<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8">
<script>if(location.protocol==="http:"&&location.hostname!=="localhost")location.replace("https://"+location.host+location.pathname+location.search+location.hash)</script>
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="manifest" href="/manifest.webmanifest"><meta name="theme-color" content="#4a35c8"><link rel="icon" type="image/png" sizes="48x48" href="/assets/icon-48.png"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="EU Prices"><script>if("serviceWorker"in navigator)addEventListener("load",function(){{navigator.serviceWorker.register("/sw.js")}})</script>
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="https://eupriceindex.com{url(lang, page)}">{alts}
{CSS}{HOME_CSS if page == 'home' else ''}</head><body><main>
{nav}
{langs}
{body}
{foot}
</main>{js}</body></html>
'''
    # Cloudflare email obfuscation turns mailto links into a JS-only placeholder; keep them readable as plain text.
    html = re.sub(r'(<a href="mailto:[^"]*"[^>]*>.*?</a>)', r'<!--email_off-->\1<!--/email_off-->', html)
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
