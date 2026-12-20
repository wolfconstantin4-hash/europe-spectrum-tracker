"""Build the static site into docs/: index.html, CSV and Excel downloads.
Usage: python3 scripts/build.py   (then optionally recalc the xlsx with LibreOffice)"""
import csv, json, os, subprocess, sys, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "data"))
from spectrum_data import ROWS, CAL, UPDATED, SIGNUP_EMBED_URL
import html as H

KEEP = ["country", "operator", "group", "band", "freq", "duplex", "mhz_desc", "mhz", "award", "year", "date", "expiry", "expiry_note",
        "expiry_check", "cur", "price", "level", "pkg", "pkg_price", "pkg_price_eur", "price_eur", "eur_mhz_pop", "pop", "src_name", "src_url", "src_url2", "notes"]
docs = os.path.join(ROOT, "docs")
os.makedirs(os.path.join(docs, "downloads"), exist_ok=True)
rows = [{k: r[k] for k in KEEP} for r in ROWS]
with open(os.path.join(docs, "downloads", "european-spectrum-tracker.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, KEEP); w.writeheader(); w.writerows(rows)
subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "build_xlsx.py"), os.path.join(docs, "downloads", "european-spectrum-tracker.xlsx")], check=True)
j = lambda x: json.dumps(x, ensure_ascii=False).replace("</", "<\\/")
d = datetime.date.fromisoformat(UPDATED)
html = open(os.path.join(ROOT, "templates", "page.html"), encoding="utf-8").read()
signup = ""
if SIGNUP_EMBED_URL:
    signup = (f'<section class="band alert" id="alerts"><div class="wrap"><div><h2>Get spectrum alerts by email</h2>'
              '<p>A short email when an auction is announced, results come out or a licence renewal is decided. Free, about once a month.</p></div>'
              f'<iframe src="{H.escape(SIGNUP_EMBED_URL)}" title="Subscribe to spectrum alerts" loading="lazy"></iframe></div></section>')
html = html.replace("__SIGNUP__", signup)
html = html.replace("__DATA__", j(rows)).replace("__CAL__", j(sorted(CAL, key=lambda c: c["sort"]))).replace("__UPDATED_LONG__", f"{d.day} {d:%B %Y}").replace("__YEAR__", str(d.year))
open(os.path.join(docs, "index.html"), "w", encoding="utf-8").write(html)
open(os.path.join(docs, ".nojekyll"), "w").close()
print(f"Built {len(rows)} licences, {len(CAL)} calendar entries, updated {UPDATED}")
