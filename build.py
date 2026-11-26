"""Builds the static Epic Ceylon site in English (root), Sinhala (/si/) and Tamil (/ta/).
Edit business details below and text translations in i18n.py, then run `python3 build.py`."""
import pathlib, json
from i18n import TR
OUT = pathlib.Path(__file__).parent

# ---------- business details (edit here) ----------
CO = "Epic Ceylon Foreign Employment (Pvt) Ltd"
CO_REG = "PV 00314173"
SLBFE = ""          # SLBFE licence number, e.g. "1234". Empty shows "Licensed by SLBFE" only.
CAMPUS_CO = "Epic Campus (Pvt) Ltd"
CAMPUS_REG = "PV 00265988"
ADDR = "No. 59/2, Sri Dewamitha Road, China Garden, Galle"
TEL, TEL_H = "091 222 8383", "+94912228383"
HOT, HOT_H = "076 254 8383", "+94762548383"
WA, WA_H = "076 254 8383", "94762548383"
MAIL = "support@epicceylon.lk"
MAIL2 = "epicceylonforeign@gmail.com"
SITE = "https://epic-ceylon.onrender.com"   # change to https://epicceylon.lk when the domain is pointed here
MAPS = "https://maps.google.com/?q=Epic+Campus,+Sri+Dewamitha+Road,+Galle,+Sri+Lanka"

LANGS = [("en", "English", "EN", ""), ("si", "සිංහල", "සිං", "si/"), ("ta", "தமிழ்", "த", "ta/")]
L = "en"; MISSING = set()
def _(s):
    if L == "en": return s
    t = TR[L].get(s)
    if t is None: MISSING.add((L,s)); return s
    return t

ICO = {
 'shield':'<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6l8-3z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 'reg':'<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>',
 'award':'<circle cx="12" cy="9" r="5"/><path d="M8.5 13l-1.5 8 5-3 5 3-1.5-8"/>',
 'cal':'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 'lang':'<path d="M4 5h9M8.5 3v2M6 5c1 4 4 7 7 8M11 5c-1 4-4 7-7 8"/><path d="M13 21l4-9 4 9M14.5 18h5"/>',
 'visa':'<rect x="4" y="3" width="16" height="18" rx="2"/><circle cx="12" cy="10" r="3"/><path d="M8 17h8"/>',
 'doc':'<path d="M14 3H6v18h12V7z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
 'match':'<circle cx="8" cy="8" r="3"/><circle cx="16" cy="16" r="3"/><path d="M10.5 10.5l3 3"/>',
 'plane':'<path d="M3 13l18-7-5 15-3-6z"/><path d="M13 15l8-9"/>',
 'chat':'<path d="M4 5h16v11H9l-5 4z"/><path d="M8 10h8"/>',
 'wa':'<path d="M4 20l1.3-4A8 8 0 1112 20a8 8 0 01-4-1z"/><path d="M9 9c0 3 3 6 6 6l1-1.5-2-1-1 1c-1-.5-2-1.5-2.5-2.5l1-1-1-2z"/>',
 'phone':'<path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z"/>',
 'mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 'pin':'<path d="M12 21s-7-6.2-7-11a7 7 0 0114 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 'clock':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'arrow':'<path d="M5 12h14M13 6l6 6-6 6"/>',
 'plus':'<path d="M12 5v14M5 12h14"/>',
 'heart':'<path d="M12 20s-7-4.4-7-10a4 4 0 017-2.6A4 4 0 0119 10c0 5.6-7 10-7 10z"/>',
 'school':'<path d="M3 9l9-5 9 5-9 5z"/><path d="M7 11v5c2.5 2 7.5 2 10 0v-5"/>',
 'globe':'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
}
def ic(k, s=24): return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICO[k]}</svg>'
ARROW = ic('arrow', 18)
PAGES = ["index.html","about.html","services.html","campus.html","gallery.html","contact.html"]

def ctx(lang):
    global L; L = lang
    c = {}
    c['root'] = '' if lang == 'en' else '../'
    c['slbfe'] = (_("SLBFE licence {n}").format(n=SLBFE) if SLBFE else _("Licensed by SLBFE"))
    return c

def langs_html(c, page, cls):
    out = []
    for code, name, short, pre in LANGS:
        cur = ' aria-current="true"' if code == L else ''
        out.append(f'<a href="{c["root"]}{pre}{page}" hreflang="{code}" lang="{code}"{cur} title="{name}">{name if cls=="langs full" else short}</a>')
    return f'<div class="{cls}" role="navigation" aria-label="Language">' + "".join(out) + '</div>'

def head(c, page, title, desc, extra=""):
    r = c['root']
    fonts = "family=Unbounded:wght@500;600&family=Plus+Jakarta+Sans:wght@400;500;600;700"
    if L == "si": fonts += "&family=Noto+Sans+Sinhala:wght@400;500;600;700"
    if L == "ta": fonts += "&family=Noto+Sans+Tamil:wght@400;500;600;700"
    alts = "".join(f'<link rel="alternate" hreflang="{code}" href="{SITE}/{pre}{"" if page=="index.html" else page}">' for code,_n,_s,pre in LANGS)
    pre_cur = {code:pre for code,_n,_s,pre in LANGS}[L]
    return f'''<!DOCTYPE html>
<html lang="{L}" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Epic Ceylon">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}/{pre_cur}{'' if page=='index.html' else page}">
<meta property="og:locale" content="{ {'en':'en_US','si':'si_LK','ta':'ta_LK'}[L] }">
<meta property="og:image" content="{SITE}/images/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Epic Ceylon – work in Japan through a legal, transparent SSW pathway">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{SITE}/images/og.jpg">
<link rel="canonical" href="{SITE}/{pre_cur}{'' if page=='index.html' else page}">
{alts}
<link rel="icon" href="{r}images/epic-ceylon-logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/site.css">{extra}
<script>try{{var t=localStorage.getItem("ec-theme");if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
</head>
<body>'''

def header(c, page):
    r = c['root']
    nav = [("about.html",_("About")),("services.html",_("Services")),("campus.html",_("Training centre")),("gallery.html",_("Gallery")),("contact.html",_("Contact"))]
    links = "".join(f'<a href="{h}"{" aria-current=page" if h==page else ""}>{t}</a>' for h,t in nav)
    return f'''
<header class="top">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="{_("Epic Ceylon home")}"><img src="{r}images/epic-ceylon-logo.png" alt="Epic Ceylon" width="93" height="50"></a>
    <nav class="nav" id="nav" aria-label="{_("Main")}">{links}{langs_html(c, page, "langs full")}</nav>
    {langs_html(c, page, "langs")}
    <button class="theme-btn" type="button" aria-label="{_("Switch to dark mode")}" data-l="{_("Switch to light mode")}" data-d="{_("Switch to dark mode")}"><svg class="sun" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg><svg class="moon" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 14.5A8 8 0 019.5 4a8 8 0 1010.5 10.5z"/></svg></button>
    <button class="menu-btn" aria-controls="nav" aria-expanded="false" aria-label="{_("Menu")}">☰</button>
    <a class="btn primary" href="contact.html#form">{_("Register for Japan")}</a>
  </div>
</header>
<main>'''

JS_STRINGS = ["Students lined up to welcome partner visitors at EPIC Campus","Partner visit to a classroom","Guest address in the Japanese classroom","Partners and team at the main hall","Welcoming our visitors with flowers","Partner delegation on campus","Campus tour with the EPIC team","Walking the campus grounds","Students welcome the delegation","Guests with the student welcome line","Partnership meeting at the Epic Ceylon office","Discussing placements with partners","EPIC team member talks with guests","Refreshments in the campus lounge","Student interview in progress","Student profile form, ready for processing","Passport handover, signed and recorded",
 "All","Partner visits","Students & classes","Office & documents","{i} of {n}",
 "Hi Epic Ceylon! I'm {name} ({phone}). I'm interested in: {want}."]

def footer(c, scripts=""):
    r = c['root']
    nav = [("about.html",_("About")),("services.html",_("Services")),("campus.html",_("Training centre")),("gallery.html",_("Gallery")),("contact.html",_("Contact"))]
    i18n = {s: _(s) for s in JS_STRINGS}
    return f'''
</main>
<footer>
  <div class="wrap">
    <div class="cols">
      <div>
        <img class="logo" src="{r}images/epic-ceylon-logo.png" alt="Epic Ceylon" width="111" height="60">
        <p class="legal" style="margin-top:18px"><b>{CO}</b><br>{_("Company reg. no.")} <span class="num">{CO_REG}</span><br>{c['slbfe']}<br>{_("Training partner: {co}, TVEC approved").format(co=CAMPUS_CO)}</p>
      </div>
      <div><h3>{_("Pages")}</h3><a href="index.html">{_("Home")}</a>{"".join(f'<a href="{h}">{t}</a>' for h,t in nav)}</div>
      <div><h3>{_("Programmes")}</h3><a href="services.html#ssw">{_("Japan SSW visa")}</a><a href="campus.html#programmes">{_("Japanese language")}</a><a href="campus.html#programmes">{_("Korean & Chinese")}</a><a href="https://www.epiccampus.live">epiccampus.live</a></div>
      <div><h3>{_("Contact")}</h3><a href="tel:{TEL_H}" class="num">{_("Tel")} {TEL}</a><a href="tel:{HOT_H}" class="num">{_("Hotline")} {HOT}</a><a href="https://wa.me/{WA_H}" class="num">WhatsApp {WA}</a><a href="mailto:{MAIL}">{MAIL}</a><a href="{MAPS}">{ADDR}</a></div>
    </div>
    <div class="base"><span>© 2026 {CO}. {_("All rights reserved.")}</span>{langs_html(c, "index.html", "langs full")}</div>
  </div>
</footer>
<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="{_("Photo viewer")}"><figure><img alt=""><p></p></figure><button class="x" aria-label="{_("Close")}">✕</button><button class="pv" aria-label="{_("Previous photo")}">←</button><button class="nx" aria-label="{_("Next photo")}">→</button></div>
<script>window.I18N={json.dumps(i18n, ensure_ascii=False)};window.ROOT="{r}";</script>
{scripts}<script src="{r}assets/site.js"></script>
</body>
</html>'''

def page_head(crumb, title, lede):
    return f'''
<section class="ph"><div class="wrap">
  <div class="crumbs rv"><a href="index.html">{_("Home")}</a> / {crumb}</div>
  <h1 class="rv" style="--i:1">{title}</h1>
  <p class="lede rv" style="--i:2">{lede}</p>
</div></section>'''

def creds(c):
    return f'''
<section class="creds" aria-label="{_("Registrations")}"><div class="wrap">
  <div class="cred rv" style="--i:0"><div class="ic">{ic('reg',22)}</div><div><b>{_("Registered company")}</b><small class="num">{_("Reg. no.")} {CO_REG}</small></div></div>
  <div class="cred rv" style="--i:1"><div class="ic b">{ic('shield',22)}</div><div><b>{c['slbfe']}</b><small>{_("Sri Lanka Bureau of Foreign Employment")}</small></div></div>
  <div class="cred rv" style="--i:2"><div class="ic">{ic('award',22)}</div><div><b>{_("TVEC-approved training")}</b><small>{_("at EPIC Campus, Galle")}</small></div></div>
  <div class="cred rv" style="--i:3"><div class="ic b">{ic('cal',22)}</div><div><b>{_("Training since 2011")}</b><small>{_("15 years in Galle")}</small></div></div>
</div></section>'''

SERVICES = [
 ('ssw','visa','Specified Skilled Worker (SSW) visa','Step-by-step guidance on your SSW application, from eligibility to approval.',['Eligibility check for your field','Skills and language test planning','Application follow-up']),
 ('lang','lang','Japanese language training','Classes at EPIC Campus in Galle, built around the JLPT N4 level SSW needs.',['JLPT N4 preparation','Workplace Japanese','Culture and manners']),
 ('docs','doc','Document preparation','We prepare every document the visa process needs, correctly the first time.',['Student profile and records','Passport handling, signed and logged','Translations and checks']),
 ('jobs','match','Job matching','We connect you with reputed companies in Japan that fit your skills.',['Employer interviews','Offer and contract guidance','Placement follow-up']),
 ('depart','plane','Pre-departure training','Practical preparation so your first weeks in Japan go smoothly.',['Life in Japan briefing','Travel and arrival checklist','Who to call when you land']),
 ('career','chat','Career counselling','Honest advice on which pathway suits you before you spend anything.',['One-to-one counselling','Japan, Korea or China options','Family questions answered']),
]
def svc_cards(n, link=False):
    out=[]
    for i,(id_,k,t,d,pts) in enumerate(SERVICES[:n]):
        li="".join(f"<li>{_(p)}</li>" for p in pts)
        tag='a' if link else 'article'; href=f' href="services.html#{id_}"' if link else f' id="{id_}"'
        body=f'<div class="ic{" b" if i%2 else ""}">{ic(k,26)}</div><h3>{_(t)}</h3><p>{_(d)}</p>' + ('' if link else f'<ul>{li}</ul>')
        out.append(f'<{tag} class="card rv"{href} style="--i:{i%4}">{body}</{tag}>')
    return "".join(out)

JOURNEY = [('Talk to us','Free counselling on WhatsApp or at our office.'),('Train at EPIC Campus','Japanese classes in Galle, up to JLPT N4.'),('Prepare documents','We complete and check your visa paperwork.'),('Meet employers','Interviews with reputed Japanese companies.'),('Fly to Japan','Pre-departure training, then your new job.')]
def journey():
    return '<ol class="journey">' + "".join(f'<li><div class="dot num">{"✈" if i==4 else i+1}</div><b>{_(t)}</b><span>{_(d)}</span></li>' for i,(t,d) in enumerate(JOURNEY)) + '</ol>'

STATS = [('1,500+','students placed abroad'),('98%','visa approval rate'),('50+','partner institutions'),('15','years training in Galle')]
def stats(): return '<div class="stats">' + "".join(f'<div class="stat rv" style="--i:{i}"><b>{b}</b><span>{_(s)}</span></div>' for i,(b,s) in enumerate(STATS)) + f'</div><p class="src">{_("Figures from EPIC Campus, all overseas programmes.")}</p>'

PROGS = [('Japan SSW','JLPT N4 · SSW visa','Work in Japan through the Specified Skilled Worker programme. No degree needed for most categories.',True),
 ('Korean language','TOPIK · D-4 visa','Study at Korean universities, with full and partial scholarships.',False),
 ('Chinese language','HSK · 4-year degree','Full scholarships covering tuition and accommodation.',False),
 ('IELTS residential','Band 6.0+ · 10 days','Intensive residential training in all four skills.',False),
 ('NVQ & skills','NVQ Level 3','Nationally recognised IT and caregiving qualifications.',False),
 ('NVQ AI programme','Coming soon','The first AI-integrated NVQ programme in Sri Lanka.',False)]
def progs(): return '<div class="g3">' + "".join(f'<div class="card prog rv{" feature" if f else ""}" style="--i:{i%3}">{"<span class=pill>"+_("Epic Ceylon pathway")+"</span>" if f else ""}<small>{_(s)}</small><h3>{_(t)}</h3><p>{_(d)}</p></div>' for i,(t,s,d,f) in enumerate(PROGS)) + '</div>'

def mapsec():
    hm = _("Monday to Saturday, 9 am – 6 pm")
    return f'''
<section class="map" aria-label="{_("Map")}">
  <div class="frame"><div class="fallback">
    <svg viewBox="0 0 1200 600" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
      <rect width="1200" height="600" fill="var(--blue-50)"/>
      <path d="M0 470 C220 430 380 520 560 470 S900 380 1200 430 V600 H0Z" fill="var(--blue-100)"/>
      <g fill="none" stroke="var(--line)" stroke-width="2">{"".join(f'<path d="M{x} 0 L{x+120} 600"/>' for x in range(-200,1300,90))}{"".join(f'<path d="M0 {y} L1200 {y-60}"/>' for y in range(40,600,80))}</g>
      <path d="M300 120 C520 200 640 260 760 300 S980 360 1200 330" fill="none" stroke="var(--card)" stroke-width="16" stroke-linecap="round"/>
      <path d="M760 0 C740 160 770 240 760 300 S720 420 700 470" fill="none" stroke="var(--card)" stroke-width="12" stroke-linecap="round"/>
      <circle cx="760" cy="300" r="22" fill="var(--pink)" class="pulse" opacity=".5"/>
      <circle cx="760" cy="300" r="11" fill="var(--pink)" stroke="#fff" stroke-width="4"/>
      <text x="800" y="292" font-family="Plus Jakarta Sans,sans-serif" font-weight="700" font-size="20" fill="var(--ink)">Epic Ceylon · EPIC Campus</text>
      <text x="800" y="320" font-family="Plus Jakarta Sans,sans-serif" font-size="16" fill="var(--mute)">China Garden, Galle</text>
    </svg></div></div>
  <div class="map-card rv l">
    <h3>{_("Visit our office and training centre")}</h3>
    <p class="hint">{_("Epic Ceylon and EPIC Campus share one site in Galle.")}</p>
    <div class="row">{ic('pin',20)}<span>{ADDR}</span></div>
    <div class="row">{ic('clock',20)}<span>{hm}</span></div>
    <div class="row">{ic('phone',20)}<span class="num"><a href="tel:{TEL_H}">{TEL}</a> · {_("hotline")} <a href="tel:{HOT_H}">{HOT}</a></span></div>
    <div class="ctas"><a class="btn primary" href="{MAPS}">{_("Get directions")} {ARROW}</a></div>
  </div>
</section>'''

def cta():
    return f'''
<section class="band" style="padding-top:0"><div class="wrap">
  <div class="cta rv">
    <div><h2>{_("Ready to start your Japan journey?")}</h2><p>{_("Free counselling. We usually reply on WhatsApp within 2 hours.")}</p></div>
    <div class="ctas"><a class="btn primary lg" href="contact.html#form">{_("Register for Japan")} {ARROW}</a><a class="btn lg" href="https://wa.me/{WA_H}">{_("Chat on WhatsApp")}</a></div>
  </div>
</div></section>'''

SPACER = '<div style="height:clamp(64px,8vw,120px)"></div>'

def build(lang):
    c = ctx(lang); r = c['root']
    THREE = f'<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>\n<script src="{r}assets/hero.js"></script>\n'
    P = {}
    P['index.html'] = head(c,'index.html',_("Epic Ceylon – work in Japan, legally"), _("Epic Ceylon Foreign Employment guides Sri Lankans to Japan through the SSW visa: Japanese training at EPIC Campus Galle, documents and job matching.")) + header(c,"index.html") + f'''
<section class="hero">
  <canvas id="scene" aria-hidden="true"></canvas>
  <div class="route-tag" aria-hidden="true"><i></i>{_("Galle → Japan")}</div>
  <div class="wrap">
    <div class="hero-copy">
      <h1 class="rv">{_("Work in Japan through a <span>legal, transparent</span> SSW pathway")}</h1>
      <p class="lede rv" style="--i:1">{_("Epic Ceylon trains you in Japanese at our own EPIC Campus in Galle, prepares every document, and matches you with reputed Japanese employers.")}</p>
      <div class="ctas rv" style="--i:2"><a class="btn primary lg" href="contact.html#form">{_("Register for Japan")} {ARROW}</a><a class="btn lg" href="https://wa.me/{WA_H}">WhatsApp <span class="num">{WA}</span></a></div>
    </div>
  </div>
  <figure class="hero-photo rv r" style="--i:3"><img src="{r}images/photos/p14.jpg" alt="{_("EPIC Campus students in class during a partner visit")}" width="1280" height="853"><figcaption>{_("Students at EPIC Campus, Galle")}</figcaption></figure>
</section>
{creds(c)}
<section class="band"><div class="wrap two">
  <div class="collage rv l">
    <img class="a" src="{r}images/photos/p02.jpg" alt="{_("EPIC Campus students lined up outside the campus building")}" loading="lazy">
    <img class="b" src="{r}images/photos/p06.jpg" alt="{_("Partnership meeting at the Epic Ceylon office")}" loading="lazy">
    <img class="c" src="{r}images/photos/p03.jpg" alt="{_("Epic Ceylon student profile form with a Sri Lankan passport")}" loading="lazy">
    <div class="note"><b class="num">1,500+</b>{_("students placed abroad through EPIC Campus")}</div>
  </div>
  <div class="stack rv r">
    <h2>{_("Training, paperwork and placement — one team, one office in Galle")}</h2>
    <p class="lede">{_("We help Sri Lankan families build a better future in Japan. You learn Japanese at EPIC Campus, we handle the visa paperwork, and our Japanese partners interview you for real jobs. Every step is recorded and explained.")}</p>
    <a class="link" href="about.html">{_("How we work")} {ARROW}</a>
  </div>
</div></section>
<section class="band tint"><div class="wrap">
  <div class="head"><h2 class="rv">{_("What we handle for you")}</h2><a class="link rv" href="services.html">{_("All six services")} {ARROW}</a></div>
  <div class="g4">{svc_cards(4, link=True)}</div>
</div></section>
<section class="band"><div class="wrap">
  <div class="head"><h2 class="rv">{_("Five steps from Galle to Japan")}</h2><p class="lede rv">{_("We'll tell you where you are at every step, and what comes next.")}</p></div>
  {journey()}
</div></section>
<section class="band tint"><div class="wrap">
  <div class="head"><div class="stack-sm"><h2 class="rv">{_("You train at EPIC Campus, Galle")}</h2><p class="lede rv">{_("TVEC-approved and teaching overseas pathways since 2011 — Japan, Korea and China.")}</p></div><a class="btn rv" href="campus.html">{_("About the training centre")} {ARROW}</a></div>
  {stats()}
</div></section>
<section class="band"><div class="wrap">
  <div class="head"><h2 class="rv">{_("Life at Epic Ceylon")}</h2><a class="link rv" href="gallery.html">{_("Open the gallery")} {ARROW}</a></div>
  <div class="strip rv" id="strip"></div>
</div></section>
{mapsec()}
{SPACER}
{cta()}''' + footer(c, THREE)

    P['about.html'] = head(c,'about.html',_("About Epic Ceylon"), _("Who we are: a registered Sri Lankan foreign employment company helping families build careers in Japan.")) + header(c,"about.html") + page_head(_("About"), _("A trusted gateway for Sri Lankans seeking a future in Japan"), _("We guide Sri Lankan workers through immigration requirements, cultural adaptation and career opportunities in Japan — and we've already helped hundreds of people live and work there.")) + f'''
<section class="band" style="padding-top:24px"><div class="wrap two">
  <div class="stack rv l">
    <div class="card"><h3>{_("Our mission")}</h3><p>{_("To empower individuals and families by providing reliable, ethical and transparent services for Japan working visas.")}</p></div>
    <div class="card"><h3>{_("Our vision")}</h3><p>{_("To be the most trusted gateway for Sri Lankans seeking a future in Japan.")}</p></div>
  </div>
  <div class="collage rv r"><img class="a" src="{r}images/photos/p15.jpg" alt="{_("Partners and Epic Ceylon team at the main hall")}" loading="lazy"><img class="b" src="{r}images/photos/p11.jpg" alt="{_("Campus tour with partners")}" loading="lazy"><img class="c" src="{r}images/photos/p08.jpg" alt="{_("Partnership meeting")}" loading="lazy"></div>
</div></section>
<section class="band tint"><div class="wrap">
  <h2 class="rv" style="margin-bottom:40px">{_("What you can count on")}</h2>
  <div class="g4">
    <div class="card rv"><div class="ic">{ic('shield',26)}</div><h3>{_("100% legal and transparent")}</h3><p>{_("Registered company, licensed process, and every step explained up front.")}</p></div>
    <div class="card rv" style="--i:1"><div class="ic b">{ic('match',26)}</div><h3>{_("Reputed Japanese partners")}</h3><p>{_("Our partners visit our campus and meet students in person.")}</p></div>
    <div class="card rv" style="--i:2"><div class="ic">{ic('heart',26)}</div><h3>{_("Support the whole way")}</h3><p>{_("One team from your first class to your first weeks in Japan.")}</p></div>
    <div class="card rv" style="--i:3"><div class="ic b">{ic('lang',26)}</div><h3>{_("Language and culture")}</h3><p>{_("Japanese training and cultural preparation for a smooth start.")}</p></div>
  </div>
</div></section>
<section class="band" id="licences"><div class="wrap two" style="align-items:start">
  <div class="stack rv l"><h2>{_("Licences and registrations")}</h2><p class="lede">{_("Check us before you trust us. These are the registrations behind our work.")}</p><p class="hint">{_("Ask our office to see the original certificates.")}</p></div>
  <div class="rv r"><table class="stack">
    <thead><tr><th>{_("Organisation")}</th><th>{_("Registration")}</th><th>{_("Details")}</th></tr></thead>
    <tbody>
      <tr><td>{CO}</td><td class="n">{CO_REG}</td><td>{_("Registered company")}</td></tr>
      <tr><td>{CO}</td><td class="n">{SLBFE or "SLBFE"}</td><td>{_("Licensed foreign employment agency, Sri Lanka Bureau of Foreign Employment")}</td></tr>
      <tr><td>{CAMPUS_CO}</td><td class="n">{CAMPUS_REG}</td><td>{_("TVEC-approved training institute, est. 2011")}</td></tr>
    </tbody></table></div>
</div></section>
<section class="band tint"><div class="wrap two">
  <div class="rv l"><img src="{r}images/photos/p05.jpg" alt="{_("Welcoming our visitors with flowers")}" loading="lazy" style="border-radius:var(--r);aspect-ratio:4/3;object-fit:cover;width:100%"></div>
  <div class="stack rv r"><h2>{_("Our partners come to Galle")}</h2><p class="lede">{_("Partner delegations visit EPIC Campus to sit in on classes, meet students and interview candidates. You meet your future employers face to face, here in Sri Lanka.")}</p><a class="link" href="gallery.html">{_("See partner visits")} {ARROW}</a></div>
</div></section>
{cta()}''' + footer(c)

    faq = [
     (_("Do I need a university degree?"), _("No. For most Specified Skilled Worker categories, you don't need a degree. You need to pass the Japanese language and skills tests for your field.")),
     (_("What Japanese level do I need?"), _("Most SSW pathways need JLPT N4. Our classes at EPIC Campus are built around reaching that level.")),
     (_("Where do I study?"), _("At EPIC Campus, {addr} — the same site as our office.").format(addr=ADDR)),
     (_("Is the process legal?"), _("Yes. {co} is a registered company ({reg}), licensed by the Sri Lanka Bureau of Foreign Employment. Ask us to see the certificates any time.").format(co=CO, reg=CO_REG)),
     (_("How do I start?"), _("Register on our contact page or message us on WhatsApp at {wa}. We'll book a free counselling session.").format(wa=WA)),
    ]
    P['services.html'] = head(c,'services.html',_("Services – Epic Ceylon"), _("SSW visa guidance, Japanese training, documents, job matching, pre-departure training and career counselling.")) + header(c,"services.html") + page_head(_("Services"), _("Everything between you and a job in Japan"), _("Six services, one team. Use all of them or just the ones you need.")) + f'''
<section class="band" style="padding-top:24px"><div class="wrap"><div class="g3">{svc_cards(6)}</div></div></section>
<section class="band tint"><div class="wrap">
  <div class="head"><h2 class="rv">{_("How it works")}</h2><p class="lede rv">{_("Five steps. We'll tell you where you are at every point.")}</p></div>
  {journey()}
</div></section>
<section class="band"><div class="wrap two" style="align-items:start">
  <div class="stack rv l"><h2>{_("Common questions")}</h2><p class="lede">{_("Can't find your answer? Ask us on WhatsApp — a person replies, usually within 2 hours.")}</p><a class="btn primary" href="https://wa.me/{WA_H}">{_("Ask on WhatsApp")} {ARROW}</a></div>
  <div class="faq rv r">{"".join(f'<details><summary>{q}<i>{ic("plus",16)}</i></summary><div class="ans"><div><p>{a}</p></div></div></details>' for q,a in faq)}</div>
</div></section>
{cta()}''' + footer(c)

    P['campus.html'] = head(c,'campus.html',_("EPIC Campus training centre – Epic Ceylon"), _("Train at EPIC Campus Galle: TVEC-approved overseas institute since 2011. Japanese, Korean, Chinese, IELTS and NVQ programmes.")) + header(c,"campus.html") + page_head(_("Training centre"), _("EPIC Campus, Galle — where your training happens"), _("Sri Lanka's overseas-education institute since 2011. {co}, TVEC approved, {reg}.").format(co=CAMPUS_CO, reg=CAMPUS_REG)) + f'''
<section class="band" style="padding-top:24px"><div class="wrap">{stats()}</div></section>
<section class="band tint"><div class="wrap two">
  <div class="collage rv l"><img class="a" src="{r}images/photos/p17.jpg" alt="{_("Japanese classroom with kana charts at EPIC Campus")}" loading="lazy"><img class="b" src="{r}images/photos/p13.jpg" alt="{_("Students on the campus grounds")}" loading="lazy"><img class="c" src="{r}images/photos/p16.jpg" alt="{_("Campus lounge")}" loading="lazy"></div>
  <div class="stack rv r"><h2>{_("Real classrooms, real Japanese")}</h2><p class="lede">{_("Kana charts on the walls, students in uniform, Japanese guests in class. Training at EPIC Campus is in person and focused on the level you need for your visa.")}</p>
    <div class="contact-list">
      <div class="cline"><div class="ic">{ic('school',22)}</div><div><b>{_("Language classes")}</b><small>{_("Japanese, Korean and Chinese")}</small></div></div>
      <div class="cline"><div class="ic b">{ic('award',22)}</div><div><b>{_("TVEC approved")}</b><small>{CAMPUS_CO} · {CAMPUS_REG}</small></div></div>
    </div></div>
</div></section>
<section class="band" id="programmes"><div class="wrap">
  <div class="head"><h2 class="rv">{_("Programmes at EPIC Campus")}</h2><a class="btn rv" href="https://www.epiccampus.live">{_("Visit epiccampus.live")} {ARROW}</a></div>
  {progs()}
</div></section>
{mapsec()}
{SPACER}
{cta()}''' + footer(c)

    P['gallery.html'] = head(c,'gallery.html',_("Gallery – Epic Ceylon"), _("Photos from EPIC Campus and Epic Ceylon: partner visits, classes, students and our office.")) + header(c,"gallery.html") + page_head(_("Gallery"), _("Inside Epic Ceylon and EPIC Campus"), _("Partner visits, classes and the paperwork behind every placement. Tap any photo to view it full size.")) + f'''
<section class="band" style="padding-top:16px"><div class="wrap">
  <div class="chips rv" id="chips" role="toolbar" aria-label="{_("Filter photos")}"></div>
  <div class="masonry" id="masonry"></div>
</div></section>''' + cta() + footer(c)

    wants = ["Japan SSW work visa","Japanese classes","Korea or China study","Just exploring"]
    P['contact.html'] = head(c,'contact.html',_("Contact & register – Epic Ceylon"), _("Register for Japan or ask a question. WhatsApp, call, or visit us in Galle.")) + header(c,"contact.html") + page_head(_("Contact"), _("Register for Japan or ask us anything"), _("Fill in the form and send it straight to our WhatsApp, or reach us directly. Free counselling, no obligation.")) + f'''
<section class="band" style="padding-top:24px"><div class="wrap two" style="align-items:start">
  <div class="stack rv l">
    <div class="contact-list">
      <a class="cline" href="https://wa.me/{WA_H}"><div class="ic">{ic('wa',22)}</div><div><b>WhatsApp {WA}</b><small>{_("Usually replies within 2 hours")}</small></div></a>
      <a class="cline" href="tel:{HOT_H}"><div class="ic b">{ic('phone',22)}</div><div><b>{_("Hotline")} {HOT}</b><small>{_("Office")} {TEL}</small></div></a>
      <a class="cline" href="mailto:{MAIL}"><div class="ic">{ic('mail',22)}</div><div><b>{MAIL}</b><small>{_("Also {m} · replies within 24 hours").format(m=MAIL2)}</small></div></a>
      <a class="cline" href="{MAPS}"><div class="ic b">{ic('pin',22)}</div><div><b>{ADDR}</b><small>{_("Monday to Saturday, 9 am – 6 pm")}</small></div></a>
    </div>
    <p class="hint">{CO} · {_("Reg. no.")} <span class="num">{CO_REG}</span> · {c['slbfe']}</p>
  </div>
  <form id="form" class="rv r" novalidate>
    <h2 style="font-size:24px">{_("Register your interest")}</h2>
    <div class="row2">
      <div class="field"><label for="name">{_("Full name")}</label><input id="name" autocomplete="name"><span class="err">{_("Please enter your name.")}</span></div>
      <div class="field"><label for="phone">{_("Phone or WhatsApp")}</label><input id="phone" type="tel" inputmode="tel" autocomplete="tel"><span class="err">{_("Please enter a phone number we can reach.")}</span></div>
    </div>
    <div class="field"><span class="lbl">{_("I'm interested in")}</span>
      <div class="opts">{"".join(f'<input type="radio" name="want" id="w{i}" value="{_(v)}"{" checked" if i==0 else ""}><label for="w{i}">{_(v)}</label>' for i,v in enumerate(wants))}</div>
    </div>
    <div class="field"><label for="msg">{_("Anything we should know?")} <span class="hint">{_("Optional")}</span></label><textarea id="msg" rows="4"></textarea></div>
    <button class="btn primary lg" type="submit">{_("Send on WhatsApp")} {ARROW}</button>
    <p class="hint">{_("Your message opens in WhatsApp, ready to send to {wa}. We don't store anything on this site.").format(wa=WA)}</p>
    <div class="done" role="status" aria-live="polite"><div>
      <div class="check"><svg width="42" height="42" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div>
      <h3>{_("You're almost there,")} <span id="done-name"></span></h3>
      <p>{_("Your message is ready. Tap below to send it to our team on WhatsApp.")}</p>
      <div class="ctas" style="justify-content:center"><a class="btn primary lg" id="wa-go" href="#">{_("Open WhatsApp")} {ARROW}</a><button class="btn" type="button" id="again">{_("Edit details")}</button></div>
    </div></div>
  </form>
</div></section>
{mapsec()}''' + footer(c)
    return P

if __name__ == "__main__":
    for code, name, short, pre in LANGS:
        pages = build(code)
        d = OUT / pre if pre else OUT
        d.mkdir(exist_ok=True)
        for n, h in pages.items(): (d / n).write_text(h)
    if MISSING:
        print(f"{len(MISSING)} untranslated strings:"); [print(" -", m) for m in sorted(MISSING)]
    else: print("built en, si, ta — all strings translated")
