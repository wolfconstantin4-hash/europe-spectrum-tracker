"""European mobile spectrum tracker, v1 data. Every row comes from a regulator/ministry publication (see SRC)."""

UPDATED = "2026-12-20"  # bump on every refresh
# beehiiv subscribe-form embed URL, e.g. "https://embeds.beehiiv.com/<form-id>?slim=true". Empty = signup section hidden.
SIGNUP_EMBED_URL = ""

SRC = {
 "UK13": ("Ofcom, 800 MHz and 2.6 GHz award final results (Mar 2013)", "https://www.ofcom.org.uk/siteassets/resources/documents/spectrum/spectrum-information/4g-final-results.pdf"),
 "UK18": ("Ofcom media release, results of auction for mobile airwaves (5 Apr 2018)", "https://www.ofcom.org.uk/about-ofcom/latest/media/media-releases/2018/results-auction-mobile-airwaves"),
 "UK21": ("Ofcom, 700 MHz and 3.6-3.8 GHz principal stage results (Mar 2021)", "https://www.ofcom.org.uk/__data/assets/pdf_file/0017/216107/publication-ps-results-reg-49.pdf"),
 "UK21F": ("Ofcom, final spectrum auction results (27 Apr 2021)", "https://www.ofcom.org.uk/news-centre/2021/final-spectrum-auction-results"),
 "DE10": ("Bundesnetzagentur, Frequenzvergabeverfahren 2010", "https://www.bundesnetzagentur.de/DE/Fachthemen/Telekommunikation/Breitband/MobilesBreitband/Frequenzauktion/Z_Auktion2010.html"),
 "DE15": ("Bundesnetzagentur, Mobile Broadband Project 2016 (2015 auction)", "https://bundesnetzagentur.de/EN/Areas/Telecommunications/FrequencyManagement/ElectronicCommunicationsServices/MobileBroadbandProject2016/project2016_node.html"),
 "DE19": ("Bundesnetzagentur press release, spectrum auction comes to an end (12 Jun 2019)", "https://bundesnetzagentur.de/SharedDocs/Pressemitteilungen/EN/2019/20190612_spectrumauctionends.html"),
 "DE25": ("Bundesnetzagentur press release, extends mobile spectrum subject to conditions (24 Mar 2025)", "https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/EN/2025/20250324_frequenzen.html"),
 "FR26": ("Arcep, results of 4G licences in the 2.6 GHz band (Sep 2011)", "https://en.arcep.fr/news/press-releases/view/n/arcep-publishes-the-results-of-the-awards-procedure-for-4g-licences-in-the-26-ghz-frequency-band.html"),
 "FR800": ("Arcep, results of 4G licences in the 800 MHz band (Dec 2011)", "https://en.arcep.fr/news/press-releases/view/n/arcep-publishes-the-results-of-the-allocation-procedure-for-4g-mobile-licences-in-the-800-mhz-band-the-digital-dividend.html"),
 "FR700": ("Arcep, final results of the 700 MHz allocation procedure (Nov 2015)", "https://en.arcep.fr/news/press-releases/view/n/final-results-of-the-allocation-procedure.html"),
 "FR35": ("Arcep decision 2020-1160, 3.4-3.8 GHz results", "https://www.arcep.fr/uploads/tx_gsavis/20-1160.pdf"),
 "IT18": ("MIMIT (ex-MISE), Bando 5G: award decree and bidding sessions (Oct 2018)", "https://www.mimit.gov.it/it/comunicazioni/servizi-alle-imprese/tecnologia-5g/bando-5g"),
 "ES18": ("Ministerio de Economía, signed result of 3600-3800 MHz auction (Jul 2018)", "https://avance.digital.gob.es/es-es/notasprensa/Documents/resultados-subasta-banda%203600-3800/firmado-resultado-subasta-3600-3800-MHz.pdf"),
 "PL23": ("Money.pl report of UKE 3.4-3.8 GHz auction results (18 Oct 2023); blocks confirmed in UKE 2023 activity report", "https://www.money.pl/gospodarka/aukcja-5g-rozstrzygnieta-uke-do-budzetu-trafi-1-9-mld-zl-6953507284757408a.html"),
 "PL23B": ("UKE, report on the President's 2023 activity plan", "https://bip.uke.gov.pl/download/gfx/bip/pl/defaultaktualnosci/14/31/1/sprawozdanie_z_wykonania_planu_dzialalnosci_prezesa_uke_za_rok_2023.pdf"),
 "CZ20": ("ČTÚ, report on the course and results of the 700 MHz / 3.4-3.6 GHz selection procedure (4 Mar 2021)", "https://ctu.gov.cz/sites/default/files/obsah/ctu/sdeleni-o-vydani-zpravy-o-prubehu-vysledcich-vyberoveho-rizeni-za-ucelem-udeleni-prav-k-vyuzivani/obrazky/20210304-zpravaoprubehuavysledcichvyberovehorizenisigned.pdf"),
 "RO22": ("ANCOM press release, this year's spectrum auction wraps up (Nov 2022)", "https://www.ancom.ro/en/this-years-spectrum-auction-wraps-up_6706"),
 "HU20": ("NMHH decision UF/19180-197/2019 on the 5G auction result (Mar 2020)", "https://english.nmhh.hu/document/211268/UF_19180_197_2019_hatarozat_5G_arveres_eredmeny.pdf"),
 "BG21": ("CRC, completed auction for the 3.6 GHz band (6 Apr 2021)", "https://www.crc.bg/en/news/1379/the-communications-regulation-commission-has-completed-an-auction-procedure-for-granting-authorizations-for-use-of-individually-assigned-scarce-resource-radio-frequency-spectrum-in-the-3-6-g-hz-band"),
 "ES21": ("Ministerio de Asuntos Económicos press note, 700 MHz auction (21 Jul 2021)", "https://television.digital.gob.es/ayuda-ciudadano/sala-prensa/Documents/210721_np_%20subasta_700_Mhz.pdf"),
}

# Packages: where the regulator published one price for several bands.
PKG = {
 "UK13-EE": 588_876_000, "UK13-VOD": 802_860_143, "UK13-BT": 201_537_179,
 "DE10-VOD": 1_422_503_000, "DE10-O2": 1_378_605_000, "DE10-DT": 1_299_893_000, "DE10-EP": 283_645_000,
 "RO22-ORA": 264_607_669, "RO22-VOD": 122_503_374, "RO22-RCS": 45_500_000,
 "DE15-O2": 1_198_238_000, "DE15-DT": 1_792_156_000, "DE15-VOD": 2_090_842_000,
}

UK_EXP_NOTE = "Ofcom licences are indefinite; after the minimum term Ofcom can charge annual licence fees and revoke on 5 years' notice."
V = "Stated in cited source"
L = "From licence terms, not in cited page: verify"

# columns: country, operator, group, band, freq, duplex, mhz_desc, mhz, award, year, date, expiry, expiry_note, expiry_check, cur, price, pkg, src, notes
R = []
def r(*a): R.append(a)

# ---------------- UK ----------------
for op, grp, band, fq, dup, d, m, pk, pr, nt in [
 ("EE", "BT Group", "800 MHz", "796-801 / 837-842", "FDD", "2x5", 10, "UK13-EE", None, ""),
 ("EE", "BT Group", "2.6 GHz", "2535-2570 / 2655-2690", "FDD", "2x35", 70, "UK13-EE", None, ""),
 ("Hutchison 3G UK (Three)", "CK Hutchison (now VodafoneThree)", "800 MHz", "791-796 / 832-837", "FDD", "2x5", 10, "", 225_000_000, ""),
 ("Telefónica UK (O2)", "Virgin Media O2", "800 MHz", "811-821 / 852-862", "FDD", "2x10", 20, "", 550_000_000, "Lot carried 98% indoor coverage obligation."),
 ("Vodafone", "Vodafone (now VodafoneThree)", "800 MHz", "801-811 / 842-852", "FDD", "2x10", 20, "UK13-VOD", None, ""),
 ("Vodafone", "Vodafone (now VodafoneThree)", "2.6 GHz", "2500-2520 / 2620-2640", "FDD", "2x20", 40, "UK13-VOD", None, ""),
 ("Vodafone", "Vodafone (now VodafoneThree)", "2.6 GHz", "2570-2595", "TDD", "25", 25, "UK13-VOD", None, ""),
 ("Niche Spectrum Ventures (BT)", "BT Group", "2.6 GHz", "2520-2535 / 2640-2655", "FDD", "2x15", 30, "UK13-BT", None, ""),
 ("Niche Spectrum Ventures (BT)", "BT Group", "2.6 GHz", "2595-2620", "TDD", "25", 25, "UK13-BT", None, ""),
]:
    r("United Kingdom", op, grp, band, fq, dup, d, m, "Ofcom 4G auction (CCA)", 2013, "2013-02-20", "2033-02-28", "Indefinite; 20-year minimum term. " + UK_EXP_NOTE, L, "GBP", pr, pk, "UK13", nt + " Prices include assignment-stage payments.")

for op, grp, band, fq, dup, m, pr in [
 ("Telefónica UK (O2)", "Virgin Media O2", "2.3 GHz", "2350-2390", "TDD", 40, 205_896_000),
 ("Telefónica UK (O2)", "Virgin Media O2", "3.4 GHz", "", "TDD", 40, 317_720_000),
 ("EE", "BT Group", "3.4 GHz", "", "TDD", 40, 302_592_000),
 ("Hutchison 3G UK (Three)", "CK Hutchison (now VodafoneThree)", "3.4 GHz", "", "TDD", 20, 151_296_000),
 ("Vodafone", "Vodafone (now VodafoneThree)", "3.4 GHz", "", "TDD", 50, 378_240_000),
]:
    r("United Kingdom", op, grp, band, fq, dup, str(m), m, "Ofcom 2.3 / 3.4 GHz auction (SMRA)", 2018, "2018-04-05", "2038-04", "Indefinite; 20-year minimum term. " + UK_EXP_NOTE, L, "GBP", pr, "", "UK18", "Principal-stage price; assignment stage added about £14m across all winners (not split here). Frequency position within 3410-3580 MHz not in cited source.")

for op, grp, band, fq, dup, d, m, pr in [
 ("EE", "BT Group", "700 MHz", "723-733 / 778-788", "FDD", "2x10", 20, 280_000_000),
 ("EE", "BT Group", "700 MHz", "738-758", "SDL", "20", 20, 4_000_000),
 ("EE", "BT Group", "3.6-3.8 GHz", "3680-3720", "TDD", "40", 40, 168_000_000),
 ("Hutchison 3G UK (Three)", "CK Hutchison (now VodafoneThree)", "700 MHz", "713-723 / 768-778", "FDD", "2x10", 20, 280_000_000),
 ("Telefónica UK (O2)", "Virgin Media O2", "700 MHz", "703-713 / 758-768", "FDD", "2x10", 20, 280_000_000),
 ("Telefónica UK (O2)", "Virgin Media O2", "3.6-3.8 GHz", "3760-3800", "TDD", "40", 40, 168_000_000),
 ("Vodafone", "Vodafone (now VodafoneThree)", "3.6-3.8 GHz", "3720-3760", "TDD", "40", 40, 176_400_000),
]:
    r("United Kingdom", op, grp, band, fq, dup, d, m, "Ofcom 700 MHz / 3.6-3.8 GHz auction (clock)", 2021, "2021-04-27", "2041-04", "Indefinite; 20-year minimum term. " + UK_EXP_NOTE, L, "GBP", pr, "", "UK21", "Principal-stage price. Frequencies from Ofcom final results (27 Apr 2021); assignment stage added about £23m across all winners.")

# ---------------- Germany ----------------
DE10X = "2030-12-31"
DE10N = "Originally to 31 Dec 2025; BNetzA extended 800/1800/2600 MHz rights by five years (24 Mar 2025), with coverage duties and spectrum access for 1&1."
for op, grp, band, fq, dup, d, m, pk, exp, en, ck in [
 ("Telefónica Germany (O2)", "Telefónica", "800 MHz", "791-801 / 832-842", "FDD", "2x10", 20, "DE10-O2", DE10X, DE10N, V),
 ("Vodafone", "Vodafone", "800 MHz", "801-811 / 842-852", "FDD", "2x10", 20, "DE10-VOD", DE10X, DE10N, V),
 ("Telekom Deutschland", "Deutsche Telekom", "800 MHz", "811-821 / 852-862", "FDD", "2x10", 20, "DE10-DT", DE10X, DE10N, V),
 ("Telekom Deutschland", "Deutsche Telekom", "1800 MHz", "1710-1725 / 1805-1820", "FDD", "2x15", 30, "DE10-DT", DE10X, DE10N, V),
 ("E-Plus (Erste MVV)", "Telefónica (acquired 2014)", "1800 MHz", "1730.1-1735.1 / 1825.1-1830.1 and 1758.1-1763.1 / 1853.1-1858.1", "FDD", "2x10", 20, "DE10-EP", DE10X, DE10N, V),
 ("Vodafone", "Vodafone", "2 GHz", "1930.2-1935.15 / 2120.2-2125.15", "FDD", "2x4.95", 9.9, "DE10-VOD", "2020-12-31", "2 GHz rights from 2010 ran to end-2020; band re-auctioned in 2019.", L),
 ("E-Plus (Erste MVV)", "Telefónica (acquired 2014)", "2 GHz", "1935.15-1940.1 / 2125.15-2130.1 and 1950-1954.95 / 2140-2144.95", "FDD", "2x9.9", 19.8, "DE10-EP", "2020-12-31", "2 GHz rights from 2010 ran to end-2020; band re-auctioned in 2019.", L),
 ("Telefónica Germany (O2)", "Telefónica", "2 GHz", "1954.95-1959.9 / 2144.95-2149.9", "FDD", "2x4.95", 9.9, "DE10-O2", "2020-12-31", "2 GHz rights from 2010 ran to end-2020; band re-auctioned in 2019.", L),
 ("Vodafone", "Vodafone", "2.6 GHz", "2500-2520 / 2620-2640", "FDD", "2x20", 40, "DE10-VOD", DE10X, DE10N, V),
 ("Telekom Deutschland", "Deutsche Telekom", "2.6 GHz", "2520-2540 / 2640-2660", "FDD", "2x20", 40, "DE10-DT", DE10X, DE10N, V),
 ("Telekom Deutschland", "Deutsche Telekom", "2.6 GHz", "2605-2610", "TDD", "5", 5, "DE10-DT", DE10X, DE10N, V),
 ("E-Plus (Erste MVV)", "Telefónica (acquired 2014)", "2.6 GHz", "2540-2550 / 2660-2670", "FDD", "2x10", 20, "DE10-EP", DE10X, DE10N, V),
 ("E-Plus (Erste MVV)", "Telefónica (acquired 2014)", "2.6 GHz", "2570-2580", "TDD", "10", 10, "DE10-EP", DE10X, DE10N, V),
 ("Telefónica Germany (O2)", "Telefónica", "2.6 GHz", "2550-2570 / 2670-2690", "FDD", "2x20", 40, "DE10-O2", DE10X, DE10N, V),
 ("Telefónica Germany (O2)", "Telefónica", "2.6 GHz", "2610-2620", "TDD", "10", 10, "DE10-O2", DE10X, DE10N, V),
]:
    r("Germany", op, grp, band, fq, dup, d, m, "BNetzA 2010 multiband auction (SMRA)", 2010, "2010-05-20", exp, en, ck, "EUR", None, pk, "DE10",
      "Package price per operator. BNetzA's allocation list does not show every unpaired block (Vodafone won 12 blocks, O2 11), so package MHz is understated and price per MHz per pop overstated for those two." if op.startswith(("Vodafone", "Telef")) else "Package price per operator.")

DE15N = "Rights run to 31 Dec 2033; 900/1800 MHz usable from 1 Jan 2017."
for op, grp, band, dup, d, m, pk in [
 ("Telefónica Germany (O2)", "Telefónica", "700 MHz", "FDD", "2x10", 20, "DE15-O2"),
 ("Telefónica Germany (O2)", "Telefónica", "900 MHz", "FDD", "2x10", 20, "DE15-O2"),
 ("Telefónica Germany (O2)", "Telefónica", "1800 MHz", "FDD", "2x10", 20, "DE15-O2"),
 ("Telekom Deutschland", "Deutsche Telekom", "700 MHz", "FDD", "2x10", 20, "DE15-DT"),
 ("Telekom Deutschland", "Deutsche Telekom", "900 MHz", "FDD", "2x15", 30, "DE15-DT"),
 ("Telekom Deutschland", "Deutsche Telekom", "1800 MHz", "FDD", "2x15", 30, "DE15-DT"),
 ("Telekom Deutschland", "Deutsche Telekom", "1.5 GHz", "SDL", "20", 20, "DE15-DT"),
 ("Vodafone", "Vodafone", "700 MHz", "FDD", "2x10", 20, "DE15-VOD"),
 ("Vodafone", "Vodafone", "900 MHz", "FDD", "2x10", 20, "DE15-VOD"),
 ("Vodafone", "Vodafone", "1800 MHz", "FDD", "2x25", 50, "DE15-VOD"),
 ("Vodafone", "Vodafone", "1.5 GHz", "SDL", "20", 20, "DE15-VOD"),
]:
    r("Germany", op, grp, band, "", dup, d, m, "BNetzA 2015 multiband auction (SMRA)", 2015, "2015-06-19", "2033-12-31", DE15N, L, "EUR", None, pk, "DE15", "Package price per operator; frequency positions not in cited page.")

DE19N = "Rights run to 31 Dec 2040; some 2 GHz blocks usable only from 2021 or 2026."
for op, grp, band, dup, d, m, pr in [
 ("1&1 (Drillisch Netz)", "United Internet", "2 GHz", "FDD", "2x10", 20, 334_997_000),
 ("1&1 (Drillisch Netz)", "United Internet", "3.6 GHz", "TDD", "50", 50, 735_190_000),
 ("Telefónica Germany (O2)", "Telefónica", "2 GHz", "FDD", "2x10", 20, 381_104_000),
 ("Telefónica Germany (O2)", "Telefónica", "3.6 GHz", "TDD", "70", 70, 1_043_728_000),
 ("Telekom Deutschland", "Deutsche Telekom", "2 GHz", "FDD", "2x20", 40, 851_520_000),
 ("Telekom Deutschland", "Deutsche Telekom", "3.6 GHz", "TDD", "90", 90, 1_323_423_000),
 ("Vodafone", "Vodafone", "2 GHz", "FDD", "2x20", 40, 806_501_000),
 ("Vodafone", "Vodafone", "3.6 GHz", "TDD", "90", 90, 1_073_188_000),
]:
    r("Germany", op, grp, band, "", dup, d, m, "BNetzA 2019 5G auction (SMRA)", 2019, "2019-06-12", "2040-12-31", DE19N, L, "EUR", pr, "", "DE19", "2 GHz figures are BNetzA's corrected ones.")

# ---------------- France (metropolitan) ----------------
for op, grp, d, m, pr in [
 ("Bouygues Telecom", "Bouygues", "2x15", 30, 228_011_012), ("Free Mobile", "Iliad", "2x20", 40, 271_000_000),
 ("Orange France", "Orange", "2x20", 40, 287_118_501), ("SFR", "Altice France", "2x15", 30, 150_000_000)]:
    r("France", op, grp, "2.6 GHz", "", "FDD", d, m, "Arcep 2.6 GHz beauty contest + bids", 2011, "2011-09-22", "2031-10", "20-year licence from Oct 2011.", L, "EUR", pr, "", "FR26", "")
for op, grp, m, pr in [("Bouygues Telecom", "Bouygues", 20, 683_087_000), ("SFR", "Altice France", 20, 1_065_000_000), ("Orange France", "Orange", 20, 891_000_005)]:
    r("France", op, grp, "800 MHz", "", "FDD", "2x10", m, "Arcep 800 MHz award (sealed bids)", 2011, "2011-12-22", "2032-01", "20-year licence from Jan 2012.", L, "EUR", pr, "", "FR800", "SFR won blocks B+C." if op == "SFR" else "")
for op, grp, d, m, pr, pos in [
 ("SFR", "Altice France", "2x5", 10, 466_000_000, "1st (lowest)"), ("Orange France", "Orange", "2x10", 20, 933_078_323, "2nd"),
 ("Bouygues Telecom", "Bouygues", "2x5", 10, 467_164_000, "3rd"), ("Free Mobile", "Iliad", "2x10", 20, 932_734_001, "4th (highest)")]:
    r("France", op, grp, "700 MHz", "Position " + pos, "FDD", d, m, "Arcep 700 MHz auction (clock)", 2015, "2015-11-18", "2035-12", "20-year licence from Dec 2015.", L, "EUR", pr, "", "FR700", "Plus 1% of revenue from the band each year.")
for op, grp, fq, m, pr in [
 ("SFR", "Altice France", "3490-3570", 80, 728_000_000), ("Bouygues Telecom", "Bouygues", "3570-3640", 70, 602_000_000),
 ("Free Mobile", "Iliad", "3640-3710", 70, 605_096_245), ("Orange France", "Orange", "3710-3800", 90, 854_000_000)]:
    r("France", op, grp, "3.4-3.8 GHz", fq, "TDD", str(m), m, "Arcep 3.5 GHz award (fixed block + clock)", 2020, "2020-11-12", "2035-11", "15-year initial term (stated in decision).", V, "EUR", pr, "", "FR35", "€350m fixed 50 MHz block + auction + positioning; plus 1% of band revenue yearly.")

# ---------------- Italy ----------------
ITN = "Rights to 31 Dec 2037; 700 MHz usable from Jul 2022 after TV clearance."
for op, grp, band, dup, d, m, pr, nt in [
 ("Iliad Italia", "Iliad", "700 MHz", "FDD", "2x10", 20, 676_472_792, "Block reserved for a new entrant."),
 ("TIM", "Telecom Italia", "700 MHz", "FDD", "2x10", 20, 680_200_000, ""),
 ("Vodafone Italia", "Vodafone (now Swisscom/Fastweb)", "700 MHz", "FDD", "2x10", 20, 683_236_396, ""),
 ("TIM", "Telecom Italia", "3.6-3.8 GHz", "TDD", "80", 80, 1_694_000_000, ""),
 ("Vodafone Italia", "Vodafone (now Swisscom/Fastweb)", "3.6-3.8 GHz", "TDD", "80", 80, 1_685_000_000, ""),
 ("Iliad Italia", "Iliad", "3.6-3.8 GHz", "TDD", "20", 20, 483_900_000, ""),
 ("Wind Tre", "CK Hutchison", "3.6-3.8 GHz", "TDD", "20", 20, 483_920_000, ""),
 ("TIM", "Telecom Italia", "26 GHz", "TDD", "200", 200, 33_020_000, ""),
 ("Vodafone Italia", "Vodafone (now Swisscom/Fastweb)", "26 GHz", "TDD", "200", 200, 32_586_535, ""),
 ("Iliad Italia", "Iliad", "26 GHz", "TDD", "200", 200, 32_900_000, ""),
 ("Wind Tre", "CK Hutchison", "26 GHz", "TDD", "200", 200, 32_586_535, ""),
 ("Fastweb", "Swisscom", "26 GHz", "TDD", "200", 200, 32_600_000, ""),
]:
    r("Italy", op, grp, band, "", dup, d, m, "MISE 5G multiband auction", 2018, "2018-10-02", "2037-12-31", ITN, L, "EUR", pr, "", "IT18",
      (nt + " Per-lot amounts transcribed from the award decree as reported; check against the decree PDF linked on the cited page.").strip())

# ---------------- Spain ----------------
for op, grp, m, pr in [("Vodafone España", "Zegona", 90, 198_141_528.48), ("Orange España", "MasOrange", 60, 132_044_533.56), ("Telefónica (Movistar)", "Telefónica", 50, 107_462_458.60)]:
    r("Spain", op, grp, "3.6-3.8 GHz", "", "TDD", str(m), m, "Ministry 3.6-3.8 GHz auction (SMRA)", 2018, "2018-07-24", "2038", "20-year concession.", L, "EUR", pr, "", "ES18", "Band later defragmented with existing 3.4-3.6 GHz holdings.")
for op, grp, d, pr, nt in [("Telefónica (Movistar)", "Telefónica", "2x10", 310_089_000, "Block 1."), ("Vodafone España", "Zegona", "2x10", 350_000_000, "Block 2."), ("Orange España", "MasOrange", "2x5 + 2x5", 350_000_000, "Blocks 3 and 4 at €175m each.")]:
    r("Spain", op, grp, "700 MHz", "", "FDD", d, 20, "Ministry 700 MHz auction (SMRA)", 2021, "2021-07-21", "2041", "20 years, extendable to 40 (stated in source).", V, "EUR", pr, "", "ES21", nt + " The 15 MHz of SDL went unsold.")


# ---------------- Poland ----------------
for op, grp, fq, pr in [("Polkomtel (Plus)", "Cyfrowy Polsat", "3400-3500", 450_000_000), ("P4 (Play)", "Iliad", "3500-3600", 487_095_000),
                        ("Orange Polska", "Orange", "3600-3700", 487_095_000), ("T-Mobile Polska", "Deutsche Telekom", "3700-3800", 496_837_000)]:
    r("Poland", op, grp, "3.4-3.8 GHz", fq, "TDD", "100", 100, "UKE 3.4-3.8 GHz auction (clock)", 2023, "2023-10-18", "2038-12-31", "15-year reservation from Dec 2023.", L, "PLN", pr, "", "PL23",
      "Prices from a press report of UKE's announced results; blocks confirmed in UKE's 2023 activity report.")

# ---------------- Czech Republic ----------------
for op, grp, band, fq, dup, d, m, pr in [
 ("O2 Czech Republic", "PPF", "700 MHz", "703-713 / 758-768", "FDD", "2x10", 20, 1_190_000_000),
 ("T-Mobile Czech Republic", "Deutsche Telekom", "700 MHz", "713-723 / 768-778", "FDD", "2x10", 20, 1_400_000_000),
 ("Vodafone Czech Republic", "Vodafone", "700 MHz", "723-733 / 778-788", "FDD", "2x10", 20, 1_400_000_000),
 ("CentroNet", "CentroNet", "3.4-3.6 GHz", "3400-3480", "TDD", "80", 80, 628_000_000),
 ("T-Mobile Czech Republic", "Deutsche Telekom", "3.4-3.6 GHz", "3480-3540", "TDD", "60", 60, 490_000_000),
 ("O2 Czech Republic", "PPF", "3.4-3.6 GHz", "3540-3560", "TDD", "20", 20, 152_000_000),
 ("Vodafone Czech Republic", "Vodafone", "3.4-3.6 GHz", "3560-3580", "TDD", "20", 20, 168_000_000),
 ("Nordic Telecom 5G", "Nordic Telecom", "3.4-3.6 GHz", "3580-3600", "TDD", "20", 20, 168_000_000),
]:
    r("Czech Republic", op, grp, band, fq, dup, d, m, "ČTÚ 700 MHz / 3.4-3.6 GHz auction", 2020, "2020-11-13", "Not stated", "Validity not given in the cited report.", L, "CZK", pr, "", "CZ20", "Prices rounded to CZK millions as published.")

# ---------------- Romania ----------------
for op, grp, band, dup, d, m, pk, exp, en in [
 ("Orange Romania", "Orange", "700 MHz", "FDD", "2x10", 20, "RO22-ORA", "2047-12-31", "25 years from 1 Jan 2023."),
 ("Orange Romania", "Orange", "1.5 GHz", "SDL", "40", 40, "RO22-ORA", "2047-12-31", "25 years from 1 Jan 2023."),
 ("Orange Romania", "Orange", "3.4-3.8 GHz", "TDD", "160", 160, "RO22-ORA", "2047-12-31", "22 years from 1 Jan 2026."),
 ("Vodafone Romania", "Vodafone", "700 MHz", "FDD", "2x5", 10, "RO22-VOD", "2047-12-31", "25 years from 1 Jan 2023."),
 ("Vodafone Romania", "Vodafone", "3.4-3.8 GHz", "TDD", "100", 100, "RO22-VOD", "2047-12-31", "22 years from 1 Jan 2026."),
 ("RCS & RDS (Digi)", "Digi Communications", "2.6 GHz", "FDD", "2x20", 40, "RO22-RCS", "2029-04-05", "1 Jan 2023 to 5 Apr 2029."),
 ("RCS & RDS (Digi)", "Digi Communications", "3.4-3.8 GHz", "TDD", "50", 50, "RO22-RCS", "2047-12-31", "22 years from 1 Jan 2026."),
]:
    r("Romania", op, grp, band, "", dup, d, m, "ANCOM multiband auction", 2022, "2022-11-15", exp, en, V, "EUR", None, pk, "RO22", "Package price per operator; Telekom Romania did not bid.")

# ---------------- Hungary ----------------
for op, grp, band, fq, dup, d, m, pr in [
 ("Magyar Telekom", "Deutsche Telekom", "700 MHz", "708-718 / 763-773", "FDD", "2x10", 20, 26_000_000_000),
 ("Magyar Telekom", "Deutsche Telekom", "2.1 GHz", "1970-1980 / 2160-2170", "FDD", "2x10", 20, 8_440_000_000),
 ("Magyar Telekom", "Deutsche Telekom", "3.6 GHz", "3540-3660", "TDD", "120", 120, 19_800_000_000),
 ("Vodafone Hungary (One)", "4iG", "700 MHz", "718-728 / 773-783", "FDD", "2x10", 20, 26_000_000_000),
 ("Vodafone Hungary (One)", "4iG", "2.1 GHz", "1965-1970 / 2155-2160", "FDD", "2x5", 10, 4_400_000_000),
 ("Vodafone Hungary (One)", "4iG", "3.6 GHz", "3490-3540", "TDD", "50", 50, 8_250_000_000),
 ("Telenor Hungary (Yettel)", "PPF", "700 MHz", "728-733 / 783-788", "FDD", "2x5", 10, 12_500_000_001),
 ("Telenor Hungary (Yettel)", "PPF", "3.6 GHz", "3660-3800", "TDD", "140", 140, 23_100_000_000),
]:
    r("Hungary", op, grp, band, fq, dup, d, m, "NMHH 5G auction", 2020, "2020-03-26", "2035", "15 years from payment, extendable once by 5 years without auction.", L, "HUF", pr, "", "HU20", "")

# ---------------- Bulgaria ----------------
for op, grp, fq, pr in [("A1 Bulgaria", "Telekom Austria", "3600-3700", 4_700_000), ("Vivacom (BTC)", "United Group", "3700-3800", 4_600_000), ("Telenor Bulgaria (Yettel)", "PPF", "3500-3600", 4_100_000)]:
    r("Bulgaria", op, grp, "3.6 GHz", fq, "TDD", "100", 100, "CRC 3.6 GHz auction", 2021, "2021-04-06", "2041", "20-year authorisation.", V, "BGN", pr, "", "BG21", "")

COLS = ["country", "operator", "group", "band", "freq", "duplex", "mhz_desc", "mhz", "award", "year", "date", "expiry", "expiry_note", "expiry_check", "cur", "price", "pkg", "src", "notes"]
ROWS = [dict(zip(COLS, x)) for x in R]

# Population (millions) used for price per MHz per pop, and FX to EUR.
POP = {
 ("United Kingdom", 2013): (64.1, "ONS mid-2013 estimate"), ("United Kingdom", 2018): (66.4, "ONS mid-2018 estimate"), ("United Kingdom", 2021): (67.0, "ONS mid-2021 estimate"),
 ("Germany", 2010): (81.8, "Destatis/Eurostat 1 Jan 2010 (pre-2011-census basis)"), ("Germany", 2015): (81.2, "Eurostat 1 Jan 2015"), ("Germany", 2019): (83.0, "Eurostat 1 Jan 2019"),
 ("France", 2011): (63.1, "INSEE 1 Jan 2011, metropolitan France"), ("France", 2015): (64.3, "INSEE 1 Jan 2015, metropolitan France"), ("France", 2020): (64.9, "INSEE 1 Jan 2020, metropolitan France"),
 ("Italy", 2018): (60.5, "ISTAT 1 Jan 2018"),
 ("Poland", 2023): (36.8, "Eurostat 1 Jan 2023"), ("Czech Republic", 2020): (10.7, "Eurostat 1 Jan 2020"), ("Romania", 2022): (19.0, "Eurostat 1 Jan 2022"),
 ("Hungary", 2020): (9.8, "Eurostat 1 Jan 2020"), ("Bulgaria", 2021): (6.9, "Eurostat 1 Jan 2021"),
 ("Spain", 2018): (46.7, "INE 1 Jan 2018"), ("Spain", 2021): (47.4, "INE 1 Jan 2021"),
}
# ECB annual average reference rates, EUR per unit (BGN is the fixed peg)
FX = {("GBP", 2013): 1.1775, ("GBP", 2018): 1.1303, ("GBP", 2021): 1.1633, ("PLN", 2023): 0.2202, ("CZK", 2020): 0.03780,
      ("HUF", 2020): 0.002847, ("BGN", 2021): 0.51129}

for row in ROWS:
    pop = POP[(row["country"], row["year"])][0]
    fx = FX.get((row["cur"], row["year"]), 1.0)
    if row["price"] is not None:
        base, mhz, lvl = row["price"], row["mhz"], "Band"
    else:
        base = PKG[row["pkg"]]
        mhz = sum(x["mhz"] for x in ROWS if x["pkg"] == row["pkg"])
        lvl = "Package"
    row["pkg_price"] = PKG.get(row["pkg"])
    row["pkg_price_eur"] = round(PKG[row["pkg"]] * fx) if row["pkg"] else None
    row["level"] = lvl
    row["pop"] = pop
    row["fx"] = fx
    row["eur_mhz_pop"] = round(base * fx / (mhz * pop * 1e6), 4)
    row["price_eur"] = round(row["price"] * fx) if row["price"] is not None else None
    row["src_name"], row["src_url"] = SRC[row["src"]]
    if row["src"] == "UK21":
        row["src_url2"] = SRC["UK21F"][1]
    elif row["src"] == "PL23":
        row["src_url2"] = SRC["PL23B"][1]
    elif row["src"] == "DE10":
        row["src_url2"] = SRC["DE25"][1]
    else:
        row["src_url2"] = ""

# Upcoming awards calendar (checked 20 Dec 2026). sort = earliest relevant date.
CAL = [
 dict(sort="2027-01-07", when="7 Jan 2027 hearing · 29 Jan comments · decision May 2027", country="Germany", bands="2 GHz, 3.6 GHz", kind="Re-decision",
      what="After the courts struck down the 2019 award rules, BNetzA proposes to keep the 2019 auction prices and winners (no new auction), with coverage duties and roaming negotiation for 1&1.",
      src="Bundesnetzagentur press release, 16 Dec 2026", url="https://bundesnetzagentur.de/SharedDocs/Pressemitteilungen/DE/2026/20261216_5G.html"),
 dict(sort="2027-01-14", when="Applications 14 Jan 2027 · bidding first half of Feb 2027", country="United Kingdom", bands="1.4 GHz (1492-1517 MHz, 25 MHz SDL)", kind="Auction",
      what="Ofcom auction of the upper 1.4 GHz band for downlink-only mobile use.",
      src="Ofcom, 1.4 GHz spectrum auction", url="https://www.ofcom.org.uk/spectrum/spectrum-awards/1.4-ghz-spectrum-auction"),
 dict(sort="2027-04-01", when="Q2 2027 (expected)", country="Switzerland", bands="800, 900, 1800, 2100, 2600 MHz", kind="Auction",
      what="Tender launched 1 Sep 2026 for the 2012 licences, which expire at end-2028; new rights from 2029. About half of Swiss mobile spectrum.",
      src="BAKOM, award of mobile telephony frequencies", url="https://www.bakom.admin.ch/en/award-of-mobile-telephony-frequencies"),
 dict(sort="2027-06-01", when="2027, before current rights expire (date not set)", country="Greece", bands="900 MHz (2x35), 1800 MHz (2x20)", kind="Re-award",
      what="EETT consulted on 20-year or indefinite rights. An auction is held only if demand exceeds supply or a fourth operator bids; proposed reserve €224.9m for 20 years.",
      src="Naftemporiki report on EETT consultation (press, not regulator)", url="https://www.naftemporiki.gr/english/2067599/hellenic-telecommunications-and-post-commission-examines-two-scenarios-for-mobile-telephony-spectrum/"),
 dict(sort="2027-06-30", when="Decision pending (consultation closed 5 Oct 2026)", country="Italy", bands="800, 900, 1500, 1800, 2100, 2600 MHz, 3.4-3.6 GHz", kind="Renewal",
      what="Rights expire end-2029. AGCOM prefers renewal to 31 Dec 2037 instead of an auction, in exchange for coverage, quality and wholesale access obligations.",
      src="AGCOM delibera 199/26/CONS", url="https://www.agcom.it/sites/default/files/provvedimenti/delibera/2026/Delibera%20199-26-CONS_1.pdf"),
 dict(sort="2027-06-30", when="Decision expected 2027 · new rights from 1 Jul 2029", country="Czech Republic", bands="800, 1800, 2600 MHz", kind="Renewal",
      what="ČTÚ intends to renew O2, T-Mobile and Vodafone for 20 years without a selection procedure. Comments closed 14 Sep 2026.",
      src="ČTÚ call for comments on block allocations", url="https://ctu.gov.cz/en/call-comments-intention-czech-telecommunication-office-grant-block-allocations-radio-frequencies"),
 dict(sort="2027-12-01", when="No date (possible award)", country="Poland", bands="26 GHz", kind="Auction",
      what="UKE could start a 26 GHz award if there is demand; nothing scheduled. Poland's 700 MHz band has also not yet been auctioned.",
      src="Deutsche Telekom interim report Q3 2026, regulation section (operator report, not regulator)", url="https://report.telekom.com/interim-report-q3-2026/management-report/the-economic-environment/regulation.html"),
 dict(sort="2028-01-01", when="Dates not set (licences expire 2030-2035)", country="France", bands="800, 900, 1800 MHz, 2.1, 2.6 GHz", kind="Re-award",
      what="Arcep plans two steps: extend current licences to a common end date with new coverage duties, then a competitive award. Second consultation closed 23 Sep 2026.",
      src="Arcep press release, 23 Jul 2026", url="https://www.arcep.fr/actualites/actualites-et-communiques/detail/n/frequences-230726.html"),
 dict(sort="2028-06-01", when="No date (award paused)", country="Ireland", bands="3.6 GHz returned lots, then a multi-band award", kind="Auction",
      what="ComReg paused the award of 60 MHz returned by Dense Air and will handle it with its third multi-band award instead.",
      src="ComReg information notice 26/46", url="https://www.comreg.ie/publication-download/information-notice-returned-spectrum-in-the-3-6-ghz-band"),
 dict(sort="2029-04-05", when="Before 5 Apr 2029 (procedure not announced)", country="Romania", bands="800, 2600 MHz (2012-era licences)", kind="Re-award",
      what="The 800 and 2600 MHz rights from the 2012 auction, and the 2.6 GHz blocks Digi won in 2022, all end on 5 April 2029. ANCOM has not yet said how it will reassign them.",
      src="ANCOM press release on 800/2600 MHz licence terms (Jul 2021)", url="https://www.ancom.ro/en/about-us/media-en/press-releases/ancom-proposes-awarding-the-frequency-spectrum-available-in-the-800-mhz-2600-mhz-and-3400-3600-mhz-bands/"),
 dict(sort="2029-06-01", when="2029 or 2030 (expected)", country="United Kingdom", bands="Upper 6 GHz (high-density areas)", kind="Auction",
      what="Ofcom expects to award upper 6 GHz for mobile in 88 high-density areas, with use from 2030 and full clearance by 2032.",
      src="ISPreview report on Ofcom update, Nov 2026 (press, not regulator)", url="https://www.ispreview.co.uk/index.php/2026/11/ofcom-updates-on-release-of-upper-6ghz-band-for-uk-mobile-and-wi-fi.html"),
 dict(sort="2029-12-31", when="Procedure not yet announced (rights end 2030 and 2033)", country="Germany", bands="800, 1800, 2600 MHz (to 2030); 700, 900, 1800, 1500 MHz (to 2033)", kind="Re-award",
      what="The 2025 extension only bought five years. BNetzA has not yet said how it will reassign these bands.",
      src="Bundesnetzagentur press release, 24 Mar 2025", url="https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/EN/2025/20250324_frequenzen.html"),
]
