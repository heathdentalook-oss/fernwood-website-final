# Fernwood v5 content. Facts come from the clinic details already used on the draft, Christine's marketing priorities
# sheet (26 Nov 2026), Muhannad's promo list (26 Nov 2026) and the current fernwoodfamilydentistry.ca page list.
CLINIC = dict(
    name="Fernwood Family Dentistry", formerly="Formerly Dr. Shier Dentistry",
    street="3095 Glen Erin Dr #12", city="Mississauga", prov="ON", postal="L5L 1J3", area="Glen Erin & Dundas, Erin Mills",
    tel="(905) 828-1411", telh="+19058281411",   # The clinic's number, from Christine on Slack, 9 Dec 2026. (Until then the site used (289) 814-4653 from the Google Business Profile.)
    email="info@fernwoodfamilydentistry.ca",
    facebook="https://www.facebook.com/FernwoodFamilyDentistry/", instagram="https://www.instagram.com/fernwoodfamilydentistry/",
    # Google Business Profile, found 27 Nov 2026: place ID ChIJ_R4QQ79DK4gRj5T0OnuYDhY (CID 1589375373545870479)
    maps="https://www.google.com/maps/search/?api=1&query=Fernwood+Family+Dentistry&query_place_id=ChIJ_R4QQ79DK4gRj5T0OnuYDhY",
    reviews="https://www.google.com/maps/search/?api=1&query=Fernwood+Family+Dentistry&query_place_id=ChIJ_R4QQ79DK4gRj5T0OnuYDhY",
    writereview="https://search.google.com/local/writereview?placeid=ChIJ_R4QQ79DK4gRj5T0OnuYDhY",
    rating="4.6", nreviews="12", site="https://fernwoodfamilydentistry.ca",
)
# ---- Opening hours: the ONLY place to change them. ----
# (day, opens, closes) in 24-hour "HH:MM", or None, None when closed. Every page, the footer, the "open now" badge,
# the booking calendar and Google's search data are built from this list.
OPEN = [("Monday", "07:30", "14:30"), ("Tuesday", "07:30", "19:30"), ("Wednesday", "07:30", "14:30"), ("Thursday", None, None),
        ("Friday", "07:30", "14:30"), ("Saturday", None, None), ("Sunday", None, None)]

def _t(hhmm):                      # "19:30" -> "7:30 pm"
    h, m = map(int, hhmm.split(":"))
    return f"{(h - 1) % 12 + 1}:{m:02d} {'am' if h < 12 else 'pm'}"
def _mins(hhmm):
    h, m = map(int, hhmm.split(":")); return h * 60 + m
def _join(days):
    return days[0] if len(days) == 1 else ", ".join(days[:-1]) + " and " + days[-1]
_DNUM = {"Sunday": 0, "Monday": 1, "Tuesday": 2, "Wednesday": 3, "Thursday": 4, "Friday": 5, "Saturday": 6}
_open = [(d, o, c) for d, o, c in OPEN if o]
_patterns = {}
for _d, _o, _c in _open:
    _patterns.setdefault((_o, _c), []).append(_d)
USUAL = max(_patterns, key=lambda k: len(_patterns[k]))                     # the most common opening times
LATE_DAY, LATE_OPENS, LATE_CLOSES = max(_open, key=lambda x: _mins(x[2]))     # the day open latest
assert _mins(LATE_CLOSES) > _mins(USUAL[1]), "No late day any more: update the 'Open late' wording in pages_site.py, common.py and pages_ads.py"
assert len(_patterns) == 2, "OPEN now has more than two kinds of opening times: update footer() in common.py and HOURS_SHORT below"
USUAL_DAYS = _patterns[USUAL]
CLOSED_DAYS = [d for d, o, c in OPEN if not o]
USUAL_HOURS = f"{_t(USUAL[0])} – {_t(USUAL[1])}"                             # "7:30 am – 2:30 pm"
LATE_CLOSE = _t(LATE_CLOSES)                                                 # "7:30 pm"
LATE_HOURS = f"{_t(LATE_OPENS)} – {LATE_CLOSE}"
HOURS = [(d, f"{_t(o)} – {_t(c)}" if o else "Closed", _DNUM[d], d == LATE_DAY) for d, o, c in OPEN]
USUAL_ABBR = ", ".join(d[:3] for d in USUAL_DAYS)                                # "Mon, Wed, Fri"
CLOSED_ABBR = ", ".join(d[:3] for d in CLOSED_DAYS)                              # "Thu, Sat, Sun"
HOURS_SHORT = f"{', '.join(d[:3] for d in USUAL_DAYS)} {USUAL_HOURS}"         # "Mon, Wed, Fri 7:30 am – 2:30 pm"
HOURS_SENTENCE = (f"{_join(USUAL_DAYS)} {_t(USUAL[0])} to {_t(USUAL[1])}, and {LATE_DAY} {_t(LATE_OPENS)} to {LATE_CLOSE}. "
                  f"We are closed {_join(CLOSED_DAYS)}.")
HOURS_JS = {_DNUM[d]: [_mins(o), _mins(c)] for d, o, c in _open}               # minutes from midnight, for the scripts
LATE_JS = {"d": _DNUM[LATE_DAY], "t": LATE_CLOSE.rsplit(" ", 1)[0]}             # booking calendar label "till 7:30"
SCHEMA_HOURS = [{"@type": "OpeningHoursSpecification", "dayOfWeek": days, "opens": o, "closes": c} for (o, c), days in _patterns.items()]
CTA = "Request Appointment"   # Marwan, 9 Dec: Fernwood books through a GHL request form, so the main call to action is "Request Appointment" (secondary: Call). Use "Book Online" only once a real online booking tool is live.
PROMOS = [
    dict(key="whiten", text="50% off GLO teeth whitening until Dec 31", href="service-teeth-whitening.html", until="2026-12-31T23:59:00-05:00"),
    dict(key="implants", text="New: dental implants at Fernwood, with a free consultation", href="service-dental-implants.html"),
]

# ---- Services menu promo (Marwan, 10 Dec meeting): the picture, headline and button beside the services list in the menu.
# For now it points to all services. To promote one service later (Invisalign, whitening...), change these lines only.
MEGA_PROMO = dict(img="svc-checkups.jpg", eyebrow="15 services, one office", title="Care for every smile in the family",
                  text="Checkups, kids, emergencies, implants and more.", href="services.html", cta="See all services")

# ---- The team (Marwan, 10 Dec meeting): "Our team" lists everyone; every dentist also gets a page of their own
# at our-team/<slug>/ with its own breadcrumbs, so the link can be shared on its own. To add a dentist, add one entry here.
DENTISTS = [
    dict(slug="dr-pedro", name="Dr. Pedro", role="Dentist", years="20+", photo="fw-team-dentist.jpg", poster="fw-dentist.jpg", video="fw-meet.mp4",
         lead="More than 20 years of experience caring for families, from a child's first visit to replacing missing teeth.",
         bio=["Patients say he takes the time to explain. You see your X-rays, hear every option and decide together.",
              "He looks after the whole family at Fernwood: checkups and cleanings, children's visits, same-day emergencies, and crowns, bridges and implants."],
         focus=["Family and children's dentistry", "Emergency care", "Crowns, bridges and implants", "Invisalign"],
         todo="Bio to confirm with Dr. Pedro: training, languages, interests (Marwan to send more)"),
]
STAFF = [("fw-team-frontdesk.jpg", "Nancy", "Patient Care Coordinator"), ("fw-team-clinical.jpg", "Emily", "Registered Dental Hygienist")]

REVIEWS = [("I called on a Tuesday morning with a cracked tooth and was seen the same day. Dr. Pedro showed me the X-ray and explained every option before doing anything.", "Daniel R."),
           ("Our whole family comes here now. The team is so patient with my two kids, and the late Tuesday appointments mean nobody misses school.", "Priya S."),
           ("I've been coming to this office since Dr. Shier's time. New name, the same warm welcome, and they bill my insurance directly. Couldn't be easier.", "Margaret L.")]
SAMPLE_NOTE = "Sample review for the design. Replace with a real Google review and its link before launch."

CATS = [
    ("preventive", "Preventive & family", "Checkups, cleanings and care for every age"),
    ("restore", "Restore & replace", "Repair damaged teeth and replace missing ones"),
    ("cosmetic", "Cosmetic & straightening", "Brighter, straighter, more confident smiles"),
    ("urgent", "Urgent care", "Pain, swelling or a broken tooth"),
]

# kind: flag = its own designed layout; std = shared educational layout
SERVICES = [
 dict(slug="checkups-and-cleanings", name="Checkups & cleanings", cat="preventive", kind="flag", img="fw-exam.jpg",
      short="Exam, cleaning and oral cancer screening in one visit."),
 dict(slug="childrens-dentistry", name="Children's dentistry", cat="preventive", kind="flag", img="kids.jpg", stock=True,
      short="Gentle, positive visits from the very first tooth."),
 dict(slug="dental-sealants", name="Dental sealants", cat="preventive", kind="std", img="svc-dental-sealants.jpg", stock=True,
      short="A thin coating that keeps cavities out of back-tooth grooves.",
      h1="Dental sealants in <em>Mississauga</em>",
      lead="A quick, no-drill way to protect the deep grooves of back teeth, where most cavities in children start.",
      what=["Sealants are a thin, tooth-coloured coating painted onto the chewing surfaces of the back teeth (molars and premolars). These surfaces have deep grooves that a toothbrush bristle can't fully clean, so food and bacteria settle there.",
            "The sealant fills those grooves and makes the surface smooth and easy to clean. They are most common for children when their permanent molars come in, around ages 6 and 12, but adults with deep grooves can benefit too."],
      signs=["Your child's permanent molars have just come in", "Your teeth have deep grooves or pits", "You or your child have had cavities in back teeth before", "Brushing the back teeth is hard to do well"],
      steps=[("Clean and dry", "We polish the tooth and keep it dry with cotton."), ("Paint it on", "The sealant is brushed into the grooves. No drilling and usually no freezing."), ("Set with light", "A curing light hardens it in seconds. You can eat right after.")],
      incl=["Check of each tooth before sealing", "Sealant on the teeth that need it", "Bite check", "Review at every checkup"],
      good="Sealants usually last several years. We check them at each visit and touch them up if a piece wears away.",
      faq=[("Do sealants hurt?", "No. There is no drilling and no needle. Most children find it easier than a cleaning."),
           ("How long do they last?", "Often several years. We check them at every visit and repair them if needed."),
           ("Are sealants covered by insurance?", "Many plans cover sealants for children. We check your coverage before we start, and CDCP covers eligible children.")],
      related=["checkups-and-cleanings", "childrens-dentistry", "dental-fillings"]),
 dict(slug="oral-cancer-screening", name="Oral cancer screening", cat="preventive", kind="std", img="fw-close.jpg", hero="svc-oral-screening.jpg", hero_pos="50% 24%",
      short="A quick check for early signs, included in every exam.",
      h1="Oral cancer screening, <em>every visit</em>",
      lead="A few minutes at each checkup to look for changes early, when they are easiest to treat.",
      what=["Oral cancer screening is a visual and hands-on check of your lips, tongue, cheeks, gums, the roof and floor of your mouth and your throat. We also feel your neck and jaw for lumps.",
            "It takes a few minutes, causes no discomfort and is part of every adult exam at Fernwood. Most findings are harmless, but catching a change early matters."],
      signs=["A sore or ulcer that hasn't healed in two weeks", "A white or red patch in your mouth", "A lump, rough spot or thickening", "Trouble swallowing, or a lasting sore throat or hoarseness", "Numbness in the tongue or lips"],
      steps=[("Look", "We check every surface of the mouth with a light."), ("Feel", "We gently feel the jaw, neck and under the tongue."), ("Explain", "We tell you what we see. If anything needs a closer look, we explain the next step and refer you if needed.")],
      incl=["Visual check of lips, tongue, cheeks and throat", "Touch check of jaw and neck", "Notes compared with your last visit", "Referral if anything needs a specialist"],
      good="Tobacco, heavy drinking, HPV and sun on the lips raise the risk. Tell us about any change you notice between visits.",
      faq=[("Does it hurt?", "No. It is a gentle visual and touch exam that takes a few minutes."),
           ("Do I need to book it separately?", "No. It is part of every adult checkup."),
           ("What if you find something?", "Most findings are harmless. If something needs a closer look, we explain why and arrange a referral.")],
      related=["checkups-and-cleanings", "dental-extractions", "emergency"]),
 dict(slug="dental-fillings", name="Fillings", cat="restore", kind="std", img="fw-treat.jpg", hero="svc-fillings.jpg", hero_pos="50% 50%",
      short="Tooth-coloured fillings that repair cavities in one visit.",
      h1="Tooth-coloured fillings in <em>Mississauga</em>",
      lead="Repair a cavity or a small chip in a single visit, with a filling matched to the colour of your tooth.",
      what=["A cavity is a small hole caused by tooth decay. Left alone it grows, and can reach the nerve and cause pain.",
            "A filling removes the decay and rebuilds the tooth. We use tooth-coloured (composite) material that bonds to the tooth and blends in."],
      signs=["Sensitivity to sweet, hot or cold", "A dark spot or hole you can see or feel", "Food catching between teeth", "A rough or broken edge", "Pain when you bite"],
      steps=[("Numb", "We freeze the area so you are comfortable."), ("Clean out", "We remove the decay and shape the space."), ("Fill and polish", "The filling is placed in layers, hardened with light and polished to fit your bite.")],
      incl=["Exam and X-ray of the tooth if needed", "Freezing", "Tooth-coloured filling", "Bite check and polish"],
      good="You can eat once the freezing wears off, usually in two to three hours. Mild sensitivity for a few days is normal.",
      faq=[("Will it hurt?", "We numb the tooth first. Most people feel pressure, not pain."),
           ("How long does a filling take?", "Usually 30 to 60 minutes, depending on the size and number of fillings."),
           ("How long do fillings last?", "Many years with good brushing, flossing and regular checkups.")],
      related=["dental-crowns", "root-canals", "checkups-and-cleanings"]),
 dict(slug="dental-crowns", name="Crowns", cat="restore", kind="std", img="svc-dental-crowns.jpg", stock=True,
      short="A strong cap that protects a cracked or weak tooth.",
      h1="Dental crowns in <em>Mississauga</em>",
      lead="A crown covers and protects a tooth that is cracked, worn, or weakened by a large filling or root canal.",
      what=["A crown is a cap shaped like a natural tooth that covers the whole visible part of the tooth. It holds a weak tooth together and restores its shape and strength.",
            "Crowns are often made of porcelain or ceramic so they match your other teeth."],
      signs=["A cracked or broken tooth", "A very large or failing filling", "After a root canal on a back tooth", "A badly worn or discoloured tooth"],
      steps=[("Prepare", "We numb the tooth, shape it and take a scan or impression."), ("Temporary", "You leave with a temporary crown while yours is made."), ("Fit", "We check the fit and colour, then bond the final crown in place.")],
      incl=["Exam and X-ray", "Tooth preparation", "Temporary crown", "Final crown and bite adjustment"],
      good="Crowns can last many years. Brush and floss around them like natural teeth and avoid chewing ice or hard objects.",
      faq=[("How many visits does a crown take?", "Usually two: one to prepare the tooth, one to fit the final crown."),
           ("Does getting a crown hurt?", "We numb the tooth, so most people feel only pressure. It may be tender for a few days."),
           ("Will it look natural?", "Yes. Porcelain and ceramic crowns are colour-matched to your teeth.")],
      related=["dental-fillings", "root-canals", "dental-bridges"]),
 dict(slug="dental-bridges", name="Bridges", cat="restore", kind="std", img="svc-dental-bridges.jpg", stock=True,
      short="A fixed way to fill the gap of a missing tooth.",
      h1="Dental bridges in <em>Mississauga</em>",
      lead="Fill the gap left by one or more missing teeth with a fixed replacement that stays in place.",
      what=["A bridge replaces a missing tooth by joining a false tooth to crowns on the teeth either side of the gap. It is cemented in place, so you don't take it out.",
            "Filling the gap helps you chew normally and stops neighbouring teeth from drifting."],
      signs=["One or more missing teeth next to each other", "Neighbouring teeth that already need crowns", "Teeth shifting into a gap", "Trouble chewing on one side"],
      steps=[("Plan", "We check the gap and the teeth either side, and compare a bridge with an implant."), ("Prepare", "We shape the support teeth and take a scan. You get a temporary bridge."), ("Fit", "We fit and cement the final bridge and check your bite.")],
      incl=["Exam, X-rays and options", "Preparation of support teeth", "Temporary bridge", "Final bridge and bite check"],
      good="Clean under the bridge every day with a floss threader or water flosser. An implant is an option that leaves neighbouring teeth untouched.",
      faq=[("Bridge or implant?", "A bridge is faster and doesn't need surgery. An implant leaves neighbouring teeth untouched and helps keep the jawbone. We compare both with you."),
           ("How long do bridges last?", "Often 10 to 15 years or more with good care."),
           ("Is a bridge removable?", "No. It is cemented in place.")],
      related=["dental-implants", "dental-crowns", "dentures"]),
 dict(slug="root-canals", name="Root canal therapy", cat="restore", kind="std", img="svc-root-canals.jpg", stock=True,
      short="Save an infected tooth and stop the pain.",
      h1="Root canal therapy in <em>Mississauga</em>",
      lead="Save a painful or infected tooth instead of losing it. For most people it feels much like having a filling.",
      what=["Inside each tooth is soft tissue called the pulp. Deep decay, a crack or an injury can let bacteria in, and the pulp becomes inflamed or infected.",
            "Root canal therapy removes the damaged pulp, cleans and seals the inside of the tooth, and keeps your natural tooth in place. Back teeth usually need a crown afterwards."],
      signs=["Pain that lingers after hot or cold", "Pain when chewing or touching the tooth", "Swelling or a pimple on the gum", "A tooth turning darker", "Pain that wakes you at night"],
      steps=[("Numb", "We freeze the tooth fully before starting."), ("Clean", "We remove the damaged pulp and clean the canals."), ("Seal", "We fill and seal the canals, then place a filling. A crown often follows.")],
      incl=["Exam and X-rays", "Freezing", "Cleaning and sealing of the canals", "Follow-up and crown plan if needed"],
      good="The tooth may feel tender for a few days. Over-the-counter pain relief usually helps. Avoid chewing hard foods on it until it has its final filling or crown.",
      faq=[("Does a root canal hurt?", "The treatment itself is done under freezing. Most people say it feels like a long filling, and it relieves the pain they came in with."),
           ("How many visits?", "Often one or two."),
           ("What if I don't treat it?", "The infection can spread and the tooth may be lost. Pulling it is possible, but saving it is usually better.")],
      related=["dental-crowns", "emergency", "dental-extractions"]),
 dict(slug="dental-extractions", name="Extractions", cat="restore", kind="std", img="svc-dental-extractions.jpg", stock=True,
      short="Gentle tooth removal when a tooth can't be saved.",
      h1="Tooth extractions in <em>Mississauga</em>",
      lead="When a tooth can't be saved, we remove it gently and plan what comes next.",
      what=["We always try to save a tooth first. An extraction may be the best choice when a tooth is badly broken or decayed, loose from gum disease, crowded, or a wisdom tooth is causing problems.",
            "We numb the area fully and explain each step. Afterwards we talk through replacing the tooth if needed."],
      signs=["A tooth that is broken below the gum", "Severe decay that can't be repaired", "A very loose tooth", "A wisdom tooth causing pain or swelling", "Crowding before orthodontic treatment"],
      steps=[("Check", "We examine the tooth and take an X-ray."), ("Numb and remove", "We freeze the area and gently remove the tooth."), ("Aftercare", "You go home with gauze and clear written instructions.")],
      incl=["Exam and X-ray", "Freezing", "Extraction", "Aftercare instructions and replacement options"],
      good="For the first few days: bite on gauze, eat soft foods, and don't use straws or smoke. Call us if bleeding or swelling gets worse after day three.",
      faq=[("Will I feel it?", "You will feel pressure but not sharp pain. We make sure the area is fully numb."),
           ("How long is recovery?", "Most people feel better in a few days. The gum heals over one to two weeks."),
           ("Should I replace the tooth?", "Usually yes, to keep chewing and keep other teeth from shifting. Options include an implant, a bridge or a denture.")],
      related=["dental-implants", "dentures", "emergency"]),
 dict(slug="dentures", name="Dentures", cat="restore", kind="std", img="svc-dentures.jpg", stock=True,
      short="Full and partial dentures that fit and look natural.",
      h1="Dentures in <em>Mississauga</em>",
      lead="Full or partial dentures, made to fit comfortably and look natural, with implant-supported options for a firmer hold.",
      what=["A denture is a removable set of replacement teeth. A full denture replaces all the teeth in a jaw. A partial denture fills gaps and clips to your remaining teeth.",
            "Implant-supported dentures snap onto a few implants for a much firmer fit, which many people find easier for eating and speaking."],
      signs=["Several missing teeth", "A loose or uncomfortable current denture", "Trouble chewing or speaking clearly", "Sore spots from an old denture"],
      steps=[("Exam and impressions", "We check your mouth and take precise impressions."), ("Try-in", "You see and test the shape, colour and bite before it is finished."), ("Fit and adjust", "We fit your denture and adjust any sore spots over the first weeks.")],
      incl=["Exam and options, including implant-supported", "Impressions and try-in", "Final denture", "Adjustment visits"],
      good="Take your denture out at night, clean it daily and keep up regular checkups. Gums change over time, so a reline every few years keeps the fit snug.",
      faq=[("How long until I get my denture?", "Usually a few weeks, with several short visits."),
           ("Will it look natural?", "Yes. We choose the tooth shape and colour with you at the try-in."),
           ("Can you fix a loose denture?", "Often yes, with a reline. Implants can also hold a denture firmly in place.")],
      related=["dental-implants", "dental-bridges", "dental-extractions"]),
 dict(slug="dental-implants", name="Dental implants", cat="restore", kind="flag", img="svc-dental-implants.jpg", stock=True, tag="New",
      short="The closest thing to a natural tooth. Now offered at Fernwood."),
 dict(slug="teeth-whitening", name="Teeth whitening (GLO)", cat="cosmetic", kind="flag", img="svc-teeth-whitening.jpg", stock=True, tag="50% off",
      short="Professional GLO whitening. 50% off until Dec 31."),
 dict(slug="veneers", name="Veneers", cat="cosmetic", kind="std", img="svc-veneers.jpg", stock=True,
      short="Thin porcelain shells that change colour, shape and size.",
      h1="Porcelain veneers in <em>Mississauga</em>",
      lead="Change the colour, shape or size of your front teeth with thin, natural-looking porcelain shells.",
      what=["Veneers are thin shells of porcelain bonded to the front of your teeth. They can cover stains whitening can't lift, close small gaps, and even out chipped, worn or uneven teeth.",
            "A thin layer of enamel is usually removed so the veneer sits naturally, so veneers are considered a permanent choice. We always talk through whitening and bonding as alternatives."],
      signs=["Stains that whitening doesn't fix", "Chipped or worn front teeth", "Small gaps or uneven shapes", "Teeth that look too short"],
      steps=[("Plan your smile", "We talk about your goals, take photos and a scan, and preview the shape."), ("Prepare", "We gently shape the teeth and place temporary veneers."), ("Bond", "We check the look with you, then bond the final veneers.")],
      incl=["Smile consultation and photos", "Preview of the new shape", "Temporary veneers", "Final porcelain veneers and bite check"],
      good="Veneers can last many years. Avoid biting nails or hard objects, and wear a night guard if you grind your teeth.",
      faq=[("Are veneers permanent?", "Usually yes, because a thin layer of enamel is removed. We discuss reversible options too."),
           ("Do veneers stain?", "Porcelain resists staining better than natural teeth."),
           ("How many visits?", "Usually two or three over a few weeks.")],
      related=["teeth-whitening", "invisalign", "dental-crowns"]),
 dict(slug="invisalign", name="Invisalign", cat="cosmetic", kind="flag", img="svc-invisalign.jpg", stock=True,
      short="Clear aligners that straighten teeth without brackets or wires."),
 dict(slug="emergency", name="Emergency dentistry", cat="urgent", kind="flag", img="svc-emergency.jpg", stock=True, alert=True,
      short="Same-day care for pain, swelling or a broken tooth."),
]
SVC = {s["slug"]: s for s in SERVICES}
def href(slug):
    return "emergency.html" if slug == "emergency" else f"service-{slug}.html"
