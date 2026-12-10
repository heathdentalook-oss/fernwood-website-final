# Where a booking ends up

The booking page (`1-website/book/`) has four steps: service, new or existing patient, how they pay, then a time and contact details. A link like `book/index.html#implants` opens it with the service already picked.

## With Akitu online booking (the goal)

1. **Fernwood website:** the patient picks a service, says new or existing and how they pay. Event `book_step` at each step.
2. **Akitu:** shows real openings from Fernwood's schedule and holds the slot.
3. **Practice software:** the appointment is saved. No phone call needed to confirm, so Record Maps can be retired (Dr. Sam, 25 Nov).
4. **Go High Level, Fernwood sub-account:** contact created with tags for service, new or existing, insurance and source (Google, Meta, website).
5. **AI assistant texts the patient:** confirmation, new patient form link, reminders 2 days and 2 hours before.
6. **Central PCC dashboard:** the booking shows up next to Google and Meta leads. Events `book_complete` and Meta `Lead`.

## Until Akitu is switched on (request mode)

1. **Fernwood website:** same four steps; the patient picks a preferred time.
2. **GHL form "Contact us":** Israa's form for Fernwood, ID `Z4gTnE9oYUdkN8NFCwj6`, or our form sent to a GHL webhook.
3. **Instant text to the patient:** "Thanks, we got your request for {day} at {time}. We'll confirm shortly."
4. **Task for the PCC team:** they confirm the time in the practice software and reply by text or call.
5. **Confirmed, then reminders.** In this mode the button should read "Request a Visit" (Israa).

## Phone and text entry points

Every call button dials straight away. **Text us** opens a short form: **name**, **mobile number** and the **reason for the text** (book a visit, tooth pain or emergency, insurance or CDCP, a question about a treatment, change or cancel a visit, something else). It goes to Go High Level and the assistant or the team texts first. The site never opens the phone's messages app. The bar at the bottom of the screen on phones keeps one-tap Call for people in a hurry.
