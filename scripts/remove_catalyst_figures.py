"""Replace the Catalyst Fund I figures on the portfolio page with qualitative wording.

Runs automatically on Dec 31 (see .github/workflows/deploy.yml) and is idempotent:
once the marked blocks are gone, running it again changes nothing.
"""
import re
import sys
from pathlib import Path

page = Path(sys.argv[1] if len(sys.argv) > 1 else "index.html")
html = page.read_text(encoding="utf-8")

FIGS = (
    '<div class="figs"><div>Strategy<b>VA / GSA leases</b></div>'
    '<div>Vehicle<b>First-time fund</b></div>'
    '<div>Structure<b>Pref + carry</b></div></div>'
)
new = re.sub(r"<!--CATALYST-FIGS-START-->.*?<!--CATALYST-FIGS-END-->", FIGS, html, flags=re.S)
new = re.sub(r"\s*<!--CATALYST-NOTE-START-->.*?<!--CATALYST-NOTE-END-->", "", new, flags=re.S)
for banned in ("$50–100M", "8% pref, 20% carry", "14–16%"):
    assert banned not in new, f"figure still present: {banned}"

if new != html:
    page.write_text(new, encoding="utf-8")
    print("Catalyst figures removed")
else:
    print("Nothing to remove")
