from common import *
from pages_site import phero

CATNAME = {k: t for k, t, _ in CATS}
VID = {"dental-fillings": "v-checkup", "root-canals": "v-emerg", "dentures": "v-consult", "veneers": "v-consult", "dental-bridges": "v-implant",
       "oral-cancer-screening": "v-checkup", "dental-crowns": "v-checkup"}
BOOKHASH = {"checkups-and-cleanings": "checkup", "childrens-dentistry": "kids", "teeth-whitening": "whitening", "dental-implants": "implants", "invisalign": "invisalign", "emergency": "emergency"}

def svc_schema(s, faqs):
    return [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]},
            {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": C["site"] + "/"},
                {"@type": "ListItem", "position": 2, "name": "Services", "item": C["site"] + "/services/"},
                {"@type": "ListItem", "position": 3, "name": s["name"]}]}]

def vcard(v, cap_b, cap):
    return (f'<div class="vcard" style="justify-self:center"><video muted loop playsinline preload="none" poster="media/{v}.jpg"><source src="media/{v}.mp4" type="video/mp4"></video>'
            f'<button class="vplay" aria-label="Play video"></button><div class="cap"><b>{cap_b}</b>{cap}</div></div>')

def related(slugs):
    return '<div class="related">' + "".join(f'<a class="rel" href="{href(x)}"><img src="media/{SVC[x]["img"]}" alt="" loading="lazy"><span class="rt"><b>{e(SVC[x]["name"])}</b><small>{e(SVC[x]["short"])}</small><span class="more">Learn more →</span></span></a>' for x in slugs) + '</div>'

def crumbs(s):
    return [("Services", "services.html"), (CATNAME[s["cat"]], f"services.html#{s['cat']}"), (s["name"], None)]

def standard(s):
    v = VID.get(s["slug"])
    media = vcard(v, "Inside Fernwood", "Filmed at the clinic") if v else f'<div class="collage" style="padding:0"><div class="a" style="width:100%"><img class="ph" src="media/{s["img"]}" alt="" loading="lazy"></div></div>'
    body = phero(CATNAME[s["cat"]], s["h1"], s["lead"], crumbs(s), img=s.get("hero", s["img"]), pos=s.get("hero_pos", "50% 16%" if s.get("hero") else "50% 35%"))
    body += (f'<section class="sec"><div class="w split"><div class="stack"><span class="eyebrow">What it is</span><h2>{e(s["name"])}, <em>explained</em></h2>'
             f'<div class="prose">' + "".join(f'<p>{e(p)}</p>' for p in s["what"]) + f'</div></div>{media}</div></section>')
    body += (f'<section class="sec white"><div class="w split top"><div class="stack"><span class="eyebrow">Is it for you?</span><h2>Signs you <em>might need it</em></h2>'
             f'<ul class="checks one">' + "".join(f'<li>{e(x)}</li>' for x in s["signs"]) + f'</ul></div>'
             f'<div class="stack"><span class="eyebrow">How it works</span><h2>Three <em>simple steps</em></h2><ol class="nsteps">' +
             "".join(f'<li><span><b>{e(a)}</b><p>{e(b)}</p></span></li>' for a, b in s["steps"]) + f'</ol></div></div></section>')
    body += (f'<section class="sec"><div class="w split top"><div class="card pad"><span class="eyebrow">What\'s included</span><ul class="checks one" style="font-weight:500">' +
             "".join(f'<li>{e(x)}</li>' for x in s["incl"]) + f'</ul></div><div class="stack"><div class="callout">{ic("info")}<div><b>Good to know</b>{e(s["good"])}</div></div>'
             f'<div class="callout">{ic("card")}<div><b>Costs and insurance</b>We explain the cost before we start and bill your insurance or CDCP directly.</div></div>'
             f'<div class="btns"><a class="btn go" href="book.html" data-cta="book" data-loc="svc-mid">{CTA}</a><button class="btn line" data-contact="text" data-loc="svc-mid">{ic("msg")}Ask a question</button></div></div></div></section>')
    body += (f'<section class="sec white"><div class="w split top"><div class="stack"><span class="eyebrow">Questions</span><h2>{e(s["name"])} <em>FAQ</em></h2><p>Still wondering? Text us. We reply in minutes.</p></div>{faq(s["faq"])}</div></section>')
    body += ask_block(s["name"][0].lower() + s["name"][1:], s["slug"])
    body += f'<section class="sec tight white"><div class="w stack"><span class="eyebrow">Related services</span>{related(s["related"])}</div></section>'
    body += ready(loc=f"svc-{s['slug']}")
    title = f'{s["name"]} in Mississauga | Fernwood Family Dentistry'
    return page(title, f'{s["lead"]} Fernwood Family Dentistry, Glen Erin & Dundas, Mississauga.', body, "services", "services", f"services/{s['slug']}/", svc_schema(s, s["faq"]))

# ---------- flagship 1: emergency, a triage tool ----------
SYMS = [
 ("pain", "Severe toothache", "today", "Call us today", ["Rinse with warm water and gently floss to remove anything stuck.", "Take an over-the-counter pain reliever as directed on the package.", "Hold a cold compress on your cheek, 15 minutes on, 15 off.", "Don't put aspirin directly on the gum. It can burn."]),
 ("out", "Knocked-out adult tooth", "now", "Call now. Time matters", ["Pick it up by the crown (the white part), not the root.", "If it's dirty, rinse it briefly in milk or water. Don't scrub.", "Try to put it back in its socket and bite on a clean cloth.", "If you can't, keep it in milk and get here within 30 to 60 minutes."]),
 ("broke", "Chipped or broken tooth", "today", "Call us today", ["Save any pieces and rinse your mouth with warm water.", "Use a cold compress for swelling.", "Cover a sharp edge with sugar-free gum or dental wax.", "Avoid chewing on that side until we see you."]),
 ("swell", "Swelling or abscess", "now", "Call now", ["Swelling can mean an infection that needs care quickly.", "Rinse with warm salt water. Don't squeeze or pop anything.", "Go to the hospital if swelling spreads to your eye or neck, or you have trouble breathing or swallowing.", "Otherwise call us and we will see you as soon as we can."]),
 ("lost", "Lost filling or crown", "soon", "Call within a few days", ["Keep the crown somewhere safe and bring it with you.", "Pharmacy dental cement can hold a crown or cover the hole for a short time.", "Avoid sticky and hard food on that side.", "If it hurts, call us sooner."]),
 ("bleed", "Bleeding that won't stop", "now", "Call now", ["Bite firmly on clean gauze or a damp tea bag for 30 minutes.", "Sit upright and avoid rinsing or spitting.", "If heavy bleeding doesn't slow, go to the nearest emergency room."]),
]
def emergency():
    s = SVC["emergency"]
    urg = {"now": ("now", "Urgent"), "today": ("today", "Today"), "soon": ("soon", "Within days")}
    btns = "".join(f'<button aria-pressed="{str(i == 0).lower()}" data-for="sym-{k}">{t}<span class="urg {urg[u][0]}" style="padding:2px 10px;font-size:12px">{urg[u][1]}</span></button>' for i, (k, t, u, _, _) in enumerate(SYMS))
    panels = "".join(f'<div class="panel" id="sym-{k}"{"" if i == 0 else " hidden"}><span class="urg {urg[u][0]}">{ic("clock")} {e(h)}</span><h3 style="font-size:26px;font-family:var(--serif);font-weight:400">{e(t)}: what to do right now</h3>'
                     f'<ol>' + "".join(f'<li>{e(x)}</li>' for x in tips) + f'</ol><div class="btns"><a class="btn {"alert" if u == "now" else "go"}" href="tel:{C["telh"]}" data-cta="call" data-loc="emerg-{k}">{ic("phone")}Call {C["tel"]}</a><button class="btn line" data-contact="text" data-loc="emerg-{k}">{ic("msg")}Text us a photo</button></div></div>'
                     for i, (k, t, u, h, tips) in enumerate(SYMS))
    hero = (f'<section class="phero emerg"><img class="bg" src="media/fw-consult-r.jpg" alt="" fetchpriority="high" style="object-position:50% 30%"><div class="w"><div class="stack">'
            f'<nav class="crumbs" aria-label="Breadcrumb"><a href="home.html">Home</a> / <a href="services.html">Services</a> / Emergency</nav>'
            f'<span class="eyebrow" style="color:#FFB4A2">Emergency dentist · Mississauga</span><h1>Tooth pain? <em style="color:#FFB4A2">We\'ll see you today</em></h1>'
            f'<p class="lead">We keep time open every day for emergencies and see you the same day whenever we can. Call first so we can get ready for you.</p>'
            f'<p class="status" data-status style="color:#fff;font-size:17px">Open hours</p>'
            f'<div class="btns"><a class="btn go" href="tel:{C["telh"]}" data-cta="call" data-loc="emerg-hero">{ic("phone")}Call {C["tel"]}</a><button class="btn glass" data-contact="text" data-loc="emerg-hero">{ic("msg")}Text us</button></div>'
            f'{note("Call-first page: these buttons dial straight away, no extra step")}</div></div></section>')
    body = hero
    body += (f'<section class="sec"><div class="w stack"><span class="eyebrow">What\'s happening?</span><h2>Tap your problem, <em>get the next step</em></h2>'
             f'<p class="prose">Simple first aid you can do now, and how quickly you need to be seen.</p><div class="sym"><div class="opts">{btns}</div><div>{panels}</div></div>'
             f'<div class="callout red">{ic("alert")}<div><b>Go to the hospital or call 911 if</b>swelling spreads to your eye or neck, you have trouble breathing or swallowing, bleeding is heavy and won\'t stop, or you were hurt in an accident or hit your head.</div></div></div></section>')
    body += (f'<section class="sec white"><div class="w split"><div class="stack"><span class="eyebrow">When you call</span><h2>What happens <em>next</em></h2>'
             f'<ol class="nsteps"><li><span><b>Tell us what happened</b><p>We ask a few quick questions and tell you what to do until you get here.</p></span></li>'
             f'<li><span><b>Come in the same day when we can</b><p>We hold time every day for emergencies, including {LATE_DAY} evenings until {LATE_CLOSE}.</p></span></li>'
             f'<li><span><b>Relief first, then a plan</b><p>We find the cause and treat the pain. Then we explain your options and costs before anything else.</p></span></li></ol>'
             f'<div class="btns"><a class="btn go" href="tel:{C["telh"]}" data-cta="call" data-loc="emerg-steps">{ic("phone")}Call {C["tel"]}</a></div></div>'
             f'{vcard("v-emerg", "Gentle, careful care", "Dr. Pedro at Fernwood")}</div></section>')
    treat = ["Severe toothache", "Swelling or abscess", "Broken or chipped teeth", "Knocked-out teeth", "Lost fillings and crowns", "Broken dentures", "Wisdom tooth pain", "Pain after a filling"]
    body += (f'<section class="sec"><div class="w split top"><div class="stack"><span class="eyebrow">What\'s included</span><h2>Emergencies <em>we treat</em></h2><div class="chips">' + "".join(f'<span class="chip">{t}</span>' for t in treat) + '</div></div>'
             f'<div class="stack"><div class="callout">{ic("card")}<div><b>Costs</b>We explain the cost before treatment and bill your insurance or CDCP directly.</div></div><div class="callout">{ic("clock")}<div><b>After hours</b>Text us any time. The assistant replies right away and books the first opening.</div></div></div></div></section>')
    faqs = [("Can I get a same-day appointment?", "Yes, whenever we can. Call as early as you can and we will fit you in."),
            ("Do you see emergencies for new patients?", "Yes. You don't need to be a patient already."),
            ("How much does an emergency visit cost?", "It depends on what you need. We explain the cost before we treat you and bill your insurance or CDCP directly."),
            ("What if it's after hours?", "Text us and we will book the first opening. For swelling that affects breathing or swallowing, go to the nearest emergency room.")]
    body += f'<section class="sec white"><div class="w split top"><div class="stack"><span class="eyebrow">Questions</span><h2>Emergency <em>FAQ</em></h2></div>{faq(faqs)}</div></section>'
    body += ready("In pain? <em>Call us first</em>", "We fit emergencies in the same day whenever we can. New patients welcome.", "emerg-ready", "emergency")
    return page("Emergency Dentist in Mississauga | Same-Day | Fernwood Family Dentistry", "Same-day emergency dental care in Mississauga at Glen Erin & Dundas. Toothache, swelling, broken or knocked-out teeth. Call " + C["tel"] + ".",
                body, "services", "emergency", "services/emergency-dental-care/", svc_schema(s, faqs))

# ---------- flagship 2: implants, a decision guide with contents ----------
def implants():
    s = SVC["dental-implants"]
    body = phero("Restore & replace · New at Fernwood", "Dental implants: <em>the closest thing to a natural tooth</em>", "A fixed, natural-looking replacement for a missing tooth that helps protect your jawbone. Here is everything to know before you decide.", crumbs(s), img="svc-dental-implants.jpg", pos="50% 40%")
    toc = '<nav class="toc" aria-label="On this page"><a href="#what">What an implant is</a><a href="#why">Why replace a tooth</a><a href="#compare">Implant, bridge or denture</a><a href="#steps">The process</a><a href="#fit">Is it right for me?</a><a href="#faq">Questions</a></nav>'
    main = (f'<div class="stack" style="gap:56px">'
            f'<section id="what" class="split"><div class="stack prose"><span class="eyebrow">What an implant is</span><h2>A new root, <em>and a new tooth</em></h2>'
            f'<p>An implant is a small titanium post placed in the jawbone where the tooth root used to be. Once the bone heals around it, a crown that looks like a natural tooth is attached on top.</p>'
            f'<p>Because it is anchored in the bone, an implant doesn\'t move, doesn\'t rely on the teeth next to it, and lets you chew and smile with confidence.</p>'
            f'<p>Dr. Pedro plans and places your implant here at Fernwood, from the first scan to the final crown. If your case needs a specialist, we arrange it and stay with you the whole way.</p>'
            f'{note("Drafted from best-practice implant pages: free consult, placed here, payment plans. Clinic to confirm before launch.")}</div>'
            f'{vcard("v-implant", "Options, explained", "Your consultation with Dr. Pedro")}</section>'
            f'<section id="why" class="stack"><span class="eyebrow">Why replace a missing tooth?</span><h2>A gap is <em>more than a gap</em></h2>'
            f'<div class="grid">' + "".join(f'<div class="card pad"><span class="ic">{ic(i)}</span><h3>{t}</h3><p>{d}</p></div>' for i, t, d in [
                ("tooth", "Neighbours drift", "Teeth next to the gap slowly tilt and move, which can change your bite."),
                ("shield", "Bone shrinks", "Without a root, the jawbone in that spot slowly shrinks. Implants help keep it."),
                ("smile", "Chewing and confidence", "A full set of teeth makes eating, speaking and smiling easier.")]) + '</div></section>'
            f'<section id="compare" class="stack"><span class="eyebrow">Compare your options</span><h2>Implant, bridge <em>or denture?</em></h2>'
            f'<div class="table-wrap"><table class="cmp"><thead><tr><th scope="col"></th><th scope="col" class="hl">Implant</th><th scope="col">Bridge</th><th scope="col">Partial denture</th></tr></thead><tbody>'
            f'<tr><th scope="row">Feels like</th><td class="hl">Closest to a natural tooth</td><td>Fixed and natural</td><td>Removable, clips in</td></tr>'
            f'<tr><th scope="row">Teeth next to the gap</th><td class="hl">Left untouched</td><td>Shaped to hold crowns</td><td>Clasps rest on them</td></tr>'
            f'<tr><th scope="row">Jawbone</th><td class="hl">Helps keep the bone</td><td>Bone can shrink</td><td>Bone can shrink</td></tr>'
            f'<tr><th scope="row">Treatment time</th><td class="hl">A few months, including healing</td><td>About 2 to 3 weeks</td><td>A few weeks</td></tr>'
            f'<tr><th scope="row">Upfront cost</th><td class="hl">Highest</td><td>Middle</td><td>Lowest</td></tr>'
            f'<tr><th scope="row">How long it lasts</th><td class="hl">Many years, often decades</td><td>Often 10 to 15 years</td><td>Often 5 to 10 years</td></tr></tbody></table></div>'
            f'<p class="muted" style="font-size:15px">General guide. Your own options depend on your mouth, health and budget.</p></section>'
            f'<section id="steps" class="stack"><span class="eyebrow">The process</span><h2>Four steps, <em>at your pace</em></h2><ol class="timeline">'
            f'<li><span class="when">Day 1</span><b>Free consultation</b><p>Exam, 3D imaging and a written plan with costs. No cost, no obligation.</p></li>'
            f'<li><span class="when">Placement</span><b>Implant placed</b><p>Under local freezing. Most people are back to normal in a day or two.</p></li>'
            f'<li><span class="when">3 to 6 months</span><b>Healing</b><p>The bone bonds to the implant. A temporary tooth can fill the gap.</p></li>'
            f'<li><span class="when">Final visit</span><b>Your new tooth</b><p>A custom crown is matched to your teeth and fixed in place.</p></li></ol></section>'
            f'<section class="split top"><div class="card pad"><span class="eyebrow">What\'s included</span><ul class="checks one" style="font-weight:500"><li>Free consultation and 3D imaging</li><li>Written plan and cost estimate</li><li>Implant placement</li><li>Healing checks</li><li>Custom crown</li><li>Insurance pre-estimate</li></ul></div>'
            f'<div class="stack"><div class="callout">{ic("card")}<div><b>Insurance and payment</b>Some plans cover part of implant treatment. We send a pre-estimate so you know your share, and you can spread the rest over monthly payments with our financing partner, on approval.</div></div>'
            f'<div class="btns"><a class="btn go" href="book.html#implants" data-cta="book" data-loc="implant-mid">Book a consultation</a></div></div></section>'
            f'<section id="fit" class="stack"><span class="eyebrow">Quick self-check</span><h2>Is an implant <em>right for me?</em></h2>'
            f'<form id="quiz" class="card pad" style="gap:16px" onsubmit="return false">'
            + "".join(f'<fieldset style="border:0;padding:0;margin:0;display:grid;gap:8px"><legend style="font-weight:700;margin-bottom:6px">{q}</legend><div class="chips">' +
                      "".join(f'<label class="chip" style="cursor:pointer"><input type="radio" name="q{n}" value="{v}" style="margin-right:6px">{t}</label>' for t, v in opts) + '</div></fieldset>'
                      for n, (q, opts) in enumerate([("How many teeth are missing?", [("One", 2), ("A few", 2), ("Most or all", 1)]),
                                                     ("Are your gums healthy?", [("Yes", 2), ("Not sure", 1), ("I have gum problems", 0)]),
                                                     ("Do you smoke?", [("No", 2), ("I could stop around treatment", 1), ("Yes", 0)])]))
            + f'<div id="quiz-out" class="ok" hidden><b></b> This is a general guide, not a diagnosis.</div></form></section>'
            f'<section id="faq" class="stack"><span class="eyebrow">Questions</span><h2>Implant <em>FAQ</em></h2>{faq(IMPL_FAQ)}</section></div>')
    body += f'<section class="sec"><div class="w with-toc">{toc}{main}</div></section>'
    body += f'<section class="sec tight white"><div class="w stack"><span class="eyebrow">Related services</span>{related(["dental-bridges", "dentures", "dental-extractions"])}</div></section>'
    body += ask_block("dental implants", "implants")
    body += ready("Start with a <em>free consultation</em>", "See your options, the timeline and the cost in writing before you decide.", "implant-ready", "implants")
    return page("Dental Implants in Mississauga | Fernwood Family Dentistry", "Dental implants now at Fernwood Family Dentistry in Mississauga. Compare implants, bridges and dentures, see the process and book a consultation.",
                body, "services", "services", "services/dental-implants/", svc_schema(s, IMPL_FAQ))
IMPL_FAQ = [("Is the consultation really free?", "Yes. Your first implant consultation, with the exam and 3D imaging, is free. You leave with a written plan and cost estimate, with no obligation."),
            ("Do you offer payment plans?", "Yes. You can spread the cost over monthly payments through our financing partner, on approval. We go through the options at your consultation."),
            ("Does getting an implant hurt?", "It is done under local freezing. Most people say it was easier than they expected, with mild soreness for a few days."),
            ("How long does the whole process take?", "Usually a few months, because the bone needs time to heal around the implant. A temporary tooth can fill the gap meanwhile."),
            ("Does insurance cover implants?", "Some plans cover part of the cost. We send a pre-estimate so you know your share before you decide."),
            ("I've been missing a tooth for years. Can I still get one?", "Often yes. If the bone has shrunk, a bone graft may be needed first. Your consultation will tell you.")]

# ---------- flagship 3: whitening, offer-led and visual ----------
def whitening():
    s = SVC["teeth-whitening"]
    tooth = '<svg viewBox="0 0 90 110" aria-hidden="true"><path id="tooth-fill" fill="#D9C08A" stroke="#C9B48A" stroke-width="2" d="M45 12C33 2 12 2 8 20c-4 17 4 32 8 44 4 13 4 40 14 40 9 0 7-28 15-28s6 28 15 28c10 0 10-27 14-40 4-12 12-27 8-44C78 2 57 2 45 12z"/></svg>'
    shade_cols = ['#D9C08A', '#DEC796', '#E2CEA2', '#E6D4AE', '#EADBBA', '#EEE1C6', '#F1E7D1', '#F4ECDB', '#F7F1E6', '#FAF6EF']
    body = phero("Cosmetic · GLO whitening", "A brighter smile, <em>for half the price</em>", "Professional GLO whitening at Fernwood is 50% off until December 31. Safe, supervised and faster than store-bought kits.", crumbs(s), img="svc-teeth-whitening.jpg", pos="50% 40%")
    body += (f'<section class="sec tight white"><div class="w"><div class="offer"><div class="stack s12"><span class="eyebrow" style="color:#FFC94D">Holiday offer · ends Dec 31</span><h2>50% off GLO teeth whitening</h2>'
             f'<p>New and existing patients. One treatment per patient, booked by December 31. Not combined with other offers. {note("Drafted from best-practice whitening offers: in-chair GLO plus take-home kit, one per patient. Clinic to confirm before launch.")}</p><div class="count" data-until="2026-12-31T23:59:00-05:00" aria-label="Time left in the offer"><div><b>--</b><span>days</span></div><div><b>--</b><span>hours</span></div><div><b>--</b><span>min</span></div></div>'
             f'<div class="btns"><a class="btn go" href="book.html#whitening" data-cta="book" data-loc="whiten-offer">Claim 50% off</a></div></div><div class="big">50%</div></div></div></section>')
    body += (f'<section class="sec"><div class="w split"><div class="stack prose"><span class="eyebrow">Why teeth darken</span><h2>Coffee, tea, time. <em>It happens to everyone</em></h2>'
             f'<p>Coffee, tea, red wine, smoking and simply getting older all leave stains on and inside the enamel. Brushing removes surface stains, but deeper stains need a whitening gel.</p>'
             f'<p>GLO whitening uses a professional gel with gentle warmth and light to speed it up. It is designed to brighten teeth quickly while keeping sensitivity low.</p><p>Your treatment is one visit of about an hour in the chair, and you take home a GLO touch-up kit to keep your smile bright.</p></div>'
             f'<div class="shade"><div class="tooth">{tooth}<div class="stack s12"><b id="shade-label" aria-live="polite">Before: natural shade</b><p style="font-size:15px">Slide to see how shades step up. Illustration only, results vary.</p></div></div>'
             f'<div class="bar" aria-hidden="true">' + "".join(f'<span style="background:{c}"></span>' for c in shade_cols) + '</div>'
             f'<label for="shade-range" style="font-weight:600;font-size:15px">Shades lighter</label><input id="shade-range" type="range" min="0" max="9" value="0"></div></div></section>')
    rows = [("Strength", "Professional gel, applied safely", "Weaker gel"), ("Fit", "Your gums protected, even coverage", "One size fits all"),
            ("Check first", "We check for cavities and gum issues", "No check"), ("Sensitivity", "Planned for and managed", "Common, unmanaged"), ("Speed", "Faster, visible results", "Slow, uneven")]
    body += (f'<section class="sec white"><div class="w stack"><span class="eyebrow">Professional or store-bought?</span><h2>Why whiten <em>with a dentist</em></h2>'
             f'<div class="table-wrap"><table class="cmp"><thead><tr><th scope="col"></th><th scope="col" class="hl">GLO at Fernwood</th><th scope="col">Store strips</th></tr></thead><tbody>' +
             "".join(f'<tr><th scope="row">{a}</th><td class="hl">{b}</td><td>{c}</td></tr>' for a, b, c in rows) + '</tbody></table></div></div></section>')
    body += (f'<section class="sec"><div class="w split top"><div class="stack"><span class="eyebrow">How it works</span><h2>Brighter in <em>three steps</em></h2><ol class="nsteps">'
             f'<li><span><b>Quick check</b><p>We make sure teeth and gums are healthy and note your starting shade.</p></span></li>'
             f'<li><span><b>Whiten</b><p>We protect your gums and apply the GLO gel with gentle warmth and light.</p></span></li>'
             f'<li><span><b>Keep it bright</b><p>Tips to make it last, and touch-ups when you want them.</p></span></li></ol></div>'
             f'<div class="stack"><div class="card pad"><span class="eyebrow">What\'s included</span><ul class="checks one" style="font-weight:500"><li>Check of teeth and gums</li><li>Starting shade recorded</li><li>In-chair GLO treatment, about an hour</li><li>Take-home touch-up kit</li><li>Aftercare tips</li></ul></div>'
             f'<div class="callout">{ic("info")}<div><b>Good to know</b>Crowns, fillings and veneers don\'t change colour. Whitening isn\'t recommended during pregnancy. Results usually last months to a couple of years, depending on coffee, tea and smoking.</div></div></div></div></section>')
    faqs = [("Does whitening hurt?", "Some people feel mild, short-lived sensitivity. We plan for it and can adjust the treatment."),
            ("How long do results last?", "Usually months to a couple of years, depending on coffee, tea, wine and smoking. Touch-ups keep it bright."),
            ("Will my fillings or crowns whiten?", "No. Only natural enamel changes colour. We can plan around visible fillings or crowns."),
            ("How long does it take?", "About an hour in the chair. You see the difference the same day, and the take-home kit helps you keep it."),
            ("Who can get the 50% off?", "New and existing patients. Book your treatment by December 31, 2026. One treatment per patient, not combined with other offers.")]
    body += f'<section class="sec white"><div class="w split top"><div class="stack"><span class="eyebrow">Questions</span><h2>Whitening <em>FAQ</em></h2></div>{faq(faqs)}</div></section>'
    body += ask_block("teeth whitening", "whitening")
    body += f'<section class="sec tight white"><div class="w stack"><span class="eyebrow">Related services</span>{related(["veneers", "invisalign", "checkups-and-cleanings"])}</div></section>'
    body += ready("Claim your <em>50% off</em>", "Book your GLO whitening before December 31.", "whiten-ready", "whitening")
    return page("GLO Teeth Whitening in Mississauga | 50% Off | Fernwood Family Dentistry", "Professional GLO teeth whitening at Fernwood Family Dentistry, Mississauga. 50% off until December 31.", body, "services", "services", "services/teeth-whitening/", svc_schema(s, faqs))

# ---------- flagship 4: checkups, a minute-by-minute visit ----------
def checkups():
    s = SVC["checkups-and-cleanings"]
    body = phero("Preventive & family", "Checkups and cleanings, <em>minute by minute</em>", "Know exactly what happens at your visit, from hello to your next booking. About an hour, billed straight to your insurance.", crumbs(s), img="svc-checkups.jpg", pos="50% 30%")
    tl = [("0:00", "Welcome", "Quick health update and any concerns you want us to look at."), ("0:05", "X-rays, if needed", "Usually once a year or when something needs a closer look."),
          ("0:15", "Cleaning", "Your hygienist removes plaque and tartar, polishes and flosses."), ("0:45", "Dentist exam", "Teeth, gums, bite and an oral cancer screening."),
          ("0:55", "Your plan", "What we saw, in plain words, and when to come back.")]
    body += (f'<section class="sec"><div class="w split"><div class="stack"><span class="eyebrow">Your visit</span><h2>What happens, <em>step by step</em></h2><ul class="vtl">' +
             "".join(f'<li><span class="t">{t}</span><b>{a}</b><p>{b}</p></li>' for t, a, b in tl) + f'</ul></div>{vcard("v-checkup", "Thorough, gentle care", "Filmed at Fernwood")}</div></section>')
    body += (f'<section class="sec white"><div class="w stack"><span class="eyebrow">Why it matters</span><h2>Small checks, <em>big savings</em></h2><div class="grid">' +
             "".join(f'<div class="card pad"><span class="ic">{ic(i)}</span><h3>{t}</h3><p>{d}</p></div>' for i, t, d in [
                 ("shield", "Catch problems early", "A small cavity is a quick filling. Left alone it can become a root canal."),
                 ("heart", "Healthy gums", "Cleanings remove tartar that brushing can't, the main cause of gum disease."),
                 ("spark", "A fresher smile", "Polishing lifts surface stains from coffee and tea.")]) + '</div></div></section>')
    body += (f'<section class="sec"><div class="w split top"><div class="card pad"><span class="eyebrow">What\'s included</span><ul class="checks one" style="font-weight:500"><li>Health review</li><li>X-rays when needed</li><li>Scaling and polishing</li><li>Flossing and home-care tips</li><li>Dentist exam</li><li>Oral cancer screening</li></ul></div>'
             f'<div class="stack"><div class="callout">{ic("clock")}<div><b>How often?</b>Most people come every six months. If you have gum disease, every three or four months may be better.</div></div>'
             f'<div class="callout">{ic("card")}<div><b>Insurance</b>Checkups and cleanings are covered by most plans and by CDCP. We bill directly.</div></div></div></div></section>')
    faqs = [("How long does a checkup take?", "About an hour, including the cleaning."), ("Do I need X-rays every time?", "No. Usually once a year, or when something needs a closer look."),
            ("Can I book my kids at the same time?", "Yes. We can book back-to-back visits for the family."), ("I haven't been in years. Is that OK?", "Absolutely. No judgement. We start where you are.")]
    body += f'<section class="sec white"><div class="w split top"><div class="stack"><span class="eyebrow">Questions</span><h2>Checkup <em>FAQ</em></h2></div>{faq(faqs)}</div></section>'
    body += ask_block("checkups and cleanings", "checkups")
    body += f'<section class="sec tight white"><div class="w stack"><span class="eyebrow">Related services</span>{related(["childrens-dentistry", "oral-cancer-screening", "dental-fillings"])}</div></section>' + ready(loc="checkup-ready", service="checkup")
    return page("Dental Checkups & Cleanings in Mississauga | Fernwood Family Dentistry", "What happens at a dental checkup and cleaning at Fernwood Family Dentistry, Mississauga. About an hour, billed directly to insurance and CDCP.",
                body, "services", "services", "services/checkups-and-cleanings/", svc_schema(s, faqs))

# ---------- flagship 5: children, an age-by-age guide ----------
def children():
    s = SVC["childrens-dentistry"]
    body = phero("Preventive & family", "Happy visits, <em>from the first tooth</em>", "Gentle, fun dental care for babies, kids and teens, and simple tips for parents at every age.", crumbs(s),
                 extra=note("Stock photo and video. Film a child's visit at Fernwood, with consent."), img="kids.jpg", pos="50% 40%")
    ages = [("0–2", "Baby & toddler", ["First visit by age one", "Lift-the-lip checks at home", "Wipe gums, then brush first teeth"]),
            ("3–5", "Preschool", ["Fun first cleanings", "Fluoride to strengthen teeth", "Help with thumb-sucking and soothers"]),
            ("6–12", "School age", ["Sealants on new back teeth", "Sports mouthguards", "Orthodontic check around age 7"]),
            ("13+", "Teens", ["Wisdom teeth watch", "Braces or Invisalign", "Healthy habits that last"])]
    body += (f'<section class="sec"><div class="w stack center"><span class="eyebrow">Age by age</span><h2>What your child needs, <em>and when</em></h2>'
             f'<div class="age" style="width:100%;text-align:left">' + "".join(f'<div><span class="yr">{a}</span><b>{t}</b><ul>' + "".join(f'<li>{x}</li>' for x in l) + '</ul></div>' for a, t, l in ages) +
             f'</div><p class="muted" style="font-size:15px">The Canadian Dental Association recommends a first visit within six months of the first tooth, or by age one.</p></div></section>')
    body += (f'<section class="sec white"><div class="w split"><div class="vcard" style="justify-self:center;aspect-ratio:4/5"><video muted loop playsinline preload="none" poster="media/kids.jpg"><source src="media/kids.mp4" type="video/mp4"></video><button class="vplay" aria-label="Play video"></button><div class="cap"><b>Fun, not scary</b>Stock footage for now</div></div>'
             f'<div class="stack"><span class="eyebrow">For parents</span><h2>Tips for a <em>great first visit</em></h2><ul class="checks one"><li>Book a morning visit, when kids are fresh</li><li>Use happy words. Skip "hurt" and "needle"</li><li>Bring a favourite toy or blanket</li><li>Sit with them in the chair if they like</li><li>Come together. Book back-to-back family visits</li></ul>'
             f'<div class="btns"><a class="btn go" href="book.html#kids" data-cta="book" data-loc="kids-tips">{CTA}</a></div></div></div></section>')
    body += (f'<section class="sec"><div class="w split top"><div class="card pad"><span class="eyebrow">What\'s included</span><ul class="checks one" style="font-weight:500"><li>Gentle exam and count of teeth</li><li>Cleaning and fluoride</li><li>Sealants when molars come in</li><li>Growth and bite check</li><li>Brushing tips for parents</li></ul></div>'
             f'<div class="callout">{ic("shield")}<div><b>CDCP covers kids</b>Eligible children under 18 can be covered by the Canadian Dental Care Plan. We bill it directly. <a class="link" href="cdcp.html">About CDCP →</a></div></div></div></section>')
    faqs = [("When should my child first see a dentist?", "Within six months of the first tooth, or by their first birthday."), ("What happens at the first visit?", "A short, friendly look at their teeth, a ride in the chair, and tips for you. No pressure."),
            ("Do you see teenagers?", "Yes, all ages, including teens and the whole family."), ("Is CDCP accepted for children?", "Yes. Eligible children under 18 can be covered.")]
    body += f'<section class="sec white"><div class="w split top"><div class="stack"><span class="eyebrow">Questions</span><h2>Parents\' <em>FAQ</em></h2></div>{faq(faqs)}</div></section>'
    body += ask_block("children's dentistry", "children")
    body += f'<section class="sec tight white"><div class="w stack"><span class="eyebrow">Related services</span>{related(["dental-sealants", "checkups-and-cleanings", "invisalign"])}</div></section>' + ready(loc="kids-ready", service="kids")
    return page("Children's Dentist in Mississauga | Fernwood Family Dentistry", "Gentle children's dentistry in Mississauga. First visit by age one, sealants, fluoride and tips for parents. CDCP accepted.", body, "services", "services", "services/childrens-dentistry/", svc_schema(s, faqs))

# ---------- flagship 6: Invisalign, a journey by weeks ----------
def invisalign():
    s = SVC["invisalign"]
    body = phero("Cosmetic & straightening", "Straighter teeth, <em>no brackets or wires</em>", "Invisalign clear aligners for teens and adults. See your new smile before you start.", crumbs(s), img="svc-invisalign.jpg", pos="50% 40%")
    body += (f'<section class="sec"><div class="w split"><div class="stack prose"><span class="eyebrow">How Invisalign works</span><h2>Clear, removable, <em>made for you</em></h2>'
             f'<p>Invisalign uses a series of clear, custom aligners that gently move your teeth a little at a time. You switch to a new set every one to two weeks.</p>'
             f'<p>They are nearly invisible, you take them out to eat and brush, and there are no brackets to break. It works well for crowding, gaps and many bite problems.</p></div>'
             f'{vcard("v-consult", "Your plan, explained", "Consultation at Fernwood")}</div></section>')
    j = [("Week 0", "Consult and scan", "A 3D scan of your teeth, no messy moulds."), ("Week 2", "See your plan", "Preview how your teeth will move, step by step."),
         ("Every 1–2 weeks", "New aligners", "Wear them 20 to 22 hours a day. Check-ins every 6 to 10 weeks."), ("Finish", "Keep it", "A retainer keeps your new smile in place.")]
    body += (f'<section class="sec white"><div class="w stack"><span class="eyebrow">Your journey</span><h2>From scan <em>to smile</em></h2><div class="journey">' +
             "".join(f'<div><span class="wk">{w}</span><b>{t}</b><p style="font-size:16px">{d}</p></div>' for w, t, d in j) +
             f'</div><p class="muted" style="font-size:15px">Many cases take about 12 to 18 months. Minor cases can be shorter.</p></div></section>')
    rows = [("Look", "Nearly invisible", "Visible brackets and wires"), ("Eating", "Take them out, eat anything", "Avoid hard and sticky foods"),
            ("Cleaning", "Brush and floss as normal", "Harder to clean around"), ("Check-ins", "Every 6 to 10 weeks", "Every 4 to 6 weeks")]
    body += (f'<section class="sec"><div class="w split top"><div class="stack"><span class="eyebrow">Compare</span><h2>Invisalign <em>or braces?</em></h2><div class="table-wrap"><table class="cmp" style="min-width:480px"><thead><tr><th scope="col"></th><th scope="col" class="hl">Invisalign</th><th scope="col">Braces</th></tr></thead><tbody>' +
             "".join(f'<tr><th scope="row">{a}</th><td class="hl">{b}</td><td>{c}</td></tr>' for a, b, c in rows) + '</tbody></table></div></div>'
             f'<div class="stack"><div class="card pad"><span class="eyebrow">What\'s included</span><ul class="checks one" style="font-weight:500"><li>Consultation and 3D scan</li><li>Treatment preview</li><li>All your aligners</li><li>Regular check-ins</li><li>Retainer plan</li></ul></div>'
             f'<div class="callout">{ic("card")}<div><b>Insurance</b>Some plans include orthodontic coverage. We check yours and send a pre-estimate.</div></div></div></div></section>')
    faqs = [("Does Invisalign hurt?", "You may feel pressure for a day or two with each new set. That means it's working."), ("How long will it take?", "Many cases take about 12 to 18 months. Minor cases can be shorter."),
            ("Can teens use Invisalign?", "Yes. Teens and adults both do well with it."), ("Can I eat with aligners in?", "Take them out to eat and drink anything but water, then brush and put them back.")]
    body += f'<section class="sec white"><div class="w split top"><div class="stack"><span class="eyebrow">Questions</span><h2>Invisalign <em>FAQ</em></h2></div>{faq(faqs)}</div></section>'
    body += ask_block("Invisalign", "invisalign")
    body += f'<section class="sec tight white"><div class="w stack"><span class="eyebrow">Related services</span>{related(["teeth-whitening", "veneers", "checkups-and-cleanings"])}</div></section>' + ready("See your new smile <em>first</em>", "Book an Invisalign consultation and 3D scan.", "inv-ready", "invisalign")
    return page("Invisalign in Mississauga | Fernwood Family Dentistry", "Invisalign clear aligners for teens and adults at Fernwood Family Dentistry, Mississauga. Consultation, 3D scan and treatment preview.", body, "services", "services", "services/invisalign/", svc_schema(s, faqs))

FLAG = {"emergency": emergency, "dental-implants": implants, "teeth-whitening": whitening, "checkups-and-cleanings": checkups, "childrens-dentistry": children, "invisalign": invisalign}
def all_services():
    out = {}
    for s in SERVICES:
        out[href(s["slug"])] = FLAG[s["slug"]]() if s["kind"] == "flag" else standard(s)
    return out
