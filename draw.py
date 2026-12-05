#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news broadsheet (1024x1024 PNG).

All facts were researched from news sources on 5 December 2026 and are
baked into this file; the program makes no network calls. Run it to
(re)generate entry.png in this directory.
"""
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (17, 17, 17)
RED = (163, 18, 18)
BLUE = (28, 77, 122)
SEA = (178, 205, 224)
LAND = (214, 196, 158)
GREY = (90, 90, 90)
RULE = (60, 60, 60)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap using real pixel widths."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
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


def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def hrule(draw, x0, x1, y, width=2, color=RULE):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def story(draw, x, y, w, kicker, headline, body, head_size=23,
          body_size=16, head_leading=27, body_leading=18):
    """A kicker + headline + body block. Returns y below the block."""
    if kicker:
        kf = font(SANS_B, 13)
        draw.text((x, y), kicker, font=kf, fill=RED)
        y += 17
    hf = font(SERIF_B, head_size)
    y = para(draw, x, y, headline, hf, w, head_leading)
    y += 3
    bf = font(SERIF, body_size)
    y = para(draw, x, y, body, bf, w, body_leading)
    return y


def draw_globe(draw, cx, cy, r):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=2)
    draw.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=INK, width=1)
    draw.line([(cx - r, cy), (cx + r, cy)], fill=INK, width=1)
    draw.arc([cx - r, cy - r // 2, cx + r, cy + r // 2], 0, 360, fill=INK, width=1)


def draw_hormuz_map(draw, x, y, w, h):
    """Stylised Gulf map: land above and below, sea between, jet and marker."""
    draw.rectangle([x, y, x + w, y + h], fill=SEA, outline=INK, width=2)
    # Iran (top land) and Arabia (bottom land), leaving the strait gap.
    draw.polygon([(x, y), (x + w, y), (x + w, y + 52),
                  (x + w * 0.62, y + 78), (x + w * 0.30, y + 60),
                  (x, y + 74)], fill=LAND)
    draw.polygon([(x, y + h), (x + w, y + h), (x + w, y + h - 48),
                  (x + w * 0.66, y + h - 78), (x + w * 0.34, y + h - 62),
                  (x, y + h - 44)], fill=LAND)
    lab = font(SANS_B, 12)
    draw.text((x + 8, y + 6), "IRAN", font=lab, fill=INK)
    draw.text((x + 8, y + h - 20), "ARABIA", font=lab, fill=INK)
    # Strait label along the gap.
    draw.text((x + w * 0.16, y + h // 2 - 26), "STRAIT OF", font=lab, fill=BLUE)
    draw.text((x + w * 0.16, y + h // 2 - 12), "HORMUZ", font=lab, fill=BLUE)
    # Jet silhouette (simple side profile) flying over the strait.
    jx, jy = x + w * 0.60, y + h // 2 + 30
    draw.polygon([(jx - 34, jy), (jx - 8, jy - 7), (jx + 26, jy - 3),
                  (jx + 34, jy), (jx + 26, jy + 3), (jx - 8, jy + 7)],
                 fill=INK)
    draw.polygon([(jx - 12, jy - 5), (jx - 2, jy - 16), (jx + 4, jy - 5)],
                 fill=INK)
    # Red dashed circle marking where the jet went down.
    mx, my, mr = x + w * 0.78, y + h // 2 + 8, 13
    for a in range(0, 360, 24):
        import math
        x1 = mx + mr * math.cos(math.radians(a))
        y1 = my + mr * math.sin(math.radians(a))
        x2 = mx + mr * math.cos(math.radians(a + 12))
        y2 = my + mr * math.sin(math.radians(a + 12))
        draw.line([(x1, y1), (x2, y2)], fill=RED, width=2)
    draw.text((mx - 5, my - 7), "X", font=font(SANS_B, 13), fill=RED)


def draw_bitcoin_chart(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(255, 255, 255),
                   outline=INK, width=1)
    pts = [(x + 6, y + 10), (x + 22, y + 16), (x + 38, y + 14),
           (x + 54, y + 26), (x + 70, y + 30), (x + 86, y + 44),
           (x + w - 6, y + h - 8)]
    draw.line(pts, fill=RED, width=2)
    draw.text((x + 4, y + h - 16), "$50k", font=font(SANS_B, 11), fill=RED)


def draw_chessboard(draw, x, y, sq=11):
    for r in range(4):
        for c in range(4):
            fill = INK if (r + c) % 2 == 0 else (255, 255, 255)
            draw.rectangle([x + c * sq, y + r * sq,
                            x + (c + 1) * sq, y + (r + 1) * sq],
                           fill=fill, outline=INK, width=1)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 30                      # side margin
    X1 = W - M                  # right edge

    # ---- Masthead -------------------------------------------------------
    draw_globe(d, M + 26, 58, 24)
    mast = font(SERIF_B, 62)
    title = "THE DAILY GLOBE"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2 + 14, 24), title, font=mast, fill=INK)
    hrule(d, M, X1, 104, 3)
    # Dateline bar.
    d.text((M, 114), "No. 339", font=font(SANS, 13), fill=GREY)
    date = "SATURDAY, 5 DECEMBER 2026"
    df = font(SANS_B, 20)
    dw = d.textlength(date, font=df)
    d.text(((W - dw) / 2, 112), date, font=df, fill=INK)
    soil = "WORLD SOIL DAY"
    sw = d.textlength(soil, font=font(SANS, 13))
    d.text((X1 - sw, 114), soil, font=font(SANS, 13), fill=GREY)
    hrule(d, M, X1, 142, 3)

    # ---- Lead story -----------------------------------------------------
    y = 156
    d.text((M, y), "THE IRAN WAR  •  NINTH MONTH",
           font=font(SANS_B, 14), fill=RED)
    y += 22
    y = para(d, M, y, "U.S. F-16 GOES DOWN OVER THE STRAIT OF HORMUZ",
             font(SERIF_B, 30), 620, 34)
    y += 2
    y = para(d, M, y, "Pilot rescued at sea; Trump says he is in \u201cgreat shape\u201d",
             font(SERIF, 18), 620, 22)
    y += 8
    lead_body = ("An American F-16 fighter jet went down near the Strait of "
                 "Hormuz on Friday and its pilot was rescued, the Pentagon "
                 "said. President Donald Trump said the pilot was in "
                 "\u201cgreat shape\u201d. U.S. officials suspect Iranian forces "
                 "brought the jet down, but the cause has not been confirmed.")
    y = para(d, M, y, lead_body, font(SERIF, 16), 620, 20)
    # Map panel at the right of the lead.
    draw_hormuz_map(d, 690, 178, 274, 130)
    cap = ("The jet went down near the strait; "
           "the pilot was rescued.")
    para(d, 690, 314, cap, font(SANS, 12), 274, 16, color=GREY)
    y = max(y, 352)

    # ---- Row: Iran / Papua ----------------------------------------------
    hrule(d, M, X1, y, 2)
    y += 8
    col_w = (W - 2 * M - 24) // 2
    y_iran = story(d, M, y, col_w,
                   "DIPLOMACY",
                   "Iran says it is ready for talks with the U.S.",
                   "President Masoud Pezeshkian said on Friday that Iran is "
                   "ready for dialogue and insists on a peaceful resolution "
                   "with the United States, while asserting its right to "
                   "self-defence.")
    y_papua = story(d, M + col_w + 24, y, col_w,
                    "INDONESIA",
                    "Papua unrest death toll reaches 62",
                    "At least 62 people have been killed in unrest across "
                    "Indonesia\u2019s Papua region since 1 December, police "
                    "said on Friday. Sixty-nine were injured and more than "
                    "11,000 displaced.")
    y = max(y_iran, y_papua) + 4

    # ---- Row: Fort Hood / Bitcoin ---------------------------------------
    hrule(d, M, X1, y, 2)
    y += 8
    y_hood = story(d, M, y, col_w,
                   "UNITED STATES",
                   "Firing squad set for Fort Hood killer today",
                   "The U.S. Supreme Court cleared the way for the Army to "
                   "execute Nidal Hasan \u2014 who killed 13 people at Fort "
                   "Hood in 2009 \u2014 by firing squad at 1 p.m. today in "
                   "Texas, the military\u2019s first such execution since the "
                   "Second World War.")
    y_btc = story(d, M + col_w + 24, y, col_w - 108,
                  "MARKETS",
                  "Bitcoin slides below $50,000",
                  "Bitcoin fell below $50,000 as crypto derivatives "
                  "liquidations topped $2.8 billion in 24 hours and market "
                  "fear hit a record low.")
    draw_bitcoin_chart(d, X1 - 96, y + 30, 96, 62)
    y = max(y_hood, y_btc) + 4

    # ---- Row: RBI / King Charles ----------------------------------------
    hrule(d, M, X1, y, 2)
    y += 8
    y_rbi = story(d, M, y, col_w,
                  "ECONOMY",
                  "India\u2019s central bank lifts rates to 6%",
                  "The Reserve Bank of India raised its key repo rate by 50 "
                  "basis points to 6% on Friday \u2014 double the expected "
                  "move \u2014 after inflation climbed to 6.09%, above its "
                  "tolerance band.")
    y_ai = story(d, M + col_w + 24, y, col_w,
                 "TECHNOLOGY",
                 "King Charles sets out AI safety principles",
                 "King Charles III and technology leaders unveiled a set of "
                 "principles to address the potential existential risks "
                 "posed by artificial intelligence.")
    y = max(y_rbi, y_ai) + 4

    # ---- In brief --------------------------------------------------------
    hrule(d, M, X1, y, 2)
    y += 8
    d.text((M, y), "IN BRIEF", font=font(SANS_B, 14), fill=RED)
    y += 20
    briefs = [
        ("CHESS", "Game 9 of the World Championship ended in a draw on "
         "Friday; Sindarov leads Gukesh 5\u00bd\u20133\u00bd. Today is a rest day."),
        ("LEBANON", "A grenade attack injured three soldiers amid Hezbollah "
         "protests, officials said."),
        ("GAZA", "Heavy winter rains flooded displacement camps, worsening "
         "conditions for displaced families."),
        ("AID", "The UN appealed for $2.8 billion to tackle hunger and famine "
         "risk in the Horn of Africa."),
        ("TECH", "Tesla\u2019s Full Self-Driving launched in China as a Level 2 "
         "driver-assistance system."),
    ]
    bf = font(SERIF, 14)
    lf = font(SANS_B, 13)
    for tag, text in briefs:
        tw = d.textlength(tag + "  ", font=lf)
        d.text((M, y), tag, font=lf, fill=RED)
        y = para(d, M + tw, y, text, bf, X1 - M - tw, 17)
        y += 2

    # ---- Footer ----------------------------------------------------------
    hrule(d, M, X1, H - 34, 2)
    foot = ("All stories as reported on Saturday, 5 December 2026. "
            "Sources: Reuters, BBC, The Hindu, USA Today, Al Jazeera, "
            "Korea Times.")
    d.text((M, H - 26), foot, font=font(SANS, 11), fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} ({os.path.getsize(out)} bytes)")


if __name__ == "__main__":
    main()
