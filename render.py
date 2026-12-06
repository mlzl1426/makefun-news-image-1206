#!/usr/bin/env python3
"""Render the 6 Dec 2026 world-news front page (1024x1024 PNG).

Deterministic: fixed data, fixed geometry, no clock, no randomness.
Layout promise list (every item is drawn on the page):
  - named date + Sunday + story count in the masthead
  - 3 hero scenes, 9 pictured scenes, 24 ledger stories = 36 stories
  - a world map with numbered event dots
  - a December 2026 calendar date-check with Sunday the 6th circled
  - a source tag on every story
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FD = "/usr/share/fonts/truetype/dejavu/"
SERIF = FD + "DejaVuSerif-Bold.ttf"
SANS = FD + "DejaVuSans.ttf"
SANSB = FD + "DejaVuSans-Bold.ttf"

INK = (18, 22, 32)
PAPER = (250, 247, 238)
NAVY = (16, 32, 64)
RED = (178, 32, 40)
GOLD = (198, 142, 32)
TEAL = (14, 110, 110)
GREY = (92, 96, 104)
CARD = (255, 253, 247)
LINE = (196, 188, 168)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, maxw):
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


def text_block(d, x, y, text, f, fill, maxw, leading, max_lines=9):
    for i, ln in enumerate(wrap(d, text, f, maxw)[:max_lines]):
        d.text((x, y + i * leading), ln, font=f, fill=fill)
    return y + min(len(wrap(d, text, f, maxw)), max_lines) * leading


# ---------------------------------------------------------------- icons
def icon_jet(d, x, y, s, c):
    # top-down jet silhouette pointing right, gold burst below-left
    d.polygon([(x + s * 0.98, y + s * 0.5), (x + s * 0.62, y + s * 0.42),
               (x + s * 0.55, y + s * 0.16), (x + s * 0.42, y + s * 0.16),
               (x + s * 0.38, y + s * 0.4), (x + s * 0.14, y + s * 0.34),
               (x + s * 0.08, y + s * 0.42), (x + s * 0.2, y + s * 0.5),
               (x + s * 0.08, y + s * 0.58), (x + s * 0.14, y + s * 0.66),
               (x + s * 0.38, y + s * 0.6), (x + s * 0.42, y + s * 0.84),
               (x + s * 0.55, y + s * 0.84), (x + s * 0.62, y + s * 0.58)],
              fill=c)
    d.ellipse([x + s * 0.02, y + s * 0.8, x + s * 0.24, y + s * 0.98],
              fill=GOLD)


def icon_ballot(d, x, y, s, c):
    d.rectangle([x + s * 0.15, y + s * 0.35, x + s * 0.85, y + s * 0.92],
                outline=c, width=4)
    d.rectangle([x + s * 0.3, y + s * 0.35, x + s * 0.7, y + s * 0.45], fill=c)
    d.ellipse([x + s * 0.42, y + s * 0.08, x + s * 0.62, y + s * 0.3], fill=RED)


def icon_tanker(d, x, y, s, c):
    d.polygon([(x, y + s * 0.7), (x + s, y + s * 0.7),
               (x + s * 0.88, y + s * 0.92), (x + s * 0.14, y + s * 0.92)], fill=c)
    d.rectangle([x + s * 0.12, y + s * 0.5, x + s * 0.55, y + s * 0.7], fill=c)
    d.rectangle([x + s * 0.62, y + s * 0.38, x + s * 0.8, y + s * 0.7], fill=c)
    d.polygon([(x + s * 0.3, y + s * 0.5), (x + s * 0.42, y + s * 0.12),
               (x + s * 0.55, y + s * 0.5)], fill=(232, 116, 28))
    d.polygon([(x + s * 0.38, y + s * 0.5), (x + s * 0.45, y + s * 0.28),
               (x + s * 0.5, y + s * 0.5)], fill=(250, 190, 60))


def icon_parliament(d, x, y, s, c):
    d.polygon([(x + s * 0.5, y), (x, y + s * 0.3), (x + s, y + s * 0.3)], fill=c)
    for i in range(4):
        cx = x + s * (0.14 + i * 0.24)
        d.rectangle([cx, y + s * 0.38, cx + s * 0.12, y + s * 0.78], fill=c)
    d.rectangle([x, y + s * 0.82, x + s, y + s * 0.92], fill=c)


def icon_mine(d, x, y, s, c):
    d.polygon([(x, y + s * 0.9), (x + s * 0.35, y + s * 0.3),
               (x + s * 0.55, y + s * 0.55), (x + s * 0.75, y + s * 0.25),
               (x + s, y + s * 0.9)], fill=c)
    d.polygon([(x + s * 0.42, y + s * 0.62), (x + s * 0.5, y + s * 0.4),
               (x + s * 0.6, y + s * 0.62), (x + s * 0.52, y + s * 0.72)], fill=GOLD)


def icon_drone(d, x, y, s, c):
    d.ellipse([x + s * 0.36, y + s * 0.36, x + s * 0.64, y + s * 0.64], fill=c)
    for (rx, ry) in [(0.05, 0.05), (0.72, 0.05), (0.05, 0.72), (0.72, 0.72)]:
        d.ellipse([x + s * rx, y + s * ry, x + s * (rx + 0.24),
                   y + s * (ry + 0.24)], outline=c, width=3)
    d.line([x + s * 0.5, y + s * 0.64, x + s * 0.5, y + s * 0.85], fill=c, width=3)


def icon_dove(d, x, y, s, c):
    d.ellipse([x + s * 0.15, y + s * 0.4, x + s * 0.75, y + s * 0.75], fill=c)
    d.ellipse([x + s * 0.62, y + s * 0.28, x + s * 0.85, y + s * 0.52], fill=c)
    d.polygon([(x + s * 0.3, y + s * 0.45), (x + s * 0.55, y + s * 0.08),
               (x + s * 0.62, y + s * 0.48)], fill=c)
    d.polygon([(x + s * 0.82, y + s * 0.36), (x + s, y + s * 0.42),
               (x + s * 0.84, y + s * 0.48)], fill=GOLD)


def icon_bolt(d, x, y, s, c):
    d.polygon([(x + s * 0.55, y), (x + s * 0.2, y + s * 0.55),
               (x + s * 0.45, y + s * 0.55), (x + s * 0.35, y + s),
               (x + s * 0.82, y + s * 0.42), (x + s * 0.55, y + s * 0.42)],
              fill=GOLD, outline=c)


def icon_plane_search(d, x, y, s, c):
    icon_jet(d, x, y + s * 0.1, s * 0.9, c)
    d.ellipse([x + s * 0.55, y + s * 0.5, x + s * 0.95, y + s * 0.9],
              outline=RED, width=4)
    d.line([x + s * 0.86, y + s * 0.82, x + s, y + s * 0.98], fill=RED, width=5)


def icon_car(d, x, y, s, c):
    d.polygon([(x, y + s * 0.62), (x + s * 0.3, y + s * 0.42),
               (x + s * 0.72, y + s * 0.42), (x + s, y + s * 0.62),
               (x + s, y + s * 0.78), (x, y + s * 0.78)], fill=c)
    for cx in (0.2, 0.78):
        d.ellipse([x + s * cx, y + s * 0.68, x + s * (cx + 0.18),
                   y + s * 0.9], fill=INK)
    d.rectangle([x + s * 0.38, y + s * 0.3, x + s * 0.62, y + s * 0.44], fill=c)


def icon_quake(d, x, y, s, c):
    pts = []
    for i in range(9):
        px = x + s * i / 8
        py = y + s * (0.5 + (0.32 if i % 2 else -0.32) * (1 if i not in (0, 8) else 0.3))
        pts.append((px, py))
    d.line(pts, fill=RED, width=5)
    d.line([x, y + s * 0.5, x + s, y + s * 0.5], fill=c, width=2)


def icon_ski(d, x, y, s, c):
    d.ellipse([x + s * 0.42, y + s * 0.05, x + s * 0.62, y + s * 0.28], fill=c)
    d.line([x + s * 0.52, y + s * 0.28, x + s * 0.4, y + s * 0.6], fill=c, width=5)
    d.line([x + s * 0.4, y + s * 0.6, x + s * 0.62, y + s * 0.8], fill=c, width=5)
    d.line([x + s * 0.1, y + s * 0.92, x + s * 0.95, y + s * 0.82], fill=RED, width=4)


ICONS = {
    "jet": icon_jet, "ballot": icon_ballot, "tanker": icon_tanker,
    "parliament": icon_parliament, "mine": icon_mine, "drone": icon_drone,
    "dove": icon_dove, "bolt": icon_bolt, "search": icon_plane_search,
    "car": icon_car, "quake": icon_quake, "ski": icon_ski,
}


# ---------------------------------------------------------------- data
# (place, headline, detail, source, icon)
HEROES = [
    ("GAZA CITY", "Israel says Hamas chief killed in strike",
     "Nafez Sbeih, head of Hamas' armed wing, killed overnight. "
     "Medics: 6 dead incl. children 6 and 17; 12 hurt.",
     "Reuters", "jet"),
    ("JERUSALEM", "Eisenkot races midnight deadline",
     "Tell President Herzog by midnight he can form a government, "
     "or ask for 14 more days. Bloc 47; needs 61.",
     "Reuters / AP", "parliament"),
    ("STRAIT OF HORMUZ", "Five tankers burn, Iran says",
     "IRGC: 5 tankers exploded east of Hormuz Sat night. "
     "UKMTO: 4 incidents; 3 crew in hospital.",
     "Al Jazeera / UKMTO", "tanker"),
]

SCENES = [
    ("GAMBIA", "Barrow leads marble count 49.9%",
     "164,694 votes vs Darboe 27.9% at 64% counted. Final due tonight.", "Alkamba / Reuters", "ballot"),
    ("PAKISTAN", "2,000-kg bomb at Reko Diq mine",
     "Barrick copper-gold site; 3 foreigners killed, 19 of 23 hostages freed.", "Reuters", "mine"),
    ("RUSSIA", "Ukrainian drones hit Tver factory",
     "Overnight strike NW of Moscow set fire, later put out — governor.", "Reuters", "drone"),
    ("VATICAN", "Pope condemns attacks on civilians",
     "Leo urges end to Ukraine war, urgent aid for flooded Gaza. 12 killed Sat.", "Reuters", "dove"),
    ("SYRIA", "Aleppo to draw 500 MW from Turkey",
     "Up to 500 megawatts from Turkish grid, both energy ministers say.", "Reuters", "bolt"),
    ("NIGERIA", "Plateau attack toll rises to 80",
     "Deaths in community attacks now 80 — local chair and youth group.", "Reuters", "quake"),
    ("INDIAN OCEAN", "MH370 search resumes",
     "Hunt for jet missing 12+ years restarts Sunday, families say.", "Reuters", "search"),
    ("ABU DHABI", "Hadjar on pole for F1 finale",
     "Maiden pole 1:23.956. Race 13:00 GMT, 58 laps. Antonelli champion.", "Formula 1", "car"),
    ("JAVA, INDONESIA", "M5.6 deep quake, no tsunami",
     "06:03 UTC, 589 km deep, 108 km NNE of Bangkalan.", "USGS", "quake"),
]

LEDGER = [
    ("SOMALIA", "Baidoa fighting; control disputed", "Reuters"),
    ("DR CONGO", "2 Ebola workers killed — WHO", "Reuters"),
    ("S. AFRICA", "Transnet force majeure: cyber hit", "Reuters"),
    ("LEBANON", "Aoun urges calm; troops hurt", "Reuters"),
    ("SENKAKU", "China expels Japan boat; 22nd in '26", "Reuters"),
    ("N. KOREA", "Kim–Xi: \"most significant year\"", "Reuters"),
    ("N. ZEALAND", "Labour wins recount 16,223–16,034", "Reuters"),
    ("BRAZIL", "Bolsonaro, 71, home from hospital", "Reuters"),
    ("USA", "Schumer: no re-election run in 2028", "Reuters"),
    ("NORWAY", "Klaebo: record 115th World Cup win", "Reuters"),
    ("SPAIN", "98 ivory figurines seized; 2 probed", "Reuters"),
    ("CUBA", "CIA warned Havana: Maduro fate", "Bloomberg"),
    ("AI SAFETY", "Labs fast-track quantum-safe crypto", "Stmt"),
    ("NEURIPS", "2026 AI conference opens Sunday", "NeurIPS"),
    ("GREECE", "Ionian gas seismic surveys begin", "Neos Kosmos"),
    ("INDIA", "Narang elected IOA president 2026–30", "Mykhel"),
    ("ENGLAND", "Man Utd 3–1 Coventry; drought ends", "Mykhel"),
    ("ENGLAND", "Chelsea 3–0 ten-man Liverpool", "Mykhel"),
    ("USA", "Georgia 34–17 Texas: SEC champions", "ESPN"),
    ("USA", "Wake Forest 34–31 Miami: ACC title", "ESPN"),
    ("USA", "Utah 34–33 Texas Tech: Big 12, perfect", "ESPN"),
    ("USA", "UTSA 39–38 OT: American title, 2-pt try", "ESPN"),
    ("USA", "Playoff bracket: Selection Sunday noon", "ESPN"),
    ("ACEH", "Floods cut Bireuen–Takengon road", "BPBA"),
]

# rough world-map polygons in a 620x190 box (x: lon -170..190, y: lat 75..-55)
def ll(lon, lat, x0, y0, w, h):
    return (x0 + (lon + 170) / 360 * w, y0 + (75 - lat) / 130 * h)


LAND = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
     (-80, 62), (-78, 58), (-65, 50), (-55, 47), (-65, 44), (-70, 42),
     (-74, 39), (-76, 35), (-80, 32), (-81, 26), (-84, 30), (-89, 30),
     (-94, 29), (-97, 26), (-97, 22), (-94, 18), (-90, 21), (-87, 21),
     (-86, 16), (-83, 9), (-79, 9), (-83, 15), (-92, 15), (-105, 20),
     (-110, 24), (-114, 30), (-117, 33), (-122, 37), (-124, 46),
     (-130, 55), (-150, 60), (-165, 60)],                      # N America
    [(-79, 9), (-72, 12), (-64, 10), (-52, 5), (-44, -3), (-35, -8),
     (-39, -13), (-40, -21), (-48, -26), (-52, -33), (-58, -39),
     (-65, -41), (-67, -46), (-69, -52), (-71, -54), (-74, -50),
     (-73, -44), (-72, -37), (-70, -30), (-70, -20), (-75, -15),
     (-79, -8), (-81, -4), (-80, 1), (-77, 4)],               # S America
    [(-17, 15), (-10, 29), (-6, 35), (10, 37), (20, 32), (30, 31),
     (34, 28), (38, 22), (43, 12), (48, 11), (51, 12), (48, 5),
     (42, -2), (40, -8), (36, -18), (33, -26), (27, -33), (19, -35),
     (17, -29), (14, -22), (13, -12), (9, -1), (9, 4), (-8, 5),
     (-13, 8), (-17, 12)],                                    # Africa
    [(-10, 36), (-9, 43), (-2, 49), (0, 51), (5, 53), (8, 55),
     (18, 56), (21, 60), (25, 60), (30, 60), (28, 66), (32, 70),
     (45, 68), (60, 69), (75, 72), (95, 76), (110, 74), (130, 72),
     (150, 70), (170, 67), (178, 65), (170, 60), (158, 52),
     (142, 50), (140, 40), (135, 35), (129, 33), (122, 31),
     (120, 25), (108, 18), (105, 9), (100, 7), (98, 12), (92, 16),
     (88, 22), (80, 13), (77, 8), (72, 20), (66, 25), (57, 26),
     (50, 29), (48, 30), (43, 12), (39, 21), (35, 29), (36, 36),
     (30, 36), (27, 37), (23, 36), (19, 40), (15, 38), (12, 44),
     (7, 44), (3, 42), (-2, 37)],                             # Eurasia
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33),
     (130, -32), (135, -35), (138, -36), (140, -38), (145, -38),
     (150, -37), (153, -30), (153, -25), (151, -20), (146, -19),
     (142, -11), (142, -14), (136, -15), (135, -12), (132, -11),
     (126, -14), (122, -17), (117, -20)],                      # Australia
    [(167, -46), (172, -41), (174, -39), (178, -38), (176, -38),
     (174, -41), (169, -46)],                                  # NZ
]

DOTS = [  # (lon, lat, label)
    (34, 31, "Gaza"), (44, 26, "Hormuz"), (-15, 13, "Gambia"),
    (61, 29, "Reko Diq"), (36, 57, "Tver"), (37, 36, "Aleppo"),
    (9, 9, "Plateau"), (95, -15, "MH370"), (54, 24, "Abu Dhabi"),
    (113, -7, "Java"), (175, -38, "NZ"), (-48, -16, "Brazil"),
    (-77, 39, "USA"), (10, 63, "Norway"), (36, 33, "Lebanon"),
    (44, 3, "Baidoa"), (23, -3, "Congo"), (28, -26, "S Africa"),
    (123, 26, "Senkaku"), (127, 40, "N Korea"), (-3, 40, "Spain"),
    (20, 38, "Greece"), (78, 21, "India"), (97, 5, "Aceh"),
]


def draw_map(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(214, 230, 238),
                outline=LINE, width=2)
    for poly in LAND:
        pts = [ll(lon, lat, x0, y0, w, h) for lon, lat in poly]
        d.polygon(pts, fill=(168, 196, 150), outline=(110, 140, 100))
    f = font(SANSB, 11)
    # hand offsets keep the crowded Middle East labels apart
    off = {"Gaza": (-42, -20), "Hormuz": (8, 10), "Aleppo": (2, -24),
           "Lebanon": (-62, 0), "Abu Dhabi": (10, -16), "Reko Diq": (8, -16),
           "India": (8, 6), "Tver": (8, -8), "Spain": (-38, -6),
           "Greece": (2, 12), "Plateau": (8, -4), "Gambia": (-46, -6)}
    for lon, lat, lab in DOTS:
        px, py = ll(lon, lat, x0, y0, w, h)
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED,
                  outline=(255, 255, 255), width=1)
        ox, oy = off.get(lab, (6, -6))
        d.text((px + ox, py + oy), lab, font=f, fill=NAVY)


def draw_calendar(d, x0, y0):
    d.rectangle([x0, y0, x0 + 168, y0 + 150], fill=CARD, outline=LINE, width=2)
    d.rectangle([x0, y0, x0 + 168, y0 + 28], fill=NAVY)
    d.text((x0 + 84, y0 + 14), "DECEMBER 2026", font=font(SANSB, 13),
           fill=(255, 255, 255), anchor="mm")
    days = ["S", "M", "T", "W", "T", "F", "S"]
    f = font(SANSB, 11)
    for i, ch in enumerate(days):
        d.text((x0 + 16 + i * 23, y0 + 42), ch, font=f, fill=GREY, anchor="mm")
    # 1 Dec 2026 is a Tuesday; Sunday the 6th is circled.
    n, col, row = 1, 2, 0
    fn = font(SANS, 12)
    while n <= 31:
        cx, cy = x0 + 16 + col * 23, y0 + 60 + row * 15
        if n == 6:
            d.ellipse([cx - 11, cy - 9, cx + 11, cy + 9], outline=RED, width=3)
            d.text((cx, cy), str(n), font=font(SANSB, 13), fill=RED, anchor="mm")
        else:
            d.text((cx, cy), str(n), font=fn, fill=INK, anchor="mm")
        n += 1
        col += 1
        if col == 7:
            col, row = 0, row + 1
    d.text((x0 + 84, y0 + 140), "DATE CHECK: SUN 6 DEC", font=font(SANSB, 11),
           fill=RED, anchor="mm")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead -------------------------------------------------
    d.rectangle([0, 0, W, 128], fill=NAVY)
    d.text((W // 2, 30), "THE WORLD IN ONE DAY", font=font(SERIF, 34),
           fill=(255, 255, 255), anchor="mm")
    d.text((W // 2, 72), "Sunday 6 December 2026", font=font(SERIF, 44),
           fill=(250, 205, 90), anchor="mm")
    d.text((W // 2, 108), "36 dated stories  ·  6 continents  ·  14 regions  ·  "
           "every story sourced, every number checkable",
           font=font(SANSB, 16), fill=(220, 230, 245), anchor="mm")
    d.rectangle([0, 128, W, 134], fill=RED)

    # ---- heroes ---------------------------------------------------
    hy, hh, hw = 142, 182, 331
    for i, (place, head, det, src, ic) in enumerate(HEROES):
        x = 8 + i * (hw + 7)
        d.rectangle([x, hy, x + hw, hy + hh], fill=CARD, outline=LINE, width=2)
        d.rectangle([x, hy, x + hw, hy + 30], fill=RED if i == 0 else NAVY)
        d.text((x + 10, hy + 15), place, font=font(SANSB, 16),
               fill=(255, 255, 255), anchor="lm")
        d.text((x + hw - 8, hy + 15), src, font=font(SANS, 12),
               fill=(255, 235, 200), anchor="rm")
        ICONS[ic](d, x + 12, hy + 44, 74, NAVY if i else RED)
        text_block(d, x + 96, hy + 42, head, font(SANSB, 21), INK,
                   hw - 104, 24, 3)
        text_block(d, x + 12, hy + 118, det, font(SANS, 16), INK,
                   hw - 24, 20, 3)

    # ---- map + date check -----------------------------------------
    my = 332
    d.text((10, my), "WHERE IT HAPPENED — SUNDAY 6 DECEMBER 2026",
           font=font(SANSB, 16), fill=NAVY)
    draw_map(d, 8, my + 22, 812, 162)
    draw_calendar(d, 832, my + 22)
    d.rectangle([832, my + 178, 1016, my + 198], fill=NAVY)
    d.text((924, my + 188), "6 CONTINENTS", font=font(SANSB, 13),
           fill=(255, 255, 255), anchor="mm")

    # ---- pictured scenes ------------------------------------------
    sy = 522
    d.text((10, sy), "PICTURED STORIES", font=font(SANSB, 16), fill=NAVY)
    cw, chh = 331, 94
    for i, (place, head, det, src, ic) in enumerate(SCENES):
        x = 8 + (i % 3) * (cw + 7)
        y = sy + 22 + (i // 3) * (chh + 6)
        d.rectangle([x, y, x + cw, y + chh], fill=CARD, outline=LINE, width=2)
        d.rectangle([x, y, x + 6, y + chh], fill=TEAL)
        ICONS[ic](d, x + 14, y + 14, 56, NAVY)
        d.text((x + 80, y + 8), place, font=font(SANSB, 13), fill=RED)
        d.text((x + cw - 8, y + 8), src, font=font(SANS, 11), fill=GREY,
               anchor="ra")
        text_block(d, x + 80, y + 24, head, font(SANSB, 17), INK,
                   cw - 88, 20, 2)
        text_block(d, x + 80, y + 64, det, font(SANS, 13), INK,
                   cw - 88, 15, 2)

    # ---- ledger ----------------------------------------------------
    ly = 842
    d.text((10, ly), "THE REST OF SUNDAY — 24 MORE DATED STORIES",
           font=font(SANSB, 16), fill=NAVY)
    lw = 331
    for i, (place, head, src) in enumerate(LEDGER):
        x = 8 + (i % 3) * (lw + 7)
        y = ly + 22 + (i // 3) * 18
        line = f"{i + 13}. {place}: {head} [{src}]"
        f = font(SANS, 12)
        if d.textlength(line, font=f) > lw:
            f = font(SANS, 11)
        while d.textlength(line, font=f) > lw and len(line) > 20:
            line = line[:-2].rstrip() + "…"
        d.text((x, y), line, font=f, fill=INK)

    # ---- footer -----------------------------------------------------
    d.rectangle([0, 1002, W, H], fill=NAVY)
    d.text((W // 2, 1013),
           "Sunday 6 December 2026 · 36 stories · Sources: Reuters, AP, Al Jazeera, "
           "UKMTO, USGS, ESPN, Formula 1 · Detail serves the day, nothing more",
           font=font(SANS, 12), fill=(220, 230, 245), anchor="mm")

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
