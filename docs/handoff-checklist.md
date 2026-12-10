# Hand-off checklist

Heath built the pages. These are the pieces the team connects before and at launch.

## Connect

| Task | Owner |
|---|---|
| SiteGround test site connected to this repo, serving `1-website/` (dentalookd10.sg-host.com, Israa, 30 Nov). At launch, point fernwoodfamilydentistry.ca at it | Qais, Israa |
| Replace the demo forms with GHL forms or a GHL webhook: contact (`contact/`), booking request (`book/`), the ad lead forms (`1-website/lp/`, `lp/google/`, `lp/meta/`) and the "Text us" form (name, mobile, reason) in the pop-up | Israa |
| Careers form to Greenhouse (`careers/`) | Israa |
| GHL booking form for Fernwood is "Contact us", ID `Z4gTnE9oYUdkN8NFCwj6` | Israa |
| GHL workflows: missed-call text, form follow-up, reminders, review request (wording in `3-booking-and-messaging/`) | Israa |
| Booking stays a request (GHL form) for now, so the button reads "Request Appointment" (Marwan, 9 Dec). If a real online booking tool goes live, switch `CTA` in `source/content.py` to "Book Online" | Qais, clinic |
| Assistant script and hand-over rules approved | Dr. Sam, PCC team |
| Patient Prism tracking number in every phone link, if different from (905) 828-1411 | Muhannad |
| GTM container, GA4 and the Meta pixel; Meta Lead and Google Ads conversion on the thank-you pages: `lp/google/thank-you.html` (Google Ads), `lp/meta/thank-you.html` (Meta), `lp/thank-you.html` (draft 5 pages) | Nabeel, Muhannad |
| Point the Google Ads campaigns at the `lp/google/` pages, with the Patient Prism number on them, since calls are their main conversion | Muhannad |
| Test the `lp/meta/` pages against Meta instant forms; compare booked appointments, not cost per lead | Muhannad |

| GHL forms for the "Ask a question" box on service pages and the "Text us" form (name, mobile, reason) in the pop-up | Israa, Marwan |
| Verify the GHL texting number (A2P) using the privacy policy's "Text messages (SMS)" section; every phone form carries the SMS consent line | Marwan, Muhannad |
| SEO check by Nabeel on the test site before launch, and a validation check after it goes live | Nabeel |

## Check before launch

| Item | Where | Status |
|---|---|---|
| Three homepage reviews are samples | `1-website/index.html` | Replace with real Google reviews and their links |
| Implants: free consultation, placed at Fernwood, monthly payment plans | `services/dental-implants/`, `lp/implants.html`, `lp/google/dental-implants-appointment-mississauga.html`, `lp/meta/dental-implants-consultation-mississauga.html` | Drafted from best-practice sites, clinic to confirm |
| GLO whitening: one-hour in-chair visit plus take-home kit; offer terms | `services/teeth-whitening/`, `lp/whitening.html`, `lp/google/teeth-whitening-dentist-appointment-mississauga.html`, `lp/meta/teeth-whitening-offer-mississauga.html` | Drafted, clinic to confirm |
| Privacy policy (PHIPA), terms, accessibility (AODA) | `privacy-policy/`, `terms/`, `accessibility/` | Drafts, need a legal check |
| CDCP rules | `cdcp/` | Checked against canada.ca in Nov 2026 |
| Consent from the patient in the photos; front desk photos approved | `1-website/media/` | Clinic |
| Stock photos on 12 service cards | see `docs/stock-photos.md` | Swap when Kamil films the real treatments |
| Dr. Pedro's bio (training, languages) | `our-team/` | Optional |
| "Same-day emergencies" promise | homepage, emergency pages | Christine to confirm (Marwan, 9 Dec) |
| A group photo of the whole team (Dr. Pedro, Nancy, Emily) for Our team and the "Same address" section | `our-team/`, homepage | Kamil to film; the team page shows the three headshots until then |
| An all-white version of the emblem for the navy footer | footer | Ask whoever designed the logo; keep the current one if there is none |
| Dentalook's general service explainer videos for service pages | `services/` | Marwan to send the link |
| Optional: a hero slider so a second message (an offer, Invisalign) can rotate in | homepage | Marwan's suggestion, not urgent |

## Settled in review

- Team names: Nancy, Patient Care Coordinator, and Emily, Registered Dental Hygienist (Christine, 27 Nov).
- Phone (905) 828-1411, the clinic's number (Christine, 9 Dec). It replaced (289) 814-4653 from the Google Business Profile; check that the Google profile shows the same number.
- Google rating, reviews and map links open Fernwood's own Google profile (place ID `ChIJ_R4QQ79DK4gRj5T0OnuYDhY`).
- Google Ads converting pages follow Dentalook's per-service, per-city format (Dr. Sam, 9 Nov) and the pattern of Dentalook's best-converting pages: phone first, no menu, about 850 words. Added 1 Dec in `lp/google/`, with Meta pages in `lp/meta/`.
- Marwan's review (9 Dec): "Request Appointment" as the main button and Call as the second; every call button dials straight away, with "Text us" opening the pop-up; the number shows in the header; WhatsApp removed, as the clinic doesn't offer it (10 Dec); favicon; hero photo mirrored so the dentist is not behind the text, lighter overlay, smaller headline; menus no longer close on a slow mouse move; hours, billing, CDCP and the three first-visit steps are clickable; "About us" instead of "Our story"; no label or photo over the clinic video, the 40 years badge in its place; square category buttons; clearer map labels; the Dr. Shier question first in a longer FAQ; SMS (A2P) section in the privacy policy and a consent line on every phone form; "Ask a question" on service pages.
- Everything public lives in `1-website/`, with the ad pages in `1-website/lp/`, and every commit includes the rebuilt pages (Israa, 30 Nov).
- All of Israa's notes from 25 and 27 Nov, Christine's photo request and Dr. Sam's 25 Nov notes are built in.
- Ad pages brought in line with Marwan's review (10 Dec): "Request" wording, number in the phone header, clickable rating, billing, CDCP, open-now status and steps, and the photo above the text on phones.
- "Text us" is a simple form everywhere (10 Dec): name, mobile number and the reason for the text. Connect it to GHL with the other forms; it pushes `text_request`.
- Header (10 Dec): the phone icon, the number and Request Appointment show together on every page at every width, phones included.
- Footer logo (10 Dec): Jesse's white Fernwood logo (`media/fw-logo-white.png`, from his Slack files `Fernwood_Family_Dentistry_Logo-no_tag-White`), straight on the navy footer with no white box.
