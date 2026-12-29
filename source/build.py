"""Builds the Hamrah site: python3 build.py <site folder> <preview html file>. The site folder already holds img/ and fonts/."""
import sys, re, json, pathlib
SITE, PREVIEW = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
HERE = pathlib.Path(__file__).parent
MAIL = "hello@hamrahpartners.com"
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
 dict(slug="index", label="Human development, leadership and career readiness", nav="Home", title="Hamrah Partners | Career readiness and leadership coaching",
  desc="Hamrah Partners helps universities turn capable students into confident professionals, with career readiness coaching in groups and one to one.",
  h1="Turning capable students into confident professionals.", line="Bridging education and the world of work.", lead="We partner with universities and organizations to develop the confidence, capabilities and leadership skills people need in a changing world of work. Our first program helps students see what they bring, say it clearly and act on it.",
  buttons=True,
  main='''<section class="wrap block split proof intro-split"><h2>AI has opened a gap in education</h2><div><p>A student can now produce impressive work in minutes. That doesn’t always mean they have learned the skill behind it, can explain it, or can use it at work.</p><p class="fact"><strong>With AI,</strong> students often produce better work. When the AI is taken away, that advantage tends to disappear or even reverse, according to studies reviewed by the OECD. <a href="education-and-ai.html">See the sources</a></p></div></section>
  <section class="wrap block"><h2>It asks all of us for a new mindset</h2><div class="three">
      <div class="card"><h3>From memorizing to applying</h3><p>Answers are easy to get. Asking good questions, checking what you find and using it on real problems matter more.</p></div>
      <div class="card"><h3>From credentials to real skills</h3><p>A degree remains valuable. Students also need to show what they can do, and explain it.</p></div>
      <div class="card"><h3>From one degree to lifelong learning</h3><p>The first job is one step. People will keep learning and changing direction.</p></div>
    </div><a class="more" href="education-and-ai.html">See what is changing, and what helps</a></section>
  <section class="wrap block split proof"><h2>The space between a degree and a career</h2><div><p>Students can know a great deal and still struggle to explain it. They can be capable and not feel it. They can have a goal and not know the first step. Our coaching works in that space, alongside the career services you already offer.</p></div></section>
  <section class="wrap block"><h2>What we do</h2><div class="three">
      <div class="card"><h3>Education and career development</h3><p>Helping universities prepare students for a changing world of work.</p></div>
      <div class="card"><h3>Leadership and organizational development</h3><p>Helping organizations develop leaders who can navigate complexity and lead people effectively.</p></div>
      <div class="card"><h3>Individual growth and coaching</h3><p>Helping individuals build meaningful careers and lives.</p></div>
    </div><a class="more" href="who-we-help.html">See what each one includes</a></section>
  <section class="name"><div class="wrap"><h2 class="statement">We don’t lead the way. We&nbsp;walk&nbsp;alongside.</h2><p class="plain">Hamrah means companion. The most meaningful progress isn’t about being told where to go. It’s about discovering where you want to go, and having the support to get there.</p></div></section>
  <section class="wrap block"><h2>How it works</h2><ol class="three steps">
      <li><h3>Plan</h3><p>We learn about your students and agree on what success looks like.</p></li>
      <li><h3>Coach</h3><p>Students meet with a coach in groups and one to one.</p></li>
      <li><h3>Review</h3><p>We share what we learned and adjust the program with you.</p></li>
    </ol><a class="more" href="how-it-works.html">Read about each step</a></section>
  <section class="wrap block split proof"><h2>For individuals</h2><div><p>Not coming through a school? Students and recent graduates can take the same 90-day program one to one: six coaching sessions on confidence and direction, then four career strategy sessions on the job search. It starts with a free <span class="keep">15-minute</span> call.</p><a class="button dark" href="contact.html">Ask for a free intro call</a></div></section>
  <section class="wrap block split proof"><h2>Built on real university experience</h2><div><p>Before founding Hamrah Partners, Atiyeh worked with Carnegie Mellon University students as a career consultant, from July to December 2026. That hands-on work shaped the approach Hamrah brings to universities today.</p><a class="more" href="about.html">Meet Atiyeh</a></div></section>'''),
 dict(slug="who-we-help", label="Who we help", nav="Who we help", title="Career readiness programs for universities | Hamrah Partners",
  desc="Career readiness coaching for university career centers, graduate and technology programs, bootcamps and institutes, and for students and recent graduates.",
  h1="Universities, organizations and people.", lead="Each one has its own pace and goals. We start from yours.",
  main=f'''<section class="wrap block pillars">
    <div class="split"><div><h2>Education and career development</h2><p class="role">Starting with our 90-day program</p></div><div><p>Helping universities prepare students for a changing world of work.</p><ul><li>Career readiness programs</li><li>Leadership development for students</li><li>Coaching and mentorship programs</li><li><a href="education-and-ai.html">Future of work and AI readiness</a></li></ul><a class="more" href="how-it-works.html">See the 90-day program</a></div></div>
    <div class="split"><div><h2>Leadership and organizational development</h2><p class="role">Open for first conversations</p></div><div><p>Helping organizations develop leaders who can navigate complexity and lead people effectively. We are shaping this work now, and we welcome a conversation about what your team needs.</p><ul><li>Leadership coaching</li><li>Emerging leader programs</li><li>Team development</li><li>Organizational culture and transformation</li></ul><a class="more" href="contact.html">Talk with us about your team</a></div></div>
    <div class="split"><div><h2>Individual growth and coaching</h2><p class="role">Open now for students and recent graduates</p></div><div><p>Helping individuals build meaningful careers and lives. Students and recent graduates can take the 90-day program one to one, starting with a free <span class="keep">15-minute</span> call. For anything else here, write to us and we will talk it through.</p><ul><li>Career transitions</li><li>Personal and professional mastery</li><li>Executive and professional coaching</li><li>Confidence, purpose and self-discovery</li></ul><a class="button dark" href="contact.html">Ask for a free intro call</a></div></div>
  </section>
  <section class="name"><div class="wrap"><h2 class="statement">Education is where we start.</h2><p class="plain">Our first program is for students, and it can be shaped to fit the place where they learn.</p></div></section>
  <section class="wrap block rows">
    <article><div class="panel peach">{art("bootcamp")}</div><div><h2>Graduate and technology programs</h2><p>Your students have the technical skills. We help them explain their work, find their place on a team and grow into leaders.</p><ul><li>Practice telling their own story to employers</li><li>U.S. workplace culture, especially for international students</li><li>A clear direction and goals</li></ul></div></article>
    <article><div class="panel">{art("university")}</div><div><h2>University career centers</h2><p>Your advisors know their students well, but there are only so many hours in a week. We add coaching time beside them, so students arrive ready to use what you offer.</p><ul><li>Works alongside your advisors, not in place of them</li><li>One-to-one time for students who need it</li><li>Planned around your academic calendar</li></ul></div></article>
    <article><div class="panel">{art("institute")}</div><div><h2>Bootcamps and institutes</h2><p>Your students may be moving fast, changing fields or starting over in a new place. We shape the same program around who they are and what you want for them.</p><ul><li>Support that continues into the job search</li><li>Can start small, with one group</li><li>Adjusted with you as we learn</li></ul></div></article>
  </section>'''),
 dict(slug="how-it-works", label="How it works", nav="How it works", title="90-day career coaching program for students | Hamrah Partners",
  desc="Ten coaching sessions over 90 days: six on confidence, U.S. workplace culture and direction, then four on resumes, LinkedIn and the job search.",
  h1="Plan, coach, review.", lead="Three simple steps, taken together with your team.",
  main=f'''<section class="wrap block"><ol class="steps long">
      <li><div><h2>Plan</h2><p>We meet with your team to learn who your students are, where they get stuck and what success would look like. Together we choose the group, the dates and the goals.</p></div></li>
      <li><div><h2>Coach</h2><p>Students learn together in groups and meet with a coach one to one. Each student works on their own next step.</p></div></li>
      <li><div><h2>Review</h2><p>We share what we learned with your team, while keeping what students tell their coach private. Then we decide with you what to change and what to do next.</p></div></li>
    </ol></section>
  <section class="name"><div class="wrap two"><div><h2>In a group</h2><p>Students practice together, hear how others are doing it and find out they are not the only one with doubts.</p></div><div><h2>One to one</h2><p>A private conversation about one student’s goals, questions and next step.</p></div></div></section>
  <section class="wrap block split proof intro-split"><h2>The person first, then the job search</h2><div><p>A strong resume starts with knowing what you want to say. That is why six sessions on identity, confidence and direction come before four on the job search.</p></div></section>
  <section class="wrap block program"><h2>A 90-day program</h2><p class="intro">Workshops teach the basics, but one size doesn’t fit every student. Our program has ten coaching sessions in two parts, and each session builds on the last. It opens with a free <span class="keep">15-minute</span> call about the student’s goals. Schools can offer it to a group of students, and individuals can take it one to one.</p>
    <div class="phases">
      <div class="phase"><p class="role">First six weeks, one session a week</p><h3>Know yourself</h3><ul><li>Strengths, hopes and professional identity</li><li>The beliefs that hold a student back</li><li>Confidence, and saying what you bring</li><li>U.S. workplace culture, especially for international students</li><li>A clear direction and goals</li></ul></div>
      <div class="phase"><p class="role">Then four more sessions</p><h3>Take it to the job market</h3><ul><li>Resume and LinkedIn profile</li><li>Personal brand and online presence</li><li>A focused job search plan</li><li>Alumni, relationships and referrals</li><li>Choosing a few useful tools, including AI</li><li>A simple way to track applications</li></ul></div>
    </div><p class="after">Students reflect and practice between sessions, so they come ready to take part.</p></section>'''),
 dict(slug="about", label="About", nav="About", title="Atiyeh Keshavarz, founder and coach | Hamrah Partners",
  desc="Meet Atiyeh Keshavarz, the coach and technology professional who founded Hamrah Partners, and read about our vision, mission and philosophy.",
  h1="Someone beside you.", lead="Hamrah means companion: someone who walks the path with you. That is how we think about coaching.",
  main=f'''<section class="wrap block split bio"><div class="portrait"><img class="photo" src="img/atiyeh.jpg" alt="Atiyeh Keshavarz, smiling" width="800" height="1000"><p>Before Hamrah, Atiyeh worked with Carnegie Mellon University students as a career consultant, July to December 2026.</p></div>
    <div><h2>Atiyeh Keshavarz</h2><p class="role">Founder &amp; Managing Partner, HAMRAH Partners</p><p>Atiyeh Keshavarz is a technology and strategy professional, career development advocate, and coach passionate about helping individuals and organizations navigate change, unlock potential, and build meaningful futures.</p><p>With experience spanning technology, enterprise operations, cross-functional program leadership, and higher education, Atiyeh brings a unique perspective at the intersection of people, technology, and organizational transformation.</p><p>Having worked in the technology industry and contributed to career development initiatives in higher education, she understands the evolving challenges facing today’s workforce, educational institutions, and organizations.</p><p>Her approach combines strategic thinking, human-centered leadership, and a deep belief in the power of continuous learning and development.</p><p>Through HAMRAH Partners, Atiyeh aims to bridge the gap between education and industry, connect people with opportunities, and help organizations and individuals thrive in an increasingly complex and technology-driven world.</p><p class="first">She believes meaningful progress happens when people, purpose, and opportunity move forward together.</p></div></section>
  <section class="name"><div class="wrap two"><div><h2>Our vision</h2><p>A world where people and organizations realize their full potential, embrace change, and shape a more meaningful and human-centered future.</p></div><div><h2>Our mission</h2><p>Hamrah Partners empowers people and organizations to navigate change, unlock human potential, and grow with clarity, confidence, and purpose.</p></div></div></section>
  <section class="wrap block program"><h2>Our philosophy</h2><p class="intro">We believe growth is not a journey people need to take alone. It happens through meaningful partnerships, thoughtful guidance, and the courage to move forward. We don’t prescribe paths or define success for others.</p><div class="three">
      <div class="card"><h3>Human</h3><p>People are more than their resumes, titles, and professional achievements.</p></div>
      <div class="card"><h3>Growth</h3><p>Meaningful development requires self-awareness, reflection, and intentional action.</p></div>
      <div class="card"><h3>Partnership</h3><p>Transformation happens through meaningful relationships, not one-size-fits-all solutions.</p></div>
    </div></section>'''),
 dict(slug="education-and-ai", label="Our perspective", nav="Education and AI", title="Education in the age of AI | Hamrah Partners",
  desc="AI can finish a task, but it can’t do the learning. The gap this opens for students, universities and employers, and the new mindset it asks for.",
  h1="Education in the age of AI.", lead="AI can finish a task. It can’t do the learning for us. That is the gap, and closing it takes a new mindset.",
  main=f'''<section class="wrap block split proof intro-split"><h2>The gap</h2><div><p>For generations, education prepared people for a world where knowledge and information were hard to come by. Today an explanation, a summary or a polished essay is seconds away.</p><p>So a good result no longer proves that someone has learned. Completing a task with AI and building the skill behind it are two different things.</p><p class="fact"><strong>57%</strong> of U.S. college students use AI in their coursework every day or every week. <a href="#source-1">Source 1</a></p><p class="fact"><strong>With AI,</strong> students often produce better work. When the AI is taken away, as in an exam, that advantage tends to disappear or even reverse, according to studies reviewed by the OECD. <a href="#source-2">Source 2</a></p><p>Traditional education is still relevant. What needs to evolve is how education, skills, work and human development fit together.</p></div></section>
  <section class="name"><div class="wrap"><h2 class="statement">A new mindset for all of us.</h2><p class="plain">The answer is not to avoid AI or to hand everything over to it. It is to use AI and keep doing the thinking.</p><div class="three">
      <div class="card"><h3>For students</h3><p>Use AI to go further, not to skip the learning. Ask better questions, check the answers and be able to explain your work.</p></div>
      <div class="card"><h3>For schools</h3><p>Look at how a student thinks, as well as what they hand in. Keep human guidance beside the technology.</p></div>
      <div class="card"><h3>For employers</h3><p>Ask people to show what they can do, and give them room to keep learning after they are hired.</p></div>
    </div></div></section>
  <section class="wrap block"><h2>Five changes in education</h2><div class="pillars shifts">
    <div class="split"><h3>From memorizing knowledge to applying it</h3><div><p>Explanations, summaries and research help are available almost instantly. The advantage is moving from having information to knowing what to do with it.</p><p>What matters more now:</p><ul><li>Asking meaningful questions</li><li>Checking if information is credible</li><li>Thinking critically and independently</li><li>Connecting ideas across subjects</li><li>Making sense of complex information</li><li>Solving real-world problems</li></ul><p class="role">The question now</p><p class="ask">How do schools make sure students understand what they are learning, and are not only producing impressive work with AI?</p></div></div>
    <div class="split"><h3>From one standard path to personal development</h3><div><p>People differ in their strengths, motivations, interests and goals. AI can adapt a lesson to each student. It can’t fully replace the human side of growing.</p><p>Students still need:</p><ul><li>Personal guidance and mentorship</li><li>Motivation and accountability</li><li>Time to reflect</li><li>Help seeing their own strengths</li><li>Guidance with personal and professional decisions</li></ul><p class="role">The question now</p><p class="ask">How can schools combine personalized technology with meaningful human guidance?</p></div></div>
    <div class="split"><h3>From assignments to demonstrated ability</h3><div><p>Essays, exams and take-home work say less about independent understanding when AI can write a strong answer. Universities are rethinking how they assess learning.</p><p>More ways to see what a student can do:</p><ul><li>Presentations and oral exams</li><li>Practical demonstrations</li><li>Real-world projects</li><li>Solving problems together</li><li>Critical reasoning</li><li>Reflection on how they learned</li></ul><p class="role">The question now</p><p class="ask">How can universities measure real learning and independent thinking?</p></div></div>
    <div class="split"><h3>From credentials to skills people can show</h3><div><p>A degree remains valuable. Employers also want evidence of what a person can do, through projects, portfolios, internships and real examples.</p><p>Being ready for work includes:</p><ul><li>Practical experience</li><li>Transferable skills</li><li>Communication</li><li>Problem-solving</li><li>Collaboration</li><li>Adaptability</li><li>Professional judgment</li></ul><p class="fact"><strong>70%</strong> of employers in a U.S. survey use skills-based hiring for entry-level jobs, up from 65% a year earlier. <a href="#source-3">Source 3</a></p><p class="role">The question now</p><p class="ask">How can schools help students turn academic knowledge into professional value?</p></div></div>
    <div class="split"><h3>From one-time education to lifelong learning</h3><div><p>A degree is no longer the end of professional development. People will update what they know, build new skills and change direction more than once.</p><p class="fact"><strong>59</strong> of every 100 workers worldwide are expected to need new or updated skills by 2030. <a href="#source-4">Source 4</a></p><p class="role">The question now</p><p class="ask">How can schools prepare people for a lifetime of learning and change, as well as a first job?</p></div></div>
  </div></section>
  <section class="name"><div class="wrap"><h2 class="statement">The same gap, seen from three sides.</h2><p class="plain">Employers, students and universities each feel it in their own way.</p></div></section>
  <section class="wrap block"><ol class="steps long">
      <li><div><h2>Employers are asking for more</h2><p>Technical skill still counts, but the skills behind a job can change quickly. When employers read a resume, they look first for problem-solving, teamwork and work ethic. With AI, they want people who can judge when it helps and when it doesn’t.</p><p class="fact"><strong>39%</strong> of workers’ core skills will change by 2030, employers expect. <a href="#source-4">Source 4</a></p><p class="fact"><strong>79%</strong> of employers value knowing when AI should and should not be used, more than any other AI skill. <a href="#source-5">Source 5</a></p></div></li>
      <li><div><h2>Students feel the uncertainty</h2><p>Students are choosing a direction while the job market moves. They may wonder if their major will still matter, how to stand out when any resume can sound polished, and how to explain what they bring. A capable student can lose confidence.</p><p class="fact"><strong>42%</strong> of U.S. bachelor’s degree students have thought at least a fair amount about changing their major because of AI. <a href="#source-6">Source 6</a></p></div></li>
      <li><div><h2>Universities are stretched</h2><p>Courses take time to change, and students need guidance today. Rules on AI can differ from one class to the next. Faculty and advisors are learning too, and they have only so many hours in a week.</p><p class="fact"><strong>63%</strong> of faculty in one survey said their school’s spring 2025 graduates were not very or not at all prepared to use generative AI at work. <a href="#source-7">Source 7</a></p></div></li>
    </ol></section>
  <section class="wrap block split proof how-help"><h2>How Hamrah helps</h2><div><p>We work on the human side of this change, the part technology can’t fully replace. In our 90-day program, a coach gives each student guidance, accountability and time to reflect.</p><ul><li>See their strengths and what they bring</li><li>Build the confidence to explain their work</li><li>Choose a direction and make decisions</li><li>Turn what they studied into value an employer can see</li></ul><a class="more" href="how-it-works.html">See the 90-day program</a></div></section>
  <section class="wrap block sources"><h2>Sources</h2><ol>
      <li id="source-1">Lumina Foundation and Gallup, <a href="https://www.luminafoundation.org/wp-content/uploads/2026/04/Lumina-Foundation-Gallup-SOHE_AI_Report.pdf">AI in Higher Education: Widespread Use, Unclear Rules</a>, 2026. Web survey of 3,801 students, October 2025.</li>
      <li id="source-2">OECD, <a href="https://www.oecd.org/en/publications/oecd-digital-education-outlook-2026_062a7394-en.html">Digital Education Outlook 2026</a>, as summarized by the European Union’s <a href="https://digital-skills-jobs.europa.eu/en/latest/news/oecd-digital-education-outlook-2026-how-generative-ai-can-support-learning-when-used">Digital Skills and Jobs Platform</a>. The finding is about general-purpose AI tools. Tools designed for teaching show more lasting benefits.</li>
      <li id="source-3">National Association of Colleges and Employers, <a href="https://naceweb.org/about-us/press/2026/skills-based-hiring-grows-but-college-students-dont-fully-understand-it">Job Outlook 2026</a>, January 2026. Survey of 183 employers, August to September 2025.</li>
      <li id="source-4">World Economic Forum, <a href="https://www.weforum.org/publications/the-future-of-jobs-report-2025/in-full/3-skills-outlook/">The Future of Jobs Report 2025</a> and its <a href="https://www.weforum.org/press/2025/01/future-of-jobs-report-2025-78-million-new-job-opportunities-by-2030-but-urgent-upskilling-needed-to-prepare-workforces/">press release</a>. Survey of more than 1,000 companies in 55 economies.</li>
      <li id="source-5">National Association of Colleges and Employers, <a href="https://www.naceweb.org/research/reports/job-outlook/2027/">Job Outlook 2027</a>, November 2026. Survey of 311 employers, August to September 2026. Also the source for what employers look for on a resume.</li>
      <li id="source-6">Gallup, <a href="https://news.gallup.com/poll/704087/college-students-weigh-impact-majors-careers.aspx">College Students Weigh AI’s Impact on Majors and Careers</a>, April 2026. From the same October 2025 survey as source 1.</li>
      <li id="source-7">Elon University and AAC&amp;U, <a href="https://www.elon.edu/u/news/2026/01/21/elon-aacu-national-survey-95-of-college-faculty-fear-student-overreliance-on-ai/">survey of college faculty</a>, January 2026. 1,057 faculty took part. It is not a representative sample of all faculty.</li>
    </ol></section>'''),
 dict(slug="contact", label="Contact", nav="Talk with us", title="Contact us about career coaching | Hamrah Partners",
  desc="Write to Hamrah Partners about coaching for your students or your team, or ask for a free 15-minute intro call for yourself.",
  h1="Let’s talk about what’s next.", lead="Write to us about your students, your team or your own next step. Email is the best way to start.",
  main=f'''<section class="wrap block split even"><div><h2>For schools and organizations</h2><p>It helps to include:</p><ul><li>Your school, program or organization</li><li>Who your students or team are, and roughly how many</li><li>What you would like to be different for them</li><li>When you hope to start</li></ul><a class="button dark" href="mailto:{MAIL}?subject=Working%20with%20Hamrah">{MAIL}</a></div>
    <div><h2>For individuals</h2><p>Ask for a free <span class="keep">15-minute</span> intro call. It helps to include:</p><ul><li>What you are studying, or when you graduated</li><li>The kind of work you hope to do</li><li>What feels hardest right now</li><li>A few times that suit you</li></ul><a class="button dark" href="mailto:{MAIL}?subject=Free%20intro%20call">{MAIL}</a></div></section>
  <section class="name"><div class="wrap"><h2>What happens next</h2><p class="plain">We’ll set up a first conversation to hear about your goals. If it feels like a good fit, we’ll suggest a simple plan for you to look at.</p></div></section>'''),
]
def header(cur):
    links = "".join(f'<a class="link" href="{p["slug"]}.html"{" aria-current=page" if p["slug"]==cur else ""}>{p["nav"]}</a>' for p in PAGES[1:4])
    return f'''<header class="wrap top"><a class="home" href="index.html"><img class="logo" src="img/logo-on-dark.svg" alt="Hamrah Partners, home" width="240" height="58"></a>
  <nav aria-label="Main">{links}</nav><a class="button light" href="contact.html"{" aria-current=page" if cur=="contact" else ""}>Contact</a></header>'''
START = '<a class="button light" href="contact.html">Start a conversation<svg class="arrow" viewBox="0 0 18 14" aria-hidden="true"><path d="M1 7H17M11 1L17 7L11 13"/></svg></a>'
def eyebrow(t): return f'<p class="eyebrow">{t}</p>'
CTA = f'''<section class="contact"><img class="ribbons" src="img/companions.svg" alt="Two people walking up a path together, one wearing a graduation cap" width="1336" height="290"><div class="wrap">{eyebrow("Get in touch")}<h2>Let’s talk about your program.</h2><p class="lead">Tell us about your goals and what comes next, for your students, your team or you.</p>{START}</div></section>'''
FOOT = f'''<footer><div class="wrap"><img class="logo" src="img/logo-on-dark.svg" alt="Hamrah Partners" width="240" height="58">
  <nav aria-label="Footer">{"".join(f'<a href="{p["slug"]}.html">{"Contact" if p["slug"]=="contact" else p["nav"]}</a>' for p in PAGES)}</nav>
  <div><p class="tagline">We help people and organizations move forward with purpose.</p><p class="small">© 2026 Hamrah Partners</p></div></div></footer>'''
def body(p):
    buttons = f'<div class="buttons">{START}<a class="button outline" href="how-it-works.html">Our approach</a></div>' if p.get("buttons") else ""
    if p.get("buttons"): pic = '<img class="talking" src="img/talking.svg" alt="Two people facing each other, joining hands" width="1500" height="640">'
    else: pic = '<img class="ribbons" src="img/ribbons-open.svg" alt="" width="1200" height="420">'
    inner = "" if p.get("buttons") else " inner"
    line = f'<p class="line-two">{p["line"]}</p>' if p.get("line") else ""
    hero = f'<section class="hero"><div class="wrap">{eyebrow(p["label"])}<h1>{p["h1"]}</h1>{line}<p>{p["lead"]}</p>{buttons}</div></section>'
    s = p["slug"]
    return f'''<a class="skip" href="#main-{s}">Skip to content</a>
<div class="open{inner}">
{pic}
{header(s)}
{hero}
</div>
<main id="main-{s}">
  {p["main"]}
  {"" if s=="contact" else CTA}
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
<meta property="og:type" content="website">
<meta property="og:site_name" content="Hamrah Partners">
<meta property="og:title" content="{share}">
<meta property="og:description" content="{p["desc"]}">
<meta property="og:url" content="{url(p["slug"])}">
<meta property="og:image" content="https://hamrahpartners.com/img/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Hamrah Partners: Turning capable students into confident professionals.">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#3A1B2E">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="stylesheet" href="style.css">
{data(p["slug"])}</head>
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
<meta name="claude:search" content="Website preview for Hamrah Partners, a human development and career readiness firm for universities, bootcamps and institutes. Six pages: home, who we help, how it works, about, education and AI, and contact, with a photo and bio of the founder on the about page. White serif headlines on a berry and coral gradient with flowing ribbons and a gold and a cream figure joining hands, then cream and peach sections.">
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
