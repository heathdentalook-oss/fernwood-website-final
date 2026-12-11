from common import *
from pages_services import SYMS, vcard

AD_CSS = '''<style>
.adhead{background:#fff;border-bottom:1px solid var(--line);position:sticky;top:0;z-index:20}
.adhead .w{display:flex;align-items:center;gap:14px;padding-block:10px}
.adhead .brand{pointer-events:none}
.adhead .tel{margin-left:auto;font-weight:800;color:var(--navy);text-decoration:none;display:inline-flex;gap:8px;align-items:center;font-size:17px}
.adhead .tel svg{width:20px;height:20px;color:var(--fern)}
.adhero{position:relative;background:var(--navy);color:#fff;overflow:hidden}
.adhero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.adhero::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(11,36,80,.89),rgba(11,36,80,.69) 55%,rgba(11,36,80,.34))}
.adhero.red::after{background:linear-gradient(90deg,rgba(84,26,16,.89),rgba(84,26,16,.74) 55%,rgba(84,26,16,.39))}
.adhero .w{position:relative;z-index:1;display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center;padding-block:56px 64px}
.adhero .w>*{min-width:0}
.adhero p{color:#E4EAF5}.adhero .eyebrow{color:var(--mint)}.adhero h1 em{color:#FFC94D}
.adhero .ticks{list-style:none;padding:0;display:grid;gap:8px;font-weight:600}
.adhero .ticks li{display:flex;gap:10px}.adhero .ticks li::before{content:"✓";color:var(--mint);font-weight:800}
.adform{background:#fff;color:var(--navy);border-radius:22px;padding:24px;display:grid;gap:12px;box-shadow:0 20px 50px rgba(0,0,0,.25)}
.adform h2{font-size:28px!important}
.adform label{font-size:15px;font-weight:600;display:grid;gap:5px}
.adform input,.adform select{font:inherit;font-size:17px;padding:12px 14px;border:1px solid #B9C0CC;border-radius:12px;min-height:52px;color:var(--navy);background:#fff}
.adform .fine{font-size:13px;color:var(--muted)}
.trust{background:#fff;border-bottom:1px solid var(--line)}
.trust .w{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;padding-block:18px;text-align:center}
.trust b{display:block;font-family:var(--serif);font-weight:400;font-size:26px;line-height:1.1}
.trust span{font-size:14px;color:var(--muted)}
.adbar{display:none;position:sticky;bottom:0;z-index:15;background:#fff;border-top:1px solid var(--line);padding:10px 12px calc(10px + env(safe-area-inset-bottom,0px));gap:8px}
.adbar .btn{flex:1;min-height:52px;padding:8px 6px;box-shadow:none;font-size:16px}
.adfoot{background:var(--navy);color:#C9D3E6;font-size:14px;padding-block:22px 90px;border-radius:0 0 14px 14px}
.adfoot .w{display:flex;flex-wrap:wrap;gap:8px 20px;justify-content:space-between}
.adfoot a{color:#fff}
.qz{display:grid;gap:14px}
.qz fieldset{border:0;padding:0;margin:0;display:grid;gap:8px}
.qz legend{font-weight:700;margin-bottom:6px}
.qz .chips label{cursor:pointer}
.qz input[type=radio]{accent-color:var(--orange);margin-right:6px}
.stepdots{display:flex;gap:6px}.stepdots span{width:28px;height:5px;border-radius:9px;background:var(--line)}.stepdots span.on{background:var(--orange)}
.adhero.red{background:#5A1F14}
@container site (min-width:1000px){.adhero>img.face{left:auto;right:0;top:0;width:50%;height:360px;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 30%),linear-gradient(0deg,transparent 0,#000 28%);-webkit-mask-composite:source-in;mask-image:linear-gradient(90deg,transparent 0,#000 30%),linear-gradient(0deg,transparent 0,#000 28%);mask-composite:intersect}.adhero::after{background:linear-gradient(90deg,rgba(11,36,80,.89) 0%,rgba(11,36,80,.72) 45%,rgba(11,36,80,.3) 70%,rgba(11,36,80,.2) 100%)}.adhero.red::after{background:linear-gradient(90deg,rgba(84,26,16,.89) 0%,rgba(84,26,16,.74) 45%,rgba(84,26,16,.34) 70%,rgba(84,26,16,.24) 100%)}.adhero:not(.mhero) .w>:last-child{align-self:start;margin-top:236px}.mhero .adform{margin-top:236px}.mhero .w{grid-template-rows:auto 1fr}.adhero .w{align-items:start}}
@container site (max-width:900px){.adhero .w{grid-template-columns:1fr}.trust .w{grid-template-columns:1fr 1fr}}
@container site (max-width:620px){.adhead .w{gap:8px}.adhead .tel{font-size:15px;gap:5px;white-space:nowrap;flex:none}.adhead .tel svg{width:17px;height:17px}.adhead .w{display:grid;grid-template-columns:auto auto;justify-content:space-between;align-items:center;gap:6px 10px}.adhead .brand{grid-column:1/3}.adhead .tel{margin-left:0;justify-self:start}.adhead .btn{display:inline-flex;justify-self:end;white-space:nowrap}.adbar{display:flex}.adhero .w{padding-block:36px 40px}}

@container site (max-width:999px){.adhero>img{position:relative;inset:auto;display:block;width:100%;height:250px;object-fit:cover}.adhero::after{background:linear-gradient(180deg,rgba(11,36,80,0) 0,rgba(11,36,80,0) 160px,var(--navy) 250px)}.adhero.red::after{background:linear-gradient(180deg,rgba(90,31,20,0) 0,rgba(90,31,20,0) 160px,#5A1F14 250px)}.adhero .w{padding-top:4px}}
@container site (max-width:620px){.adhero>img{height:200px}.adhero::after{background:linear-gradient(180deg,rgba(11,36,80,0) 0,rgba(11,36,80,0) 120px,var(--navy) 200px)}.adhero.red::after{background:linear-gradient(180deg,rgba(90,31,20,0) 0,rgba(90,31,20,0) 120px,#5A1F14 200px)}.adhero .w{padding-top:4px}}
@container site (max-width:420px){.adhead .w{padding-inline:14px}.adhead .tel{font-size:15px;gap:6px}.adhead .tel svg{width:19px;height:19px}.adhead .btn{padding:8px 14px;font-size:14.5px}}
@container site (max-width:385px){.adhead .tel{font-size:14px;gap:5px}.adhead .tel svg{width:18px;height:18px}.adhead .btn{padding:8px 10px;font-size:13.5px}}@container site (max-width:350px){.adhead .w{padding-inline:10px;column-gap:6px}.adhead .tel{font-size:13.5px}.adhead .tel svg{width:17px;height:17px}.adhead .btn{padding:8px 9px;font-size:13px}}
/* phones: the sticky bar at the bottom holds Call and the main button, so the header is just the logo (Marwan, 10 Dec) */
@container site (max-width:620px){.adhead .w>.tel,.adhead .w>.btn{display:none}}
.trust a{color:inherit;text-decoration:none;border-radius:12px}.trust a:hover b,.trust a:focus-visible b{text-decoration:underline}
.stl{display:block;text-decoration:none;color:inherit}.stl:hover .status{text-decoration:underline}#visit{scroll-margin-top:80px}
</style>'''

def adhead(cta, cta_href="#form", call_first=False):
    btn = f'<a class="btn go sm" href="tel:{C["telh"]}" data-cta="call" data-loc="ad-head">{ic("phone")}Call now</a>' if call_first else f'<a class="btn go sm" href="{cta_href}" data-cta="lead" data-loc="ad-head">{e(cta)}</a>'
    return (f'<header class="adhead"><div class="w"><span class="brand"><img class="mark" src="media/fw-logo.png" alt="" width="64" height="52" style="height:52px"><span><b>Fernwood Family<br>Dentistry</b></span></span>'
            f'<a class="tel" href="tel:{C["telh"]}" data-cta="call" data-loc="ad-head">{ic("phone")}<span>{C["tel"]}</span></a>{btn}</div></header>')

def adbar(cta, call_first=False):
    if call_first:
        return f'<div class="adbar"><a class="btn go" href="tel:{C["telh"]}" data-cta="call" data-loc="ad-bar">{ic("phone")}Call now</a><button class="btn line" data-contact="text" data-loc="ad-bar">{ic("msg")}Text us</button></div>'
    return f'<div class="adbar"><a class="btn line" href="tel:{C["telh"]}" data-cta="call" data-loc="ad-bar">{ic("phone")}Call</a><a class="btn go" href="#form" data-cta="lead" data-loc="ad-bar">{e(cta)}</a></div>'

def adfoot():
    return (f'<footer class="adfoot"><div class="w"><span>Fernwood Family Dentistry · {e(C["street"])}, {C["city"]}, {C["prov"]} {C["postal"]} · {C["tel"]}</span>'
            f'<span><a href="privacy.html">Privacy</a> · <a href="terms.html">Terms</a> · © 2026</span></div></footer>')

def trust():
    nt = 'target="_blank" rel="noopener"'
    return ('<div class="trust"><div class="w"><div><b>40 years</b><span>at Glen Erin &amp; Dundas</span></div>'
            f'<a href="{C["reviews"]}" {nt} data-cta="reviews" data-loc="trust"><b>{C["rating"]} ★</b><span>Google rating ↗</span></a>'
            f'<a href="insurance.html" {nt} data-cta="insurance" data-loc="trust"><b>Direct billing</b><span>to most insurance ↗</span></a>'
            f'<a href="cdcp.html" {nt} data-cta="cdcp" data-loc="trust"><b>CDCP</b><span>accepted ↗</span></a></div></div>')

def ad_steps(items):
    """The three first-visit steps, each a link like on the website: request here, insurance and the new patient guide in a new tab."""
    nt = ' target="_blank" rel="noopener"'
    links = [("#form", "", "Request a time"), ("insurance.html", nt, "Insurance and CDCP"), ("new-patients.html", nt, "New patient guide")]
    return "".join(f'<li><a href="{h}"{x} data-cta="step" data-loc="ad-steps"><span class="pic"><img class="ph" src="media/{i}" alt="" loading="lazy"></span>'
                   f'<span class="txt"><b>{t}</b><p>{d}</p><span class="go2">{g} →</span></span></a></li>' for (i, t, d), (h, x, g) in zip(items, links))


def leadform(fid, title, sub, button, extra_field, thanks):
    return (f'<form class="adform" id="form" data-lead="{fid}" data-thanks="{thanks}" novalidate><h2>{title}</h2><p class="muted" style="font-size:15px">{sub}</p>'
            f'<label>First name<input id="{fid}-name" autocomplete="given-name" required></label><label>Mobile number<input id="{fid}-tel" type="tel" inputmode="tel" autocomplete="tel" required></label>{extra_field}'
            f'<button class="btn go" type="submit">{e(button)}</button><p class="fine">We text you back in minutes. No spam.</p><p class="fine">' + SMS_CONSENT + '</p></form>')

LEAD_JS = '''<script>document.querySelectorAll('form[data-lead]').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();const n=(f.querySelector('input')||{}).value||'';if(window.dataLayer)dataLayer.push({event:'lead_submit',form:f.dataset.lead});location.href='ad-thanks.html#'+f.dataset.thanks;try{sessionStorage.setItem('fw5-name',n)}catch(x){}}));</script>'''

def adpage(title, desc, body, cta, call_first=False):
    full = adhead(cta, call_first=call_first) + body + adfoot() + adbar(cta, call_first)
    return page(title, desc, full, "ads", "", None, chrome=False, extra_head=AD_CSS).replace('</body>', LEAD_JS + '</body>')

def ad_emergency():
    sel = '<label>What\'s wrong?<select id="ae-what"><option>Toothache</option><option>Broken or chipped tooth</option><option>Swelling</option><option>Knocked-out tooth</option><option>Lost filling or crown</option><option>Something else</option></select></label>'
    form_ae = leadform("ae", "Can't talk right now?", "Leave your number and we'll text you the first opening.", "Text me the first opening", sel, "emergency")
    body = (f'<section class="adhero red"><img src="media/fw-consult-r.jpg" class="face" style="object-position:50% 22%" alt="" fetchpriority="high"><div class="w"><div class="stack">'
            f'<span class="eyebrow" style="color:#FFB4A2">Emergency dentist · Mississauga</span><h1>Tooth pain? <em>Get seen today.</em></h1>'
            f'<p class="lead">Same-day emergency visits at Glen Erin &amp; Dundas whenever we can. New patients welcome.</p>'
            f'<p class="status" data-status style="color:#fff">Open hours</p>'
            f'<ul class="ticks"><li>Call now and we tell you what to do until you get here</li><li>Pain relief first, then a clear plan and price</li><li>We bill your insurance or CDCP directly</li></ul>'
            f'<div class="btns"><a class="btn go" href="tel:{C["telh"]}" data-cta="call" data-loc="ad-hero">{ic("phone")}Call {C["tel"]}</a><button class="btn glass" data-contact="text" data-loc="ad-hero">{ic("msg")}Text us</button></div></div>'
            f'{form_ae}</div></section>')
    body += trust()
    tips = "".join(f'<div class="card pad"><span class="urg {"now" if u == "now" else "today" if u == "today" else "soon"}">{e(h)}</span><h3>{e(t)}</h3><p>{e(tp[0])} {e(tp[-1])}</p></div>' for k, t, u, h, tp in SYMS[:3])
    body += (f'<section class="sec"><div class="w stack"><span class="eyebrow">Right now</span><h2>What to do <em>until you get here</em></h2><div class="grid">{tips}</div>'
             f'<div class="callout red">{ic("alert")}<div><b>Go to the hospital or call 911</b>if swelling affects your breathing or swallowing, or bleeding is heavy and won\'t stop.</div></div></div></section>')
    body += (f'<section class="sec white"><div class="w split"><div class="stack"><span class="eyebrow">When you call</span><h2>Seen today, <em>treated gently</em></h2>'
             f'<ol class="nsteps"><li><span><b>Call or text</b><p>Tell us what happened. We hold emergency time every day.</p></span></li><li><span><b>Come in</b><p>Same day whenever we can, and {LATE_DAY} evenings until {LATE_CLOSE}.</p></span></li><li><span><b>Relief and a plan</b><p>We treat the pain, then explain options and costs.</p></span></li></ol>'
             f'<div class="btns"><a class="btn go" href="tel:{C["telh"]}" data-cta="call" data-loc="ad-steps">{ic("phone")}Call {C["tel"]}</a></div></div>{vcard("v-emerg", "Dr. Pedro", "20+ years of experience")}</div></section>')
    fq = [("Do you take new patients for emergencies?", "Yes, you don't need to be a patient already."), ("How much will it cost?", "We explain the cost before treatment and bill your insurance or CDCP directly."), ("Where are you?", f"{C['street']}, at Glen Erin and Dundas in Mississauga.")]
    body += f'<section class="sec"><div class="w split top"><div class="stack"><span class="eyebrow">Questions</span><h2>Before <em>you call</em></h2></div>{faq(fq)}</div></section>'
    return adpage("Emergency Dentist Mississauga | Same-Day | Fernwood", "Same-day emergency dentist in Mississauga. Call " + C["tel"] + ".", body, "Call now", call_first=True)

def ad_whitening():
    sel = '<label>Best day for you<select id="aw-day"><option>Monday</option><option>' + LATE_DAY + ' evening</option><option>Wednesday</option><option>Friday</option><option>Any day</option></select></label>'
    form_aw = leadform("aw", "Claim your 50% off", "Two quick details and we'll text you a time.", "Claim my 50% off", sel, "whitening")
    body = (f'<section class="adhero"><img src="media/fw-talk-r.jpg" class="face" style="object-position:50% 22%" alt="" fetchpriority="high"><div class="w"><div class="stack">'
            f'<span class="eyebrow" style="color:#FFC94D">Holiday offer · ends Dec 31</span><h1><em>50% off</em> professional teeth whitening</h1>'
            f'<p class="lead">GLO whitening at Fernwood Family Dentistry in Mississauga. Brighter in one visit, safely supervised by a dentist.</p>'
            f'<div class="count" data-until="2026-12-31T23:59:00-05:00" aria-label="Time left"><div><b>--</b><span>days</span></div><div><b>--</b><span>hours</span></div><div><b>--</b><span>min</span></div></div>'
            f'<ul class="ticks"><li>One visit, about an hour, plus a take-home kit</li><li>Gums protected, sensitivity managed</li><li>Teeth checked first, so it\'s safe</li></ul></div>'
            f'{form_aw}</div></section>')
    body += trust()
    cols = ['#D9C08A', '#DEC796', '#E2CEA2', '#E6D4AE', '#EADBBA', '#EEE1C6', '#F1E7D1', '#F4ECDB', '#F7F1E6', '#FAF6EF']
    tooth = '<svg viewBox="0 0 90 110" aria-hidden="true"><path id="tooth-fill" fill="#D9C08A" stroke="#C9B48A" stroke-width="2" d="M45 12C33 2 12 2 8 20c-4 17 4 32 8 44 4 13 4 40 14 40 9 0 7-28 15-28s6 28 15 28c10 0 10-27 14-40 4-12 12-27 8-44C78 2 57 2 45 12z"/></svg>'
    body += (f'<section class="sec"><div class="w split"><div class="stack"><span class="eyebrow">See the difference</span><h2>Shade by shade, <em>brighter</em></h2><p>Coffee, tea and time leave stains brushing can\'t reach. Professional gel lifts them from inside the enamel.</p>'
             f'<div class="btns"><a class="btn go" href="#form" data-cta="lead" data-loc="ad-shade">Claim my 50% off</a></div></div>'
             f'<div class="shade"><div class="tooth">{tooth}<div class="stack s12"><b id="shade-label" aria-live="polite">Before: natural shade</b><p style="font-size:15px">Illustration only. Results vary.</p></div></div>'
             f'<div class="bar" aria-hidden="true">' + "".join(f'<span style="background:{c}"></span>' for c in cols) + '</div><label for="shade-range" style="font-weight:600;font-size:15px">Shades lighter</label><input id="shade-range" type="range" min="0" max="9" value="0"></div></div></section>')
    body += (f'<section class="sec white"><div class="w stack center"><span class="eyebrow">Why at the dentist</span><h2>Safer and faster <em>than strips</em></h2><div class="grid" style="width:100%;text-align:left">' +
             "".join(f'<div class="card pad"><span class="ic">{ic(i)}</span><h3>{t}</h3><p>{d}</p></div>' for i, t, d in [("shield", "Checked first", "We make sure there are no cavities or gum problems before we whiten."),
                     ("spark", "Professional gel", "Stronger than store kits, applied safely with your gums protected."), ("heart", "Comfort planned", "GLO is designed to keep sensitivity low. We adjust if needed.")]) +
             f'</div><div class="btns"><a class="btn go" href="#form" data-cta="lead" data-loc="ad-why">Claim my 50% off</a></div><p class="muted" style="font-size:14px">Offer ends December 31, 2026. New and existing patients, one treatment per patient, not combined with other offers. Crowns and fillings don\'t whiten. Not recommended during pregnancy. {note("Drafted from best-practice whitening offers: in-chair GLO plus take-home kit, one per patient. Clinic to confirm before launch.")}</p></div></section>')
    return adpage("50% Off Teeth Whitening Mississauga | GLO | Fernwood", "50% off professional GLO teeth whitening in Mississauga until December 31.", body, "Claim 50% off")

def ad_implants():
    q = [("How many teeth are missing?", [("One", 2), ("A few", 2), ("Most or all", 1)]), ("How long ago?", [("Under a year", 2), ("1 to 5 years", 1), ("Over 5 years", 1)]), ("What matters most?", [("Looks natural", 2), ("Eating comfortably", 2), ("Cost", 1)])]
    quiz = ('<form class="adform qz" id="form" data-thanks="implants" data-lead="ai" novalidate><div class="stepdots"><span class="on"></span><span class="on"></span><span></span></div><h2>Is an implant right for you?</h2><p class="muted" style="font-size:15px">Three taps, then book a consultation.</p>'
            + "".join(f'<fieldset><legend>{t}</legend><div class="chips">' + "".join(f'<label class="chip"><input type="radio" name="ai{n}" value="{v}">{o}</label>' for o, v in opts) + '</div></fieldset>' for n, (t, opts) in enumerate(q)) +
            '<label>First name<input id="ai-name" autocomplete="given-name" required></label><label>Mobile number<input id="ai-tel" type="tel" inputmode="tel" autocomplete="tel" required></label>'
            '<button class="btn go" type="submit">Request my free consultation</button><p class="fine">We text you to find a time. No spam.</p><p class="fine">' + SMS_CONSENT + '</p></form>')
    body = (f'<section class="adhero"><img src="media/fw-consult-r.jpg" class="face" style="object-position:50% 22%" alt="" fetchpriority="high"><div class="w"><div class="stack">'
            f'<span class="eyebrow">New at Fernwood · Mississauga</span><h1>Missing a tooth? <em>Implants are here.</em></h1>'
            f'<p class="lead">A fixed tooth that looks, feels and chews like your own. Now offered at Fernwood Family Dentistry, Glen Erin &amp; Dundas.</p>'
            f'<ul class="ticks"><li>Free consultation with 3D imaging and a written plan</li><li>Placed and restored here, by a team you know</li><li>Monthly payment plans, on approval</li></ul>'
            f'{note("Drafted from best-practice implant pages: free consult, placed here, payment plans. Clinic to confirm before launch.")}</div>{quiz}</div></section>')
    body += trust()
    body += (f'<section class="sec"><div class="w stack"><span class="eyebrow">Why implants</span><h2>The closest thing <em>to a natural tooth</em></h2><div class="table-wrap"><table class="cmp"><thead><tr><th scope="col"></th><th scope="col" class="hl">Implant</th><th scope="col">Bridge</th><th scope="col">Denture</th></tr></thead><tbody>'
             f'<tr><th scope="row">Feels like</th><td class="hl">Your own tooth</td><td>Fixed</td><td>Removable</td></tr><tr><th scope="row">Other teeth</th><td class="hl">Untouched</td><td>Shaped for crowns</td><td>Clasps rest on them</td></tr>'
             f'<tr><th scope="row">Jawbone</th><td class="hl">Helps keep it</td><td>Can shrink</td><td>Can shrink</td></tr></tbody></table></div>'
             f'<div class="btns"><a class="btn go" href="#form" data-cta="lead" data-loc="ad-cmp">Take the 3-tap check</a></div></div></section>')
    body += (f'<section class="sec white"><div class="w split"><div class="stack"><span class="eyebrow">How it works</span><h2>Four steps, <em>at your pace</em></h2><ol class="nsteps"><li><span><b>Consultation</b><p>Exam, 3D imaging, written plan and cost.</p></span></li><li><span><b>Implant placed</b><p>Under local freezing.</p></span></li><li><span><b>Healing</b><p>3 to 6 months. A temporary tooth can fill the gap.</p></span></li><li><span><b>Your new tooth</b><p>A custom crown, matched to your smile.</p></span></li></ol>'
             f'<div class="btns"><a class="btn go" href="#form" data-cta="lead" data-loc="ad-steps">Request my consultation</a></div></div>{vcard("v-implant", "Options, explained", "Dr. Pedro, Fernwood")}</div></section>')
    return adpage("Dental Implants Mississauga | Now at Fernwood", "Dental implants now at Fernwood Family Dentistry in Mississauga. Request a consultation.", body, "Request a consultation")

def ad_newpatients():
    sel = '<label>Who is the visit for?<select id="an-who"><option>Just me</option><option>Me and my kids</option><option>My whole family</option><option>My child</option></select></label>'
    body = (f'<section class="adhero"><img src="media/duo.jpg" class="face" style="object-position:50% 22%" alt="" fetchpriority="high"><div class="w"><div class="stack">'
            f'<span class="eyebrow">New patients welcome · Mississauga</span><h1>Your family\'s new dentist <em>at Glen Erin &amp; Dundas</em></h1>'
            f'<p class="lead">40 years caring for Erin Mills families. Friendly, unhurried and easy to book.</p>'
            f'<ul class="ticks"><li>Direct billing to most insurance, and CDCP accepted</li><li>Open late {LATE_DAY}s until {LATE_CLOSE}</li><li>Back-to-back visits for the whole family</li></ul></div>'
            f'{leadform("an", "Request your first visit", "We text you the next openings.", "Find me a time", sel, "new-patient")}</div></section>')
    body += trust()
    body += (f'<section class="sec"><div class="w stack center"><span class="eyebrow">Your first visit</span><h2>Easy, <em>from hello</em></h2><ol class="steps" style="width:100%;text-align:left">' +
             ad_steps([("fw-phone.jpg", "Request in a minute", "Pick a time and we confirm by text."), ("fw-waiting.jpg", "Bring your card", "Insurance or CDCP details. We do the paperwork."), ("fw-talk.jpg", "A clear plan", "We explain what we see and the cost before anything starts.")]) +
             f'</ol><div class="btns"><a class="btn go" href="#form" data-cta="lead" data-loc="ad-steps">Find me a time</a></div></div></section>')
    body += (f'<section class="sec white"><div class="w split"><div class="collage" style="padding:0"><div class="a" style="width:100%"><span class="vidtag">Inside Fernwood</span><video muted loop playsinline preload="none" poster="media/v-rooms.jpg" class="ph"><source src="media/v-rooms.mp4" type="video/mp4"></video></div></div>'
             f'<div class="stack"><span class="eyebrow">Formerly Dr. Shier Dentistry</span><h2>Same address, same care, <em>a new name</em></h2><p>Bright rooms, a friendly team and Dr. Pedro, with more than 20 years of experience.</p><div class="btns"><a class="btn go" href="#form" data-cta="lead" data-loc="ad-about">Find me a time</a></div></div></div></section>')
    return adpage("New Patients Welcome | Dentist Mississauga | Fernwood", "New patients welcome at Fernwood Family Dentistry, Glen Erin & Dundas, Mississauga. Direct billing and CDCP.", body, "Find me a time")

def ad_thanks():
    js = '''<script>(function(){const k=location.hash.slice(1);const M={emergency:['We got your request','We are texting you the first opening now. If you are in a lot of pain, call us and we will fit you in.'],whitening:['Your 50% off is saved','We will text you in a few minutes to pick your whitening time.'],implants:['Thanks, we got your answers','We will text you to book your implant consultation.'],'new-patient':['Welcome to Fernwood','We will text you the next openings for your first visit.']};const m=M[k]||['Thank you','We will text you shortly.'];let n='';try{n=sessionStorage.getItem('fw5-name')||''}catch(e){}document.getElementById('ty-h').textContent=m[0]+(n?', '+n:'')+'!';document.getElementById('ty-p').textContent=m[1];
/* Meta Pixel and Google Ads conversions fire here on the live site: fbq('track','Lead'); gtag('event','conversion',{send_to:'AW-XXXX/XXXX'}); */})();</script>'''
    body = (f'<section class="sec"><div class="w stack center" style="max-width:720px"><span class="ic" style="width:80px;height:80px;border-radius:50%;background:var(--fern)"><svg viewBox="0 0 24 24" style="stroke:#fff;width:40px;height:40px" fill="none" stroke-width="2.5" stroke-linecap="round"><path d="m5 12 5 5 9-10"/></svg></span>'
            f'<h1 id="ty-h" style="font-size:44px">Thank you!</h1><p class="lead" id="ty-p">We will text you shortly.</p>'
            f'<div class="card pad" style="text-align:left;width:100%"><b>What happens next</b><ol class="nsteps" style="margin-top:8px"><li><span><b>A text in minutes</b><p>From Fernwood Family Dentistry, to the number you gave us.</p></span></li><li><span><b>Pick your time</b><p>Reply to the text or tap the link to choose.</p></span></li><li><span><b>Reminder before your visit</b><p>Two days before, with directions.</p></span></li></ol></div>'
            f'<div class="btns"><a class="btn go" href="tel:{C["telh"]}" data-cta="call" data-loc="thanks">{ic("phone")}Call {C["tel"]}</a><a class="btn line" href="{C["maps"]}" target="_blank" rel="noopener">{ic("pin")}Directions</a></div>'
            f'{note("Thank-you page so Meta and Google can count the Lead, as Muhannad noted for GHL forms")}</div></section>')
    return adpage("Thank You | Fernwood Family Dentistry", "Thank you for contacting Fernwood Family Dentistry.", body, "Call").replace('</body>', js + '</body>')
