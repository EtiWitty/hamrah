"""Builds the Hamrah site: python3 build.py <site folder> <preview html file>. The site folder already holds img/ and fonts/. The words are in content.py."""
import sys, re, json, pathlib
from content import PAGES, MOVED, MAIL, CAROUSEL
SITE, PREVIEW = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
HERE = pathlib.Path(__file__).parent

# Turns the carousel. Without it, the numbers still scroll sideways.
SCRIPT = """<script>
document.querySelectorAll('.stats').forEach(box=>{
  const track=box.querySelector('.track'),turn=box.querySelector('.turn'),count=box.querySelector('.count'),total=track.children.length;
  const at=()=>track.clientWidth?Math.round(track.scrollLeft/track.clientWidth):0;
  turn.hidden=false;
  turn.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
    track.scrollTo({left:(at()+Number(b.dataset.step)+total)%total*track.clientWidth,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'})});
  track.addEventListener('scroll',()=>{const t=at()+1+' of '+total;if(count.textContent!==t)count.textContent=t});
});
</script>"""

MAIN = ["about", "how-it-works", "universities", "organizations", "individuals", "insights"]
NAV = {p["slug"]: p["nav"] for p in PAGES}
def links(cur, cls=""):
    here = "insights" if any(p["slug"]==cur and p.get("article") for p in PAGES) else cur
    return lambda slugs: "".join(f'<a{cls} href="{s}.html"{" aria-current=page" if s==here else ""}>{NAV[s]}</a>' for s in slugs)
def header(cur):
    make = links(cur, ' class="link"')
    return f'''<header class="wrap top"><a class="home" href="index.html"><img class="logo" src="img/logo-on-dark.svg" alt="Hamrah Partners, home" width="240" height="58"></a>
  <nav class="wide" aria-label="Main">{make(MAIN)}</nav><a class="button light wide" href="contact.html"{" aria-current=page" if cur=="contact" else ""}>Contact</a>
  <details class="menu"><summary>Menu</summary><nav aria-label="Main menu">{make(["index"]+MAIN+["contact"])}</nav></details></header>'''
ARROW = '<svg class="arrow" viewBox="0 0 18 14" aria-hidden="true"><path d="M1 7H17M11 1L17 7L11 13"/></svg>'
START = f'<a class="button light" href="contact.html">Start a conversation{ARROW}</a>'
def eyebrow(t): return f'<p class="eyebrow">{t}</p>'
def closing(p):
    if "cta" not in p: return ""
    title, text = p["cta"]
    return f'''<section class="contact"><img class="ribbons" src="img/companions.svg" alt="Two people walking up a path together" width="1336" height="290"><div class="wrap">{eyebrow("Get in touch")}<h2>{title}</h2><p class="lead">{text}</p>{START}</div></section>'''
FOOT = f'''<footer><div class="wrap"><img class="logo" src="img/logo-on-dark.svg" alt="Hamrah Partners" width="240" height="58">
  <nav aria-label="Footer">{links("")(["index"]+MAIN+["contact"])}</nav>
  <div><p class="tagline">We help people and organizations move forward with purpose.</p><p class="small"><a href="mailto:{MAIL}">{MAIL}</a></p><p class="small">© 2026 Hamrah Partners</p></div></div></footer>'''
def body(p):
    home, s = p.get("home"), p["slug"]
    buttons = f'<div class="buttons"><a class="button light" href="how-it-works.html">Explore our approach{ARROW}</a><a class="button outline" href="contact.html">Partner with us</a></div>' if home else ""
    pic = '<img class="talking" src="img/talking.svg" alt="Two people facing each other, joining hands" width="1500" height="640">' if home else '<img class="ribbons" src="img/ribbons-open.svg" alt="" width="1200" height="420">'
    line = f'<p class="line-two">{p["line"]}</p>' if p.get("line") else ""
    return f'''<a class="skip" href="#top-{s}">Skip to content</a>
<div class="open{"" if home else " inner"}">
{header(s)}
<section class="hero" id="top-{s}" aria-labelledby="title-{s}">{pic}<div class="wrap">{eyebrow(p["label"])}<h1 id="title-{s}">{p["h1"]}</h1>{line}<p>{p["lead"]}</p>{buttons}</div></section>
</div>
<main>
  {p["main"]}
  {closing(p)}
</main>
{FOOT}'''
def url(s): return "https://hamrahpartners.com/" + ("" if s=="index" else s+".html")
# Business details for search engines. State only what the pages themselves say.
ROOT = url("index")
FOUNDER = {"@type": "Person", "@id": url("about")+"#atiyeh", "name": "Atiyeh Keshavarz", "jobTitle": "Founder & Managing Partner", "url": url("about"), "image": ROOT+"img/atiyeh.jpg", "worksFor": {"@id": ROOT+"#organization"}}
ORG = {"@type": "Organization", "@id": ROOT+"#organization", "name": "Hamrah Partners", "url": ROOT, "logo": ROOT+"apple-touch-icon.png", "email": MAIL, "description": PAGES[0]["desc"], "founder": {"@id": FOUNDER["@id"]}}
DATA = {
 "index": [{"@type": "WebSite", "@id": ROOT+"#website", "name": "Hamrah Partners", "alternateName": "Hamrah", "url": ROOT, "publisher": {"@id": ORG["@id"]}}, ORG, FOUNDER],
 "about": [{"@type": "ProfilePage", "url": url("about"), "mainEntity": {"@id": FOUNDER["@id"]}}, FOUNDER, ORG],
}
for p in PAGES:
    if p.get("article"): DATA[p["slug"]] = [{"@type": "Article", "headline": p["h1"].rstrip("."), "description": p["desc"], "url": url(p["slug"]), "datePublished": "2026-12-29", "author": {"@id": ORG["@id"]}, "publisher": {"@id": ORG["@id"]}}, ORG, FOUNDER]
def data(s):
    if s not in DATA: return ""
    return '<script type="application/ld+json">'+json.dumps({"@context": "https://schema.org", "@graph": DATA[s]}, ensure_ascii=False)+"</script>\n"
for p in PAGES:
    share = p["h1"]
    (SITE/f'{p["slug"]}.html').write_text(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p["title"]}</title>
<meta name="description" content="{p["desc"]}">
<link rel="canonical" href="{url(p["slug"])}">
<meta property="og:type" content="{"article" if p.get("article") else "website"}">
<meta property="og:site_name" content="Hamrah Partners">
<meta property="og:title" content="{share}">
<meta property="og:description" content="{p["desc"]}">
<meta property="og:url" content="{url(p["slug"])}">
<meta property="og:image" content="https://hamrahpartners.com/img/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Hamrah Partners: Developing people for a changing world.">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#3A1B2E">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="stylesheet" href="style.css">
{data(p["slug"])}</head>
<body>
{body(p)}{SCRIPT if CAROUSEL in p["main"] else ""}
</body>
</html>
''')
for old, new in MOVED.items():
    (SITE/f"{old}.html").write_text(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{NAV[new]} | Hamrah Partners</title>
<meta http-equiv="refresh" content="0; url={new}.html">
<link rel="canonical" href="{url(new)}">
</head>
<body><p>This page has moved to <a href="{new}.html">{NAV[new]}</a>.</p></body>
</html>
''')
(SITE/"style.css").write_text((HERE/"base.css").read_text()+(HERE/"pages.css").read_text())
(SITE/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{url(p['slug'])}</loc></url>" for p in PAGES)+"</urlset>\n")
# The preview is one file that switches pages on the hash, because it is shown inside a frame.
name = lambda s: "home" if s=="index" else s
prev = "\n".join(f'<div class="view" data-view="{name(p["slug"])}"{"" if p["slug"]=="index" else " hidden"}>\n{body(p)}\n</div>' for p in PAGES)
prev = re.sub(r'href="([a-z-]+)\.html(?:#([a-z-]+))?"', lambda m: f'href="#{name(m[1])}{"~"+m[2] if m[2] else ""}"', prev)
PREVIEW.write_text(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hamrah Partners website</title>
<meta name="claude:search" content="Website preview for Hamrah Partners, a human development and leadership company for universities, organizations and individuals. Eleven pages, including the Human Readiness Framework, universities, organizations, individual development and insights.">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css">
</head>
<body>
{prev}
{SCRIPT}
<script>
{{
const views=[...document.querySelectorAll('.view')];
const show=()=>{{const [page,part]=(location.hash.slice(1)||'home').split('~');const v=views.find(x=>x.dataset.view===page);if(!v)return;views.forEach(x=>x.hidden=x!==v);document.querySelectorAll('.menu').forEach(m=>m.open=false);const to=part&&v.querySelector('#'+part);if(to)to.scrollIntoView();else scrollTo({{top:0,behavior:'instant'}})}};
addEventListener('hashchange',show);show();
}}
</script>
</body>
</html>
''')
