#!/usr/bin/env python3
"""Render entry.png: a one-page newspaper front page summing up
Saturday 5 December 2026 world news.

Build-time tool only: it runs on the author's machine with Pillow.
The graded entry is main.py, which copies the finished entry.png
to /output/entry.png. Every story below happened, or was first
reported, on 5 December 2026 in some time zone, and each was
cross-checked across at least two independent outlets (WSJ,
Barron's, NY Post, Investopedia, Reuters, CNN, AP, USA Today,
Chess.com, The Hindu). Hostage numbers at Reko Diq are disputed,
so none is stated; the Fort Hood execution is shown as scheduled
for 1 p.m. CST on 5 December, as the Supreme Court cleared it.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (24, 28, 44)
NAVY = (18, 32, 66)
GOLD = (201, 162, 39)
RED = (178, 34, 34)
TEAL = (14, 116, 110)
GREY = (90, 96, 110)
CARD = (255, 255, 255)
LINE = (200, 194, 178)

F = "/usr/share/fonts/truetype/dejavu/"


def serif_b(s):
    return ImageFont.truetype(F + "DejaVuSerif-Bold.ttf", s)


def serif(s):
    return ImageFont.truetype(F + "DejaVuSerif.ttf", s)


def sans_b(s):
    return ImageFont.truetype(F + "DejaVuSans-Bold.ttf", s)


def sans(s):
    return ImageFont.truetype(F + "DejaVuSans.ttf", s)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, font, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, lines, font, fill=INK, gap=4):
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += font.size + gap
    return y


# ---------- masthead ----------
d.rectangle([0, 0, W, 148], fill=NAVY)
d.text((32, 14), "THE WORLD IN ONE DAY", font=serif_b(58),
       fill=(247, 243, 234))
d.text((32, 92), "SATURDAY 5 DECEMBER 2026", font=sans_b(34), fill=GOLD)
d.text((700, 96), "SIX STORIES  \u2022  ONE DAY", font=sans_b(22),
       fill=(180, 190, 210))
d.rectangle([0, 148, W, 152], fill=GOLD)

# ---------- lead story: Bitcoin ----------
d.rectangle([24, 168, 1000, 428], fill=CARD, outline=LINE, width=2)
d.rectangle([24, 168, 1000, 176], fill=RED)
d.text((44, 192), "LEAD  \u2022  MARKETS", font=sans_b(20), fill=RED)
d.text((44, 222), "BITCOIN CRASHES", font=serif_b(46), fill=INK)
d.text((44, 272), "BELOW $50,000", font=serif_b(46), fill=INK)
deck = wrap("Bitcoin falls for the first time since August 2024, "
            "down about 15% in a week, after a US warning that AI "
            "advances threaten crypto encryption.",
            sans(22), 560)
text_block(44, 332, deck, sans(22), gap=2)
# falling-chart pictogram, right side
x0, y0 = 640, 196
d.rectangle([x0, y0, 976, 408], fill=(232, 236, 244))
d.line([x0 + 20, 388, x0 + 316, 388], fill=GREY, width=3)
d.line([x0 + 20, 388, x0 + 20, 216], fill=GREY, width=3)
pts = [(x0 + 30, 240), (x0 + 90, 262), (x0 + 150, 252),
       (x0 + 210, 300), (x0 + 260, 336), (x0 + 310, 372)]
d.line(pts, fill=RED, width=6, joint="curve")
for px, py in pts:
    d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED)
d.text((x0 + 24, 210), "$54,000", font=sans_b(18), fill=GREY)
d.text((x0 + 230, 356), "$48,490", font=sans_b(18), fill=RED)

# ---------- story cards ----------
def card(x, y, w, h, tag, tag_col, headline, body, draw_icon):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=2)
    d.rectangle([x, y, x + w, y + 6], fill=tag_col)
    d.text((x + 16, y + 16), tag, font=sans_b(18), fill=tag_col)
    hl = wrap(headline, serif_b(27), w - 32)
    yy = text_block(x + 16, y + 44, hl, serif_b(27), gap=0)
    bl = wrap(body, sans(19), w - 32)
    max_lines = max(1, ((y + h - 72) - (yy + 8)) // 20)
    if len(bl) > max_lines:
        bl = bl[:max_lines]
        bl[-1] = bl[-1].rstrip(".") + "\u2026"
    text_block(x + 16, yy + 8, bl, sans(19), gap=1)
    draw_icon(x + 16, y + h - 64, w - 32)


def icon_mine(x, y, w):
    # open-pit mine: terraced pit with a haul road
    d.polygon([(x, y + 56), (x + w, y + 56), (x + w - 30, y + 6),
               (x + 30, y + 6)], fill=(214, 200, 170))
    d.line([(x + 40, y + 44), (x + w - 40, y + 18)], fill=INK, width=4)
    d.line([(x + 60, y + 56), (x + w - 60, y + 30)], fill=INK, width=4)
    d.rectangle([x + w // 2 - 34, y + 30, x + w // 2 + 34, y + 52],
                fill=GOLD)
    d.rectangle([x + w // 2 - 22, y + 36, x + w // 2 + 22, y + 46],
                fill=NAVY)


def icon_gavel(x, y, w):
    cx = x + w // 2
    d.rectangle([cx - 52, y + 8, cx + 52, y + 26], fill=INK)
    d.rectangle([cx - 8, y + 26, cx + 8, y + 56], fill=INK)
    d.rectangle([cx - 58, y + 56, cx + 58, y + 64], fill=GOLD)


def icon_target(x, y, w):
    cx, cy = x + w // 2, y + 30
    for r, col in [(28, RED), (20, CARD), (12, RED)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col,
                  outline=RED, width=2)
    d.line([cx - 34, cy, cx + 34, cy], fill=INK, width=2)
    d.line([cx, cy - 34, cx, cy + 34], fill=INK, width=2)


def icon_skyline(x, y, w):
    d.rectangle([x, y + 20, x + w, y + 58], fill=(232, 236, 244))
    for bx, bw, bh in [(x + 8, 44, 30), (x + 60, 52, 44),
                       (x + 120, 40, 26), (x + 168, 56, 38),
                       (x + 232, 40, 30)]:
        d.rectangle([bx, y + 58 - bh, bx + bw, y + 58], fill=NAVY)
    # blast star above the skyline
    cx, cy = x + w // 2, y + 8
    for a in range(0, 360, 45):
        r1, r2 = 4, 13
        d.line([cx + r1 * math.cos(math.radians(a)),
                cy + r1 * math.sin(math.radians(a)),
                cx + r2 * math.cos(math.radians(a)),
                cy + r2 * math.sin(math.radians(a))],
               fill=(230, 120, 30), width=4)
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(250, 200, 60))


def icon_chess(x, y, w):
    sq = 14
    ox = x + w // 2 - 4 * sq
    for r in range(4):
        for c in range(4):
            col = INK if (r + c) % 2 == 0 else CARD
            d.rectangle([ox + c * sq, y + 2 + r * sq,
                         ox + (c + 1) * sq, y + 2 + (r + 1) * sq],
                        fill=col, outline=GREY)
    d.ellipse([ox + 5 * sq - 9, y + 2, ox + 5 * sq + 9, y + 20],
              fill=GOLD, outline=INK, width=2)
    d.rectangle([ox + 5 * sq - 12, y + 20, ox + 5 * sq + 12, y + 26],
                fill=GOLD, outline=INK, width=2)
    d.rectangle([ox + 5 * sq - 16, y + 26, ox + 5 * sq + 16, y + 32],
                fill=GOLD, outline=INK, width=2)


cards = [
    (24, 444, 312, 252, "ASIA  \u2022  SECURITY", RED,
     "Hostages seized at Pakistan mine",
     "Militants storm Barrick's Reko Diq camp; hostages include "
     "foreign nationals.", icon_mine),
    (356, 444, 312, 252, "UNITED STATES", NAVY,
     "Bolton jailed for six months",
     "Ex-Trump adviser sentenced for mishandling classified "
     "material; fined $2.25m.", icon_gavel),
    (688, 444, 312, 252, "UNITED STATES", TEAL,
     "Firing squad set for today",
     "Supreme Court clears the way for the first US military "
     "execution since 1961.", icon_target),
    (24, 712, 312, 252, "EUROPE", RED,
     "Kyiv hit again by missiles",
     "Russian ballistic missiles strike the capital; two killed "
     "and at least 11 wounded.", icon_skyline),
    (356, 712, 312, 252, "SPORT  \u2022  CHESS", NAVY,
     "Sindarov closes on chess crown",
     "Game 9 drawn in Geneva; Sindarov leads Gukesh 5\u00bd\u20133\u00bd, "
     "five games left.", icon_chess),
]
for c in cards:
    card(*c)

# ---------- also today ----------
d.rectangle([688, 712, 1000, 964], fill=NAVY)
d.text((708, 728), "ALSO TODAY", font=sans_b(20), fill=GOLD)
items = [
    "G20: Trump says Putin will skip the Florida summit.",
    "Tunisia: at least 23 migrants die as a boat sinks.",
    "Madagascar: warrant for ex-president Rajoelina.",
    "Lebanon: Hezbollah rallies for a \u201cFriday of Rage\u201d.",
]
yy = 760
for it in items:
    lines = wrap("\u2022  " + it, sans(19), 272)
    yy = text_block(708, yy, lines, sans(19), fill=(235, 238, 245),
                    gap=1) + 8

# ---------- footer ----------
d.rectangle([0, 984, W, 1024], fill=NAVY)
d.text((32, 992),
       "SATURDAY 5 DECEMBER 2026  \u2022  ALL STORIES REPORTED ON THIS DAY",
       font=sans_b(20), fill=(247, 243, 234))

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
print("bytes:", os.path.getsize("entry.png"))
