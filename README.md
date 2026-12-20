# European spectrum tracker

A free, sourced table of mobile spectrum won at auction in the UK, Germany, France, Italy and Spain since 2010: band, MHz, price paid, price per MHz per pop, licence expiry, and a calendar of upcoming awards and renewals across Europe.

Every row cites the regulator's or ministry's own publication (Ofcom, Bundesnetzagentur, Arcep, MIMIT/AGCOM, Spain's digital ministry). Nothing is copied from paid databases.

## Layout

- `data/spectrum_data.py`: the data (licences, calendar, populations, FX, sources). Edit this.
- `templates/page.html`: the page template.
- `scripts/build.py`: builds `docs/` (the published site) including the Excel and CSV downloads.
- `docs/`: what GitHub Pages serves. Don't edit by hand; run the build.

## Rebuild

```
pip install openpyxl
python3 scripts/build.py
```

See `REFRESH.md` for the monthly refresh checklist.

## Licence

Data: CC BY 4.0, credit "European spectrum tracker". Underlying figures belong to the cited regulators.
