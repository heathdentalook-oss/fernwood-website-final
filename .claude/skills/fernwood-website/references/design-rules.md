# Fernwood website rules

From Dr. Sam's design standard, Israa's two review rounds (25 and 27 Nov 2026), Christine's notes and the innovation meeting (25 Nov 2026). Every change must keep these true.

## Design standard (Dr. Sam)
- Bright orange booking buttons.
- Body text 18px or larger.
- The clinic's own video on the homepage, filmed by Kamil. Never in the hero: lower down, loaded only when it scrolls into view.
- A call to action in every section.
- Staff by first name only (dentists as "Dr. First name").

## Navigation and layout (Israa)
- Every menu link opens its own page. Menu: About (About us, Our team, Careers), Services (grouped dropdown, every service), Emergency, New Patients, Insurance, CDCP, Contact. No "Hours" link.
- Header and footer are identical on every page; the logo links home in both.
- Top bar: address, email, Google rating, social icons. No phone number in the top bar.
- Header: the phone icon, the number and Request Appointment always show together, side by side, on every page and at every width (Marwan, Heath; Heath again 10 Dec: never hide the number or the icon). Desktop: one row. Below 720 px: logo and menu on top, the number and the button underneath. Ad pages do the same with their own button. Test 320 to 1920 px after any header change.
- Dropdown menus have a hover bridge and stay open 350 ms after the pointer leaves (`site.js`), so slow or diagonal moves don't lose them; only one menu shows at a time.
- Footer: Privacy Policy, Terms & Conditions, Accessibility, copyright. Social icons centred in their circles.
- Small dots between "4.6 on Google", "Direct billing" and "CDCP accepted" in the hero.
- Contact boxes: email must fit on one line inside its box.
- Form fields must fit inside their forms at every width.
- On phones, services, team, reviews and first-visit steps are sideways sliders.

## Links and calls to action
- Everything clickable goes somewhere: phone, booking, map, address, email.
- One booking wording everywhere (`CTA`): "Request Appointment" while booking goes through a request form (Marwan, 9 Dec); "Book Online" only with a real online booking tool. Main button: Request Appointment (orange). Second: Call, with the number visible.
- Every call button and phone number dials straight away: one click (Marwan, 9 Dec). "Text us" opens a simple form: name, mobile number and the reason for the text (Heath, 10 Dec), on the website and the ad pages. No sms: links. No WhatsApp: Fernwood doesn't offer it (Heath, 10 Dec).
- Everything that names a page links to it: hours go to the hours section, Direct billing to Insurance, CDCP to CDCP, each first-visit step to its page. Link labels match their page ("About us" goes to About us).
- Every form that takes a phone number carries the SMS consent line (`SMS_CONSENT`); the privacy policy keeps its "Text messages (SMS)" section for A2P number verification.
- Every page has the favicon (the emblem).
- Rating, reviews and map open Fernwood's own Google profile.
- Every form lands on a thank-you step or page so conversions can be counted.

## Homepage
- Ad pages follow the website rules too (Heath, 10 Dec): "Request" wording on form buttons and headings ("Call to book" stays, a call really books); the header shows the icon, the number and the button together at every width; Google rating, Direct billing and CDCP in the trust bar and rating line are links (new tab: Google reviews, insurance, CDCP); the open-now status links to the hours section; the three first-visit steps are links; on phones and tablets the photo sits above the text, never behind it.
- Photos with people: faces are never behind text or cut off (Heath, 9 Dec). Page headers: on desktop the photo sits right of the text and fades in from the navy; on phones it sits on top with the text below. Ad pages on desktop: the face photo top right, the call box or form below it. Pick photos where a face shows (no masked close-ups for headers); mirror a photo so the person faces into the page; set object-position on faces. Overlays over photos stay light (Fernwood: hero .80 to 0, page headers .60 to .20).
- Hero: the person in the photo stays visible, not behind the text (mirror or crop the photo); overlay about 45% in the middle; headline up to 65 px.
- No labels or extra photos laid over the clinic video.
- FAQ: the Dr. Shier question first; enough questions for search and AI answers.
- Hero: one compressed photo, headline with the city, Book and Call-or-text buttons, Google rating.
- Late Tuesday hours bold, large and orange.
- Numbers count up when scrolled into view, and show the real value before that.
- Each review links to that exact review on Google.

## Service pages
- An "Ask a question" box before related services (GHL form on the live site).
- Teach first: what it is, signs you need it, how it works, then "What's included" in the middle.
- Green "Ready when you are" booking band near the bottom. FAQ with FAQ schema.
- No Google reviews on service pages.
- Related services show a photo, a one-line description and "Learn more".
- Use the clinic's own clip where there is one; otherwise a photo that shows the treatment.

## Ad landing pages
- One goal, no menu; the logo doesn't link away.
- Headline repeats the ad: same service, same city, same offer.
- Form of 2 or 3 fields on the first screen. Emergency pages are call-first.
- Sticky Call / Book bar on phones. Page weight around 1 MB or less.

## Content and compliance
- No prices unless the clinic approves them; costs are explained before treatment.
- No medical claims or guarantees. ER / 911 advice for swelling that affects breathing or swallowing, or bleeding that won't stop.
- Privacy policy follows PHIPA. Texts include "Reply STOP" (CASL). Chat is for booking, not diagnosis.
- Real reviews only on the live site. Stock photos are listed in `docs/stock-photos.md` until Kamil films the real ones.
