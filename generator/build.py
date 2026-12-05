import json, shutil, html
from pathlib import Path
from data import *
import cairosvg

G = Path(__file__).resolve().parent
OUT = G.parent / "site"
VER = "1"
E = html.escape

ICONS = {
 "wrench": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.1L3 17.7 6.3 21l6.3-6.3a4 4 0 0 0 5.1-5.4l-2.6 2.6-2.4-.6-.6-2.4z"/>',
 "scan": '<rect x="3" y="5" width="18" height="12" rx="2"/><path d="M7 13l2.5-3 2.5 2 2.5-4 2.5 5"/><path d="M8 21h8M12 17v4"/>',
 "brake": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="2.5"/><path d="M5.5 6.5a9 9 0 0 1 6-3"/><path d="M17 4.8c1.6 1 2.8 2.4 3.4 4.2"/>',
 "plug": '<path d="M12 2v4M9 6h6v4H9zM10 10h4v5h-4zM12 15v3l-2 2M12 18l2 2"/>',
 "gauge": '<path d="M4 17a8 8 0 1 1 16 0"/><path d="M12 17l4-6"/><circle cx="12" cy="17" r="1.2"/><path d="M6.5 11.5l1 .8M17.5 11.5l-1 .8M12 9v1.3"/>',
 "oil": '<path d="M3 11h9l3-2 6 1-6 6H6a3 3 0 0 1-3-3z"/><path d="M21 13.5c0 1 .8 2 0 2.6-.8-.6 0-1.6 0-2.6zM7 11V8h3v3"/>',
 "clipboard": '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V2.8h6V4M8.5 10l1.5 1.5 3-3M8.5 16l1.5 1.5 3-3M15 11h1M15 17h1"/>',
 "phone": '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "truck": '<path d="M2 6h11v10H2zM13 9h4l4 4v3h-8z"/><circle cx="6" cy="17.5" r="2"/><circle cx="17" cy="17.5" r="2"/>',
 "home": '<path d="M3 11l9-7 9 7v10h-6v-6H9v6H3z"/>',
 "tow": '<path d="M3 16h14l3-4h-6V7H8l-3 5H3zM14 7l5-4"/><circle cx="7" cy="17.5" r="2"/><circle cx="16" cy="17.5" r="2"/>',
 "check": '<path d="M4 12l5 5L20 6"/>',
 "fb": '<path d="M14 8h3V4h-3a4 4 0 0 0-4 4v2H7v4h3v8h4v-8h3l1-4h-4V8z"/>',
 "copy": '<rect x="8" y="8" width="12" height="13" rx="2"/><path d="M16 8V4H4v13h4"/>',
}
def icon(k, cls="ico"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{ICONS[k]}</svg>'

FLOURISH = '''<svg class="flourish" viewBox="0 0 600 60" aria-hidden="true"><path pathLength="1" d="M300 30 C 260 6, 214 6, 200 30 S 150 52, 120 30 S 60 12, 6 30"/><path pathLength="1" d="M300 30 C 340 6, 386 6, 400 30 S 450 52, 480 30 S 540 12, 594 30"/><path pathLength="1" class="f2" d="M300 30 C 280 46, 250 48, 238 36 M300 30 C 320 46, 350 48, 362 36"/><circle cx="300" cy="30" r="4"/></svg>'''

def rel(depth): return "../" * depth

def head(title, desc, path, depth, schema=None):
    r = rel(depth); url = BASE + path
    sch = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in (schema or []))
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}">
<meta name="theme-color" content="#121315"><meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}img/og.png"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r}favicon.svg" type="image/svg+xml"><link rel="icon" href="{r}favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="{r}apple-touch-icon.png">
<link rel="preload" href="{r}fonts/LondrinaSolid-900.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{r}fonts/Barlow-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}styles.css?v={VER}">{sch}</head>'''

NAV = [("Services", "services/"), ("Service Area", "service-area/"), ("About", "about/"), ("Contact", "contact/")]

def header(depth, cur):
    r = rel(depth)
    links = "".join(f'<li><a href="{r}{h}"{" aria-current=\"page\"" if cur==h else ""}>{t}</a></li>' for t, h in NAV)
    svc = "".join(f'<li><a href="{r}services/{s["slug"]}/">{s["name"]}</a></li>' for s in SERVICES)
    return f'''<body class="{'home' if depth==0 and cur=='' else 'inner'}"><a class="skip" href="#main">Skip to content</a>
<div class="grain" aria-hidden="true"></div>
<header class="hdr"><div class="hdr-in"><a class="brand" href="{r}" aria-label="{E(NAME)} home"><img src="{r}img/lockup-horizontal.svg" alt="{E(NAME)}" width="220" height="57"></a>
<p class="demo-pill">Demo by <b>RGWebD</b></p>
<nav class="nav" id="nav" aria-label="Main"><ul>{links}</ul><div class="nav-svc"><p class="nav-k">Services</p><ul>{svc}</ul></div><a class="btn gold nav-call" href="tel:{TEL}">{icon("phone")}<span>{PHONE}</span></a></nav>
<a class="btn gold hdr-call" href="tel:{TEL}">{icon("phone")}<span>{PHONE}</span></a>
<button class="menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span class="sr">Menu</span></button></div></header><main id="main">'''

def footer(depth):
    r = rel(depth)
    svc = "".join(f'<li><a href="{r}services/{s["slug"]}/">{s["name"]}</a></li>' for s in SERVICES)
    ar = ", ".join(a[0] for a in AREAS) + f" and {AREA_EXTRA}"
    return f'''</main><footer class="ftr"><div class="wrap ftr-in">
<div class="ftr-brand"><img src="{r}img/lockup-stacked.svg" alt="{E(NAME)}" width="200" height="200" loading="lazy"><p class="script">The auto mechanic that comes to you.</p></div>
<div><h2 class="ftr-h">Services</h2><ul>{svc}</ul></div>
<div><h2 class="ftr-h">Call</h2><p><a class="ftr-phone" href="tel:{TEL}">{PHONE}</a></p><p class="muted">On call for driveways, parking lots and roadsides around {ar}.</p>
<p><a class="ftr-fb" href="{FB}" rel="noopener" target="_blank">{icon("fb")} Facebook</a></p></div>
</div><div class="wrap ftr-base"><p>© 2026 {E(NAME)}. Jacksonville, Florida.</p><p><a href="{r}service-area/">Service area</a> · <a href="{r}contact/">Contact</a> · Demo site by RGWebD</p></div></footer>
<div class="mbar"><a class="btn gold" href="tel:{TEL}">{icon("phone")}<span>Call</span></a><a class="btn ghost" href="{r}services/">Services</a></div>
<script src="{r}script.js?v={VER}" defer></script></body></html>'''

def page(path, depth, title, desc, body, cur="", schema=None):
    out = OUT / path / "index.html" if path and not path.endswith(".html") else OUT / (path or "index.html")
    if path and not path.endswith(".html"): out = OUT / path / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(head(title, desc, path, depth, schema) + header(depth, cur) + body + footer(depth))

def business_schema():
    return {"@context": "https://schema.org", "@type": "AutoRepair", "@id": BASE + "#business", "name": NAME,
      "url": BASE, "telephone": "+1-904-622-0872", "image": BASE + "img/og.png", "logo": BASE + "img/lockup-stacked-dark.png",
      "description": "Mobile auto mechanic serving Jacksonville, Florida: on-site repair, diagnostics, brakes, spark plugs and ignition coils, tune-ups, regular maintenance and used car inspections.",
      "areaServed": [{"@type": "Place", "name": f"{a[0]}, FL"} for a in AREAS] + [{"@type": "City", "name": "Palm Coast, FL"}],
      "sameAs": [FB],
      "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Mobile mechanic services", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "url": BASE + f"services/{s['slug']}/"}} for s in SERVICES]}}

def crumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i+1, "name": n, "item": BASE + p} for i, (n, p) in enumerate(items)]}

def door(depth, big=True):
    r = rel(depth)
    return f'''<div class="door{' big' if big else ''}" aria-hidden="true"><div class="door-panel">
<svg class="door-lines" viewBox="0 0 600 460" preserveAspectRatio="none"><path class="seam" d="M20 120 L120 18 L580 18 L580 442 L20 442 Z"/><path class="win" d="M40 116 L130 36 L560 36 L560 116"/>
<path class="ps" pathLength="1" d="M60 160 q -20 0 -20 20 v 22 M60 160 h 26 q 10 0 10 -8"/><path class="ps" pathLength="1" d="M540 160 q 20 0 20 20 v 22 M540 160 h -26 q -10 0 -10 -8"/>
<path class="ps" pathLength="1" d="M60 412 q -20 0 -20 -20 v -22 M60 412 h 26 q 10 0 10 8"/><path class="ps" pathLength="1" d="M540 412 q 20 0 20 -20 v -22 M540 412 h -26 q -10 0 -10 8"/></svg>
<span class="handle"></span>
<img class="door-logo" src="{r}img/lockup-stacked.svg" alt="" width="360" height="360">
<p class="door-phone">{PHONE}</p><p class="door-sub">We come to you</p><span class="gloss"></span></div></div>'''

def svc_card(s, depth):
    r = rel(depth)
    return f'''<a class="placard reveal" href="{r}services/{s["slug"]}/"><span class="pc-corner tl"></span><span class="pc-corner br"></span>{icon(s["icon"], "ico pc-ico")}<h3>{s["name"]}</h3><p>{s["short"]}</p><span class="pc-more">See the service <b aria-hidden="true">→</b></span></a>'''

def odo(n, label, unit="mi"):
    digits = f"{n:,}"
    cols = "".join(f'<span class="od-col" data-d="{c}"><span class="od-strip">{"".join(f"<i>{d}</i>" for d in range(10))}</span></span>' if c.isdigit() else f'<span class="od-sep">{c}</span>' for c in digits)
    return f'<div class="odo reveal"><p class="odo-face" aria-hidden="true">{cols}<span class="od-unit">{unit}</span></p><p class="sr">{digits} miles</p><p class="odo-label">{label}</p></div>'

def route_map(depth, interactive=False):
    pins = ""
    for i, (n, x, y, side) in enumerate(AREAS):
        anchor = "end" if side == "l" else "start"; dx = -16 if side == "l" else 16
        pins += f'<g class="pin" style="--i:{i}"><circle cx="{x}" cy="{y}" r="9"/><circle class="ring" cx="{x}" cy="{y}" r="9"/><text x="{x+dx}" y="{y+6}" text-anchor="{anchor}">{n}</text></g>'
    return f'''<figure class="routemap reveal"><svg viewBox="0 0 1000 640" role="img" aria-labelledby="rm-t"><title id="rm-t">Route sheet of the Jacksonville neighborhoods served</title>
<defs><pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="rgba(246,242,232,.05)"/></pattern></defs>
<rect width="1000" height="640" fill="url(#grid)"/>
<path class="river" d="M640 640 C 600 560, 470 520, 430 460 S 420 360, 500 300 S 620 250, 700 250 S 800 230, 840 210 L 1000 200"/>
<path class="coast" d="M930 0 C 915 160, 905 320, 915 640"/>
<path class="road" d="M520 0 C 500 120, 480 220, 470 312 S 520 520, 600 640"/><text class="rlabel" x="528" y="40">I-95</text>
<path class="road" d="M0 300 L 470 312"/><text class="rlabel" x="20" y="290">I-10</text>
<path class="road" d="M260 600 C 250 450, 300 330, 360 240 S 520 150, 640 170 S 780 260, 760 420 S 600 600, 520 640"/><text class="rlabel" x="235" y="590">I-295</text>
<path class="road" d="M220 0 L 250 70 L 330 240"/><text class="rlabel" x="160" y="24">US-1</text>
{pins}
<g class="pc"><path d="M820 600 l 0 30 M808 618 l 12 12 l 12 -12"/><text x="806" y="590" text-anchor="end">Palm Coast ↓ south on I-95</text></g>

</svg><figcaption>Not to scale. The truck covers these neighborhoods and the routes between them.</figcaption></figure>'''

def build():
    if OUT.exists():
        for p in OUT.iterdir():
            if p.name in ("favicon.svg", "favicon-32.png", "apple-touch-icon.png", "icon-512.png", "favicon.ico"): continue
            shutil.rmtree(p) if p.is_dir() else p.unlink()
    (OUT / "fonts").mkdir(parents=True, exist_ok=True); (OUT / "img").mkdir(exist_ok=True)
    for f in ["Barlow-400", "Barlow-500", "Barlow-600", "Barlow-700", "BarlowCondensed-600", "BarlowCondensed-700", "LondrinaSolid-900", "LondrinaSolid-400", "KaushanScript-400", "AmaticSC-700"]:
        shutil.copy(G / "fonts" / f"{f}.woff2", OUT / "fonts")
    for f in ["lockup-horizontal.svg", "lockup-stacked.svg", "lockup-stacked-dark.png", "emblem.svg"]:
        shutil.copy(G.parent / "brand" / f, OUT / "img")
    shutil.copy(G / "styles.css", OUT); shutil.copy(G / "script.js", OUT)
    # OG image
    st = (G.parent / "brand" / "lockup-stacked.svg").read_text()
    inner = st.split(">", 1)[1].rsplit("</svg>", 1)[0]
    og = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="#121315"/><rect x="24" y="24" width="1152" height="582" rx="18" fill="none" stroke="#E5B94E" stroke-width="3"/>
<svg x="40" y="15" width="600" height="600" viewBox="0 0 1000 1000">{inner}</svg>
<text x="690" y="270" font-family="Barlow Condensed, Arial Narrow, sans-serif" font-weight="700" font-size="44" fill="#F6F2E8" letter-spacing="2">THE AUTO MECHANIC</text><text x="690" y="322" font-family="Barlow Condensed, Arial Narrow, sans-serif" font-weight="700" font-size="44" fill="#F6F2E8" letter-spacing="2">THAT COMES TO YOU</text>
<text x="690" y="410" font-family="Barlow Condensed, Arial Narrow, sans-serif" font-weight="700" font-size="58" fill="#E5B94E">(904) 622-0872</text></svg>'''
    cairosvg.svg2png(bytestring=og.encode(), write_to=str(OUT / "img" / "og.png"), output_width=1200)

    # HOME
    chips = "".join(f'<button class="chip" type="button" data-sym="{k}" data-svc="{svc}" aria-pressed="false">{t}</button>' for k, t, svc in SYMPTOMS)
    answers = "".join(f'''<div class="ans" data-svc="{s['slug']}" hidden>{icon(s["icon"], "ico ans-ico")}<div><p class="ans-k">Sounds like</p><h3>{s["name"]}</h3><p>{s["intro"].split(". ")[0]}.</p>
<p class="ans-cta"><a class="btn gold" href="tel:{TEL}">{icon("phone")}<span>Call about it</span></a><a class="btn ghost" href="services/{s['slug']}/">How it works</a></p></div></div>''' for s in SERVICES)
    home = f'''
<div class="intro" id="intro" hidden><div class="intro-in"><img src="img/lockup-stacked.svg" alt="" width="420" height="420"><span class="intro-gloss"></span></div><button class="intro-skip" type="button">Skip intro</button></div>
<section class="hero"><div class="wrap hero-in"><div class="hero-copy">
<p class="script kicker">jacksonville's best</p>
<h1><span class="l1">The auto mechanic</span> <span class="l2">that comes <em>to you.</em></span></h1>
<p class="lede">Brakes, diagnostics, tune-ups, plugs and coils, maintenance and used car inspections, done in your driveway, at work or right where the car quit.</p>
<p class="hero-cta"><a class="btn gold burst" href="tel:{TEL}">{icon("phone")}<span>Call {PHONE}</span></a><a class="btn ghost" href="services/">See the services</a></p>
<ul class="hero-facts"><li>{icon("truck")}Tools on the truck</li><li>{icon("home")}No tow, no waiting room</li><li>{icon("check")}Cause found before parts</li></ul>
</div>{door(0)}</div></section>
{FLOURISH}
<section class="sec picker" id="picker"><div class="wrap"><div class="sec-head reveal"><p class="script kicker">where's it hurting?</p><h2>Tell us what the car is doing.</h2><p>Pick the closest one. You'll see which service fits, then it's one call.</p></div>
<div class="chips reveal" role="group" aria-label="What the car is doing">{chips}</div><div class="answers" aria-live="polite">{answers}<p class="ans-empty">Tap the one that sounds like your car and the matching service shows up here.</p></div></div></section>
<section class="sec svc"><div class="wrap"><div class="sec-head reveal"><p class="script kicker">painted on the door</p><h2>Seven jobs. One truck.</h2></div><div class="placards">{"".join(svc_card(s, 0) for s in SERVICES)}</div></div></section>
{FLOURISH}
<section class="sec how"><div class="wrap"><div class="sec-head reveal"><p class="script kicker">how a visit goes</p><h2>The shop pulls into your driveway.</h2></div>
<ol class="steps"><li class="reveal"><span class="st-n">1</span>{icon("phone")}<h3>Call</h3><p>Say what the car is doing and where it's parked: home, work or the side of the road.</p></li>
<li class="reveal"><span class="st-n">2</span>{icon("truck")}<h3>The truck rolls up</h3><p>Diagnostic and repair equipment rides along, so the cause gets found on the spot.</p></li>
<li class="reveal"><span class="st-n">3</span>{icon("wrench")}<h3>Fixed where it sits</h3><p>Options explained, then most repairs get done right there. You skip the tow and the waiting room.</p></li>
<li class="reveal"><span class="st-n">4</span>{icon("tow")}<h3>Needs a lift?</h3><p>If a job truly needs a shop, a reputable tow gets arranged and help finding you a safe ride home.</p></li></ol></div></section>
<section class="sec miles"><div class="wrap miles-in"><div class="sec-head reveal"><p class="script kicker">mile markers</p><h2>Two numbers worth knowing.</h2><p>Rules of thumb from the truck. Your car's own schedule wins, and it gets checked every visit.</p></div>
<div class="odos">{odo(30000, '<b>Tune-up</b> about every 30,000 miles, tailored to your car. <a href="services/engine-tune-ups/">Tune-ups →</a>')}{odo(50000, '<b>Brake pads</b> average around 50,000 miles, less with heat and hard stops. <a href="services/brake-replacement-and-repair/">Brakes →</a>')}</div></div></section>
<section class="sec area"><div class="wrap area-in"><div class="sec-head reveal"><p class="script kicker">on the route</p><h2>From Callahan to the beaches.</h2><p>Orange Park, Ortega, Avondale, Springfield, Downtown, South Jacksonville, Atlantic Beach and Jacksonville Beach, plus Palm Coast down I-95.</p><p><a class="btn ghost" href="service-area/">See the service area</a></p></div>{route_map(0)}</div></section>
<section class="sec final"><div class="wrap final-in reveal"><p class="script kicker">car acting up?</p><h2>One call and the mechanic comes to you.</h2><p class="final-phone"><a href="tel:{TEL}">{PHONE}</a></p><p class="hero-cta"><a class="btn gold burst" href="tel:{TEL}">{icon("phone")}<span>Call now</span></a><a class="btn ghost" href="contact/">What to have ready</a></p></div></section>'''
    page("", 0, f"{NAME} | Mobile Mechanic in Jacksonville, FL", "Mobile mechanic in Jacksonville, FL. On-site repair, diagnostics, brakes, spark plugs, tune-ups, maintenance and used car inspections at your home or work. Call (904) 622-0872.", home, "", [business_schema()])
    (OUT / "index.html").write_text((OUT / "index.html").read_text())

    # SERVICES HUB
    hub = f'''<section class="phero"><div class="wrap"><p class="crumb"><a href="../">Home</a> / Services</p><p class="script kicker">the menu on the door</p><h1>Mobile mechanic services</h1><p class="lede">Every job here happens where your car is parked. Pick one to see what's covered and how the visit goes.</p></div></section>{FLOURISH}
<section class="sec"><div class="wrap"><div class="placards">{"".join(svc_card(s, 1) for s in SERVICES)}</div>
<div class="also reveal"><h2>Also handled on site</h2><ul class="ticks">{"".join(f"<li>{icon('check')}{x}</li>" for x in ["Battery replacement","Starter replacement","Alternators","Water pumps","Fuel pumps","No-start diagnostics","Electrical problems","Mobile tire repair"])}</ul><p>Not sure which one you need? <a href="../#picker">Use the symptom picker</a> or just call <a href="tel:{TEL}">{PHONE}</a>.</p></div></div></section>'''
    page("services/", 1, f"Services | {NAME}", "Mobile mechanic services in Jacksonville: on-site repair, diagnostics, brakes, spark plugs and coils, tune-ups, maintenance and used car inspections.", hub, "services/", [business_schema(), crumbs([("Home", ""), ("Services", "services/")])])

    for i, s in enumerate(SERVICES):
        others = [x for x in SERVICES if x["slug"] != s["slug"]][:3]
        body = f'''<section class="phero svc-hero"><div class="wrap svc-hero-in"><div><p class="crumb"><a href="../../">Home</a> / <a href="../">Services</a> / {s["name"]}</p><p class="script kicker">{s["tag"].rstrip(".").lower()}</p><h1>{s["name"]}</h1><p class="lede">{s["intro"]}</p>
<p class="hero-cta"><a class="btn gold burst" href="tel:{TEL}">{icon("phone")}<span>Call {PHONE}</span></a></p></div><div class="svc-badge">{icon(s["icon"], "ico big-ico")}<span class="svc-num">{i+1:02d}<small>/07</small></span></div></div></section>{FLOURISH}
<section class="sec"><div class="wrap two">
<div class="panel reveal"><h2>What's covered</h2><ul class="ticks">{"".join(f"<li>{icon('check')}{c}</li>" for c in s["covers"])}</ul></div>
<div class="panel reveal"><h2>Call if…</h2><ul class="ticks warn">{"".join(f"<li>{icon('check')}{c}</li>" for c in s["signs"])}</ul></div></div>
<div class="wrap visit reveal"><p class="script kicker">how the visit goes</p><p class="visit-p">{s["visit"]}</p></div></section>
<section class="sec more"><div class="wrap"><h2 class="reveal">Other jobs on the truck</h2><div class="placards three">{"".join(svc_card(o, 2) for o in others)}</div></div></section>
<section class="sec final"><div class="wrap final-in reveal"><h2>{s["name"]}, at your place.</h2><p class="final-phone"><a href="tel:{TEL}">{PHONE}</a></p></div></section>'''
        sch = [{"@context": "https://schema.org", "@type": "Service", "name": s["name"], "serviceType": s["name"], "description": s["intro"], "provider": {"@id": BASE + "#business"}, "areaServed": "Jacksonville, FL", "url": BASE + f"services/{s['slug']}/"}, business_schema(), crumbs([("Home", ""), ("Services", "services/"), (s["name"], f"services/{s['slug']}/")])]
        page(f"services/{s['slug']}/", 2, f"{s['name']} in Jacksonville, FL | {SHORT} Mobile Mechanic", f"{s['short']} Mobile {s['name'].lower()} in Jacksonville, FL. Call (904) 622-0872.", body, "services/", sch)

    # SERVICE AREA
    cards = "".join(f'<li class="reveal">{icon("pin")}<span>{a[0]}</span></li>' for a in AREAS) + f'<li class="reveal far">{icon("pin")}<span>{AREA_EXTRA}</span></li>'
    area = f'''<section class="phero"><div class="wrap"><p class="crumb"><a href="../">Home</a> / Service Area</p><p class="script kicker">on the route</p><h1>Where the truck goes</h1><p class="lede">Jacksonville and the neighborhoods around it, from Callahan in the north to the beaches and Orange Park, with Palm Coast down I-95.</p></div></section>{FLOURISH}
<section class="sec"><div class="wrap area-in area-page">{route_map(1)}<div><ul class="arealist">{cards}</ul><p class="muted">Close by but not on the list? Call <a href="tel:{TEL}">{PHONE}</a> and ask. Used car inspections can be done in and out of Jacksonville.</p></div></div></section>
<section class="sec final"><div class="wrap final-in reveal"><h2>Tell us where the car is.</h2><p class="final-phone"><a href="tel:{TEL}">{PHONE}</a></p></div></section>'''
    page("service-area/", 1, f"Service Area | {NAME}", "Mobile mechanic serving Jacksonville, Callahan, Orange Park, Ortega, Avondale, Springfield, Downtown, South Jacksonville, Atlantic Beach, Jacksonville Beach and Palm Coast.", area, "service-area/", [business_schema(), crumbs([("Home", ""), ("Service Area", "service-area/")])])

    # ABOUT
    about = f'''<section class="phero"><div class="wrap"><p class="crumb"><a href="../">Home</a> / About</p><p class="script kicker">jacksonville's best</p><h1>A repair shop on wheels</h1><p class="lede">{NAME} services vehicles on location all over Jacksonville. The idea is simple: your time matters more than a waiting room, and most cars can be fixed right where they are.</p></div></section>{FLOURISH}
<section class="sec"><div class="wrap aboutgrid">
<article class="panel reveal">{icon("truck","ico big-ico")}<h2>Everything rides on the truck</h2><p>Diagnostic equipment and repair tools travel with the mechanic, so the test and most of the fix happen in the same visit. No tow, no ride to the shop, no day lost.</p></article>
<article class="panel reveal">{icon("scan","ico big-ico")}<h2>Cause first, then parts</h2><p>No repairs until the problem is certain. You get an honest assessment and real options, then you choose what's right for you and your car.</p></article>
<article class="panel reveal">{icon("tow","ico big-ico")}<h2>With you start to finish</h2><p>If a job truly needs a shop lift, a reputable tow gets arranged and you get help securing a safe ride home.</p></article>
<article class="panel reveal">{icon("home","ico big-ico")}<h2>Contactless if you like</h2><p>Stay inside and watch from the window while the work happens in your driveway. Contactless service is available on request.</p></article>
</div></section>
<section class="sec final"><div class="wrap final-in reveal"><p class="script kicker">always on call</p><h2>Call and the shop comes to you.</h2><p class="final-phone"><a href="tel:{TEL}">{PHONE}</a></p></div></section>'''
    page("about/", 1, f"About | {NAME}", "A mobile auto repair service that comes to your home or work in Jacksonville, FL with diagnostic and repair equipment on the truck.", about, "about/", [business_schema(), crumbs([("Home", ""), ("About", "about/")])])

    # CONTACT
    opts = "".join(f'<option value="{s["name"]}">{s["name"]}</option>' for s in SERVICES)
    contact = f'''<section class="phero"><div class="wrap"><p class="crumb"><a href="../">Home</a> / Contact</p><p class="script kicker">one call</p><h1>Call the mechanic</h1><p class="final-phone left"><a href="tel:{TEL}">{PHONE}</a></p><p class="lede">On call for Jacksonville and the surrounding area. Call to set a time that works for you.</p><p class="hero-cta"><a class="btn gold burst" href="tel:{TEL}">{icon("phone")}<span>Call now</span></a><a class="btn ghost" href="{FB}" rel="noopener" target="_blank">{icon("fb")}<span>Facebook</span></a></p></div></section>{FLOURISH}
<section class="sec"><div class="wrap two">
<div class="panel reveal"><h2>Have these handy</h2><ul class="ticks">{"".join(f"<li>{icon('check')}{x}</li>" for x in ["Year, make and model","Where the car is parked","What it's doing, and when it started","Any warning lights on the dash","A good time for the visit"])}</ul></div>
<form class="panel prep reveal" id="prep" onsubmit="return false"><h2>Call notes</h2><p class="muted">Jot it down here, copy it, and you won't forget a thing on the phone. Nothing is sent anywhere.</p>
<label>Vehicle<input name="veh" placeholder="2014 Honda Accord" autocomplete="off"></label>
<label>Where it's parked<input name="loc" placeholder="Home in Avondale" autocomplete="off"></label>
<label>Service<select name="svc"><option value="">Not sure yet</option>{opts}</select></label>
<label>What it's doing<textarea name="what" rows="3" placeholder="Grinding from the front left when I brake"></textarea></label>
<p class="prep-out" id="prepOut" aria-live="polite"></p><p class="hero-cta"><button class="btn ghost" type="button" id="prepCopy">{icon("copy")}<span>Copy notes</span></button><a class="btn gold" href="tel:{TEL}">{icon("phone")}<span>Call</span></a></p></form></div></section>'''
    page("contact/", 1, f"Contact | {NAME}", "Call (904) 622-0872 for a mobile mechanic in Jacksonville, FL. The mechanic comes to your home, work or roadside.", contact, "contact/", [business_schema(), crumbs([("Home", ""), ("Contact", "contact/")])])

    # 404 (absolute paths for any depth)
    nf = f'''<section class="phero nf"><div class="wrap"><p class="script kicker">wrong driveway</p><h1>This page isn't here.</h1><p class="lede">The truck pulled up to the wrong address. Try the home page, the services, or just call.</p><p class="hero-cta"><a class="btn gold" href="tel:{TEL}">{icon("phone")}<span>{PHONE}</span></a><a class="btn ghost" href="/jacksonvilleflmobilemechanic-demo/">Home</a><a class="btn ghost" href="/jacksonvilleflmobilemechanic-demo/services/">Services</a></p></div></section>'''
    h = head(f"Page not found | {NAME}", "Page not found.", "404.html", 0) + header(0, "x") + nf + footer(0)
    h = h.replace('href="favicon', 'href="/jacksonvilleflmobilemechanic-demo/favicon').replace('href="apple', 'href="/jacksonvilleflmobilemechanic-demo/apple').replace('href="fonts/', 'href="/jacksonvilleflmobilemechanic-demo/fonts/').replace('href="styles', 'href="/jacksonvilleflmobilemechanic-demo/styles').replace('src="script', 'src="/jacksonvilleflmobilemechanic-demo/script').replace('src="img/', 'src="/jacksonvilleflmobilemechanic-demo/img/')
    for t, p in NAV: h = h.replace(f'href="{p}"', f'href="/jacksonvilleflmobilemechanic-demo/{p}"')
    h = h.replace('href="services/', 'href="/jacksonvilleflmobilemechanic-demo/services/').replace('href="" aria-label', 'href="/jacksonvilleflmobilemechanic-demo/" aria-label').replace('<meta name="description"', '<meta name="robots" content="noindex"><meta name="description"')
    (OUT / "404.html").write_text(h)

    # SEO files
    urls = ["", "services/"] + [f"services/{s['slug']}/" for s in SERVICES] + ["service-area/", "about/", "contact/"]
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{BASE}{u}</loc><lastmod>2026-12-05</lastmod></url>" for u in urls) + "</urlset>\n")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /generator/\nDisallow: /brand/\nSitemap: {BASE}sitemap.xml\n")
    (OUT / "llms.txt").write_text(f"""# {NAME}

> Mobile auto mechanic in Jacksonville, Florida. The mechanic drives to the customer's home, work or roadside with diagnostic and repair equipment and fixes most problems on site.

- Phone: {PHONE}
- Service area: {", ".join(a[0] for a in AREAS)}, and {AREA_EXTRA}
- Facebook: {FB}
- Hours: on call; call to set a time

## Services
""" + "".join(f"- [{s['name']}]({BASE}services/{s['slug']}/): {s['short']}\n" for s in SERVICES) + f"""
## Also handled on site
Battery replacement, starters, alternators, water pumps, fuel pumps, no-start diagnostics, electrical problems, mobile tire repair.

## Pages
- [Service area]({BASE}service-area/)
- [About]({BASE}about/)
- [Contact]({BASE}contact/)
""")
    (OUT / ".nojekyll").write_text("")
    print("built", sum(1 for _ in OUT.rglob("*.html")), "pages")

if __name__ == "__main__":
    build()
