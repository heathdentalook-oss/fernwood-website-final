"""Google Ads converting pages and Meta ad pages (added 1 Dec 2026).

Google pages follow Dentalook's converting-page pattern and what made its best-converting pages
work: phone first, no menu, about 800 words that match the search, the list of problems
with "call us", team, reviews, insurance. They go to 1-website/lp/google/.
Meta pages are built for a phone visitor from social media: the offer and a 2-field form on the first
screen, proof under it, objections answered below, a sticky button. They go to 1-website/lp/meta/.
build.py adds them as g-<slug>.html and m-<slug>.html; export.py places them; each set has its own
thank-you page where the Meta Lead and Google Ads conversions fire.
"""
import json
from common import *                                   # noqa: F401,F403
from content import OPEN
from pages_ads import AD_CSS, adhead, adbar, trust, leadform, ad_steps
from pages_services import vcard
from pages_site import MAP_SVG
import re


def alternate(html_, white_first=False):
    """Sections take turns, cream then white (Marwan, 10 Dec: one with a background, one without), whatever order a page uses."""
    n = [0]
    def fix(m):
        cls = [c for c in m.group(1).split() if c != "white"]
        if (n[0] % 2 == 1) != white_first:
            cls.append("white")
        n[0] += 1
        return '<section class="' + " ".join(cls) + '"'
    return re.sub(r'<section class="(sec(?: [^"]*)?)"', fix, html_)

TEL, TELH = C["tel"], C["telh"]
LATE = f"Open late {LATE_DAY}s until {LATE_CLOSE}"
ADDR = f'{e(C["street"])}, {C["city"]}, {C["prov"]} {C["postal"]}'

CSS = '''<style>
.btn.big{font-size:19px;min-height:60px;padding:14px 26px}
.gcta{display:flex;flex-wrap:wrap;gap:10px}
.callcard{background:#fff;color:var(--navy);border-radius:22px;padding:26px;display:grid;gap:12px;box-shadow:0 20px 50px rgba(0,0,0,.25)}
.callcard .status{font-weight:700;margin:0;color:var(--fern)!important}
.callcard .num{font-family:var(--serif);font-size:36px;line-height:1.1;color:var(--navy);text-decoration:none}
.callcard small,.callcard .fine{color:var(--muted);font-size:14px;margin:0}
.callcard .link{font-weight:600;color:var(--fern);font-size:15px}
.elist{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;width:100%}
.elist li{background:#fff;border:1px solid var(--line);border-radius:var(--radius);padding:20px;display:grid;gap:6px;align-content:start}
.elist b{color:var(--navy);font-size:18px}
.elist p{margin:0;font-size:16px}
.er{border-left:4px solid #B3261E;background:#FDF1EF;padding:14px 18px;border-radius:10px;font-size:16px;color:#5A1A12;margin:0}
.proof{display:flex;flex-wrap:wrap;gap:6px 12px;align-items:center;font-size:15px;margin:0}.proof a{color:inherit;text-decoration:none;display:inline-flex;gap:6px 12px;align-items:center}.proof a:hover{text-decoration:underline}
.adhero .proof{color:#E4EAF5}.proof .stars{color:#F2B01E;letter-spacing:2px}
.proof .dot{opacity:.6}
.mhero .w{grid-template-areas:"copy form" "more form";align-items:start}
.mhero .copy{grid-area:copy}.mhero .adform{grid-area:form}.mhero .more{grid-area:more}
.photo{width:100%;border-radius:var(--radius);aspect-ratio:4/3;object-fit:cover;display:block}
.fineprint{font-size:14px;color:var(--muted);max-width:760px}
@container site (max-width:900px){.elist{grid-template-columns:1fr 1fr}.mhero .w{grid-template-areas:"copy" "form" "more"}}
@container site (max-width:620px){.elist{grid-template-columns:1fr}.callcard .num{font-size:30px}.mhero .w{gap:22px}}
</style>'''


def call(loc, label=None, cls="btn go"):
    return f'<a class="{cls}" href="tel:{TELH}" data-cta="call" data-loc="{loc}">{ic("phone")}{label or "Call " + TEL}</a>'


def text(loc, cls="btn line"):
    return f'<button class="{cls}" data-contact="text" data-loc="{loc}">{ic("msg")}Text us</button>'


def to_form(loc, label, cls="btn go"):
    return f'<a class="{cls}" href="#form" data-cta="lead" data-loc="{loc}">{e(label)}</a>'


def proof():
    nt = 'target="_blank" rel="noopener"'
    return (f'<p class="proof"><a href="{C["reviews"]}" {nt} data-cta="reviews" data-loc="proof"><span class="stars">★★★★★</span><b>{C["rating"]} on Google</b>'
            f'<span class="dot">·</span>{C["nreviews"]} reviews</a><span class="dot">·</span><a href="insurance.html" {nt} data-cta="insurance" data-loc="proof">Direct billing</a>'
            f'<span class="dot">·</span><a href="cdcp.html" {nt} data-cta="cdcp" data-loc="proof">CDCP accepted</a></p>')

def reviews(white=False, n=3):
    cards = "".join(f'<figure class="review" style="margin:0"><span class="stars" aria-label="5 out of 5">★★★★★</span><blockquote class="quote">{e(q)}</blockquote>'
                    f'<figcaption class="who"><span>{w}</span><a href="{C["reviews"]}" target="_blank" rel="noopener">Google review ↗</a></figcaption></figure>' for q, w in REVIEWS[:n])
    return (f'<section class="sec{" white" if white else ""}"><div class="w stack center"><span class="eyebrow">Reviews</span><h2>What our <em>patients say</em></h2>'
            f'<a class="gbadge" href="{C["reviews"]}" target="_blank" rel="noopener"><span class="stars">★★★★★</span><b>{C["rating"]}</b> from {C["nreviews"]} Google reviews</a>'
            f'<div class="grid slider" style="width:100%;text-align:left">{cards}</div><p class="swipe">Swipe for more →</p></div></section>')


def faq_schema(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def foot():
    return (f'<footer class="adfoot"><div class="w"><span>Fernwood Family Dentistry · {ADDR} · <a href="tel:{TELH}" data-cta="call" data-loc="ad-foot">{TEL}</a></span>'
            f'<span><a href="privacy.html">Privacy</a> · <a href="terms.html">Terms</a> · © 2026</span></div></footer>')


THANKS = {"google": "g-thank-you.html", "meta": "m-thank-you.html"}   # flat names; export.py turns them into lp/google/thank-you.html and lp/meta/thank-you.html


def lead_js(channel):
    return ('<script>document.querySelectorAll("form[data-lead]").forEach(function(f){f.addEventListener("submit",function(ev){ev.preventDefault();'
            'var t=f.querySelector("input[type=tel]");if(t&&t.value.replace(/\\D/g,"").length<10){t.setAttribute("aria-invalid","true");t.focus();return}'
            'var n=(f.querySelector("input[autocomplete=given-name]")||{}).value||"";'
            'if(window.dataLayer)dataLayer.push({event:"lead_submit",form:f.dataset.lead,channel:"' + channel + '"});'
            'try{sessionStorage.setItem("fw5-name",n)}catch(x){}location.href="' + THANKS[channel] + '#"+f.dataset.thanks})});</script>')


def wrap(title, desc, body, cta, channel, call_first, faqs=None):
    schema = [schema_dentist()] + ([faq_schema(faqs)] if faqs else [])
    full = adhead(cta, call_first=call_first) + body + foot() + adbar(cta, call_first)
    return page(title, desc, full, "ads", "", None, schema=schema, chrome=False, extra_head=AD_CSS + CSS).replace("</body>", lead_js(channel) + "</body>")


def day_select(fid):
    opts = "".join(f'<option>{d}{" evening" if d == LATE_DAY else ""}</option>' for d, o, c in OPEN if o)
    return f'<label>Best day for you<select id="{fid}-day">{opts}<option>Any day</option></select></label>'


# ---------------------------------------------------------------- Google Ads converting pages

def google_page(d):
    k = d["key"]
    hero = (f'<section class="adhero{" red" if d.get("red") else ""}"><img src="media/{d["img"]}" class="face" style="object-position:50% 22%" alt="" fetchpriority="high"><div class="w"><div class="stack">'
            f'<span class="eyebrow">{d["eyebrow"]}</span><h1>{d["h1"]}</h1><p class="lead">{d["lead"]}</p>'
            f'<div class="gcta">{call("g-hero", "Call " + TEL, "btn go big")}{text("g-hero", "btn glass")}</div>'
            '<ul class="ticks">' + "".join(f"<li>{t}</li>" for t in d["ticks"]) + '</ul></div>'
            f'<div class="callcard"><a class="stl" href="#visit" title="See opening hours"><p class="status" data-status>Open hours</p></a><a class="num" href="tel:{TELH}" data-cta="call" data-loc="g-card">{TEL}</a>'
            f'<small>{d["card_note"]}</small>{call("g-card", "Call now")}{text("g-card")}'
            f'<a class="link" href="#form">Can\'t talk? We\'ll text you a time ↓</a><p class="fine">{ADDR}<br>Glen Erin Dr &amp; Dundas St W, Erin Mills</p></div></div></section>')
    items = "".join(f"<li><b>{t}</b><p>{p}</p></li>" for t, p in d["items"])
    er = f'<p class="er"><b>Go to the ER or call 911</b> for swelling that affects breathing or swallowing, a broken jaw, or bleeding that won\'t stop.</p>' if d.get("er") else ""
    listsec = (f'<section class="sec"><div class="w stack"><span class="eyebrow">{d["list_eyebrow"]}</span><h2>{d["list_h2"]}</h2><p class="lead">{d["list_intro"]}</p>'
               f'<ul class="elist">{items}</ul>{er}<div class="btns">{call("g-list")}{text("g-list")}</div></div></section>')
    steps = "".join(f"<li><span><b>{t}</b><p>{p}</p></span></li>" for t, p in d["steps"])
    stepsec = (f'<section class="sec white"><div class="w split"><div class="stack"><span class="eyebrow">How it works</span><h2>{d["steps_h2"]}</h2><ol class="nsteps">{steps}</ol>'
               f'<div class="btns">{call("g-steps")}</div></div><img class="photo" src="media/{d.get("steps_img", "fw-reception.jpg")}" alt="The front desk at Fernwood Family Dentistry" loading="lazy"></div></section>')
    team = (f'<section class="sec"><div class="w split"><img class="photo" src="media/fw-dentist.jpg" alt="Dr. Pedro at Fernwood Family Dentistry" loading="lazy"><div class="stack">'
            f'<span class="eyebrow">Your dental team</span><h2>Dr. Pedro <em>and the Fernwood team</em></h2><p>{d["team"]}</p>'
            f'<p>Fernwood Family Dentistry is the same clinic at the same address as Dr. Shier Dentistry, caring for Erin Mills families for 40 years.</p>'
            f'<div class="btns">{call("g-team")}</div></div></div></section>')
    pay = (f'<section class="sec white"><div class="w stack center"><span class="eyebrow">Insurance and costs</span><h2>Billed straight to <em>your insurance</em></h2><div class="grid" style="width:100%;text-align:left">'
           + "".join(f'<div class="card pad"><span class="ic">{ic(i)}</span><h3>{t}</h3><p>{p}</p></div>' for i, t, p in [
               ("card", "Direct billing", "We send the claim to most insurance plans for you, so you only pay your share."),
               ("shield", "CDCP accepted", "We accept the Canadian Dental Care Plan. Bring your member card or number."),
               ("info", "Costs before treatment", d.get("cost_line", "We explain what you need and what it costs before anything starts. No surprises."))])
           + f'</div><div class="btns">{call("g-pay")}</div></div></section>')
    form = leadform("g" + k, d["form_title"], d["form_sub"], d["form_button"], d["form_field"], k)
    formsec = (f'<section class="sec"><div class="w split"><div class="stack"><span class="eyebrow">Can\'t call right now?</span><h2>{d["form_h2"]}</h2>'
               f'<p class="lead">Leave your first name and mobile number. A team member texts you the first opening, usually within minutes during open hours.</p>'
               f'<p>Prefer to talk? {call("g-form", "Call " + TEL, "btn line")}</p></div>{form}</div></section>')
    faqsec = (f'<section class="sec white"><div class="w stack"><span class="eyebrow">Questions</span><h2>{d["faq_h2"]}</h2>{faq(d["faqs"])}'
              f'<div class="btns">{call("g-faq")}{text("g-faq")}</div></div></section>')
    visit = (f'<section class="sec" id="visit"><div class="w split"><div class="stack"><span class="eyebrow">Visit us</span><h2>Glen Erin <em>&amp; Dundas</em></h2>'
             f'<p><a class="link" href="{C["maps"]}" target="_blank" rel="noopener">{ADDR} ↗</a></p><p class="status" data-status>Open hours</p>{hours_table()}'
             f'<div class="btns">{call("g-visit")}<a class="btn line" href="{C["maps"]}" target="_blank" rel="noopener" data-cta="directions" data-loc="g-visit">{ic("pin")}Get directions</a></div></div>'
             f'<a class="map" href="{C["maps"]}" target="_blank" rel="noopener" aria-label="Open Fernwood in Google Maps">{MAP_SVG}<span class="cap">Open in Google Maps ↗</span></a></div></section>')
    band = (f'<section class="ready sec"><div class="w row"><div class="stack"><span class="eyebrow">{d["band_eyebrow"]}</span><h2>{d["band_h2"]}</h2>'
            f'<p class="lead">{d["band_text"]}</p><div class="btns">{call("g-band", "Call " + TEL, "btn white")}{text("g-band", "btn glass")}</div></div>'
            f'<div class="mini"><div><span>Right now</span><b class="status" data-status>Open hours</b></div><div><span>Late hours</span><b>{LATE_DAY}s until {LATE_CLOSE}</b></div>'
            f'<div><span>New patients</span><b>Welcome, all ages</b></div><div><span>Insurance</span><b>Direct billing &amp; CDCP</b></div></div></div></section>')
    body = hero + trust() + alternate(listsec + stepsec + team + reviews(white=True) + pay + formsec + faqsec + visit) + band
    return wrap(d["title"], d["desc"], body, "Call now", "google", True, d["faqs"])


WHAT = '<label>What\'s it about?<select id="ge-what"><option>Toothache</option><option>Broken or chipped tooth</option><option>Swelling</option><option>Knocked-out tooth</option><option>Lost filling or crown</option><option>Something else</option></select></label>'
WHO = '<label>Who is the visit for?<select id="gf-who"><option>Just me</option><option>Me and my kids</option><option>My whole family</option><option>My child</option></select></label>'

GOOGLE = [
    dict(slug="emergency-dental-appointment-mississauga", key="emergency", red=True, img="fw-consult-r.jpg",
         title="Emergency Dentist Mississauga | Same-Day Appointments | Fernwood",
         desc="Same-day emergency dentist in Mississauga at Glen Erin & Dundas. Toothache, broken tooth or swelling? Call " + TEL + ". Direct billing and CDCP.",
         eyebrow="Emergency dentist · Mississauga", h1="Same-day emergency dentist <em>in Mississauga</em>",
         lead="Toothache, a broken tooth or swelling? Call Fernwood Family Dentistry at Glen Erin &amp; Dundas. We keep time free for emergencies every day we're open and see you as soon as we can.",
         ticks=["Same-day visits whenever possible", "New and existing patients", "Direct billing to most insurance, and CDCP", LATE],
         card_note="A team member answers and finds you the first opening.",
         list_eyebrow="Dental emergencies we treat", list_h2="Call us right away <em>for any of these</em>",
         list_intro="Here is what to do until you get to us. If you're not sure how urgent it is, call and we'll tell you how soon you need to be seen.",
         items=[("Severe toothache", "Rinse with warm water and floss gently around the tooth. Take a pain reliever as directed, never aspirin against the gum."),
                ("Broken or chipped tooth", "Save any pieces and rinse your mouth. A cold compress on the cheek keeps swelling down."),
                ("Knocked-out tooth", "Hold it by the crown, not the root. Put it back in the socket or in milk, and come in within the hour."),
                ("Swelling or abscess", "Call us the same day. Swelling can mean an infection that needs treatment quickly."),
                ("Lost filling or crown", "Keep the crown. Sugar-free gum or dental wax can cover a sharp edge until we see you."),
                ("Pain or bleeding after treatment", "Bite gently on gauze for 30 minutes. Call us if it doesn't settle.")],
         er=True, steps_h2="Out of pain, <em>then a clear plan</em>",
         steps=[("Call or text us", "Tell us what happened. We find the first opening, often the same day."),
                ("Seen at Glen Erin &amp; Dundas", "An exam and an X-ray if needed. We numb the area before any treatment."),
                ("Relief first, then options", "We treat the pain today and explain any next steps and their cost before we go further.")],
         team="Dr. Pedro has more than 20 years of experience and a calm, gentle way with nervous patients. Nancy at the front desk finds you the first opening, and the whole team works to get you seen fast.",
         cost_line="We check the problem first, then explain the options and the cost before treatment. No surprises.",
         form_title="Text me the first opening", form_sub="Two quick details and we text you back.", form_button="Text me the first opening", form_field=WHAT,
         form_h2="We'll text you <em>the first opening</em>",
         faq_h2="Emergency dentist <em>questions</em>",
         faqs=[("Can I see an emergency dentist today in Mississauga?", f"Often, yes. We keep time free for emergencies every day we're open, and {LATE_DAY}s until {LATE_CLOSE}. Call {TEL} and we'll give you the first opening."),
               ("What counts as a dental emergency?", "Severe pain, a broken or knocked-out tooth, swelling, a lost filling or crown, or bleeding after treatment. If you're unsure, call and we'll tell you how soon you need to be seen."),
               ("Do I need to be a Fernwood patient?", "No. New patients are welcome for emergencies, and we can keep caring for you afterwards if you like."),
               ("How much does an emergency visit cost?", "It depends on what you need. We look at the problem first, explain your options and the cost, and bill most insurance directly. CDCP is accepted."),
               ("What if it happens after hours?", "Text us any time and we reply as soon as we open. For swelling that affects breathing or swallowing, or bleeding that won't stop, go to the nearest emergency room or call 911.")],
         band_eyebrow="In pain right now?", band_h2="Call us <em>now</em>", band_text="The sooner we see it, the simpler it usually is to fix."),

    dict(slug="family-dentistry-appointment-mississauga", key="family", img="duo.jpg",
         title="Family Dentist Mississauga | Accepting New Patients | Fernwood",
         desc="Family dentist in Mississauga accepting new patients of all ages. Checkups, kids' dentistry and emergencies at Glen Erin & Dundas. Direct billing and CDCP.",
         eyebrow="Family dentist · Mississauga", h1="Family dentist in Mississauga, <em>accepting new patients</em>",
         lead="Checkups, kids' visits and emergencies for the whole family at Glen Erin &amp; Dundas. Friendly, unhurried care, billed straight to your insurance.",
         ticks=["New patients of all ages", "Back-to-back visits for the whole family", "Direct billing to most insurance, and CDCP", LATE],
         card_note="Call to book your family's first visits. A team member answers.",
         list_eyebrow="Care for every age", list_h2="Everything your family needs, <em>in one place</em>",
         list_intro="From a toddler's first visit to a grandparent's crown, our team looks after the whole family at one familiar address.",
         items=[("Checkups and cleanings", "A thorough exam and a gentle cleaning with Emily, our registered dental hygienist."),
                ("Children's dentistry", "Calm, playful first visits, sealants and fluoride. We recommend a first visit by age one."),
                ("Fillings and crowns", "Tooth-coloured fillings and crowns that last, explained before we start."),
                ("Emergency care", "Toothache or a broken tooth? We keep time free for emergencies every day we're open."),
                ("Implants and dentures", "Fixed implants, bridges and comfortable dentures to replace missing teeth."),
                ("Whitening and Invisalign", "Brighter, straighter smiles with professional whitening and clear aligners.")],
         steps_h2="Your first visit, <em>made easy</em>",
         steps=[("Call or text to book", "Tell us who is coming. We book family members back to back."),
                ("Bring your card", "Your insurance card or CDCP details. We handle the paperwork and bill directly."),
                ("Exam, cleaning and a plan", "We check, clean and explain what we see, with costs, before anything else.")],
         team="Dr. Pedro has more than 20 years of experience caring for families. Emily, our registered dental hygienist, makes cleanings gentle, and Nancy at the front desk keeps booking simple.",
         form_title="Request your family's visits", form_sub="Two quick details and we text you the next openings.", form_button="Find us a time", form_field=WHO,
         form_h2="We'll text you <em>the next openings</em>",
         faq_h2="Family dentist <em>questions</em>",
         faqs=[("Are you accepting new patients?", "Yes. We welcome new patients of all ages, from toddlers to grandparents."),
               ("Do you see children?", "Yes. We see children from their first tooth and recommend a first visit by age one. We keep visits short, calm and fun."),
               ("Can my family book back-to-back appointments?", "Yes. Tell us who is coming and we book everyone together so you make one trip."),
               ("Do you bill insurance directly?", "Yes, to most insurance plans, so you only pay your share. We also accept the Canadian Dental Care Plan (CDCP)."),
               ("What are your hours?", HOURS_SENTENCE)],
         band_eyebrow="New patients welcome", band_h2="Request your family's <em>first visit</em>", band_text="One call and we book everyone back to back."),

    dict(slug="dental-checkup-cleaning-appointment-mississauga", key="checkup", img="hero-photo-r.jpg",
         title="Dental Checkup & Cleaning Mississauga | Fernwood Family Dentistry",
         desc="Dental checkup and cleaning in Mississauga at Glen Erin & Dundas. Gentle hygienist, direct billing to most insurance and CDCP. Call " + TEL + ".",
         eyebrow="Checkups and cleanings · Mississauga", h1="Dental checkup and cleaning <em>in Mississauga</em>",
         lead="A thorough exam and a gentle cleaning at Glen Erin &amp; Dundas. Most insurance plans cover it, and we bill them directly.",
         ticks=["Gentle cleaning by a registered dental hygienist", "Exam by Dr. Pedro, X-rays only when needed", "Direct billing to most insurance, and CDCP", LATE],
         card_note="Call to book your checkup. A team member answers.",
         list_eyebrow="What your visit includes", list_h2="More than <em>a polish</em>",
         list_intro="A checkup finds small problems while they're still easy and inexpensive to fix.",
         items=[("Full dental exam", "Dr. Pedro checks every tooth, your bite and any old fillings or crowns."),
                ("Professional cleaning", "Emily removes tartar and stains brushing can't reach, then polishes."),
                ("Gum health check", "We measure your gums to catch gum disease early."),
                ("X-rays when needed", "Only when they help, to see between teeth and below the gum line."),
                ("Oral cancer screening", "A quick, painless check of your mouth, tongue and throat."),
                ("Tips for home", "Simple advice for brushing, flossing and fluoride, for adults and kids.")],
         steps_h2="An hour that <em>saves you trouble</em>",
         steps=[("Call or text to book", f"Pick a time that suits you, including {LATE_DAY} evenings."),
                ("Exam and cleaning", "About an hour for a first visit. Tell us if anything is sensitive."),
                ("Your plan, explained", "We show you what we see and explain any treatment and cost before booking it.")],
         team="Emily, our registered dental hygienist, is known for gentle cleanings, and Dr. Pedro takes time to explain what he sees. If it's been a while, there's no judgement: we start where you are.",
         form_title="Request my checkup", form_sub="Two quick details and we text you the next openings.", form_button="Find me a time", form_field=day_select("gc"),
         form_h2="We'll text you <em>the next openings</em>",
         faq_h2="Checkup and cleaning <em>questions</em>",
         faqs=[("How often should I get a checkup and cleaning?", "Most people do best every six months. If you have gum problems, we may suggest more often."),
               ("Is a dental cleaning covered by insurance?", "Most plans cover checkups and cleanings. We bill your insurance directly, and we accept the Canadian Dental Care Plan (CDCP)."),
               ("Does a cleaning hurt?", "It shouldn't. Tell Emily if anything feels sensitive and she will adjust, or use a numbing gel."),
               ("How long does the appointment take?", "About an hour for a first visit, a little less after that."),
               ("It's been years since my last visit. Is that OK?", "Absolutely. There is no judgement here. We check everything gently and plan the next steps together.")],
         band_eyebrow="Due for a checkup?", band_h2="Request your <em>checkup and cleaning</em>", band_text="Most insurance covers it, and we bill it directly."),

    dict(slug="dental-implants-appointment-mississauga", key="implants", img="fw-consult-r.jpg",
         title="Dental Implants Mississauga | Free Consultation | Fernwood",
         desc="Dental implants in Mississauga at Fernwood Family Dentistry, Glen Erin & Dundas. Free consultation with 3D imaging and a written plan. Call " + TEL + ".",
         eyebrow="Dental implants · Mississauga", h1="Dental implants in Mississauga, <em>free consultation</em>",
         lead="Replace a missing tooth with a fixed tooth that looks, feels and chews like your own. Now offered at Fernwood Family Dentistry, Glen Erin &amp; Dundas.",
         ticks=["Free consultation with 3D imaging", "A written plan and cost before you decide", "Placed and restored here, by a team you know", "Monthly payment plans, on approval"],
         card_note="Call to book your free implant consultation.",
         list_eyebrow="Implant options", list_h2="The right fix <em>for your smile</em>",
         list_intro="At your consultation we look at your bone, your bite and your goals, then explain which option fits.",
         items=[("Single tooth implant", "One implant and a custom crown. The teeth beside it stay untouched."),
                ("Several missing teeth", "Two implants can hold a bridge of several teeth."),
                ("Implant-supported denture", "A few implants hold a denture firmly, so it doesn't slip when you eat or speak."),
                ("Implant or bridge?", "Implants help keep the jawbone and don't need the neighbouring teeth shaped for crowns."),
                ("Replacing a failing tooth", "If a tooth can't be saved, we plan the extraction and the implant together."),
                ("Not sure yet?", "Come for the consultation. You leave with a clear plan and cost, and no pressure.")],
         steps_h2="Four steps, <em>at your pace</em>",
         steps=[("Free consultation", "Exam, 3D imaging, a written plan and the cost."),
                ("Implant placed", "Under local freezing. Most people find it easier than an extraction."),
                ("Healing", "3 to 6 months while the implant bonds to the bone. A temporary tooth can fill the gap."),
                ("Your new tooth", "A custom crown, shaped and shaded to match your smile.")],
         team="Implants are now placed and restored here at Fernwood, so you see the same familiar team from the first consultation to the final crown. Dr. Pedro has more than 20 years of experience.",
         cost_line="Your consultation includes a written plan and cost. Monthly payment plans are available on approval.",
         form_title="Request my free consultation", form_sub="Two quick details and we text you a time.", form_button="Request my free consultation", form_field=day_select("gi"),
         form_h2="Request your <em>free consultation</em>",
         faq_h2="Dental implant <em>questions</em>",
         faqs=[("How much do dental implants cost in Mississauga?", "It depends on how many teeth, your bone and the type of restoration. Your free consultation includes a written plan and cost, and monthly payment plans are available on approval."),
               ("Does getting an implant hurt?", "The implant is placed under local freezing. Most people say it's easier than having a tooth out, and any soreness settles in a few days."),
               ("How long does the whole process take?", "Usually 3 to 6 months from placing the implant to the final crown, while it bonds to the bone. A temporary tooth can fill the gap."),
               ("Am I a candidate for implants?", "Most healthy adults are. We check your bone and gums with 3D imaging at the consultation."),
               ("Does insurance cover implants?", "Some plans cover part of the cost. We check your benefits for you and bill directly.")],
         band_eyebrow="Missing a tooth?", band_h2="Request your <em>free consultation</em>", band_text="Leave with a clear plan and cost, and no pressure."),

    dict(slug="teeth-whitening-dentist-appointment-mississauga", key="whitening", img="fw-talk-r.jpg",
         title="Teeth Whitening Mississauga | 50% Off GLO Whitening | Fernwood",
         desc="Professional teeth whitening in Mississauga. 50% off GLO whitening at Fernwood Family Dentistry until December 31. Call " + TEL + ".",
         eyebrow="Teeth whitening · Mississauga", h1="Professional teeth whitening <em>in Mississauga</em>",
         lead="Brighter in one visit with GLO whitening, safely supervised by a dentist at Glen Erin &amp; Dundas. <b>50% off until December 31.</b>",
         ticks=["One visit of about an hour, plus a take-home kit", "Teeth checked first, gums protected", "Sensitivity kept low and managed", "50% off GLO whitening until Dec 31"],
         card_note="Call to book your whitening at 50% off.",
         list_eyebrow="Why whiten at the dentist", list_h2="Safer and faster <em>than strips</em>",
         list_intro="Coffee, tea and time leave stains brushing can't reach. Professional gel lifts them from inside the enamel.",
         items=[("Checked first", "We make sure there are no cavities or gum problems before we whiten."),
                ("Professional GLO gel", "Stronger than store kits, applied with your gums protected."),
                ("One visit", "About an hour in the chair, with results you see the same day."),
                ("Take-home kit", "Keep your shade bright with a kit to use at home."),
                ("Comfort planned", "GLO is designed to keep sensitivity low, and we adjust if needed."),
                ("Honest advice", "Crowns and fillings don't whiten. We tell you what to expect before you start.")],
         steps_h2="Brighter <em>in about an hour</em>",
         steps=[("Call or text to book", "We hold your 50% off and find a time."),
                ("Quick check", "We check your teeth and gums and note your starting shade."),
                ("Whiten and go", "About an hour in the chair, then a take-home kit to keep it up.")],
         team="Dr. Pedro and the Fernwood team check your teeth first and supervise every whitening, so you get a brighter smile safely.",
         cost_line="50% off GLO whitening until December 31. Whitening is cosmetic, so insurance usually doesn't cover it.",
         form_title="Claim your 50% off", form_sub="Two quick details and we text you a time.", form_button="Claim my 50% off", form_field=day_select("gw"),
         form_h2="Hold your <em>50% off</em>",
         faq_h2="Teeth whitening <em>questions</em>",
         faqs=[("How much whiter will my teeth get?", "Most people see several shades lighter after one visit. Results vary with your starting shade and the type of staining."),
               ("Will whitening make my teeth sensitive?", "Some people feel mild sensitivity for a day or two. GLO is designed to keep it low, and we can adjust the treatment."),
               ("How long does professional whitening last?", "Often a year or more. The take-home kit and fewer dark drinks keep it bright longer."),
               ("What are the terms of the 50% off?", "Offer ends December 31, 2026. New and existing patients, one treatment per patient, not combined with other offers."),
               ("Will whitening work on crowns or fillings?", "No. Whitening only lightens natural teeth. We'll tell you before you start if you have crowns or fillings in view.")],
         band_eyebrow="Offer ends December 31", band_h2="Request your whitening <em>at 50% off</em>", band_text="One visit, about an hour, plus a take-home kit."),
]


# ---------------------------------------------------------------- Meta ad pages

def meta_page(d):
    hero = (f'<section class="adhero mhero"><img src="media/{d["img"]}" class="face" style="object-position:50% 22%" alt="" fetchpriority="high"><div class="w">'
            f'<div class="copy stack"><span class="eyebrow" style="color:#FFC94D">{d["eyebrow"]}</span><h1>{d["h1"]}</h1><p class="lead">{d["lead"]}</p></div>'
            f'{d["form"]}<div class="more stack">{proof()}{d.get("more", "")}'
            '<ul class="ticks">' + "".join(f"<li>{t}</li>" for t in d["ticks"]) + '</ul></div></div></section>')
    cards = "".join(f'<div class="card pad"><span class="ic">{ic(i)}</span><h3>{t}</h3><p>{p}</p></div>' for i, t, p in d["reasons"])
    why = (f'<section class="sec white"><div class="w stack center"><span class="eyebrow">{d["why_eyebrow"]}</span><h2>{d["why_h2"]}</h2>'
           f'<div class="grid" style="width:100%;text-align:left">{cards}</div><div class="btns">{to_form("m-why", d["cta"])}</div></div></section>')
    faqsec = (f'<section class="sec"><div class="w stack"><span class="eyebrow">Good to know</span><h2>{d["faq_h2"]}</h2>{faq(d["faqs"])}'
              f'<div class="btns">{to_form("m-faq", d["cta"])}{call("m-faq", "Call " + TEL, "btn line")}</div>'
              + (f'<p class="fineprint">{d["terms"]}</p>' if d.get("terms") else "") + '</div></section>')
    band = (f'<section class="ready sec"><div class="w row"><div class="stack"><span class="eyebrow">{d["band_eyebrow"]}</span><h2>{d["band_h2"]}</h2>'
            f'<p class="lead">{d["band_text"]}</p><div class="btns">{to_form("m-band", d["cta"], "btn white")}{text("m-band", "btn glass")}</div></div>'
            f'<div class="mini"><div><span>Google rating</span><b>{C["rating"]} ★ from {C["nreviews"]} reviews</b></div><div><span>Late hours</span><b>{LATE_DAY}s until {LATE_CLOSE}</b></div>'
            f'<div><span>Insurance</span><b>Direct billing &amp; CDCP</b></div><div><span>Where</span><b>Glen Erin &amp; Dundas</b></div></div></div></section>')
    body = hero + trust() + alternate(d["middle"] + why + reviews(white=True) + faqsec) + band
    return wrap(d["title"], d["desc"], body, d["cta"], "meta", False, d["faqs"])


def shade_section(cta):
    cols = ["#D9C08A", "#DEC796", "#E2CEA2", "#E6D4AE", "#EADBBA", "#EEE1C6", "#F1E7D1", "#F4ECDB", "#F7F1E6", "#FAF6EF"]
    tooth = ('<svg viewBox="0 0 90 110" aria-hidden="true"><path id="tooth-fill" fill="#D9C08A" stroke="#C9B48A" stroke-width="2" '
             'd="M45 12C33 2 12 2 8 20c-4 17 4 32 8 44 4 13 4 40 14 40 9 0 7-28 15-28s6 28 15 28c10 0 10-27 14-40 4-12 12-27 8-44C78 2 57 2 45 12z"/></svg>')
    bar = "".join(f'<span style="background:{c}"></span>' for c in cols)
    return (f'<section class="sec"><div class="w split"><div class="stack"><span class="eyebrow">See the difference</span><h2>Shade by shade, <em>brighter</em></h2>'
            f'<p>Slide to see how professional whitening lifts years of coffee and tea stains.</p><div class="btns">{to_form("m-shade", cta)}</div></div>'
            f'<div class="shade"><div class="tooth">{tooth}<div class="stack s12"><b id="shade-label" aria-live="polite">Before: natural shade</b>'
            f'<p style="font-size:15px">Illustration only. Results vary.</p></div></div><div class="bar" aria-hidden="true">{bar}</div>'
            f'<label for="shade-range" style="font-weight:600;font-size:15px">Shades lighter</label><input id="shade-range" type="range" min="0" max="9" value="0"></div></div></section>')


def implant_quiz():
    q = [("How many teeth are missing?", ["One", "A few", "Most or all"]), ("How long ago?", ["Under a year", "1 to 5 years", "Over 5 years"]),
         ("What matters most to you?", ["Looks natural", "Eating comfortably", "Cost"])]
    sets = "".join(f'<fieldset><legend>{t}</legend><div class="chips">' + "".join(f'<label class="chip"><input type="radio" name="mi{n}" value="{o}">{o}</label>' for o in opts) + '</div></fieldset>'
                   for n, (t, opts) in enumerate(q))
    return ('<form class="adform qz" id="form" data-lead="mi" data-thanks="implants" novalidate><div class="stepdots"><span class="on"></span><span class="on"></span><span></span></div>'
            '<h2>Is an implant right for you?</h2><p class="muted" style="font-size:15px">Three taps, then we text you a time for your free consultation.</p>' + sets +
            '<label>First name<input id="mi-name" autocomplete="given-name" required></label><label>Mobile number<input id="mi-tel" type="tel" inputmode="tel" autocomplete="tel" required></label>'
            '<button class="btn go" type="submit">Request my free consultation</button><p class="fine">We text you to find a time. No spam.</p><p class="fine">' + SMS_CONSENT + '</p></form>')


IMPLANT_TABLE = ('<section class="sec"><div class="w stack"><span class="eyebrow">Why implants</span><h2>The closest thing <em>to a natural tooth</em></h2><div class="table-wrap"><table class="cmp">'
                 '<thead><tr><th scope="col"></th><th scope="col" class="hl">Implant</th><th scope="col">Bridge</th><th scope="col">Denture</th></tr></thead><tbody>'
                 '<tr><th scope="row">Feels like</th><td class="hl">Your own tooth</td><td>Fixed</td><td>Removable</td></tr>'
                 '<tr><th scope="row">Other teeth</th><td class="hl">Untouched</td><td>Shaped for crowns</td><td>Clasps rest on them</td></tr>'
                 '<tr><th scope="row">Eating</th><td class="hl">Anything you like</td><td>Most foods</td><td>Softer foods</td></tr>'
                 '<tr><th scope="row">Jawbone</th><td class="hl">Helps keep it</td><td>Can shrink</td><td>Can shrink</td></tr></tbody></table></div>'
                 '<div class="btns"><a class="btn go" href="#form" data-cta="lead" data-loc="m-cmp">Take the 3-tap check</a></div></div></section>')

STEPS_IMG = ("<section class=\"sec\"><div class=\"w stack center\"><span class=\"eyebrow\">Your first visit</span><h2>Easy, <em>from hello</em></h2><ol class=\"steps slider\" style=\"width:100%;text-align:left\">"
             + ad_steps([
                 ("fw-phone.jpg", "Request in a minute", "Leave your number and we text you the next openings."),
                 ("fw-waiting.jpg", "Bring your card", "Insurance or CDCP details. We do the paperwork and bill directly."),
                 ("fw-talk.jpg", "A clear plan", "We explain what we see and the cost before anything starts.")])
             + '</ol><p class="swipe">Swipe for more →</p><div class="btns"><a class="btn go" href="#form" data-cta="lead" data-loc="m-steps">Find me a time</a></div></div></section>')

META = [
    dict(slug="teeth-whitening-offer-mississauga", key="whitening", img="duo.jpg", cta="Claim 50% off",
         title="50% Off Teeth Whitening Mississauga | GLO | Fernwood",
         desc="Claim 50% off professional GLO teeth whitening at Fernwood Family Dentistry, Mississauga. Offer ends December 31.",
         eyebrow="Holiday offer · ends Dec 31", h1="<em>50% off</em> a brighter smile",
         lead="Professional GLO whitening at Fernwood in Mississauga. One visit, about an hour, plus a take-home kit.",
         form=leadform("mw", "Claim your 50% off", "Two quick details and we text you a time.", "Claim my 50% off", day_select("mw"), "whitening"),
         more='<div class="count" data-until="2026-12-31T23:59:00-05:00" aria-label="Time left"><div><b>--</b><span>days</span></div><div><b>--</b><span>hours</span></div><div><b>--</b><span>min</span></div></div>',
         ticks=["Teeth checked first, gums protected", "Sensitivity kept low", "Supervised by a dentist, not a kiosk"],
         middle=shade_section("Claim my 50% off"),
         why_eyebrow="Why at the dentist", why_h2="Safer and faster <em>than strips</em>",
         reasons=[("shield", "Checked first", "We make sure there are no cavities or gum problems before we whiten."),
                  ("spark", "Professional gel", "Stronger than store kits, applied safely with your gums protected."),
                  ("heart", "Comfort planned", "GLO is designed to keep sensitivity low. We adjust if needed.")],
         faq_h2="Before you <em>book</em>",
         faqs=[("Is the 50% off real?", "Yes. GLO whitening is half the regular fee until December 31, 2026, for new and existing patients."),
               ("Will it hurt or make my teeth sensitive?", "Whitening doesn't hurt. Some people feel mild sensitivity for a day or two, and GLO is designed to keep that low."),
               ("How white will my teeth get?", "Most people see several shades lighter after one visit. We note your starting shade so you can see the change."),
               ("Can I use my insurance?", "Whitening is cosmetic, so insurance usually doesn't cover it. That's why the 50% off matters."),
               ("Do I need to be a Fernwood patient?", "No. New patients are welcome. We check your teeth first to make sure whitening is safe for you.")],
         terms="Offer ends December 31, 2026. New and existing patients, one treatment per patient, not combined with other offers. Crowns and fillings don't whiten. Not recommended during pregnancy.",
         band_eyebrow="Offer ends December 31", band_h2="Claim your <em>50% off</em>", band_text="Two quick details and we text you a time."),

    dict(slug="new-patient-welcome-mississauga", key="new-patient", img="hero-photo-r.jpg", cta="Find me a time",
         title="New Patients Welcome | Family Dentist Mississauga | Fernwood",
         desc="Looking for a family dentist in Mississauga? Fernwood Family Dentistry at Glen Erin & Dundas welcomes new patients of all ages. Direct billing and CDCP.",
         eyebrow="New patients welcome · Mississauga", h1="Looking for a family dentist <em>in Mississauga?</em>",
         lead="Fernwood Family Dentistry, formerly Dr. Shier Dentistry, has cared for Erin Mills families for 40 years. Friendly, unhurried and easy to book.",
         form=leadform("mn", "Request your first visit", "Two quick details and we text you the next openings.", "Find me a time",
                       WHO.replace("gf-who", "mn-who"), "new-patient"),
         ticks=["Direct billing to most insurance, and CDCP", LATE, "Back-to-back visits for the whole family"],
         middle=STEPS_IMG,
         why_eyebrow="Why families choose Fernwood", why_h2="Care that fits <em>real life</em>",
         reasons=[("users", "The whole family", "Toddlers to grandparents, booked back to back so you make one trip."),
                  ("clock", "Evenings too", f"Open late {LATE_DAY}s until {LATE_CLOSE}, so nobody misses school or work."),
                  ("card", "No paperwork", "We bill most insurance directly and accept CDCP. You only pay your share."),
                  ("heart", "No judgement", "Nervous, or overdue for a visit? We go gently and start where you are."),
                  ("info", "Costs up front", "We explain what we see and what it costs before anything starts."),
                  ("pin", "Easy to find", "Glen Erin Dr &amp; Dundas St W in Erin Mills, Mississauga.")],
         faq_h2="Before your <em>first visit</em>",
         faqs=[("Are you accepting new patients?", "Yes, all ages. Leave your number and we text you the next openings."),
               ("Do you accept CDCP?", "Yes. We accept the Canadian Dental Care Plan and bill most private insurance directly."),
               ("What happens at the first visit?", "A full exam, a gentle cleaning and X-rays if needed, then we explain what we see and any costs. About an hour."),
               ("Do you see kids?", "Yes, from their first tooth. We keep visits short, calm and fun."),
               ("I'm nervous about the dentist. Can you help?", "Many of our patients are. Tell us, and we go slowly, explain each step and stop whenever you need.")],
         band_eyebrow="New patients welcome", band_h2="Request your <em>first visit</em>", band_text="Two quick details and we text you the next openings."),

    dict(slug="dental-implants-consultation-mississauga", key="implants", img="fw-consult-r.jpg", cta="Free consultation",
         title="Dental Implants Mississauga | Free Consultation | Fernwood",
         desc="Missing a tooth? Request a free dental implant consultation at Fernwood Family Dentistry in Mississauga.",
         eyebrow="New at Fernwood · Mississauga", h1="Missing a tooth? <em>Smile and eat with confidence again.</em>",
         lead="Dental implants are now placed and restored at Fernwood Family Dentistry, Glen Erin &amp; Dundas. Start with a free consultation.",
         form=implant_quiz(),
         ticks=["Free consultation with 3D imaging and a written plan", "A team you know, from consultation to crown", "Monthly payment plans, on approval"],
         middle=IMPLANT_TABLE + ('<section class="sec white"><div class="w split"><div class="stack"><span class="eyebrow">How it works</span><h2>Four steps, <em>at your pace</em></h2><ol class="nsteps">'
                                 '<li><span><b>Free consultation</b><p>Exam, 3D imaging, a written plan and the cost.</p></span></li><li><span><b>Implant placed</b><p>Under local freezing.</p></span></li>'
                                 '<li><span><b>Healing</b><p>3 to 6 months. A temporary tooth can fill the gap.</p></span></li><li><span><b>Your new tooth</b><p>A custom crown, matched to your smile.</p></span></li></ol>'
                                 '<div class="btns"><a class="btn go" href="#form" data-cta="lead" data-loc="m-steps">Request my free consultation</a></div></div>'
                                 + vcard("v-implant", "Options, explained", "Dr. Pedro, Fernwood") + '</div></section>'),
         why_eyebrow="Why at Fernwood", why_h2="A team you know, <em>start to finish</em>",
         reasons=[("tooth", "Placed and restored here", "No referrals across town. The same team from consultation to crown."),
                  ("info", "Clear plan and cost", "A written plan and cost at your free consultation, before you decide."),
                  ("card", "Payment plans", "Monthly payment plans on approval, and we check what your insurance covers.")],
         faq_h2="Before you <em>book</em>",
         faqs=[("How much do implants cost?", "It depends on how many teeth and your bone. Your free consultation includes a written plan and cost, with monthly payment plans on approval."),
               ("Does it hurt?", "The implant is placed under local freezing. Most people say it's easier than having a tooth out."),
               ("How long does it take?", "Usually 3 to 6 months from implant to final crown. A temporary tooth can fill the gap meanwhile."),
               ("Am I too old for implants?", "Age is rarely the issue. Bone and gum health matter more, and we check both with 3D imaging."),
               ("What happens at the free consultation?", "An exam, 3D imaging, your options explained, and a written plan and cost. No pressure to decide that day.")],
         band_eyebrow="Missing a tooth?", band_h2="Request your <em>free consultation</em>", band_text="Three taps, then we text you a time."),
]


# ---------------------------------------------------------------- thank-you pages

def thanks(channel, msgs):
    js = ('<script>(function(){var k=location.hash.slice(1),M=' + json.dumps(msgs) + ',m=M[k]||M._,n="";try{n=sessionStorage.getItem("fw5-name")||""}catch(x){}'
          'document.getElementById("ty-h").textContent=m[0]+(n?", "+n:"")+"!";document.getElementById("ty-p").textContent=m[1];'
          'if(window.dataLayer)dataLayer.push({event:"lead_thanks",form:k,channel:"' + channel + '"});'
          '/* Live site: fire the conversion here. Meta: fbq("track","Lead"). Google Ads: gtag("event","conversion",{send_to:"AW-XXXX/XXXX"}). */})();</script>')
    body = (f'<section class="sec"><div class="w stack center" style="max-width:720px"><span class="ic" style="width:80px;height:80px;border-radius:50%;background:var(--fern)">{ic("check")}</span>'
            f'<h1 id="ty-h" style="font-size:44px">Thank you!</h1><p class="lead" id="ty-p">We will text you shortly.</p>'
            f'<div class="card pad" style="text-align:left;width:100%"><b>What happens next</b><ol class="nsteps" style="margin-top:8px">'
            f'<li><span><b>A text in minutes</b><p>From Fernwood Family Dentistry, to the number you gave us, during open hours.</p></span></li>'
            f'<li><span><b>Pick your time</b><p>Reply to the text, or call us if that\'s easier.</p></span></li>'
            f'<li><span><b>See you at Glen Erin &amp; Dundas</b><p>{ADDR}. Bring your insurance card or CDCP details.</p></span></li></ol></div>'
            f'<div class="btns">{call("thanks")}<a class="btn line" href="{C["maps"]}" target="_blank" rel="noopener" data-cta="directions" data-loc="thanks">{ic("pin")}Directions</a></div></div></section>')
    return wrap("Thank You | Fernwood Family Dentistry", "Thank you for contacting Fernwood Family Dentistry.", body, "Call now", channel, True).replace("</body>", js + "</body>")


G_THANKS = {"emergency": ["We got your request", f"We're texting you the first opening now. In a lot of pain? Call {TEL} and we'll fit you in."],
            "family": ["Welcome to Fernwood", "We're texting you the next openings for your family, booked back to back."],
            "checkup": ["Your checkup request is in", "We're texting you the next openings. We bill your insurance directly."],
            "implants": ["Your free consultation request is in", "We're texting you a time for your consultation with 3D imaging and a written plan."],
            "whitening": ["Your 50% off is saved", "We're texting you a time for your GLO whitening."],
            "_": ["Thank you", "We're texting you shortly."]}
M_THANKS = {"whitening": G_THANKS["whitening"], "implants": G_THANKS["implants"],
            "new-patient": ["Welcome to Fernwood", "We're texting you the next openings for your first visit."], "_": G_THANKS["_"]}


# ---------------------------------------------------------------- all pages, for build.py

def all_campaign_pages():
    pages = {"g-" + p["slug"] + ".html": google_page(p) for p in GOOGLE}
    pages["g-thank-you.html"] = thanks("google", G_THANKS)
    pages.update({"m-" + p["slug"] + ".html": meta_page(p) for p in META})
    pages["m-thank-you.html"] = thanks("meta", M_THANKS)
    return pages
