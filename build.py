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
def brand_mark():
    return '<span class="brand-monogram" aria-hidden="true"><svg viewBox="0 0 36 32"><path d="M2 27 14 5l12 22M7 18h13M22 5h6a6 6 0 0 1 0 12h-4"/></svg></span>'
def nav(active):
    return f'''<header class="site-header"><div class="shell header-inner">
    <a class="brand" href="/" aria-label="Anil Pantham home">{brand_mark()}<span class="brand-text"><strong>Anil Pantham</strong><small>DATA ENGINEERING</small></span></a>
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
<title>{h(title)}</title><link rel="icon" type="image/png" href="/assets/favicon.png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Inter+Tight:wght@400;500;600;700&display=swap"><link rel="stylesheet" href="/style.css?v=review3">
<script>try{{const t=localStorage.getItem('portfolio-theme');if(t==='light'||t==='dark')document.documentElement.dataset.theme=t;}}catch(e){{}}</script>
<script src="/app.js?v=review3" defer></script></head>
<body><a class="skip" href="#main">Skip to content</a>{nav(active)}<main id="main">{body}</main>{footer()}</body></html>'''
def diagram(items,compact=False):
    return ('<div class="diagram'+(' compact' if compact else '')+'" aria-label="Illustrative technical workflow"><div class="diagram-track">'
        +''.join(f'<div class="diagram-step"><strong>{h(a)}</strong><small>{h(b)}</small></div>'+('<span class="diagram-link" aria-hidden="true"></span>' if i<len(items)-1 else '') for i,(a,b) in enumerate(items))
        +'</div>'+('' if compact else '<span class="diagram-caption">Illustrative workflow</span>')+'</div>')
def case_card(p, featured=False):
    return f'''<article class="case-card {'featured-case' if featured else ''}"><div class="case-meta"><span class="company">{h(p['company'])}</span><span>{h(p['category'])}</span></div>
    {diagram(p['diagram'],True)}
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
<section id="home" class="hero"><canvas class="hero-wave" aria-hidden="true"></canvas><div class="shell hero-inner"><div class="hero-copy"><p class="eyebrow"><span class="accent-line"></span> DATA ENGINEERING PORTFOLIO</p>
<h1>Anil Pantham</h1><p class="hero-title">{h(TITLE)}</p>
<p class="hero-dek">I build scalable data platforms across AWS, Azure, and GCP, specializing in real-time processing, distributed systems, and cloud modernization. At Kroger, I work on retail sales pipelines that process approximately four million records every hour.</p>
<div class="hero-actions"><a class="button primary" href="#work">Explore my projects</a><a class="button secondary" href="/Anil-Pantham-Resume.pdf" download>Download resume</a><a class="button secondary" href="#contact">Contact me</a></div>
<div class="hero-identity"><span><span class="status-dot"></span> United States</span><a href="{LINKEDIN}" target="_blank" rel="noopener noreferrer">LinkedIn</a></div></div>
<figure class="hero-profile"><div class="profile-frame"><img src="/assets/anil-pantham.webp" alt="Professional portrait of Anil Pantham" width="400" height="400"></div>
<div class="profile-body"><figcaption class="profile-info"><div><strong>Anil Pantham</strong><span>Senior Data Engineer · Kroger</span></div></figcaption>
<div class="profile-domains"><span>Cloud Platforms</span><span>Distributed Systems</span><span>AI-Ready Data</span></div></div>
</figure></div></section>
<section class="impact-section"><div class="shell"><h2 class="sr-only">Engineering impact</h2><div class="impact-grid">
<div class="impact-card"><strong>64%</strong><p>Pipeline processing time reduction</p><small>Selected serverless workloads</small></div>
<div class="impact-card"><strong>60%</strong><p>Lower cost per run</p><small>Selected 15-minute pipelines</small></div>
<div class="impact-card"><strong>~4M</strong><p>Records processed per hour</p><small>Retail data platform</small></div>
<div class="impact-card"><strong>8+</strong><p>Years of engineering experience</p><small>AWS, Azure &amp; GCP</small></div>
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
<section id="contact" class="section shell"><div class="contact-panel"><div><p class="eyebrow">GET IN TOUCH</p><h2>Contact me</h2><p>Open to professional conversations about senior data engineering, cloud data architecture, platform reliability, and AI-ready data systems.</p><div class="contact-links"><a href="mailto:{EMAIL}"><span>Professional</span>{EMAIL}</a><a href="mailto:{PERSONAL_EMAIL}"><span>Personal</span>{PERSONAL_EMAIL}</a><a href="tel:{PHONE_HREF}"><span>Phone</span>{PHONE}</a><a href="{LINKEDIN}" target="_blank" rel="noopener noreferrer"><span>LinkedIn</span>LinkedIn profile</a></div></div><div class="contact-actions"><a class="button primary" href="mailto:{EMAIL}">Email me</a><a class="button secondary" href="/Anil-Pantham-Resume.pdf" download>Download resume</a></div></div></section>'''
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
