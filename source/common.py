import html, json, urllib.parse, os
PROD = os.environ.get("FW_PROD", "1") == "1"   # clean build for publishing: no review bar, no build notes
CLAUDE_META = "" if PROD else '<meta name="claude:viewport-fit-sides" content="cover">'
from content import CLINIC as C, HOURS, CTA, PROMOS, CATS, SERVICES, SVC, href, REVIEWS, SAMPLE_NOTE, MEGA_PROMO, DENTISTS, STAFF
from content import (LATE_DAY, LATE_CLOSE, LATE_HOURS, USUAL_DAYS, USUAL_HOURS, CLOSED_DAYS, HOURS_SHORT, HOURS_SENTENCE,
                     HOURS_JS, LATE_JS, SCHEMA_HOURS, USUAL_ABBR, CLOSED_ABBR)
SMS_CONSENT = ('By sending, you agree to get texts from Fernwood about your request. Msg &amp; data rates may apply. '
               'Reply STOP to opt out, HELP for help. <a href="privacy.html#sms-a2p-compliance">SMS policy</a>')   # A2P wording (Marwan, 9 Dec)
# Opening hours for the scripts (open-now badge, booking calendar), from content.OPEN
HOURS_SCRIPT = f'<script>window.FW_HOURS={json.dumps(HOURS_JS)};window.FW_LATE={json.dumps(LATE_JS)};</script>'

e = html.escape
FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=Inter:wght@400;500;600;700;800&display=swap">'

def ic(name, cls=""):
    P = {
     "expand": '<path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/>',
     "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
     "msg": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
     "pin": '<path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.6"/>',
     "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
     "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
     "cal": '<rect x="3" y="4.5" width="18" height="16" rx="2"/><path d="M3 9.5h18M8 2.5v4M16 2.5v4"/>',
     "tooth": '<path d="M12 5.5c-2-1.8-5.5-2.2-7 .2-1.6 2.6-.2 6 .8 8.6.8 2 1 6.2 2.6 6.2 1.8 0 1.5-4.5 3.6-4.5s1.8 4.5 3.6 4.5c1.6 0 1.8-4.2 2.6-6.2 1-2.6 2.4-6-.8-8.6-1.5-2.4-5-2-7-.2z"/>',
     "shield": '<path d="M12 3 4 6v6c0 4.5 3.4 8.3 8 9 4.6-.7 8-4.5 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
     "alert": '<path d="M12 3 2 20h20z"/><path d="M12 10v4M12 17h.01"/>',
     "star": '<path d="m12 3 2.8 5.7 6.2.9-4.5 4.4 1 6.2L12 17.3 6.5 20.2l1-6.2L3 9.6l6.2-.9z"/>',
     "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
     "down": '<path d="m6 9 6 6 6-6"/>',
     "check": '<path d="m5 12 5 5 9-10"/>',
     "smile": '<circle cx="12" cy="12" r="9"/><path d="M8 14s1.5 2 4 2 4-2 4-2M9 9h.01M15 9h.01"/>',
     "heart": '<path d="M12 20s-7-4.5-9-9a4.8 4.8 0 0 1 9-3 4.8 4.8 0 0 1 9 3c-2 4.5-9 9-9 9z"/>',
     "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M18 6l-2.5 2.5M8.5 15.5 6 18"/>',
     "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
     "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.5 3.4-5.5 6.5-5.5s5.7 2 6.5 5.5"/><circle cx="17" cy="9" r="2.6"/><path d="M16.5 14.2c2.4.2 4.3 2 5 4.8"/>',
     "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
     "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
     "card": '<rect x="2.5" y="5" width="19" height="14" rx="2"/><path d="M2.5 10h19M6 15h4"/>',
    }
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>'

FB = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5 20.5V13h2.6l.4-3h-3V8.1c0-.9.3-1.5 1.5-1.5h1.6V3.9c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9V10H8v3h2.5v7.5z"/></svg>'
IG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 7.3a4.7 4.7 0 1 0 0 9.4 4.7 4.7 0 0 0 0-9.4zm0 7.7a3 3 0 1 1 0-6 3 3 0 0 1 0 6zM17 6a1.1 1.1 0 1 0 0 2.2A1.1 1.1 0 0 0 17 6zM12 2.5c-2.6 0-2.9 0-3.9.1-3.5.2-5.4 2.1-5.6 5.6-.1 1-.1 1.3-.1 3.8s0 2.9.1 3.9c.2 3.5 2.1 5.4 5.6 5.6 1 .1 1.3.1 3.9.1s2.9 0 3.9-.1c3.5-.2 5.4-2.1 5.6-5.6.1-1 .1-1.3.1-3.9s0-2.8-.1-3.8c-.2-3.5-2.1-5.4-5.6-5.6-1-.1-1.3-.1-3.9-.1zm0 1.7c2.5 0 2.8 0 3.8.1 2.5.1 3.7 1.3 3.8 3.8.1 1 .1 1.3.1 3.8s0 2.9-.1 3.9c-.1 2.5-1.3 3.7-3.8 3.8-1 .1-1.3.1-3.8.1s-2.9 0-3.9-.1c-2.5-.1-3.7-1.3-3.8-3.8-.1-1-.1-1.3-.1-3.9s0-2.8.1-3.8c.1-2.5 1.3-3.7 3.8-3.8 1-.1 1.3-.1 3.9-.1z"/></svg>'

def social():
    return (f'<div class="social"><a href="{C["facebook"]}" target="_blank" rel="noopener" aria-label="Fernwood on Facebook">{FB}</a>'
            f'<a href="{C["instagram"]}" target="_blank" rel="noopener" aria-label="Fernwood on Instagram">{IG}</a></div>')

def note(t): return '' if PROD else f'<span class="note">{e(t)}</span>'

PV_LINKS = [("home.html", "Website", "site"), ("services.html", "Service pages", "services"), ("journey.html", "Booking & text", "journey")]

def preview_bar(group):
    if PROD: return ''
    links = "".join(f'<a href="{h}"{" aria-current=page" if g == group else ""}>{t}</a>' for h, t, g in PV_LINKS)
    return (f'<div class="pv"><a class="pv-title" href="index.html">Fernwood website<small>Draft 5</small></a><nav aria-label="Draft sections">{links}</nav>'
            '<div class="pv-tools"><div class="seg" role="group" aria-label="Preview size"><button data-view="desktop" aria-pressed="true">Desktop</button><button data-view="phone" aria-pressed="false">Phone</button></div>'
            '<button class="ghost" id="pv-notes" aria-pressed="false">Build notes</button></div></div>')

def topbar():
    return (f'<div class="topbar"><div class="w">'
            f'<a class="hide-s" href="{C["maps"]}" target="_blank" rel="noopener">{ic("pin")}{e(C["street"])}, {e(C["city"])}</a>'
            f'<a class="hide-s" href="mailto:{C["email"]}">{ic("mail")}{C["email"]}</a>'
            f'<div class="right"><a class="rate" href="{C["reviews"]}" target="_blank" rel="noopener" aria-label="Google rating {C["rating"]} out of 5 from {C["nreviews"]} reviews"><span class="stars">★★★★★</span><b>{C["rating"]}</b> Google rating</a>{social()}</div>'
            f'</div></div>')

def mega():
    cols = ""
    for key, title, _ in CATS:
        items = "".join(f'<a href="{href(s["slug"])}">{e(s["name"])}</a>' for s in SERVICES if s["cat"] == key)
        cols += f'<div class="col"><h4>{e(title)}</h4>{items}</div>'
    P = MEGA_PROMO   # Marwan, 10 Dec: a picture with a headline and a button beside the list (content.py)
    promo = (f'<a class="mpromo" href="{P["href"]}" data-cta="menu-promo" data-loc="menu"><img src="media/{P["img"]}" alt="" loading="lazy">'
             f'<span class="mp-t"><small>{e(P["eyebrow"])}</small><b>{e(P["title"])}</b><span>{e(P["text"])}</span><span class="mp-go">{e(P["cta"])} →</span></span></a>')
    return (f'<div class="menu mega"><div class="cols">{cols}<div class="all"><a href="services.html">See all services →</a>'
            f'<span class="promo"><b>50% off GLO whitening</b> until Dec 31</span></div></div>{promo}</div>')

def header(cur=""):
    def a(h, t, key, cls=""):
        return f'<a href="{h}"{" aria-current=page" if cur == key else ""}{f" class={cls}" if cls else ""}>{t}</a>'
    # Menu order (Marwan, 10 Dec meeting): Services first, About near the end, then Contact. Contact also sits inside
    # the About menu, so when the header gets narrow the top-level Contact link hides and nothing is lost.
    about_cur = cur in ("about", "team", "careers", "contact")
    nav = (f'<nav class="nav" aria-label="Main">'
           f'<div class="dd dd-svc{" cur" if cur == "services" else ""}"><button aria-expanded="false" aria-haspopup="true">Services {ic("down")}</button>{mega()}</div>'
           + a("emergency.html", "Emergency", "emergency", "emerg") + a("new-patients.html", "New Patients", "new") + a("insurance.html", "Insurance", "insurance")
           + a("cdcp.html", "CDCP", "cdcp")
           + f'<div class="dd{" cur" if about_cur else ""}"><button aria-expanded="false" aria-haspopup="true">About {ic("down")}</button>'
           f'<div class="menu"><a href="about.html">About us<small>Our story and our office</small></a><a href="team.html">Our team<small>Meet the people who care for you</small></a>'
           f'<a href="careers.html">Careers<small>Join the Fernwood team</small></a><a href="contact.html">Contact us<small>Call, text, email or visit</small></a></div></div>'
           + a("contact.html", "Contact", "contact", "ct") + '</nav>')
    groups = ""
    for key, title, _ in CATS:
        groups += f'<h5>{e(title)}</h5>' + "".join(f'<a href="{href(s["slug"])}">{e(s["name"])}</a>' for s in SERVICES if s["cat"] == key)
    mnav = (f'<div class="mnav" id="mnav"><details><summary>Services</summary>{groups}<a href="services.html"><b>See all services →</b></a></details>'
            f'<a href="emergency.html">Emergency</a><a href="new-patients.html">New Patients</a><a href="insurance.html">Insurance</a><a href="cdcp.html">CDCP</a>'
            f'<details><summary>About</summary><a href="about.html">About us</a><a href="team.html">Our team</a><a href="careers.html">Careers</a></details><a href="contact.html">Contact</a>'
            f'<div class="btns"><a class="btn line" href="tel:{C["telh"]}" data-cta="call" data-loc="menu">{ic("phone")}Call {C["tel"]}</a><a class="btn go" href="book.html" data-cta="book" data-loc="menu">{CTA}</a></div></div>')
    return (f'<header class="head"><div class="w"><a class="brand" href="home.html" aria-label="Fernwood Family Dentistry, home">'
            f'<img class="mark" src="media/fw-logo.png" alt="" width="72" height="58"><span><b>Fernwood Family<br>Dentistry</b><small>{C["formerly"]}</small></span></a>'
            f'{nav}<a class="tel" href="tel:{C["telh"]}" data-cta="call" data-loc="header" aria-label="Call {C["tel"]}">{ic("phone")}<span class="t">{C["tel"]}</span></a>'
            f'<a class="btn go" href="book.html" data-cta="book" data-loc="header">{CTA}</a>'
            f'<button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="mnav">{ic("menu")}</button></div>{mnav}</header>')

def promo_bar():
    return ('<div class="promo-bar"><div class="w"><a href="service-teeth-whitening.html"><b>50% off</b> GLO teeth whitening until Dec 31 →</a>'
            '<a href="service-dental-implants.html"><b>New:</b> dental implants now at Fernwood →</a>' + note("Promos from Muhannad's list, 26 Nov") + '</div></div>')

def hours_table(compact=False):
    rows = "".join(f'<tr data-d="{d}"{" class=late" if late else ""}><th>{day}</th><td>{h}{" · late" if late else ""}</td></tr>' for day, h, d, late in HOURS)
    return f'<table class="hours"><tbody>{rows}</tbody></table>'

def footer():
    return (f'<footer class="foot"><div class="w"><div class="cols">'
            f'<div><a class="logo-link" href="home.html" aria-label="Fernwood Family Dentistry, home"><img src="media/fw-logo-white.png" alt="Fernwood Family Dentistry: 40 years serving our community" width="180" height="159" loading="lazy"></a>'
            f'<div class="contact"><a href="{C["maps"]}" target="_blank" rel="noopener">{ic("pin")}<span>{e(C["street"])}<br>{e(C["city"])}, {C["prov"]} {C["postal"]}</span></a>'
            f'<a href="tel:{C["telh"]}" data-cta="call" data-loc="footer">{ic("phone")}{C["tel"]}</a>'
            f'<a href="mailto:{C["email"]}">{ic("mail")}{C["email"]}</a></div><div style="margin-top:14px">{social()}</div></div>'
            f'<div><b>Hours</b><ul><li>{USUAL_ABBR}: {USUAL_HOURS}</li><li class="late">{LATE_DAY[:3]}: {LATE_HOURS}</li><li>{CLOSED_ABBR}: Closed</li></ul><p style="margin-top:12px;color:#C9D3E6" class="status" data-status>Open hours</p></div>'
            f'<div><b>Patients</b><ul><li><a href="new-patients.html">New patients</a></li><li><a href="book.html">{CTA}</a></li><li><a href="insurance.html">Insurance</a></li><li><a href="cdcp.html">CDCP</a></li><li><a href="emergency.html">Emergency care</a></li><li><a href="contact.html">Contact us</a></li></ul></div>'
            f'<div><b>Clinic</b><ul><li><a href="about.html">About us</a></li><li><a href="team.html">Our team</a></li><li><a href="services.html">All services</a></li><li><a href="careers.html">Careers</a></li></ul></div>'
            f'</div><div class="legal"><span>© 2026 Fernwood Family Dentistry. All rights reserved. {C["formerly"]}.</span>'
            f'<span class="links"><a href="privacy.html">Privacy Policy</a><a href="terms.html">Terms &amp; Conditions</a><a href="accessibility.html">Accessibility</a></span></div></div></footer>')

def dock():
    return (f'<div class="dock"><a class="btn line" href="tel:{C["telh"]}" data-cta="call" data-loc="dock">{ic("phone")}Call</a>'
            f'<button class="btn line" data-contact="text" data-loc="dock">{ic("msg")}Text</button>'
            f'<a class="btn go" href="book.html" data-cta="book" data-loc="dock">{CTA}</a></div>'
            f'<div class="ask"><button data-contact="text" data-loc="float">{ic("msg")}Text us</button></div>')

TEXT_REASONS = ["Book a visit", "Tooth pain or emergency", "Insurance or CDCP", "A question about a treatment", "Change or cancel a visit", "Something else"]

def sheet():
    """The "Text us" pop-up (Heath, 10 Dec): a simple form with name, mobile number and the reason. The team texts back from GHL."""
    opts = "".join(f"<option>{r}</option>" for r in TEXT_REASONS)
    return (f'<dialog class="sheet" id="contact-sheet" aria-labelledby="cs-t"><div class="in">'
            f'<button class="x" data-close aria-label="Close">×</button>'
            f'<h3 id="cs-t">Text us</h3><p class="sub">Leave your name and number and we text you back, usually within minutes during office hours.</p>'
            f'<form class="tx" data-text-form novalidate>'
            f'<label for="tx-name">Your name</label><input id="tx-name" name="name" autocomplete="name" required>'
            f'<label for="tx-tel">Mobile number</label><input id="tx-tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" placeholder="(905) 555-0123" required>'
            f'<label for="tx-why">Reason for the text</label><select id="tx-why" name="reason" required><option value="">Choose one</option>{opts}</select>'
            f'<p class="err" role="alert" hidden></p>'
            f'<button class="btn go" type="submit">{ic("msg")}Text me</button>'
            f'<p class="fine">{SMS_CONSENT}</p></form>'
            f'<div class="tx-done" tabindex="-1" hidden><b class="tx-thanks">Thanks! We\'ll text you shortly.</b>'
            f'<p class="demo">Demo only. On the live site this goes to Go High Level and the team texts you back.</p></div>'
            f'<p class="num">Prefer to call? <a href="tel:{C["telh"]}" data-cta="call" data-loc="sheet">Call {C["tel"]}</a></p>'
            f'</div></dialog>')

def ask_block(topic, loc):
    """Ask-a-question form for service pages (Marwan, 9 Dec): goes to GHL on the live site, a team member calls back."""
    return (f'<section class="sec ask-sec"><div class="w split top"><div class="stack"><span class="eyebrow">Ask a question</span>'
            f'<h2>Questions about {e(topic)}? <em>Ask us</em></h2>'
            f'<p class="lead">Send a quick question. A team member texts or calls you back, usually the same day, and can book you in if you like.</p>'
            f'<p>Prefer to talk? <a class="link" href="tel:{C["telh"]}" data-cta="call" data-loc="ask-{loc}">Call {C["tel"]}</a></p></div>'
            f'<form class="form" data-demo="ask-{loc}" novalidate><h3>Send a question</h3>'
            f'<div class="row2"><label>First name<input id="q-first-{loc}" autocomplete="given-name"></label><label>Mobile<input id="q-tel-{loc}" type="tel" autocomplete="tel"></label></div>'
            f'<label>Your question<textarea id="q-msg-{loc}"></textarea></label><button class="btn go" type="submit">Send my question</button>'
            f'<p class="fine">{SMS_CONSENT}. Please don\'t include detailed health information.</p>'
            f'<p class="ok" hidden tabindex="-1">Demo only. On the live site this goes to the Fernwood inbox in Go High Level.</p></form></div></section>')

def faq(items):
    return '<div class="faq">' + "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in items) + '</div>'

def ready(title="Ready when <em>you are</em>", text="Send a request in under a minute, or call us and we'll find you a time.", loc="ready", service=""):
    hash_ = f"#{service}" if service else ""
    return (f'<section class="ready sec"><div class="w row"><div class="stack"><span class="eyebrow">Book your visit</span><h2>{title}</h2><p class="lead">{e(text)}</p>'
            f'<div class="btns"><a class="btn white" href="book.html{hash_}" data-cta="book" data-loc="{loc}">{CTA}</a><a class="btn glass" href="tel:{C["telh"]}" data-cta="call" data-loc="{loc}">{ic("phone")}Call {C["tel"]}</a></div></div>'
            f'<div class="mini"><div><span>New patients</span><b>Welcome, all ages</b></div><div><span>Late hours</span><b>{LATE_DAY}s until {LATE_CLOSE}</b></div>'
            f'<div><span>Insurance</span><b>Direct billing &amp; CDCP</b></div><div><span>Right now</span><b class="status" data-status>Open hours</b></div></div></div></section>')

def schema_dentist():
    return {"@context": "https://schema.org", "@type": "Dentist", "name": C["name"], "telephone": C["tel"], "email": C["email"], "url": C["site"] + "/",
            "address": {"@type": "PostalAddress", "streetAddress": C["street"], "addressLocality": C["city"], "addressRegion": C["prov"], "postalCode": C["postal"], "addressCountry": "CA"},
            "openingHoursSpecification": SCHEMA_HOURS,
            "aggregateRating": {"@type": "AggregateRating", "ratingValue": C["rating"], "reviewCount": C["nreviews"]},
            "sameAs": [C["facebook"], C["instagram"]], "areaServed": ["Mississauga", "Erin Mills"]}

def page(title, desc, body, group="site", cur="", path="", schema=None, chrome=True, extra_head="", promo=True, full_doc=True, site_class="", pre_site=""):
    # site pages get a canonical URL; pages without one (ad landing pages) stay out of Google
    index_tag = f'<link rel="canonical" href="{C["site"]}/{path}">' if path is not None else '<meta name="robots" content="noindex">'
    sc = schema or []
    if chrome: sc = [schema_dentist()] + sc
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s)}</script>' for s in sc)
    head = (f'<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
            f'<title>{e(title)}</title><link rel="icon" type="image/png" href="media/fw-favicon.png"><link rel="apple-touch-icon" href="media/fw-apple-touch.png">'
            f'<meta name="description" content="{e(desc)}">{index_tag}'
            f'{CLAUDE_META}{HOURS_SCRIPT}{FONTS}<link rel="stylesheet" href="assets/site.css">{extra_head}{ld}')
    site = (topbar() + header(cur) + (promo_bar() if promo else "") if chrome else "") + f'<main>{body}</main>' + (footer() + dock() if chrome else "")
    doc = f'{preview_bar(group)}<div class="stage">{pre_site}<div class="site {site_class}">{site}</div></div>{sheet()}<script src="assets/site.js"></script>'
    if PROD:
        doc = f'{pre_site}<div class="site {site_class}">{site}</div>{sheet()}<script src="assets/site.js"></script>'
        return f'<!doctype html><html lang="en-CA"><head>{head}</head><body class="prod">{doc}</body></html>'
    if full_doc:
        return f'<!doctype html><html lang="en-CA"><head>{head}</head><body>{doc}</body></html>'
    return head + doc
