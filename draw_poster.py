#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news poster (1024x1024) with PIL.

Every story below was checked against news reported on 3 December 2026
(AP, Reuters, AFP, CNN, Al Jazeera, Manila Times, DVB). Nothing is invented:
each card states only what the reporting said.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
CARD = (255, 255, 255)
INK = (26, 26, 26)
MUTED = (90, 86, 78)
LINE = (216, 210, 196)
NAVY = (22, 35, 63)
GOLD = (232, 181, 77)

BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


# (number, tag, accent, headline, summary)
STORIES = [
    (1, "USA  ·  CONGRESS", (166, 28, 28),
     "Senate passes Epstein files bill",
     "The US Senate unanimously passes a second Epstein files bill, letting "
     "victims and states sue for withheld records. It now goes to President "
     "Trump, who has not said if he will sign."),
    (2, "ASIA  ·  DIPLOMACY", (31, 78, 121),
     "Xi meets Kim in Beijing",
     "China and North Korea agree to tighten ties as Kim Jong Un makes his "
     "first state visit to China in 15 years."),
    (3, "MIDDLE EAST", (15, 118, 110),
     "US clears military aid for Syria",
     "Trump declares Syria eligible for US military aid, a further step toward "
     "normal ties with Damascus. No specific weapons are named."),
    (4, "INDIA  ·  PARLIAMENT", (107, 33, 168),
     "India votes to expand parliament",
     "The lower house passes a bill raising parliament to 850 seats, a third "
     "reserved for women. The upper house votes next."),
    (5, "USA  ·  WEATHER", (194, 65, 12),
     "Storm floods swamp California",
     "Extreme rain floods Southern California; at least one person is dead "
     "and a state of emergency is declared in Los Angeles."),
    (6, "CARIBBEAN  ·  HEALTH", (22, 101, 52),
     "Haiti opens new public hospital",
     "Haiti opens a new public hospital, a rare bright spot in its fight "
     "against gang violence."),
    (7, "THE HAGUE  ·  JUSTICE", (146, 64, 14),
     "Duterte defence speaks at the ICC",
     "Duterte's lawyers tell the Hague court the drug-war killings were not "
     "crimes against humanity."),
]

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.rectangle([0, 0, W, 148], fill=NAVY)
d.rectangle([0, 148, W, 152], fill=GOLD)
d.text((28, 16), "THE WORLD IN ONE IMAGE", font=font(BOLD, 21), fill=GOLD)
d.text((28, 44), "3 DECEMBER 2026", font=font(BOLD, 68), fill=(255, 255, 255))
d.text((28, 118), "Thursday  ·  The day's biggest stories, at a glance",
       font=font(REG, 22), fill=(205, 212, 226))

# ---------- lead story (full width) ----------
num, tag, accent, head, summ = STORIES[0]
x0, y0, x1, y1 = 16, 164, W - 16, 330
d.rectangle([x0, y0, x1, y1], fill=CARD, outline=LINE, width=1)
d.rectangle([x0, y0, x0 + 8, y1], fill=accent)
d.text((x0 + 26, y0 + 16), f"{num}  ·  {tag}", font=font(BOLD, 19), fill=accent)
d.text((x0 + 26, y0 + 44), head, font=font(BOLD, 36), fill=INK)
lines = wrap(d, summ, font(REG, 22), x1 - x0 - 52)
draw_lines(d, lines, x0 + 26, y0 + 96, font(REG, 22), MUTED, 29)

# ---------- grid: 6 cards, 2 cols x 3 rows ----------
CW, CH, GAP = 490, 202, 12
for i, (num, tag, accent, head, summ) in enumerate(STORIES[1:]):
    col, row = i % 2, i // 2
    x0 = 16 + col * (CW + GAP)
    y0 = 342 + row * (CH + GAP)
    x1, y1 = x0 + CW, y0 + CH
    d.rectangle([x0, y0, x1, y1], fill=CARD, outline=LINE, width=1)
    d.rectangle([x0, y0, x1, y0 + 6], fill=accent)
    d.text((x0 + 18, y0 + 18), f"{num}  ·  {tag}", font=font(BOLD, 17), fill=accent)
    hlines = wrap(d, head, font(BOLD, 26), CW - 36)
    y = draw_lines(d, hlines[:2], x0 + 18, y0 + 48, font(BOLD, 26), INK, 31)
    slines = wrap(d, summ, font(REG, 20), CW - 36)
    draw_lines(d, slines[:3], x0 + 18, y + 10, font(REG, 20), MUTED, 26)

# ---------- footer ----------
d.text((28, 984),
       "All stories as reported on Thursday 3 December 2026  ·  Sources: AP, Reuters, AFP, CNN, Al Jazeera",
       font=font(REG, 16), fill=MUTED)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
