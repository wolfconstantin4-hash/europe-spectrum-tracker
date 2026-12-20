# Monthly refresh checklist

1. Calendar (`CAL` in `data/spectrum_data.py`): re-check each entry's source; update dates and status; remove events that have happened and add new ones (search regulator sites: Ofcom, BNetzA, Arcep, AGCOM/MIMIT, Spanish ministry, BAKOM, EETT, ČTÚ, ComReg, and others in Europe).
2. Licences (`R` rows): when an auction or renewal in a covered country completes, add one row per operator per band from the regulator's results page. Primary sources only, never PolicyTracker, GSMA Intelligence or similar.
3. Update expiry dates where a renewal decision changed them, and keep the `expiry_check` flag honest.
4. Bump `UPDATED`, run `python3 scripts/build.py`, check the headline in `templates/page.html` still matches the data, commit and push to `main`.
5. Alert email: if anything changed (new auction announced, results published, renewal decided, licence expiring within 12 months), draft a short alert (subject + 3-6 bullets, each with the regulator link and a link back to the site) and put it in front of Constantin for approval. Never send it without his yes. If nothing changed, skip the email.
