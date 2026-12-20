import sys, csv, json
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data"))
from spectrum_data import ROWS, POP, FX, PKG, SRC, CAL
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

OUT = sys.argv[1]
F = "Arial"
wb = Workbook()
ws = wb.active
ws.title = "Spectrum"
hdr = ["Country", "Operator (licensee)", "Group today", "Band", "Frequencies (MHz)", "Duplex", "Block", "MHz total", "Award procedure",
       "Award year", "Award date", "Licence expiry", "Expiry note", "Expiry check", "Currency", "Price paid (local)", "Price level",
       "Package ID", "Package price (local)", "FX to EUR", "Population (m)", "Price paid (EUR)", "EUR per MHz per pop", "Source", "Source URL",
       "Second source URL", "Notes"]
ws.append(hdr)
n = len(ROWS) + 1
for i, r in enumerate(ROWS, start=2):
    ws.append([r["country"], r["operator"], r["group"], r["band"], r["freq"], r["duplex"], r["mhz_desc"], r["mhz"], r["award"],
               str(r["year"]), r["date"], r["expiry"], r["expiry_note"], r["expiry_check"], r["cur"], r["price"], r["level"],
               r["pkg"] or None, r["pkg_price"],
               f'=IF(O{i}="EUR",1,SUMIFS(\'Population & FX\'!$C$18:$C$30,\'Population & FX\'!$A$18:$A$30,O{i},\'Population & FX\'!$B$18:$B$30,J{i}))',
               f"=SUMIFS('Population & FX'!$C$2:$C$15,'Population & FX'!$A$2:$A$15,A{i},'Population & FX'!$B$2:$B$15,J{i})",
               f'=IF(P{i}="","",P{i}*T{i})',
               f'=IF(P{i}<>"",P{i}*T{i}/(H{i}*U{i}*1000000),S{i}*T{i}/(SUMIF($R$2:$R${n},R{i},$H$2:$H${n})*U{i}*1000000))',
               r["src_name"], r["src_url"], r["src_url2"] or None, r["notes"].strip()])
    for c in (16, 19, 22):
        ws.cell(i, c).number_format = '#,##0;(#,##0);-'
    ws.cell(i, 20).number_format = "0.0000"
    ws.cell(i, 21).number_format = "0.0"
    ws.cell(i, 23).number_format = "0.000"
    ws.cell(i, 25).hyperlink = r["src_url"]
    ws.cell(i, 25).font = Font(name=F, color="0563C1", underline="single")
    if r["src_url2"]:
        ws.cell(i, 26).hyperlink = r["src_url2"]
        ws.cell(i, 26).font = Font(name=F, color="0563C1", underline="single")

widths = [15, 28, 26, 12, 26, 8, 10, 10, 34, 10, 12, 13, 50, 30, 9, 16, 11, 11, 18, 10, 13, 16, 14, 50, 40, 30, 60]
for j, w in enumerate(widths, 1):
    ws.column_dimensions[get_column_letter(j)].width = w
for row in ws.iter_rows():
    for c in row:
        if c.font.color is None or c.font.color.rgb in (None, "FF000000"):
            c.font = Font(name=F, bold=(c.row == 1), color="FFFFFF" if c.row == 1 else None)
for c in ws[1]:
    c.fill = PatternFill("solid", fgColor="1A1817")
    c.alignment = Alignment(wrap_text=True, vertical="top")
ws.freeze_panes = "C2"
ws.auto_filter.ref = f"A1:{get_column_letter(len(hdr))}{n}"

# Population & FX
p = wb.create_sheet("Population & FX")
p.append(["Country", "Year", "Population (m)", "Source"])
for (c, y), (v, s_) in POP.items():
    p.append([c, str(y), v, s_])
pe = 1 + len(POP)
p.append([])
p.append(["Edit the blue numbers to change every price per MHz per pop. Populations are national statistics or Eurostat figures, rounded to 0.1m; France uses metropolitan France because the licences are metropolitan."])
fh = pe + 3
p.cell(fh, 1).value, p.cell(fh, 2).value, p.cell(fh, 3).value, p.cell(fh, 4).value = "Currency", "Year", "EUR per unit", "Source"
for k, ((cur, y), v) in enumerate(FX.items(), start=fh + 1):
    p.cell(k, 1).value, p.cell(k, 2).value, p.cell(k, 3).value, p.cell(k, 4).value = cur, str(y), v, "ECB euro reference rate, annual average for the award year (BGN: fixed peg)"
fe = fh + len(FX)
for row in p.iter_rows():
    for c in row:
        c.font = Font(name=F, bold=c.row in (1, fh))
for rr in list(range(2, pe + 1)) + list(range(fh + 1, fe + 1)):
    p.cell(rr, 3).font = Font(name=F, color="0000FF")
    p.cell(rr, 3).number_format = "0.0" if rr <= pe else "0.000000"
p.column_dimensions["A"].width = 16; p.column_dimensions["C"].width = 15; p.column_dimensions["D"].width = 60
for i in range(2, n + 1):
    ws.cell(i, 20).value = f"=IF(O{i}=\"EUR\",1,SUMIFS('Population & FX'!$C${fh+1}:$C${fe},'Population & FX'!$A${fh+1}:$A${fe},O{i},'Population & FX'!$B${fh+1}:$B${fe},J{i}))"
    ws.cell(i, 21).value = f"=SUMIFS('Population & FX'!$C$2:$C${pe},'Population & FX'!$A$2:$A${pe},A{i},'Population & FX'!$B$2:$B${pe},J{i})"
    ws.cell(i, 20).number_format = "0.000000"

# Packages
k = wb.create_sheet("Packages")
k.append(["Package ID", "Operator", "Award", "Price (local)", "Currency", "MHz in package (sum of rows)", "Note"])
for i, (pid, price) in enumerate(PKG.items(), start=2):
    rows = [r for r in ROWS if r["pkg"] == pid]
    k.append([pid, rows[0]["operator"], rows[0]["award"], price, rows[0]["cur"], f"=SUMIF(Spectrum!$R$2:$R${n},A{i},Spectrum!$H$2:$H${n})",
              "Regulator published one price for all bands won, so price per MHz per pop is averaged across the package."])
    k.cell(i, 4).number_format = "#,##0"
for row in k.iter_rows():
    for c in row:
        c.font = Font(name=F, bold=c.row == 1)
for col, w in zip("ABCDEFG", [12, 28, 36, 16, 9, 14, 80]):
    k.column_dimensions[col].width = w

# Sources
s = wb.create_sheet("Sources")
s.append(["Key", "Source", "URL"])
for key, (name, url) in SRC.items():
    s.append([key, name, url])
    s.cell(s.max_row, 3).hyperlink = url
for row in s.iter_rows():
    for c in row:
        c.font = Font(name=F, bold=c.row == 1, color="0563C1" if (c.column == 3 and c.row > 1) else None)
s.column_dimensions["A"].width = 8; s.column_dimensions["B"].width = 70; s.column_dimensions["C"].width = 100

# About & gaps
a = wb.create_sheet("About")
lines = [
 "European mobile spectrum tracker, v1 (20 Dec 2026)",
 "",
 "Scope: spectrum won in competitive awards since 2010 in the UK, Germany, France, Italy and Spain, plus the latest 5G awards in Poland, Czech Republic, Romania, Hungary and Bulgaria. One row per operator per band per award.",
 "Built from regulators' and ministries' own publications (Ofcom, BNetzA, Arcep, MIMIT, Spanish ministry, UKE, ČTÚ, ANCOM, NMHH, CRC). Where a figure comes from a press report of a regulator announcement, the Notes and Source say so. No paid databases used.",
 "Price per MHz per pop = price in EUR / (MHz total x population). MHz total counts both directions of paired (FDD) spectrum, e.g. 2x10 = 20 MHz.",
 "Price level 'Package' means the regulator published one price for several bands; the per-MHz figure is the package average.",
 "Expiry check says whether the expiry date was in the cited page or comes from the licence terms and still needs checking against the licence.",
 "",
 "Known gaps in v1:",
 "- Spectrum not won in these awards: 900/1800/2100 MHz legacy licences (UK 2000 3G auction, French and Italian renewals, Spanish 2011 auction, Italy 2011 auction).",
 "- Germany 2010: the allocation list does not show every unpaired block for Vodafone and O2.",
 "- UK 2018 3.4 GHz frequency positions and assignment-stage payments by operator.",
 "- France 2011/2015 and Italy 700 MHz exact frequency positions.",
 "- UK mmWave (26/40 GHz) award, Spain 26 GHz and 1.5 GHz awards, Italy 2011 auction, Germany 2010 unpaired 2 GHz.",
 "- Operator mergers since award (e.g. VodafoneThree in the UK, MasOrange in Spain) are shown in 'Group today' but holdings are not merged.",
 "- Eastern Europe: only the latest 5G-band awards so far; earlier 4G auctions (e.g. Poland 2015, Czech 2013/2016, Romania 2012/2015, Hungary 2014) not yet added. Czech 2020 licence expiry not stated in the source.",
 "- Poland 2023 prices come from a press report of UKE's results; verify against the UKE decisions.",
 "- Annual fees (UK ALF, French 1% of revenue, Italian and Spanish annual charges) are not included in price paid.",
]
for t in lines:
    a.append([t])
a.column_dimensions["A"].width = 150
for row in a.iter_rows():
    for c in row:
        c.font = Font(name=F, bold=c.row in (1, 9), size=13 if c.row == 1 else 10)
wb.move_sheet("About", offset=-4)
cs = wb.create_sheet("Upcoming awards", 2)
cs.append(["When", "Country", "Bands", "Type", "What is happening", "Source", "URL"])
for c in sorted(CAL, key=lambda x: x["sort"]):
    cs.append([c["when"], c["country"], c["bands"], c["kind"], c["what"], c["src"], c["url"]])
    cs.cell(cs.max_row, 7).hyperlink = c["url"]
cs.append([])
cs.append(["Checked 20 Dec 2026 against regulator pages. Two rows rely on press reports of regulator consultations and say so in the Source column."])
for row in cs.iter_rows():
    for c in row:
        c.font = Font(name=F, bold=c.row == 1, color="0563C1" if (c.column == 7 and c.row > 1 and c.value) else None)
        c.alignment = Alignment(wrap_text=True, vertical="top")
for col, w in zip("ABCDEFG", [30, 15, 30, 12, 70, 36, 50]):
    cs.column_dimensions[col].width = w
wb.save(OUT)
