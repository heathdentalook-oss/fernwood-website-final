# Fernwood Family Dentistry website: final files (updated 11 December 2026)

This is the finished Fernwood website, ready for the developer. It includes every change from Marwan's 10 December review and his Slack notes of 10 and 11 December.

**Download everything:** [fernwood-website-final.zip](https://github.com/heathdentalook-oss/fernwood-website-final/archive/refs/heads/main.zip)

- **`1-website/`** is the whole site, ready to upload to the web host as it is. The Google and Meta ad pages are in `1-website/lp/`.
- **`3-booking-and-messaging/`** has the text assistant script, the SMS templates and the booking flow for Go High Level.
- **`docs/`** has the hand-off checklist (what to connect before launch), tracking events and photo sources.

This public copy is a snapshot. Dentalook keeps the working copy, which the test site pulls from, in a private repo.

---

# Fernwood Family Dentistry website

Final files for the new Fernwood Family Dentistry website (Mississauga), after the review rounds with Israa, Christine and Dr. Sam in November 2026.

## What's in each folder

| Folder | What it is | Who it's for |
|---|---|---|
| [`1-website/`](1-website/) | Everything public, and the only folder SiteGround serves: the 28-page site with its CSS, JavaScript, photos and videos. Open `1-website/index.html` to browse it. | SiteGround |
| [`1-website/lp/`](1-website/lp/) | Ad pages, hidden from Google search. `lp/google/`: five Google Ads converting pages (emergency, family dentistry, checkup and cleaning, implants, whitening) in Dentalook's service-and-city format. `lp/meta/`: three Meta ad pages (50% off whitening, new patients, implants). Each set has its own thank-you page that counts the lead. The general ad pages from draft 5 stay in `lp/`. | Muhannad, Nabeel |
| [`3-booking-and-messaging/`](3-booking-and-messaging/) | Where a booking goes, the text assistant script and the four text messages, ready to paste into Go High Level. | Israa, PCC team |
| [`docs/`](docs/) | Hand-off checklist, tracking events and photo credits. | Everyone |
| [`source/`](source/) | The generator every page is built from. | Whoever edits the site |

## Editing the website

The repo comes with a Claude skill, `fernwood-website`, in [`.claude/skills/fernwood-website/`](.claude/skills/fernwood-website/SKILL.md). Clone the repo, open the folder in Claude Code and ask for the change in plain words, for example "change the Tuesday hours to 8 pm". The skill edits `source/`, rebuilds every page, checks them and pushes the update here.

You need write access to this repo (ask Heath), Python 3.9 or newer, and to be signed in to GitHub on your computer. Never edit the HTML in `1-website/` by hand: it is rebuilt from `source/` on every change.

SiteGround pulls `1-website/` from this repo and never runs the build, so every commit carries the rebuilt pages along with the `source/` change. A git hook makes sure of it: after cloning, run `git config core.hooksPath .githooks` once, and a commit stops if `source/` changed without a rebuild or the rebuilt pages aren't included.

## Website pages

Folders match the current fernwoodfamilydentistry.ca addresses, so Google keeps the existing rankings.

| Page | File |
|---|---|
| Home | `1-website/index.html` |
| About, Our team, Careers | `about/`, `our-team/`, `careers/` |
| Services overview + 15 service pages | `services/` and `services/<service>/` |
| Emergency | `services/emergency-dental-care/` |
| New patients, Insurance, CDCP, Contact | `new-patients/`, `insurance/`, `cdcp/`, `contact/` |
| Online booking | `book/` |
| Privacy policy, Terms, Accessibility | `privacy-policy/`, `terms/`, `accessibility/` |
| Google Ads converting pages (not linked from the site) | `lp/google/emergency-dental-appointment-mississauga.html`, `family-dentistry-appointment-mississauga.html`, `dental-checkup-cleaning-appointment-mississauga.html`, `dental-implants-appointment-mississauga.html`, `teeth-whitening-dentist-appointment-mississauga.html`, `thank-you.html` |
| Meta ad pages (not linked from the site) | `lp/meta/teeth-whitening-offer-mississauga.html`, `new-patient-welcome-mississauga.html`, `dental-implants-consultation-mississauga.html`, `thank-you.html` |
| General ad pages from draft 5 | `lp/emergency.html`, `lp/whitening.html`, `lp/implants.html`, `lp/new-patients.html`, `lp/thank-you.html` |

Each folder holds an `index.html`. Links between pages point at `.../index.html` so the site also works when opened straight from the folder.

## Before going live

The short version is below. The full list with owners is in [`docs/handoff-checklist.md`](docs/handoff-checklist.md).

1. **Forms:** the contact, booking request, ad lead and careers forms are working demos. Swap them for the Go High Level forms (and Greenhouse for careers), or point them at a GHL webhook.
2. **Booking:** the main button reads "Request Appointment" and goes to the request form (GHL), with Call as the second button (Marwan, 9 Dec). Switch to "Book Online" only if a real online booking tool goes live.
3. **Phone:** the site uses the clinic's number, (905) 828-1411 (Christine, 9 Dec). Swap in the Patient Prism tracking number if it's different.
4. **Reviews:** the three reviews on the homepage are samples. Replace them with real Google reviews and their links.
5. **Drafted details:** confirm the implant details (free consultation, placed at Fernwood, payment plans), the GLO offer terms, and get a legal check of the privacy policy, terms and accessibility pages.
6. **Tracking:** add GTM and the Meta pixel. The events the pages already send are listed in [`docs/tracking-events.md`](docs/tracking-events.md).
