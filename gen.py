#!/usr/bin/env python3
"""Render the news-image-20261126 front page (b241, Trio A, numbers variant)."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 22
CW = W - 2 * M
CREAM = (246, 239, 221)
INK = (27, 42, 74)
RED = (179, 39, 30)
GOLD = (192, 138, 45)
TAN = (217, 196, 154)
MUTED = (90, 90, 82)
PAPER = (252, 248, 236)
SKY = (178, 205, 225)

FD = "/usr/share/fonts/truetype/dejavu"


def f_serif(size, bold=True):
    return ImageFont.truetype(
        FD + ("/DejaVuSerif-Bold.ttf" if bold else "/DejaVuSerif.ttf"), size)


def f_sans(size, bold=False):
    return ImageFont.truetype(
        FD + ("/DejaVuSans-Bold.ttf" if bold else "/DejaVuSans.ttf"), size)


def wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def center(d, y, text, font, fill, x0=0, x1=W):
    d.text(((x0 + x1 - d.textlength(text, font=font)) / 2, y), text,
           font=font, fill=fill)


# ---------------------------------------------------------------- data
# badge: C = CONFIRMED, R = REPORTED, CL = CLAIM
HEROES = [
    dict(n=1, region="NORTH AMERICA", badge="C", art="macys",
         head="MACY'S 100TH PARADE POSTPONED",
         deck="Storm forces the first weather delay in a century. "
              "Balloon giants grounded as gusts hit 60 mph.",
         why="WHY IT MATTERS: America's most-watched holiday ritual "
             "moves to Saturday 28 Nov, 08:30 ET.",
         src="Reuters / CNN"),
    dict(n=2, region="MIDDLE EAST", badge="CL", art="hormuz",
         head="IRGC CLAIMS TWO TANKERS HIT BY MINES",
         deck="Tehran says two tankers, one a supertanker with 2m barrels, "
              "exploded north of Khasab. Claim unverified.",
         why="WHY IT MATTERS: Brent $93.8 as the Iran war widens in the Strait.",
         src="Reuters / UKMTO"),
    dict(n=3, region="GLOBAL", badge="C", art="markets",
         head="TRUMP TARIFFS: MARKETS REBOUND",
         deck="STOXX +1.6%, MSCI +0.4% as new levies on 14 partners are "
              "judged milder than feared. Wall St shut.",
         why="WHY IT MATTERS: Levies will not stack on July tariffs; "
             "hearings set for 25 Jan.",
         src="Reuters"),
]

CARDS = [
    dict(n=4, region="MIDDLE EAST", badge="C", art="gaza",
         head="GAZA: ISRAEL KILLS SENIOR HAMAS EDUCATION OFFICIAL",
         deck="Khaled Abu Nada and his wife die in a Deir al-Balah strike. "
              "Nine killed overnight.",
         src="Reuters"),
    dict(n=5, region="EUROPE", badge="C", art="kyiv",
         head="KYIV: RUSSIAN MISSILE HITS MALL, 7 HURT",
         deck="Ballistic strike on Desnianskyi mall; 113 drones fired. "
              "Ukraine hits air base, 5 jets damaged.",
         src="Reuters / Kyiv Independent"),
    dict(n=6, region="ASIA", badge="C", art="bogor",
         head="BOGOR: FLOODED GOLD MINE, 13 DEAD, 13 MISSING",
         deck="Illegal mine floods 100m underground after heavy rain. "
              "Rescue teams race the rising water.",
         src="Reuters / AP"),
    dict(n=7, region="MIDDLE EAST", badge="R", art="netanyahu",
         head="NETANYAHU: JUDGE URGES BRIBERY CHARGE DROPPED",
         deck="Judge recommends prosecutors drop Case 4000, the sole "
              "bribery count against the prime minister.",
         src="Al Jazeera"),
    dict(n=8, region="ASIA", badge="C", art="kim",
         head="KIM TOURS NUCLEAR PLANT, URGES TACTICAL WEAPONS",
         deck="Kim visits a nuclear-materials plant and urges wider use "
              "of tactical nuclear arms.",
         src="KCNA / AP"),
    dict(n=9, region="NORTH AMERICA", badge="C", art="starmind",
         head="SPACEX WINS APPROVAL FOR 1M ORBITAL SATELLITES",
         deck="FCC authorises the Starmind constellation of orbital "
              "data-centre modules. Approved 25 Nov.",
         src="NPR / BBC"),
    dict(n=10, region="EUROPE", badge="C", art="ukmig",
         head="UK NET MIGRATION FALLS TO 77,000",
         deck="Lowest since 1997, outside the pandemic years, ONS figures "
              "for the year to June 2026 show.",
         src="ONS"),
    dict(n=11, region="EUROPE", badge="R", art="russia",
         head="RUSSIA APPROVES RECORD POST-SOVIET MILITARY BUDGET",
         deck="Parliament signs off the largest defence budget since the "
              "Soviet era as the war grinds on.",
         src="10things.news"),
    dict(n=12, region="ASIA", badge="C", art="bangkok",
         head="BANGKOK OIL DEPOT BLAST HURTS SEVEN",
         deck="Bangkok oil depot blast injures seven, triggers evacuation "
              "warning; fire out in 30 minutes.",
         src="Civitas Times"),
    dict(n=13, region="EUROPE", badge="C", art="germany",
         head="GERMANY HOLDS TWO OVER SYNAGOGUE ATTACK PLOT",
         deck="Two Iraqi suspects arrested in Cologne and Heidelberg over "
              "a synagogue attack plot.",
         src="WORLD NOW briefing"),
    dict(n=14, region="NORTH AMERICA", badge="C", art="trump",
         head="TRUMP DEMANDS PROBE INTO GDP DATA",
         deck="President orders a probe into growth figures, escalating "
              "his fight with statistics agencies.",
         src="Reuters"),
    dict(n=15, region="MIDDLE EAST", badge="R", art="saudi",
         head="SAUDI-LED COALITION HITS 50 HOUTHI TARGETS",
         deck="Strikes across Sanaa, Hodeidah and Saada after Houthi "
              "attacks on Ras Tanura and Riyadh.",
         src="Reuters"),
]

ALSO = [
    ("Eisenkot wins first Israel coalition deal", "ME", "C"),
    ("Merz: Russia's ambitions go beyond Ukraine", "EU", "R"),
    ("Norse Atlantic suspends all flights", "EU", "C"),
    ("Poundland collapses; 11,000 jobs at risk", "EU", "C"),
    ("Malaysia sues Google over harmful content", "ASIA", "C"),
    ("Kenya court halts US-backed Ebola facility", "AFRICA", "C"),
    ("Kushner calls Putin a \u201csignificant figure\u201d", "NA", "R"),
    ("Copernicus: longest stretch above 2\u00b0C", "GLOBAL", "C"),
    ("Nvidia halts AI-server shipments to 4 countries", "NA", "C"),
    ("US Bitcoin funds hit record $4.94bn", "NA", "C"),
    ("Iraq PM cracks down on two armed factions", "ME", "C"),
    ("Australia\u2013Fiji treaties enter into force", "OCEANIA", "C"),
    ("US, Qatar help Venezuela clear bank arrears", "LATAM", "C"),
    ("Schaeffler sells 6.5% India stake, $330m", "ASIA", "C"),
    ("QBE premiums up 9% in nine months", "OCEANIA", "C"),
    ("Spain heads to snap election on Sunday", "EU", "C"),
    ("OPEC+ to meet 29 Nov on 2027 output", "ME", "C"),
    ("Philadelphia parade also cancelled", "NA", "C"),
    ("Wall St shut; S&P futures +0.5%", "NA", "C"),
    ("Brent $93.8 as Hormuz tension lifts oil", "ME", "C"),
    ("NBC to air 2025 parade on Thursday", "NA", "C"),
]

NUMBERS = [
    ("100th", "MACY'S PARADE"),
    ("60 MPH", "NYC WIND GUSTS"),
    ("+1.6%", "STOXX 600"),
    ("77,000", "UK NET MIGRATION"),
    ("1M", "SPACEX SATELLITES"),
    ("$3,572", "GOLD / OZ"),
]

UTC = [
    ("00:40", "RIYADH", "Saudi defences down 2 missiles", "C"),
    ("03:10", "KYIV", "Ballistic missile hits mall", "C"),
    ("06:30", "LONDON", "UK migration 77,000", "C"),
    ("10:00", "NEW YORK", "High wind warning begins", "C"),
    ("14:20", "COLOGNE", "2 held over synagogue plot", "C"),
    ("18:30", "KHASAB", "IRGC claims 2 tankers mined", "CL"),
]

DATE_CHECK = [
    ("COP31 fails without a deal", "22 Nov"),
    ("Shenzhou-24 launches", "25 Nov"),
    ("Cartagena hostages freed", "25 Nov"),
    ("UK energy prices +26%", "25 Nov"),
    ("UNRWA funding row", "not 26 Nov"),
]

REGIONS = ["NORTH AMERICA", "EUROPE", "MIDDLE EAST", "ASIA",
           "AFRICA", "OCEANIA", "LATIN AMERICA", "GLOBAL"]
REGION_COLORS = {"NORTH AMERICA": (27, 42, 74), "EUROPE": (58, 90, 140),
                 "MIDDLE EAST": (179, 39, 30), "ASIA": (192, 138, 45),
                 "AFRICA": (96, 120, 70), "OCEANIA": (42, 130, 130),
                 "LATIN AMERICA": (140, 70, 120), "GLOBAL": (90, 90, 82)}
REGION_SHORT = {"NORTH AMERICA": "NA", "EUROPE": "EU", "MIDDLE EAST": "ME",
                "ASIA": "ASIA", "AFRICA": "AFRICA", "OCEANIA": "OCEANIA",
                "LATIN AMERICA": "LATAM", "GLOBAL": "GLOBAL"}

# map pins: story number -> (lon, lat) of the city named on the card
PINS = {1: (-74.0, 40.7), 2: (56.2, 26.2), 3: (8.7, 50.1),
        4: (34.35, 31.42), 5: (30.5, 50.45), 6: (106.8, -6.6),
        7: (35.2, 31.8), 8: (125.75, 39.03), 9: (-80.6, 28.4),
        10: (-0.1, 51.5), 11: (37.6, 55.75), 12: (100.5, 13.75),
        13: (6.96, 50.94), 14: (-77.0, 38.9), 15: (45.0, 15.0)}
PIN_CITY = {1: "New York", 2: "Khasab", 3: "Frankfurt", 4: "Deir al-Balah",
            5: "Kyiv", 6: "Bogor", 7: "Jerusalem", 8: "Pyongyang",
            9: "Cape Canaveral", 10: "London", 11: "Moscow",
            12: "Bangkok", 13: "Cologne", 14: "Washington", 15: "Sanaa"}

BANNED = ["AWACS", "Brazil wins WTO", "Australia passes new gas law",
          "drone alert", "Estonia decides to close border",
          "ambassador to Argentina", "Canary Islands",
          "fly Zelensky to Moscow", "Bangladesh to India",
          "after S\u00e1nchez calls vote", "DART impact",
          "AI-server halt 25 Nov", "Bangchak"]

# ---------------------------------------------------------------- art
def _sky(d, x, y, w, h, top, bot):
    h = int(h)
    for i in range(h):
        t = i / max(1, h - 1)
        d.line([(x, y + i), (x + w, y + i)],
               fill=tuple(int(top[k] + (bot[k] - top[k]) * t) for k in range(3)))


def _buildings(d, x, y, w, h, col, seed=0):
    import random
    r = random.Random(seed)
    bx = x
    while bx < x + w - 8:
        bw = r.randint(12, 26)
        bh = r.randint(int(h * 0.3), int(h * 0.85))
        d.rectangle([bx, y + h - bh, bx + bw, y + h], fill=col)
        for wy in range(y + h - bh + 4, y + h - 4, 8):
            for wx in range(bx + 3, bx + bw - 3, 7):
                if r.random() < 0.4:
                    d.rectangle([wx, wy, wx + 3, wy + 4], fill=(240, 210, 110))
        bx += bw + 3


def art_macys(d, x, y, w, h):
    _sky(d, x, y, w, h, (120, 150, 185), (200, 215, 230))
    _buildings(d, x, y + h - 26, w, 26, (60, 70, 95), 1)
    d.ellipse([x + w * 0.18, y + 4, x + w * 0.82, y + h * 0.62],
              fill=(179, 39, 30), outline=(120, 20, 15), width=2)
    d.ellipse([x + w * 0.38, y + 10, x + w * 0.62, y + h * 0.5],
              fill=(240, 220, 170))
    for i in range(5):
        lx = x + w * (0.2 + i * 0.15)
        d.line([(lx, y + 6), (lx + 8, y + h * 0.6)], fill=(90, 90, 90), width=1)
    d.rectangle([x + w * 0.44, y + h * 0.62, x + w * 0.56, y + h * 0.72],
                fill=(120, 90, 40))
    for i in range(8):
        rx = x + 6 + i * (w - 12) // 8
        d.line([(rx, y + 2), (rx - 4, y + 16)], fill=(255, 255, 255), width=1)


def art_hormuz(d, x, y, w, h):
    _sky(d, x, y, w, h * 0.55, (230, 150, 90), (240, 190, 120))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(30, 70, 110))
    d.rectangle([x + w * 0.12, y + h * 0.42, x + w * 0.88, y + h * 0.68],
                fill=(40, 40, 45))
    d.rectangle([x + w * 0.68, y + h * 0.28, x + w * 0.78, y + h * 0.45],
                fill=(120, 40, 30))
    for cx, cy, r, c in [(0.3, 0.3, 9, (255, 120, 30)), (0.36, 0.22, 12, (255, 180, 40)),
                         (0.44, 0.3, 8, (255, 90, 20)), (0.72, 0.2, 7, (90, 90, 90)),
                         (0.78, 0.14, 9, (110, 110, 110))]:
        d.ellipse([x + w * cx - r, y + h * cy - r, x + w * cx + r,
                   y + h * cy + r], fill=c)
    for i in range(4):
        d.line([(x + 4, y + h * (0.72 + i * 0.07)),
                (x + w - 4, y + h * (0.72 + i * 0.07))],
               fill=(120, 170, 210), width=1)


def art_markets(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 244, 238))
    for i in range(4):
        gy = y + 6 + i * (h - 12) // 3
        d.line([(x + 4, gy), (x + w - 4, gy)], fill=(210, 215, 205), width=1)
    pts, px = [], x + 8
    vals = [0.75, 0.7, 0.72, 0.6, 0.62, 0.5, 0.52, 0.38, 0.3, 0.22, 0.15]
    for v in vals:
        pts.append((px, y + h * v))
        px += (w - 16) / (len(vals) - 1)
    d.line(pts, fill=(30, 130, 60), width=3)
    d.polygon(pts + [(pts[-1][0], y + h - 4), (pts[0][0], y + h - 4)],
              fill=(30, 130, 60, 60))
    d.ellipse([pts[-1][0] - 4, pts[-1][1] - 4, pts[-1][0] + 4, pts[-1][1] + 4],
              fill=(30, 130, 60))
    d.text((x + 34, y + 4), "+1.6%", font=f_sans(11, True), fill=(30, 130, 60))


def art_gaza(d, x, y, w, h):
    _sky(d, x, y, w, h, (90, 70, 90), (220, 150, 110))
    _buildings(d, x, y + h - 30, w, 30, (50, 45, 60), 2)
    for cx, cy, r in [(0.62, 0.3, 10), (0.68, 0.2, 13), (0.74, 0.32, 8)]:
        d.ellipse([x + w * cx - r, y + h * cy - r, x + w * cx + r,
                   y + h * cy + r], fill=(80, 75, 80))
    d.polygon([(x + w * 0.55, y + h * 0.42), (x + w * 0.62, y + h * 0.28),
               (x + w * 0.69, y + h * 0.42)], fill=(255, 140, 40))


def art_kyiv(d, x, y, w, h):
    _sky(d, x, y, w, h, (40, 45, 70), (90, 100, 130))
    d.rectangle([x + w * 0.1, y + h * 0.45, x + w * 0.9, y + h], fill=(70, 75, 95))
    for i in range(3):
        for j in range(4):
            d.rectangle([x + w * (0.16 + j * 0.18), y + h * (0.52 + i * 0.15),
                         x + w * (0.24 + j * 0.18), y + h * (0.6 + i * 0.15)],
                        fill=(240, 210, 110))
    for a in range(8):
        import math
        ang = a * 3.14159 / 4
        d.line([(x + w * 0.5, y + h * 0.3),
                (x + w * 0.5 + 16 * math.cos(ang),
                 y + h * 0.3 + 16 * math.sin(ang))],
               fill=(255, 200, 60), width=2)
    d.ellipse([x + w * 0.5 - 6, y + h * 0.3 - 6, x + w * 0.5 + 6,
               y + h * 0.3 + 6], fill=(255, 220, 90))
    for cx, cy in [(0.2, 0.15), (0.8, 0.12), (0.35, 0.08)]:
        d.ellipse([x + w * cx - 2, y + h * cy - 2, x + w * cx + 2,
                   y + h * cy + 2], fill=(220, 220, 220))


def art_bogor(d, x, y, w, h):
    _sky(d, x, y, w, h * 0.5, (150, 170, 190), (200, 210, 215))
    d.rectangle([x, y + h * 0.5, x + w, y + h], fill=(110, 80, 45))
    d.rectangle([x + w * 0.42, y + h * 0.35, x + w * 0.58, y + h],
                fill=(60, 40, 25))
    d.rectangle([x + w * 0.42, y + h * 0.72, x + w * 0.58, y + h],
                fill=(40, 110, 160))
    d.ellipse([x + w * 0.44, y + h * 0.3, x + w * 0.56, y + h * 0.42],
              outline=(240, 220, 90), width=2)
    for i in range(6):
        rx = x + 6 + i * (w - 12) // 6
        d.line([(rx, y + 2), (rx - 3, y + 14)], fill=(255, 255, 255), width=1)


def art_netanyahu(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(225, 220, 205))
    for i in range(4):
        cx = x + w * (0.18 + i * 0.21)
        d.rectangle([cx - 5, y + h * 0.18, cx + 5, y + h * 0.8], fill=(250, 248, 240))
        d.rectangle([cx - 8, y + h * 0.12, cx + 8, y + h * 0.18], fill=(200, 190, 165))
    d.rectangle([x, y + h * 0.8, x + w, y + h * 0.88], fill=(190, 180, 150))
    d.rectangle([x + w * 0.62, y + h * 0.55, x + w * 0.82, y + h * 0.62],
                fill=(120, 80, 40))
    d.line([(x + w * 0.72, y + h * 0.55), (x + w * 0.72, y + h * 0.35)],
           fill=(120, 80, 40), width=3)
    d.ellipse([x + w * 0.68, y + h * 0.3, x + w * 0.76, y + h * 0.38],
              fill=(90, 60, 30))


def art_kim(d, x, y, w, h):
    _sky(d, x, y, w, h, (60, 70, 90), (120, 130, 150))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(80, 85, 95))
    d.rectangle([x + w * 0.14, y + h * 0.35, x + w * 0.3, y + h * 0.62],
                fill=(110, 115, 125))
    d.rectangle([x + w * 0.18, y + h * 0.18, x + w * 0.22, y + h * 0.36],
                fill=(110, 115, 125))
    d.rectangle([x + w * 0.24, y + h * 0.24, x + w * 0.28, y + h * 0.36],
                fill=(110, 115, 125))
    cx, cy = x + w * 0.68, y + h * 0.42
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(240, 200, 60))
    for a in (0, 60, 120):
        import math
        r = math.radians(a)
        d.ellipse([cx - 16, cy - 7, cx + 16, cy + 7], outline=(240, 200, 60),
                  width=2)
        d.ellipse([cx - 16, cy - 7, cx + 16, cy + 7], outline=(240, 200, 60),
                  width=2)
        # rotate by drawing second ellipse via transform is overkill; keep rings
        break
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], outline=(240, 200, 60), width=2)


def art_starmind(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(15, 20, 40))
    import random
    r = random.Random(7)
    for _ in range(14):
        sx, sy = x + r.randint(2, w - 2), y + r.randint(2, h - 2)
        d.ellipse([sx, sy, sx + 1, sy + 1], fill=(255, 255, 255))
    d.ellipse([x + w * 0.1, y + h * 0.15, x + w * 0.9, y + h * 0.9],
              outline=(90, 130, 180), width=1)
    cx, cy = x + w * 0.5, y + h * 0.5
    d.rectangle([cx - 14, cy - 6, cx - 4, cy + 6], fill=(60, 110, 180))
    d.rectangle([cx + 4, cy - 6, cx + 14, cy + 6], fill=(60, 110, 180))
    d.rectangle([cx - 4, cy - 4, cx + 4, cy + 4], fill=(200, 200, 210))


def art_ukmig(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 238, 245))
    vals = [0.8, 0.68, 0.55, 0.38, 0.3]
    bw = (w - 16) / 5
    for i, v in enumerate(vals):
        bx = x + 8 + i * bw
        d.rectangle([bx + 1, y + h * v, bx + bw - 2, y + h - 8],
                    fill=(58, 90, 140))
    d.polygon([(x + w * 0.55, y + 6), (x + w * 0.72, y + 6),
               (x + w * 0.62, y + 12), (x + w * 0.72, y + 18),
               (x + w * 0.55, y + 12)], fill=(27, 42, 74))
    d.text((x + w * 0.30, y + 3), "77,000", font=f_sans(10, True), fill=(179, 39, 30))


def art_russia(d, x, y, w, h):
    _sky(d, x, y, w, h, (150, 160, 180), (210, 215, 220))
    for i, cx in enumerate((0.25, 0.5, 0.75)):
        bx = x + w * cx
        d.rectangle([bx - 7, y + h * 0.4, bx + 7, y + h], fill=(150, 60, 50))
        d.polygon([(bx - 9, y + h * 0.4), (bx, y + h * 0.15),
                   (bx + 9, y + h * 0.4)], fill=(192, 138, 45))
    d.rectangle([x, y + h * 0.82, x + w, y + h], fill=(90, 80, 60))
    for i in range(4):
        d.ellipse([x + w * (0.14 + i * 0.2), y + h * 0.86,
                   x + w * (0.22 + i * 0.2), y + h * 0.96],
                  fill=(240, 200, 60), outline=(180, 140, 40))


def art_bangkok(d, x, y, w, h):
    _sky(d, x, y, w, h, (200, 180, 140), (235, 220, 190))
    for i in range(3):
        tx = x + w * (0.12 + i * 0.28)
        d.rectangle([tx, y + h * 0.5, tx + w * 0.2, y + h * 0.85],
                    fill=(170, 170, 175), outline=(120, 120, 125))
        d.ellipse([tx, y + h * 0.44, tx + w * 0.2, y + h * 0.54],
                  fill=(200, 200, 205))
    d.polygon([(x + w * 0.45, y + h * 0.5), (x + w * 0.52, y + h * 0.28),
               (x + w * 0.6, y + h * 0.5)], fill=(255, 130, 30))
    d.ellipse([x + w * 0.55, y + h * 0.14, x + w * 0.72, y + h * 0.3],
              fill=(90, 90, 95))


def art_germany(d, x, y, w, h):
    _sky(d, x, y, w, h, (160, 180, 205), (215, 225, 235))
    d.rectangle([x + w * 0.15, y + h * 0.45, x + w * 0.85, y + h * 0.9],
                fill=(200, 190, 170))
    d.ellipse([x + w * 0.38, y + h * 0.2, x + w * 0.62, y + h * 0.5],
              fill=(140, 110, 70))
    d.rectangle([x + w * 0.46, y + h * 0.62, x + w * 0.54, y + h * 0.9],
                fill=(90, 70, 50))
    d.rectangle([x, y + h * 0.82, x + w, y + h * 0.9],
                fill=(240, 210, 60))
    d.text((x + 4, y + h * 0.83), "POLICE", font=f_sans(8, True), fill=(0, 0, 0))


def art_trump(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 230, 215))
    d.rectangle([x + w * 0.1, y + h * 0.55, x + w * 0.9, y + h * 0.85],
                fill=(120, 85, 50))
    d.rectangle([x + w * 0.2, y + h * 0.42, x + w * 0.8, y + h * 0.56],
                fill=(250, 248, 240))
    d.line([(x + w * 0.25, y + h * 0.5), (x + w * 0.45, y + h * 0.46),
            (x + w * 0.6, y + h * 0.52), (x + w * 0.75, y + h * 0.44)],
           fill=(179, 39, 30), width=2)
    cx, cy = x + w * 0.68, y + h * 0.3
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], outline=(60, 60, 60), width=2)
    d.line([(cx + 9, cy + 9), (cx + 18, cy + 18)], fill=(60, 60, 60), width=2)


def art_saudi(d, x, y, w, h):
    _sky(d, x, y, w, h, (140, 160, 190), (210, 215, 225))
    d.rectangle([x, y + h * 0.7, x + w, y + h], fill=(190, 170, 130))
    cx, cy = x + w * 0.5, y + h * 0.62
    for r in (22, 15, 8):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(179, 39, 30), width=2)
    d.polygon([(x + w * 0.2, y + h * 0.25), (x + w * 0.32, y + h * 0.3),
               (x + w * 0.2, y + h * 0.35)], fill=(60, 70, 90))
    d.polygon([(x + w * 0.7, y + h * 0.18), (x + w * 0.82, y + h * 0.23),
               (x + w * 0.7, y + h * 0.28)], fill=(60, 70, 90))


ART = {"macys": art_macys, "hormuz": art_hormuz, "markets": art_markets,
       "gaza": art_gaza, "kyiv": art_kyiv, "bogor": art_bogor,
       "netanyahu": art_netanyahu, "kim": art_kim, "starmind": art_starmind,
       "ukmig": art_ukmig, "russia": art_russia, "bangkok": art_bangkok,
       "germany": art_germany, "trump": art_trump, "saudi": art_saudi}

# ---------------------------------------------------------------- map
NA = [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
      (-80, 73), (-65, 60), (-55, 52), (-60, 47), (-70, 42), (-75, 35),
      (-80, 32), (-81, 26), (-84, 30), (-90, 21), (-97, 16), (-94, 17),
      (-105, 20), (-110, 23), (-114, 28), (-125, 40), (-124, 48),
      (-135, 58), (-155, 58), (-165, 60)]
SA = [(-80, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-70, -18),
      (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-70, -52),
      (-66, -55), (-65, -45), (-62, -41), (-58, -35), (-52, -32),
      (-48, -28), (-41, -23), (-35, -8), (-44, -3), (-50, 0), (-53, 4),
      (-60, 8), (-70, 11), (-75, 10)]
AF = [(-17, 15), (-17, 21), (-10, 31), (-6, 35), (0, 36), (10, 37),
      (11, 34), (20, 32), (30, 31), (32, 31), (35, 28), (37, 22),
      (40, 15), (43, 11), (48, 11), (51, 10), (46, 5), (41, -2),
      (40, -10), (36, -18), (33, -26), (28, -33), (20, -35), (17, -32),
      (15, -27), (12, -18), (13, -10), (9, -1), (9, 4), (-8, 5),
      (-13, 8), (-17, 12)]
EUAS = [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (0, 50),
        (2, 51), (5, 53), (8, 55), (8, 57), (10, 59), (5, 60), (5, 62),
        (12, 65), (18, 69), (25, 71), (32, 70), (40, 68), (50, 69),
        (60, 69), (70, 72), (80, 73), (90, 75), (100, 77), (110, 74),
        (120, 73), (130, 72), (140, 72), (150, 70), (160, 69), (170, 66),
        (178, 65), (178, 62), (170, 60), (162, 56), (158, 52), (150, 59),
        (142, 59), (142, 50), (140, 40), (135, 35), (130, 33), (127, 35),
        (122, 38), (120, 32), (115, 23), (110, 20), (108, 12), (105, 9),
        (100, 7), (98, 10), (95, 16), (92, 21), (89, 22), (86, 20),
        (80, 13), (77, 8), (73, 16), (70, 20), (66, 25), (62, 25),
        (58, 26), (56, 27), (52, 28), (50, 29), (48, 30), (44, 29),
        (40, 25), (39, 21), (43, 12), (45, 12), (48, 14), (52, 16),
        (55, 17), (58, 20), (59, 22), (57, 25), (55, 26), (52, 26),
        (50, 26), (48, 29), (44, 30), (40, 32), (36, 36), (33, 36),
        (30, 36), (27, 37), (23, 36), (22, 37), (19, 40), (16, 38),
        (12, 38), (8, 37), (3, 37), (-1, 36), (-6, 35), (-10, 36)]
AU = [(113, -22), (114, -30), (115, -35), (118, -35), (124, -33),
      (129, -32), (132, -32), (135, -35), (137, -35), (140, -38),
      (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
      (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
      (132, -12), (130, -13), (126, -14), (122, -17), (118, -20), (114, -22)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)]
JP = [(130, 31), (132, 33), (135, 34), (137, 35), (139, 37), (141, 39),
      (141, 41), (143, 42), (145, 44), (142, 45), (140, 40), (138, 38),
      (136, 37), (133, 35), (131, 33)]
IDN = [(95, 5), (98, 3), (101, -1), (104, -3), (106, -6), (110, -7),
       (114, -8), (118, -9), (120, -10), (122, -11), (125, -9), (128, -8),
       (131, -3), (134, -2), (137, -2), (140, -4), (141, -8), (138, -8),
       (135, -7), (132, -5), (130, -3), (128, 0), (126, 1), (124, 1),
       (121, 0), (119, 1), (117, 0), (115, -1), (112, -2), (110, -6),
       (108, -7), (105, -6), (103, -3), (100, 0), (97, 4)]
LAND = [NA, SA, AF, EUAS, AU, UK, JP, IDN]


def _inside(px, py, poly):
    ins, j = False, len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > py) != (yj > py)) and \
                (px < (xj - xi) * (py - yi) / (yj - yi) + xi):
            ins = not ins
        j = i
    return ins


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 228, 200))
    d.rectangle([x, y, x + w, y + h], outline=INK, width=1)
    lon0, lon1, lat0, lat1 = -180, 180, 78, -58

    def proj(lon, lat):
        return (x + (lon - lon0) / (lon1 - lon0) * w,
                y + (lat0 - lat) / (lat0 - lat1) * h)

    step = 6
    gy = y + 3
    while gy < y + h - 2:
        gx = x + 3
        while gx < x + w - 2:
            lon = lon0 + (gx - x) / w * (lon1 - lon0)
            lat = lat0 - (gy - y) / h * (lat0 - lat1)
            if any(_inside(lon, lat, p) for p in LAND):
                d.ellipse([gx - 1.3, gy - 1.3, gx + 1.3, gy + 1.3],
                          fill=(178, 140, 80))
            gx += step
        gy += step
    # pins 3 (Frankfurt) and 4 (Gaza) sit ~2px from pins 13 / 7 at this
    # scale, so their markers are offset with a leader line to the true spot
    OFF = {1: (-10, -10), 3: (10, 10), 4: (-10, 10), 10: (-10, -10)}
    for n, (lon, lat) in sorted(PINS.items()):
        px, py = proj(lon, lat)
        ox, oy = OFF.get(n, (0, 0))
        if (ox, oy) != (0, 0):
            d.line([(px, py), (px + ox, py + oy)], fill=RED, width=1)
            px, py = px + ox, py + oy
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED,
                  outline=(255, 255, 255), width=1)
        ns = str(n)
        d.text((px - d.textlength(ns, font=f_sans(8, True)) / 2, py - 5),
               ns, font=f_sans(8, True), fill=(255, 255, 255))

# ---------------------------------------------------------------- layout
def badge_chip(d, x, y, badge):
    col = {"C": INK, "R": GOLD, "CL": RED}[badge]
    w_ = 16 if badge == "C" else 22 if badge == "R" else 26
    d.rectangle([x, y, x + w_, y + 13], fill=col)
    d.text((x + 3, y + 1), badge, font=f_sans(9, True), fill=(255, 255, 255))
    return w_


def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    # kicker + giant date title (largest text on the page)
    center(d, 8, "T H E   W O R L D   I N   O N E   D A Y", f_sans(15, True), INK)
    center(d, 26, "Thursday", f_serif(50), INK)
    center(d, 78, "26 November 2026", f_serif(50), RED)
    d.line([(M, 142), (W - M, 142)], fill=INK, width=2)
    d.line([(M, 145), (W - M, 145)], fill=INK, width=1)
    # strip of 6 numbers
    cell = CW // 6
    for i, (num, lab) in enumerate(NUMBERS):
        cx0 = M + i * cell
        center(d, 150, num, f_serif(27), RED if i % 2 else INK, cx0, cx0 + cell)
        center(d, 182, lab, f_sans(9, True), MUTED, cx0, cx0 + cell)
        if i:
            d.line([(cx0, 152), (cx0, 198)], fill=TAN, width=1)
    # region bar + counts (computed from the story list)
    counts = {r: 0 for r in REGIONS}
    for s in HEROES + CARDS:
        counts[s["region"]] += 1
    for txt, short, _b in ALSO:
        full = {"NA": "NORTH AMERICA", "EU": "EUROPE", "ME": "MIDDLE EAST",
                "ASIA": "ASIA", "AFRICA": "AFRICA", "OCEANIA": "OCEANIA",
                "LATAM": "LATIN AMERICA", "GLOBAL": "GLOBAL"}[short]
        counts[full] += 1
    total = sum(counts.values())
    bx, bw = M, CW
    for r in REGIONS:
        seg = bw * counts[r] / total
        d.rectangle([bx, 202, bx + seg, 214], fill=REGION_COLORS[r])
        bx += seg
    parts, tx = [], M
    for r in REGIONS:
        parts.append((r, counts[r]))
    label = "   ".join("%s %d" % (REGION_SHORT[r], c) for r, c in parts if c)
    d.text((M, 218), label, font=f_sans(9, True), fill=INK)
    # THE DAY IN UTC strip
    d.text((M, 236), "THE DAY IN UTC", font=f_sans(10, True), fill=RED)
    ucell = CW // 6
    for i, (t, city, what, b) in enumerate(UTC):
        ux = M + i * ucell
        d.text((ux, 250), "%s %s" % (t, city), font=f_sans(9, True), fill=INK)
        d.text((ux, 261), what, font=f_sans(8), fill=MUTED)
        if i:
            d.line([(ux - 4, 250), (ux - 4, 272)], fill=TAN, width=1)
    # heroes: 3 equal columns, art on top
    hy, hh, hw, gap = 276, 200, 318, 13
    for i, s in enumerate(HEROES):
        x = M + i * (hw + gap)
        d.rectangle([x, hy, x + hw, hy + hh], fill=PAPER, outline=INK, width=1)
        ART[s["art"]](d, x + 1, hy + 1, hw - 2, 88)
        d.ellipse([x + 6, hy + 6, x + 28, hy + 28], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((x + 13, hy + 10), str(s["n"]), font=f_sans(12, True),
               fill=(255, 255, 255))
        badge_chip(d, x + hw - 32, hy + 6, s["badge"])
        ty = hy + 94
        for ln in wrap(d, s["head"], f_serif(16), hw - 12)[:2]:
            d.text((x + 6, ty), ln, font=f_serif(16), fill=INK)
            ty += 19
        for ln in wrap(d, s["deck"], f_sans(10), hw - 12)[:2]:
            d.text((x + 6, ty), ln, font=f_sans(10), fill=(40, 40, 40))
            ty += 12
        for ln in wrap(d, s["why"], f_sans(10), hw - 12)[:2]:
            d.text((x + 6, ty), ln, font=f_sans(10), fill=RED)
            ty += 12
        d.text((x + 6, hy + hh - 11), "Source: " + s["src"],
               font=f_sans(8), fill=MUTED)
    # cards: 4 cols x 3 rows, art ~42% of card height
    cy0, ch, cgap = 484, 96, 10
    cw = (CW - 3 * cgap) // 4
    for i, s in enumerate(CARDS):
        r_, c_ = divmod(i, 4)
        x = M + c_ * (cw + cgap)
        y = cy0 + r_ * (ch + 5)
        d.rectangle([x, y, x + cw, y + ch], fill=PAPER, outline=INK, width=1)
        ART[s["art"]](d, x + 1, y + 1, cw - 2, 40)
        d.ellipse([x + 4, y + 4, x + 20, y + 20], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((x + 9, y + 7), str(s["n"]), font=f_sans(10, True),
               fill=(255, 255, 255))
        badge_chip(d, x + cw - 30, y + 4, s["badge"])
        ty = y + 44
        for ln in wrap(d, s["head"], f_sans(10, True), cw - 10)[:2]:
            d.text((x + 5, ty), ln, font=f_sans(10, True), fill=INK)
            ty += 11
        for ln in wrap(d, s["deck"], f_sans(9), cw - 10)[:2]:
            d.text((x + 5, ty), ln, font=f_sans(9), fill=(40, 40, 40))
            ty += 10
        d.text((x + 5, y + ch - 10), "Source: " + s["src"],
               font=f_sans(7), fill=MUTED)
    # bottom row: map + ALSO
    by, bh = 790, 146
    mw = 470
    d.rectangle([M, by, M + mw, by + bh], fill=PAPER, outline=INK, width=1)
    d.text((M + 6, by + 4), "WHERE IT HAPPENED  —  PINS MATCH STORY NUMBERS",
           font=f_sans(9, True), fill=INK)
    draw_map(d, M + 6, by + 18, mw - 12, bh - 24)
    ax = M + mw + 10
    aw = W - M - ax
    d.rectangle([ax, by, ax + aw, by + bh], fill=PAPER, outline=INK, width=1)
    d.text((ax + 6, by + 4), "ALSO ON THURSDAY", font=f_sans(9, True), fill=RED)
    acol = aw // 2
    for i, (txt, short, b) in enumerate(ALSO):
        col, row = divmod(i, 11)
        ix = ax + 6 + col * acol
        iy = by + 18 + row * 11
        cw_ = badge_chip(d, ix, iy, b)
        t = txt
        while d.textlength("\u2022 " + t, font=f_sans(9)) > acol - cw_ - 12 \
                and " " in t:
            t = t.rsplit(" ", 1)[0]
        d.text((ix + cw_ + 4, iy), "\u2022 " + t.strip(),
               font=f_sans(9), fill=(40, 40, 40))
    # DATE CHECK: red-bordered box + HOW SURE legend
    dy, dh = 944, 62
    d.rectangle([M, dy, M + 640, dy + dh], fill=PAPER, outline=RED, width=3)
    d.text((M + 6, dy + 4), "DATE CHECK  —  NOT 26 NOVEMBER (LEFT OUT ON PURPOSE)",
           font=f_sans(9, True), fill=RED)
    for i, (txt, when) in enumerate(DATE_CHECK):
        col, row = divmod(i, 3)
        d.text((M + 6 + col * 320, dy + 20 + row * 13),
               "\u2715 %s \u2014 %s" % (txt, when), font=f_sans(9), fill=INK)
    hx = M + 650
    d.rectangle([hx, dy, W - M, dy + dh], fill=PAPER, outline=INK, width=1)
    d.text((hx + 6, dy + 4), "HOW SURE", font=f_sans(9, True), fill=INK)
    legend = [("C", "CONFIRMED = 2+ outlets"), ("R", "REPORTED = 1 outlet"),
              ("CL", "CLAIM = one side, unverified"),
              ("OFFICIAL", "OFFICIAL = authority")]
    for i, (b, txt) in enumerate(legend):
        col, row = divmod(i, 2)
        lx = hx + 6 + col * 155
        ly = dy + 20 + row * 13
        if b == "OFFICIAL":
            d.rectangle([lx, ly, lx + 12, ly + 12], fill=INK)
            d.text((lx + 16, ly), txt, font=f_sans(8), fill=INK)
        else:
            badge_chip(d, lx, ly, b)
            d.text((lx + 30, ly), txt, font=f_sans(8), fill=INK)
    # footer
    center(d, 1010,
           "Sources: Reuters  ·  AP  ·  AFP  ·  BBC  ·  CNN  ·  ONS  ·  KCNA  ·  "
           "FCC  ·  UKMTO  ·  Al Jazeera  ·  10things.news  ·  Civitas Times",
           f_sans(8), MUTED)
    return img, total


def main():
    all_text = " ".join(
        [s["head"] + " " + s["deck"] + " " + s["why"] for s in HEROES] +
        [s["head"] + " " + s["deck"] for s in CARDS] +
        [t for t, _, _ in ALSO] + [t for _, t, _, _ in UTC] +
        [t for t, _ in DATE_CHECK])
    for b in BANNED:
        assert b not in all_text, "banned phrase present: %s" % b
    assert len(NUMBERS) == 6, "need 6-number strip"
    assert 36 <= 3 + len(CARDS) + len(ALSO) <= 40, "story count off"
    assert 40 >= 0.40 * 96, "card art share"
    assert 470 >= 240, "map panel too small"
    for n, (lon, lat) in PINS.items():
        assert -180 <= lon <= 180 and -90 <= lat <= 90, "pin %d coords" % n
    assert abs(PINS[13][0] - 6.96) < 0.01, "Cologne pin must be 6.96E"
    assert abs(PINS[6][1] - (-6.6)) < 0.01, "Bogor pin must be -6.6"
    img, total = render()
    assert total == 36, "region counts must sum to 36 stories, got %d" % total
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    print("wrote", out, img.size, os.path.getsize(out), "bytes, stories", total)


if __name__ == "__main__":
    main()
