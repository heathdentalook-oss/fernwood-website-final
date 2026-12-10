# Tracking events

Every page pushes these events to `window.dataLayer` when GTM is installed. Nothing is sent until GTM is added.

| Event | When it fires | Extra fields |
|---|---|---|
| `text_open` | Someone taps "Text us" and the form opens | `location` (which button, e.g. `dock`, `float`, `g-hero`) |
| `text_request` | The "Text us" form is sent (name, mobile, reason) | `reason`, `location` |
| `book_step` | Each step of the booking page | `step` (1 to 4) |
| `book_complete` | Booking confirmed | `service`, `patient` (new or existing), `pay` (insurance, CDCP, self-pay) |
| `form_submit` | Contact or careers form sent | `form` (`contact`, `careers`) |
| `lead_submit` | Ad landing page form sent | `form` (`ae` emergency, `aw` whitening, `ai` implants, `an` new patients) |

## Ad conversions

The Google Ads pages send the visitor to `lp/google/thank-you.html#<page>` (`#emergency`, `#family`, `#checkup`, `#implants`, `#whitening`) and the Meta pages to `lp/meta/thank-you.html#<page>` (`#whitening`, `#new-patient`, `#implants`). Their `lead_submit` event also carries `channel` (`google` or `meta`), and the thank-you pages push `lead_thanks`. On the Google pages, calls are the main conversion: track them with the Patient Prism number.

Each draft 5 ad page sends the visitor to `lp/thank-you.html#<page>` (in `1-website/`; on the live site `/lp/thank-you.html`) after the form (`#emergency`, `#whitening`, `#implants`, `#new-patient`). Fire the Meta **Lead** event and the Google Ads conversion on that page. The page already has a marked spot in its code for both.

Clickable buttons also carry `data-cta` (`book`, `call`, `lead`) and `data-loc` attributes, so GTM click triggers can tell them apart without extra code.
