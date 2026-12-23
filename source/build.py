"""Builds the Hamrah site: python3 build.py <site folder> <preview html file>. The site folder already holds img/ and fonts/."""
import sys, re, pathlib
SITE, PREVIEW = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
HERE = pathlib.Path(__file__).parent
MAIL = "atiyeh@hamrahpartners.com"
def art(kind):
    people = '<g fill="#FFD25E"><circle cx="{a}" cy="{y}" r="17"/><path d="M{a0} {b}V{t}a15 15 0 0 1 30 0V{b}Z"/><circle cx="{c}" cy="{y}" r="17"/><path d="M{c0} {b}V{t}a15 15 0 0 1 30 0V{b}Z"/></g>'
    def pair(x, base): return f'<path d="M{x} {base-48}h54v22h-54Z" fill="#FFE9DC"/>' + people.format(a=x, a0=x-15, c=x+54, c0=x+39, y=base-107, t=base-70, b=base)
    scene = {
     "university": '<path d="M90 118 240 48l150 70Z" fill="#FFE9DC"/><path d="M100 130h280v16H100Z" fill="#F0886C"/><g fill="#FFE9DC"><path d="M116 146h26v134h-26Zm76 0h26v134h-26Zm70 0h26v134h-26Zm76 0h26v134h-26Z"/></g><path d="M84 280h312v40H84Z" fill="#3A0F2E"/>' + pair(213, 320),
     "bootcamp": '<rect x="96" y="60" width="288" height="196" rx="14" fill="#3A0F2E"/><rect x="110" y="74" width="260" height="168" rx="6" fill="#FFE9DC"/><g fill="#F0886C"><rect x="128" y="94" width="86" height="10" rx="5"/><rect x="128" y="114" width="56" height="10" rx="5"/><rect x="128" y="134" width="72" height="10" rx="5"/></g><path d="M60 256h360l-22 30H82Z" fill="#F0886C"/><path d="M0 286h480v34H0Z" fill="#3A0F2E"/>' + pair(254, 242).replace("#FFE9DC", "#A62C57"),
     "institute": '<circle cx="240" cy="150" r="104" fill="#F0886C"/><path d="M240 256C200 236 140 232 84 244V108c56-12 116-8 156 18Z" fill="#FFE9DC"/><path d="M240 256c40-20 100-24 156-12V108c-56-12-116-8-156 18Z" fill="#FFF7F0"/><path d="M0 286h480v34H0Z" fill="#3A0F2E"/>' + pair(213, 286).replace("#FFE9DC", "#F0886C"),
    }[kind]
    return f'<svg class="art" viewBox="0 0 480 320" aria-hidden="true">{scene}</svg>'

PAGES = [
 dict(slug="index", nav="Home", title="Hamrah Partners | Career coaching for students",
  desc="Hamrah Partners works with universities, bootcamps and institutes to coach students toward their next step.",
  hero='''<section class="hero"><div class="wrap">
      <div>
        <h1>Walk with your students from learning to career</h1>
        <p>Hamrah partners with universities, bootcamps and institutes to coach students toward their next step.</p>
        <div class="buttons"><a class="button light" href="contact.html">Talk with us</a><a class="button outline" href="how-it-works.html">How it works</a></div>
      </div>
      <div class="picture"><img src="img/partners.svg" alt="Two people joined by a bridge, forming the letter H" width="160" height="196"></div>
    </div></section>''',
  main='''<section class="wrap block"><h2>Who we help</h2><div class="three">
      <div class="card"><h3>Universities</h3><p>Career coaching that works alongside your advisors, so more students get <span class="keep">one-to-one</span> time.</p></div>
      <div class="card"><h3>Bootcamps</h3><p>Support through the job search, when graduates need structure and confidence most.</p></div>
      <div class="card"><h3>Institutes</h3><p>A coaching program shaped around your students, your calendar and your goals.</p></div>
    </div><a class="more" href="who-we-help.html">See how we work with your kind of school</a></section>
  <section class="name"><div class="wrap"><p>Hamrah means companion: someone who walks the path with you.</p></div></section>
  <section class="wrap block"><h2>How it works</h2><ol class="three steps">
      <li><h3>Plan</h3><p>We learn about your students and agree on what success looks like.</p></li>
      <li><h3>Coach</h3><p>Students meet with a coach in groups and one to one.</p></li>
      <li><h3>Review</h3><p>We share what we learned and adjust the program with you.</p></li>
    </ol><a class="more" href="how-it-works.html">Read about each step</a></section>'''),
 dict(slug="who-we-help", nav="Who we help", title="Who we help | Hamrah Partners",
  desc="Career coaching for students at universities, bootcamps and institutes.",
  h1="Coaching that fits your school", lead="Every program has its own students, pace and goals. We start from yours.",
  main=f'''<section class="wrap block rows">
    <article><div class="panel">{art("university")}</div><div><h2>Universities</h2><p>Advisors know their students well, but there are only so many hours in a week. We add coaching time beside your career team, so more students can talk through what comes next.</p><ul><li>Works alongside your advisors, not in place of them</li><li>One-to-one time for students who need it</li><li>Planned around your academic calendar</li></ul></div></article>
    <article><div class="panel peach">{art("bootcamp")}</div><div><h2>Bootcamps</h2><p>A bootcamp moves fast, and then the job search begins. We help graduates keep their structure and their confidence once the daily classes end.</p><ul><li>Support that continues into the job search</li><li>Practice telling their own story to employers</li><li>A group to keep going with</li></ul></div></article>
    <article><div class="panel">{art("institute")}</div><div><h2>Institutes</h2><p>Your students may be changing fields, returning to study or starting over in a new place. We shape a coaching program around who they are and what you want for them.</p><ul><li>Built around your students and your goals</li><li>Can start small, with one group</li><li>Adjusted with you as we learn</li></ul></div></article>
  </section>'''),
 dict(slug="how-it-works", nav="How it works", title="How it works | Hamrah Partners",
  desc="How a Hamrah coaching program runs: plan, coach and review.",
  h1="Plan, coach, review", lead="Three simple steps, taken together with your team.",
  main=f'''<section class="wrap block"><ol class="steps long">
      <li><div><h2>Plan</h2><p>We meet with your team to learn who your students are, where they get stuck and what success would look like. Together we choose the group, the dates and the goals.</p></div></li>
      <li><div><h2>Coach</h2><p>Students learn together in groups and meet with a coach one to one. Each student works on their own next step.</p></div></li>
      <li><div><h2>Review</h2><p>We share what we learned with your team, while keeping what students tell their coach private. Then we decide with you what to change and what to do next.</p></div></li>
    </ol></section>
  <section class="name"><div class="wrap two"><div><h2>In a group</h2><p>Students practice together, hear how others are doing it and find out they are not the only one with doubts.</p></div><div><h2>One to one</h2><p>A private conversation about one student’s goals, questions and next step.</p></div></div></section>
  <section class="wrap block program"><h2>A 90-day program</h2><p class="intro">Workshops teach the basics, but one size doesn’t fit every student. Our program has ten coaching sessions in two parts, and each session builds on the last. It opens with a 15-minute conversation about the student’s goals.</p>
    <div class="phases">
      <div class="phase"><p class="role">First six weeks, one session a week</p><h3>Know yourself</h3><ul><li>Strengths, hopes and professional identity</li><li>The beliefs that hold a student back</li><li>Confidence, and saying what you bring</li><li>U.S. workplace culture, especially for international students</li><li>A clear direction and goals</li></ul></div>
      <div class="phase"><p class="role">Then four more sessions</p><h3>Take it to the job market</h3><ul><li>Resume and LinkedIn profile</li><li>Personal brand and online presence</li><li>A focused job search plan</li><li>Alumni, relationships and referrals</li><li>Choosing a few useful tools, including AI</li><li>A simple way to track applications</li></ul></div>
    </div><p class="after">Students reflect and practice between sessions, so they come ready to take part.</p></section>'''),
 dict(slug="about", nav="About", title="About | Hamrah Partners",
  desc="Why Hamrah exists and who is behind it.",
  h1="Someone beside you", lead="Hamrah means companion: someone who walks the path with you. That is how we think about coaching.",
  main=f'''<section class="wrap block split bio"><img class="photo" src="img/atiyeh.jpg" alt="Atiyeh Keshavarz, smiling" width="800" height="1000">
    <div><h2>Atiyeh Keshavarz</h2><p class="role">Founder &amp; Managing Partner, HAMRAH Partners</p><p>Atiyeh Keshavarz is a technology and strategy professional, career development advocate, and coach passionate about helping individuals and organizations navigate change, unlock potential, and build meaningful futures.</p><p>With experience spanning technology, enterprise operations, cross-functional program leadership, and higher education, Atiyeh brings a unique perspective at the intersection of people, technology, and organizational transformation.</p><p>Having worked in the technology industry and contributed to career development initiatives in higher education, she understands the evolving challenges facing today’s workforce, educational institutions, and organizations.</p><p>Her approach combines strategic thinking, human-centered leadership, and a deep belief in the power of continuous learning and development.</p><p>Through HAMRAH Partners, Atiyeh aims to bridge the gap between education and industry, connect people with opportunities, and help organizations and individuals thrive in an increasingly complex and technology-driven world.</p><p class="first">She believes meaningful progress happens when people, purpose, and opportunity move forward together.</p></div></section>
  <section class="name"><div class="wrap"><p>A coach does not hand over a map. A coach helps a student read the one they already have, and take the first step.</p></div></section>
  <section class="wrap block"><h2>What we believe</h2><div class="three">
      <div class="card"><h3>Side by side</h3><p>We walk with students. We don’t decide for them.</p></div>
      <div class="card"><h3>Together with schools</h3><p>You know your students. We build on the trust you already have.</p></div>
      <div class="card"><h3>One step at a time</h3><p>A clear next step is worth more than a perfect plan.</p></div>
    </div></section>'''),
 dict(slug="contact", nav="Talk with us", title="Contact | Hamrah Partners",
  desc="Talk with Hamrah Partners about career coaching for your students.",
  h1="Let’s talk about your students", lead="Tell us about your program and what your students need next.",
  main=f'''<section class="wrap block split even"><div><h2>Write to us</h2><p>Email is the best way to start.</p><a class="button dark" href="mailto:{MAIL}?subject=Career%20coaching%20for%20our%20students">{MAIL}</a></div>
    <div><h2>It helps to include</h2><ul><li>Your school or program</li><li>Who your students are, and roughly how many</li><li>What you would like to be different for them</li><li>When you hope to start</li></ul></div></section>
  <section class="name"><div class="wrap"><h2>What happens next</h2><p class="plain">We’ll set up a first conversation to hear about your students. If it feels like a good fit, we’ll suggest a simple plan for you to look at.</p></div></section>'''),
]
def header(cur):
    links = "".join(f'<a class="link" href="{p["slug"]}.html"{" aria-current=page" if p["slug"]==cur else ""}>{p["nav"]}</a>' for p in PAGES[1:4])
    return f'''<header class="wrap top"><a class="home" href="index.html"><img class="logo" src="img/logo-on-dark.svg" alt="Hamrah Partners, home" width="240" height="59"></a>
  <nav aria-label="Main">{links}</nav><a class="button light" href="contact.html"{" aria-current=page" if cur=="contact" else ""}>Talk with us</a></header>'''
CTA = '''<section class="contact"><div class="wrap"><div><h2>Let’s talk about your students</h2><p>Tell us about your program and what your students need next.</p></div><a class="button light" href="contact.html">Talk with us</a></div>
  <div class="path" aria-hidden="true"><svg class="hill" viewBox="0 0 100 100" preserveAspectRatio="none"><path class="ground" d="M0 84C35 92 55 58 100 30V100H0Z"/><path class="line one" d="M0 84C17.8 88.1 31.7 81.3 47.0 69.9"/><path class="line two" d="M13 101C24 97 33.0 80.3 47.0 69.9"/><path class="line" d="M47.0 69.9C61.8 59.0 77.9 43.8 100 30"/></svg>
  <svg class="walker" viewBox="20 -4 212 296"><path fill="none" stroke="#F0886C" stroke-width="11" d="M104 84C112 118 124 140 139 142C154 142 166 118 176 80"/><g fill="#FFE9DC" transform="translate(94 -7)"><circle cx="99" cy="29" r="20"/><path d="M75 80C76 58 113 56 115 80C117 112 109 138 105 160C117 196 126 240 130 283C130 291 119 292 117 284C106 244 94 210 84 184C75 216 57 254 36 283C31 290 22 285 26 277C46 236 60 196 64 160C67 130 73 106 75 80Z"/></g><g fill="#FFD25E"><circle cx="99" cy="29" r="20"/><path d="M75 80C76 58 113 56 115 80C117 112 109 138 105 160C117 196 126 240 130 283C130 291 119 292 117 284C106 244 94 210 84 184C75 216 57 254 36 283C31 290 22 285 26 277C46 236 60 196 64 160C67 130 73 106 75 80Z"/></g></svg></div></section>'''
FOOT = f'''<footer><div class="wrap"><img class="logo" src="img/logo-on-dark.svg" alt="Hamrah Partners" width="240" height="59">
  <nav aria-label="Footer">{"".join(f'<a href="{p["slug"]}.html">{"Contact" if p["slug"]=="contact" else p["nav"]}</a>' for p in PAGES)}</nav>
  <div><p class="tagline">No student walks alone.</p><p class="small">© 2026 Hamrah Partners</p></div></div></footer>'''
def body(p):
    hero = p.get("hero") or f'<section class="hero inner"><div class="wrap"><h1>{p.get("h1")}</h1><p>{p.get("lead")}</p></div></section>'
    s = p["slug"]
    return f'''<a class="skip" href="#main-{s}">Skip to content</a>
<div class="glow">
{header(s)}
{hero}
</div>
<main id="main-{s}">
  {p["main"]}
  {"" if s=="contact" else CTA}
</main>
{FOOT}'''
def url(s): return "https://hamrahpartners.com/" + ("" if s=="index" else s+".html")
for p in PAGES:
    share = p.get("h1") or "Walk with your students from learning to career"
    (SITE/f'{p["slug"]}.html').write_text(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p["title"]}</title>
<meta name="description" content="{p["desc"]}">
<link rel="canonical" href="{url(p["slug"])}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Hamrah Partners">
<meta property="og:title" content="{share}">
<meta property="og:description" content="{p["desc"]}">
<meta property="og:url" content="{url(p["slug"])}">
<meta property="og:image" content="https://hamrahpartners.com/img/share.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Hamrah Partners: No student walks alone.">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2B0E22">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="stylesheet" href="style.css">
</head>
<body>
{body(p)}
</body>
</html>
''')
(SITE/"style.css").write_text((HERE/"base.css").read_text()+(HERE/"pages.css").read_text())
(SITE/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{url(p['slug'])}</loc></url>" for p in PAGES)+"</urlset>\n")
# The preview is one file that switches pages on the hash, because it is shown inside a frame.
name = lambda s: "home" if s=="index" else s
prev = "\n".join(f'<div class="view" data-view="{name(p["slug"])}"{"" if p["slug"]=="index" else " hidden"}>\n{body(p)}\n</div>' for p in PAGES)
for p in PAGES: prev = prev.replace(f'href="{p["slug"]}.html"', f'href="#{name(p["slug"])}"')
PREVIEW.write_text(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hamrah Partners website</title>
<meta name="claude:search" content="Website preview for Hamrah Partners, a career coaching business for universities, bootcamps and institutes. Five pages: home, who we help, how it works, about and contact, with a photo and bio of the founder on the about page. Slim white serif headlines on a berry to coral gradient, with cream sections and a symbol of two yellow people joined by a bridge.">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css">
</head>
<body>
{prev}
<script>
{{
const views=[...document.querySelectorAll('.view')];
const show=()=>{{const v=views.find(x=>x.dataset.view===(location.hash.slice(1)||'home'));if(!v)return;views.forEach(x=>x.hidden=x!==v);scrollTo({{top:0,behavior:'instant'}})}};
addEventListener('hashchange',show);show();
}}
</script>
</body>
</html>
''')
