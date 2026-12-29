"""The words of every page. build.py puts them into the page template."""
import json, math, pathlib
HERE = pathlib.Path(__file__).parent
MAIL = "hello@hamrahpartners.com"

# The numbers in the carousel live in stats.json: change one there and every page and the sources list follow.
STATS = json.loads((HERE/"stats.json").read_text())
def stat(x): return f'''<figure class="stat"><p><strong>{x["number"]}</strong>{x["text"]}</p><figcaption><a href="{x["link"]}">{x["source"]}</a>, <span class="keep">{x["date"]}</span></figcaption></figure>'''
CAROUSEL = f'''<div class="stats" role="group" aria-roledescription="carousel" aria-label="The gap in numbers"><p class="role">The gap in numbers</p>
    <div class="track" tabindex="0">{"".join(map(stat, STATS))}</div>
    <div class="turn" hidden><button type="button" data-step="-1" aria-label="Previous number"><svg viewBox="0 0 18 14" aria-hidden="true"><path d="M17 7H1M7 1L1 7L7 13"/></svg></button><button type="button" data-step="1" aria-label="Next number"><svg viewBox="0 0 18 14" aria-hidden="true"><path d="M1 7H17M11 1L17 7L11 13"/></svg></button><p class="count" aria-live="polite">1 of {len(STATS)}</p></div></div>'''
SOURCES = "".join(f'''<li>{x["source"]}, <a href="{x["link"]}">{x["title"]}</a>, {x["date"]}. {x["note"]}</li>''' for x in STATS)

def items(rows): return "".join(f"<li>{x}</li>" for x in rows)
def mail(subject, body):
    enc = lambda t: "".join(c if c.isalnum() else "".join(f"%{b:02X}" for b in c.encode()) for c in t)
    return f"mailto:{MAIL}?subject={enc(subject)}&amp;body={enc(body)}"
def source(who, title, link, rest): return f'''<li>{who}, <a href="{link}">{title}</a>, {rest}</li>'''
def sources(*rows): return f'''<section class="wrap block sources"><h2>Sources</h2><ol>{"".join(rows)}</ol></section>'''

# The Human Readiness Framework: name, what it means, explanation, why it matters, capabilities.
FRAMEWORK = [
 ("Self-Awareness", "Understanding who I am.", "Knowing your strengths, values, motivations and patterns, and seeing how you affect other people.", "Without it, people follow a path because it is expected of them. With it, they can choose one and explain why.", ["Naming strengths with real examples", "Clarifying values and motivations", "Asking for feedback and using it"]),
 ("Self-Regulation", "Managing my responses and behaviors.", "Noticing pressure, doubt and distraction, and choosing how to respond.", "Work rarely goes to plan. How a person responds to stress and setbacks shapes their judgment and their relationships.", ["Staying steady under pressure", "Focus and follow-through", "Recovering from setbacks"]),
 ("Agency", "Taking ownership of my choices.", "Seeing the choices that are available, making them on purpose and standing behind them.", "When tools can suggest an answer to almost anything, people still need to decide what is worth doing and answer for it.", ["Setting personal direction", "Making considered decisions", "Taking initiative and responsibility"]),
 ("Adaptability", "Navigating uncertainty and change.", "Learning, adjusting and moving forward when the situation is unclear.", "Roles, tools and expectations keep shifting. People who can learn their way through change have more options.", ["Learning new skills and ways of working", "Working with incomplete information", "Rethinking a plan when facts change"]),
 ("Connection", "Communicating and collaborating with others.", "Listening well, speaking clearly and building trust across differences.", "Good ideas need other people. Most meaningful work happens between people, in teams, classrooms and communities.", ["Clear speaking and careful listening", "Collaboration across teams and cultures", "Giving and receiving honest feedback"]),
 ("Purposeful Action", "Translating potential into meaningful progress.", "Turning insight into steps, and steps into habits.", "Insight alone changes little. Progress comes from trying something real, reflecting on it and going again.", ["Setting goals that matter", "Practicing in real situations", "Reflecting and staying accountable"]),
]
def figure():
    """Six overlapping circles around one center, each joined to all the others."""
    pts = [(300+168*math.sin(math.radians(60*i)), 300-168*math.cos(math.radians(60*i))) for i in range(6)]
    tint = ["#A62C57", "#E9785F", "#E3A44C"]*2
    mesh = "".join(f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}"/>' for i, a in enumerate(pts) for b in pts[i+1:])
    petals = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="122" fill="{c}" fill-opacity=".17" stroke="{c}" stroke-opacity=".75"/>' for (x, y), c in zip(pts, tint))
    names = ""
    for i, ((x, y), f) in enumerate(zip(pts, FRAMEWORK)):
        x, y = 300+(x-300)*1.13, 300+(y-300)*1.13
        words = f[0].replace("-", "- ").split(" ")
        names += f'<text x="{x:.1f}" y="{y:.1f}">'+"".join(f'<tspan x="{x:.1f}" dy="{(-.12 if len(words)==2 else .35) if n==0 else 1.1}em">{w}</tspan>' for n, w in enumerate(words))+"</text>"
    return f'''<svg class="wheel" viewBox="0 0 600 600" role="img" aria-label="Six overlapping circles joined around one center, Human readiness: {", ".join(f[0] for f in FRAMEWORK)}."><g class="mesh">{mesh}</g><circle class="ring" cx="300" cy="300" r="168"/>{petals}<circle class="core" cx="300" cy="300" r="70"/><g class="names">{names}<text class="center" x="300" y="300"><tspan x="300" dy="-.12em">Human</tspan><tspan x="300" dy="1.1em">readiness</tspan></text></g></svg>'''
WHEEL = figure()
NOTE = "This is Hamrah’s own framework, and we are still developing it. It guides our conversations and the design of our programs. It is not a psychological test or a validated assessment."
CALL = '<span class="keep">15-minute</span>'


PAGES = [
 dict(slug="index", label="Human development and leadership", nav="Home", title="Hamrah Partners | Human development and leadership",
  desc="Hamrah Partners works with universities and organizations to develop people who are self-aware, adaptable, confident and ready to navigate change.",
  h1="Developing people for a changing world.", line="Bridging education, human development and the evolving world of work.", lead="We partner with universities and organizations to develop the human capabilities that help people navigate change, discover their potential, and move forward with clarity and confidence.",
  home=True, cta=("The future is changing. Let’s develop the human potential to meet it.", "Tell us about your students, your team or your own next step. We will listen first."),
  main=f"""<section class="wrap block split even gap"><div><h2>The world is changing. Human development matters more than ever.</h2><p>AI is changing how people learn, work and create value. A student can now produce impressive work in minutes without building the skill behind it.</p><p>Technical knowledge still matters, but it is no longer enough on its own. Self-awareness, judgment, adaptability, communication and leadership matter more. Education needs to develop the whole person, as well as pass on knowledge.</p><a class="more" href="education-and-ai.html">Read about the gap AI has opened</a></div>{CAROUSEL}</section>
  <section class="name"><div class="wrap trio"><p class="statement">Education develops knowledge.</p><p class="statement">Technology expands capabilities.</p><p class="statement">Human development helps people understand themselves, navigate change, and turn their potential into meaningful action.</p></div></section>
  <section class="wrap block split start flush"><h2>What we believe</h2><div><p class="first">We don’t tell people where to go. We walk alongside them as they discover where they want to go and develop the capacity to get there.</p><p>Hamrah means companion. Meaningful development begins with understanding a person: their strengths, values, aspirations and challenges. Only then does a plan make sense.</p><a class="more" href="about.html">About Hamrah</a></div></section>
  <section class="wrap block flush"><h2>Who we partner with</h2><div class="three paths">
      <div class="card"><h3>Universities and educational institutions</h3><p>Helping institutions prepare students for meaningful careers and an evolving world, through structured human development and career readiness programs.</p><a class="more" href="universities.html">For universities</a></div>
      <div class="card"><h3>Organizations and corporations</h3><p>Developing professionals and leaders who can adapt, collaborate and lead through change.</p><a class="more" href="organizations.html">For organizations</a></div>
      <div class="card"><h3>Individuals and professionals</h3><p>Helping people gain clarity, confidence, self-awareness and direction through a personal development journey.</p><a class="more" href="individuals.html">For individuals</a></div>
    </div></section>
  <section class="wrap block split start flush"><h2>What we develop</h2><ol class="areas">
      <li><h3>Self-discovery and self-awareness</h3><p>Seeing your strengths, values and patterns clearly.</p></li>
      <li><h3>Career clarity and professional direction</h3><p>Choosing a direction for reasons you can explain.</p></li>
      <li><h3>Human and leadership capabilities</h3><p>Communicating, collaborating and leading with good judgment.</p></li>
      <li><h3>Professional readiness in the AI era</h3><p>Knowing what to hand to a tool, what to question and what to own.</p></li>
      <li><h3>Personal agency and continuous growth</h3><p>Taking ownership of your choices, and learning for life.</p></li>
    </ol></section>
  <section class="tint"><div class="wrap block split even readiness"><div>{WHEEL}</div><div><h2>The Human Readiness Framework</h2><p>A structured approach to developing the human capabilities needed to navigate a rapidly changing world.</p><dl class="six">{"".join(f"<div><dt>{f[0]}</dt><dd>{f[1]}</dd></div>" for f in FRAMEWORK)}</dl><a class="more" href="how-it-works.html#framework">Explore the framework</a></div></div></section>
  <section class="wrap block split start"><h2>Our approach</h2><div><p>Structured, human-centered and built on a clear framework. Every program connects reflection with practice, so that insight turns into action.</p><ul class="cols"><li>Informed by current research on learning and work</li><li>Clear frameworks for each stage</li><li>Work in cohorts and one to one</li><li>Reflection and learning by doing</li><li>Practice in real situations</li><li>Accountability and continued growth</li></ul><a class="more" href="how-it-works.html">See how we work</a></div></section>
  <section class="wrap block split start flush"><h2>Built on real university experience</h2><div><p>Before founding Hamrah Partners, Atiyeh worked with Carnegie Mellon University students as a career consultant, from July to December 2026. That hands-on work shaped the approach Hamrah brings to universities today.</p><a class="more" href="about.html">Meet Atiyeh</a></div></section>"""),

 dict(slug="about", label="About", nav="About", title="About Hamrah and Atiyeh Keshavarz | Hamrah Partners",
  desc="Hamrah means companion. Meet founder Atiyeh Keshavarz and read our vision, mission and philosophy of human development.",
  h1="Someone beside you.", lead="Hamrah means companion: someone who walks the path with you. That is how we think about human development.",
  cta=("Let’s talk about what you are working toward.", "Tell us about your students, your team or your own next step."),
  main=f"""<section class="wrap block split start"><h2>Who we are</h2><div><p class="first">Hamrah Partners bridges the gap between education, human development and the evolving world of work.</p><p>We partner with educational institutions and organizations to develop people who are self-aware, adaptable, confident, and equipped to navigate change and realize their potential.</p></div></section>
  <section class="name"><div class="wrap two"><div><h2>Our vision</h2><p>A world where people and organizations realize their full potential, embrace change, and shape a more meaningful and human-centered future.</p></div><div><h2>Our mission</h2><p>Hamrah Partners empowers people and organizations to navigate change, unlock human potential, and grow with clarity, confidence, and purpose.</p></div></div></section>
  <section class="wrap block split bio"><div class="portrait"><img class="photo" src="img/atiyeh.jpg" alt="Atiyeh Keshavarz, smiling" width="800" height="1000"><p>Before Hamrah, Atiyeh worked with Carnegie Mellon University students as a career consultant, July to December 2026.</p></div>
    <div><h2>Atiyeh Keshavarz</h2><p class="role">Founder &amp; Managing Partner, HAMRAH Partners</p><p>Atiyeh Keshavarz is a technology and strategy professional, career development advocate, and coach passionate about helping individuals and organizations navigate change, unlock potential, and build meaningful futures.</p><p>With experience spanning technology, enterprise operations, cross-functional program leadership, and higher education, Atiyeh brings a unique perspective at the intersection of people, technology, and organizational transformation.</p><p>Having worked in the technology industry and contributed to career development initiatives in higher education, she understands the evolving challenges facing today’s workforce, educational institutions, and organizations.</p><p>Her approach combines strategic thinking, human-centered leadership, and a deep belief in the power of continuous learning and development.</p><p>Through HAMRAH Partners, Atiyeh aims to bridge the gap between education and industry, connect people with opportunities, and help organizations and individuals thrive in an increasingly complex and technology-driven world.</p><p class="first">She believes meaningful progress happens when people, purpose, and opportunity move forward together.</p></div></section>
  <section class="wrap block program flush"><h2>Our philosophy</h2><p class="intro">We believe growth is not a journey people need to take alone. It happens through meaningful partnerships, thoughtful guidance, and the courage to move forward. We don’t prescribe paths or define success for others.</p><div class="three">
      <div class="card"><h3>Human</h3><p>People are more than their resumes, titles, and professional achievements.</p></div>
      <div class="card"><h3>Growth</h3><p>Meaningful development requires self-awareness, reflection, and intentional action.</p></div>
      <div class="card"><h3>Partnership</h3><p>Transformation happens through meaningful relationships, not one-size-fits-all solutions.</p></div>
    </div></section>"""),

 dict(slug="how-it-works", label="Our approach", nav="Our approach", title="Our approach and the Human Readiness Framework | Hamrah Partners",
  desc="A structured, human-centered approach to development, built around six connected capabilities: the Human Readiness Framework.",
  h1="Structure for a human journey.", lead="We begin with the person, work with a clear framework, and connect every insight to something they can do.",
  cta=("See how this could work for your people.", "Tell us who they are and what you hope will change. We will suggest a starting point."),
  main=f"""<section class="wrap block split start"><h2>The person comes first</h2><div><p>Development starts with understanding who someone is and what they want, before any plan or job title. We ask, listen and reflect back what we hear. Then we bring structure: a clear sequence, practical exercises and honest accountability.</p><p>We don’t rely on motivational talks, and we don’t hand people a path. They do the choosing, and we help them build the capacity to follow through.</p></div></section>
  <section class="tint" id="framework"><div class="wrap block split even readiness"><div>{WHEEL}</div><div><h2>The Human Readiness Framework</h2><p>A structured approach to developing the human capabilities needed to navigate a rapidly changing world.</p><p>The six dimensions overlap because people don’t grow in separate parts. Knowing yourself makes it easier to manage your responses. Owning your choices makes change less threatening. Each one strengthens the others, and together they shape how ready a person is for what comes next.</p><p class="note">{NOTE}</p></div></div></section>
  <section class="wrap block"><h2>The six dimensions</h2><div class="pillars dimensions">
{"".join(f"""    <div class="split"><div><h3>{n}</h3><p class="role">{t}</p></div><div><p>{e}</p><p><strong>Why it matters.</strong> {w}</p><ul>{items(c)}</ul></div></div>
""" for n, t, e, w, c in FRAMEWORK)}  </div></section>
  <section class="name"><div class="wrap two"><div><h2>In a cohort</h2><p>People practice together, hear how others think, and find out they are not the only one with doubts.</p></div><div><h2>One to one</h2><p>A private conversation about one person’s goals, questions and next step.</p></div></div></section>
  <section class="wrap block"><h2 class="lead-in">How a partnership runs</h2><ol class="steps long">
      <li><div><h3>Understand</h3><p>We meet with you to learn who your people are, where they get stuck and what success would look like. Together we choose the group, the dates and the goals.</p></div></li>
      <li><div><h3>Develop</h3><p>People work in cohorts and one to one. Each session joins reflection with practice, and each person works on their own next step.</p></div></li>
      <li><div><h3>Review</h3><p>We share what we learned with your team, while keeping what people tell their coach private. Then we decide with you what to change and what to do next.</p></div></li>
    </ol></section>
  <section class="wrap block split start flush"><h2>Informed by research</h2><div><p>We follow current research on education, work and human capability, and we name our sources so you can read them yourself. Our methods draw on that reading and on coaching practice. We don’t claim that they have been scientifically validated.</p><a class="more" href="insights.html">Read our insights</a></div></section>"""),

 dict(slug="universities", label="Universities and education", nav="Universities", title="Human development and career readiness for universities | Hamrah Partners",
  desc="Structured programs that help universities develop student confidence, career clarity and human capabilities, alongside career services and academic programs.",
  h1="Prepare students for work, and for change.", lead="A human development partner for universities, graduate programs, bootcamps and institutes.",
  cta=("Let’s talk about your students.", "Tell us who they are and what you would like to be different for them. A first conversation is a good way to see if we fit."),
  main=f"""<section class="wrap block split start"><h2>What institutions are facing</h2><div><p>Students can know a great deal and still struggle to explain it. They can be capable and not feel it. Institutions are asked to close that gap while expectations keep moving.</p><ul class="cols"><li>Pressure to show that graduates are employable</li><li>Students who are unsure of their direction</li><li>Limited time for individual career guidance</li><li>A gap between academic knowledge and what workplaces ask for</li><li>AI changing how students learn and what employers expect</li><li>Low confidence and an unformed professional identity</li><li>Human capabilities that need room beside technical education</li></ul><a class="more" href="education-and-ai.html">Read: Education in the age of AI</a></div></section>
  <section class="name"><div class="wrap"><h2 class="statement">A partner beside the teams you already have.</h2><div class="three">
      <div class="card"><h3>Career centers</h3><p>Advisors know their students well, but have only so many hours. We add coaching time, so students arrive ready to use what you offer.</p></div>
      <div class="card"><h3>Academic programs</h3><p>Faculty teach the discipline. We help students explain what they learned, work with others and find their place in the field.</p></div>
      <div class="card"><h3>Student affairs</h3><p>We support confidence, belonging and personal growth with a structured program students can follow from start to finish.</p></div>
    </div></div></section>
  <section class="wrap block"><h2>Programs we can build with you</h2><p class="intro">Each one is designed for a cohort and tailored to your students, your calendar and your goals. They can stand alone or work together.</p><div class="pillars programs">
    <div class="split"><div><h3>Career Clarity Program</h3><p class="role">Six weeks</p></div><div><p>A structured development journey that helps students understand their strengths, values, interests and professional direction.</p><ul><li>Strengths and professional identity</li><li>Beliefs that hold a student back</li><li>Confidence, and saying what they bring</li><li>A clear direction and goals</li></ul></div></div>
    <div class="split"><div><h3>Career Readiness Program</h3><p class="role">Four sessions, or combined with Career Clarity over 90 days</p></div><div><p>Helping students translate academic knowledge into professional capabilities that employers can see.</p><ul><li>Telling the story of their work</li><li>Resume, LinkedIn and professional presence</li><li>Relationships, alumni and referrals</li><li>A focused job search plan</li></ul></div></div>
    <div class="split"><div><h3>Human Skills in the Age of AI</h3><p class="role">Tailored to your program</p></div><div><p>Developing the capabilities that help students work well with AI and think well without it.</p><ul><li>Critical thinking and judgment</li><li>Adaptability</li><li>Communication</li><li>Self-awareness</li><li>Human and AI collaboration</li></ul></div></div>
    <div class="split"><div><h3>Transition to Professional Life</h3><p class="role">Tailored to your program</p></div><div><p>Supporting students as they move from academic life into a professional environment.</p><ul><li>Workplace expectations</li><li>U.S. workplace culture, especially for international students</li><li>Working with managers and teams</li><li>The first months in a new role</li></ul></div></div>
    <div class="split"><div><h3>Leadership and Personal Effectiveness</h3><p class="role">Tailored to your program</p></div><div><p>Developing students who can manage themselves and lead others with care.</p><ul><li>Self-regulation</li><li>Emotional intelligence</li><li>Confidence and communication</li><li>Leadership in teams</li></ul></div></div>
  </div></section>
  <section class="wrap block split start flush"><h2>Start small, then grow what works</h2><div><p>A partnership can begin with one cohort in one department. We agree on what success would look like, review it together at the end, and extend it to more students when it is working for you.</p><a class="button dark" href="contact.html">Discuss a partnership</a></div></section>
  <section class="wrap block split start flush"><h2>Built on real university experience</h2><div><p>Before founding Hamrah Partners, Atiyeh worked with Carnegie Mellon University students as a career consultant, from July to December 2026.</p><a class="more" href="about.html">Meet Atiyeh</a></div></section>"""),

 dict(slug="organizations", label="Organizations", nav="Organizations", title="Human and leadership development for organizations | Hamrah Partners",
  desc="Leadership and human development for organizations navigating change: judgment, communication, adaptability, self-regulation and leading through change.",
  h1="Develop people who can lead through change.", lead="Technology changes the work. People decide how well it goes.",
  cta=("Let’s talk about your people.", "Tell us what is changing in your organization and where your teams need support."),
  main=f"""<section class="wrap block split start"><h2>What this moment asks of people</h2><div><p>Organizations are working through new technology, changing expectations and growing complexity. The plans matter, and so do the people who have to carry them out.</p><ul class="cols"><li>Adapt to change</li><li>Exercise sound judgment</li><li>Communicate effectively</li><li>Collaborate across teams</li><li>Manage themselves</li><li>Lead with confidence</li><li>Continue learning</li></ul></div></section>
  <section class="name"><div class="wrap two"><div><h2>Technical training</h2><p>Teaches people how to use a tool, a system or a process. It answers the question: how do I do this?</p></div><div><h2>Human development</h2><p>Builds the judgment, self-awareness and trust to use it well with others. It answers the questions: should we do this, and how do we bring people with us?</p></div></div></section>
  <section class="wrap block"><h2>Where we can work together</h2><p class="intro">We don’t offer an off-the-shelf course. Each engagement is designed with you around one or more of these areas.</p><div class="offers">
      <div><h3>Leadership development</h3><p>Helping leaders set direction, listen well and earn trust.</p></div>
      <div><h3>Emerging leaders</h3><p>Supporting capable people as they begin to lead others.</p></div>
      <div><h3>Emotional intelligence</h3><p>Understanding what is happening in the room, and in yourself.</p></div>
      <div><h3>Self-regulation and personal effectiveness</h3><p>Staying steady, focused and thoughtful under pressure.</p></div>
      <div><h3>Communication and collaboration</h3><p>Working clearly across teams, roles and cultures.</p></div>
      <div><h3>Adaptability and resilience</h3><p>Learning and recovering when plans change.</p></div>
      <div><h3>Leading through change</h3><p>Helping people make sense of change and take part in it.</p></div>
      <div><h3>Human capabilities in the age of AI</h3><p>Deciding what to delegate, what to question and what to own.</p></div>
    </div></section>
  <section class="wrap block split start flush"><h2>How we would begin</h2><div><p>With a conversation about your people, the change they are facing and what you have already tried. From there we suggest a small first engagement, built on the Human Readiness Framework, with clear goals and a shared review.</p><a class="more" href="how-it-works.html#framework">Explore the framework</a></div></section>"""),

 dict(slug="individuals", label="Individual development", nav="Individuals", title="Individual coaching for career direction and growth | Hamrah Partners",
  desc="A structured, one-to-one development journey for people seeking clarity, confidence and direction, starting with a free 15-minute call.",
  h1="Find your direction, and grow into it.", lead="A structured, one-to-one journey for people who want more clarity, confidence and self-awareness.",
  cta=("Take the first step.", "Ask for a free 15-minute call. Tell us where you are now and what you are hoping for."),
  main=f"""<section class="wrap block split start"><h2>This may be for you if you</h2><div><ul class="cols flat"><li>Are moving from one career or stage to another</li><li>Feel uncertain about your professional direction</li><li>Want to understand your strengths and motivations</li><li>Want more confidence and self-awareness</li><li>Want to become a more effective leader</li><li>Are looking for growth that feels meaningful</li></ul></div></section>
  <section class="name"><div class="wrap"><h2 class="statement">A journey with structure, and room for you.</h2><p class="plain">Coaching here is more than advice. You do the discovering and the deciding. Your coach brings questions, structure, practice and accountability.</p></div></section>
  <section class="wrap block program"><h2>The 90-day journey</h2><p class="intro">Ten one-to-one sessions in two parts, and each one builds on the last. The person comes first, because it is hard to present yourself well before you know what you want to say.</p>
    <div class="phases">
      <div class="phase"><p class="role">First six weeks, one session a week</p><h3>Know yourself</h3><ul><li>Strengths, hopes and professional identity</li><li>The beliefs that hold you back</li><li>Confidence, and saying what you bring</li><li>U.S. workplace culture, if it is new to you</li><li>A clear direction and goals</li></ul></div>
      <div class="phase"><p class="role">Then four more sessions</p><h3>Move forward</h3><ul><li>Your story, resume and LinkedIn profile</li><li>Professional presence</li><li>A focused plan for your search or next move</li><li>Relationships, alumni and referrals</li><li>Choosing a few useful tools, including AI</li><li>A simple way to track progress</li></ul></div>
    </div><p class="after">Your goal may be leadership or personal growth rather than a new job. If so, we shape the second part around that.</p></section>
  <section class="wrap block split start flush"><h2>Start with a conversation</h2><div><p>It begins with a free {CALL} call. You can tell us where you are, ask questions and see if it feels right. There is no obligation to continue.</p><a class="button dark" href="contact.html">Ask for a free call</a></div></section>"""),

 dict(slug="insights", label="Insights", nav="Insights", title="Insights on education, work and human development | Hamrah Partners",
  desc="Short, sourced articles on the future of higher education, employability and the human capabilities that matter in the age of AI.",
  h1="Thinking about people and change.", lead="Short articles on education, work and human development, with sources you can check.",
  cta=("Continue the conversation.", "Tell us what you are seeing with your students or your team."),
  main="""<section class="wrap block pillars articles">
    <div class="split"><div><h2>Education in the age of AI</h2><p class="role">The future of higher education</p></div><div><p>AI can finish a task, but it can’t do the learning for us. The gap that opens, five changes in education, and the mindset they ask for.</p><a class="more" href="education-and-ai.html">Read the article</a></div></div>
    <div class="split"><div><h2>What does employable mean now?</h2><p class="role">Employability and the future of work</p></div><div><p>Employers want people who can use AI. They put communication, critical thinking and judgment first. What that means for a degree, a career center and a student.</p><a class="more" href="what-employable-means-now.html">Read the article</a></div></div>
    <div class="split"><div><h2>The capabilities that stay human</h2><p class="role">Self-awareness, leadership and lifelong learning</p></div><div><p>Why self-awareness and self-regulation belong in the same conversation as technology, and how people can build them.</p><a class="more" href="capabilities-that-stay-human.html">Read the article</a></div></div>
  </section>"""),

 dict(slug="education-and-ai", label="Insights", nav="Education in the age of AI", article=True, title="Education in the age of AI | Hamrah Partners",
  desc="AI can finish a task, but it can’t do the learning. The gap this opens for students, universities and employers, and the new mindset it asks for.",
  h1="Education in the age of AI.", lead="AI can finish a task. It can’t do the learning for us. That is the gap, and closing it takes a new mindset.",
  cta=("Let’s talk about your students.", "Tell us what you are seeing, and what you would like to be different."),
  main=f"""<section class="wrap block split even gap"><div><h2>The gap</h2><p>For generations, education prepared people for a world where knowledge and information were hard to come by. Today an explanation, a summary or a polished essay is seconds away.</p><p>So a good result no longer proves that someone has learned. With AI, students often produce better work. When the AI is taken away, as in an exam, that advantage tends to disappear or even reverse, according to studies reviewed by the OECD.</p><p>Traditional education is still relevant. What needs to evolve is how education, skills, work and human development fit together.</p></div>{CAROUSEL}</section>
  <section class="name"><div class="wrap"><h2 class="statement">A new mindset for all of us.</h2><p class="plain">The answer is not to avoid AI or to hand everything over to it. It is to use AI and keep doing the thinking.</p><div class="three">
      <div class="card"><h3>For students</h3><p>Use AI to go further, not to skip the learning. Ask better questions, check the answers and be able to explain your work.</p></div>
      <div class="card"><h3>For schools</h3><p>Look at how a student thinks, as well as what they hand in. Keep human guidance beside the technology.</p></div>
      <div class="card"><h3>For employers</h3><p>Ask people to show what they can do, and give them room to keep learning after they are hired.</p></div>
    </div></div></section>
  <section class="wrap block"><h2>Five changes in education</h2><div class="pillars shifts">
    <div class="split"><h3>From memorizing knowledge to applying it</h3><div><p>Explanations, summaries and research help are available almost instantly. The advantage is moving from having information to knowing what to do with it.</p><p>What matters more now:</p><ul><li>Asking meaningful questions</li><li>Checking if information is credible</li><li>Thinking critically and independently</li><li>Connecting ideas across subjects</li><li>Making sense of complex information</li><li>Solving real-world problems</li></ul><p class="role">The question now</p><p class="ask">How do schools make sure students understand what they are learning, and are not only producing impressive work with AI?</p></div></div>
    <div class="split"><h3>From one standard path to personal development</h3><div><p>People differ in their strengths, motivations, interests and goals. AI can adapt a lesson to each student. It can’t fully replace the human side of growing.</p><p>Students still need:</p><ul><li>Personal guidance and mentorship</li><li>Motivation and accountability</li><li>Time to reflect</li><li>Help seeing their own strengths</li><li>Guidance with personal and professional decisions</li></ul><p class="role">The question now</p><p class="ask">How can schools combine personalized technology with meaningful human guidance?</p></div></div>
    <div class="split"><h3>From assignments to demonstrated ability</h3><div><p>Essays, exams and take-home work say less about independent understanding when AI can write a strong answer. Universities are rethinking how they assess learning.</p><p>More ways to see what a student can do:</p><ul><li>Presentations and oral exams</li><li>Practical demonstrations</li><li>Real-world projects</li><li>Solving problems together</li><li>Critical reasoning</li><li>Reflection on how they learned</li></ul><p class="role">The question now</p><p class="ask">How can universities measure real learning and independent thinking?</p></div></div>
    <div class="split"><h3>From credentials to skills people can show</h3><div><p>A degree remains valuable. Employers also want evidence of what a person can do, through projects, portfolios, internships and real examples.</p><p>Being ready for work includes:</p><ul><li>Practical experience</li><li>Transferable skills</li><li>Communication</li><li>Problem-solving</li><li>Collaboration</li><li>Adaptability</li><li>Professional judgment</li></ul><p class="role">The question now</p><p class="ask">How can schools help students turn academic knowledge into professional value?</p></div></div>
    <div class="split"><h3>From one-time education to lifelong learning</h3><div><p>A degree is no longer the end of professional development. People will update what they know, build new skills and change direction more than once.</p><p class="role">The question now</p><p class="ask">How can schools prepare people for a lifetime of learning and change, as well as a first job?</p></div></div>
  </div></section>
  <section class="name"><div class="wrap"><h2 class="statement">The same gap, seen from three sides.</h2><p class="plain">Employers, students and universities each feel it in their own way.</p></div></section>
  <section class="wrap block"><ol class="steps long">
      <li><div><h2>Employers are asking for more</h2><p>Technical skill still counts, but the skills behind a job can change quickly. When employers read a resume, they look first for problem-solving, teamwork and work ethic. With AI, they want people who can judge when it helps and when it doesn’t.</p></div></li>
      <li><div><h2>Students feel the uncertainty</h2><p>Students are choosing a direction while the job market moves. They may wonder if their major will still matter, how to stand out when any resume can sound polished, and how to explain what they bring. A capable student can lose confidence.</p></div></li>
      <li><div><h2>Universities are stretched</h2><p>Courses take time to change, and students need guidance today. Rules on AI can differ from one class to the next. Faculty and advisors are learning too, and they have only so many hours in a week.</p></div></li>
    </ol></section>
  <section class="wrap block split start flush"><h2>How Hamrah helps</h2><div><p>We work on the human side of this change, the part technology can’t fully replace. Our programs give students guidance, accountability and time to reflect.</p><ul><li>See their strengths and what they bring</li><li>Build the confidence to explain their work</li><li>Choose a direction and make decisions</li><li>Turn what they studied into value an employer can see</li></ul><a class="more" href="universities.html">See our work with universities</a></div></section>
  {sources('<li>OECD, <a href="https://www.oecd.org/en/publications/oecd-digital-education-outlook-2026_062a7394-en.html">Digital Education Outlook 2026</a>, as summarized by the European Union’s <a href="https://digital-skills-jobs.europa.eu/en/latest/news/oecd-digital-education-outlook-2026-how-generative-ai-can-support-learning-when-used">Digital Skills and Jobs Platform</a>. The finding is about general-purpose AI tools. Tools designed for teaching show more lasting benefits.</li>', SOURCES)}"""),

 dict(slug="what-employable-means-now", label="Insights", nav="What does employable mean now?", article=True, title="What does employable mean now? | Hamrah Partners",
  desc="Employers want people who can use AI, but rate communication, critical thinking and adaptability higher. What that means for students and universities.",
  h1="What does employable mean now?", lead="AI has changed the question. The answer is more human than many people expect.",
  cta=("Let’s talk about your students.", "Tell us how your institution thinks about employability today."),
  main=f"""<article class="wrap block prose">
    <p class="first">For a long time, employability had a simple shape: a degree, a good resume and the right technical skills. Each of those still counts. None of them is enough alone.</p>
    <h2>Human skills come first</h2>
    <p>In a 2026 survey of 2,500 U.S. employers by Lumina Foundation and Gallup, 83% rated communication as very important in a first-time hire. Critical thinking followed at 68% and adaptability at 65%. Facility with AI tools was at 30%.</p>
    <p>That doesn’t make AI unimportant. In the same study, 68% of employers said AI has changed the skills they look for in entry-level hires. It suggests that knowing a tool is expected to sit on top of something deeper.</p>
    <h2>Judgment is the AI skill</h2>
    <p>The National Association of Colleges and Employers asked employers which AI abilities they value. The most valued was knowing when AI should and should not be used, chosen by 79%. That is a question of judgment, and judgment grows through practice, feedback and reflection.</p>
    <h2>A degree opens the conversation</h2>
    <p>Employers have not given up on degrees. In the Lumina and Gallup study, 73% expect a degree to hold or gain value because of AI, yet only about half agree that it reliably signals readiness for a job. More employers now look for evidence of skills: 70% of those surveyed by NACE use skills-based hiring for entry-level roles, and fewer than 40% of students said they were familiar with the term.</p>
    <h2>What this asks of us</h2>
    <p><strong>Of students:</strong> learn to describe what you did, how you thought and what you would do differently. That is evidence of skill.</p>
    <p><strong>Of universities:</strong> give students structured time to connect what they study with who they are becoming. Career services can’t do this alone in a short appointment.</p>
    <p><strong>Of employers:</strong> ask people to show how they think, and keep developing them after they are hired.</p>
    <p>Seen this way, being employable is less about matching a job description and more about being ready to learn, relate and decide as the description changes.</p>
  </article>
  {sources(
   source("Lumina Foundation and Gallup", "What Employers Value", "https://www.gallup.com/analytics/717263/what-employers-value.aspx", "2026."),
   source("NPR", "New hires need critical thinking skills more than AI tricks, companies say", "https://www.kpbs.org/news/education/2026/12/02/new-hires-need-critical-thinking-skills-more-than-ai-tricks-companies-say", "December 2026. The source for the figures on communication, critical thinking, adaptability and AI tools in the same study."),
   source("National Association of Colleges and Employers", "Job Outlook 2027", "https://www.naceweb.org/research/reports/job-outlook/2027/", "November 2026. Survey of 311 employers."),
   source("National Association of Colleges and Employers", "Skills-based hiring grows, but college students don’t fully understand it", "https://naceweb.org/about-us/press/2026/skills-based-hiring-grows-but-college-students-dont-fully-understand-it", "January 2026. Surveys of 183 employers and of college students, 2025."))}"""),

 dict(slug="capabilities-that-stay-human", label="Insights", nav="The capabilities that stay human", article=True, title="The capabilities that stay human | Hamrah Partners",
  desc="Why self-awareness, self-regulation and lifelong learning belong in the same conversation as AI, for students, professionals and leaders.",
  h1="The capabilities that stay human.", lead="As tools do more, knowing yourself becomes practical.",
  cta=("Let’s talk about your people.", "Tell us what they are facing and what you hope they will be able to do."),
  main=f"""<article class="wrap block prose">
    <p class="first">Self-awareness can sound like a private matter, something to work on after the real skills are in place. Employers seem to see it differently.</p>
    <h2>Employers already name them</h2>
    <p>The World Economic Forum asked more than 1,000 companies which skills are core to their workforce. Analytical thinking came first. Resilience, flexibility and agility came second, followed by leadership and social influence. Creative thinking was fourth, and motivation and self-awareness fifth.</p>
    <p>The same report lists AI and big data as the fastest-growing skills. The two findings fit together. As technology takes on more of the task, the person’s part shifts toward direction, judgment and relationships.</p>
    <h2>Why self-regulation matters more with AI</h2>
    <p>A tool that always has an answer makes it easy to stop thinking too soon. Studies reviewed by the OECD found that students often do better work with general-purpose AI, and that the advantage tends to disappear or reverse when the tool is taken away. Handing over the thinking can weaken engagement and long-term skill.</p>
    <p>Using AI well therefore takes self-management: noticing when you are avoiding effort, choosing to struggle a little longer, and checking an answer that sounds right.</p>
    <h2>The human part of education and work</h2>
    <p>The 2026 EDUCAUSE Horizon Report, as covered by Government Technology, calls on institutions to invest in the human parts of education that AI cannot replace, including mentoring and judgment. We think the same is true at work. People learn to lead by being listened to, challenged and trusted.</p>
    <h2>Where to begin</h2>
    <p><strong>Notice.</strong> After a hard conversation or a finished project, write down what you did well and what you avoided.</p>
    <p><strong>Ask.</strong> Invite one person you trust to tell you how you come across.</p>
    <p><strong>Choose.</strong> Decide on one thing to do differently next week, and tell someone.</p>
    <p>These are small steps, and they are also a way to keep learning for life. They sit at the heart of our <a href="how-it-works.html#framework">Human Readiness Framework</a>, which connects self-awareness and self-regulation with agency, adaptability, connection and purposeful action.</p>
  </article>
  {sources(
   source("World Economic Forum", "The Future of Jobs Report 2025, skills outlook", "https://www.weforum.org/publications/the-future-of-jobs-report-2025/in-full/3-skills-outlook/", "January 2025."),
   '<li>OECD, <a href="https://www.oecd.org/en/publications/oecd-digital-education-outlook-2026_062a7394-en.html">Digital Education Outlook 2026</a>, as summarized by the European Union’s <a href="https://digital-skills-jobs.europa.eu/en/latest/news/oecd-digital-education-outlook-2026-how-generative-ai-can-support-learning-when-used">Digital Skills and Jobs Platform</a>. The finding is about general-purpose AI tools. Tools designed for teaching show more lasting benefits.</li>',
   source("Government Technology", "coverage of the 2026 EDUCAUSE Horizon Report, Teaching and Learning Edition", "https://www.govtech.com/education/higher-ed/educause-horizon-report-finds-ai-reshaping-trust-future-of-learning", '2026. <a href="https://library.educause.edu/resources/2026/5/2026-educause-horizon-report-teaching-and-learning-edition">The report itself</a> is on the EDUCAUSE website.'))}"""),

 dict(slug="contact", label="Contact", nav="Contact", title="Start a conversation | Hamrah Partners",
  desc="Write to Hamrah Partners about a university partnership, development for your organization, or a free 15-minute call for yourself.",
  h1="Start a conversation.", lead="Tell us a little about your situation, and we will suggest a time to talk.",
  main=f"""<section class="wrap block"><h2>Choose where to begin</h2><div class="three paths ask">
      <div class="card"><h3>Universities and educational institutions</h3><p>It helps to include:</p><ul><li>Your school and role</li><li>Who your students are, and roughly how many</li><li>What you would like to be different for them</li><li>When you hope to start</li></ul><a class="button dark" href="{mail("University partnership", "School and role:\n\nOur students, and roughly how many:\n\nWhat we would like to be different for them:\n\nWhen we hope to start:\n")}">Write about a partnership</a></div>
      <div class="card"><h3>Organizations and corporations</h3><p>It helps to include:</p><ul><li>Your organization and role</li><li>What is changing for your people</li><li>The group you have in mind</li><li>What you have already tried</li></ul><a class="button dark" href="{mail("Development for our organization", "Organization and role:\n\nWhat is changing for our people:\n\nThe group we have in mind:\n\nWhat we have already tried:\n")}">Write about your team</a></div>
      <div class="card"><h3>Individuals and professionals</h3><p>For a free {CALL} call, tell us:</p><ul><li>Where you are now</li><li>What you are hoping for</li><li>What feels hardest right now</li><li>A few times that suit you, with your time zone</li></ul><a class="button dark" href="{mail("Free intro call", "Where I am now:\n\nWhat I am hoping for:\n\nWhat feels hardest right now:\n\nTimes that suit me, and my time zone:\n")}">Ask for a free call</a></div>
    </div><p class="after">The buttons open your email app with these questions filled in. You can also write directly to <a href="mailto:{MAIL}">{MAIL}</a>.</p></section>
  <section class="name"><div class="wrap"><h2>What happens next</h2><p class="plain">We’ll set up a first conversation to hear about your goals. If it feels like a good fit, we’ll suggest a simple plan for you to look at.</p></div></section>"""),
]
# Old addresses that still work: they send visitors to the new page.
MOVED = {"who-we-help": "universities"}
