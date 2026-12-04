#!/usr/bin/env python3
"""Render the 4 December 2026 front page: a 1024x1024 newspaper image.

Run: python3 render.py  -> writes entry.png next to this file.
Only Pillow + the DejaVu fonts shipped with the system are used.
Everything drawn here (layout, headlines, decks, art) is original work
for the make.fun news-image-20261204 competition.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 28
INK = (17, 17, 17)
PAPER = (253, 252, 247)
RED = (178, 28, 28)
NAVY = (23, 58, 94)
GREY = (90, 86, 78)
RULE = (180, 172, 156)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, fnt, x, y, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------------
    d.rectangle([0, 0, W, 10], fill=RED)
    mast = font(SERIF_B, 74)
    title = "THE DAILY WORLD"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, 26), title, font=mast, fill=INK)
    d.line([MARGIN, 116, W - MARGIN, 116], fill=INK, width=3)
    d.line([MARGIN, 121, W - MARGIN, 121], fill=INK, width=1)

    date_f = font(SANS_B, 30)
    date = "FRIDAY 4 DECEMBER 2026"
    dw = d.textlength(date, font=date_f)
    d.text(((W - dw) / 2, 130), date, font=date_f, fill=RED)
    tag_f = font(SERIF, 20)
    tag = "One day. The whole world.  —  The news of Friday 4 December 2026"
    tgw = d.textlength(tag, font=tag_f)
    d.text(((W - tgw) / 2, 168), tag, font=tag_f, fill=GREY)

    # ---- Lead story -----------------------------------------------------
    lead_y = 206
    lead_h = 196
    d.rectangle([MARGIN, lead_y, W - MARGIN, lead_y + lead_h], fill=(255, 255, 255))
    d.rectangle([MARGIN, lead_y, W - MARGIN, lead_y + lead_h], outline=INK, width=2)
    # left text column
    lx = MARGIN + 18
    lw = 620
    kick_f = font(SANS_B, 17)
    d.text((lx, lead_y + 12), "LEAD  •  STRAIT OF HORMUZ", font=kick_f, fill=RED)
    head_f = font(SERIF_B, 34)
    head = "Iran vows to break US blockade as tankers hit mines"
    y = lead_y + 38
    y = draw_lines(d, wrap(d, head, head_f, lw), head_f, lx, y, INK, 40)
    deck_f = font(SANS, 19)
    deck = ("Tehran pledges to force open the strait; the US Navy says it has "
            "turned back 163 ships. Brent crude tops $95 a barrel.")
    y = draw_lines(d, wrap(d, deck, deck_f, lw), deck_f, lx, y + 4, INK, 24)
    # right art: tanker on a dark sea
    ax0, ay0 = W - MARGIN - 300, lead_y + 10
    ax1, ay1 = W - MARGIN - 10, lead_y + lead_h - 10
    d.rectangle([ax0, ay0, ax1, ay1], fill=NAVY)
    # sky sun
    d.ellipse([ax1 - 52, ay0 + 10, ax1 - 16, ay0 + 46], fill=(240, 200, 90))
    # sea
    d.rectangle([ax0, ay0 + 118, ax1, ay1], fill=(13, 42, 70))
    for wx in range(ax0 + 8, ax1 - 8, 26):
        d.arc([wx, ay0 + 126, wx + 22, ay0 + 140], 0, 180, fill=(120, 170, 210), width=2)
    # tanker hull + containers
    d.polygon([(ax0 + 22, ay0 + 96), (ax0 + 268, ay0 + 96),
               (ax0 + 252, ay0 + 118), (ax0 + 38, ay0 + 118)], fill=(200, 60, 50))
    for cx, cc in [(52, (230, 180, 60)), (104, (90, 160, 110)), (156, (210, 120, 60))]:
        d.rectangle([ax0 + cx, ay0 + 66, ax0 + cx + 44, ay0 + 96], fill=cc)
    d.rectangle([ax0 + 214, ay0 + 58, ax0 + 240, ay0 + 96], fill=(220, 220, 210))
    d.line([ax0 + 227, ay0 + 44, ax0 + 227, ay0 + 58], fill=(220, 220, 210), width=4)
    # sea mine
    mx, my = ax0 + 34, ay0 + 132
    d.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=(30, 30, 30))
    for ang in range(0, 360, 45):
        import math
        x2 = mx + int(13 * math.cos(math.radians(ang)))
        y2 = my + int(13 * math.sin(math.radians(ang)))
        d.line([mx, my, x2, y2], fill=(30, 30, 30), width=2)
    cap_f = font(SANS_B, 13)
    d.text((ax0 + 6, ay1 - 18), "THE STRAIT OF HORMUZ", font=cap_f, fill=(255, 255, 255))

    # ---- Story cards ----------------------------------------------------
    cards = [
        ("UKRAINE", (178, 28, 28),
         "Kyiv hit for a third straight day",
         "Russian strike on a shopping centre kills 4. Estonia shuts its "
         "border with Russia over sabotage plots."),
        ("ASIA", (23, 58, 94),
         "Kim ends state visit to China",
         "Kim Jong Un meets Xi Jinping in Beijing. Trump and Xi to meet at "
         "the G20 on 14–15 December."),
        ("TECHNOLOGY", (0, 110, 110),
         "Nvidia chief grilled in US Senate",
         "Jensen Huang faces senators over China chip sales. Warren says he "
         "lied to Congress and should be prosecuted."),
        ("JUSTICE", (110, 60, 130),
         "Ressa testifies at Duterte trial",
         "Nobel laureate gives evidence at The Hague in the ex-president's "
         "crimes-against-humanity case."),
        ("INDIA", (180, 110, 0),
         "Parliament passes women's quota bills",
         "Rajya Sabha backs the 132nd Amendment and delimitation bills, "
         "177 votes to 65."),
        ("CLIMATE", (30, 130, 60),
         "Strongest El Niño on record",
         "UN weather agency: the El Niño will peak in December or January "
         "and last into March 2027."),
        ("AFRICA", (140, 80, 20),
         "UAE quits Sudan peace group",
         "Abu Dhabi leaves the Quad on Sudan. UN seeks $2.8bn to fight "
         "hunger in the Horn of Africa."),
        ("SPORT", (40, 40, 160),
         "Gukesh draws Game 7 in Geneva",
         "World chess title fight stays level. Newcastle beat Man Utd 2–1; "
         "Bad Bunny tops Spotify Wrapped."),
    ]

    grid_y = lead_y + lead_h + 14
    grid_h = 968 - grid_y
    cols, rows = 2, 4
    gap = 12
    cw = (W - 2 * MARGIN - (cols - 1) * gap) // cols
    ch = (grid_h - (rows - 1) * gap) // rows
    kicker_f = font(SANS_B, 15)
    chead_f = font(SERIF_B, 23)
    cdeck_f = font(SANS, 15)
    for i, (kicker, color, headline, deck) in enumerate(cards):
        r, c = divmod(i, cols)
        x0 = MARGIN + c * (cw + gap)
        y0 = grid_y + r * (ch + gap)
        d.rectangle([x0, y0, x0 + cw, y0 + ch], fill=(255, 255, 255))
        d.rectangle([x0, y0, x0 + cw, y0 + ch], outline=RULE, width=1)
        d.rectangle([x0, y0, x0 + cw, y0 + 4], fill=color)
        tx = x0 + 12
        tw_ = cw - 24
        d.text((tx, y0 + 12), kicker, font=kicker_f, fill=color)
        y = y0 + 34
        y = draw_lines(d, wrap(d, headline, chead_f, tw_), chead_f, tx, y, INK, 27)
        y = draw_lines(d, wrap(d, deck, cdeck_f, tw_), cdeck_f, tx, y + 4, (60, 58, 52), 19)

    # ---- Footer ticker --------------------------------------------------
    fy = 982
    d.line([MARGIN, fy - 8, W - MARGIN, fy - 8], fill=INK, width=2)
    tick_f = font(SANS_B, 15)
    ticker = ("ALSO TODAY:  Turkey quake M5.5 in Çorum  •  Billionaires' wealth "
              "hits a record near $20tn  •  Nepal flood toll 5,366")
    d.text((MARGIN, fy), ticker, font=tick_f, fill=INK)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
