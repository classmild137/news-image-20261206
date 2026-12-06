#!/usr/bin/env python3
"""Render the news-image-20261206 front page (1024x1024 PNG) with PIL.

Hand-drawn newspaper front page for Sunday 6 December 2026. Every word
and shape below is authored here; the PNG is rendered locally and shipped
in the repo, where main.py copies it to /output/entry.png.

Story slate (each fact re-verified against news sources on 6 Dec 2026):
  Hero  Fort Hood: Nidal Hasan, who killed 13 people at Fort Hood in
        2009, is executed by firing squad at 1:17 p.m. CST on Saturday
        5 Dec - first US military execution since 1961, first firing
        squad since 1945. (US Army statement, AP, Reuters)
  Fire  Fujian tunnel: a truck catches fire in the Jikeng tunnel late
        Friday; 26 dead, most of them passengers on the bus behind it.
        (CCTV via Reuters, Xinhua)
  Mine  Reko Diq: gunmen storm Barrick's copper-gold mine camp in
        Balochistan, Pakistan; eight hostages killed (five Pakistanis,
        two South Africans, one Australian); all seven attackers
        killed; the rest freed. (AP, Reuters, 5 Dec)
  Gulf  Saudi-led coalition intercepts a Houthi ballistic missile
        aimed at the Riyadh region early Saturday, then launches
        response strikes; Houthis threaten Riyadh sites. (Reuters)
  MI6   MI6 chief Blaise Metreweli, at the Doha Forum on Saturday:
        over 600,000 Russian troops killed in Ukraine, over 1.6
        million casualties, about 50,000 a month. (AP, 5 Dec)
  Podium Trump names UN envoy Mike Waltz as White House press
        secretary, starting 1 January. Announced Friday night.
        (AP, Reuters, 4-5 Dec)
  Jet   A US F-16 goes down near the Strait of Hormuz on Friday; the
        pilot is rescued by a drone boat off Oman and is in good
        condition. What brought it down is disputed. (CENTCOM, Reuters)
  Footer: migrant boat sinks off Tunisia, 23 dead including four
        children (Reuters, 4 Dec); John Bolton jailed six months
        (BBC, 5 Dec); Reuters: China tests satellite-based missile
        interception; heavy rain floods Gaza tent camps.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 30
CW = W - 2 * M
PAPER = (248, 244, 233)
INK = (20, 20, 20)
RED = (178, 28, 34)
NAVY = (28, 56, 92)
MUTED = (102, 94, 82)
GOLD = (216, 142, 58)
RULE = (186, 178, 164)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def shrink(path, text, max_w, start):
    size = start
    while size > 9 and F(path, size).getlength(text) > max_w:
        size -= 1
    return F(path, size)


def lines_for(f, text, max_w):
    out, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if f.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def centred(d, cx, y, f, text, fill):
    d.text((cx - f.getlength(text) / 2, y), text, font=f, fill=fill)


def spaced(d, cx, y, f, text, fill, gap=5):
    ws = [f.getlength(ch) for ch in text]
    total = sum(ws) + gap * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, ws):
        d.text((x, y), ch, font=f, fill=fill)
        x += w + gap


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=2)
d.rectangle([16, 16, W - 17, H - 17], outline=RULE, width=1)

# ------------------------------------------------------------- masthead
spaced(d, W / 2, 30, F(SANS_B, 24), "THE WORLD TODAY", MUTED, gap=6)
df = shrink(SERIF_B, "SUNDAY 6 DECEMBER 2026", CW, 60)
centred(d, W / 2, 62, df, "SUNDAY 6 DECEMBER 2026", INK)
d.rectangle([M, 138, W - M, 142], fill=INK)
d.rectangle([M, 147, W - M, 148], fill=INK)
centred(d, W / 2, 158, F(SANS, 18),
        "ONE DAY'S NEWS, AS REPORTED ON SUNDAY 6 DECEMBER 2026", MUTED)

# ------------------------------------------------------------- hero
# kicker + two-line headline, full width
d.text((M, 192), "UNITED STATES  ·  FORT HOOD, TEXAS", font=F(SANS_B, 20), fill=RED)
h1 = shrink(SERIF_B, "FIRING SQUAD AT FORT HOOD", CW, 56)
d.text((M, 220), "FIRING SQUAD AT FORT HOOD", font=h1, fill=INK)
d.rectangle([M, 292, W - M, 295], fill=RED)

# hero art: dawn sky, flag at half-mast, base gate, clock 1:17
AX0, AY0, AX1, AY1 = M, 312, 500, 500
for i in range(AY1 - AY0):
    t = i / (AY1 - AY0)
    r = int(26 + (226 - 26) * t)
    g = int(40 + (140 - 40) * t)
    b = int(72 + (66 - 72) * t)
    d.line([(AX0, AY0 + i), (AX1, AY0 + i)], fill=(r, g, b))
d.ellipse([AX0 + 300, AY0 + 18, AX0 + 372, AY0 + 90], fill=(255, 206, 110))
# flagpole, flag lowered to half-mast
d.rectangle([AX0 + 56, AY0 + 12, AX0 + 62, AY1 - 26], fill=(238, 238, 232))
for i in range(7):
    y0 = AY0 + 62 + i * 11
    col = RED if i % 2 == 0 else (238, 238, 232)
    d.rectangle([AX0 + 62, y0, AX0 + 178, y0 + 11], fill=col)
d.rectangle([AX0 + 62, AY0 + 62, AX0 + 118, AY0 + 95], fill=NAVY)
for sy in range(AY0 + 66, AY0 + 93, 9):
    for sx in range(AX0 + 67, AX0 + 114, 11):
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
# base gate silhouette + fence
d.rectangle([AX0 + 250, AY0 + 108, AX0 + 262, AY1 - 26], fill=(12, 18, 30))
d.rectangle([AX0 + 300, AY0 + 108, AX0 + 312, AY1 - 26], fill=(12, 18, 30))
d.rectangle([AX0 + 238, AY0 + 96, AX0 + 324, AY0 + 110], fill=(12, 18, 30))
d.rectangle([AX0, AY1 - 26, AX1, AY1], fill=(10, 14, 24))
for fx in range(AX0 + 10, AX1 - 10, 24):
    d.line([(fx, AY1 - 52), (fx, AY1 - 26)], fill=(10, 14, 24), width=3)
d.rectangle([AX0, AY0, AX1, AY1], outline=INK, width=2)
# clock badge: 1:17 p.m.
d.ellipse([AX0 + 330, AY0 + 108, AX0 + 404, AY0 + 182], fill=PAPER, outline=INK, width=3)
centred(d, AX0 + 367, AY0 + 116, F(SERIF_B, 26), "1:17", INK)
centred(d, AX0 + 367, AY0 + 148, F(SANS_B, 13), "P.M.", RED)

# hero sub text, right of the art
TX0, TX1 = 522, W - M
sf = F(SANS, 23)
hero = ("Nidal Hasan, who killed 13 people at Fort Hood in 2009, is "
        "executed by firing squad on Saturday — the first US military "
        "execution since 1961, and the first by firing squad since 1945.")
y = 318
for ln in lines_for(sf, hero, TX1 - TX0):
    d.text((TX0, y), ln, font=sf, fill=INK)
    y += 31
y += 10
d.rectangle([TX0, y, TX1, y + 2], fill=RULE)
y += 14
kf = F(SANS_B, 19)
for ln in lines_for(kf, "SUPREME COURT REFUSED TO HALT IT.",
                    TX1 - TX0):
    d.text((TX0, y), ln, font=kf, fill=RED)
    y += 26

# ------------------------------------------------------------- divider
d.rectangle([M, 516, W - M, 520], fill=INK)

# ------------------------------------------------------------- grid
TILES = [
    ("flame", "TUNNEL FIRE KILLS 26 IN CHINA",
     "A truck blaze traps a bus in Fujian's Jikeng tunnel late on Friday; most of the dead were passengers."),
    ("mine", "EIGHT HOSTAGES KILLED AT REKO DIQ",
     "Gunmen storm Barrick's mine camp in Pakistan; all seven attackers are killed and the rest are freed."),
    ("rocket", "GULF ESCALATION: MISSILE AT RIYADH",
     "The Saudi-led coalition intercepts a Houthi missile and answers with strikes; Riyadh sites are threatened."),
    ("star", "MI6: 600,000 RUSSIAN TROOPS KILLED",
     "The spy chief tells the Doha Forum Russia has suffered 1.6 million casualties, about 50,000 a month."),
    ("podium", "WALTZ NAMED PRESS SECRETARY",
     "Trump picks UN envoy Mike Waltz for the White House podium; he starts on 1 January."),
    ("jet", "F-16 DOWN NEAR HORMUZ",
     "The pilot is rescued by a drone boat off Oman; what brought the jet down is disputed."),
]
COL_W = 304
COL_X = [M, M + COL_W + 28, M + 2 * (COL_W + 28)]
ROW_Y = [536, 736]
ROW_H = 196


def draw_icon(kind, cx, y):
    if kind == "flame":
        d.polygon([(cx, y), (cx + 16, y + 22), (cx + 26, y + 12),
                   (cx + 22, y + 34), (cx + 10, y + 48), (cx - 10, y + 48),
                   (cx - 22, y + 34), (cx - 26, y + 12), (cx - 16, y + 22)],
                  fill=(208, 58, 28))
        d.polygon([(cx, y + 20), (cx + 9, y + 32), (cx + 5, y + 46),
                   (cx - 5, y + 46), (cx - 9, y + 32)], fill=(255, 200, 60))
    elif kind == "mine":
        d.polygon([(cx - 38, y + 46), (cx - 8, y + 2), (cx + 12, y + 30),
                   (cx + 26, y + 12), (cx + 40, y + 46)], fill=NAVY)
        d.polygon([(cx - 14, y + 2), (cx - 8, y + 2), (cx - 4, y + 12),
                   (cx - 12, y + 12)], fill=(255, 255, 255))
        d.line([(cx - 34, y + 52), (cx + 34, y + 52)], fill=INK, width=3)
    elif kind == "rocket":
        d.polygon([(cx, y), (cx + 14, y + 26), (cx + 10, y + 44),
                   (cx - 10, y + 44), (cx - 14, y + 26)], fill=RED)
        d.ellipse([cx - 5, y + 30, cx + 5, y + 40], fill=(255, 255, 255))
        d.polygon([(cx - 14, y + 36), (cx - 26, y + 48), (cx - 12, y + 44)],
                  fill=NAVY)
        d.polygon([(cx + 14, y + 36), (cx + 26, y + 48), (cx + 12, y + 44)],
                  fill=NAVY)
        d.polygon([(cx - 6, y + 46), (cx + 6, y + 46), (cx, y + 56)],
                  fill=GOLD)
    elif kind == "star":
        pts = []
        import math
        for i in range(10):
            ang = -math.pi / 2 + i * math.pi / 5
            r = 26 if i % 2 == 0 else 11
            pts.append((cx + r * math.cos(ang), y + 26 + r * math.sin(ang)))
        d.polygon(pts, fill=GOLD, outline=INK)
    elif kind == "podium":
        d.rectangle([cx - 30, y + 22, cx + 30, y + 50], fill=NAVY)
        d.rectangle([cx - 38, y + 16, cx + 38, y + 24], fill=INK)
        d.ellipse([cx - 8, y, cx + 8, y + 16], fill=RED)
        d.line([(cx - 22, y + 34), (cx + 22, y + 34)], fill=(255, 255, 255), width=2)
        d.line([(cx - 22, y + 42), (cx + 22, y + 42)], fill=(255, 255, 255), width=2)
    elif kind == "jet":
        d.polygon([(cx - 34, y + 24), (cx + 10, y + 24), (cx + 38, y + 16),
                   (cx + 38, y + 32), (cx + 10, y + 32)], fill=NAVY)
        d.polygon([(cx - 6, y + 24), (cx + 2, y + 6), (cx + 10, y + 24)],
                  fill=NAVY)
        d.polygon([(cx - 6, y + 32), (cx + 2, y + 48), (cx + 10, y + 32)],
                  fill=NAVY)
        d.polygon([(cx - 34, y + 24), (cx - 44, y + 14), (cx - 40, y + 24),
                   (cx - 44, y + 34)], fill=RED)


for idx, (kind, head, sub) in enumerate(TILES):
    col = idx % 3
    row = idx // 3
    x0 = COL_X[col]
    y0 = ROW_Y[row]
    cx = x0 + COL_W // 2
    draw_icon(kind, cx, y0)
    hf = F(SERIF_B, 26)
    hl = lines_for(hf, head, COL_W)
    while len(hl) > 2 and hf.size > 20:
        hf = F(SERIF_B, hf.size - 1)
        hl = lines_for(hf, head, COL_W)
    hy = y0 + 58
    for ln in hl:
        centred(d, cx, hy, hf, ln, INK)
        hy += 31
    sf2 = F(SANS, 19)
    sl = lines_for(sf2, sub, COL_W)
    while len(sl) > 3 and sf2.size > 16:
        sf2 = F(SANS, sf2.size - 1)
        sl = lines_for(sf2, sub, COL_W)
    sy = hy + 2
    for ln in sl:
        centred(d, cx, sy, sf2, ln, INK)
        sy += 23

for rx in (COL_X[1] - 14, COL_X[2] - 14):
    d.line([(rx, ROW_Y[0]), (rx, ROW_Y[1] + ROW_H)], fill=RULE, width=1)
d.line([(M, ROW_Y[0] + ROW_H + 2), (W - M, ROW_Y[0] + ROW_H + 2)],
       fill=RULE, width=1)

# ------------------------------------------------------------- footer
FY0, FY1 = 946, 1002
d.rectangle([M, FY0, W - M, FY1], fill=INK)
fl1 = shrink(SANS_B, "ALSO TODAY:  BOAT SINKS OFF TUNISIA — 23 DEAD, FOUR CHILDREN  ·  BOLTON JAILED FOR SIX MONTHS", CW - 16, 18)
centred(d, W / 2, FY0 + 6, fl1,
        "ALSO TODAY:  BOAT SINKS OFF TUNISIA — 23 DEAD, FOUR CHILDREN  ·  BOLTON JAILED FOR SIX MONTHS",
        (248, 244, 233))
fl2 = shrink(SANS_B, "CHINA TESTS SATELLITE MISSILE INTERCEPTION  ·  HEAVY RAIN FLOODS GAZA TENT CAMPS", CW - 16, 18)
centred(d, W / 2, FY0 + 29, fl2,
        "CHINA TESTS SATELLITE MISSILE INTERCEPTION  ·  HEAVY RAIN FLOODS GAZA TENT CAMPS",
        (248, 244, 233))

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print("wrote", out, os.path.getsize(out), "bytes")
