# Source

Every Fernwood page is generated from these files. Change things here, never in the built HTML.

```bash
python3 source/rebuild.py
```

That one command builds all 44 pages, places them in `1-website/` (ad pages in `1-website/lp/`, Google Ads pages in `lp/google/`, Meta pages in `lp/meta/`) and `3-booking-and-messaging/`, copies the photos and styles they use from `static/`, and checks links, titles, the phone number and file sizes. It needs Python 3.9 or newer and nothing else.

The `fernwood-website` skill (`.claude/skills/fernwood-website/`) explains where each part of the site lives and walks Claude through edit, rebuild, check and push.

Commit the rebuilt pages with every source change: SiteGround serves `1-website/` straight from GitHub and never runs this build. After a clean check, `rebuild.py` runs `stamp.py`, which records the source the pages came from in `build-stamp.txt`. The pre-commit hook in `.githooks/` (turn it on with `git config core.hooksPath .githooks`) runs `stamp.py --verify` and stops any commit where `source/` changed since the last rebuild, or where the rebuilt pages aren't staged.
