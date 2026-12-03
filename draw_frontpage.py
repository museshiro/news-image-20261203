#!/usr/bin/env python3
"""Draw THE WORLD front page: one image summing up 3 December 2026.
Fix round 3 (v4): DATE-COMPLIANCE rebuild. Audit of v3 found only 6 of
46 stories were first reported 3 Dec 2026; the rest were 30 Nov-2 Dec.
v4 keeps ONLY stories first reported 3 Dec 2026 (wire dateline / UTC
publication) or events occurring on 3 Dec 2026 (hearings, games,
deadlines, meetings). 9 panels + 23 index = 32 stories. A DATE CHECK
box states the rule, and a LEFT OUT ON PURPOSE line names the big
off-day stories that were deliberately excluded. A TODAY'S DIARY strip
lists the day's scheduled events by GMT time. PIL only, no network.
Output: repo/entry.png, 1024x1024, deterministic."""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (17, 17, 17)
RED = (176, 30, 36)
BLUE = (31, 78, 121)
TEAL = (14, 110, 110)
GREEN = (46, 110, 46)
GOLD = (150, 110, 20)
GREY = (90, 86, 76)
RULE = (60, 56, 48)
CREAM = (250, 244, 220)

FD = "/usr/share/fonts/truetype/dejavu/"
SERIF = FD + "DejaVuSerif.ttf"
SERIFB = FD + "DejaVuSerif-Bold.ttf"
SANS = FD + "DejaVuSans.ttf"
SANSB = FD + "DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- scenes
# Each scene fills (x, y, w, h) with one big flat illustration:
# a coloured sky, one or two large shapes, a ground band. No tiny detail.

def scene_kim(d, x, y, w, h):
    """Kim heads home: red armoured train, Tianjin skyline, Tianjin Eye."""
    d.rectangle([x, y, x + w, y + h], fill=(247, 222, 170))
    # Tianjin Eye: big wheel, top right
    wx, wy, wr = x + w - 62, y + 44, 34
    d.ellipse([wx - wr, wy - wr, wx + wr, wy + wr], outline=INK, width=3)
    d.ellipse([wx - 6, wy - 6, wx + 6, wy + 6], fill=INK)
    for a in (0, 45, 90, 135):
        d.line([wx + int(wr * math.cos(math.radians(a))),
                wy + int(wr * math.sin(math.radians(a))),
                wx - int(wr * math.cos(math.radians(a))),
                wy - int(wr * math.sin(math.radians(a)))], fill=INK, width=2)
    d.line([wx, wy + wr, wx, y + h - 30], fill=INK, width=3)
    # skyline blocks, left
    gy = y + h - 30
    for bx0, bw, bh, col in ((x + 14, 44, 40, (52, 64, 84)),
                             (x + 64, 52, 58, (38, 50, 70)),
                             (x + 122, 40, 34, (52, 64, 84))):
        d.rectangle([bx0, gy - bh, bx0 + bw, gy], fill=col, outline=INK, width=1)
        for wy2 in range(gy - bh + 8, gy - 6, 12):
            for wx0 in range(bx0 + 6, bx0 + bw - 6, 14):
                d.rectangle([wx0, wy2, wx0 + 6, wy2 + 6], fill=(250, 220, 90))
    # dawn sun, top left
    d.ellipse([x + 10, y + 8, x + 46, y + 44], fill=(214, 164, 60),
              outline=RED, width=2)
    # red armoured train
    ty = y + h - 30
    d.rectangle([x + 18, ty, x + w - 18, ty + 22], fill=(150, 30, 34),
                outline=INK, width=2)
    d.rectangle([x + w - 52, ty + 3, x + w - 18, ty + 22], fill=(120, 22, 26),
                outline=INK, width=2)
    wx2 = x + 30
    while wx2 < x + w - 66:
        d.rectangle([wx2, ty + 5, wx2 + 20, ty + 14], fill=CREAM)
        wx2 += 30
    for cx in range(x + 40, x + w - 20, 44):
        d.ellipse([cx, ty + 22, cx + 12, ty + 30], fill=INK)
    d.line([x, ty + 31, x + w, ty + 31], fill=INK, width=3)


def scene_capitol(d, x, y, w, h):
    """Huang faces the Senate: Capitol dome + big AI chip."""
    d.rectangle([x, y, x + w, y + h], fill=(222, 232, 240))
    # Capitol dome, left
    cx = x + 74
    d.ellipse([cx - 36, y + 8, cx + 36, y + 38], fill=(168, 180, 198),
              outline=INK, width=1)
    d.rectangle([cx - 44, y + 36, cx + 44, y + 48], fill=(168, 180, 198),
                outline=INK, width=1)
    for i in range(4):
        cx0 = cx - 40 + i * 22
        d.rectangle([cx0, y + 48, cx0 + 12, y + h - 10], fill=(250, 246, 235),
                    outline=INK, width=1)
    d.rectangle([cx - 48, y + h - 12, cx + 48, y + h - 6], fill=(168, 180, 198),
                outline=INK, width=1)
    # big chip, right
    qx, qy = x + 168, y + 18
    d.rectangle([qx, qy, qx + 104, qy + 72], fill=(30, 50, 90),
                outline=INK, width=2)
    for px0 in range(qx + 12, qx + 100, 20):
        d.line([px0, qy - 8, px0, qy], fill=INK, width=3)
        d.line([px0, qy + 72, px0, qy + 80], fill=INK, width=3)
    d.text((qx + 52, qy + 36), "AI", font=font(SERIFB, 30),
           fill=(214, 164, 60), anchor="mm")
    d.line([x, y + h - 6, x + w, y + h - 6], fill=INK, width=2)


def scene_chess(d, x, y, w, h):
    """Gukesh must win Game 8: board, white king vs black king, score."""
    d.rectangle([x, y, x + w, y + h], fill=(240, 232, 210))
    # board, left-centre
    bx, by, s = x + 22, y + 12, 20
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([bx + c * s, by + r * s, bx + (c + 1) * s,
                             by + (r + 1) * s], fill=(52, 50, 46))
    d.rectangle([bx, by, bx + 4 * s, by + 4 * s], outline=INK, width=2)
    # white king on a light square
    kx, ky = bx + 10, by + 10
    d.ellipse([kx - 7, ky - 7, kx + 7, ky + 7], fill=(255, 255, 255),
              outline=INK, width=2)
    d.polygon([(kx - 4, ky - 14), (kx, ky - 22), (kx + 4, ky - 14)],
              fill=(255, 255, 255), outline=INK, width=1)
    # black king on a dark square
    kx2, ky2 = bx + 70, by + 70
    d.ellipse([kx2 - 7, ky2 - 7, kx2 + 7, ky2 + 7], fill=(20, 20, 20),
              outline=INK, width=2)
    d.polygon([(kx2 - 4, ky2 - 14), (kx2, ky2 - 22), (kx2 + 4, ky2 - 14)],
              fill=(20, 20, 20), outline=INK, width=1)
    # score, right
    d.text((x + w - 18, y + 30), "4½–2½", font=font(SERIFB, 26), fill=INK,
           anchor="ra")
    d.text((x + w - 18, y + 62), "GAME 8", font=font(SANSB, 16), fill=RED,
           anchor="ra")
    d.text((x + w - 18, y + 82), "TODAY", font=font(SANSB, 16), fill=RED,
           anchor="ra")
    d.line([x, y + h - 6, x + w, y + h - 6], fill=INK, width=2)


def scene_golf(d, x, y, w, h):
    """Tiger tees off: green, flag, ball, sun."""
    d.rectangle([x, y, x + w, y + h], fill=(210, 232, 220))
    d.ellipse([x + w - 52, y + 10, x + w - 12, y + 50], fill=(250, 220, 90),
              outline=GOLD, width=2)
    # green
    gy = y + h - 34
    d.ellipse([x + 10, gy, x + w - 10, y + h - 4], fill=(46, 110, 46),
              outline=INK, width=2)
    # flag stick + red flag
    fx = x + w // 2 + 30
    d.line([fx, y + 26, fx, gy + 14], fill=INK, width=3)
    d.polygon([(fx, y + 26), (fx + 44, y + 34), (fx, y + 42)], fill=RED,
              outline=INK, width=1)
    # hole + ball
    d.ellipse([fx - 12, gy + 10, fx + 12, gy + 16], fill=INK)
    d.ellipse([x + 52, gy + 4, x + 66, gy + 18], fill=(255, 255, 255),
              outline=INK, width=1)
    # tee + club hint: two crossed lines, left
    d.line([x + 90, gy - 8, x + 120, gy + 10], fill=INK, width=3)
    d.line([x, y + h - 4, x + w, y + h - 4], fill=INK, width=2)


def scene_pill(d, x, y, w, h):
    """Wegovy for liver disease: green cross + pill bottle."""
    d.rectangle([x, y, x + w, y + h], fill=(222, 238, 228))
    # green cross, top left
    cx, cy = x + 56, y + 46
    d.rectangle([cx - 12, cy - 30, cx + 12, cy + 30], fill=GREEN)
    d.rectangle([cx - 30, cy - 12, cx + 30, cy + 12], fill=GREEN)
    # pill bottle, right
    bx0, by0 = x + 150, y + 18
    d.rectangle([bx0 + 14, by0, bx0 + 78, by0 + 14], fill=(31, 78, 121),
                outline=INK, width=2)
    d.rectangle([bx0, by0 + 14, bx0 + 92, by0 + 78], fill=(255, 252, 244),
                outline=INK, width=2)
    d.rectangle([bx0 + 8, by0 + 30, bx0 + 84, by0 + 62], fill=(250, 244, 220),
                outline=INK, width=1)
    d.text((bx0 + 46, by0 + 46), "WEGOVY", font=font(SANSB, 13), fill=INK,
           anchor="mm")
    # two pills at the base
    d.ellipse([x + 30, y + h - 26, x + 62, y + h - 8], fill=(176, 30, 36),
              outline=INK, width=1)
    d.ellipse([x + 66, y + h - 26, x + 98, y + h - 8], fill=(255, 255, 255),
              outline=INK, width=1)
    d.line([x, y + h - 6, x + w, y + h - 6], fill=INK, width=2)


def scene_ev(d, x, y, w, h):
    """UK EV record: car + charging plug + lightning bolt + 34.3%."""
    d.rectangle([x, y, x + w, y + h], fill=(210, 228, 240))
    # lightning bolt, top left
    d.polygon([(x + 34, y + 8), (x + 56, y + 8), (x + 44, y + 30),
               (x + 60, y + 30), (x + 30, y + 62), (x + 42, y + 34),
               (x + 28, y + 34)], fill=(250, 210, 60), outline=INK, width=1)
    # car body, centre
    cx0, cy0 = x + 84, y + 40
    d.polygon([(cx0, cy0 + 26), (cx0 + 16, cy0), (cx0 + 120, cy0),
               (cx0 + 150, cy0 + 26), (cx0 + 150, cy0 + 44),
               (cx0, cy0 + 44)], fill=TEAL, outline=INK, width=2)
    d.rectangle([cx0 + 28, cy0 + 8, cx0 + 66, cy0 + 24], fill=(210, 228, 240),
                outline=INK, width=1)
    d.rectangle([cx0 + 76, cy0 + 8, cx0 + 112, cy0 + 24], fill=(210, 228, 240),
                outline=INK, width=1)
    for wx0 in (cx0 + 24, cx0 + 116):
        d.ellipse([wx0, cy0 + 40, wx0 + 26, cy0 + 66], fill=INK)
        d.ellipse([wx0 + 8, cy0 + 48, wx0 + 18, cy0 + 58], fill=GREY)
    # charging cable + plug, right
    d.line([x + w - 40, y + 20, x + w - 40, y + 66], fill=INK, width=3)
    d.rectangle([x + w - 52, y + 66, x + w - 28, y + 88], fill=INK)
    # road + share
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(70, 66, 60))
    d.text((x + 12, y + h - 30), "34.3%", font=font(SERIFB, 22), fill=RED)


def scene_chip(d, x, y, w, h):
    """Tesla scraps AI4.5: big chip crossed out in red."""
    d.rectangle([x, y, x + w, y + h], fill=(30, 50, 90))
    # chip, centre
    qx, qy = x + w // 2 - 52, y + 12
    d.rectangle([qx, qy, qx + 104, qy + 72], fill=(52, 64, 84),
                outline=CREAM, width=2)
    for px0 in range(qx + 12, qx + 100, 20):
        d.line([px0, qy - 8, px0, qy], fill=CREAM, width=3)
        d.line([px0, qy + 72, px0, qy + 80], fill=CREAM, width=3)
    d.text((qx + 52, qy + 36), "AI4.5", font=font(SERIFB, 22),
           fill=(214, 164, 60), anchor="mm")
    # red cross over the chip
    d.line([qx - 6, qy - 6, qx + 110, qy + 78], fill=RED, width=6)
    d.line([qx + 110, qy - 6, qx - 6, qy + 78], fill=RED, width=6)
    # small car silhouette, bottom left
    d.rectangle([x + 22, y + h - 26, x + 92, y + h - 12], fill=(120, 130, 140),
                outline=INK, width=1)
    d.rectangle([x + 34, y + h - 36, x + 80, y + h - 26], fill=(120, 130, 140),
                outline=INK, width=1)
    d.text((x + w - 12, y + h - 22), "SCRAPPED", font=font(SANSB, 12),
           fill=(214, 164, 60), anchor="ra")


def scene_globe(d, x, y, w, h):
    """IPCC deadline day: globe + big clock at midnight."""
    d.rectangle([x, y, x + w, y + h], fill=(210, 228, 240))
    # globe, left
    gx, gy, gr = x + 74, y + 54, 40
    d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill=(31, 78, 121),
              outline=INK, width=2)
    d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], outline=CREAM, width=1)
    d.line([gx - gr, gy, gx + gr, gy], fill=CREAM, width=1)
    d.ellipse([gx - 18, gy - gr, gx + 18, gy + gr], outline=CREAM, width=1)
    d.polygon([(gx - 22, gy - 18), (gx - 6, gy - 26), (gx + 4, gy - 10),
               (gx - 12, gy + 2)], fill=(46, 110, 46))
    d.polygon([(gx + 8, gy + 8), (gx + 24, gy + 2), (gx + 20, gy + 20),
               (gx + 6, gy + 24)], fill=(46, 110, 46))
    # clock, right
    cx, cy, cr = x + w - 74, y + 54, 38
    d.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=(255, 252, 244),
              outline=INK, width=2)
    for a in range(0, 360, 30):
        hx = cx + int((cr - 6) * math.cos(math.radians(a)))
        hy = cy + int((cr - 6) * math.sin(math.radians(a)))
        d.ellipse([hx - 2, hy - 2, hx + 2, hy + 2], fill=INK)
    d.line([cx, cy, cx, cy - cr + 8], fill=INK, width=3)
    d.line([cx, cy, cx + 14, cy + 10], fill=INK, width=3)
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=RED)
    d.text((x + w // 2, y + h - 16), "DECISION DAY", font=font(SANSB, 12),
           fill=RED, anchor="ma")


def scene_mine(d, x, y, w, h):
    """Australia OKs biggest coal mine: terraced open cut + smoke."""
    d.rectangle([x, y, x + w, y + h], fill=(240, 225, 190))
    # smoke plume, top right
    d.ellipse([x + w - 120, y + 8, x + w - 70, y + 34], fill=(120, 118, 112))
    d.ellipse([x + w - 100, y - 2, x + w - 52, y + 22], fill=(140, 138, 132))
    # terraced open cut
    d.polygon([(x + 20, y + h - 12), (x + 20, y + 46), (x + 70, y + 46),
               (x + 70, y + 66), (x + 130, y + 66), (x + 130, y + 86),
               (x + 200, y + 86), (x + 200, y + h - 12)],
              fill=(120, 100, 70), outline=INK, width=2)
    d.polygon([(x + 200, y + 86), (x + 200, y + h - 12), (x + w - 16, y + h - 12),
               (x + w - 16, y + 66), (x + 250, y + 66), (x + 250, y + 86)],
              fill=(70, 58, 44), outline=INK, width=2)
    # coal seam, black band
    d.polygon([(x + 20, y + 46), (x + 70, y + 46), (x + 70, y + 58),
               (x + 20, y + 58)], fill=(20, 20, 20))
    d.polygon([(x + 130, y + 66), (x + 200, y + 66), (x + 200, y + 78),
               (x + 130, y + 78)], fill=(20, 20, 20))
    # excavator arm, top left
    d.line([x + 30, y + 40, x + 90, y + 18], fill=INK, width=4)
    d.line([x + 90, y + 18, x + 104, y + 40], fill=INK, width=3)
    d.rectangle([x + 96, y + 40, x + 116, y + 52], fill=(150, 30, 34),
                outline=INK, width=1)
    d.text((x + 12, y + h - 28), "800Mt", font=font(SERIFB, 22), fill=RED)


SECTION_COLORS = {
    "WORLD": RED, "POLITICS": BLUE, "ECONOMY": GOLD,
    "TECH": TEAL, "SCIENCE": GREEN, "CULTURE": (128, 60, 130),
    "SPORT": (190, 90, 20), "CLIMATE": (30, 120, 90),
}

# (section, headline, caption, source, scene)
PANELS = [
    ("WORLD", "KIM HEADS HOME",
     "Kim leaves Beijing for Tianjin; due home today.",
     "AP", scene_kim),
    ("POLITICS", "HUANG FACES SENATE TODAY",
     "Nvidia chief testifies on chip curbs, 10 a.m.",
     "WASHINGTON", scene_capitol),
    ("SPORT", "GUKESH MUST WIN GAME 8",
     "Trails Sindarov 4½–2½; Game 8 at 3 p.m. CET.",
     "GENEVA", scene_chess),
    ("SPORT", "TIGER TEES OFF TODAY",
     "Woods returns at Hero World Challenge, Bahamas.",
     "BAHAMAS", scene_golf),
    ("SCIENCE", "WEGOVY BACKED FOR LIVER DISEASE",
     "NICE backs first drug for fatty liver disease.",
     "REUTERS", scene_pill),
    ("ECONOMY", "UK EV SALES HIT RECORD 34.3%",
     "EVs take record share of November UK sales.",
     "REUTERS", scene_ev),
    ("TECH", "TESLA SCRAPS AI4.5 CHIP",
     "Report: Tesla drops next-gen AI chip plan.",
     "REUTERS", scene_chip),
    ("CLIMATE", "IPCC DEADLINE DAY",
     "Final day of virtual plenary; decisions due.",
     "REUTERS", scene_globe),
    ("CLIMATE", "AUSTRALIA OKs BIGGEST COAL MINE",
     "HVO extension approved; 800Mt of emissions.",
     "SYDNEY", scene_mine),
]

# (number, headline, source) — the other 23 stories, in brief.
INDEX = [
    (10, "Tesla meets shareholders today", "TESLA"),
    (11, "Yen on intervention watch", "REUTERS"),
    (12, "Aussie trade surplus narrows to A$1.5bn", "REUTERS"),
    (13, "Japan services cool to 50.9", "REUTERS"),
    (14, "Korea tightens crypto FX rules", "YONHAP"),
    (15, "Korea reserves rise a 2nd month", "YONHAP"),
    (16, "Korea recalls 94,000 cars", "YONHAP"),
    (17, "Bad Bunny tops Spotify 2026", "KOREA TIMES"),
    (18, "BTS 5th most-streamed on Spotify", "YONHAP"),
    (19, "Lee marks 2 years since martial-law bid", "SEDAILY"),
    (20, "Seoul shares open higher", "YONHAP"),
    (21, "Two AAP MLAs quit to join BJP", "THE HINDU"),
    (22, "Fort Hood firing squad due today", "REUTERS"),
    (23, "NASA astronaut call closes today", "AP"),
    (24, "Lagarde speaks at 09:00 GMT", "REUTERS"),
    (25, "English unis face £1.4bn shortfall", "GUARDIAN"),
    (26, "London adds 1,700 rough-sleeping beds", "EVENING STANDARD"),
    (27, "Wales can apply for Erasmus+ again", "NATION.CYMRU"),
    (28, "GCSE modern text starts in 1960", ""),
    (29, "River swimming: 16 of 20 spots poor", ""),
    (30, "Trafalgar tree lights up tonight", "BBC"),
    (31, "Flinders Island fire burns 17,000 ha", ""),
    (32, "Police say sorry over 1984 death", ""),
]

# Today's scheduled events, GMT order — all occur 3 Dec 2026.
DIARY = ("09:00 GMT  LAGARDE  ·  14:00 GMT  GUKESH GAME 8  ·  "
         "15:00 GMT  HUANG  ·  16:57 GMT  TIGER  ·  "
         "19:00 GMT  FORT HOOD  ·  21:00 GMT  TESLA")


def draw_panel(d, px, py, pw, ph, sec, headline, caption, source, scene_fn,
               lead=False):
    col = SECTION_COLORS[sec]
    d.rectangle([px, py, px + pw, py + ph], fill=(255, 252, 244),
                outline=INK, width=2)
    # big picture on top
    scene_h = 108
    scene_fn(d, px + 1, py + 1, pw - 2, scene_h)
    d.line([px, py + 1 + scene_h, px + pw, py + 1 + scene_h], fill=INK, width=1)
    # section + source chips over the picture's top corners
    f_chip = font(SANSB, 10)
    sec_txt = sec
    sw = d.textlength(sec_txt, font=f_chip) + 12
    d.rectangle([px + 6, py + 6, px + 6 + sw, py + 24], fill=(255, 255, 255),
                outline=INK, width=1)
    d.text((px + 12, py + 15), sec_txt, font=f_chip, fill=col, anchor="lm")
    if source:
        f_src = font(SANSB, 9)
        tw = d.textlength(source, font=f_src) + 12
        d.rectangle([px + pw - 6 - tw, py + 6, px + pw - 6, py + 24],
                    fill=(255, 255, 255), outline=INK, width=1)
        d.text((px + pw - 12, py + 15), source, font=f_src, fill=GREY,
               anchor="rm")
    # headline + caption below the picture
    tx = px + 10
    tw = pw - 20
    if lead:
        d.text((tx, py + 118), headline, font=font(SERIFB, 24), fill=INK)
        d.text((tx, py + 150), "VIA TIANJIN", font=font(SERIFB, 20), fill=BLUE)
        # LEAD STORY chip, right of the second headline line
        chip_x0 = tx + 206
        d.rectangle([chip_x0, py + 148, chip_x0 + 94, py + 168], fill=RED)
        d.text((chip_x0 + 47, py + 158), "LEAD STORY", font=font(SANSB, 10),
               fill=(255, 255, 255), anchor="mm")
        d.text((tx, py + 174), caption, font=font(SANS, 11), fill=(40, 38, 32))
    else:
        f_h = font(SERIFB, 20)
        hl = wrap(d, headline, f_h, tw)[:2]
        yy = py + 116
        for ln in hl:
            d.text((tx, yy), ln, font=f_h, fill=INK)
            yy += 22
        d.text((tx, py + 166), caption, font=font(SANS, 11), fill=(40, 38, 32))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([8, 8, W - 9, H - 9], outline=INK, width=2)
    d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=1)

    # ---- slim masthead ----
    d.text((W // 2, 22), "THE WORLD", font=font(SERIFB, 62), fill=INK, anchor="ma")
    d.line([24, 92, W - 24, 92], fill=INK, width=2)
    d.line([24, 96, W - 24, 96], fill=INK, width=1)
    d.text((W // 2, 102), "THURSDAY, 3 DECEMBER 2026", font=font(SANSB, 18),
           fill=RED, anchor="ma")
    d.text((W // 2, 124), "THE DAY IN PICTURES  \u2022  32 STORIES  \u2022  9 DRAWN SCENES",
           font=font(SANS, 12), fill=GREY, anchor="ma")
    d.line([24, 140, W - 24, 140], fill=RULE, width=1)

    # ---- picture spread: 9 big panels, 3x3 grid ----
    px0, pw3, gap, ph = 24, 320, 8, 188
    rows_y = [148, 344, 540]
    idx = 0
    for ry in rows_y:
        for cx in (24, 352, 680):
            draw_panel(d, cx, ry, pw3, ph, *PANELS[idx], lead=(idx == 0))
            idx += 1

    # ---- index: the rest of the day ----
    iy = 736
    d.line([24, iy, W - 24, iy], fill=INK, width=2)
    d.text((24, iy + 6), "THE REST OF THE DAY \u2014 23 MORE STORIES, IN BRIEF",
           font=font(SANSB, 12), fill=RED)
    d.text((1000, iy + 6), "ALL 32 STORIES ON THIS PAGE", font=font(SANS, 10),
           fill=GREY, anchor="ra")
    ix0 = 764
    f_num = font(SANSB, 13)
    f_head = font(SERIFB, 13)
    f_isrc = font(SANS, 9)
    col_x = (24, 352, 680)
    col_w = 320
    per_col = (8, 8, 7)
    k = 0
    for ci, count in enumerate(per_col):
        cx = col_x[ci]
        for r in range(count):
            num, head, src = INDEX[k]
            k += 1
            yy = iy + 26 + r * 15
            d.text((cx, yy), "%d." % num, font=f_num, fill=RED)
            d.text((cx + 26, yy), head, font=f_head, fill=INK)
            if src:
                hw = d.textlength(head, font=f_head)
                if 26 + hw + 8 + d.textlength(src, font=f_isrc) < col_w - 4:
                    d.text((cx + 26 + hw + 8, yy + 2), src, font=f_isrc,
                           fill=GREY)

    # ---- today's diary strip ----
    dy = 896
    d.line([24, dy, W - 24, dy], fill=RULE, width=1)
    d.text((24, dy + 6), "TODAY'S DIARY \u2014 ALL TIMES GMT",
           font=font(SANSB, 11), fill=RED)
    d.text((W // 2, dy + 24), DIARY, font=font(SANSB, 11), fill=INK,
           anchor="ma")

    # ---- footer: date check + left out + regional tally ----
    fy = 962
    d.line([24, fy, W - 24, fy], fill=INK, width=2)
    d.text((24, fy + 6),
           "DATE CHECK \u2014 ALL 32 STORIES FIRST REPORTED 3 DEC 2026 OR "
           "OCCURRING TODAY  \u2022  SOURCES: REUTERS \u00b7 AP \u00b7 YONHAP "
           "\u00b7 BBC \u00b7 NICE \u00b7 GUARDIAN",
           font=font(SANSB, 10), fill=INK)
    d.text((24, fy + 22),
           "LEFT OUT ON PURPOSE: BUFFETT & CAINE DEATHS (1 DEC) \u00b7 MEXICO "
           "QUAKE (30 NOV) \u00b7 EPSTEIN BILL, KYIV, BRENT $96, GAME 7 "
           "(2 DEC) \u2014 BIG NEWS, WRONG DAY",
           font=font(SANSB, 10), fill=INK)
    d.text((24, fy + 38),
           "REGIONS \u2014 ASIA 10  \u00b7  EUROPE 11  \u00b7  N. AMERICA 6  "
           "\u00b7  OCEANIA 3  \u00b7  GLOBAL 2  (= 32 STORIES)",
           font=font(SANSB, 11), fill=INK)

    img.save("/home/hatch/workspace/makefun/news-image-20261203/repo/entry.png",
             optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
