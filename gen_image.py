"""Draw the 5 December 2026 world-news broadsheet (golden-condor-22 entry).

Pillow only, fully deterministic: fixed layout, no random values, no clock,
no network. Run: python3 gen_image.py  ->  writes entry.png (1024x1024).
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONTS = "/usr/share/fonts/truetype/dejavu"

CREAM = (250, 246, 236)
PAPER = (255, 255, 255)
INK = (24, 24, 28)
MAROON = (139, 0, 18)
DARKRED = (120, 10, 10)
GREY = (96, 96, 102)
GOLD = (196, 148, 52)
WHITE = (255, 255, 255)


def F(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def lines_for(draw, text, fnt, max_w):
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def big_flame(draw, cx, cy, s):
    """Large flame: crimson body, amber middle, pale core."""
    def shape(scale, dy):
        return [
            (cx - 0.36 * s * scale, cy + 0.42 * s * scale + dy),
            (cx - 0.42 * s * scale, cy + 0.08 * s * scale + dy),
            (cx - 0.20 * s * scale, cy - 0.24 * s * scale + dy),
            (cx, cy - 0.48 * s * scale + dy),
            (cx + 0.18 * s * scale, cy - 0.16 * s * scale + dy),
            (cx + 0.40 * s * scale, cy + 0.06 * s * scale + dy),
            (cx + 0.36 * s * scale, cy + 0.42 * s * scale + dy),
        ]
    draw.polygon(shape(1.0, 0), fill=(220, 60, 30))
    draw.polygon(shape(0.66, s * 0.10), fill=(245, 170, 40))
    draw.polygon(shape(0.36, s * 0.20), fill=(255, 236, 160))


def icon(draw, kind, cx, cy, r, color):
    """Small pictogram for a story card, drawn in the card's accent color."""
    if kind == "burst":
        pts = []
        for i in range(20):
            rr = r if i % 2 == 0 else r * 0.45
            a = math.pi * i / 10 - math.pi / 2
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        draw.polygon(pts, fill=color)
    elif kind == "bars":
        for i, bx in enumerate([cx - 30, cx - 8, cx + 14]):
            h = [22, 22, 22][i]
            draw.rectangle([bx, cy - h, bx + 16, cy + 22], fill=color)
    elif kind == "flags":
        draw.rectangle([cx - 30, cy - 20, cx + 30, cy + 20], outline=color, width=4)
        draw.line([cx - 30, cy, cx + 30, cy], fill=color, width=4)
        draw.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=color)
    elif kind == "globe":
        draw.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], outline=color, width=4)
        draw.ellipse([cx - 11, cy - 26, cx + 11, cy + 26], outline=color, width=3)
        draw.line([cx - 26, cy, cx + 26, cy], fill=color, width=3)
    elif kind == "coin":
        draw.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], outline=color, width=4)
        draw.text((cx, cy - 1), "B", font=F("DejaVuSans-Bold.ttf", 36), fill=color, anchor="mm")
    elif kind == "paw":
        draw.ellipse([cx - 13, cy + 2, cx + 13, cy + 24], fill=color)
        for ox, oy in [(-24, -12), (-9, -21), (9, -21), (24, -12)]:
            draw.ellipse([cx + ox - 6, cy + oy - 6, cx + ox + 6, cy + oy + 6], fill=color)


def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=3)

    # ---- masthead ----
    d.text((W // 2, 62), "DAILY GLOBE", font=F("DejaVuSerif-Bold.ttf", 76), fill=MAROON, anchor="mm")
    d.text((W // 2, 112), "SATURDAY, 5 DECEMBER 2026  —  THE WORLD IN ONE PAGE",
           font=F("DejaVuSans-Bold.ttf", 25), fill=INK, anchor="mm")
    d.rectangle([24, 134, W - 25, 137], fill=MAROON)
    d.rectangle([24, 141, W - 25, 143], fill=MAROON)

    # ---- lead: Sarov fire ----
    lx, ly, lw, lh = 24, 154, 976, 322
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=PAPER, outline=INK, width=3)
    # flame panel on the left
    px, py, pw, ph = lx + 12, ly + 12, 330, lh - 24
    d.rectangle([px, py, px + pw, py + ph], fill=DARKRED)
    big_flame(d, px + pw // 2, py + ph // 2 + 10, 150)
    d.ellipse([px + 36, py + ph - 74, px + 116, py + ph - 22], fill=(90, 8, 8))
    d.ellipse([px + pw - 116, py + ph - 66, px + pw - 36, py + ph - 18], fill=(90, 8, 8))
    d.text((lx + 372, ly + 30), "RUSSIA", font=F("DejaVuSans-Bold.ttf", 26), fill=MAROON)
    head = lines_for(d, "FIRE AT SAROV NUCLEAR CENTRE KILLS FIVE", F("DejaVuSans-Bold.ttf", 46), 590)
    y = ly + 66
    for line in head:
        d.text((lx + 372, y), line, font=F("DejaVuSans-Bold.ttf", 46), fill=INK)
        y += 52
    body = lines_for(d, "The blaze broke out at the closed nuclear city of Sarov; five people were killed.", F("DejaVuSans.ttf", 26), 590)
    for line in body:
        d.text((lx + 372, y + 6), line, font=F("DejaVuSans.ttf", 26), fill=GREY)
        y += 32

    # ---- three-column story grid ----
    stories = [
        ("KYIV", "Russian airstrikes kill 25 in Kyiv", "burst", (178, 34, 34)),
        ("INDIA", "Central bank holds repo rate at 6%", "bars", (34, 120, 60)),
        ("CHINA", "Kim Jong Un visits China", "flags", (160, 30, 40)),
        ("AFRICA", "UN seeks $2.8B for Horn of Africa", "globe", (24, 90, 160)),
        ("MARKETS", "Bitcoin falls below $50,000", "coin", (180, 130, 20)),
        ("WILDLIFE", "Four cheetah cubs born at Kuno, India", "paw", (16, 120, 110)),
    ]
    gx, gy = 24, 490
    cw, ch, gap = 320, 212, 8
    for i, (tag, headline, kind, color) in enumerate(stories):
        x = gx + (i % 3) * (cw + gap)
        y = gy + (i // 3) * (ch + gap)
        d.rectangle([x, y, x + cw, y + ch], fill=PAPER, outline=INK, width=2)
        icon(d, kind, x + cw // 2, y + 52, 30, color)
        d.text((x + cw // 2, y + 100), tag, font=F("DejaVuSans-Bold.ttf", 22), fill=color, anchor="mm")
        hl = lines_for(d, headline, F("DejaVuSans-Bold.ttf", 25), cw - 28)
        yy = y + 122
        for line in hl[:2]:
            d.text((x + cw // 2, yy), line, font=F("DejaVuSans-Bold.ttf", 25), fill=INK, anchor="ma")
            yy += 30

    # ---- footer ticker ----
    fy = 940
    d.rectangle([10, fy, W - 11, 1014], fill=MAROON)
    d.text((W // 2, 977),
           "ALSO: German embassy hit in Kyiv  •  Estonia closes Russia border  •  Duterte faces ICC trial",
           font=F("DejaVuSans.ttf", 20), fill=WHITE, anchor="mm")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, format="PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    build()
