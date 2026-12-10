"""Build every Fernwood page into one flat folder (FW_OUT). Normally run through rebuild.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import pages_site as S, pages_flow as F, pages_services as SV, pages_ads as AD, pages_campaigns as CP

OUT = os.environ.get("FW_OUT")
if not OUT:
    sys.exit("Set FW_OUT to an empty folder, or run rebuild.py instead.")
os.makedirs(OUT, exist_ok=True)

pages = {
    # website
    "home.html": S.home(), "about.html": S.about(), "team.html": S.team(), "services.html": S.services(),
    "new-patients.html": S.new_patients(), "insurance.html": S.insurance(), "cdcp.html": S.cdcp(), "contact.html": S.contact(),
    "careers.html": S.careers(), "privacy.html": S.legal("privacy"), "terms.html": S.legal("terms"), "accessibility.html": S.legal("accessibility"),
    "book.html": F.book(),
    # booking and messaging
    "journey.html": F.journey(),
    # ad landing pages
    "ad-emergency.html": AD.ad_emergency(), "ad-whitening.html": AD.ad_whitening(), "ad-implants.html": AD.ad_implants(),
    "ad-new-patients.html": AD.ad_newpatients(), "ad-thanks.html": AD.ad_thanks(),
}
pages.update(S.all_dentists())   # one page per dentist: our-team/<slug>/ (content.DENTISTS)
pages.update(SV.all_services())   # 15 service pages, including emergency.html
pages.update(CP.all_campaign_pages())   # Google Ads (g-*) and Meta (m-*) pages for lp/google/ and lp/meta/
for name, html_ in pages.items():
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(html_)
print(len(pages), "pages built")
