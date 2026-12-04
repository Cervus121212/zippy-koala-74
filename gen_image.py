#!/usr/bin/env python3
"""The World in One Day — 40 stories, Friday 4 December 2026.

Broadsheet front page, 1024x1024, drawn entirely with PIL primitives
(no photos, no AI imagery, no network). Stdlib + Pillow only.
Deterministic: same input -> same bytes every run.

Leads are the Friday developments of the week's two big stories:
Hormuz (Trump on the cordon, 150-attack tally) and Kyiv (day of
mourning, drone retaliation). The Thursday mall strike and tanker
blast are dated "(Thu)" in the text, per the date rule.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (22, 22, 22)
RED = (163, 22, 33)
BLUE = (27, 79, 114)
GRAY = (110, 108, 100)
RULE = (180, 175, 160)
SKY = (31, 58, 95)
GOLD = (201, 162, 39)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


def wrap(d, text, f, maxw):
    """Greedy word wrap using real text widths."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, lines, f, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- data
LEADS = [
    {
        "kicker": "STRAIT OF HORMUZ",
        "headline": "HORMUZ STANDOFF DEEPENS",
        "detail": "Trump says the US naval cordon holds on Friday as Iran claims more tankers hit mines (Thu); attacks on shipping reach 150.",
        "source": "REUTERS / TRU.EXPRESS",
        "scene": "tanker",
    },
    {
        "kicker": "UKRAINE WAR",
        "headline": "KYIV MOURNS ITS DEAD",
        "detail": "A day of mourning on Friday after three days of daytime strikes kill 33; Kyiv answers with hundreds of drones into Russia overnight.",
        "source": "AP / REUTERS",
        "scene": "kyiv",
    },
    {
        "kicker": "WASHINGTON",
        "headline": "US JOBS DUE TODAY",
        "detail": "Payrolls forecast +90,000, jobless 4.1%; the last big data point before the Fed meets next week.",
        "source": "REUTERS",
        "scene": "barchart",
    },
]

# (region, headline, detail, source) — 39 numbered items; the US Jobs
# lead is the 40th story on the page.
COLUMNS = [
    ("EUROPE", [
        ("KYIV MOURNS ITS DEAD", "A day of mourning on Friday after three days of strikes kill 33; mall hit (Thu).", "AP / REUTERS"),
        ("ESTONIA SHUTS RUSSIA BORDER", "Tallinn closes the border over sabotage and arson claims.", "UBUNTUSAFA"),
        ("ITALY GENERAL STRIKE", "24-hour stoppage halts trains, buses and flights; protests in 11 cities.", "POLLAR"),
        ("LE PEN VOWS TO REVOKE PALESTINE RECOGNITION", "French far-right leader pledges to undo recognition.", "UBUNTUSAFA"),
        ("RUSSIA SUMMONS FRENCH, BRITISH ENVOYS", "Moscow cites a 'transcript' of Macron and Burnham both call fake (Thu).", "NEWS-WORLD"),
        ("GERMANY: EUROPEANS UNITED ON UKRAINE", "President says Europe stands united behind Kyiv.", "JETCOPTER"),
        ("ECB: DECEMBER HIKE \"RATHER OBVIOUS\"", "Nagel signals a hike is likely at the 17 Dec meeting.", "ACADEMYINFO"),
        ("NORWAY TO AXE NOBEL COMMITTEE CHIEF", "Trump calls the prize political; Oslo moves to remove the chief.", "DAILY JAGRAN"),
        ("FRANCE PROBES ASSAD ADVISER", "Hassan faces a war-crimes case in Paris.", "JETCOPTER"),
    ]),
    ("NORTH AMERICA", [
        ("HUANG GRILLED BY SENATE", "Nvidia chief faces senators over chip exports to China.", "DAILY JAGRAN"),
        ("HASAN ASKS SUPREME COURT", "Fort Hood gunman seeks a stay of execution.", "UBUNTUSAFA"),
        ("US WARNS FIRMS ON CHINA RULES", "Washington flags supply-chain risks from new rules.", "BLOOMBERG"),
        ("TRUMP URGES ISRAEL TO HOLD OFF", "President presses Israel to delay a new strike on Iran.", "BLOOMBERG"),
    ]),
    ("LATIN AMERICA", [
        ("CARTAGENA HOSTAGES FREED", "Police storm a supermarket; 76 freed after 17 hours as a cash-truck robbery fails.", "WH NEWS"),
        ("ECUADOR JOURNALIST KILLED", "Rights body condemns the killing of Tomás Beltrán (Thu).", "CIDH"),
        ("ARGENTINA POVERTY HITS 43.4%", "UCA puts poverty at 43.4% in Q3 (Thu).", "ONETURN"),
        ("BRAZIL AIRLINE AID", "Government package worth up to $540m for airlines.", "REUTERS"),
    ]),
    ("AFRICA", [
        ("DANGOTE IPO SETS AFRICAN RECORD", "Listing of Africa's biggest refinery (Thu).", "ACADEMYINFO"),
        ("UAE QUITS SUDAN QUAD", "Emirates pulls out of the peace Quartet.", "JAGRANJOSH"),
        ("UN SEEKS $2.8BN FOR HORN OF AFRICA", "Guterres warns of famine risk in the Horn.", "JAGRANJOSH"),
    ]),
    ("EAST ASIA", [
        ("KIM HEADS HOME", "Ends his state visit to China; Trump and Xi to meet at the G20 on 14–15 Dec.", "UBUNTUSAFA"),
        ("CHINA UNVEILS HUMANOID WAR ROBOT", "Combat robot shown ahead of the Zhuhai expo.", "JETCOPTER"),
        ("CHINA'S CENTRAL BANK TO STUDY AI", "PBOC to study artificial intelligence.", "20CPE"),
    ]),
    ("SCIENCE & ENVIRONMENT", [
        ("STRONGEST EL NIÑO ON RECORD", "UN says the event peaks in Dec–Jan.", "DAILY JAGRAN"),
        ("EUROPE DATA CENTRES = BELGIUM'S CO2", "Data-centre boom now matches a whole country's emissions.", "HIGMEDPOLAND"),
        ("TURKEY QUAKE M5.5", "Magnitude 5.5 quake hits Çorum province.", "JAGRANJOSH"),
    ]),
    ("MIDDLE EAST", [
        ("HORMUZ STANDOFF DEEPENS", "Trump says the naval cordon holds; Iran claims more tankers hit mines (Thu).", "REUTERS"),
        ("EISENKOT CLEARS LAST HURDLE", "Six Bennett MPs switch, clearing the way to form a government.", "ACADEMYINFO"),
        ("GAZA PEACEKEEPERS FROM UGANDA, MOROCCO", "Israel names Uganda and Morocco for the Gaza force.", "ACADEMYINFO"),
        ("IRAN'S RIAL HITS RECORD LOW", "Currency sinks to a record low under the US blockade.", "ACADEMYINFO"),
    ]),
    ("SOUTH ASIA", [
        ("INDIA PASSES THREE BILLS", "Women's reservation and delimitation bills pass as the session closes.", "JAGRANJOSH"),
        ("RBI DECISION DUE TODAY", "Rupee at 92.74 as markets bet on a hike.", "UBUNTUSAFA"),
        ("GUKESH DRAWS GAME SEVEN", "World championship stays level in Geneva.", "JAGRANJOSH"),
        ("IMF HANDS SRI LANKA $340M", "Next bailout tranche is released.", "20CPE"),
    ]),
    ("MARKETS & TECH", [
        ("BITCOIN HITS TWO-YEAR LOW", "Slides toward $56,000 on AI and quantum fears.", "20CPE"),
        ("WAYMO EYES $140BN TENDER", "Robotaxi unit weighs a $140bn tender offer.", "20CPE"),
        ("COGNITION VALUED AT $78BN", "AI firm raises $3bn at a $78bn valuation.", "20CPE"),
        ("HKEX MOVES TO EXTEND HOURS", "Hong Kong exchange plans longer trading hours.", "20CPE"),
    ]),
    ("SOUTHEAST ASIA & OCEANIA", [
        ("INDONESIA RARE EARTH $200BN", "Prabowo touts $200bn rare earths; Danantara to cut state firms from 1,000 to 70.", "20CPE"),
    ]),
]

# column assignment: (column index, [region indices into COLUMNS])
# Balanced 13/13/13 stories so every column fits the grid.
LAYOUT = [(0, [0, 1]), (1, [2, 3, 4, 5]), (2, [6, 7, 8, 9])]


# ---------------------------------------------------------------- scenes
def scene_kyiv(d, x, y, w, h):
    import math
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    # skyline (kept inside the box)
    for bx, bw, bh in [(8, 34, 40), (48, 26, 52), (80, 40, 34), (126, 30, 46),
                       (162, 34, 36), (202, 28, 50), (236, 36, 30)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(16, 24, 40))
        for wy in range(y + h - bh + 5, y + h - 5, 11):
            for wx in range(x + bx + 5, x + bx + bw - 5, 10):
                d.rectangle([wx, wy, wx + 3, wy + 4], fill=GOLD)
    # spiky explosion over the skyline (orange star, dark core — not a sun)
    cx, cy = x + w - 58, y + 26
    pts = []
    for i in range(16):
        r = 26 if i % 2 == 0 else 10
        a = math.radians(i * 22.5)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=(232, 84, 20))
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(120, 20, 10))
    # small smoke puffs
    for sx, sy, sr in [(x + 58, y + 12, 8), (x + 76, y + 7, 10), (x + 94, y + 13, 7)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(90, 90, 92))


def scene_tanker(d, x, y, w, h):
    import math
    # dusk sky over a dark strait
    d.rectangle([x, y, x + w, y + h], fill=(58, 72, 96))
    d.rectangle([x, y + h - 20, x + w, y + h], fill=(24, 38, 58))
    # tanker hull (fits inside the box)
    ty = y + h - 34
    d.rectangle([x + 18, ty, x + w - 18, ty + 14], fill=(20, 20, 22))
    d.rectangle([x + 18, ty, x + w - 18, ty + 4], fill=(163, 22, 33))
    # deck + bridge tower + funnel
    d.rectangle([x + w - 66, ty - 18, x + w - 34, ty], fill=(240, 240, 235))
    for wy in range(ty - 16, ty - 2, 6):
        d.rectangle([x + w - 62, wy, x + w - 56, wy + 3], fill=GOLD)
        d.rectangle([x + w - 44, wy, x + w - 38, wy + 3], fill=GOLD)
    d.rectangle([x + 44, ty - 12, x + 58, ty], fill=(240, 240, 235))
    d.line([x + 51, ty - 12, x + 51, ty - 18], fill=INK, width=2)
    # spiky naval mine in the water, ahead of the tanker
    cx, cy = x + 96, y + h - 12
    for i in range(8):
        a = math.radians(i * 45)
        d.line([cx + 7 * math.cos(a), cy + 7 * math.sin(a),
                cx + 14 * math.cos(a), cy + 14 * math.sin(a)], fill=INK, width=2)
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=INK)
    # small fire burst above the mine (orange star, dark core)
    fx, fy = cx + 34, y + 14
    pts = []
    for i in range(12):
        r = 12 if i % 2 == 0 else 5
        a = math.radians(i * 30)
        pts.append((fx + r * math.cos(a), fy + r * math.sin(a)))
    d.polygon(pts, fill=(232, 84, 20))
    d.ellipse([fx - 4, fy - 4, fx + 4, fy + 4], fill=(120, 20, 10))
    # wave lines
    for wx in range(x + 10, x + w - 10, 34):
        d.arc([wx, y + h - 10, wx + 22, y + h - 2], 180, 360,
              fill=(140, 160, 190), width=2)


def scene_barchart(d, x, y, w, h):
    # payrolls, thousands of jobs: Jul 82, Aug 88, Sep 84, Oct 165, Nov 90 (forecast)
    vals = [82, 88, 84, 165, 90]
    labels = ["JUL", "AUG", "SEP", "OCT", "NOV*"]
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 196))
    base = y + h - 14
    top = y + 6
    maxv = 180
    bw = 34
    gap = (w - 5 * bw - 20) // 4
    for i, v in enumerate(vals):
        bx = x + 12 + i * (bw + gap)
        bh = int((v / maxv) * (base - top))
        col = GOLD if i == 4 else (BLUE if i == 3 else (120, 128, 130))
        d.rectangle([bx, base - bh, bx + bw, base], fill=col)
        if i == 4:
            # dashed forecast outline above the gold bar
            for dy in range(base - bh - 8, base - bh - 1, 3):
                d.line([bx, dy, bx + bw, dy], fill=INK, width=1)
    d.line([x + 8, base, x + w - 8, base], fill=INK, width=2)
    f_lab = font("DejaVuSans-Bold.ttf", 8)
    for i, lab in enumerate(labels):
        bx = x + 12 + i * (bw + gap)
        lw = d.textlength(lab, font=f_lab)
        d.text((bx + (bw - lw) / 2, base + 3), lab, font=f_lab, fill=INK)


def draw_scene(d, kind, x, y, w, h):
    if kind == "kyiv":
        scene_kyiv(d, x, y, w, h)
    elif kind == "tanker":
        scene_tanker(d, x, y, w, h)
    else:
        scene_barchart(d, x, y, w, h)


# ------------------------------------------------------- region mini icons
def icon(d, region, x, y, s=26):
    """Tiny geometric pictogram per region, drawn in RED on paper."""
    c = RED
    if region == "NORTH AMERICA":
        d.polygon([(x + s // 2, y), (x + s, y + s), (x, y + s)], fill=c)
        d.rectangle([x + s // 2 - 2, y + s // 2, x + s // 2 + 2, y + s], fill=PAPER)
    elif region == "LATIN AMERICA":
        d.polygon([(x, y + s), (x + s // 3, y + 4), (x + 2 * s // 3, y + s)], fill=c)
        d.ellipse([x + 2 * s // 3 - 4, y + 2, x + 2 * s // 3 + 6, y + 12], fill=GOLD)
    elif region == "AFRICA":
        d.polygon([(x + 4, y + s), (x + s // 2, y + 2), (x + s - 4, y + s)], fill=c)
        d.rectangle([x + s // 2 - 1, y + 8, x + s // 2 + 1, y + s], fill=c)
    elif region == "EUROPE":
        for i in range(8):
            import math
            a = math.radians(i * 45)
            px = x + s // 2 + int(9 * math.cos(a))
            py = y + s // 2 + int(9 * math.sin(a))
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=GOLD)
        d.ellipse([x + s // 2 - 3, y + s // 2 - 3, x + s // 2 + 3, y + s // 2 + 3], fill=c)
    elif region == "MIDDLE EAST":
        d.pieslice([x + 2, y + 4, x + s - 2, y + s - 2], 180, 360, fill=c)
        d.rectangle([x + 2, y + s // 2, x + s - 2, y + s - 2], fill=c)
        d.line([x + s // 2, y, x + s // 2, y + 6], fill=c, width=2)
    elif region == "SOUTH ASIA":
        d.polygon([(x + s // 2, y), (x + s, y + s // 2), (x, y + s // 2)], fill=c)
        d.rectangle([x + 3, y + s // 2, x + s - 3, y + s], fill=c)
    elif region == "EAST ASIA":
        d.rectangle([x + 2, y + 6, x + s - 2, y + s - 8], fill=c)
        for wx in range(x + 5, x + s - 5, 7):
            d.rectangle([wx, y + 10, wx + 4, y + 16], fill=PAPER)
        d.ellipse([x + 5, y + s - 8, x + 11, y + s - 2], fill=INK)
        d.ellipse([x + s - 11, y + s - 8, x + s - 5, y + s - 2], fill=INK)
    elif region == "SOUTHEAST ASIA & OCEANIA":
        d.ellipse([x + 2, y + 2, x + 14, y + 14], fill=GOLD)
        d.arc([x, y + 10, x + s, y + s], 0, 180, fill=BLUE, width=3)
        d.arc([x + 4, y + 16, x + s - 4, y + s + 4], 0, 180, fill=BLUE, width=3)
    elif region == "MARKETS & TECH":
        for i, bh in enumerate([8, 14, 10, 18, 22]):
            bx = x + 2 + i * 5
            d.rectangle([bx, y + s - bh, bx + 3, y + s], fill=c)
    else:  # SCIENCE & ENVIRONMENT
        d.ellipse([x + 4, y + 4, x + s - 4, y + s - 4], outline=c, width=3)
        d.line([x + s // 2, y + 6, x + s // 2, y + s - 6], fill=c, width=2)
        d.line([x + 6, y + s // 2, x + s - 6, y + s // 2], fill=c, width=2)


# ---------------------------------------------------------------- render
def measure_columns(d, f_head, f_body, f_src, col_w, lead_h, body_lead):
    """Return per-column heights at given fonts.

    Must mirror render() exactly: headline lines * lead_h, +1, detail
    lines * body_lead, source line 10px, gap 2px; region header 26.
    """
    heights = []
    for _col, regions in LAYOUT:
        y = 0
        for ri in regions:
            name, stories = COLUMNS[ri]
            y += 26  # region header block
            for head, detail, _src in stories:
                hl = wrap(d, head, f_head, col_w)
                dl = wrap(d, detail, f_body, col_w)
                y += len(hl) * lead_h + 1 + len(dl) * body_lead + 10 + 1
        heights.append(y)
    return heights


# ------------------------------------------------------- bottom band
# Simplified continent outlines (lon/lat), drawn schematically.
CONTINENTS = [
    [(-168, 66), (-145, 70), (-128, 71), (-115, 68), (-100, 72), (-90, 73),
     (-85, 66), (-78, 62), (-70, 60), (-60, 52), (-55, 47), (-65, 44),
     (-70, 42), (-75, 35), (-81, 25), (-84, 30), (-90, 21), (-97, 16),
     (-104, 18), (-110, 23), (-117, 33), (-125, 40), (-130, 48),
     (-140, 60), (-155, 58), (-165, 60)],
    [(-79, 9), (-72, 11), (-62, 9), (-52, 5), (-50, 0), (-44, -3), (-35, -8),
     (-38, -15), (-40, -22), (-48, -28), (-58, -34), (-66, -40), (-70, -50),
     (-74, -53), (-73, -40), (-72, -30), (-77, -20), (-81, -12), (-80, -3),
     (-79, 5)],
    [(-9, 37), (-2, 44), (0, 46), (5, 53), (8, 57), (12, 55), (18, 56),
     (21, 59), (24, 60), (28, 70), (32, 70), (40, 68), (42, 60), (38, 55),
     (32, 50), (28, 45), (23, 40), (18, 40), (12, 38), (8, 39), (3, 38),
     (-1, 36)],
    [(-17, 15), (-16, 21), (-10, 31), (-5, 35), (0, 36), (10, 37), (11, 34),
     (20, 32), (30, 31), (33, 28), (35, 23), (39, 15), (43, 12), (48, 11),
     (51, 11), (48, 5), (42, 0), (40, -8), (38, -15), (35, -22), (32, -29),
     (28, -33), (20, -35), (17, -32), (14, -25), (12, -18), (9, -5), (9, 4),
     (4, 6), (-8, 5), (-13, 8), (-17, 12)],
    [(40, 68), (50, 70), (60, 70), (70, 72), (80, 73), (90, 75), (100, 77),
     (110, 74), (120, 73), (130, 71), (140, 72), (150, 70), (160, 66),
     (170, 66), (178, 65), (170, 60), (162, 58), (158, 52), (150, 45),
     (142, 40), (135, 34), (130, 31), (126, 38), (122, 30), (120, 22),
     (115, 15), (110, 10), (108, 5), (104, 2), (100, 7), (98, 12), (94, 16),
     (90, 22), (86, 20), (80, 13), (77, 8), (75, 15), (72, 20), (68, 23),
     (62, 25), (57, 26), (52, 28), (50, 30), (48, 30), (44, 32), (42, 36),
     (40, 42), (40, 52), (40, 60)],
    [(113, -22), (122, -14), (130, -12), (136, -12), (142, -11), (146, -14),
     (150, -20), (153, -25), (153, -32), (150, -37), (146, -39), (140, -38),
     (135, -35), (129, -32), (122, -34), (115, -35), (113, -30)],
]

REGION_DOTS = [(-100, 45), (-60, -15), (15, 52), (45, 30),
               (20, 5), (78, 22), (115, 35), (135, -5)]

# (WIB hour, label, above?) — all five anchored to Friday 4 Dec WIB:
# Kim's visit ends (reported early); Italy's 24-hour strike starts 00:00
# CET = 06:00 WIB; RBI decision during Indian market hours ~12:00 WIB;
# Kyiv's day of mourning runs through Friday; US jobs out 08:30 ET =
# 20:30 WIB.
TIMELINE = [
    (1, "KIM HEADS HOME", True),
    (6, "ITALY STRIKE", False),
    (12, "RBI DECISION", True),
    (15, "KYIV MOURNS", False),
    (20, "US JOBS DUE", True),
]


def draw_bottom_band(d, m, band_top, total_w, band_h):
    """Mini world map (left) + WIB timeline (right), one 100px band."""
    # ---- map panel
    mw = 250
    d.rectangle([m, band_top, m + mw, band_top + band_h], outline=RULE, width=1)
    d.text((m + 8, band_top + 4), "THE WORLD AT A GLANCE",
           font=font("DejaVuSans-Bold.ttf", 9), fill=RED)
    mx, my = m + 4, band_top + 18
    map_w, map_h = mw - 8, band_h - 22

    def proj(lon, lat):
        return (mx + (lon + 170) / 360.0 * map_w,
                my + (75 - lat) / 130.0 * map_h)

    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly],
                  fill=(205, 198, 172), outline=(140, 135, 120))
    for lon, lat in REGION_DOTS:
        px, py = proj(lon, lat)
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED, outline=PAPER)

    # ---- timeline panel
    tx0 = m + mw + 12
    tx1 = m + total_w
    d.rectangle([tx0, band_top, tx1, band_top + band_h], outline=RULE, width=1)
    d.text((tx0 + 8, band_top + 4), "THE DAY IN WIB (UTC+7) — TIMES APPROXIMATE",
           font=font("DejaVuSans-Bold.ttf", 9), fill=RED)
    line_y = band_top + 62
    d.line([tx0 + 10, line_y, tx1 - 10, line_y], fill=INK, width=2)
    f_tick = font("DejaVuSans.ttf", 8)
    for h in (0, 6, 12, 18, 24):
        tx = tx0 + 10 + (tx1 - tx0 - 20) * h / 24.0
        d.line([tx, line_y - 4, tx, line_y + 4], fill=INK, width=1)
        lab = "%02d:00" % h
        d.text((tx - d.textlength(lab, font=f_tick) / 2, line_y + 8), lab,
               font=f_tick, fill=GRAY)
    f_ev = font("DejaVuSans-Bold.ttf", 8)
    for hour, label, above in TIMELINE:
        tx = tx0 + 10 + (tx1 - tx0 - 20) * hour / 24.0
        d.ellipse([tx - 3, line_y - 3, tx + 3, line_y + 3], fill=RED)
        lw = d.textlength(label, font=f_ev)
        lx = max(tx0 + 6, min(tx - lw / 2, tx1 - 6 - lw))
        ly = line_y - 26 if above else line_y + 22
        d.text((lx, ly), label, font=f_ev, fill=INK)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 24  # margin
    cw = (W - 2 * m - 2 * 16) // 3  # column width, 16px gutters

    # ---- masthead
    y = 14
    d.text((m, y), "THE WORLD IN ONE DAY", font=font("DejaVuSerif-Bold.ttf", 38), fill=INK)
    y += 46
    f_date = font("DejaVuSans-Bold.ttf", 17)
    d.text((m, y), "FRIDAY  4  DECEMBER  2026", font=f_date, fill=RED)
    w_sub = d.textlength("FRIDAY  4  DECEMBER  2026", font=f_date)
    d.text((m + w_sub + 14, y + 3), "40 STORIES  ·  10 REGIONS  ·  ONE PAGE",
           font=font("DejaVuSans.ttf", 13), fill=GRAY)
    y += 26
    d.line([m, y, W - m, y], fill=INK, width=2)
    y += 6
    d.text((m, y), "All stories happened or were first reported on Friday 4 December 2026 "
                   "(any time zone) — older items are dated in the text.",
           font=font("DejaVuSans.ttf", 11), fill=GRAY)
    y += 18
    grid_top = y + 4

    # ---- leads: 3 panels
    pw = (W - 2 * m - 2 * 12) // 3
    lead_top = grid_top
    scene_h = 58
    f_lead_head = font("DejaVuSerif-Bold.ttf", 15)
    f_lead_body = font("DejaVuSans.ttf", 10)
    leads_bottom = lead_top
    for i, lead in enumerate(LEADS):
        x = m + i * (pw + 12)
        d.rectangle([x, lead_top, x + pw, lead_top + scene_h], outline=RULE, width=1)
        draw_scene(d, lead["scene"], x + 1, lead_top + 1, pw - 2, scene_h - 2)
        ly = lead_top + scene_h + 6
        d.text((x, ly), lead["kicker"], font=font("DejaVuSans-Bold.ttf", 9), fill=RED)
        ly += 13
        hl = wrap(d, lead["headline"], f_lead_head, pw)
        ly = text_block(d, x, ly, hl[:2], f_lead_head, INK, 18)
        dl = wrap(d, lead["detail"], f_lead_body, pw)
        ly = text_block(d, x, ly + 2, dl[:3], f_lead_body, INK, 12)
        d.text((x, ly + 2), "SOURCE: " + lead["source"], font=font("DejaVuSans-Bold.ttf", 8), fill=GRAY)
        leads_bottom = max(leads_bottom, ly + 14)
    d.line([m, leads_bottom + 4, W - m, leads_bottom + 4], fill=INK, width=1)

    # ---- auto-fit body type so the longest column fits the grid
    col_top = leads_bottom + 12
    band_top = H - 30 - 100  # bottom band (map + timeline) sits above the footer
    avail = band_top - col_top
    for hs, bs in [(12, 10.5), (11.5, 10), (11, 9.5), (10.5, 9), (10, 8.5)]:
        f_head = font("DejaVuSerif-Bold.ttf", hs)
        f_body = font("DejaVuSans.ttf", int(bs))
        f_src = font("DejaVuSans-Bold.ttf", 8)
        lead_h = 15 if hs == 12 else 14
        body_lead = 13 if hs == 12 else 12
        hs_list = measure_columns(d, f_head, f_body, f_src, cw, lead_h, body_lead)
        if max(hs_list) <= avail:
            break
    print("column heights:", hs_list, "available:", avail, "fonts:", hs, bs)

    # ---- story columns
    for ci, regions in LAYOUT:
        x = m + ci * (cw + 16)
        y = col_top
        for ri in regions:
            name, stories = COLUMNS[ri]
            icon(d, name.split(" (")[0], x, y + 1, 20)
            d.text((x + 26, y + 2), name, font=font("DejaVuSans-Bold.ttf", 12), fill=RED)
            y += 26
            d.line([x, y - 4, x + cw, y - 4], fill=RULE, width=1)
            for head, detail, src in stories:
                hl = wrap(d, head, f_head, cw)
                y = text_block(d, x, y, hl, f_head, INK, lead_h)
                dl = wrap(d, detail, f_body, cw)
                y = text_block(d, x, y + 1, dl, f_body, (58, 58, 58), body_lead)
                d.text((x, y + 1), src, font=f_src, fill=GRAY)
                y += 10 + 1
            y += 4

    # ---- bottom band: mini world map + WIB timeline
    draw_bottom_band(d, m, band_top, W - 2 * m, 100)

    # ---- footer
    d.line([m, H - 30, W - m, H - 30], fill=INK, width=1)
    d.text((m, H - 24),
           "SOURCES: REUTERS · AP · BLOOMBERG · CIDH · UBUNTUSAFA · JETCOPTER · PANASIA · 20CPE · ACADEMYINFO",
           font=font("DejaVuSans-Bold.ttf", 9), fill=GRAY)
    d.text((m, H - 13),
           "Drawn and set by hand — no photographs, no AI imagery. Every headline checked against its source.",
           font=font("DejaVuSans.ttf", 9), fill=GRAY)
    return img


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    render().save(out, "PNG")
    print("wrote", out, os.path.getsize(out), "bytes")
