---
layout: archive
title: "CV"
permalink: /cv/
author_profile: false
description: "CV of Keane Lucas: PhD in Electrical and Computer Engineering from Carnegie Mellon, now a Member of Technical Staff on Anthropic's Frontier Red Team."
redirect_from:
  - /resume
  - /Resume
  - /CV
---
{% include base_path %}{% assign author = site.author %}
<div class="cv">
<header class="cv-head">
<p class="cv-head__eyebrow">Curriculum vitae</p>
<img class="cv-head__photo" src="{{ base_path }}/images/{{ author.avatar }}" width="460" height="460" alt="Portrait of Keane Lucas" decoding="async">
<div class="cv-head__body">
<h1 class="cv-head__name">{{ author.name }}</h1>
<p class="cv-head__role"><span class="cv-head__part">Anthropic Frontier Red Team |</span> <span class="cv-head__part">Carnegie Mellon PhD |</span> <span class="cv-head__part">Air Force Academy Grad</span></p>
<p class="cv-head__bg">PhD in Electrical and Computer Engineering, Carnegie Mellon University, 2024. Former US Air Force&nbsp;Captain.</p>
<p class="cv-head__contact cv-print-only">cv@keanelucas.com &middot; keanelucas.com</p>
</div>
<ul class="cv-head__actions">
<li><a class="cv-btn cv-btn--primary" href="{{ base_path }}/files/keane-lucas-cv.pdf" download><svg class="cv-btn__svg" aria-hidden="true" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v11"></path><path d="M7 10.5l5 5 5-5"></path><path d="M5 20h14"></path></svg> Download PDF</a></li>
<li class="cv-js-only"><button type="button" class="cv-btn cv-ask" data-cv-ask><i class="fas fa-comment" aria-hidden="true"></i> Ask about this CV</button></li>
<li><a class="cv-btn" href="mailto:cv@keanelucas.com"><i class="fas fa-envelope" aria-hidden="true"></i> Email</a></li>
</ul>
<ul class="cv-head__links">
<li><a href="{{ author.googlescholar }}"><i class="fas fa-graduation-cap" aria-hidden="true"></i> Google Scholar</a></li>
<li><a href="https://github.com/{{ author.github }}"><i class="fab fa-github" aria-hidden="true"></i> GitHub</a></li>
<li><a href="https://www.linkedin.com/in/{{ author.linkedin }}"><i class="fab fa-linkedin" aria-hidden="true"></i> LinkedIn</a></li>
</ul>
</header>
<div class="cv-view cv-js-only" role="group" aria-label="How much of the CV to show">
<button type="button" class="cv-view__btn" data-view="brief" aria-pressed="false">Two-minute version</button><button type="button" class="cv-view__btn" data-view="full" aria-pressed="true">Full CV</button>
<p class="cv-sr" role="status" data-view-status></p>
</div>

<section class="cv-sec cv-summary" aria-labelledby="cv-summary" data-brief>
<h2 id="cv-summary">Summary</h2>
<p class="cv-prose">Evaluates, measures, and improves the cyber capabilities of frontier large language models to support their safe and robust deployment. Builds <a href="https://www.anthropic.com/research/cyber-toolkits">realistic evaluations</a> for autonomous vulnerability discovery and exploit development, helps support benchmarks such as <a href="https://exploitbench.ai/">ExploitBench</a>, assesses model performance in <a href="https://www.anthropic.com/research/cyber-competitions">cyber competitions</a> and against <a href="https://www.anthropic.com/research/zero-days">real-world software</a>, and develops <a href="https://www.anthropic.com/research/building-ai-cyber-defenders">defensive applications</a> through partnerships with external organizations (e.g., <a href="https://www.anthropic.com/news/mozilla-firefox-security">Mozilla</a>, <a href="https://www.pnnl.gov/news-media/generative-ai-speeds-cybersecurity-defenses">PNNL</a>). Regularly publishes findings on the <a href="https://red.anthropic.com/">Anthropic Frontier Red Team blog</a>.</p>
</section>

<section class="cv-sec cv-glance" aria-labelledby="cv-glance" data-brief>
<h2 id="cv-glance">Career at a glance</h2>
<p class="cv-skip"><a href="#cv-recent">Skip the timeline</a></p>
{% include cv-timeline.html %}
</section>

<section class="cv-sec" aria-labelledby="cv-recent" data-brief>
<h2 id="cv-recent" tabindex="-1">Recent work</h2>
<ul class="cv-recent">
<li class="cv-card"><a class="cv-card__link" href="https://www.anthropic.com/research/formal-verification"><img class="cv-card__img" src="{{ base_path }}/images/pub-figures/formal-verification.jpg" width="600" height="315" alt="" loading="lazy" decoding="async"><span class="cv-card__title">LLMs are making formal software verification feasible at a much larger scale</span></a><span class="cv-card__text">Claude formally proved security properties in the compiled code of 123 open-source libraries.</span><span class="cv-card__year">2026</span></li>
<li class="cv-card"><a class="cv-card__link" href="https://www.anthropic.com/research/n-days"><img class="cv-card__img" src="{{ base_path }}/images/pub-figures/n-days.png" width="520" height="309" alt="" loading="lazy" decoding="async"><span class="cv-card__title">Measuring LLMs' Impact on N-day Exploits</span></a><span class="cv-card__text">Mythos Preview reproduced a SpiderMonkey/Firefox PoC crash in about 12 minutes.</span><span class="cv-card__year">2026</span></li>
<li class="cv-card"><a class="cv-card__link" href="https://www.anthropic.com/news/mozilla-firefox-security"><img class="cv-card__img" src="{{ base_path }}/images/pub-figures/firefox.png" width="520" height="293" alt="" loading="lazy" decoding="async"><span class="cv-card__title">Partnering with Mozilla to Improve Firefox's Security</span></a><span class="cv-card__text">Claude Opus 4.6 found 22 vulnerabilities in Firefox.</span><span class="cv-card__year">2026</span></li>
</ul>
<p class="cv-more-link"><a href="{{ base_path }}/publications/">All reports and papers</a></p>
</section>

<section class="cv-sec" aria-labelledby="cv-experience" data-brief>
<h2 id="cv-experience">Experience</h2>
<ol class="cv-list">
<li class="cv-entry" id="cv-exp-anthropic">
<h3 class="cv-entry__title">Member of Technical Staff, Frontier Red Team</h3>
<p class="cv-entry__meta"><span class="cv-entry__org"><a href="https://www.anthropic.com/">Anthropic</a></span><span class="cv-entry__date">July 2024 to Present</span></p>
<p class="cv-entry__desc cv-prose">LLM cyber capability evaluation and science, external collaborations to advance public capability calibration for offensive and defensive cyber. Example projects include <a href="https://www.anthropic.com/research/exploit-evals">Measuring LLMs' ability to develop exploits</a>, <a href="https://www.anthropic.com/research/mythos-preview">Claude Mythos Preview's cybersecurity capabilities</a>, <a href="https://www.anthropic.com/research/exploit">Reverse engineering Claude's CVE-2026-2796 exploit</a>, <a href="https://www.anthropic.com/research/cyber-toolkits-update">AI models on realistic cyber ranges</a>, and <a href="https://www.anthropic.com/research/critical-infrastructure-defense">AI to defend critical&nbsp;infrastructure</a>.</p>
</li>
<li class="cv-entry" id="cv-exp-cmu">
<h3 class="cv-entry__title">PhD Researcher, CyLab</h3>
<p class="cv-entry__meta"><span class="cv-entry__org"><a href="https://www.cmu.edu/">Carnegie Mellon University</a></span><span class="cv-entry__date">Fall 2019 to 2024</span></p>
<p class="cv-entry__desc cv-prose">Advised by <a href="https://users.ece.cmu.edu/~lbauer/">Lujo Bauer</a>; <a href="https://ndseg.sysplus.com/">NDSEG Fellow</a>. Research on <a href="{{ base_path }}/publications/2021-06-07-malware-makeover-breaking-ml-based-static-analysis-by-modifying-executable-bytes">machine learning for malware detection</a>, <a href="{{ base_path }}/publications/2022-05-11-anyplay-an-intrinsic-augmentation-for-zero-shot-coordination">cooperative reinforcement learning</a>, and <a href="{{ base_path }}/publications/2023-08-09-adversarial-training-for-raw-binary-malware-classifiers">robust machine learning</a>.</p>
</li>
<li class="cv-entry" id="cv-exp-google" data-brief-hide>
<h3 class="cv-entry__title">Student Researcher</h3>
<p class="cv-entry__meta"><span class="cv-entry__org"><a href="https://ai.google/">Google AI</a></span><span class="cv-entry__date">Summer 2022</span></p>
<p class="cv-entry__desc cv-prose">Worked with Dr Nicholas Carlini on the challenges of evaluating randomized machine learning defenses (<a href="https://arxiv.org/abs/2302.13464">preprint, arXiv:2302.13464</a>).</p>
</li>
<li class="cv-entry" id="cv-exp-mitll" data-brief-hide>
<h3 class="cv-entry__title">Summer Intern</h3>
<p class="cv-entry__meta"><span class="cv-entry__org"><a href="https://www.ll.mit.edu/">Massachusetts Institute of Technology Lincoln Laboratory</a></span><span class="cv-entry__date">Summer 2021</span></p>
<p class="cv-entry__desc cv-prose">Worked with Dr Ross Allen on an intrinsic augmentation to cooperative reinforcement learning that incentivizes accommodative behavior in agents, resulting in demonstrated zero-shot coordination (<a href="{{ base_path }}/publications/2022-05-11-anyplay-an-intrinsic-augmentation-for-zero-shot-coordination">paper published at AAMAS 2022</a>).</p>
</li>
<li class="cv-entry" id="cv-exp-dodrd" data-brief-hide>
<h3 class="cv-entry__title">Deep Learning Researcher</h3>
<p class="cv-entry__meta"><span class="cv-entry__org">Department of Defense (DoD) Research Directorate (RD)</span><span class="cv-entry__date">Spring 2017 to Fall 2019</span></p>
<p class="cv-entry__desc cv-prose">Customized dense neural nets, recurrent neural nets, generative adversarial networks, and reinforcement learning networks to aid in solving Intelligence Community (IC) problems. Authored a technical paper presented at internal conferences; the work was pushed into production as a pathfinding use case for deep learning analytics.</p>
</li>
<li class="cv-entry" id="cv-exp-jaic" data-brief-hide>
<h3 class="cv-entry__title">Technical Project Lead</h3>
<p class="cv-entry__meta"><span class="cv-entry__org">DoD Joint Artificial Intelligence Center</span><span class="cv-entry__date">Fall 2018 to Spring 2019</span></p>
<p class="cv-entry__desc cv-prose">Applied ML algorithms for the Humanitarian Assistance and Disaster Relief National Mission Initiative. The role required mission justification to external non-technical organizations and rapid objective pivoting in an uncertain environment.</p>
</li>
</ol>
<details class="cv-more" data-brief-hide>
<summary>Three more roles, 2015 to 2018</summary>
<ol class="cv-list">
<li class="cv-entry" id="cv-exp-ccr">
<h3 class="cv-entry__title">Machine Learning Researcher</h3>
<p class="cv-entry__meta"><span class="cv-entry__org">Center for Communications Research La Jolla</span><span class="cv-entry__date">Summer 2018</span></p>
<p class="cv-entry__desc cv-prose">Co-wrote two technical papers submitted for publication. Executed 100+ hours of experimentation with top university mathematicians to solve DoD's hardest problems. Implemented an experimental ML process derived from research.</p>
</li>
<li class="cv-entry" id="cv-exp-afrt">
<h3 class="cv-entry__title">Rapid Capability Scripter</h3>
<p class="cv-entry__meta"><span class="cv-entry__org">Air Force Red Team (57th Information Aggressor Squadron), US Air Force</span><span class="cv-entry__date">Winter 2017/2018</span></p>
<p class="cv-entry__desc cv-prose">Delivered 28 new capabilities to simulate adversary behavior for large scale war games (RED FLAG).</p>
</li>
<li class="cv-entry" id="cv-exp-jpl">
<h3 class="cv-entry__title">Cyber Security Intern</h3>
<p class="cv-entry__meta"><span class="cv-entry__org"><a href="https://www.jpl.nasa.gov/">NASA Jet Propulsion Laboratory</a></span><span class="cv-entry__date">Summer 2015</span></p>
<p class="cv-entry__desc cv-prose">Found security bugs in a Key Management System and built a bare-metal to VM process for pen-testing and private cloud transition.</p>
</li>
</ol>
</details>
</section>

<section class="cv-sec" aria-labelledby="cv-talk" data-brief>
<h2 id="cv-talk">Selected talk</h2>
<div class="cv-talk">
<figure class="cv-talk__hero">
<picture><source srcset="{{ base_path }}/images/cv/defcon33-stage.webp" type="image/webp"><img src="{{ base_path }}/images/cv/defcon33-stage.jpg" width="1600" height="900" loading="lazy" decoding="async" alt="Keane Lucas speaking at a podium on the DEF CON 33 stage, beside a DEF CON banner, with the title slide 'Claude: Climbing a CTF Scoreboard Near You' on the screen"></picture>
</figure>
<div class="cv-talk__body">
<p class="cv-talk__title"><span class="cv-badge">DEF CON 33</span> <a href="{{ base_path }}/talks/2025-08-09-claude-climbing-a-ctf-scoreboard-near-you">Claude: Climbing a CTF Scoreboard Near You</a></p>
<p class="cv-item__meta" data-brief-hide>Las Vegas, Nevada, August 2025</p>
<p class="cv-prose">Claude in live cybersecurity competitions: landing in the top 3% globally in <a href="https://picoctf.org/">PicoCTF</a> and fending off red team attacks at <a href="https://www.ccdc.io/">CCDC</a>. The first featured talk in the <a href="https://media.defcon.org/DEF%20CON%2033/DEF%20CON%2033%20Hackers'%20Almanack.pdf">DEF CON 33 Hackers' Almanack</a> (Feb 2026).</p>
<p class="cv-brief-only cv-more-link"><a href="{{ base_path }}/talks/2025-08-09-claude-climbing-a-ctf-scoreboard-near-you">Watch the talk</a></p>
</div>
<div class="cv-talk__pair" data-brief-hide>
<figure class="cv-talk__room">
<picture><source srcset="{{ base_path }}/images/cv/defcon33-room.webp" type="image/webp"><img src="{{ base_path }}/images/cv/defcon33-room.jpg" width="910" height="512" loading="lazy" decoding="async" alt="A large hall at DEF CON 33 filled with rows of seated attendees facing the distant stage and its two bright screens"></picture>
<figcaption>The hall during the talk</figcaption>
</figure>
<div class="cv-talk__video">
{% include yt-facade.html id="sbkeEwhWIks" title="Claude: Climbing a CTF Scoreboard Near You (DEF CON 33)" label="Claude: Climbing a CTF Scoreboard Near You" %}
</div>
</div>
</div>
</section>

<section class="cv-sec" aria-labelledby="cv-pubs" data-brief>
<h2 id="cv-pubs" tabindex="-1"><span class="cv-full-only">Publications</span><span class="cv-brief-only">Recent publications</span></h2>
<div class="cv-filter cv-js-only" role="group" aria-labelledby="cv-filter-label" data-brief-hide>
<p class="cv-filter__label" id="cv-filter-label">Filter papers and talks by topic</p>
<div class="cv-filter__chips"><button type="button" class="cv-chip" data-topic="" aria-pressed="true">All</button>{% for tp in site.data.cv_topics %}<button type="button" class="cv-chip" data-topic="{{ tp.slug }}" aria-pressed="false">{{ tp.name }}</button>{% endfor %}</div>
<p class="cv-filter__status" role="status" data-filter-status></p>
</div>
{% assign cv_pubs = site.publications | reverse %}{% include cv-items.html items=cv_pubs show=5 noun="papers" kind="pub" brief=3 %}
{% assign cv_nw = "zero,one,two,three,four,five,six,seven,eight,nine,ten,eleven,twelve,thirteen,fourteen,fifteen,sixteen,seventeen,eighteen,nineteen,twenty" | split: "," %}{% assign cv_np = site.publications.size %}{% if cv_np <= 20 %}{% assign cv_npw = cv_nw[cv_np] %}{% else %}{% assign cv_npw = cv_np %}{% endif %}<p class="cv-brief-only cv-brief-more"><button type="button" class="cv-btn" data-cv-full="cv-pubs">All {{ cv_npw }} papers in the full CV</button></p>
</section>

<section class="cv-sec" aria-labelledby="cv-talks">
<h2 id="cv-talks">Talks</h2>
{% assign cv_talks = site.talks | reverse %}{% include cv-items.html items=cv_talks show=3 noun="talks" kind="talk" %}
</section>

<section class="cv-sec" aria-labelledby="cv-media">
<h2 id="cv-media">Media</h2>
<ol class="cv-items cv-media">
<li class="cv-item"><p class="cv-item__title"><span class="cv-badge">DEF CON 33 Hackers' Almanack</span> <a href="https://media.defcon.org/DEF%20CON%2033/DEF%20CON%2033%20Hackers'%20Almanack.pdf">First featured talk</a> <span class="cv-media__date">Feb 2026</span></p></li>
<li class="cv-item"><p class="cv-item__title"><span class="cv-badge">Axios</span> <a href="https://www.axios.com/2026/02/05/anthropic-claude-opus-46-software-hunting">Claude Opus 4.6 uncovers 500 zero-day flaws</a> <span class="cv-media__date">Feb 2026</span></p></li>
<li class="cv-item"><p class="cv-item__title"><span class="cv-badge">Axios</span> <a href="https://www.axios.com/2026/01/13/pacific-northwest-national-lab-ai-cyber-defense">PNNL makes key AI cyber defense breakthrough</a> <span class="cv-media__date">Jan 2026</span></p></li>
<li class="cv-item"><p class="cv-item__title"><span class="cv-badge">Fortune</span> <a href="https://fortune.com/2025/09/04/anthropic-red-team-pushes-ai-models-into-the-danger-zone-and-burnishes-companys-reputation-for-safety/">Inside Anthropic's 'Red Team'</a> <span class="cv-media__date">Sept 2025</span></p></li>
<li class="cv-item"><p class="cv-item__title"><span class="cv-badge">Ground Level AI</span> <a href="https://www.groundlevel-ai.com/p/meet-the-anthropic-team-breaking">Meet the Anthropic team breaking its own AI models</a> <span class="cv-media__date">Sept 2025</span></p></li>
<li class="cv-item"><p class="cv-item__title"><span class="cv-badge">Axios</span> <a href="https://www.axios.com/2025/08/05/anthropic-claude-ai-hacker-competitions-def-con">Claude AI takes on human hackers</a> <span class="cv-media__date">Aug 2025</span></p></li>
</ol>
</section>

<section class="cv-sec" aria-labelledby="cv-education" data-brief>
<h2 id="cv-education">Education</h2>
<ol class="cv-list">
<li class="cv-entry" id="cv-edu-phd"><h3 class="cv-entry__title">PhD in Electrical and Computer Engineering</h3><p class="cv-entry__meta"><span class="cv-entry__org">Carnegie Mellon University, advised by Lujo Bauer</span><span class="cv-entry__date">2024</span></p></li>
<li class="cv-entry" id="cv-edu-msml"><h3 class="cv-entry__title">M.S. in Machine Learning</h3><p class="cv-entry__meta"><span class="cv-entry__org">Carnegie Mellon University</span><span class="cv-entry__date">2024</span></p></li>
<li class="cv-entry" id="cv-edu-msis"><h3 class="cv-entry__title">M.S. in Information Security</h3><p class="cv-entry__meta"><span class="cv-entry__org">Carnegie Mellon University, <a href="https://www.cmu.edu/ini/">Information Networking Institute</a></span><span class="cv-entry__date">2016</span></p></li>
<li class="cv-entry" id="cv-edu-bs"><h3 class="cv-entry__title">B.S. in Computer Science</h3><p class="cv-entry__meta"><span class="cv-entry__org"><a href="https://www.usafa.edu/">United States Air Force Academy</a></span><span class="cv-entry__date">2014</span></p></li>
</ol>
</section>

<section class="cv-sec" aria-labelledby="cv-honors" data-brief>
<h2 id="cv-honors">Honors</h2>
<ul class="cv-plain">
<li>National Defense Science and Engineering Graduate (NDSEG) Fellowship, 2019 (166 awarded from 2928)</li>
<li>Joint Commendation Medal, awarded August 2019</li>
<li>DoD Research Directorate Military Performer of the Year, 2018; awarded Research Directorate and Math Research coins</li>
<li>JASON Presenter, 2018: conducted an hour-long technical DoD AI presentation for the elite government advisory group</li>
<li>Carnegie Mellon University Information Networking Institute Leadership Annual Award, 2016</li>
</ul>
<details class="cv-more" data-brief-hide>
<summary>More honors</summary>
<ul class="cv-plain">
<li>Undergraduate Cyber Training Top Graduate, Honor Graduate, and Major General Robert E. Sadler Award</li>
<li>Honored by the Legislature of Alaska, his home state, for 'exemplary service with dignity and honor' (2014)</li>
<li>USAFA Instructor Letter (rare award given upon instructor agreement that this cadet should come back to teach)</li>
<li>Honor Lists (7 x Dean's and 4 x Commandant's) / Dean's: academic honor / Commandant's: military honor</li>
<li>High school valedictorian, 2010 (class size of 290)</li>
</ul>
</details>
</section>

<section class="cv-sec" aria-labelledby="cv-service">
<h2 id="cv-service">Service and leadership</h2>
<ol class="cv-list">
<li class="cv-entry" id="cv-svc-flight">
<h3 class="cv-entry__title">Deputy Flight Commander</h3>
<p class="cv-entry__meta"><span class="cv-entry__org">7th Intelligence Squadron, US Air Force</span><span class="cv-entry__date">Spring 2017 to Fall 2019</span></p>
<p class="cv-entry__desc">Led a Flight consisting of 70+ airmen across 4+ directorates in research, capabilities, and IT support.</p>
</li>
<li class="cv-entry" id="cv-svc-ini">
<h3 class="cv-entry__title">President, Graduate Organization</h3>
<p class="cv-entry__meta"><span class="cv-entry__org">Information Networking Institute, Carnegie Mellon University</span><span class="cv-entry__date">Fall 2015 to Spring 2016</span></p>
<p class="cv-entry__desc">Led a graduate organization of about 200 students from about 15 countries and served as a department strategic board member.</p>
</li>
<li class="cv-entry" id="cv-svc-cdx">
<h3 class="cv-entry__title">Commander, Cyber Defense Exercise</h3>
<p class="cv-entry__meta"><span class="cv-entry__org">US Air Force Academy</span><span class="cv-entry__date">Spring 2014</span></p>
<p class="cv-entry__desc">Led an interdisciplinary team of 40 cadets to operate a secure network for the <a href="https://www.dvidshub.net/video/330646/usafa-team-competes-nsa-cyberdefense-exercise">NSA Cyber Defense Competition</a>.</p>
</li>
</ol>
</section>

<section class="cv-sec" aria-labelledby="cv-skills">
<h2 id="cv-skills">Skills and projects</h2>
<p class="cv-prose"><strong>Languages:</strong> Python, Java, LaTeX, C, Go, ARM, x86, Octave, Perl, C#, Objective C, SQL</p>
<details class="cv-more">
<summary>Graduate coursework</summary>
<p class="cv-prose"><strong>Data analysis and security:</strong> Introduction to Statistical Data Mining, Graduate Artificial Intelligence, Introduction to Machine Learning, Machine Learning Large Datasets, Search Engines, Cryptography, Secure Software Systems, Network Security</p>
<p class="cv-prose"><strong>Systems:</strong> Software Reverse Engineering, Distributed Systems, Embedded Systems, Languages and Machines</p>
</details>
<ul class="cv-plain cv-prose">
<li><strong>Doom Bot:</strong> deep reinforcement learning agent that plays DOOM from raw visual input (<a href="https://docs.google.com/presentation/d/1xOni-qYQcpPtxi7FPeIJ_2X4LXEpbnhTtGaHOATmpZo/edit?usp=sharing">GIF-filled presentation</a>)</li>
<li><strong>Interactive demos</strong> on the <a href="{{ base_path }}/fun/">Fun page</a>, including three tied to this research: <a href="{{ base_path }}/adversarial/">Fool a Neural Network</a>, <a href="{{ base_path }}/keepittogether/">Keep It Together</a>, and <a href="{{ base_path }}/transformer/">Tiny Transformer</a></li>
</ul>
</section>
</div>
<script>
  (function () {
    /* Print and save-as-PDF show every collapsed section, then put them back.
       Block comments only: production HTML is compressed onto one line. */
    var opened = [];
    window.addEventListener('beforeprint', function () {
      var d = document.querySelectorAll('.cv details:not([open])');
      for (var i = 0; i < d.length; i++) { d[i].open = true; opened.push(d[i]); }
    });
    window.addEventListener('afterprint', function () {
      while (opened.length) { opened.pop().open = false; }
    });
  })();
</script>
<script defer src="{{ base_path }}/assets/js/cv.js?v={{ site.time | date: '%s' }}"></script>
