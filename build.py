from pathlib import Path
from html import escape as h
from urllib.parse import quote
from src.content import *
import json
ROOT=Path(__file__).resolve().parent
DIST=ROOT/'dist'
(DIST/'blog').mkdir(exist_ok=True)
(DIST/'projects').mkdir(exist_ok=True)
RELATED_PROJECTS={
    'retail-sales-platform':['serverless-modernization','enterprise-data-integration'],
    'serverless-modernization':['retail-sales-platform','hadoop-to-gcp'],
    'financial-forecasting':['financial-feature-engineering','enterprise-data-integration'],
    'financial-feature-engineering':['financial-forecasting','retail-sales-platform'],
    'enterprise-data-integration':['hadoop-to-gcp','retail-sales-platform'],
    'hadoop-to-gcp':['enterprise-data-integration','serverless-modernization'],
}

def attr(x): return h(str(x), quote=True)
def tags(items): return '<div class="tags">' + ''.join(f'<span>{h(x)}</span>' for x in items) + '</div>'
def sectionhead(eyebrow,title,description=''):
    return f'<div class="section-head"><div><p class="eyebrow">{h(eyebrow)}</p><h2>{h(title)}</h2></div>{f"<p>{h(description)}</p>" if description else ""}</div>'
def theme_button(): return '<button type="button" class="theme" id="theme" aria-label="Switch to light mode" title="Toggle color theme"><span aria-hidden="true" id="theme-icon">☀</span></button>'
def brand_mark(draw=False):
    extra=' logo-draw' if draw else ''
    return f'<span class="brand-monogram{extra}" aria-hidden="true"><svg viewBox="0 0 36 32"><path pathLength="100" d="M2 27 14 5l12 22M7 18h13M22 5h6a6 6 0 0 1 0 12h-4"/></svg></span>'
def nav(active):
    return f'''<header class="site-header"><div class="shell header-inner">
    <a class="brand" href="/" aria-label="Anil Pantham home">{brand_mark(True)}<span class="brand-text"><strong>Anil Pantham</strong><small>DATA ENGINEERING</small></span></a>
    <button class="menu-toggle" id="menu-toggle" aria-expanded="false" aria-controls="navigation">Menu</button>
    <nav id="navigation" aria-label="Main navigation">
      <a href="/#about" {'aria-current="page"' if active=='about' else ''}>About</a>
      <a href="/#work" {'aria-current="page"' if active=='projects' else ''}>Projects</a>
      <a href="/#experience">Experience</a>
      <a href="/blog" {'aria-current="page"' if active=='blog' else ''}>Blog</a>
      <a href="/#contact">Contact</a>
    </nav><div class="header-actions">{theme_button()}<a class="button secondary header-resume" href="/Anil-Pantham-Resume.pdf" download>Resume</a></div></div></header>'''
def footer():
    return f'''<footer class="site-footer"><div class="shell footer-inner"><a href="/" class="brand mini">{brand_mark()}<strong>{NAME}</strong></a><p>© <span id="year">2026</span> {NAME}</p><div class="foot-links"><a href="{LINKEDIN}" target="_blank" rel="noopener noreferrer">LinkedIn</a><a href="mailto:{EMAIL}">{EMAIL}</a><a href="mailto:{PERSONAL_EMAIL}">{PERSONAL_EMAIL}</a><a href="/Anil-Pantham-Resume.pdf" download>Resume</a></div></div></footer>'''
def page(title,desc,body,active='',path='/'):
    return f'''<!doctype html>
<html lang="en" data-theme="dark">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{attr(desc)}"><meta name="robots" content="noindex,nofollow"><meta name="theme-color" content="#09090e">
<meta property="og:title" content="{attr(title)}"><meta property="og:description" content="{attr(desc)}"><meta property="og:type" content="website"><meta property="og:image" content="{ORG}/assets/anil-pantham.webp"><link rel="canonical" href="{ORG}{path}">
<title>{h(title)}</title><link rel="icon" type="image/png" href="/assets/favicon.png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Inter+Tight:wght@400;500;600;700&display=swap"><link rel="stylesheet" href="/style.css?v=viz20">
<script>try{{const t=localStorage.getItem('portfolio-theme');if(t==='light'||t==='dark')document.documentElement.dataset.theme=t;}}catch(e){{}}</script>
<script src="/app.js?v=viz20" defer></script></head>
<body><a class="skip" href="#main">Skip to content</a>{nav(active)}<main id="main">{body}</main>{footer()}</body></html>'''
def diagram(items,compact=False):
    return ('<div class="diagram'+(' compact' if compact else '')+'" aria-label="Illustrative technical workflow"><div class="diagram-track">'
        +''.join(f'<div class="diagram-step"><strong>{h(a)}</strong><small>{h(b)}</small></div>'+('<span class="diagram-link" aria-hidden="true"></span>' if i<len(items)-1 else '') for i,(a,b) in enumerate(items))
        +'</div>'+('' if compact else '<span class="diagram-caption">Illustrative workflow</span>')+'</div>')
def hero_pipeline():
    return '''<svg class="hero-pipeline" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 645" preserveAspectRatio="none" aria-hidden="true" focusable="false">
<defs>
<linearGradient id="hero-flow" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="1280" y2="0"><stop stop-color="#59d6f6"/><stop offset=".35" stop-color="#858cff"/><stop offset=".68" stop-color="#a787ff"/><stop offset="1" stop-color="#d8a8f9"/></linearGradient>
<pattern id="hero-dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="12" cy="12" r=".9" fill="#8c8cbe"/></pattern>
<linearGradient id="hero-fade"><stop offset="0" stop-color="white" stop-opacity=".14"/><stop offset=".55" stop-color="white" stop-opacity=".2"/><stop offset="1" stop-color="white" stop-opacity=".3"/></linearGradient>
<mask id="hero-gridfade" maskContentUnits="objectBoundingBox"><rect width="1" height="1" fill="url(#hero-fade)"/></mask>
<radialGradient id="hero-fog0"><stop stop-color="#45277b" stop-opacity=".34"/><stop offset=".5" stop-color="#45277b" stop-opacity=".1"/><stop offset="1" stop-color="#45277b" stop-opacity="0"/></radialGradient>
<radialGradient id="hero-fog1"><stop stop-color="#184268" stop-opacity=".22"/><stop offset=".5" stop-color="#184268" stop-opacity=".07"/><stop offset="1" stop-color="#184268" stop-opacity="0"/></radialGradient>
<radialGradient id="hero-fog2"><stop stop-color="#1b2950" stop-opacity=".2"/><stop offset=".5" stop-color="#1b2950" stop-opacity=".07"/><stop offset="1" stop-color="#1b2950" stop-opacity="0"/></radialGradient>
</defs>
<ellipse cx="18%" cy="18%" rx="45%" ry="60%" fill="url(#hero-fog2)"/>
<ellipse cx="62%" cy="52%" rx="50%" ry="75%" fill="url(#hero-fog0)"/>
<ellipse cx="6%" cy="88%" rx="32%" ry="34%" fill="url(#hero-fog1)"/>
<ellipse cx="94%" cy="8%" rx="28%" ry="34%" fill="url(#hero-fog0)"/>
<rect class="grid" width="100%" height="100%" fill="url(#hero-dots)" mask="url(#hero-gridfade)"/>
<g class="detail" fill="none" stroke-linecap="round" stroke-linejoin="round"></g>
</svg>'''
def serverless_visual():
    def group(title,gain,value):
        rows=''.join(f'<div class="cmp-row"><span class="cmp-label">{label}</span><span class="cmp-track"><span class="cmp-bar {kind}" style="--v:{v}"></span><span class="cmp-val">{v}%</span></span></div>'
            for label,v,kind in (("Standard clusters",100,"base"),("Serverless",value,"after")))
        return f'<div class="cmp-group"><div class="cmp-head"><span>{title}</span><strong>{gain}</strong></div>{rows}</div>'
    return ('<div class="project-viz viz-compare" role="img" aria-label="Processing time: standard clusters 100%, serverless 36%, 64% shorter. Cost per run: standard clusters 100%, serverless 40%, 60% lower.">'
        +group("Processing time","64% shorter",36)+group("Cost per run","60% lower",40)+'</div>')
def project_visual(slug):
    visuals={
      'retail-sales-platform':'''<div class="project-viz viz-lakehouse" aria-label="Animated bronze, silver and gold data flow"><svg viewBox="0 0 320 132" aria-hidden="true"><path class="viz-line" d="M28 66 H292"/><g class="viz-layer bronze"><rect x="18" y="28" width="78" height="76" rx="10"/><text x="57" y="62">Bronze</text><text x="57" y="80">Raw events</text></g><g class="viz-layer silver"><rect x="121" y="28" width="78" height="76" rx="10"/><text x="160" y="62">Silver</text><text x="160" y="80">Validated</text></g><g class="viz-layer gold"><rect x="224" y="28" width="78" height="76" rx="10"/><text x="263" y="62">Gold</text><text x="263" y="80">Aggregates</text></g><circle class="viz-particle" r="3"><animateMotion dur="4.8s" repeatCount="indefinite" path="M28 66 H292"/></circle></svg></div>''',
      'serverless-modernization':serverless_visual(),
      'financial-forecasting':'''<div class="project-viz viz-forecast" aria-label="Financial forecasting visualization"><svg viewBox="0 0 320 132" aria-hidden="true"><path class="viz-grid" d="M24 108 H300 M24 78 H300 M24 48 H300"/><path class="viz-trend" d="M28 96 C 70 90, 92 70, 128 74 S 188 42, 228 50 S 276 28, 300 34"/><circle class="viz-point" cx="128" cy="74" r="3.2"/><circle class="viz-point" cx="228" cy="50" r="3.2"/><circle class="viz-point" cx="300" cy="34" r="3.2"/></svg></div>''',
      'financial-feature-engineering':'''<div class="project-viz viz-features" aria-label="Distributed processing and ML feature flow"><svg viewBox="0 0 320 132" aria-hidden="true"><rect class="viz-node" x="16" y="50" width="62" height="32" rx="8"/><text x="47" y="70">Source</text><path class="viz-line" d="M78 66 H112 M112 66 V34 H148 M112 66 H148 M112 66 V98 H148"/><rect class="viz-node" x="148" y="18" width="70" height="28" rx="7"/><text x="183" y="36">Worker</text><rect class="viz-node" x="148" y="52" width="70" height="28" rx="7"/><text x="183" y="70">Worker</text><rect class="viz-node" x="148" y="86" width="70" height="28" rx="7"/><text x="183" y="104">Worker</text><path class="viz-line" d="M218 32 H248 V66 H272 M218 66 H272 M218 100 H248 V66"/><rect class="viz-node accent" x="272" y="50" width="36" height="32" rx="8"/><text x="290" y="70">ML</text></svg></div>''',
      'enterprise-data-integration':'''<div class="project-viz viz-converge" aria-label="Multiple data sources converging into one platform"><svg viewBox="0 0 320 132" aria-hidden="true"><rect class="viz-node" x="14" y="16" width="78" height="24" rx="7"/><text x="53" y="32">ADF</text><rect class="viz-node" x="14" y="54" width="78" height="24" rx="7"/><text x="53" y="70">Kafka</text><rect class="viz-node" x="14" y="92" width="78" height="24" rx="7"/><text x="53" y="108">XML/JSON</text><path class="viz-line" d="M92 28 C 138 28, 150 66, 188 66 M92 66 H188 M92 104 C 138 104, 150 66, 188 66"/><rect class="viz-node accent" x="188" y="48" width="92" height="36" rx="9"/><text x="234" y="70">Platform</text></svg></div>''',
      'hadoop-to-gcp':'''<div class="project-viz viz-migrate" aria-label="Hadoop to GCP migration flow"><svg viewBox="0 0 320 132" aria-hidden="true"><rect class="viz-node" x="16" y="36" width="92" height="60" rx="10"/><text x="62" y="62">Hadoop</text><text x="62" y="80">Hive / HDFS</text><path class="viz-line" d="M108 66 H168"/><circle class="viz-particle" r="3"><animateMotion dur="3.6s" repeatCount="indefinite" path="M112 66 H164"/></circle><rect class="viz-node accent" x="168" y="28" width="136" height="76" rx="12"/><text x="236" y="58">GCP</text><text x="236" y="78">Dataproc · BigQuery</text></svg></div>''',
    }
    return visuals[slug]
def case_card(p, featured=False):
    return f'''<article class="case-card {'featured-case' if featured else ''}"><div class="case-meta"><span class="company">{h(p['company'])}</span><span>{h(p['category'])}</span></div>
    {project_visual(p['slug'])}
    <div class="case-body"><div class="case-impact"><strong>{h(p['impact'])}</strong><span>{h(p['impact_label'])}</span></div>
    <h3><a href="/projects/{p['slug']}">{h(p['title'])}</a></h3><p>{h(p['summary'])}</p>{tags(p['tags'])}
    <a class="case-link" href="/projects/{p['slug']}">Read case study</a></div></article>'''
def post_card(p):
    return f'''<article class="post-card" data-post data-category="{attr(p['category'])}"><p class="post-meta"><span>{h(p['category'])}</span><span>{p['read']} min read</span></p><h3><a href="/blog/{p['slug']}">{h(p['title'])}</a></h3><p>{h(p['dek'])}</p><a class="case-link" href="/blog/{p['slug']}">Read article</a></article>'''
def jobs():
    return ''.join(f'''<article class="timeline-job"><div class="job-index" aria-hidden="true">{i:02d}</div><div class="job-date"><span class="timeline-dot {'current' if j.get('current') else ''}"></span><strong>{h(j['dates'])}</strong>{'<span class="status current">Current role</span>' if j.get('current') else ''}</div><div class="job-content"><div class="job-head"><h3>{h(j['company'])}</h3><span>{h(j['location'])}</span></div><h4>{h(j['role'])}</h4><p>{h(j['desc'])}</p>{tags(j['tags'])}</div></article>''' for i,j in enumerate(JOBS,1))
def certs():
    return ''.join(f'''<article class="cert-card"><div class="cert-top"><span class="cert-mark">{h(c['mark'])}</span><span class="status {('expired' if c['status']=='Expired' else 'current' if c['status']=='Active' else 'neutral')}">{h(c['status'])}</span></div><small>{h(c['issuer'])}</small><h3>{h(c['title'])}</h3><p>{h(c['detail'])}</p>{f'<a class="case-link" href="{attr(c["link"])}" target="_blank" rel="noopener noreferrer">View Microsoft transcript</a>' if c['link'] else ''}</article>''' for c in CERTS)
def specialties():
    return ''.join(f'<article class="specialty"><span class="specialty-icon" aria-hidden="true">{symbol}</span><h3>{h(name)}</h3><p>{h(desc)}</p></article>' for (name,desc),symbol in zip(SPECIALTIES,["▦","≋","◇","◎","✧","⚙"]))
def skillgroups():
    return ''.join(f'<div class="skill-group"><h3>{h(label)}</h3>{tags(items)}</div>' for label,items in SKILLS)

home=f'''
<section id="home" class="hero">{hero_pipeline()}<div class="shell hero-inner"><div class="hero-copy"><p class="eyebrow"><span class="accent-line"></span> DATA ENGINEERING PORTFOLIO</p>
<h1>Anil Pantham</h1><p class="hero-title">{h(TITLE)}</p>
<p class="hero-dek">I build scalable data platforms across AWS, Azure, and GCP, specializing in real-time processing, distributed systems, and cloud modernization. At Kroger, I work on retail sales pipelines that process approximately four million records every hour.</p>
<div class="hero-actions"><a class="button primary" href="#work">Explore my projects</a><a class="button secondary" href="/Anil-Pantham-Resume.pdf" download>Download resume</a><a class="button secondary" href="#contact">Contact me</a></div>
<div class="hero-identity"><span><span class="status-dot"></span> United States</span><a href="{LINKEDIN}" target="_blank" rel="noopener noreferrer">LinkedIn</a></div></div>
<figure class="hero-profile"><div class="profile-frame"><img src="/assets/anil-pantham.webp" alt="Professional portrait of Anil Pantham" width="400" height="400"></div>
<div class="profile-body"><figcaption class="profile-info"><div><strong>Anil Pantham</strong><span>Senior Data Engineer · Kroger</span></div></figcaption>
<div class="profile-domains"><span>Cloud Platforms</span><span>Distributed Systems</span><span>AI-Ready Data</span></div></div>
</figure></div></section>
<section class="impact-section"><div class="shell"><h2 class="sr-only">Engineering impact</h2><div class="impact-grid">
<a class="impact-card" href="/projects/serverless-modernization#section-5"><strong data-count="64" data-suffix="%">64%</strong><p>Pipeline processing time reduction</p><small>Selected serverless workloads</small></a>
<a class="impact-card" href="/projects/serverless-modernization#section-6"><strong data-count="60" data-suffix="%">60%</strong><p>Lower cost per run</p><small>Selected 15-minute pipelines</small></a>
<a class="impact-card" href="/projects/retail-sales-platform"><strong data-count="4" data-prefix="~" data-suffix="M">~4M</strong><p>Records processed per hour</p><small>Retail data platform</small></a>
<a class="impact-card" href="/#experience"><strong data-count="8" data-suffix="+">8+</strong><p>Years of engineering experience</p><small>AWS, Azure &amp; GCP</small></a>
</div></div></section>
<section id="about" class="section shell">{sectionhead("ABOUT","From data ingestion to production reliability.","")}
<div class="about-layout"><div class="about-copy"><h3>My approach</h3><p>I started my career building Hadoop-based ETL systems and moved into cloud-native data engineering across retail and financial services. Today, I work on the full lifecycle of data platforms—from ingestion and distributed processing to publication, reconciliation and production support.</p><p>I’m especially interested in the engineering problems that surface after a pipeline goes live: late data, duplicate transactions, failed batches, runtime bottlenecks and safe recovery. I value clear data contracts, measurable improvements and practical solutions that make complex systems easier to operate.</p><p>Outside of work, I enjoy playing badminton. I write practical data engineering notes on this site and share the lessons behind them.</p>
</div>
<div class="architecture-panel"><div class="panel-heading"><h3>Data platform architecture</h3><p>An example of the engineering lifecycle I design around.</p></div>{diagram([("Ingest","Batch / events / CDC"),("Process","Spark / Delta Lake"),("Govern","Quality / catalog / access"),("Deliver","Analytics / ML")])}<div class="architecture-crosscut"><span>Orchestration</span><span>Monitoring</span><span>Recovery</span></div></div>
</div>
</section>
<section id="work" class="section shell">{sectionhead("SELECTED WORK","Projects and engineering impact.","Six case studies across retail, finance, enterprise analytics and cloud modernization. Diagrams are illustrative; confidential implementation details are excluded.")}
<div class="case-grid">{''.join(case_card(p,i<2) for i,p in enumerate(PROJECTS))}</div>
</section>
<section id="experience" class="section section-alt"><div class="shell">{sectionhead("CAREER TIMELINE","Professional experience","My career across ETL development, cloud data platforms and senior engineering roles.")}
<div class="timeline">{jobs()}</div></div></section>
<section id="expertise" class="section section-alt"><div class="shell">{sectionhead("TECHNICAL EXPERTISE","My technical toolkit.","Tools and patterns I use across data platforms, distributed processing and operations.")}
<div class="skill-groups">{skillgroups()}</div></div></section>
<section id="certifications" class="section shell">{sectionhead("CREDENTIALS","Certifications and education","Professional credentials, exam achievements and academic background.")}
<div class="cert-grid">{certs()}</div><div class="education"><span class="education-symbol" aria-hidden="true">◇</span><div><span class="eyebrow">EDUCATION</span><strong>Master’s in Information Technology</strong><p>University of the Cumberlands · 2023 · GPA 4.0</p></div></div></section>
<section id="blog-preview" class="section section-alt"><div class="shell">{sectionhead("ENGINEERING JOURNAL","Technical notes and perspectives.","Practical engineering discussions on architecture, modern data platforms, reliability, performance and AI-ready data.")}
<div class="post-grid">{''.join(post_card(p) for p in ARTICLES[:3])}</div><div class="center-actions"><a class="button secondary" href="/blog">Explore all {len(ARTICLES)} articles</a></div></div></section>
<section id="contact" class="section shell"><div class="contact-panel"><div><p class="eyebrow">GET IN TOUCH</p><h2>Contact me</h2><p>Open to professional conversations about senior data engineering, cloud data architecture, platform reliability, and AI-ready data systems.</p><div class="contact-links"><div class="contact-item"><a href="mailto:{EMAIL}"><span>Professional</span>{EMAIL}</a><button type="button" class="copy-email" data-copy="{EMAIL}" aria-label="Copy professional email"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="8" y="8" width="11" height="11" rx="2"/><path d="M5 15V6a2 2 0 0 1 2-2h9"/></svg><span class="copy-status" aria-live="polite"></span></button></div><div class="contact-item"><a href="mailto:{PERSONAL_EMAIL}"><span>Personal</span>{PERSONAL_EMAIL}</a><button type="button" class="copy-email" data-copy="{PERSONAL_EMAIL}" aria-label="Copy personal email"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="8" y="8" width="11" height="11" rx="2"/><path d="M5 15V6a2 2 0 0 1 2-2h9"/></svg><span class="copy-status" aria-live="polite"></span></button></div><div class="contact-item"><a href="tel:{PHONE_HREF}"><span>Phone</span>{PHONE}</a></div><div class="contact-item"><a href="{LINKEDIN}" target="_blank" rel="noopener noreferrer"><span>LinkedIn</span>LinkedIn profile</a></div></div></div><div class="contact-actions"><a class="button primary" href="mailto:{EMAIL}">Email me</a><a class="button secondary" href="/Anil-Pantham-Resume.pdf" download>Download resume</a></div></div></section>'''
(DIST/'index.html').write_text(page(f'{NAME} | {TITLE}', 'Professional portfolio of Anil Pantham, Senior Data Engineer with experience in cloud data architecture, Databricks, Spark, and AI-ready data.',home),encoding='utf-8')
categories=sorted({p['category'] for p in ARTICLES})
filters='<button type="button" class="filter active" data-filter="all" aria-pressed="true">All articles</button>'+''.join(f'<button type="button" class="filter" data-filter="{attr(cat)}" aria-pressed="false">{h(cat)}</button>' for cat in categories)
blog=f'''<section class="page-hero blog-hero shell"><a class="breadcrumb" href="/">Home</a><div class="blog-mast"><div><p class="eyebrow">ENGINEERING JOURNAL</p><h1>Blog</h1><p class="page-dek">How I build, tune and troubleshoot data pipelines in production.</p></div><canvas class="blog-wave" aria-hidden="true"></canvas></div></section>
<section class="section compact-section shell"><div class="blog-controls"><div class="filters" aria-label="Filter technical articles">{filters}</div><label class="search"><span class="sr-only">Search articles</span><input type="search" id="article-search" placeholder="Search articles"></label></div>
<p class="results-label" id="results-count" aria-live="polite">{len(ARTICLES)} articles</p><div class="post-grid" id="post-grid">{''.join(post_card(p) for p in ARTICLES)}</div><p class="empty-message" id="empty" hidden>No articles match your search. Try a different term or category.</p><p class="review-note">Code and diagrams are educational examples, independent of employer-specific implementations.</p></section>'''
(DIST/'blog'/'index.html').write_text(page(f'Engineering Journal | {NAME}',"Technical engineering notes, tutorials, and practical data architecture patterns.",blog,'blog','/blog'),encoding='utf-8')
def paragraphs(sections, code=None):
    rendered=[]
    for i,(heading,body) in enumerate(sections):
        rendered.append(f'<section id="section-{i+1}"><h2>{h(heading)}</h2><p>{h(body)}</p>')
        if code and heading.startswith('Example:'):
            lang,source=code
            rendered.append(f'<div class="code-block"><div class="code-header"><span>{h(lang.upper())}</span><button type="button" class="copy-code">Copy code</button></div><pre><code>{h(source)}</code></pre></div>')
        rendered.append('</section>')
    return ''.join(rendered)
def migration_comparison():
    return """<div class="migration-comparison"><h2>Relative performance and cost</h2><p>Standard-cluster workload indexed to 100. Lower values indicate improvement.</p>
    <div class="comparison-metric"><strong>Processing time</strong><div class="comparison-row"><span>Standard clusters</span><span class="comparison-track"><span class="comparison-bar before" style="width:100%"></span></span><b>100</b></div><div class="comparison-row"><span>Serverless</span><span class="comparison-track"><span class="comparison-bar" style="width:36%"></span></span><b>36</b></div></div>
    <div class="comparison-metric"><strong>Cost per run</strong><div class="comparison-row"><span>Standard clusters</span><span class="comparison-track"><span class="comparison-bar before" style="width:100%"></span></span><b>100</b></div><div class="comparison-row"><span>Serverless</span><span class="comparison-track"><span class="comparison-bar" style="width:40%"></span></span><b>40</b></div></div><small>Index values reflect the percentage reductions for selected migrated workloads.</small></div>"""
def toc(sections):
    return '<nav class="toc" aria-label="On this page"><h2>On this page</h2>'+''.join(f'<a href="#section-{i+1}">{h(title)}</a>' for i,(title,_) in enumerate(sections))+'</nav>'
for p in ARTICLES:
    related=[a for a in ARTICLES if a!=p and a['category']==p['category']][:2]
    if len(related)<2:related+=(list(a for a in ARTICLES if a!=p and a not in related)[:2-len(related)])
    body=f'''<section class="article-hero shell"><a class="breadcrumb" href="/blog">Engineering journal</a><p class="eyebrow">{h(p['category'])} · {p['read']} min read</p><h1>{h(p['title'])}</h1><p class="page-dek">{h(p['dek'])}</p><div class="article-author"><img src="/assets/anil-pantham.webp" alt="" width="44" height="44"><div><strong>{NAME}</strong><small>Engineering journal</small></div><button type="button" class="button secondary copy-link">Copy article link</button></div></section>
    <section class="shell article-layout"><aside>{toc(p['sections'])}</aside><article class="article-content">{diagram(p['diagram'])}{paragraphs(p['sections'],p['code'])}<div class="takeaway"><strong>Key takeaway</strong><p>{h(p['takeaway'])}</p></div></article></section>
    <section class="section shell related">{sectionhead("RELATED READING","Continue exploring")}<div class="post-grid two">{''.join(post_card(a) for a in related)}</div></section>'''
    (DIST/'blog'/f"{p['slug']}.html").write_text(page(f"{p['title']} | {NAME}",p['dek'],body,'blog',f"/blog/{p['slug']}"),encoding='utf-8')
for p in PROJECTS:
    body=f'''<section class="article-hero shell"><a class="breadcrumb" href="/#work">Project case studies</a><p class="eyebrow">{h(p["company"])} · {h(p["category"])}</p><h1>{h(p["title"])}</h1><p class="page-dek">{h(p["summary"])}</p>{tags(p['tags'])}<div class="case-highlight"><strong>{h(p['impact'])}</strong><span>{h(p['impact_label'])}</span>{'<div><strong>60% lower cost per run</strong><span>Selected 15-minute pipelines</span></div>' if p['slug']=='serverless-modernization' else ''}</div></section>
    <section class="shell article-layout"><aside>{toc(p['sections'])}</aside><article class="article-content">{diagram(p['diagram'])}{migration_comparison() if p['slug']=='serverless-modernization' else ''}{paragraphs(p['sections'])}<div class="note"><strong>Disclosure</strong><p>Case study is a high-level summary of professional experience. Architecture is conceptual and illustrative; no proprietary code, internal identifiers, or source data are shown.</p></div></article></section>
    <section class="section shell related">{sectionhead("RELATED WORK","More projects")}<div class="case-grid two">{''.join(case_card(next(x for x in PROJECTS if x['slug']==slug)) for slug in RELATED_PROJECTS[p['slug']])}</div></section>'''
    (DIST/'projects'/f"{p['slug']}.html").write_text(page(f"{p['title']} | {NAME}",p['summary'],body,'projects',f"/projects/{p['slug']}"),encoding='utf-8')
(DIST/'robots.txt').write_text('User-agent: *\nDisallow: /\n') # Remove only after user approves public release.
print(f'Built {len(ARTICLES)} article pages, {len(PROJECTS)} project pages and two index pages.')
