"""Sort the flat build into the repo folders and fix every link.

Usage: python3 export.py FLAT_BUILD STATIC_FOLDER REPO_ROOT   (normally run through rebuild.py)

  1-website/                 everything public, and the only folder SiteGround serves:
                             website pages at folder URLs that match the live site (about/, services/dental-implants/ ...)
                             and the Meta and Google landing pages + thank-you page in lp/,
                             with the Google Ads converting pages in lp/google/ and Meta ad pages in lp/meta/
  3-booking-and-messaging/   booking-and-text-journey.html (the .md files there are hand-written)

1-website gets assets/ and media/ with only the files its pages use. Files come from source/static/.
"""
import os, re, sys, shutil

FLAT, SRC, REPO = (os.path.abspath(a) for a in sys.argv[1:4])
SITE = "https://fernwoodfamilydentistry.ca/"
DEPLOY = {"1-website"}

MAP = {}
for f in sorted(os.listdir(FLAT)):
    if not f.endswith(".html"):
        continue
    m = re.search(r'<link rel="canonical" href="([^"]*)"', open(os.path.join(FLAT, f), encoding="utf-8").read())
    if m and m.group(1).startswith(SITE):
        MAP[f] = "1-website/" + m.group(1)[len(SITE):] + "index.html"
MAP.update({
    "ad-emergency.html": "1-website/lp/emergency.html", "ad-whitening.html": "1-website/lp/whitening.html",
    "ad-implants.html": "1-website/lp/implants.html", "ad-new-patients.html": "1-website/lp/new-patients.html",
    "ad-thanks.html": "1-website/lp/thank-you.html",
    "journey.html": "3-booking-and-messaging/booking-and-text-journey.html",
})
# Google Ads and Meta campaign pages (pages_campaigns.py): g-<name> -> lp/google/<name>, m-<name> -> lp/meta/<name>
for f in os.listdir(FLAT):
    m = re.match(r"([gm])-(.+\.html)$", f)
    if m:
        MAP[f] = "1-website/lp/" + {"g": "google", "m": "meta"}[m.group(1)] + "/" + m.group(2)
missing = [f for f in os.listdir(FLAT) if f.endswith(".html") and f not in MAP]
if missing:
    sys.exit(f"No folder for these pages (give them a canonical path or add them to MAP in export.py): {missing}")

REF = re.compile(r'(?<=["\'(])((?:assets|media)/[A-Za-z0-9_./-]+|[A-Za-z0-9_-]+\.html)(?=[#?"\')])')
website_files, copies, unknown = set(), set(), set()

def target_for(ref, top):
    if ref.endswith(".html"):
        return MAP.get(ref)
    if top in DEPLOY:
        if top == "1-website":
            website_files.add(ref)
        copies.add((top, ref))
        return f"{top}/{ref}"
    if ref in website_files:
        return f"1-website/{ref}"
    copies.add((top, ref))
    return f"{top}/{ref}"

for f in sorted(MAP, key=lambda f: (not MAP[f].startswith("1-website/"), MAP[f])):   # website first
    new = MAP[f]
    top, nd = new.split("/")[0], os.path.dirname(new)
    html = open(os.path.join(FLAT, f), encoding="utf-8").read()
    def sub(m):
        t = target_for(m.group(1), top)
        if t is None:
            unknown.add(m.group(1)); return m.group(1)
        return os.path.relpath(t, nd)
    dest = os.path.join(REPO, new)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "w", encoding="utf-8").write(REF.sub(sub, html))

for top, ref in sorted(copies):
    src = os.path.join(SRC, ref)
    if not os.path.exists(src):
        sys.exit(f"Missing file: source/static/{ref} (used in {top}). Add it to source/static/{os.path.dirname(ref)}/")
    dest = os.path.join(REPO, top, ref)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copy2(src, dest)

print(len(MAP), "pages placed,", len(copies), "asset and media files copied")
if unknown:
    print("Links left as they are (not Fernwood pages):", sorted(unknown))
