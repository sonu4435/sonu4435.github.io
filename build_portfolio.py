from pathlib import Path
from html import escape as E
D=Path('dist'); T=Path('home-template.html').read_text()
download='<a class="download-link" href="/downloads/Soumya_Ranjan_Praharaj_Portfolio.pdf" download>Download portfolio <small>PDF</small></a>'
nav='<nav aria-label="Main menu"><a href="/work.html">Work</a><a href="/experience.html">Experience</a><a href="/about.html">About</a><a href="/#contact" class="nav-contact">Contact</a></nav>'
M=T[:T.index('<main id="main">')]
oldnav=M[M.index('<nav'):M.index('</nav>')+6]
M=M.replace(oldnav,nav).replace('href="#top" aria-label="Home"','href="/" aria-label="Home"')
F='<footer class="page foot"><span>Soumya Ranjan Praharaj</span>'+download+'<button id="motion" type="button" aria-pressed="false" hidden>Pause motion</button><a href="#top">Back to top</a></footer></body></html>'
def save(path,title,main,active=''):
 header=M.replace('Soumya Ranjan Praharaj | Developer Portfolio',E(title)+' | Soumya Ranjan Praharaj').replace('href="style.css"','href="/style.css"').replace('href="vendor/','href="/vendor/').replace('src="vendor/','src="/vendor/').replace('src="site.js"','src="/site.js"')
 if active: header=header.replace('href="/'+active+'.html"','aria-current="page" href="/'+active+'.html"')
 (D/path).write_text(header+'<main id="main">'+main+'</main>'+F)
projects=[
 dict(id='cms',name='Apparel operations platform',big='Six modules.',type='Internal software',kind='systems',art='poster-cms',word='OPERATE.',part='IT Executive / Three-person team',lede='An internal CMS for an apparel manufacturer, built as a three-person team. I owned six of its modules.',sections=[
 ('Office workflows','I built the company-specific accounting application, along with HR and CRM software. These were separate applications within the wider platform.'),
 ('Factory workflows','I built the quality control, production planning and control, and cutting-room modules. The work covered both office departments and the factory floor.'),
 ('Where my work ended','My teammates developed the other parts of the platform. I separately set up the server that runs its frontend, backend and other internal services.')],related='server'),
 dict(id='server',name='The server behind the CMS',big='Below the UI.',type='Infrastructure',kind='systems',art='poster-server',word='UPTIME.',part='IT Executive / Server setup',image='server-study.webp',alt='Concept rendering of stacked server modules in a dark rack',lede='I built and configured the server hosting the company’s CMS frontend, backend and other internal services.',sections=[
 ('Frontend','The browser-facing part of the CMS runs on the server I set up. Staff use the frontend to access the company’s internal applications.'),
 ('Backend','The same server hosts the CMS backend. My contribution here was the server setup and deployment environment as well as the application work described in the CMS case study.'),
 ('Other workloads','The server also hosts other internal services. The visual represents these workload layers; it isn’t a diagram of the company’s network or actual hardware.')],related='cms'),
 dict(id='cad',name='Pattern sizing & projection',big='Cut to size.',type='Manufacturing CAD',kind='systems',art='poster-cad',word='CUT.',part='IT Executive / In development',image='cad-study.webp',alt='Concept rendering of a garment pattern on a gridded cutting surface',lede='Software for resizing a garment pattern to recorded measurements and projecting its outline onto a cutting surface.',sections=[
 ('Measurement','The workflow starts with measurements already recorded for the wearer. Those measurements determine the target size.'),
 ('Pattern','The software adapts the garment pattern to the target size. My contribution is to this in-development sizing and projection workflow.'),
 ('Projection','The adjusted outline is projected so the cutting team can follow it at the table. The demo below shows a simple change of scale, not the production CAD sizing rules.')],related='cms'),
 dict(id='mayfair',name='Mayfair Hotels & Resorts',big='Design to web.',type='Client frontend',kind='frontend',art='poster-hotel',word='MAYFAIR.',part='IT Executive / Frontend implementation',lede='I turned a designer’s layouts into the working frontend for a hospitality client project.',sections=[
 ('Design handoff','The visual designs were supplied by the designer. I was responsible for implementing them in the frontend rather than creating the visual identity.'),
 ('Property discovery','The frontend includes a property showcase and navigation into the brand’s destinations, dining, wellness and offers.'),
 ('What to look at','The hosted frontend shows the implementation itself, including how users navigate between property and editorial content.')],link=('Visit hosted frontend','https://mayfair.etceterah.com/'),related='kagaz'),
 dict(id='kagaz',name='Kagaz',big='Files, handled.',type='Independent Android app',kind='independent',art='poster-mobile',word='FILES.',part='Independent developer / Closed testing',lede='An Android app for opening, managing, editing and converting everyday files.',sections=[
 ('On the device','Kagaz brings file browsing, PDF editing and signing, scanning and OCR into an Android app. I built the app in Flutter.'),
 ('Cloud when needed','I built a Cloudflare Workers API for the cloud side of the product, including optional conversion tools. The product also supports on-device workflows.'),
 ('Release stage','Kagaz is in Google Play closed testing. I submitted the app for production access; a public release is not being claimed here.')],link=('Visit Kagaz product site','https://kagaz-api.soumyaranjanpraharaj04.workers.dev/'),related='cad')
]
P={p['id']:p for p in projects}
def cta(label,url):return '<a class="text-link" href="'+E(url)+'">'+E(label)+'</a>'
def poster(p,cls=''):
 if p.get('image'):
  return f'<div class="cover {cls}" aria-hidden="true"><img class="cover-art" width="1080" height="810" alt="" src="/media/{p["image"]}" decoding="async"><span class="cover-caption">Concept illustration</span></div>'
 start=T.index('<div class="poster '+p['art']+'"' )
 end=T.index('<div class="project-copy">',start)
 return T[start:end].replace('class="poster ',f'class="poster {cls} ')
def header(k,h,l,actions=''):
 return f'<section class="page subhero"><p class="micro"><span class="mark">✳</span> {k}</p><h1>{h}</h1><p class="sublead">{l}</p>{actions}</section>'
def entry(p):
 return f'''<article class="directory-item anim-in" data-category="{p['kind']}">
   <a href="/{p['id']}.html" class="directory-link"><div class="directory-art">{poster(p)}</div><div class="directory-meta"><p class="micro">{p['type']}</p><h2>{p['name']}</h2><span class="directory-cta">Read case study</span></div></a></article>'''
def closing():
 return '<section class="page download-band anim-in"><div><p class="micro"><span class="mark">✳</span> Offline edition</p><h2>Take the work with you.</h2><p>A PDF with five case studies, concept artwork, and links to the live projects.</p></div>'+download+'</section>'
work=header('Index / Selected projects','Work <i>index.</i>','Five projects across business software, infrastructure, CAD, web and Android.')
work+='<section class="page directory"><div class="filters" role="group" aria-label="Filter work" hidden><button type="button" aria-pressed="true" data-filter="all">All projects</button><button type="button" aria-pressed="false" data-filter="systems">Systems &amp; CAD</button><button type="button" aria-pressed="false" data-filter="frontend">Client frontend</button><button type="button" aria-pressed="false" data-filter="independent">Independent</button><span id="filter-count" role="status"></span></div><div class="directory-grid">'+''.join(map(entry,projects))+'</div></section>'+closing();save('work.html','Work',work,'work')
cad=T[T.index('<div class="poster poster-cad">'):T.index('<div class="project-copy">',T.index('<div class="poster poster-cad">'))]
for p in projects:
 top=header('Selected work / '+p['type'],E(p['big'][:-1])+'<i>.</i>',p['lede'],f'<div class="case-nav">{cta("All projects","/work.html")}<span class="micro">{p["part"]}</span></div>')
 cover=f'<figure class="page case-cover">{poster(p,"case-poster")}<figcaption>{E(p["alt"])+". Concept art, not production hardware or a screenshot." if p.get("image") else "Illustration for this portfolio, not a production screenshot."}</figcaption></figure>'
 body=f'<section class="page case-body"><div class="case-aside"><p class="micro">The project</p><h2>{p["name"]}</h2></div><div>'
 for heading,copy in p['sections']:body+=f'<article class="case-notes anim-in"><h3>{heading}</h3><p>{copy}</p></article>'
 if p.get('link'):body+=cta(*p['link'])
 body+='</div></section>'
 if p['id']=='cad': body+='<section class="page case-lab"><h2>Try the scale control</h2>'+cad+'</section>'
 related=P[p['related']]
 next=f'<section class="page next-case anim-in"><p class="micro">Related project</p><h2>{related["name"]}</h2>{cta("Read the case study","/"+related["id"]+".html")}</section>'
 save(p['id']+'.html',p['name'],top+cover+body+next,'work')
experience=header('Experience / Current position','IT <i>Executive.</i>','As an IT Executive at an apparel manufacturer, I build business applications, set up their hosting, and implement web frontends.')
experience+='<section class="page role-grid"><div class="case-aside"><p class="micro"><span class="mark">✳</span> Current role</p><h2>Apparel manufacturing</h2><p>Three-person software team</p></div><div class="role-stages">'
for idx,head,desc,ref in [
 ('Business software','Six modules inside one platform','I built accounting, HR, CRM, quality control, production planning and cutting-room software as part of a shared internal CMS.','cms'),
 ('Infrastructure','The server that runs it','I built and configured the server for the CMS frontend, backend and other internal services.','server'),
 ('Factory floor','From measurements to a projected pattern','I contribute to garment CAD software that resizes patterns for the cutting team. This work is in development.','cad'),
 ('Frontend delivery','Design handoff to working website','I built the apparel brand website and implemented the frontend for Mayfair Hotels & Resorts from the designer’s layouts.','mayfair')]:
 experience+=f'<article class="stage anim-in"><p class="micro">{idx}</p><h3>{head}</h3><p>{desc}</p>{cta("See project","/"+ref+".html")}</article>'
experience+='</div></section><section class="about"><div class="page about-inner"><p class="micro"><span class="mark">✳</span> Independent work</p><h2>On my own: <i>Kagaz.</i></h2><div class="about-foot"><p>I built the Flutter app and Cloudflare Workers API for an Android document toolkit. It is currently in Google Play closed testing.</p><p><a class="text-link" href="/kagaz.html">Read the Kagaz case study</a></p></div></div></section>'+closing();save('experience.html','Experience',experience,'experience')
source = T[T.index('<main id="main">')+len('<main id="main">'):T.index('</main>')]
hero = source[:source.index('<section class="work page"')]
hero = hero.replace('I build the interface, the system behind it, and the server that keeps it running.','I’m an IT Executive building interfaces, business systems, and the servers behind them.')
hero = hero.replace('href="#work" aria-label="Scroll to selected work"','href="#layers" aria-label="Explore what I do"').replace('<span aria-hidden="true">Work</span>','<span aria-hidden="true">Explore</span>')
layers = """<section class="landing-layers" id="layers"><div class="page landing-layers-inner">
<div class="layers-copy anim-in"><p class="micro"><span class="mark">✳</span> What I do</p>
<h2>From the screen<br>to the <i>server.</i></h2>
<p>I work where design, business operations, and infrastructure meet. As an IT Executive in a three-person software team, I’ve built software for both the office and the factory floor.</p>
<a class="text-link" href="/experience.html">Explore my experience</a></div>
<div class="layers-stack anim-in" aria-label="Three layers of my work">
<a class="layer" href="/mayfair.html"><span class="layer-icon">UI</span><span><strong>Frontend</strong><small>Design handoff and web implementation</small></span></a>
<a class="layer" href="/cms.html"><span class="layer-icon">APP</span><span><strong>Applications</strong><small>Business workflows and Android tools</small></span></a>
<a class="layer" href="/server.html"><span class="layer-icon">SYS</span><span><strong>Infrastructure</strong><small>Server setup and self-hosted services</small></span></a>
</div></div></section>"""
about = """<section class="page landing-about anim-in" id="about"><div><p class="micro"><span class="mark">✳</span> About</p><h2>Soumya Ranjan <i>Praharaj.</i></h2></div><div><p>I’m based in Odisha, India. I’m open to remote roles in software development, implementation, integrations, and technical operations.</p><a class="text-link" href="/about.html">More about me</a></div></section>"""
bot = """<section class="landing-work" id="work"><div class="page"><div class="landing-work-head">
<div><p class="micro"><span class="mark">✳</span> Selected work</p><h2>Project <i>notes.</i></h2></div>
<a class="text-link" href="/work.html">Open the Work index</a></div><div class="landing-project-grid">"""
for p in projects:
 bot += f'<article class="landing-project anim-in"><a href="/{p["id"]}.html"><div class="landing-thumb">{poster(p)}</div><div class="landing-project-copy"><p class="micro">{p["type"]}</p><h3>{p["name"]}</h3></div></a></article>'
bot+='</div></div></section>'
contact = source[source.index('<section class="contact page"'):]
save('index.html','Developer Portfolio',hero+layers+about+bot+closing()+contact)

about_page = """
<section class="page bio-top">
  <div class="bio-intro subhero">
    <p class="micro"><span class="mark">✳</span> About / Odisha, India</p>
    <h1>Hi, I’m<br> <i>Soumya.</i></h1>
    <p class="sublead">I’m an IT Executive and software developer. I like working across the interface, the business workflow, and the infrastructure underneath.</p>
    <p class="bio-full-name">Soumya Ranjan Praharaj</p>
  </div>
  <figure class="bio-picture anim-in">
    <img src="/media/profile.webp" width="400" height="400" alt="Portrait of Soumya Ranjan Praharaj">
    <figcaption><span>SRP.</span><a href="https://www.linkedin.com/in/srpraharaj">LinkedIn profile</a></figcaption>
  </figure>
</section>
<section class="bio-story"><div class="page bio-story-inner">
  <div><p class="micro"><span class="mark">✳</span> How I work</p><h2>I build for the people <i>using it.</i></h2></div>
  <div class="bio-prose">
    <p class="anim-in">At an apparel manufacturer, my work can start at an office desk or on the cutting floor. In a three-person development team, I built six modules for an internal operations platform, from accounting and HR to quality control and production planning. I also set up the server that runs the platform.</p>
    <p class="anim-in">That mix is what draws me to full-stack work. A garment pattern has to fit the person it’s made for, but the software also has to fit the team cutting it. I contribute to the CAD workflow that resizes patterns from recorded measurements and projects the outlines onto the cutting surface.</p>
    <p class="anim-in">On the web, I enjoy the design handoff: taking the designer’s layouts and turning them into a working frontend, as I did for Mayfair. Outside work I built Kagaz, an Android toolkit for everyday documents and files. Building both the Flutter app and its API let me work on the product from both sides.</p>
  </div>
</div></section>
<section class="page bio-next anim-in">
  <p class="micro"><span class="mark">✳</span> What I’m looking for</p>
  <h2>A team that builds <i>useful things.</i></h2>
  <p>I’m open to remote work in software development, implementation, integrations, and technical operations. I’m especially interested in roles where I can connect a real workflow to a working product.</p>
  <div class="bio-links"><a class="text-link" href="/work.html">Explore my work</a><a class="text-link" href="/experience.html">See my experience</a><a class="text-link" href="/#contact">Get in touch</a></div>
</section>
"""
save('about.html','About',about_page,'about')
