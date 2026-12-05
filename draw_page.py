#!/usr/bin/env python3
"""Draw entry.png for the make.fun bounty news-image-20261204.

Flat-vector infographic: Friday 4 December 2026 world news on one 1024x1024
page. Drawn entirely in code with PIL (geometric shapes only, no photos, no
image-generation model). Deterministic: no randomness, no timestamps.
"""

import hashlib
import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024

# --- Colours ---
PAPER = (247, 243, 232)
NAVY = (26, 47, 90)
RED = (176, 30, 36)
INK = (28, 28, 28)
MUTED = (90, 83, 72)
GREEN = (46, 125, 50)
GREYBLUE = (91, 122, 153)
CARD_BG = (255, 252, 244)
CARD_EDGE = (210, 202, 180)
ILLU_BG = (240, 236, 224)
WHITE = (255, 255, 255)
ORANGE = (217, 142, 31)
LIGHTGREY = (180, 175, 160)
MIDGREY = (120, 115, 105)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FONT_DIR + "DejaVuSerif-Bold.ttf"
SANS_B = FONT_DIR + "DejaVuSans-Bold.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"

BADGE_COLORS = {
    "OFFICIAL": NAVY,
    "CONFIRMED": GREEN,
    "REPORTED": GREYBLUE,
    "CLAIM": RED,
}

REGION_COLORS = {
    "EUROPE": (47, 93, 138),
    "MIDDLE EAST": (176, 30, 36),
    "AFRICA": (217, 142, 31),
    "E. ASIA": (46, 125, 91),
    "S. ASIA": (122, 79, 163),
    "OCEANIA": (31, 138, 156),
    "S. AMERICA": (194, 94, 122),
    "N. AMERICA": (91, 122, 153),
    "GLOBAL": (107, 107, 107),
    "SE ASIA": (0, 128, 128),
    "FAR EAST": (90, 60, 120),
    "CARIBBEAN": (0, 150, 136),
}

# Region counts, research.md section 5 order. Total = 38.
REGIONS = [
    ("MIDDLE EAST", 9), ("EUROPE", 8), ("N. AMERICA", 6), ("GLOBAL", 3),
    ("S. ASIA", 3), ("AFRICA", 2), ("E. ASIA", 2), ("SE ASIA", 1),
    ("FAR EAST", 1), ("S. AMERICA", 1), ("OCEANIA", 1), ("CARIBBEAN", 1),
]

BIG_NUMBERS = [
    ("\u22126,000", "US payrolls in November vs +90,000 expected (BLS)"),
    ("\u22127.81%", "Nvidia's fall; ~$270bn erased (WSJ/AP)"),
    ("\u20ac1.79bn", "EU defence payment to Ukraine (European Commission)"),
    ("6.00%", "India's repo rate after a 50bp hike (RBI)"),
    ("10 km", "Shiveluch ash column; aviation code RED (Tokyo VAAC)"),
    ("23", "migrants dead off Tunisia, incl. 4 children (Reuters/AFP)"),
]

# Timeline labels shortened so neighbouring labels never overlap at 10px.
TIMELINE = [
    ("03:51", "Shiveluch erupts"),
    ("04:30", "RBI hikes to 6%"),
    ("06:01", "Sarov blast"),
    ("12:06", "Tankers hit mines"),
    ("13:30", "US jobs \u22126,000"),
    ("19:30", "23 migrants dead"),
    ("22:11", "Nasdaq \u22122.37%"),
]

SUBTITLE = ("US jobs shock: \u22126,000 payrolls \u00b7 AI rout: Nvidia \u22127.8% "
            "\u00b7 Kyiv hit again: 2 killed")

COUNT_STRIP = ("38 DATED STORIES \u00b7 12 REGIONS \u00b7 17 FIELDS \u00b7 "
               "EVERY ONE FROM FRIDAY 4 DECEMBER 2026")

CARDS = [
    dict(title="US jobs shock: payrolls fall 6,000",
         body="November payrolls fell 6,000 vs +90,000 expected; jobless rate 4.0%.",
         why="Fed's rate-hike path now in doubt.",
         source="Reuters / BLS", badge="OFFICIAL",
         place="WASHINGTON, USA \u00b7 N. AMERICA \u00b7 ECONOMY", big=True),
    dict(title="AI rout: Nvidia sinks 7.8%",
         body="Nvidia fell 7.81%, erasing ~$270bn, as OpenAI revenue stalled; Nasdaq \u22122.37%.",
         why="AI trade wobbles as growth doubts spread.",
         source="WSJ / AP / Reuters", badge="CONFIRMED",
         place="GLOBAL \u00b7 GLOBAL \u00b7 MARKETS", big=True),
    dict(title="Russian missiles hit Kyiv again",
         body="Friday-evening ballistic missiles killed 2, hurt 11; fourth straight day of strikes.",
         why="Capital under daily attack as winter bites.",
         source="Reuters", badge="CONFIRMED",
         place="KYIV, UKRAINE \u00b7 EUROPE \u00b7 WAR", big=True),
    dict(title="Blast at Russia's nuclear centre kills 5",
         body="Explosion at Sarov weapons centre; radiation normal, officials say.",
         why="Second deadly blast there in 7 years.",
         source="BBC / Reuters", badge="CONFIRMED",
         place="SAROV, RUSSIA \u00b7 EUROPE \u00b7 SECURITY", big=False),
    dict(title="Three tankers hit mines in Hormuz",
         body="IRGC says three tankers struck mines since Thursday; Reuters could not verify.",
         why="20 tankers reported struck since 1 Nov.",
         source="Reuters (IRGC claim)", badge="CLAIM",
         place="STRAIT OF HORMUZ \u00b7 MIDDLE EAST \u00b7 ENERGY", big=False),
    dict(title="EU sends \u20ac1.79bn to Ukraine",
         body="Ninth defence payment buys drones and air defence; total now \u20ac19.9bn.",
         why="Kyiv's air shield gets European kit.",
         source="European Commission", badge="OFFICIAL",
         place="BRUSSELS \u00b7 EUROPE \u00b7 SECURITY", big=False),
    dict(title="India hikes rates 50bp to 6%",
         body="RBI's biggest hike since Sep 2022 after inflation breached 6%.",
         why="Growth forecast raised to 7.5% anyway.",
         source="Reuters / RBI", badge="OFFICIAL",
         place="MUMBAI, INDIA \u00b7 S. ASIA \u00b7 ECONOMY", big=False),
    dict(title="Yoon's sentence cut to 23 years",
         body="Seoul court cuts ex-president's drone-case term from 30 years.",
         why="Two offences counted as one, judges rule.",
         source="Reuters / Yonhap", badge="CONFIRMED",
         place="SEOUL, S. KOREA \u00b7 E. ASIA \u00b7 JUSTICE", big=False),
    dict(title="Volcano erupts, ash 10 km high",
         body="Shiveluch blast sends ash to 10 km; aviation code raised to red.",
         why="Plume reaches cruising altitude.",
         source="Tokyo VAAC / KVERT", badge="OFFICIAL",
         place="KAMCHATKA, RUSSIA \u00b7 FAR EAST \u00b7 DISASTERS", big=False),
    dict(title="Hostages seized at Pakistan mine",
         body="Militants seize workers at Barrick's Reko Diq copper project; count disputed.",
         why="One of the world's biggest undeveloped deposits.",
         source="Reuters", badge="REPORTED",
         place="BALOCHISTAN, PAKISTAN \u00b7 S. ASIA \u00b7 SECURITY", big=False),
    dict(title='Mercosur at a "red line"',
         body="Milei takes the helm, pushes solo deals; Lula warns the bloc may split.",
         why="Brazil may negotiate alone.",
         source="Reuters", badge="CONFIRMED",
         place="MONTEVIDEO, URUGUAY \u00b7 S. AMERICA \u00b7 TRADE", big=False),
    dict(title="23 migrants drown off Tunisia",
         body="Boat sinks near Mahdia; four children among the dead, 14 rescued.",
         why="1,133 dead on the route this year.",
         source="Reuters / AFP", badge="CONFIRMED",
         place="OFF MAHDIA, TUNISIA \u00b7 AFRICA \u00b7 MIGRATION", big=False),
]

ALSO = [
    "Bolton gets 6 months, $2.25m fine (AP)",
    "Italy strike hits ~70,000 flyers (The Local)",
    "Trump breaks ground on TSMC Arizona (Reuters)",
    "Paris: ~40 states target shadow fleet (AP)",
    "Netanyahu accepts Oct 7 inquiry (Times of Israel)",
    'Hezbollah "Friday of Anger" in Beirut (DW)',
    "Duterte testifies at impeachment trial (ABS-CBN)",
    "Abby Choi: three life sentences (Reuters)",
    "NZ coalition talks stall (Stuff / RNZ)",
    "Leaflet plane over Havana; jets scrambled (AP)",
    "OECD lifts 2026 growth to 3.2% (Reuters)",
    "Chutkan blocks Trump Arlington arch (AP)",
    "Johnson wins MN recount, 260th seat (AP)",
    "IMO talks end with no carbon deal (Reuters)",
    "Crypto market value below $2tn (Reuters)",
    "EU may probe Anthropic, OpenAI (Bloomberg)",
    "Iran hackers threaten US jails (Reuters)",
    "IDF kills six gunmen in S. Syria (IDF)",
    "US blockade cost Iran $33bn+ (CENTCOM)",
    "Pezeshkian: Iran open to US talks (Hindustan Times)",
    "Gaza sites declared disaster areas (WAFA)",
    "Saudi intercepts Riyadh missile (Drop Site)",
    "Houthi attacks displaced 429,000+ (Asharq)",
    "IED kills 9 travellers in Borno (CDA News)",
    "Ladakh polls: 71.85% turnout (The Hindu)",
    "Bologna 1\u20130 Roma, first Roma defeat (Flashscore)",
]

DATE_CHECK_ITEMS = (
    "Huang hearing 3 Dec \u00b7 Bitcoin low $50,910 3 Dec \u00b7 Gaza force 500 3 Dec "
    "\u00b7 Kyiv mall strike 3 Dec \u00b7 Trump 63 pardons 3 Dec \u00b7 Permitting law 3 Dec "
    "\u00b7 Lutnick subpoena 3 Dec \u00b7 DoorDash breach 3 Dec \u00b7 Houthi navy chief strike 3 Dec "
    "\u00b7 918 drones 3 Dec \u00b7 Hakimi award 2 Dec \u00b7 France poverty 2 Dec "
    "\u00b7 Nepal toll 5,366 3 Dec \u00b7 France\u2013Haiti vote 3 Dec \u00b7 Thaksin acquittal 2 Dec "
    "\u00b7 Bougainville vote 2 Dec \u00b7 WMO El Ni\u00f1o 3 Dec \u00b7 Spurs\u2013Fulham 3 Dec "
    "\u00b7 Kim China visit 1 Dec \u00b7 Epstein vote 2 Dec"
)

FOOTER = ("HOW SURE: OFFICIAL = officials' own words \u00b7 CONFIRMED = two or more "
          "major outlets \u00b7 REPORTED = one outlet \u00b7 CLAIM = one side's claim, "
          "unverified \u00b7 Scenes are drawn illustrations, not photographs.")

MAP_ROWS = [
    "",
    "     ######    ##                ####            ",
    "    ########   ###    ###   #################    ",
    "    #########   ##   ####  ##################   ",
    "     ########        ####   ################     ",
    "      ######          ##     ##############      ",
    "      #####                    ##########        ",
    "       ###           ##         ########         ",
    "       ##           ####        #######          ",
    "                   ######        #####           ",
    "          ##       ######         ###            ",
    "         ####       #####          ##            ",
    "         #####       ####                         ",
    "          ####       ###             ####        ",
    "          ###        ##             ######       ",
    "           ##                     ####  ##       ",
    "           #                       ##            ",
    "",
    "                                               #",
]
MAP_MARKS = [(1, 8, 6), (2, 14, 6), (3, 29, 3), (4, 32, 3), (5, 35, 8),
             (6, 24, 4), (7, 38, 8), (8, 43, 6), (9, 46, 3), (10, 37, 7),
             (11, 15, 12), (12, 26, 7)]

TRUNCATIONS = []
ADAPTATIONS = []


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, max_w, max_lines):
    """Greedy word wrap by measured width. Returns (lines, truncated)."""
    words = text.split(" ")
    lines = []
    cur = ""
    for word in words:
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    truncated = False
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        while lines and d.textlength(lines[-1] + "\u2026", font=font) > max_w \
                and len(lines[-1]) > 1:
            lines[-1] = lines[-1][:-1]
        lines[-1] = lines[-1].rstrip() + "\u2026"
        truncated = True
    return lines, truncated


def fit(d, text, path, sizes, max_w, max_lines):
    """Try font sizes largest-first; return (font, size, lines, truncated)."""
    for size in sizes:
        font = F(path, size)
        lines, truncated = wrap(d, text, font, max_w, max_lines)
        if not truncated:
            if size != sizes[0]:
                ADAPTATIONS.append(
                    "shrank %r to %dpx to fit %dpx/%d lines"
                    % (text[:40], size, max_w, max_lines))
            return font, size, lines, False
    font = F(path, sizes[-1])
    lines, truncated = wrap(d, text, font, max_w, max_lines)
    return font, sizes[-1], lines, truncated


def draw_wrapped(d, lines, x, y, font, fill, line_height):
    for i, line in enumerate(lines):
        d.text((x, y + i * line_height), line, font=font, fill=fill)


def star(d, cx, cy, r_out, r_in, fill, points=8):
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / points - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=fill)


def illu_box(d, bx, by, bw, bh):
    d.rectangle([bx, by, bx + bw - 1, by + bh - 1], fill=ILLU_BG,
                outline=CARD_EDGE)


# --- Illustrations: each draws inside (bx, by, bw, bh). ---
# BIG cards (1-3) use a 104x42 box; the bottom ~6px of the box is kept clear
# for the source line. SMALL cards (4-12) use a 58x54 box, fully usable.

def illu_jobs(d, bx, by, bw, bh):
    illu_box(d, bx, by, bw, bh)
    d.text((bx + 4, by + 1), "\u22126,000", font=F(SANS_B, 14), fill=RED)
    d.line([(bx + 4, by + 26), (bx + bw - 4, by + 26)], fill=MUTED, width=1)
    pts = [(bx + 6, by + 16), (bx + 30, by + 18), (bx + 52, by + 23),
           (bx + 74, by + 28), (bx + 96, by + 32)]
    d.line(pts, fill=RED, width=3, joint="curve")
    d.polygon([(bx + 96, by + 32), (bx + 88, by + 28), (bx + 88, by + 36)],
              fill=RED)


def illu_chip(d, bx, by, bw, bh):
    illu_box(d, bx, by, bw, bh)
    d.rectangle([bx + 6, by + 6, bx + 32, by + 32], fill=NAVY)
    for k in range(3):
        yy = by + 11 + k * 8
        d.line([(bx + 2, yy), (bx + 6, yy)], fill=NAVY, width=2)
        d.line([(bx + 32, yy), (bx + 36, yy)], fill=NAVY, width=2)
    d.rectangle([bx + 12, by + 12, bx + 26, by + 26], fill=WHITE)
    d.rectangle([bx + 17, by + 17, bx + 21, by + 21], fill=RED)
    d.line([(bx + 42, by + 8), (bx + 56, by + 28)], fill=RED, width=3)
    d.polygon([(bx + 56, by + 28), (bx + 50, by + 24), (bx + 60, by + 22)],
              fill=RED)
    d.text((bx + 60, by + 12), "\u22127.8%", font=F(SANS_B, 13), fill=RED)


def illu_kyiv(d, bx, by, bw, bh):
    illu_box(d, bx, by, bw, bh)
    tops = [(4, 24), (22, 20), (38, 26), (56, 22), (72, 27), (86, 23)]
    widths = [16, 14, 16, 14, 12, 14]
    for (ox, top), wd in zip(tops, widths):
        col = NAVY if (ox // 16) % 2 == 0 else MIDGREY
        d.rectangle([bx + ox, by + top, bx + ox + wd, by + 36], fill=col)
    d.line([(bx + 58, by + 3), (bx + 90, by + 16)], fill=RED, width=2)
    d.rectangle([bx + 54, by + 1, bx + 60, by + 5], fill=MIDGREY)
    star(d, bx + 90, by + 20, 7, 3, RED)
    d.rectangle([bx + 4, by + 24, bx + 56, by + 34], fill=RED)
    d.text((bx + 30, by + 29), "2 KILLED", font=F(SANS_B, 9),
           fill=WHITE, anchor="mm")


def illu_sarov(d, bx, by, bw, bh):
    illu_box(d, bx, by, bw, bh)
    # Trefoil (crossed out) top-left.
    cx, cy = bx + 14, by + 11
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], outline=MIDGREY, width=2)
    for ang in (90, 210, 330):
        a = math.radians(ang)
        d.ellipse([cx + 4 * math.cos(a) - 2, cy + 4 * math.sin(a) - 2,
                   cx + 4 * math.cos(a) + 2, cy + 4 * math.sin(a) + 2],
                  fill=MIDGREY)
    d.line([(cx - 8, cy - 8), (cx + 8, cy + 8)], fill=RED, width=2)
    d.line([(cx - 8, cy + 8), (cx + 8, cy - 8)], fill=RED, width=2)
    # Blast star top-right.
    star(d, bx + 44, by + 11, 7, 3, RED)
    # Fenced compound silhouette.
    d.polygon([(bx + 10, by + 24), (bx + 18, by + 18), (bx + 26, by + 18),
               (bx + 34, by + 24)], fill=MIDGREY)
    d.rectangle([bx + 10, by + 24, bx + 34, by + 38], fill=NAVY)
    for fx in range(bx + 2, bx + 57, 5):
        d.line([(fx, by + 30), (fx, by + 40)], fill=MIDGREY, width=1)
    d.line([(bx + 2, by + 30), (bx + 56, by + 30)], fill=MIDGREY, width=1)
    d.text((bx + 4, by + 42), "5 KILLED", font=F(SANS_B, 9), fill=RED)


def illu_hormuz(d, bx, by, bw, bh):
    illu_box(d, bx, by, bw, bh)
    tankers = [(4, 8), (30, 20), (8, 32)]
    for ox, oy in tankers:
        d.rectangle([bx + ox, by + oy, bx + ox + 20, by + oy + 6], fill=NAVY)
        d.rectangle([bx + ox + 14, by + oy - 5, bx + ox + 18, by + oy],
                    fill=NAVY)
        d.line([(bx + ox, by + oy + 9), (bx + ox + 20, by + oy + 9)],
               fill=GREYBLUE, width=1)
    for mx, my in [(48, 10), (50, 28), (46, 44)]:
        d.ellipse([bx + mx - 3, by + my - 3, bx + mx + 3, by + my + 3],
                  fill=INK)
        for ang in range(0, 360, 45):
            a = math.radians(ang)
            d.line([(bx + mx + 3 * math.cos(a), by + my + 3 * math.sin(a)),
                    (bx + mx + 6 * math.cos(a), by + my + 6 * math.sin(a))],
                   fill=INK, width=1)
    for fx, fy in [(10, 8), (36, 32)]:
        d.polygon([(bx + fx, by + fy), (bx + fx + 3, by + fy - 5),
                   (bx + fx + 6, by + fy)], fill=ORANGE)


def illu_eu(d, bx, by, bw, bh):
    illu_box(d, bx, by, bw, bh)
    d.rectangle([bx + 4, by + 4, bx + 30, by + 22], fill=(0, 51, 153))
    for k in range(5):
        a = math.radians(90 + k * 72)
        d.ellipse([bx + 17 + 6 * math.cos(a) - 1, by + 13 + 6 * math.sin(a) - 1,
                   bx + 17 + 6 * math.cos(a) + 1, by + 13 + 6 * math.sin(a) + 1],
                  fill=(255, 204, 0))
    # Drone silhouette.
    d.rectangle([bx + 38, by + 8, bx + 48, by + 12], fill=INK)
    d.line([(bx + 36, by + 6), (bx + 50, by + 6)], fill=INK, width=1)
    d.line([(bx + 36, by + 14), (bx + 50, by + 14)], fill=INK, width=1)
    d.line([(bx + 43, by + 12), (bx + 43, by + 18)], fill=INK, width=1)
    # Shield outline.
    d.polygon([(bx + 38, by + 26), (bx + 54, by + 26), (bx + 54, by + 38),
               (bx + 46, by + 46), (bx + 38, by + 38)], outline=GREYBLUE,
              width=2)
    d.text((bx + 4, by + 42), "\u20ac1.79BN", font=F(SANS_B, 9), fill=RED)


def illu_rbi(d, bx, by, bw, bh):
    illu_box(d, bx, by, bw, bh)
    cx, cy, r = bx + 29, by + 44, 20
    d.arc([cx - r, cy - r, cx + r, cy + r], start=180, end=360,
          fill=MIDGREY, width=2)
    for ang in (180, 225, 270, 315, 360):
        a = math.radians(ang)
        d.line([(cx + (r - 3) * math.cos(a), cy + (r - 3) * math.sin(a)),
                (cx + r * math.cos(a), cy + r * math.sin(a))],
               fill=MIDGREY, width=1)
    a = math.radians(315)
    d.line([(cx, cy), (cx + (r - 2) * math.cos(a), cy + (r - 2) * math.sin(a))],
           fill=RED, width=3)
    d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=RED)
    d.text((bx + 4, by + 2), "+50bp", font=F(SANS_B, 10), fill=RED)
    d.text((bx + 2, by + 34), "5.50", font=F(SANS, 7), fill=MUTED)
    d.text((bx + 42, by + 34), "6.00", font=F(SANS_B, 7), fill=RED)


def illu_yoon(d, bx, by, bw, bh):
    illu_box(d, bx, by, bw, bh)
    d.rectangle([bx + 6, by + 6, bx + 28, by + 14], fill=(122, 84, 52))
    d.line([(bx + 17, by + 14), (bx + 26, by + 30)], fill=(122, 84, 52),
           width=3)
    d.rectangle([bx + 10, by + 32, bx + 28, by + 36], fill=MIDGREY)
    # Drone silhouette top-right.
    d.rectangle([bx + 40, by + 8, bx + 48, by + 11], fill=INK)
    d.line([(bx + 38, by + 6), (bx + 50, by + 6)], fill=INK, width=1)
    d.line([(bx + 38, by + 13), (bx + 50, by + 13)], fill=INK, width=1)
    d.text((bx + 4, by + 40), "30 \u2192 23", font=F(SANS_B, 11), fill=RED)


def illu_shiveluch(d, bx, by, bw, bh):
    illu_box(d, bx, by, bw, bh)
    d.polygon([(bx + 4, by + 50), (bx + 29, by + 20), (bx + 54, by + 50)],
              fill=MIDGREY)
    d.rectangle([bx + 36, by + 8, bx + 44, by + 30], fill=LIGHTGREY)
    d.ellipse([bx + 32, by + 0, bx + 40, by + 8], fill=LIGHTGREY)
    d.ellipse([bx + 40, by + 2, bx + 48, by + 10], fill=LIGHTGREY)
    d.text((bx + 2, by + 1), "10 KM", font=F(SANS_B, 9), fill=RED)
    d.polygon([(bx + 42, by + 40), (bx + 54, by + 40), (bx + 48, by + 51)],
              outline=RED, width=2)
    d.text((bx + 48, by + 45), "!", font=F(SANS_B, 9), fill=RED,
           anchor="mm")


def illu_reko(d, bx, by, bw, bh):
    illu_box(d, bx, by, bw, bh)
    # Camp tents top-left.
    d.polygon([(bx + 6, by + 18), (bx + 12, by + 10), (bx + 18, by + 18)],
              fill=NAVY)
    d.polygon([(bx + 20, by + 18), (bx + 25, by + 12), (bx + 30, by + 18)],
              fill=MIDGREY)
    # Mine pit terraces.
    for ox, oy in [(4, 26), (20, 32), (36, 38)]:
        d.rectangle([bx + ox, by + oy, bx + ox + 14, by + oy + 5],
                    fill=LIGHTGREY, outline=MIDGREY)
    d.text((bx + 40, by + 2), "?", font=F(SANS_B, 20), fill=RED)
    d.text((bx + 2, by + 46), "20+ CLAIMED", font=F(SANS_B, 8), fill=RED)


def illu_mercosur(d, bx, by, bw, bh):
    illu_box(d, bx, by, bw, bh)
    d.rectangle([bx + 4, by + 4, bx + 18, by + 14], fill=(47, 93, 138))
    d.rectangle([bx + 38, by + 4, bx + 52, by + 14], fill=GREEN)
    d.rectangle([bx + 4, by + 20, bx + 18, by + 30], fill=(255, 204, 0))
    d.rectangle([bx + 38, by + 20, bx + 52, by + 30], fill=RED)
    d.line([(bx + 28, by + 2), (bx + 26, by + 14), (bx + 30, by + 26),
            (bx + 26, by + 38)], fill=RED, width=2)
    d.text((bx + 4, by + 42), "RED LINE", font=F(SANS_B, 9), fill=RED)


def illu_tunisia(d, bx, by, bw, bh):
    illu_box(d, bx, by, bw, bh)
    # Capsizing boat: tilted hull + mast.
    d.polygon([(bx + 12, by + 8), (bx + 44, by + 14), (bx + 40, by + 20),
               (bx + 16, by + 16)], fill=(122, 84, 52))
    d.line([(bx + 30, by + 10), (bx + 36, by + 2)], fill=INK, width=2)
    d.polygon([(bx + 36, by + 2), (bx + 44, by + 10), (bx + 37, by + 10)],
              fill=WHITE, outline=INK)
    d.text((bx + 4, by + 26), "23 DEAD", font=F(SANS_B, 10), fill=RED)
    for wy in (38, 44, 49):
        d.arc([bx + 2, by + wy - 4, bx + 28, by + wy + 4], start=0, end=180,
              fill=GREYBLUE, width=2)
        d.arc([bx + 30, by + wy - 4, bx + 56, by + wy + 4], start=0, end=180,
              fill=GREYBLUE, width=2)


ILLUSTRATIONS = {
    1: illu_jobs, 2: illu_chip, 3: illu_kyiv, 4: illu_sarov,
    5: illu_hormuz, 6: illu_eu, 7: illu_rbi, 8: illu_yoon,
    9: illu_shiveluch, 10: illu_reko, 11: illu_mercosur, 12: illu_tunisia,
}


def draw_card(d, card, idx, x, y):
    big = card["big"]
    w = 328
    h = 168 if big else 128
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=CARD_BG, outline=CARD_EDGE)
    # Red number circle.
    cx, cy = x + 14, y + 13
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED)
    d.text((cx, cy), str(idx + 1), font=F(SANS_B, 11), fill=WHITE,
           anchor="mm")
    # Verification badge, top-right (computed first: the place line must
    # stop short of it).
    badge = card["badge"]
    bf = F(SANS_B, 10)
    bw = d.textlength(badge, font=bf) + 10
    bx0 = x + w - 6 - bw
    d.rounded_rectangle([bx0, y + 6, bx0 + bw, y + 20], radius=7,
                        fill=BADGE_COLORS[badge])
    d.text((bx0 + bw / 2, y + 13), badge, font=bf, fill=WHITE, anchor="mm")
    # Place line, shrunk if it would run into the badge. bx0 is absolute,
    # so the available width is measured from this card's left edge.
    font, _, lines, trunc = fit(d, card["place"], SANS_B, [10, 9, 8],
                                (bx0 - x) - 4 - 26, 1)
    if trunc:
        TRUNCATIONS.append("card %d place" % (idx + 1))
    d.text((x + 26, y + 7), lines[0], font=font, fill=NAVY)

    if big:
        # Title 28px, max 2 lines.
        font, _, lines, trunc = fit(d, card["title"], SANS_B, [28, 26, 24],
                                    314, 2)
        if trunc:
            TRUNCATIONS.append("card %d title" % (idx + 1))
        draw_wrapped(d, lines, x + 7, y + 26, font, INK, 29)
        # Body 15px, max 2 lines.
        font, _, lines, trunc = fit(d, card["body"], SANS, [15, 14, 13],
                                    314, 2)
        if trunc:
            TRUNCATIONS.append("card %d body" % (idx + 1))
        draw_wrapped(d, lines, x + 7, y + 86, font, INK, 15)
        # Illustration 104x42; bottom ~6px kept clear for the source line.
        ILLUSTRATIONS[idx + 1](d, x + 7, y + 120, 104, 42)
        # WHY IT MATTERS + WHY text.
        d.text((x + 120, y + 120), "WHY IT MATTERS", font=F(SANS_B, 11),
               fill=RED)
        font, _, lines, trunc = fit(d, card["why"], SANS, [12, 11], 200, 2)
        if trunc:
            TRUNCATIONS.append("card %d why" % (idx + 1))
        draw_wrapped(d, lines, x + 120, y + 133, font, INK, 13)
        # Source.
        d.text((x + 7, y + 157), "Source: " + card["source"],
               font=F(SANS, 10), fill=MUTED)
    else:
        # Illustration 58x54 on the left.
        ILLUSTRATIONS[idx + 1](d, x + 6, y + 22, 58, 54)
        # Title 26px, max 2 lines, right of the illustration.
        font, _, lines, trunc = fit(d, card["title"], SANS_B, [26, 24, 22, 20],
                                    248, 2)
        if trunc:
            TRUNCATIONS.append("card %d title" % (idx + 1))
        draw_wrapped(d, lines, x + 72, y + 21, font, INK, 25)
        # Body 15px, max 2 lines.
        font, _, lines, trunc = fit(d, card["body"], SANS, [15, 14, 13, 12],
                                    248, 2)
        if trunc:
            TRUNCATIONS.append("card %d body" % (idx + 1))
        draw_wrapped(d, lines, x + 72, y + 73, font, MUTED, 15)
        # WHY line, single line, shrink if needed.
        why_text = "WHY: " + card["why"]
        font, size, lines, trunc = fit(d, why_text, SANS_B, [10, 9, 8],
                                        252, 1)
        if trunc:
            TRUNCATIONS.append("card %d why" % (idx + 1))
        d.text((x + 72, y + 105), lines[0], font=font, fill=RED)
        # Source.
        d.text((x + 72, y + 117), "Source: " + card["source"],
               font=F(SANS, 10), fill=MUTED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- Top bar ---
    d.rectangle([0, 0, W - 1, 13], fill=NAVY)
    d.text((8, 2), "THE WORLD ON ONE PAGE", font=F(SANS_B, 10), fill=WHITE)
    d.text((1016, 2), "FRIDAY 4 DECEMBER 2026 \u00b7 ONE PAGE",
           font=F(SANS_B, 10), fill=WHITE, anchor="ra")

    # --- Headline ---
    hf = F(SERIF_B, 56)
    hw = d.textlength("Friday 4 December 2026", font=hf)
    print("headline width at 56px: %.0f" % hw)
    d.text((512, 14), "Friday 4 December 2026", font=hf, fill=NAVY,
           anchor="ma")

    # --- Subtitle ---
    d.text((512, 80), SUBTITLE, font=F(SANS, 13), fill=RED, anchor="ma")

    # --- Count strip ---
    d.line([(8, 96), (1016, 96)], fill=RED, width=2)
    d.line([(8, 116), (1016, 116)], fill=RED, width=2)
    d.text((512, 99), COUNT_STRIP, font=F(SANS_B, 15), fill=NAVY,
           anchor="ma")

    # --- Big numbers strip: boxes and numbers first, then the region bar,
    # then the labels on top, so a two-line label's descenders are never
    # painted over by the bar. ---
    for i, (value, label) in enumerate(BIG_NUMBERS):
        bx = 8 + i * 168
        d.rectangle([bx, 120, bx + 161, 159], fill=CARD_BG,
                    outline=CARD_EDGE)
        d.text((bx + 8, 122), value, font=F(SANS_B, 20), fill=RED)

    # --- Region distribution bar ---
    total = sum(n for _, n in REGIONS)
    bounds = [8 + round(1008 * sum(n for _, n in REGIONS[:k]) / total)
              for k in range(len(REGIONS) + 1)]
    for k, (name, _) in enumerate(REGIONS):
        d.rectangle([bounds[k], 164, bounds[k + 1] - 1, 173],
                    fill=REGION_COLORS[name])
    lx = 8
    for name, n in REGIONS:
        label = "%s %d" % (name, n)
        fnt = F(SANS_B, 10)
        d.text((lx, 177), label, font=fnt, fill=REGION_COLORS[name])
        lx += d.textlength(label, font=fnt) + 12
    print("region labels end at x=%.0f (limit 1016)" % lx)

    # Big-number labels, drawn after the bar so they stay fully visible.
    for i, (value, label) in enumerate(BIG_NUMBERS):
        bx = 8 + i * 168
        font, _, lines, trunc = fit(d, label, SANS, [10, 9, 8], 142, 2)
        if trunc:
            TRUNCATIONS.append("big number %d label" % (i + 1))
        draw_wrapped(d, lines, bx + 8, 144, font, MUTED, 11)

    # --- UTC timeline ---
    d.text((8, 191), "THE DAY IN UTC", font=F(SANS_B, 12), fill=NAVY)
    d.line([(8, 205), (1016, 205)], fill=NAVY, width=2)
    for i, (hhmm, label) in enumerate(TIMELINE):
        cx = 8 + (i + 0.5) * 1008 / 7
        d.ellipse([cx - 4, 201, cx + 4, 209], fill=RED)
        d.text((cx, 211), "%s \u00b7 %s" % (hhmm, label), font=F(SANS, 10),
               fill=MUTED, anchor="ma")

    # --- Cards ---
    cols = [6, 342, 678]
    for idx, card in enumerate(CARDS):
        if idx < 3:
            x, y = cols[idx], 225
        else:
            r = (idx - 3) // 3
            x, y = cols[(idx - 3) % 3], 397 + r * 132
        draw_card(d, card, idx, x, y)

    # --- Map + ALSO list ---
    d.text((8, 795), "WHERE THE 12 BIG STORIES HAPPENED",
           font=F(SANS_B, 13), fill=NAVY)
    d.text((352, 795), "ALSO ON FRIDAY 4 DECEMBER \u2014 26 MORE STORIES",
           font=F(SANS_B, 13), fill=NAVY)
    mx, my, mw, mh = 8, 811, 330, 150
    cw, ch = mw / 48, mh / 19
    for row, line in enumerate(MAP_ROWS):
        line = (line + " " * 48)[:48]
        for col, ch_ in enumerate(line):
            if ch_ == "#":
                cx = mx + col * cw + cw / 2
                cy = my + row * ch + ch / 2
                d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=NAVY)
    for num, col, row in MAP_MARKS:
        cx = mx + col * cw + cw / 2
        cy = my + row * ch + ch / 2
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED,
                  outline=WHITE, width=1)
        d.text((cx, cy), str(num), font=F(SANS_B, 10), fill=WHITE,
               anchor="mm")
    for i, item in enumerate(ALSO):
        col = 0 if i < 13 else 1
        row = i % 13
        x0 = 352 if col == 0 else 690
        y0 = 813 + row * 12
        d.text((x0, y0), "%d." % (i + 13), font=F(SANS_B, 13), fill=RED)
        font, _, lines, trunc = fit(d, item, SANS, [13, 12, 11], 304, 1)
        if trunc:
            TRUNCATIONS.append("also item %d" % (i + 13))
        d.text((x0 + 24, y0), lines[0], font=font, fill=INK)

    # --- DATE CHECK box ---
    d.rectangle([6, 971, 1018, 1007], outline=RED, width=2)
    d.text((12, 974),
           "DATE CHECK \u2014 every story above was first reported on "
           "Friday 4 December 2026.",
           font=F(SANS_B, 12), fill=RED)
    font, size, lines, trunc = fit(d, DATE_CHECK_ITEMS, SANS, [9, 8],
                                    996, 2)
    if trunc:
        TRUNCATIONS.append("date check items")
    draw_wrapped(d, lines, 12, 988, font, INK, 10)

    # --- Footer legend ---
    d.text((8, 1011), FOOTER, font=F(SANS, 9), fill=MUTED)

    img.save(OUT, optimize=True)
    data = open(OUT, "rb").read()
    print("entry.png: %d bytes, sha256 %s" % (len(data),
          hashlib.sha256(data).hexdigest()))
    print("truncations: %s" % (TRUNCATIONS if TRUNCATIONS else "NONE"))
    for note in ADAPTATIONS:
        print("adaptation: " + note)


if __name__ == "__main__":
    main()
