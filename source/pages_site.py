import re
from common import *

MAP_SVG = ('<svg viewBox="0 0 400 300" role="img" aria-label="Map: Glen Erin Drive at Dundas Street West, Mississauga">'
           '<rect width="400" height="300" fill="#E8EEE4"/><rect x="0" y="0" width="160" height="120" fill="#DDE7D6"/><rect x="250" y="190" width="150" height="110" fill="#DDE7D6"/>'
           '<path d="M0 168 L400 150" stroke="#fff" stroke-width="22"/><path d="M196 0 L214 300" stroke="#fff" stroke-width="18"/>'
           '<path d="M0 168 L400 150" stroke="#F2C66D" stroke-width="4" stroke-dasharray="14 10"/>'
           '<text x="20" y="150" font-family="Inter,Arial" font-size="13" font-weight="700" fill="#5A6577">Dundas St W</text>'
           '<text x="222" y="238" font-family="Inter,Arial" font-size="13" font-weight="700" fill="#5A6577">Glen Erin Dr</text>'
           '<rect x="226" y="104" width="70" height="40" rx="6" fill="#C9D6C2"/><text x="266" y="96" font-family="Inter,Arial" font-size="12" font-weight="700" fill="#0B2450">Fernwood</text>'
           '<g transform="translate(242 62)"><path d="M0 0c-14 0-24 10-24 23 0 17 24 37 24 37s24-20 24-37C24 10 14 0 0 0z" fill="#E8621A"/><circle cy="22" r="8" fill="#fff"/></g></svg>')

def service_card(slug, pic_alt=""):
    s = SVC[slug]
    tag = f'<span class="tagpill{" hot" if s.get("tag") else ""}">{e(s["tag"])}</span>' if s.get("tag") else ""
    if slug == "emergency": tag = '<span class="tagpill">Same day</span>'
    return (f'<a class="card{" alert" if s.get("alert") else ""}" href="{href(slug)}" data-cta="service" data-loc="{slug}"><span class="pic">{tag}'
            f'<img class="ph" src="media/{s["img"]}" alt="{e(pic_alt or s["name"])}" loading="lazy"></span>'
            f'<span class="txt"><h3>{e(s["name"])}</h3><p>{e(s["short"])}</p><span class="more">{"Get help now" if slug == "emergency" else "Learn more"} →</span>'
            f'{note("Stock photo") if s.get("stock") else ""}</span></a>')

def reviews_block(white=False):
    cards = "".join(f'<figure class="review" style="margin:0"><span class="stars" aria-label="5 out of 5">★★★★★</span><blockquote class="quote">{e(q)}</blockquote>'
                    f'<figcaption class="who"><span>{w}</span><a href="{C["reviews"]}" target="_blank" rel="noopener">Google review ↗</a></figcaption></figure>' for q, w in REVIEWS)
    return (f'<section class="sec{" white" if white else ""}" id="reviews"><div class="w stack center"><span class="eyebrow">Reviews</span><h2>What our <em>patients say</em></h2>'
            f'<a class="gbadge" href="{C["reviews"]}" target="_blank" rel="noopener"><span class="stars">★★★★★</span><b>{C["rating"]}</b> from {C["nreviews"]} Google reviews</a>'
            f'{note(SAMPLE_NOTE)}'
            f'<div class="grid slider" style="width:100%;text-align:left">{cards}</div><p class="swipe">Swipe for more →</p>'
            f'<div class="btns"><a class="btn go" href="book.html" data-cta="book" data-loc="reviews">{CTA}</a></div></div></section>')

def steps_block(white=False):
    items = [("fw-phone.jpg", "Request a time or call", "Send a request online, or call or text us. We confirm by text.", "book.html", "Request a time"),
             ("fw-waiting.jpg", "Bring your details", "Your insurance card or CDCP details, and a list of medications.", "insurance.html", "Insurance and CDCP"),
             ("fw-talk.jpg", "Exam and a clear plan", "We examine, explain what we see, and give you the options and costs before anything starts.", "new-patients.html", "New patient guide")]
    lis = "".join(f'<li><a href="{h}" data-cta="step" data-loc="steps"><span class="pic"><img class="ph" src="media/{img}" alt="" loading="lazy"></span><span class="txt"><b>{t}</b><p>{d}</p><span class="go2">{g} →</span></span></a></li>' for img, t, d, h, g in items)
    return (f'<section class="sec{" white" if white else ""}" id="first-visit"><div class="w stack center"><span class="eyebrow">New patients</span><h2>Your first visit, <em>in three steps</em></h2>'
            f'<ol class="steps slider" style="width:100%;text-align:left">{lis}</ol><p class="swipe">Swipe for more →</p>'
            f'<div class="btns"><a class="btn go" href="book.html" data-cta="book" data-loc="steps">{CTA}</a><a class="btn line" href="new-patients.html">New patient guide</a></div></div></section>')

def visit_block():
    return (f'<section class="sec white" id="visit"><div class="w split">'
            f'<div class="stack"><span class="eyebrow">Visit us</span><h2>Glen Erin <em>&amp; Dundas</em></h2>'
            f'<p><a class="link" href="{C["maps"]}" target="_blank" rel="noopener">{e(C["street"])}, {C["city"]}, {C["prov"]} {C["postal"]} ↗</a></p>'
            f'<p class="status" data-status>Open hours</p>{hours_table()}'
            f'<div class="btns"><a class="btn go" href="book.html" data-cta="book" data-loc="visit">{CTA}</a><a class="btn line" href="{C["maps"]}" target="_blank" rel="noopener" data-cta="directions" data-loc="visit">{ic("pin")}Get directions</a></div></div>'
            f'<a class="map" href="{C["maps"]}" target="_blank" rel="noopener" aria-label="Open Fernwood in Google Maps">{MAP_SVG}<span class="cap">Open in Google Maps ↗</span></a></div></section>')

def home():
    hero = (f'<section class="hero"><img class="bg" src="media/hero-photo.jpg" alt="" fetchpriority="high"><div class="w"><div class="stack">'
            f'<span class="eyebrow">New patients welcome · All ages</span>'
            f'<h1>Mississauga\'s family dentist <em>for 40 years</em></h1>'
            f'<p class="lead">Checkups, kids\' care, emergencies and new smiles in Erin Mills. Explained in plain language and billed straight to your insurance.</p>'
            f'<div class="btns"><a class="btn go" href="book.html" data-cta="book" data-loc="hero">{CTA}</a><a class="btn glass" href="tel:{C["telh"]}" data-cta="call" data-loc="hero">{ic("phone")}Call {C["tel"]}</a></div>'
            f'<div class="rating"><a href="{C["reviews"]}" target="_blank" rel="noopener"><span class="stars">★★★★★</span> {C["rating"]} on Google</a><a href="insurance.html">Direct billing</a><a href="cdcp.html">CDCP accepted</a></div>'
            f'{note("Video moved out of the hero so the page loads fast (Israa). The hero is one compressed photo.")}</div></div></section>')
    info = (f'<div class="info"><div class="w"><div>'
            f'<a class="cell late" href="#visit" data-cta="hours" data-loc="info"><small>Open late {LATE_DAY}s</small><b>Until {LATE_CLOSE}</b><span>{HOURS_SHORT} · All hours ↓</span></a>'
            f'<div class="cell"><small>Same-day emergencies</small><b><a href="tel:{C["telh"]}" data-cta="call" data-loc="info">Call {C["tel"]}</a></b><span><a href="#contact-sheet" data-contact="text" data-loc="info">or text us</a></span><a class="status" href="#visit" data-status>Open hours</a></div>'
            f'<div class="cell"><small>Insurance</small><b><a href="insurance.html">Direct billing</a> &amp; <a href="cdcp.html">CDCP</a></b><span>We send the claim for you</span></div>'
            f'<div class="cell"><a class="btn go" href="book.html" data-cta="book" data-loc="info">{CTA}</a></div></div></div></div>')
    same = (f'<section class="sec" id="about"><div class="w split"><div class="collage">'
            f'<div class="a"><video data-auto muted loop playsinline preload="none" poster="media/fw-hero.jpg" class="ph" aria-label="The Fernwood dentist with a patient and the treatment rooms"><source src="media/fw-hero.mp4" type="video/mp4"></video><button class="vplay" aria-label="Play video"></button></div>'
            f'<div class="badge r"><b><span data-count="40">40</span> years</b><span>serving our community</span></div></div>'
            f'<div class="stack"><span class="eyebrow">Formerly Dr. Shier Dentistry</span><h2>Same address, same care, <em>a new name</em></h2>'
            f'<p class="lead">Fernwood Family Dentistry has looked after Mississauga families at Glen Erin and Dundas for four decades. Your records stay with us, and so does the friendly welcome.</p>'
            f'<ul class="checks"><li>New patients of all ages</li><li>Direct insurance billing</li><li>CDCP accepted</li><li>Open late {LATE_DAY}s</li></ul>'
            f'<div class="btns"><a class="btn go" href="book.html" data-cta="book" data-loc="about">{CTA}</a><a class="btn line" href="about.html">About us</a></div>'
            f'{note("The video now lives here, and only loads when it scrolls into view.")}</div></div></section>')
    chips = "".join(f'<a class="chip" href="services.html#{k}">{e(t)}</a>' for k, t, _ in CATS)
    cards = "".join(service_card(s) for s in ["checkups-and-cleanings", "emergency", "dental-implants", "teeth-whitening", "childrens-dentistry", "invisalign"])
    services = (f'<section class="sec white" id="services"><div class="w stack center"><span class="eyebrow">Our services</span><h2>Care for <em>every smile</em> in the family</h2>'
                f'<p>From a child\'s first visit to replacing a missing tooth. Fifteen services under one roof.</p><div class="chips" style="justify-content:center">{chips}</div>'
                f'<div class="grid slider" style="width:100%;text-align:left">{cards}</div><p class="swipe">Swipe for more →</p>'
                f'<div class="btns"><a class="btn go" href="book.html" data-cta="book" data-loc="services">{CTA}</a><a class="btn line" href="services.html">See all 15 services</a></div></div></section>')
    team = (f'<section class="sec" id="team"><div class="w stack center"><span class="eyebrow">Meet the team</span><h2>Dr. Pedro <em>starts by listening</em></h2>'
            f'<p>More than 20 years of experience, and options explained in plain language so you decide with no surprises.</p>'
            f'<div class="people slider" style="width:100%;text-align:left">'
            f'<div class="person big"><video class="ph" id="team-video" muted loop playsinline preload="none" poster="media/fw-dentist.jpg" style="position:absolute;inset:0"><source src="media/fw-meet.mp4" type="video/mp4"></video>'
            f'<button class="playbtn" data-play="team-video">Play</button><div class="name"><b>Dr. Pedro</b><span>Dentist · 20+ years {note("Proper intro video still to film")}</span></div></div>'
            f'<div class="person"><img class="ph" src="media/fw-team-frontdesk.jpg" alt="Nancy, Patient Care Coordinator at Fernwood" loading="lazy" style="position:absolute;inset:0"><div class="name"><b>Nancy</b><span>Patient Care Coordinator</span></div></div>'
            f'<div class="person"><img class="ph" src="media/fw-team-clinical.jpg" alt="Emily, Registered Dental Hygienist at Fernwood" loading="lazy" style="position:absolute;inset:0"><div class="name"><b>Emily</b><span>Registered Dental Hygienist</span></div></div>'
            f'</div><p class="swipe">Swipe for more →</p><div class="btns"><a class="btn go" href="book.html" data-cta="book" data-loc="team">{CTA}</a><a class="btn line" href="team.html">Meet the whole team</a></div></div></section>')
    band = (f'<section class="band"><img src="media/waiting-wide.jpg" alt="" loading="lazy"><div class="w stack"><span class="eyebrow">Why families stay</span>'
            f'<h2 style="max-width:16em">Three generations of Mississauga families trust us with their smiles</h2>'
            f'<div class="stats"><div><b><span data-count="40">40</span></b><span>years at Glen Erin &amp; Dundas</span></div><div><b><span data-count="20" data-suffix="+">20+</span></b><span>years of experience: Dr. Pedro</span></div>'
            f'<div><b><span data-count="4.6">4.6</span>★</b><span>Google rating</span></div><div><b><span data-count="15">15</span></b><span>services under one roof</span></div></div>'
            f'<div class="btns"><a class="btn go" href="book.html" data-cta="book" data-loc="band">{CTA}</a></div>{note("Numbers count up as they scroll into view (Israa)")}</div></section>')
    cover = (f'<section class="sec white" id="insurance"><div class="w stack center"><span class="eyebrow">Insurance &amp; CDCP</span><h2>Clear costs, <em>no surprises</em></h2>'
             f'<div class="grid" style="width:100%;text-align:left">'
             f'<a class="card pad" href="insurance.html"><span class="ic">{ic("card")}</span><h3>Direct billing</h3><p>We send the claim to your insurer, so you pay only your share on the day.</p><span class="more">Insurance →</span></a>'
             f'<a class="card pad" href="cdcp.html"><span class="ic">{ic("shield")}</span><h3>CDCP welcome</h3><p>We accept the Canadian Dental Care Plan and help you understand what it covers.</p><span class="more">CDCP →</span></a>'
             f'<a class="card pad alert" href="emergency.html"><span class="ic">{ic("alert")}</span><h3>In pain today?</h3><p>Call or text us. We fit emergencies in the same day whenever we can.</p><span class="more">Emergency care →</span></a>'
             f'</div><div class="btns"><a class="btn go" href="book.html" data-cta="book" data-loc="insurance">{CTA}</a></div></div></section>')
    faqs = [("I was a patient of Dr. Shier. Do I need to do anything?", "No. Fernwood Family Dentistry is the same clinic at the same address, with the same records. Just request an appointment as an existing patient."),
            ("Are you accepting new patients?", "Yes. We welcome new patients of all ages, including children."),
            ("Can I see a dentist today for an emergency?", f"Often, yes. We keep time free for emergencies every day we're open and see you the same day whenever we can. Call {C['tel']}."),
            ("Do you bill insurance directly?", "Yes. We bill most insurance plans directly, so you only pay your share on the day."),
            ("Do you accept CDCP?", "Yes. We accept the Canadian Dental Care Plan and can help you check what is covered."),
            ("Do you see children?", "Yes, from their first tooth. We recommend a first visit by age one and keep visits short, calm and fun."),
            ("What should I bring to my first visit?", "Your insurance card or CDCP details, a list of any medications, and recent X-rays if you have them."),
            ("Where are you located?", f"{C['street']}, {C['city']}, at Glen Erin Drive and Dundas Street West in Erin Mills."),
            ("Do you offer dental implants?", "Yes. Implants are now placed and restored here at Fernwood. Start with a consultation to see your options and the cost."),
            ("What are your hours?", HOURS_SENTENCE)]
    faqsec = f'<section class="sec"><div class="w split top"><div class="stack"><span class="eyebrow">Questions</span><h2>Good to <em>know</em></h2><p>Can\'t find your answer? Text us and we reply in minutes.</p><div class="btns"><button class="btn line" data-contact="text" data-loc="faq">{ic("msg")}Text a question</button></div></div>{faq(faqs)}</div></section>'
    body = hero + info + same + services + team + band + reviews_block() + steps_block(white=True) + cover + visit_block() + faqsec + ready(loc="home")
    sc = [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}]
    return page("Dentist in Mississauga & Erin Mills | Fernwood Family Dentistry", "Family dentist at Glen Erin & Dundas in Mississauga for 40 years. New patients welcome, direct billing, CDCP accepted and late hours on " + LATE_DAY + "s.", body, "site", "home", "", sc)

def phero(eyebrow, h1, lead, crumbs, img="waiting-wide.jpg", plain=False, btns=True, extra="", pos=""):
    cr = '<a href="home.html">Home</a> / ' + " / ".join(f'<a href="{h}">{t}</a>' if h else t for t, h in crumbs)
    b = (f'<div class="btns"><a class="btn go" href="book.html" data-cta="book" data-loc="page-hero">{CTA}</a><a class="btn {"line" if plain else "glass"}" href="tel:{C["telh"]}" data-cta="call" data-loc="page-hero">{ic("phone")}Call {C["tel"]}</a></div>') if btns else ""
    st = f' style="object-position:{pos}"' if pos else ""
    bg = "" if plain else f'<img class="bg" src="media/{img}" alt="" fetchpriority="high"{st}>'
    return f'<section class="phero{" plain" if plain else ""}">{bg}<div class="w"><div class="stack"><nav class="crumbs" aria-label="Breadcrumb">{cr}</nav><span class="eyebrow">{eyebrow}</span><h1>{h1}</h1><p class="lead">{lead}</p>{b}{extra}</div></div></section>'

def about():
    body = phero("About us", "Same address, same care, <em>a new name</em>", "For 40 years this office at Glen Erin and Dundas has cared for Mississauga families. Today it is Fernwood Family Dentistry.", [("About us", None)], img="fw-phone.jpg", pos="50% 35%")
    body += (f'<section class="sec"><div class="w split"><div class="stack"><span class="eyebrow">Our story</span><h2>Four decades <em>in Erin Mills</em></h2>'
             f'<div class="prose"><p>Many of our patients first came here as children, and now bring their own kids. When Dr. Shier\'s practice became Fernwood Family Dentistry, we kept what people loved: the same address, the same records and the same unhurried care.</p>'
             f'<p>What changed is the name, a refreshed office and a few modern touches, like online appointment requests, text reminders and direct billing to most insurance plans.</p></div>'
             f'<div class="btns"><a class="btn go" href="book.html" data-cta="book" data-loc="about-story">{CTA}</a><a class="btn line" href="team.html">Meet the team</a></div></div>'
             f'<div class="collage"><div class="a"><span class="vidtag">Our treatment rooms</span><video data-auto muted loop playsinline preload="none" poster="media/v-rooms.jpg" class="ph" aria-label="A walk through a Fernwood treatment room"><source src="media/v-rooms.mp4" type="video/mp4"></video><button class="vplay" aria-label="Play video"></button></div>'
             f'<div class="badge r"><b>40 years</b><span>serving our community</span></div></div></div></section>')
    vals = [("heart", "We listen", "Your first visit starts with a conversation about what you want and what worries you."),
            ("smile", "We care", "Gentle hands, comfortable rooms, and time set aside for emergencies and nervous patients."),
            ("info", "We explain", "You see what we see, hear your options in plain language, and know the cost before we start.")]
    body += (f'<section class="sec white"><div class="w stack center"><span class="eyebrow">Our promise</span><h2>We listen. We care. <em>We explain.</em></h2>'
             f'<div class="grid" style="width:100%;text-align:left">' + "".join(f'<div class="card pad"><span class="ic">{ic(i)}</span><h3>{t}</h3><p>{d}</p></div>' for i, t, d in vals) +
             f'</div>{note("The promise is the tagline on the new logo Christine sent")}</div></section>')
    gal = [("waiting-wide.jpg", "Waiting room"), ("fw-room.jpg", "Treatment room"), ("fw-reception.jpg", "Reception"), ("room2.jpg", "Second treatment room")]
    body += (f'<section class="sec"><div class="w stack center"><span class="eyebrow">Our office</span><h2>Bright, calm <em>and easy to find</em></h2>'
             f'<div class="grid four slider" style="width:100%">' + "".join(f'<figure class="card" style="margin:0"><span class="pic"><img class="ph" src="media/{i}" alt="{a}" loading="lazy"></span><figcaption class="txt"><b>{a}</b></figcaption></figure>' for i, a in gal) +
             f'</div><p class="swipe">Swipe for more →</p><div class="btns"><a class="btn go" href="book.html" data-cta="book" data-loc="about-office">{CTA}</a></div></div></section>')
    body += visit_block() + ready(loc="about")
    return page("About Fernwood Family Dentistry | Mississauga Dentist", "Fernwood Family Dentistry, formerly Dr. Shier Dentistry, has cared for Mississauga families at Glen Erin and Dundas for 40 years.", body, "site", "about", "about/")

def team():
    body = phero("Our team", "The people who <em>look after you</em>", "A small, friendly team that knows your name, your family and your history.", [("About", "about.html"), ("Our team", None)], img="duo.jpg", pos="50% 22%")
    body += (f'<section class="sec"><div class="w split"><div class="vcard" style="justify-self:center"><video data-auto muted loop playsinline preload="none" poster="media/fw-dentist.jpg"><source src="media/fw-meet.mp4" type="video/mp4"></video><button class="vplay" aria-label="Play video"></button>'
             f'<div class="cap"><b>Dr. Pedro</b>Dentist</div></div>'
             f'<div class="stack"><span class="eyebrow">Your dentist</span><h2>Dr. Pedro</h2><p class="lead">More than 20 years of experience caring for families, from a child\'s first visit to replacing missing teeth.</p>'
             f'<p>Patients say he takes the time to explain. You see your X-rays, hear every option and decide together. {note("Bio to confirm with Dr. Pedro: training, languages, interests")}</p>'
             f'<ul class="checks"><li>Family and children\'s dentistry</li><li>Emergency care</li><li>Crowns, bridges and implants</li><li>Invisalign</li></ul>'
             f'<div class="btns"><a class="btn go" href="book.html" data-cta="book" data-loc="team-pedro">Book with Dr. Pedro</a></div></div></div></section>')
    ppl = [("fw-team-dentist.jpg", "Dr. Pedro", "Dentist"), ("fw-team-frontdesk.jpg", "Nancy", "Patient Care Coordinator"), ("fw-team-clinical.jpg", "Emily", "Registered Dental Hygienist")]   # a group photo of all three is still to film (Kamil)
    body += (f'<section class="sec white"><div class="w stack center"><span class="eyebrow">The team</span><h2>Friendly faces <em>at every visit</em></h2>'
             f'<div class="people slider" style="width:100%;text-align:left;grid-template-columns:repeat(3,1fr)">' +
             "".join(f'<div class="person"><img class="ph" src="media/{i}" alt="{a}, {r}" loading="lazy" style="position:absolute;inset:0"><div class="name"><b>{a}</b><span>{r}</span></div></div>' for i, a, r in ppl) +
             f'</div><p class="swipe">Swipe for more →</p><div class="btns"><a class="btn go" href="book.html" data-cta="book" data-loc="team">{CTA}</a><a class="btn line" href="careers.html">Join our team</a></div></div></section>')
    body += ready(loc="team")
    return page("Our Team | Fernwood Family Dentistry, Mississauga", "Meet Dr. Pedro and the Fernwood Family Dentistry team at Glen Erin and Dundas in Mississauga.", body, "site", "team", "our-team/")

def services():
    body = phero("Services", "Everything your family needs, <em>under one roof</em>", "Fifteen services grouped by what you need. Tap any service to learn how it works.", [("Services", None)], img="fw-dentist.jpg", pos="50% 16%")
    body += f'<section class="sec"><div class="w">'
    for key, title, sub in CATS:
        items = ""
        for s in [x for x in SERVICES if x["cat"] == key]:
            items += (f'<a class="svc" href="{href(s["slug"])}"><img src="media/{s["img"]}" alt="" loading="lazy"><span><b>{e(s["name"])}'
                      f'{" <span class=tagpill style=position:static;display:inline-block;margin-left:6px>" + e(s["tag"]) + "</span>" if s.get("tag") else ""}</b><small>{e(s["short"])}</small></span></a>')
        body += f'<div class="cat" id="{key}"><div class="stack s12"><span class="eyebrow">{e(title)}</span><h2 style="font-size:34px">{e(title)}</h2><p>{e(sub)}</p></div><div class="list">{items}</div></div>'
    body += f'</div></section>'
    body += (f'<section class="sec white tight"><div class="w"><div class="offer"><div class="stack s12"><span class="eyebrow" style="color:#FFC94D">Limited time</span><h2>50% off GLO teeth whitening</h2><p>Book before December 31 and save half on professional whitening.</p>'
             f'<div class="btns"><a class="btn go" href="service-teeth-whitening.html">See the offer</a></div></div><div class="big">50%</div></div></div></section>')
    body += ready(loc="services")
    return page("Dental Services in Mississauga | Fernwood Family Dentistry", "Checkups, children's dentistry, fillings, crowns, implants, Invisalign, whitening and emergency dental care in Mississauga.", body, "services", "services", "services/")

def new_patients():
    body = phero("New patients", "Welcome to <em>Fernwood</em>", "New to the area, or just overdue for a checkup? Here is everything you need for an easy first visit.", [("New patients", None)], img="fw-talk-r.jpg", pos="50% 30%")
    body += (f'<section class="sec"><div class="w split top"><div class="stack"><span class="eyebrow">How it works</span><h2>Your first visit <em>step by step</em></h2>'
             f'<ol class="nsteps"><li><span><b>Request a time or call</b><p>Send a request online or call or text us. We confirm by text and send a short health form.</p></span></li>'
             f'<li><span><b>Arrive 10 minutes early</b><p>We\'re in Unit 12 of the plaza at Glen Erin and Dundas. Parking is in the plaza lot, and the entrance is wheelchair accessible.</p></span></li>'
             f'<li><span><b>Exam, X-rays and cleaning</b><p>A full exam, X-rays if needed, and usually a cleaning in the same visit.</p></span></li>'
             f'<li><span><b>Your plan, in plain words</b><p>We show you what we see and explain options and costs. You decide, with no pressure.</p></span></li></ol>'
             f'<div class="btns"><a class="btn go" href="book.html" data-cta="book" data-loc="np-steps">{CTA}</a></div></div>'
             f'<div class="vcard" style="justify-self:center"><video data-auto muted loop playsinline preload="none" poster="media/v-consult.jpg"><source src="media/v-consult.mp4" type="video/mp4"></video><button class="vplay" aria-label="Play video"></button><div class="cap"><b>Plain-language plans</b>Dr. Pedro talks you through your options</div></div></div></section>')
    body += (f'<section class="sec white"><div class="w grid two"><div class="card pad"><span class="ic">{ic("check")}</span><h3>What to bring</h3><ul class="checks one" style="font-weight:500"><li>Insurance card or CDCP details</li><li>Photo ID</li><li>A list of your medications</li><li>Recent X-rays, if you have them</li></ul></div>'
             f'<div class="card pad"><span class="ic">{ic("users")}</span><h3>Were you Dr. Shier\'s patient?</h3><p>You are already an existing patient. Same address, same records. Just book as an existing patient.</p><span class="more"><a class="link" href="book.html#existing">{CTA} →</a></span></div></div></section>')
    body += (f'<section class="sec"><div class="w grid">'
             f'<a class="card pad" href="insurance.html"><span class="ic">{ic("card")}</span><h3>Insurance</h3><p>Direct billing to most plans.</p><span class="more">How it works →</span></a>'
             f'<a class="card pad" href="cdcp.html"><span class="ic">{ic("shield")}</span><h3>CDCP</h3><p>We accept the Canadian Dental Care Plan.</p><span class="more">Check eligibility →</span></a>'
             f'<a class="card pad" href="service-childrens-dentistry.html"><span class="ic">{ic("smile")}</span><h3>Bringing kids?</h3><p>First visit by age one. We make it fun.</p><span class="more">Children\'s dentistry →</span></a></div></section>')
    faqs = [("How long is the first visit?", "Usually about an hour, including the exam, X-rays if needed and a cleaning."),
            ("Do I need a referral?", "No. You can book directly online, by phone or by text."),
            ("Can my whole family come at once?", "Yes. Let us know and we will book back-to-back times."),
            ("What if I'm nervous?", "Tell us when you book. We go at your pace, explain each step and you can ask us to stop at any time.")]
    body += f'<section class="sec white"><div class="w split top"><div class="stack"><span class="eyebrow">Questions</span><h2>New patient <em>FAQ</em></h2></div>{faq(faqs)}</div></section>' + ready(loc="new-patients")
    return page("New Patients | Fernwood Family Dentistry, Mississauga", "Your first visit at Fernwood Family Dentistry: what to expect, what to bring, insurance and CDCP.", body, "site", "new", "new-patients/")

def insurance():
    body = phero("Insurance", "We bill your insurance <em>directly</em>", "Less paperwork for you. We send the claim and you pay only your share on the day.", [("Insurance", None)], img="svc-insurance.jpg", pos="50% 25%")
    body += (f'<section class="sec"><div class="w split top"><div class="stack"><span class="eyebrow">Direct billing</span><h2>How it <em>works</em></h2>'
             f'<ol class="nsteps"><li><span><b>Bring your card</b><p>Give us your insurance details when you book or at the front desk.</p></span></li>'
             f'<li><span><b>We check your coverage</b><p>For larger treatment we can send a pre-estimate first, so you know your share before we start.</p></span></li>'
             f'<li><span><b>We send the claim</b><p>After your visit we submit the claim to your insurer electronically.</p></span></li>'
             f'<li><span><b>You pay your share</b><p>Only the part your plan doesn\'t cover, by debit, credit card or tap to pay.</p></span></li></ol></div>'
             f'<div class="stack"><div class="callout">{ic("info")}<div><b>Most plans accepted</b>We bill most insurance companies directly. Not sure about yours? Text us a photo of the front of your card and we\'ll check.</div></div>'
             f'<div class="callout">{ic("shield")}<div><b>No insurance?</b>You are still welcome. Ask about the Canadian Dental Care Plan, which may cover you.</div></div>'
             f'<div class="btns"><a class="btn go" href="book.html" data-cta="book" data-loc="ins">{CTA}</a><a class="btn line" href="cdcp.html">About CDCP</a></div></div></div></section>')
    faqs = [("Do you bill my insurance directly?", "Yes, we bill most insurance plans directly."),
            ("Can you tell me what my plan covers?", "We can send a pre-estimate to your insurer for larger treatment so you know your share before we start."),
            ("What if my insurer pays less than expected?", "You pay the difference. We always explain costs before treatment so there are no surprises.")]
    body += f'<section class="sec white"><div class="w split top"><div class="stack"><span class="eyebrow">Questions</span><h2>Insurance <em>FAQ</em></h2></div>{faq(faqs)}</div></section>' + ready(loc="insurance")
    return page("Dental Insurance & Direct Billing | Fernwood Family Dentistry", "Fernwood Family Dentistry bills most insurance plans directly. Learn how coverage, pre-estimates and payment work.", body, "site", "insurance", "insurance/")

def cdcp():
    body = phero("CDCP", "Canadian Dental Care Plan <em>welcome here</em>", "We accept CDCP. Here is who qualifies and how to use your coverage at Fernwood.", [("CDCP", None)], img="svc-cdcp.jpg", pos="50% 40%")
    body += (f'<section class="sec"><div class="w split top"><div class="stack prose"><span class="eyebrow">What is CDCP?</span><h2>Federal dental coverage for <em>eligible Canadians</em></h2>'
             f'<p>The Canadian Dental Care Plan helps cover the cost of dental care for eligible residents of Canada who don\'t have access to dental insurance.</p>'
             f'<p>To qualify you generally need to have no access to dental insurance, an adjusted family net income under $90,000, be a resident of Canada for tax purposes, and have filed your tax return in Canada for the previous year.</p>'
             f'<p>Depending on your family income, you may pay a co-payment for some services. Some treatments need approval from the plan before they start.</p>'
             f'<p><a class="link" href="https://www.canada.ca/en/services/benefits/dental/dental-care-plan.html" target="_blank" rel="noopener">Check eligibility on canada.ca ↗</a></p></div>'
             f'<div class="stack"><div class="card pad"><h3>Using CDCP at Fernwood</h3><ol class="nsteps"><li><span><b>Get your CDCP details</b><p>Your welcome package from Sun Life has your member ID and coverage start date.</p></span></li>'
             f'<li><span><b>Book and tell us you have CDCP</b><p>We check what is covered before your visit.</p></span></li><li><span><b>We bill CDCP directly</b><p>You pay only any co-payment or uncovered amount.</p></span></li></ol>'
             f'<div class="btns"><a class="btn go" href="book.html#cdcp" data-cta="book" data-loc="cdcp">{CTA}</a></div></div>'
             f'<div class="callout">{ic("info")}<div><b>Have a question about your coverage?</b>Text us your question and we\'ll help you understand what CDCP pays for.</div></div></div></div></section>')
    faqs = [("Does Fernwood accept CDCP?", "Yes. We are happy to see CDCP patients and bill the plan directly."),
            ("Do children qualify?", "Eligible children under 18 can be covered under CDCP."),
            ("Will I pay anything?", "It depends on your family income and the service. Some people pay a co-payment, and some services need pre-approval. We explain your share before we start.")]
    body += f'<section class="sec white"><div class="w split top"><div class="stack"><span class="eyebrow">Questions</span><h2>CDCP <em>FAQ</em></h2>{note("Rules checked against canada.ca in Nov 2026. Review before launch.")}</div>{faq(faqs)}</div></section>' + ready(loc="cdcp")
    return page("CDCP Dentist in Mississauga | Fernwood Family Dentistry", "Fernwood Family Dentistry accepts the Canadian Dental Care Plan (CDCP). See who qualifies and how to use your coverage.", body, "site", "cdcp", "cdcp/")

def contact():
    body = phero("Contact us", "Call, text <em>or drop by</em>", "We answer texts in minutes, and you can always talk to a person during office hours.", [("Contact", None)], plain=True, btns=False)
    ways = [("phone", "Call", C["tel"], "tel"), ("msg", "Text us", "Leave your name, number and the reason, and we text you back", "text")] + [("mail", "Email", C["email"], None)]
    cards = ""
    for i, t, d, mode in ways:
        if mode == "tel": cards += f'<a class="card pad" href="tel:{C["telh"]}" data-cta="call" data-loc="contact-call"><span class="ic">{ic(i)}</span><h3>{t}</h3><p>{d}</p></a>'
        elif mode: cards += f'<button class="card pad" style="text-align:left;font:inherit;cursor:pointer" data-contact="{mode}" data-loc="contact-{t.split()[0].lower()}"><span class="ic">{ic(i)}</span><h3>{t}</h3><p>{d}</p></button>'
        else: cards += f'<a class="card pad" href="mailto:{C["email"]}"><span class="ic">{ic(i)}</span><h3>{t}</h3><p>{d}</p></a>'
    body += f'<section class="sec"><div class="w stack"><div class="ways">{cards}</div></div></section>'
    body += (f'<section class="sec white"><div class="w split top"><form class="form" data-demo="contact" novalidate><h3>Send us a message</h3>'
             f'<div class="row2"><label>First name<input id="c-first" autocomplete="given-name"></label><label>Last name<input id="c-last" autocomplete="family-name"></label></div>'
             f'<div class="row2"><label>Mobile<input id="c-tel" type="tel" autocomplete="tel"></label><label>Email<input id="c-email" type="email" autocomplete="email"></label></div>'
             f'<label>How can we help?<textarea id="c-msg"></textarea></label><label class="check"><input id="c-ok" type="checkbox"> It\'s OK to text me about my message.</label>'
             f'<button class="btn go" type="submit">Send message</button><p class="fine">{SMS_CONSENT}. Please don\'t include health details here. We\'ll ask what we need when we call.</p>'
             f'<p class="ok" hidden tabindex="-1">Demo only. On the live site this goes to the Fernwood inbox in Go High Level.</p></form>'
             f'<div class="stack"><h3>Hours</h3><p class="status" data-status>Open hours</p>{hours_table()}<a class="map" href="{C["maps"]}" target="_blank" rel="noopener" aria-label="Open in Google Maps">{MAP_SVG}<span class="cap">{e(C["street"])} · Open in Google Maps ↗</span></a></div></div></section>')
    return page("Contact Fernwood Family Dentistry | Mississauga", "Call, text or email Fernwood Family Dentistry at 3095 Glen Erin Dr, Mississauga. Hours, map and directions.", body, "site", "contact", "contact/")

def careers():
    body = phero("Careers", "Join the <em>Fernwood</em> team", "A friendly family practice with a modern team behind it. We'd love to hear from you.", [("About", "about.html"), ("Careers", None)], btns=False, img="duo.jpg", pos="50% 22%")
    body += (f'<section class="sec"><div class="w split top"><div class="stack"><span class="eyebrow">Why Fernwood</span><h2>Good people, <em>good care</em></h2>'
             f'<ul class="checks one"><li>A small team where everyone knows each other</li><li>Daytime hours, with one late day a week</li><li>Part of Dentalook, with training and support behind you</li><li>A community practice with 40 years of loyal patients</li></ul>'
             f'{note("Open roles and benefits to confirm with the clinic")}</div>'
             f'<form class="form" data-demo="careers" novalidate><h3>Apply or send your resume</h3><div class="row2"><label>Full name<input id="j-name" autocomplete="name"></label><label>Email<input id="j-email" type="email" autocomplete="email"></label></div>'
             f'<label>Role<select id="j-role"><option>Registered dental hygienist</option><option>Dental assistant</option><option>Front desk / receptionist</option><option>Associate dentist</option><option>Other</option></select></label>'
             f'<label>Resume<input id="j-cv" type="file" accept=".pdf,.doc,.docx"></label><label>Anything else?<textarea id="j-msg"></textarea></label>'
             f'<button class="btn go" type="submit">Send application</button><p class="ok" hidden tabindex="-1">Demo only. On the live site this goes to the hiring inbox.</p></form></div></section>')
    return page("Careers | Fernwood Family Dentistry, Mississauga", "Work at Fernwood Family Dentistry in Mississauga. Dental hygienist, assistant and front desk roles.", body, "site", "careers", "careers/")

def legal(kind):
    T = {"privacy": ("Privacy Policy", "How Fernwood Family Dentistry collects, uses and protects your personal and health information.", "privacy-policy/", [
            ("Our commitment", ["Fernwood Family Dentistry respects your privacy. We collect, use and share personal health information only as allowed by Ontario's Personal Health Information Protection Act (PHIPA) and other applicable law."]),
            ("What we collect", ["Contact details such as your name, phone number, email and address.", "Health and dental history, treatment records, X-rays and insurance details.", "Website information such as pages visited and form submissions, through cookies and analytics tools."]),
            ("How we use it", ["To provide and coordinate your dental care.", "To book appointments and send reminders by phone, text or email.", "To bill insurers or government programs such as CDCP.", "To improve our services and website."]),
            ("SMS (A2P) Compliance", [
                ("Explicit SMS consent statement", "By giving Fernwood Family Dentistry your mobile number, for example in a form on this website, when you request an appointment, or by texting us, you agree to receive text messages from us about your request, appointments, reminders and treatment follow-ups. We send offers by text only if you agree to them. Consent is not a condition of receiving care. Message and data rates may apply."),
                ("Opt-out and unsubscribe instructions", f"You can opt out at any time by replying STOP to any text message from us. You can also call us at {C['tel']} or email {C['email']}. We send one message to confirm, and after that you will not receive text messages from us unless you opt back in. Reply HELP for help."),
                ("Message frequency", "Message frequency varies with your appointments and requests."),
                ("How we use and share phone numbers", "We use your mobile number only to reply to you and for appointments, reminders and follow-ups. We will not rent, sell or share your mobile number with third parties or affiliates for marketing purposes. Text-message opt-in data and consent are never shared with any third party."),
                ("Carriers and health information", "Mobile carriers are not liable for delayed or undelivered messages. Please don't send detailed health information by text.")]),
            ("Who we share it with", ["Your insurer or CDCP, other health providers involved in your care, and service providers who help us run the practice under strict confidentiality agreements. We never sell your information."]),
            ("Your choices", ["You can ask to see or correct your records, withdraw consent for marketing messages, or ask questions about this policy by contacting us."]),
            ("Contact", [f"Privacy questions: {C['email']} or {C['tel']}."])]),
         "terms": ("Terms & Conditions", "Terms for using the Fernwood Family Dentistry website.", "terms/", [
            ("Using this website", ["This website gives general information about our services. It is not medical advice. Always talk to a dentist about your own situation."]),
            ("Appointments", ["Appointment requests sent on this website are confirmed by text or phone. Please give us 48 hours' notice if you need to cancel or change a visit."]),
            ("Offers", ["Promotions such as the GLO whitening offer have their own dates and conditions, shown on the offer page. We may change or end an offer at any time."]),
            ("Links", ["Links to other websites, such as Google Maps or canada.ca, are for convenience. We are not responsible for their content."]),
            ("Changes", ["We may update these terms. The date at the bottom shows the latest version."])]),
         "accessibility": ("Accessibility", "Fernwood Family Dentistry's commitment to accessibility under Ontario's AODA.", "accessibility/", [
            ("Our commitment", ["We are committed to providing services that are accessible to everyone, in line with the Accessibility for Ontarians with Disabilities Act (AODA)."]),
            ("At the office", ["Tell us when you book if you need any help getting in, a support person, or more time at your visit."]),
            ("On this website", ["We aim to meet WCAG 2.0 level AA. If anything on this site is hard to use, please call or email us and we will help."]),
            ("Feedback", [f"Contact {C['email']} or {C['tel']}."])])}
    title, desc, path, secs = T[kind]
    body = phero("Legal", title, "Last updated November 2026.", [(title, None)], plain=True, btns=False, extra=note("Draft for legal review before launch"))
    def anchor(h): return re.sub(r"[^a-z0-9]+", "-", h.lower()).strip("-")
    def block(ps):
        if ps and isinstance(ps[0], tuple):   # (subheading, text) pairs
            return "".join(f'<h3>{e(t)}</h3><p>{e(x)}</p>' for t, x in ps)
        return "".join(f'<p>{e(p)}</p>' for p in ps) if len(ps) == 1 else '<ul>' + "".join(f'<li>{e(p)}</li>' for p in ps) + '</ul>'
    doc = "".join(f'<h2 id="{anchor(h)}">{h}</h2>' + block(ps) for h, ps in secs)
    body += f'<section class="sec"><div class="w"><article class="doc">{doc}</article></div></section>'
    return page(f"{title} | Fernwood Family Dentistry", desc, body, "site", "", path, promo=False)
