#!/usr/bin/env python3
"""Draw the Sunday 6 December 2026 world-news front page (1024x1024).

34 dated, sourced stories: 13 large drawn scenes, a world map with pins,
a date-check calendar strip, and 21 short sourced cards. Type is sized for
legibility at a ~300px thumbnail: big masthead, big scene headlines,
short card lines, no detail for its own sake.
"""
from PIL import Image, ImageDraw, ImageFont
import math, os

W = H = 1024
FD = "/usr/share/fonts/truetype/dejavu/"
def font(size, bold=True):
    return ImageFont.truetype(FD + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), size)

INK = (18, 22, 34); PAPER = (250, 247, 238); RED = (178, 34, 44)
NAVY = (20, 42, 82); TEAL = (10, 110, 110); GOLD = (198, 138, 20)
GREY = (92, 98, 110); LINE = (205, 198, 182)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def text_block(x, y, text, f, color, maxw, leading=None, max_lines=3):
    leading = leading or int(f.size * 1.12)
    for i, ln in enumerate(wrap(text, f, maxw)[:max_lines]):
        d.text((x, y + i * leading), ln, font=f, fill=color)
    return y + min(len(wrap(text, f, maxw)), max_lines) * leading

# ---------- masthead ----------
d.rectangle([0, 0, W, 88], fill=NAVY)
d.text((18, 8), "SUNDAY 6 DECEMBER 2026", font=font(43), fill=(255, 255, 255))
d.text((20, 58), "34 dated stories - 6 continents - 13 drawn scenes - map + date check",
       font=font(19), fill=(255, 214, 120))
# date-check calendar (top right): Dec 2026, 6th is Sunday
cx, cy = 884, 6
d.rounded_rectangle([cx, cy, cx + 128, cy + 76], 6, fill=(255, 255, 255))
d.text((cx + 8, cy + 3), "DATE CHECK", font=font(12), fill=RED)
d.text((cx + 8, cy + 18), "DEC 2026", font=font(13), fill=INK)
for i, wd in enumerate("SMTWTFS"):
    d.text((cx + 8 + i * 16, cy + 36), wd, font=font(11), fill=GREY)
for day in range(1, 8):  # Dec 1 2026 is Tuesday; row shown: Sun 6 highlighted first cell of week 2 simplified
    pass
# week strip Sun 6 .. Sat 12
for i, day in enumerate(range(6, 13)):
    x = cx + 6 + i * 17
    if day == 6:
        d.ellipse([x - 2, cy + 50, x + 15, cy + 70], fill=RED)
        d.text((x + 2, cy + 53), "6", font=font(12), fill=(255, 255, 255))
    else:
        d.text((x + 1, cy + 53), str(day), font=font(11), fill=INK)

# ---------- scene painters (simple, bold, readable small) ----------
def sky(box, top, bottom):
    x0, y0, x1, y1 = box
    for i in range(y1 - y0):
        t = i / max(1, (y1 - y0 - 1))
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        d.line([x0, y0 + i, x1, y0 + i], fill=c)

def sun(box, fx=0.82, fy=0.28, r=16, color=(255, 205, 60)):
    x0, y0, x1, y1 = box; cx, cy = x0 + fx * (x1 - x0), y0 + fy * (y1 - y0)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)

def building(box, fx, wfrac, hfrac, color, windows=True):
    x0, y0, x1, y1 = box; bw = wfrac * (x1 - x0); bh = hfrac * (y1 - y0)
    bx = x0 + fx * (x1 - x0); by = y1 - bh
    d.rectangle([bx, by, bx + bw, y1], fill=color)
    if windows:
        for r in range(3):
            for c in range(max(1, int(bw // 18))):
                wx, wy = bx + 6 + c * 18, by + 8 + r * (bh - 16) / 3
                d.rectangle([wx, wy, wx + 8, wy + 9], fill=(255, 226, 140))
    return bx, by, bx + bw

def person(cx, cy, s, shirt, skin=(240, 195, 150)):
    d.ellipse([cx - s * .32, cy - s, cx + s * .32, cy - s * .36], fill=skin)
    d.rounded_rectangle([cx - s * .45, cy - s * .34, cx + s * .45, cy + s * .7], 4, fill=shirt)

def scene(kind, box):
    x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0
    if kind == "parliament":
        sky(box, (120, 180, 235), (225, 240, 250)); sun(box)
        d.rectangle([x0, y1 - 14, x1, y1], fill=(90, 150, 90))
        bx, by, bx1 = building(box, .18, .64, .62, (235, 228, 205), False)
        d.polygon([(bx - 8, by), (bx1 + 8, by), ((bx + bx1) / 2, by - h * .30)], fill=(150, 60, 50))
        for i in range(5):
            px = bx + 14 + i * (bx1 - bx - 28) / 4
            d.rectangle([px, by + 10, px + 9, y1 - 14], fill=(190, 180, 155))
        d.line([(bx + bx1) / 2, by - h * .30, (bx + bx1) / 2, by - h * .48], fill=INK, width=3)
        d.polygon([((bx + bx1) / 2, by - h * .48), ((bx + bx1) / 2 + 30, by - h * .42), ((bx + bx1) / 2, by - h * .36)], fill=(40, 90, 200))
        person(x0 + w * .5, y1 - 26, 22, NAVY)
    elif kind == "strike":
        sky(box, (70, 60, 90), (215, 150, 105))
        building(box, .05, .30, .78, (120, 110, 105))
        building(box, .62, .33, .66, (100, 95, 95))
        cx, cy = x0 + w * .48, y0 + h * .48
        for a in range(0, 360, 30):
            r = h * .42 if a % 60 == 0 else h * .27
            d.line([cx, cy, cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))],
                   fill=(255, 140, 30), width=7)
        d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(255, 200, 60))
        d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=(255, 245, 200))
        for i in range(6):
            sx = x0 + w * (.15 + .13 * i)
            d.ellipse([sx, y0 + 4 + (i % 3) * 8, sx + 34, y0 + 30 + (i % 3) * 8], fill=(80, 78, 85))
    elif kind == "ballot":
        sky(box, (255, 220, 150), (255, 244, 210)); sun(box, .15, .25, 18)
        d.rectangle([x0, y1 - 16, x1, y1], fill=(170, 120, 70))
        # marble drum
        dx, dy = x0 + w * .30, y0 + h * .30
        d.rounded_rectangle([dx, dy, dx + w * .40, y1 - 14], 8, fill=(60, 130, 70), outline=INK, width=3)
        d.ellipse([dx + w * .16, dy + 6, dx + w * .24, dy + 6 + w * .08], fill=(255, 255, 255), outline=INK, width=2)
        d.text((dx + w * .05, y1 - 40), "39.25%", font=font(23), fill=(255, 255, 255))
        d.ellipse([x0 + w * .46, y0 + h * .08, x0 + w * .46 + 26, y0 + h * .08 + 26], fill=RED, outline=INK, width=2)
        person(x0 + w * .16, y1 - 34, 26, (200, 60, 60)); person(x0 + w * .86, y1 - 34, 26, (40, 90, 180))
    elif kind == "jet":
        sky(box, (90, 150, 220), (210, 235, 250))
        d.rectangle([x0, y1 - 22, x1, y1], fill=(30, 110, 170))  # sea / Hormuz
        for i in range(5):
            d.arc([x0 + 10 + i * w / 5, y1 - 26, x0 + 50 + i * w / 5, y1 - 6], 180, 360, fill=(255, 255, 255), width=3)
        cx, cy = x0 + w * .42, y0 + h * .42
        d.polygon([(cx - 62, cy + 12), (cx + 58, cy - 6), (cx + 66, cy + 2), (cx - 30, cy + 20)], fill=(200, 205, 215), outline=INK)
        d.polygon([(cx - 8, cy + 8), (cx - 34, cy + 38), (cx + 8, cy + 16)], fill=(150, 160, 175), outline=INK)
        d.polygon([(cx - 58, cy + 10), (cx - 78, cy - 18), (cx - 44, cy + 2)], fill=(150, 160, 175), outline=INK)
        d.ellipse([cx + 28, cy - 8, cx + 52, cy + 4], fill=(60, 120, 190))
        # parachute
        px, py = x0 + w * .80, y0 + h * .22
        d.pieslice([px - 26, py - 18, px + 26, py + 22], 180, 360, fill=(255, 120, 40))
        d.line([px - 24, py, px, py + 30], fill=INK, width=2); d.line([px + 24, py, px, py + 30], fill=INK, width=2)
        person(px, py + 44, 13, (60, 60, 60))
        d.line([cx - 70, cy + 30, x0 + 8, y1 - 30], fill=(255, 255, 255), width=4)
    elif kind == "tornado":
        sky(box, (90, 95, 120), (190, 195, 200))
        d.rectangle([x0, y1 - 18, x1, y1], fill=(80, 120, 70))
        cx = x0 + w * .45
        for i in range(9):
            yy = y0 + 8 + i * (h - 30) / 9; half = (w * .34) * (1 - i / 11)
            d.rounded_rectangle([cx - half, yy, cx + half, yy + 13], 6, fill=(70, 75, 92) if i % 2 else (105, 112, 130))
        building(box, .04, .24, .38, (200, 170, 140)); building(box, .74, .22, .30, (180, 150, 130))
        for i in range(7):
            d.line([x0 + 12 + i * w / 7, y0 + 4, x0 + 4 + i * w / 7, y0 + 30], fill=(70, 120, 200), width=3)
    elif kind == "citywar":
        sky(box, (60, 70, 110), (200, 170, 150))
        building(box, .04, .26, .72, (130, 125, 120)); building(box, .38, .26, .55, (110, 105, 105))
        building(box, .70, .26, .80, (140, 132, 122))
        for (fx, fy) in [(.2, .25), (.55, .18), (.82, .35)]:
            cx, cy = x0 + w * fx, y0 + h * fy
            d.ellipse([cx - 15, cy - 15, cx + 15, cy + 15], fill=(255, 160, 40))
            d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(255, 240, 190))
        d.line([x0 + w * .95, y0 + 4, x0 + w * .55, y0 + h * .2], fill=(255, 220, 120), width=4)
        d.polygon([(x0 + w * .30, y1), (x0 + w * .42, y1 - h * .28), (x0 + w * .54, y1)], fill=(90, 85, 80))
    elif kind == "tower":
        sky(box, (250, 190, 120), (255, 235, 200)); sun(box, .14, .22, 15)
        tx = x0 + w * .38
        d.polygon([(tx, y1), (tx + w * .10, y0 + 12), (tx + w * .20, y1)], fill=(90, 130, 170), outline=INK)
        d.ellipse([tx + w * .045, y0 + h * .30, tx + w * .155, y0 + h * .30 + w * .11], fill=(255, 210, 90), outline=INK, width=2)
        building(box, .04, .24, .42, (190, 165, 140)); building(box, .72, .24, .50, (175, 155, 135))
        cx, cy = tx + w * .13, y0 + h * .26
        d.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], fill=(255, 140, 30))
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 245, 200))
        d.line([x1 - 8, y0 + 10, cx + 16, cy - 6], fill=(90, 90, 90), width=3)
        d.ellipse([x1 - 26, y0 + 2, x1 - 6, y0 + 16], fill=(60, 60, 60))
    elif kind == "race":
        sky(box, (40, 50, 95), (150, 170, 210))
        d.rectangle([x0, y1 - 30, x1, y1], fill=(45, 45, 52))
        for i in range(6):
            d.rectangle([x0 + 8 + i * w / 6, y1 - 17, x0 + 34 + i * w / 6, y1 - 12], fill=(255, 255, 255))
        cx, cy = x0 + w * .48, y1 - 42
        d.polygon([(cx - 78, cy + 12), (cx - 30, cy - 4), (cx + 26, cy - 10), (cx + 82, cy + 8), (cx + 82, cy + 16), (cx - 78, cy + 16)],
                  fill=(25, 45, 130), outline=(255, 255, 255))
        d.polygon([(cx - 78, cy - 2), (cx - 88, cy - 26), (cx - 58, cy - 24), (cx - 52, cy + 2)], fill=(200, 40, 40))
        d.ellipse([cx - 8, cy - 22, cx + 22, cy + 2], fill=(255, 205, 60), outline=INK, width=2)
        for wx in (cx - 52, cx + 52):
            d.ellipse([wx - 17, cy + 2, wx + 17, cy + 36], fill=(15, 15, 18), outline=(255, 255, 255), width=3)
            d.ellipse([wx - 6, cy + 13, wx + 6, cy + 25], fill=(255, 205, 60))
        for i in range(8):
            fx = x0 + 8 + i * 13
            d.rectangle([fx, y0 + 6 + (i % 2) * 0, fx + 13, y0 + 19], fill=(0, 0, 0) if i % 2 else (255, 255, 255))
            d.rectangle([fx, y0 + 19, fx + 13, y0 + 32], fill=(255, 255, 255) if i % 2 else (0, 0, 0))
    elif kind == "capitol":
        sky(box, (140, 195, 240), (235, 245, 252)); sun(box, .86, .24, 14)
        d.rectangle([x0, y1 - 12, x1, y1], fill=(95, 155, 95))
        bx, by, bx1 = building(box, .14, .72, .42, (242, 240, 232), False)
        cx = (bx + bx1) / 2
        d.pieslice([cx - 42, by - h * .44, cx + 42, by + h * .16], 180, 360, fill=(210, 215, 220), outline=INK)
        d.rectangle([cx - 3, by - h * .54, cx + 3, by - h * .40], fill=INK)
        for i in range(7):
            px = bx + 12 + i * (bx1 - bx - 24) / 6
            d.rectangle([px, by + 8, px + 7, y1 - 12], fill=(200, 198, 188))
        person(x0 + w * .5, y1 - 20, 20, (40, 60, 120))
    elif kind == "hospital":
        sky(box, (235, 205, 160), (252, 240, 215)); sun(box, .85, .22, 14)
        bx, by, bx1 = building(box, .22, .56, .68, (248, 246, 240), False)
        cx, cy = (bx + bx1) / 2, by + h * .30
        d.rectangle([cx - 9, cy - 26, cx + 9, cy + 26], fill=RED)
        d.rectangle([cx - 26, cy - 9, cx + 26, cy + 9], fill=RED)
        d.rectangle([cx - 16, y1 - 34, cx + 16, y1], fill=(90, 90, 100))
        d.ellipse([x0 + w * .12, y0 + 8, x0 + w * .12 + 44, y0 + 36], fill=(95, 92, 95))
        d.ellipse([x0 + w * .72, y0 + 16, x0 + w * .72 + 40, y0 + 42], fill=(110, 106, 108))
        building(box, .02, .16, .40, (190, 170, 145)); building(box, .84, .14, .34, (180, 160, 138))
    elif kind == "shark":
        sky(box, (150, 210, 240), (220, 245, 250)); sun(box, .14, .22, 15)
        d.rectangle([x0, y0 + h * .42, x1, y1], fill=(20, 120, 175))
        for i in range(6):
            d.arc([x0 + 6 + i * w / 6, y0 + h * .40, x0 + 44 + i * w / 6, y0 + h * .40 + 20], 180, 360, fill=(255, 255, 255), width=3)
        # fin
        fx = x0 + w * .62
        d.polygon([(fx - 34, y0 + h * .58), (fx + 6, y0 + h * .30), (fx + 30, y0 + h * .58)], fill=(70, 85, 100), outline=INK)
        # surfboard + surfer silhouette
        bx, by = x0 + w * .26, y0 + h * .52
        d.rounded_rectangle([bx - 52, by, bx + 52, by + 12], 6, fill=(255, 180, 40), outline=INK, width=2)
        person(bx, by - 16, 20, (20, 20, 30))
        d.rectangle([x0, y1 - 14, x1, y1], fill=(238, 214, 160))
    elif kind == "flood":
        sky(box, (120, 140, 165), (205, 218, 228))
        for i in range(10):
            d.line([x0 + 10 + i * w / 10, y0 + 4, x0 + 2 + i * w / 10, y0 + 34], fill=(60, 110, 190), width=3)
        d.rectangle([x0, y1 - 34, x1, y1], fill=(35, 115, 170))
        for i in range(6):
            d.arc([x0 + 4 + i * w / 6, y1 - 42, x0 + 42 + i * w / 6, y1 - 20], 180, 360, fill=(255, 255, 255), width=3)
        hx = x0 + w * .30
        d.rectangle([hx, y1 - 78, hx + w * .40, y1 - 30], fill=(245, 235, 215), outline=INK, width=2)
        d.polygon([(hx - 8, y1 - 78), (hx + w * .20, y1 - 108), (hx + w * .40 + 8, y1 - 78)], fill=(165, 70, 50), outline=INK)
        d.rectangle([hx + w * .15, y1 - 66, hx + w * .25, y1 - 30], fill=(90, 70, 55))
        d.polygon([(x0 + w * .78, y1 - 44), (x0 + w * .90, y1 - 44), (x0 + w * .86, y1 - 30), (x0 + w * .81, y1 - 30)], fill=(200, 60, 50), outline=INK)
    elif kind == "scales":
        sky(box, (235, 225, 200), (252, 248, 235))
        cx = x0 + w * .5; top = y0 + 14
        d.line([cx - w * .32, top + 16, cx + w * .32, top + 16], fill=INK, width=5)
        d.line([cx, top, cx, y1 - 22], fill=INK, width=6)
        d.ellipse([cx - 9, top - 6, cx + 9, top + 12], fill=GOLD, outline=INK, width=2)
        for sx in (cx - w * .32, cx + w * .32):
            d.line([sx, top + 16, sx - 30, top + 46], fill=INK, width=2)
            d.line([sx, top + 16, sx + 30, top + 46], fill=INK, width=2)
            d.pieslice([sx - 36, top + 34, sx + 36, top + 68], 0, 180, fill=GOLD, outline=INK, width=2)
        d.rectangle([cx - 44, y1 - 22, cx + 44, y1 - 10], fill=INK)

# ---------- cards ----------
def card(x, y, w, h, kind, tag, headline, sub, tagcolor):
    d.rounded_rectangle([x, y, x + w, y + h], 8, fill=(255, 255, 255), outline=LINE, width=2)
    sh = int(h * 0.52)
    scene(kind, (x + 4, y + 4, x + w - 4, y + 4 + sh))
    d.rounded_rectangle([x + 8, y + 8, x + 8 + d.textlength(tag, font=font(13)) + 14, y + 30], 5, fill=tagcolor)
    d.text((x + 15, y + 11), tag, font=font(13), fill=(255, 255, 255))
    ty = y + 8 + sh
    ty = text_block(x + 10, ty, headline, font(19 if w > 300 else 16), INK, w - 20, max_lines=2)
    text_block(x + 10, ty + 1, sub, font(13, False), GREY, w - 20, max_lines=2)

heroes = [
    ("parliament", "ISRAEL - POLITICS", "Eisenkot forms government to replace Netanyahu",
     "Minority coalition; Knesset vote this week. AP", NAVY),
    ("strike", "GAZA - WAR", "Strike kills Hamas chief Nafez Sabih",
     "Gaza City, before dawn; 6 killed. AP / Reuters", RED),
    ("ballot", "GAMBIA - ELECTION", "Barrow wins third term, 39.25%",
     "Darboe 34.50%; turnout 68.8%. Reuters / IEC", TEAL),
]
for i, (k, tag, hd, sub, col) in enumerate(heroes):
    card(12 + i * 336, 94, 328, 188, k, tag, hd, sub, col)

row2 = [
    ("jet", "HORMUZ", "US F-16 downed by own side's jet",
     "Pilot ejected safely, CENTCOM says. Reuters", NAVY),
    ("tornado", "ARKANSAS, USA", "Tornado: 25+ hurt, 200 buildings",
     "Siloam Springs, early Sunday. AP", RED),
    ("citywar", "UKRAINE", "Zaporizhzhia: 5 dead, 40 wounded",
     "724 strikes, 57 settlements. Euronews", RED),
    ("tower", "RIYADH", "Houthi drone hits Faisaliah Tower",
     "Hit a day after threat; no injuries. Reuters", GOLD),
    ("race", "ABU DHABI - F1", "Verstappen beats Piastri in finale",
     "Pass on penultimate lap; Antonelli 3rd. F1 / FIA", NAVY),
]
for i, (k, tag, hd, sub, col) in enumerate(row2):
    card(12 + i * 202, 288, 194, 164, k, tag, hd, sub, col)

row3 = [
    ("capitol", "WASHINGTON", "Schumer, 76, will not run in 2028",
     "'Pass the baton,' he says. AP", NAVY),
    ("hospital", "SOMALIA", "Baidoa fighting hits hospital",
     "1 dead, 28 wounded. Reuters / MSF", RED),
    ("shark", "AUSTRALIA", "Surfer, 22, killed in shark attack",
     "Narooma beach; coast closed. AP", TEAL),
    ("flood", "ECUADOR", "Floods, landslides kill at least 8",
     "Manabi coast, El Nino rain. Al Jazeera", TEAL),
    ("scales", "BRAZIL", "Court may cut Bolsonaro term",
     "27-year coup sentence at stake. Reuters", GOLD),
]
for i, (k, tag, hd, sub, col) in enumerate(row3):
    card(12 + i * 202, 458, 194, 164, k, tag, hd, sub, col)

# ---------- world map strip ----------
my, mh = 628, 138
d.rounded_rectangle([12, my, 1012, my + mh], 8, fill=(222, 238, 248), outline=LINE, width=2)
d.text((22, my + 6), "WHERE IT HAPPENED - 6 CONTINENTS", font=font(15), fill=NAVY)
# crude continents (lon/lat -> x/y)
def mx(lon): return 205 + (lon + 170) / 340 * 615
def myy(lat):
    # latitude stretched so continents stay recognisable in a short strip
    return my + 26 + (74 - lat) * 0.95 if lat >= 0 else my + 96 + (-lat) * 0.62
continents = [
    [(-165, 68), (-140, 72), (-110, 72), (-85, 70), (-70, 58), (-62, 46), (-72, 40), (-78, 32), (-84, 24), (-94, 18), (-104, 22), (-114, 30), (-124, 42), (-132, 56), (-152, 62)],
    [(-78, 10), (-62, 10), (-50, 2), (-34, -6), (-38, -20), (-52, -32), (-64, -42), (-70, -55), (-74, -44), (-72, -24), (-78, -8), (-81, 2)],
    [(-16, 16), (-12, 30), (2, 37), (20, 37), (34, 30), (42, 14), (52, 11), (46, -4), (38, -20), (30, -32), (18, -36), (12, -20), (8, -2), (-4, 6)],
    [(-10, 38), (-8, 46), (-2, 50), (6, 54), (14, 56), (24, 60), (36, 66), (44, 70), (28, 72), (12, 66), (4, 60), (-4, 54), (-7, 44)],
    [(34, 68), (64, 70), (104, 73), (144, 73), (178, 66), (162, 56), (144, 50), (132, 42), (124, 32), (110, 18), (102, 6), (94, 16), (82, 10), (72, 20), (60, 26), (48, 30), (38, 38), (32, 50)],
    [(112, -22), (120, -14), (134, -11), (144, -14), (152, -24), (154, -32), (148, -39), (138, -38), (128, -32), (114, -34)],
]
for poly in continents:
    d.polygon([(mx(a), myy(b)) for a, b in poly], fill=(168, 205, 165), outline=(110, 150, 115))
pins = [(-94, 36, "AR"), (-74, 41, "NY"), (-79, -1, "EC"), (-48, -16, "BR"),
        (-15, 13, "GM"), (44, 3, "SO"), (31, 48, "UA"),
        (35, 32, "IL"), (47, 25, "SA"), (56, 26, "Hormuz"),
        (105, 32, "CN"), (100, -18, "MH370"), (150, -37, "AU")]
for lon, lat, lab in pins:
    px, py = mx(lon), myy(lat)
    d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED, outline=(255, 255, 255), width=2)
    d.text((px + 7, py - 7), lab, font=font(11), fill=INK)
for lab, lon, lat in [("N. AMERICA", -105, 52), ("S. AMERICA", -62, -18), ("AFRICA", 18, 6),
                      ("EUROPE", 16, 62), ("ASIA", 92, 52), ("OCEANIA", 134, -26)]:
    d.text((mx(lon) - 34, myy(lat)), lab, font=font(11), fill=(70, 105, 80))

# ---------- 21 sourced cards ----------
cards = [
    ("US MARKETS", "US exchanges launch 23-hour trading", "NYSE Arca, Nasdaq aim at overseas investors. AP / Reuters"),
    ("COLLEGE FOOTBALL", "Georgia tops college playoff bracket", "USC and Alabama left out; final Jan 25, Las Vegas. AP"),
    ("N. CYPRUS", "Opposition CTP claims election win", "Parliament and local polls held same day. Ground News"),
    ("DUBAI / UK", "Two Britons freed after 18 years in Dubai", "Cornelius and Ridley returned to London. FCDO / ITV"),
    ("INDIAN OCEAN", "MH370 search resumes after 12 years", "Ocean Infinity scans 7,500 sq km, 'no find, no fee'. Reuters"),
    ("CHINA", "China arms firms revenue +3.2%, $98bn", "SIPRI: recovery after corruption crackdown. Reuters"),
    ("AI / CRYPTO", "NSA weighs curbs on AI crypto work", "OpenAI and Anthropic confirmed flaws in internet crypto. Reuters"),
    ("NVIDIA", "Lawmakers question Lutnick, Nvidia chips", "Oversight of China chip exports. Reuters"),
    ("UKRAINE / US", "Zelenskiy urges US to change tactics", "Asks stronger sanctions, more air defence. Reuters"),
    ("BALTIC SEA", "Poland intercepts Russian Il-20 plane", "Fourth interception in less than a week. Euronews"),
    ("CANADA / INDIA", "Carney to attend Modi Toronto rally", "Modi visits Toronto Dec 11, Ottawa Dec 12. Reuters"),
    ("BANKING", "StanChart suspends digital banking", "Precaution during security upgrades. Reuters"),
    ("GOLF", "Woods encouraged by comeback round", "Finishes 12 over at his Hero World Challenge. Reuters"),
    ("SKIING", "Odermatt: record 56th World Cup win", "Beats Pinheiro Braathen by 0.64 sec. Reuters"),
    ("FOOTBALL", "Sunderland beat Newcastle 1-0", "Substitute gave away penalty, then red card. Reuters"),
    ("VATICAN", "Hudson serenades Pope Leo at Vatican", "Pope mouths 'Respect' with the EGOT winner. AP"),
    ("BITCOIN", "Bitcoin rebounds after $41k plunge", "Crypto sell-off followed AI encryption fears. Reuters / CNBC"),
    ("GULF SHIPPING", "Six tanker attacks off UAE in 48h", "Indian supertanker Desh Viraat targeted. Reuters"),
    ("FRANCE", "France halves Russian tourist visas", "Foreign minister Barrot announces in Estonia. AFP"),
    ("ENGLISH CHANNEL", "Three migrants dead in Channel in 2 days", "Two men found dead after small-boat attempt. Police / press"),
    ("MI6", "MI6: 600k+ Russian troops killed", "Metreweli warns on AI-amplified misinformation. Independent"),
]
gy = 772
colw = 328
for i, (tag, hd, sub) in enumerate(cards):
    col, row = i % 3, i // 3
    x, y = 12 + col * 336, gy + row * 34
    d.rounded_rectangle([x, y, x + colw, y + 32], 5, fill=(255, 255, 255), outline=LINE, width=1)
    d.rectangle([x, y, x + 6, y + 32], fill=[NAVY, RED, TEAL, GOLD][i % 4])
    src = sub.rsplit(". ", 1)[-1].rstrip(".")
    d.text((x + 12, y + 2), tag + "  -  " + src, font=font(11), fill=RED)
    # headline one line, shrink if needed
    fs = 14
    while d.textlength(hd, font=font(fs)) > colw - 20 and fs > 11:
        fs -= 1
    d.text((x + 12, y + 15), hd, font=font(fs), fill=INK)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print(out, os.path.getsize(out), "bytes; stories=34 scenes=13 cards=21")
