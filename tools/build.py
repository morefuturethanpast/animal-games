"""Gera privacy/ e support/ em 24 idiomas a partir de tools/strings.py.
Uso: python3 -I tools/build.py <pasta do site>"""
import sys, os, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from strings import L, ORDER

ROOT = sys.argv[1]
BASE = "/animal-games/"
EMAIL = "animalgames.eu@gmail.com"
RAP = '<a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>'
e = html.escape

CSS = r"""
@font-face{font-family:"Fraunces";src:url("/animal-games/assets/Fraunces.ttf") format("truetype");font-weight:600;font-display:swap}
@font-face{font-family:"Fraunces";src:url("/animal-games/assets/Fraunces-Black.ttf") format("truetype");font-weight:900;font-display:swap}
@font-face{font-family:"Literata";src:url("/animal-games/assets/Literata.ttf") format("truetype");font-weight:600 900;font-display:swap;unicode-range:U+0370-03FF,U+1F00-1FFF,U+0400-04FF}
:root{--night:#000;--cream:#fff6e2;--cream-dim:#bfae8c;--amber:#f2a93b;--amber-soft:#f7c873;--rule:rgba(255,246,226,.14);
--serif:"Fraunces","Literata",Georgia,serif;--sans:ui-rounded,"SF Pro Rounded",-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
*{box-sizing:border-box}
html{background:var(--night)}
body{margin:0;color:var(--cream);font:1.0625rem/1.55 var(--sans);-webkit-text-size-adjust:100%}
a{color:var(--amber-soft)}
:focus-visible{outline:2px solid var(--amber-soft);outline-offset:3px;border-radius:6px}
.wrap{max-width:34rem;margin:0 auto;padding:max(1.25rem,env(safe-area-inset-top)) 1.375rem 3rem}
.top{display:flex;justify-content:flex-end}
.top select{font:inherit;font-size:.9375rem;color:var(--cream);background:#000;border:1px solid var(--rule);border-radius:999px;padding:.4rem 2rem .4rem .9rem;
 appearance:none;-webkit-appearance:none;background-image:linear-gradient(45deg,transparent 50%,var(--amber) 50%),linear-gradient(135deg,var(--amber) 50%,transparent 50%);
 background-position:right 1rem center,right .7rem center;background-size:.3rem .3rem;background-repeat:no-repeat}
h1{font-family:var(--serif);font-weight:900;line-height:1.05;margin:0;letter-spacing:-.01em;
 background:linear-gradient(180deg,var(--cream) 30%,var(--amber));-webkit-background-clip:text;background-clip:text;color:transparent}
h2{font-family:var(--serif);font-weight:600;font-size:1.5rem;margin:0 0 .5rem}
.sub{color:var(--cream-dim);margin:.6rem 0 0}
.langlist{margin-top:3rem;padding-top:1.25rem;border-top:1px solid var(--rule);font-size:.875rem;color:var(--cream-dim);line-height:2}
.langlist a{color:var(--cream-dim);text-decoration:none;margin-right:.9rem;white-space:nowrap}
.langlist a[aria-current]{color:var(--cream)}
.langlist a:hover{color:var(--amber-soft)}
footer{margin-top:1rem;color:var(--cream-dim);font-size:.875rem}
"""

SUPPORT_CSS = r"""
.hero{text-align:center;padding:1.5rem 0 2.25rem}
.lamp{position:relative;width:11.5rem;height:11.5rem;margin:0 auto 1.25rem}
.lamp::before{content:"";position:absolute;inset:-35%;border-radius:50%;background:radial-gradient(closest-side,rgba(74,163,255,.5),rgba(74,163,255,.25) 55%,transparent);animation:glow 1.6s ease-out both}
.lamp img{position:relative;width:100%;height:100%;animation:rise 1.1s .25s cubic-bezier(.2,.8,.2,1) both}
@keyframes glow{from{opacity:0;transform:scale(.6)}to{opacity:1;transform:none}}
@keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
h1{font-size:clamp(2.1rem,8.5vw,3rem)}
.write{margin:0 0 2.5rem;text-align:center}
.write p{margin:0 0 1rem}
.mail{display:inline-block;max-width:100%;padding:.95rem 1.5rem;border-radius:999px;background:var(--amber);color:#000;font-weight:600;text-decoration:none;overflow-wrap:anywhere}
.mail:hover{background:var(--amber-soft)}
.write small{display:block;margin-top:.9rem;color:var(--cream-dim);font-size:.875rem}
details{border-top:1px solid var(--rule)}
details:last-of-type{border-bottom:1px solid var(--rule)}
summary{list-style:none;cursor:pointer;padding:1rem 2rem 1rem 0;position:relative;font-weight:600}
summary::-webkit-details-marker{display:none}
summary::after{content:"";position:absolute;right:.35rem;top:50%;width:.55rem;height:.55rem;margin-top:-.4rem;border-right:2px solid var(--amber);border-bottom:2px solid var(--amber);transform:rotate(45deg);transition:transform .2s}
details[open] summary::after{transform:rotate(225deg);margin-top:-.1rem}
details p{margin:0 0 1.1rem}
footer{text-align:center}.langlist{text-align:center}
@media (prefers-reduced-motion:reduce){.lamp::before,.lamp img{animation:none}summary::after{transition:none}}
"""

PRIVACY_CSS = r"""
h1{font-size:clamp(2.1rem,8.5vw,2.75rem);margin-top:2rem}
.sub{margin-bottom:2rem}
main p{margin:0 0 1.1rem}
main strong{color:var(--cream)}
.foot{color:var(--cream-dim);font-size:.9375rem;margin-top:1.75rem}
"""

def page(kind, lang, title, desc, body, extra_css, is_root=False):
    t = L[lang]
    opts = "".join('<option value="%s"%s>%s</option>' % (l, " selected" if l == lang else "", e(L[l]["name"])) for l in ORDER)
    links = "".join('<a href="%s%s/%s/" lang="%s" hreflang="%s"%s>%s</a>' % (BASE, kind, l, l, l, ' aria-current="page"' if l == lang else "", e(L[l]["name"])) for l in ORDER)
    alts = "".join('<link rel="alternate" hreflang="%s" href="https://morefuturethanpast.github.io%s%s/%s/">' % (l, BASE, kind, l) for l in ORDER)
    redirect = ""
    if is_root:
        redirect = ("<script>(function(){var s=%s,n=(navigator.languages||[navigator.language||'en']);"
                    "for(var i=0;i<n.length;i++){var l=(n[i]||'').slice(0,2).toLowerCase();if(l==='en')return;"
                    "if(s.indexOf(l)>=0){location.replace('%s%s/'+l+'/'+location.hash);return}}})();</script>") % (
                    repr(ORDER).replace("'", '"'), BASE, kind)
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#000000">
{alts}
{redirect}
<style>{CSS}{extra_css}</style>
</head>
<body>
<div class="wrap">
<div class="top"><select aria-label="{e(t['langs'])}" onchange="location.href='{BASE}{kind}/'+this.value+'/'">{opts}</select></div>
{body}
<nav class="langlist" aria-label="{e(t['langs'])}">{links}</nav>
<footer>© 2026 Animal Games</footer>
</div>
</body>
</html>
"""

def privacy(lang, is_root=False):
    t = L[lang]
    body = f"""<header><h1>{e(t['p_title'])}</h1><p class="sub">Animal 1: First Friends</p></header>
<main>
<p><strong>{e(t['p_lead'])}</strong> {e(t['p_body'])}</p>
<p><strong>{e(t['p_watch_lead'])}</strong> {e(t['p_watch'])}</p>
<p><strong>{e(t['p_crash_lead'])}</strong> {e(t['p_crash']).replace('{path}', e(t['path']))}</p>
<p><strong>{e(t['p_mail_lead'])}</strong> {e(t['p_mail'])}</p>
<p>{e(t['p_site'])}</p>
<p class="foot">{e(t['p_foot'])} · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</main>"""
    return page("privacy", lang, f"{t['p_title']} · Animal Games", t["p_lead"], body, PRIVACY_CSS, is_root)

def support(lang, is_root=False):
    t = L[lang]
    qa = ""
    for i in range(1, 7):
        a = e(t[f"a{i}"])
        if i == 5: a = a.replace("{link}", RAP)
        if i == 6: a = a.replace("{link}", f'<a href="{BASE}privacy/{lang}/">{e(t["a6_link"])}</a>')
        qa += f"<details><summary>{e(t[f'q{i}'])}</summary><p>{a}</p></details>\n"
    body = f"""<header class="hero">
<div class="lamp"><img src="{BASE}assets/dog.svg" alt="" width="184" height="184"></div>
<h1>{e(t['s_title'])}</h1>
<p class="sub">{e(t['sub'])}</p>
</header>
<main>
<section class="write">
<p>{e(t['write'])}</p>
<a class="mail" href="mailto:{EMAIL}?subject=Animal%201">{EMAIL}</a>
<small>{e(t['note'])}</small>
</section>
<section>
<h2>{e(t['faq'])}</h2>
{qa}</section>
</main>"""
    return page("support", lang, f"{t['s_title']} · Animal 1: First Friends", t["write"], body, SUPPORT_CSS, is_root)

for kind, fn in (("privacy", privacy), ("support", support)):
    for l in ORDER:
        assert set(L[l]) == set(L["en"]), (l, set(L["en"]) ^ set(L[l]))
        os.makedirs(f"{ROOT}/{kind}/{l}", exist_ok=True)
        open(f"{ROOT}/{kind}/{l}/index.html", "w").write(fn(l))
    open(f"{ROOT}/{kind}/index.html", "w").write(fn("en", True))
print("ok", len(ORDER))
