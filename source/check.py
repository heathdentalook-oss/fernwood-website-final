"""Check the built Fernwood pages before they go to GitHub. Exits with 1 if anything is wrong.

Checks: every local link and file exists, no review leftovers, every website page has a title,
description and canonical URL, ad pages (1-website/lp/) are kept out of Google, nothing public sits
outside 1-website/, one phone number everywhere, and no oversized media.
Usage: python3 check.py REPO_ROOT   (rebuild.py runs it for you)
"""
import os, re, sys

REPO = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import CLINIC, OPEN, _t
OPEN_TIMES = {_t(x) for _, o, c in OPEN if o for x in (o, c)}

FOLDERS = ["1-website", "3-booking-and-messaging"]
LEFTOVERS = ['class="note"', "claude:viewport", 'class="pv"', "<b>First name</b>", "First name, last initial", "Lorem ipsum", "TODO"]
errors, warnings, pages = [], [], 0

# SiteGround serves only 1-website/, so pages must not be built anywhere else at the top level
for d in sorted(os.listdir(REPO)):
    if os.path.isdir(os.path.join(REPO, d)) and d not in FOLDERS + ["source", "docs"] and not d.startswith("."):
        errors.append(f"{d}/: unexpected top-level folder. Public pages belong in 1-website/ (ad pages in 1-website/lp/)")

for folder in FOLDERS:
    for root, _, files in os.walk(os.path.join(REPO, folder)):
        for f in files:
            p = os.path.join(root, f)
            rel = os.path.relpath(p, REPO)
            size = os.path.getsize(p)
            if f.endswith((".jpg", ".jpeg", ".png", ".webp")) and size > 600_000:
                warnings.append(f"{rel} is {size // 1000} KB; compress images to under 600 KB")
            if f.endswith(".mp4") and size > 3_000_000:
                warnings.append(f"{rel} is {size // 1_000_000} MB; keep clips under 3 MB")
            if not f.endswith(".html"):
                continue
            pages += 1
            html = open(p, encoding="utf-8").read()
            for m in re.finditer(r'(?:href|src|poster)="([^"]*)"', html):
                u = m.group(1)
                if not u or u.startswith(("#", "http:", "https:", "tel:", "sms:", "mailto:", "data:", "javascript:", "//")):
                    continue
                if not os.path.exists(os.path.normpath(os.path.join(root, u.split("#")[0].split("?")[0]))):
                    errors.append(f"{rel}: broken link {u}")
            for m in re.finditer(r"'([./A-Za-z0-9_-]+\.html)#", html):
                if not os.path.exists(os.path.normpath(os.path.join(root, m.group(1)))):
                    errors.append(f"{rel}: broken script link {m.group(1)}")
            for bad in LEFTOVERS:
                if bad in html:
                    errors.append(f"{rel}: contains {bad!r}")
            is_lp = rel.startswith(os.path.join("1-website", "lp") + os.sep)
            if is_lp and '<meta name="robots" content="noindex">' not in html:
                errors.append(f"{rel}: ad pages need noindex so Google doesn't list them")
            if folder == "1-website" and not is_lp:
                for need, pat in [("title", r"<title>[^<]+</title>"), ("description", r'<meta name="description" content="[^"]+"'),
                                  ("canonical URL", r'<link rel="canonical" href="https://fernwoodfamilydentistry\.ca/')]:
                    if not re.search(pat, html):
                        errors.append(f"{rel}: missing {need}")
            for num in set(re.findall(r'href="tel:([^"]+)"', html)):
                if num != CLINIC["telh"]:
                    errors.append(f"{rel}: phone link tel:{num} differs from content.py ({CLINIC['telh']})")
            if folder != "3-booking-and-messaging":          # that page has example chat times on purpose
                text = re.sub(r"<script.*?</script>", "", html, flags=re.S)
                for t in sorted(set(re.findall(r"\b\d{1,2}:\d{2} [ap]m\b", text)) - OPEN_TIMES):
                    errors.append(f"{rel}: shows {t!r}, which isn't an opening or closing time in OPEN (content.py). Typed-in hours?")

for w in warnings:
    print("WARNING", w)
for e in errors:
    print("ERROR  ", e)
print(f"Checked {pages} pages: {len(errors)} errors, {len(warnings)} warnings")
sys.exit(1 if errors else 0)
