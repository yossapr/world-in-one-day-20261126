"""The news of Thursday 26 November 2026, as data.

Every story below happened, or was first reported, on 26 November 2026 (any time zone).
Each one was checked against at least one major outlet whose report is dated that day;
the outlet named in `src` is the one the figure comes from.

sure: OFFICIAL  = stated by a government, court, central bank or regulator
      CONFIRMED = carried by two or more independent outlets
      REPORTED  = one named outlet or agency
      CLAIM     = one side's account, not independently checked
      ONGOING   = still unfolding when the day ended
"""

DATE_LONG = "Thursday 26 November 2026"
DATE_SHORT = "THU 26 NOV 2026"

# ---------------------------------------------------------------- lead stories
LEADS = [
    dict(
        scene="storm",
        tag="WEATHER", place="New York · US East Coast", sure="CONFIRMED",
        head="Storm grounds Macy's 100th parade on Thanksgiving",
        dek="Thursday's parade is called off for the first time in its history, moved to Sat 28 Nov "
            "over gusts forecast at 60–65 mph, as storms leave over a million people without power.",
        why="1,300+ US flights delayed or cancelled",
        src="NBC · NPR · Axios · AFP",
        chips=["MOVED TO SAT 28 NOV", "GUSTS 60–65 MPH"],
        region="North America", field="Weather", lat=40.75, lon=-73.99,
    ),
    dict(
        scene="summit",
        tag="DIPLOMACY", place="Brussels · EU", sure="ONGOING",
        head="EU leaders clash over $1.76tn budget and $49bn Kyiv loan",
        dek="A special summit on the 2028–34 budget stalls with no deal on Thursday; "
            "all 27 must agree, and four oppose using it for military aid to Ukraine.",
        why="Decides Europe's money for Ukraine after 2026",
        src="Al Jazeera · Euronews · AFP",
        chips=["NO DEAL THURSDAY", "$49BN FOR KYIV"],
        region="Europe", field="Diplomacy", lat=50.85, lon=4.35,
    ),
    dict(
        scene="gulf",
        tag="WAR", place="Kuwait · Saudi Arabia · Yemen", sure="CONFIRMED",
        head="Gulf war widens: drone kills two Italians in Kuwait",
        dek="Iran denies the strike that killed two Rheinmetall technicians; a worker dies "
            "at Saudi Arabia's Jazan refinery and Riyadh says it hit 50 Houthi targets.",
        why="Strikes now hit oil plants and Western staff",
        src="BBC · Al Jazeera · AFP",
        chips=["KUWAIT: 2 KILLED", "JAZAN REFINERY HIT"],
        region="Middle East", field="Conflict", lat=29.3, lon=47.9, chip_pos="brc",
    ),
]

# ---------------------------------------------------------------- ten cards
CARDS = [
    dict(scene="ecb", tag="BANKS", place="Frankfurt", sure="OFFICIAL",
         head="Spain's Hernández de Cos picked to run the ECB",
         dek="Eurozone chooses him to succeed Lagarde, who leaves early.",
         chip="NEXT ECB CHIEF", src="FT · Al Jazeera",
         region="Europe", field="Central banks", lat=50.11, lon=8.68),
    dict(scene="bok", tag="RATES", place="Seoul", sure="OFFICIAL",
         head="Bank of Korea hikes its rate to 3.25%",
         dek="5–2 vote on chip-boom growth; 2027 outlook lifted to 4.1%.",
         chip="3.00% → 3.25%", src="JoongAng Daily · SEDaily",
         region="East Asia", field="Central banks", lat=37.57, lon=126.98),
    dict(scene="sats", tag="SPACE", place="Washington", sure="OFFICIAL",
         head="FCC lets SpaceX fly a million data-centre satellites",
         dek="'Starmind' approved despite debris and astronomy fears.",
         chip="UP TO 1,000,000", src="AFP · Euronews",
         region="North America", field="Space & tech", lat=38.9, lon=-77.04),
    dict(scene="cairo", tag="DISASTER", place="Cairo · Giza", sure="OFFICIAL",
         head="Egypt holds driver over tanker fire that killed 31",
         dek="Prosecutors say his speeding car hit the fuel truck; 26 hurt.",
         chip="31 DEAD", src="AFP · Al Jazeera",
         region="Africa", field="Disasters", lat=30.05, lon=31.2),
    dict(scene="bangkok", tag="BLAST", place="Bangkok", sure="CONFIRMED",
         head="Explosion and fire at Bangkok oil facility",
         dek="Bangchak plant blast injures at least 9, three critically.",
         chip="9 INJURED", src="AP · Euronews",
         region="Southeast Asia", field="Disasters", lat=13.7, lon=100.6),
    dict(scene="ibiza", tag="SPILL", place="Off Ibiza, Spain", sure="CONFIRMED",
         head="Diesel tanker sinks off Ibiza; one crewman dies",
         dek="16 rescued; Spain launches a pollution response.",
         chip="7,000 T DIESEL", src="Reuters · Euronews",
         region="Europe", field="Disasters", lat=38.9, lon=1.4),
    dict(scene="ballot", tag="ELECTIONS", place="Bissau", sure="OFFICIAL",
         head="Guinea-Bissau junta delays vote to November 2028",
         dek="December election scrapped a year after the coup.",
         chip="DEC 2026 → NOV 2028", src="Reuters · Al Jazeera",
         region="Africa", field="Politics", lat=11.86, lon=-15.6),
    dict(scene="factory", tag="LABOUR", place="Savar · Gazipur", sure="REPORTED",
         head="400 Bangladesh garment factories stay shut",
         dek="Workers reject the new ৳17,000 wage; police fire tear gas.",
         chip="~400 SHUT", src="The Business Standard",
         region="South Asia", field="Labour", lat=23.85, lon=90.26),
    dict(scene="gaza", tag="WAR", place="Deir al-Balah, Gaza", sure="OFFICIAL",
         head="Israel kills senior Hamas official Abu Nada",
         dek="Khaled Abu Nada killed in Deir al-Balah; Hamas weighs response.",
         chip="CEASEFIRE STRAINED", src="Times of Israel · AFP",
         region="Middle East", field="Conflict", lat=31.42, lon=34.35),
    dict(scene="tankers", tag="SHIPPING", place="Strait of Hormuz", sure="CLAIM",
         head="Iran's Guards say 2 tankers hit mines at Hormuz",
         dek="Off Khasab, Oman; UKMTO logs a blast near a tanker west of Dubai.",
         chip="2 TANKERS HIT", src="Reuters · UKMTO",
         region="Middle East", field="Energy", lat=26.2, lon=56.25),
]

# ---------------------------------------------------------------- in brief
BRIEF = [
    ("Hong Kong", "A year since Wang Fuk Court fire killed 168", "Euronews", "East Asia", "Society", 22.45, 114.17),
    ("Beijing", "18+ golf courses shut, 10 in the capital", "AFP", "East Asia", "Politics", 39.9, 116.4),
    ("N. Korea", "Kim shown touring nuclear sites", "Euronews", "East Asia", "Security", 39.03, 125.75),
    ("Ukraine", "Russian missile barrage kills at least 3", "Euronews", "Europe", "Conflict", 50.45, 30.52),
    ("Poland", "NATO sends AWACS radar planes", "Euronews", "Europe", "Security", 52.23, 21.01),
    ("Serbia", "Presidential vote set for 27 Dec", "AP", "Europe", "Politics", 44.8, 20.46),
    ("UK", "Train attacker guilty of 14 attempted murders", "AP", "Europe", "Justice", 52.2, 0.12),
    ("Brussels", "Farmers protest EU budget cuts", "Euronews", "Europe", "Labour", 50.84, 4.37),
    ("Germany", "2 Iraqis held over synagogue plots", "AFP", "Europe", "Justice", 49.4, 8.69),
    ("Paris", "Depardieu ordered to stand trial for rape", "AFP", "Europe", "Justice", 48.86, 2.35),
    ("Paris", "Marie-Antoinette bowl sells for record $3.1m", "AFP", "Europe", "Culture", 48.85, 2.33),
    ("Lukoil", "Eldridge group to buy its foreign assets", "AP", "Europe", "Energy", 55.75, 37.62),
    ("Beirut", "Minibus drivers' shootout kills 2", "L'Orient", "Middle East", "Justice", 33.86, 35.5),
    ("Lebanon", "Israel strikes Hezbollah launchers", "IDF", "Middle East", "Conflict", 33.85, 36.0),
    ("Pakistan", "Saudi-Turkey-Pakistan pact talks set", "Reuters", "South Asia", "Diplomacy", 33.7, 73.05),
    ("Bangladesh", "BNP faction clash: 1 dead, 5 hurt", "Daily Star", "South Asia", "Politics", 23.54, 90.53),
    ("Indonesia", "13 miners trapped in flooded gold pit", "Euronews", "Southeast Asia", "Disasters", -0.5, 101.4),
    ("N. Zealand", "Final count: Luxon loses majority", "RNZ", "Oceania", "Politics", -41.29, 174.78),
    ("Argentina", "Economy enters technical recession", "Euronews", "Latin America", "Economy", -34.6, -58.38),
    ("Mexico", "Seeks US talks on suspected SpaceX debris", "Al Jazeera", "Latin America", "Space & tech", 19.43, -99.13),
    ("Philadelphia", "Storm cancels oldest US Thanksgiving parade", "WHYY", "North America", "Weather", 39.95, -75.17),
    ("California", "King tides wreck a pier, flood homes", "Euronews", "North America", "Weather", 34.0, -118.5),
    ("Musk", "Pledges 2 SpaceX shares per US child", "Al Jazeera", "North America", "Business", 30.27, -97.74),
    ("NFL", "Bears stun Lions on Thanksgiving", "AFP", "North America", "Sport", 42.34, -83.05),
    ("Football", "Bournemouth, Milan win with comebacks", "AFP", "Europe", "Sport", 50.72, -1.88),
    ("Obituary", "Olympic trailblazer Anita DeFrantz dies", "AFP", "North America", "Sport", 34.05, -118.24),
]

# ---------------------------------------------------------------- numbers of the day
KPIS = [
    ("60–65", "mph gusts ground Macy's parade"),
    ("1M+", "people without power in US storms"),
    ("$49bn", "EU loan for Kyiv on the table"),
    ("3.25%", "Korea's rate after hike"),
    ("1,000,000", "SpaceX satellites cleared"),
    ("~400", "Bangladesh factories shut"),
]

# ---------------------------------------------------------------- the day in UTC (wire timestamps)
TIMELINE = [
    ("01:00", "Korea hikes to 3.25%"),
    ("05:00", "Thanksgiving begins in NY"),
    ("06:43", "Israel: Abu Nada killed"),
    ("12:14", "IRGC: 2 tankers hit mines"),
    ("13:30", "Macy's start time passes"),
    ("22:07", "NZ coalition loses majority"),
]

# ---------------------------------------------------------------- date check
NOT_TODAY = [
    ("Cairo tanker fire itself", "25 Nov"),
    ("Houthi strike on Ras Tanura", "25 Nov"),
    ("Pakistani astronaut reaches Tiangong", "25 Nov"),
    ("US Q3 GDP revised to 4.3%", "25 Nov"),
    ("Huawei convicted in US trial", "24 Nov"),
    ("Miss Universe crowned", "24 Nov"),
    ("ICJ: Myanmar committed genocide", "19 Nov"),
]
NOT_YET = [
    ("Macy's parade", "Sat 28 Nov"),
    ("Spain votes", "Sun 29 Nov"),
    ("Serbia votes", "27 Dec"),
    ("De Cos takes over ECB", "2027"),
]

SOURCES = ("AP · Reuters · AFP · BBC · NBC · NPR · Axios · Al Jazeera · Euronews · FT · Times of Israel · "
           "Bank of Korea · JoongAng Daily · RNZ · L'Orient Today · Daily Star · The Business Standard · UKMTO · WHYY")


def all_stories():
    """Every story with its region and field, leads first."""
    out = []
    for s in LEADS:
        out.append((s["region"], s["field"]))
    for s in CARDS:
        out.append((s["region"], s["field"]))
    for b in BRIEF:
        out.append((b[3], b[4]))
    return out


def counts():
    rows = all_stories()
    regions = {}
    fields = set()
    for r, f in rows:
        regions[r] = regions.get(r, 0) + 1
        fields.add(f)
    order = sorted(regions.items(), key=lambda kv: (-kv[1], kv[0]))
    return len(rows), order, len(fields)
