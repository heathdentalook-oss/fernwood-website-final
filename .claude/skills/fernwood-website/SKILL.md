---
name: fernwood-website
description: Edit, rebuild and publish the Fernwood Family Dentistry website (Dentalook clinic in Erin Mills, Mississauga) and its Meta/Google ad landing pages. Use whenever someone wants anything changed on the Fernwood site, even a one-word fix - text, phone, hours, offers, team names, reviews, photos, services, booking button wording, SMS scripts - e.g. "change Fernwood's Tuesday hours", "add Sarah to the Fernwood team", "swap the whitening photo", "update the implant offer", "publish the Fernwood changes". Every edit ends with a rebuild, automatic checks and a push to the GitHub repo.
---

# Fernwood website

You own the Fernwood Family Dentistry website. Make the change the person asks for, rebuild, check, then push it to GitHub so the team sees it.

- GitHub repo: https://github.com/heathdentalook-oss/fernwood-website (private)
- Live domain: https://fernwoodfamilydentistry.ca
- Built by Heath (Dentalook). Reviewed by Israa, Christine and Dr. Sam, November 2026.

## How the repo works

| Path | What it is | Edit it? |
|---|---|---|
| `source/` | Python generator. Every page comes from here. | **Yes: all page changes go here** |
| `source/static/` | CSS, JavaScript, photos and clips | Yes |
| `1-website/` | Everything public, and the only folder SiteGround serves: the 28-page site, built from `source/` | Never by hand: rebuilt every time |
| `1-website/lp/` | Ad pages + thank-you pages (noindex), built from `source/`: Google Ads converting pages in `lp/google/`, Meta pages in `lp/meta/` | Never by hand |
| `3-booking-and-messaging/*.md` | Text assistant script, SMS templates, booking flow | Yes, by hand |
| `3-booking-and-messaging/booking-and-text-journey.html` | Built from `source/` | Never by hand |
| `docs/` | Hand-off checklist, tracking events, photo credits | Yes, by hand |

Anything edited inside `1-website/` is wiped on the next rebuild. New public pages always go inside `1-website/` (ad pages in `1-website/lp/`); the check fails on any other top-level folder.

**SiteGround serves `1-website/` straight from GitHub and never runs the build.** So every commit must carry the rebuilt pages together with the `source/` change; a source-only commit never reaches the site. The pre-commit hook enforces this. Find the right place in `source/` with [references/where-things-live.md](references/where-things-live.md).

## Workflow

1. **Sync first.** From the repo root run `git pull --rebase`, then `git config core.hooksPath .githooks` (turns on the hook that stops a commit without rebuilt pages; safe to repeat). If the pull fails because of local changes you didn't make, stop and ask.
2. **Find and edit the source.** Use `references/where-things-live.md`. Opening hours (`OPEN`), phone, address and email (`CLINIC`), the booking wording (`CTA`), offers, reviews and services live in `source/content.py`; change them there and every page follows. Team names and some offer wording are typed into the page functions, so search for them (step 6).
3. **Follow the rules** in [references/design-rules.md](references/design-rules.md): design standard, wording, compliance.
4. **Rebuild and check:**
   ```bash
   python3 source/rebuild.py
   ```
   It must end with `0 errors`. Fix every error and run it again. Treat warnings (big images or clips) as things to fix before pushing. The check also fails if a page shows a time that isn't in `OPEN`, which catches hours typed straight into a page.
5. **Look at the result.** Open the changed pages from `1-website/` (ad pages: `1-website/lp/`) in a browser or preview, at desktop and phone width. Confirm the change shows, and nothing next to it broke.
6. **Hunt down every copy of the old value.** Search the whole repo except the built folders, for example:
   ```bash
   grep -rn "7:30 pm" source 3-booking-and-messaging docs README.md .claude
   ```
   Update every hit that means the same fact: the hand-written `.md` files, `docs/handoff-checklist.md`, and the "Facts to keep consistent" list in this file. If the change finishes an item on `docs/handoff-checklist.md`, mark it there too. Then rebuild again (step 4).
7. **Publish to GitHub:**
   ```bash
   git add -A
   git status --short
   git commit -m "Fernwood: <what changed, in plain words>"
   git push
   ```
   Always `git add -A`, never only `source/`: the commit must include the rebuilt HTML in `1-website/` and `source/build-stamp.txt`. `git status --short` should list `1-website/` files whenever the change shows on a page. If the hook stops the commit, do what it says (rebuild, or `git add -A`) and commit again; never skip it with `--no-verify`.
   If the push is rejected, run `git pull --rebase`, then `python3 source/rebuild.py` again, then push. Never force-push.
8. **Report back** in two or three plain sentences: what changed, which pages, and the commit link `https://github.com/heathdentalook-oss/fernwood-website/commit/<sha>`. Then name anything the change also affects outside this repo, which someone has to update by hand:
   - Hours, phone or address: Fernwood's Google Business Profile, and the Patient Prism number.
   - Messaging text: the GHL workflows and text replies already set up from `3-booking-and-messaging/` (Israa).
   - Anything visible: SiteGround pulls `1-website/` from this repo (test site dentalookd10.sg-host.com, set up by Israa) and doesn't run the build. If the change doesn't show there, ask Israa to pull it in SiteGround. The real domain moves over at launch.

Stop before step 7 if the person asked for a draft or a preview only, or if the checks still fail. Say what's left.

## Quick map of common edits

| Request | Where |
|---|---|
| Phone, email, address, social links, Google links, rating | `CLINIC` in `source/content.py` |
| Opening hours | `OPEN` in `source/content.py`, 24-hour times. Footer, hours tables, FAQ, "Open late" wording, the "open now" badge, booking calendar and Google data all follow. Times show as "7:30 am", "8:00 pm" |
| Booking button wording ("Request Appointment" now; "Book Online" only with a real online booking tool) | `CTA` in `source/content.py` |
| SMS consent line on forms, "Ask a question" box on service pages | `SMS_CONSENT` and `ask_block()` in `source/common.py` |
| Offers in the top bar and countdowns | `PROMOS` in `source/content.py`; whitening offer text in `whitening()` (`pages_services.py`) and `ad_whitening()` (`pages_ads.py`) |
| Homepage reviews | `REVIEWS` in `source/content.py` |
| Team names and roles | `home()` and `team()` in `source/pages_site.py` |
| A service's text, FAQ, photo | Its entry in `SERVICES` in `source/content.py`; the six own-layout pages are functions in `source/pages_services.py` |
| New photo or clip | Save it in `source/static/media/`, then point to its file name |
| Colours, fonts, spacing | `source/static/assets/site.css` (colours are variables at the top) |
| Ad landing pages | `source/pages_ads.py`, built to `1-website/lp/` (live at `/lp/<page>.html`, hidden from Google) |
| Google Ads converting pages and Meta ad pages | `source/pages_campaigns.py`: each page is one entry in `GOOGLE` or `META` (headline, list, steps, FAQ...), built to `1-website/lp/google/` and `1-website/lp/meta/`. Thank-you messages in `G_THANKS` / `M_THANKS` |

## Facts to keep consistent

- Fernwood Family Dentistry, 3095 Glen Erin Dr #12, Mississauga, ON L5L 1J3 (Glen Erin & Dundas, Erin Mills). Formerly Dr. Shier Dentistry, same address, 40 years.
- Phone (905) 828-1411, the clinic's number (Christine, 9 Dec). Swap in the Patient Prism tracking number when Muhannad provides it; the check fails if two different numbers appear.
- Hours: Mon, Wed, Fri 7:30 am to 2:30 pm; Tue 7:30 am to 7:30 pm; Thu, Sat, Sun closed.
- Team: Dr. Pedro (dentist), Nancy (Patient Care Coordinator), Emily (Registered Dental Hygienist). First names only.
- Google place ID `ChIJ_R4QQ79DK4gRj5T0OnuYDhY`; rating 4.6 from 12 reviews (update both together).

## Guardrails

- The three homepage reviews are samples. Before launch they must be replaced with real Google reviews, word for word, each linked to its review. Never invent reviews for the live site.
- No prices unless the clinic approves them. No guarantees or medical claims. Emergency text always says to go to the ER or call 911 for swelling that affects breathing or swallowing, or bleeding that won't stop.
- Keep the site about Fernwood only. Don't copy other clinics' text, photos or offers into it.
- Never commit passwords, API keys or patient information. Forms stay demos until Israa connects Go High Level.
- Images under 600 KB, clips under 3 MB (the check warns). Stock photos get a line in `docs/stock-photos.md`.
- In `source/*.py`, f-string expressions can't contain backslashes (Python 3.9). Put the text in a variable first.

## Setup for a new teammate

The person needs Claude Code, Python 3.9 or newer, git, write access to the repo (ask Heath) and GitHub sign-in on their machine (`gh auth login`, which they run themselves). Then:

```bash
gh repo clone heathdentalook-oss/fernwood-website
```

They open that folder in Claude Code. This skill loads by itself from `.claude/skills/fernwood-website/`.

## The Claude review link

https://claude.ai/artifact/RzoziyE9pbHs6E9mcmojHf is Heath's review copy from November 2026. It isn't updated by this workflow; GitHub is the source of truth. To refresh it, ask Heath, who owns it.
