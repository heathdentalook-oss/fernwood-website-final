# Where things live in `source/`

## `content.py`: facts and content

| Name | Holds |
|---|---|
| `CLINIC` | Name, "formerly" line, address, area, phone (`tel` shown, `telh` for links), email, Facebook, Instagram, Google Maps / reviews / write-a-review links, rating, review count, domain |
| `OPEN` | Opening hours, one row per day: `("Tuesday", "07:30", "19:30")`, or `None, None` when closed. **The only place to change hours.** Everything below it (`HOURS`, `LATE_DAY`, `LATE_CLOSE`, `HOURS_SHORT`, `HOURS_SENTENCE`, `HOURS_JS`, `SCHEMA_HOURS` ...) is worked out from it; don't edit those. If the clinic gets a third kind of day (say, Saturday mornings) or loses its late day, the rebuild stops with a message saying which wording to adjust. |
| `CTA` | Booking button wording used everywhere ("Request Appointment") |
| `PROMOS` | Top-bar offers; `until` drives the countdowns |
| `REVIEWS` | Homepage reviews (quote, name). Currently samples. |
| `CATS` | The four service groups in the menu and on the services page |
| `SERVICES` | All 15 services. Each has `slug`, `name`, `cat`, `kind` (`flag` = own layout, `std` = shared layout), `img`, `stock`, `short`, and for `std` pages: `h1`, `lead`, `what`, `signs`, `steps`, `incl`, `good`, `faq`, `related` |

**Add a service:** add a `kind="std"` entry to `SERVICES` with all the fields above, add its photo to `static/media/`, and rebuild. It shows up in the menu, the services page and at `1-website/services/<slug>/`. A `flag` service also needs its own function in `pages_services.py` and an entry in `FLAG`.

## `common.py`: shared pieces

`topbar()` address, email, rating, socials · `header()` and `mega()` menu · `promo_bar()` · `hours_table()` · `footer()` · `dock()` phone bottom bar · `sheet()` the Call / Text / Text me pop-up · `faq()` · `ask_block()` the "Ask a question" box on service pages · `SMS_CONSENT` the consent line on phone forms · `ready()` the green booking band · `schema_dentist()` structured data · `page()` the page wrapper (title, description, canonical URL).

## `pages_site.py`: main pages

`home()` hero, info card, "Same address" video, services slider, team slider, stats band, reviews, first-visit steps, insurance and CDCP cards, map, FAQ · `about()` · `team()` (list `ppl`) · `services()` · `new_patients()` · `insurance()` · `cdcp()` · `contact()` · `careers()` · `legal("privacy" | "terms" | "accessibility")`.

## `pages_services.py`: service pages

`standard(s)` the shared layout for `std` services · own layouts: `emergency()` (symptom checker, list `SYMS`), `implants()` (FAQ list `IMPL_FAQ`), `whitening()`, `checkups()`, `children()`, `invisalign()` · `VID` which clinic clip shows on which page · `related()` the related-services cards.

## `pages_flow.py`: booking and messaging

`book()` the 4-step booking page, its service list and the "Where your booking goes" panel · `journey()` the call and text page in `3-booking-and-messaging/`.

## `pages_ads.py`: ad landing pages (built to `1-website/lp/`)

`ad_emergency()`, `ad_whitening()`, `ad_implants()`, `ad_newpatients()`, `ad_thanks()` · `leadform()` the short form · `LEAD_JS` sends `lead_submit` and moves to the thank-you page · `AD_CSS` their styles.

## `pages_campaigns.py`: Google Ads and Meta pages (built to `1-website/lp/google/` and `lp/meta/`)

`GOOGLE` five converting pages (emergency, family dentistry, checkup and cleaning, implants, whitening), each a dict of headline, ticks, problem list, steps, team line, form and FAQ, laid out by `google_page()`: phone first, no menu, about 850 words, 16 call links · `META` three pages (whitening offer, new patients, implants quiz) laid out by `meta_page()`: offer and 2-field form on the first phone screen · `thanks()` with `G_THANKS` / `M_THANKS` · `all_campaign_pages()` is what `build.py` calls. In the flat build they are `g-<slug>.html` and `m-<slug>.html`; `export.py` places them.

## `static/`

`assets/site.css` all styles; colour variables at the top (`--navy`, `--fern`, `--orange`, `--cream`, `--gold` ...) · `assets/site.js` menus, phone pop-up, sliders, count-up, "open now", demo forms and tracking events · `media/` photos and clips.

## Build scripts

`rebuild.py` runs everything below in order. `build.py` builds the pages. `export.py` places them in the repo folders (a page's folder comes from its canonical path in `page(..., path=...)`; pages with `path=None` get noindex and are placed by the `MAP` in `export.py`, which puts the ad pages in `1-website/lp/`) and fixes links. `check.py` checks links, review leftovers, titles, noindex on ad pages, that nothing public sits outside `1-website/`, one phone number and file sizes. `stamp.py` records the source the pages were built from (`build-stamp.txt`); the pre-commit hook in `.githooks/` runs `stamp.py --verify` so a commit can't leave the rebuilt pages behind.
