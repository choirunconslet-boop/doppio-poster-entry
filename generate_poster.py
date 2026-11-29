#!/usr/bin/env python3
"""Generate poster.png for the Doppio make.fun bounty entry.

Original design, drawn from scratch with PIL primitives.
The official Doppio logo is rendered faithfully from the SVG geometry in
RULES.txt (same circles, colours, positions, Outfit 700 wordmark) with the
dark-background colour swap the rules require (#3B2C56 -> #F3EEE9).
Poster: 1080x1080 PNG.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1080
OUT = "/home/hatch/workspace/makefun/doppio-poster-01/poster.png"

# Palette
BG_TOP = (46, 27, 69)       # deep purple
BG_BOT = (24, 14, 44)       # darker purple
CREAM = (243, 238, 233)     # #F3EEE9
DARK = (59, 44, 86)         # #3B2C56
ORANGE = (240, 102, 74)     # #F0664A
PEACH = (244, 164, 126)     # #F4A47E
LILAC = (178, 156, 214)
MUTED = (196, 182, 220)

OUTFIT = "/tmp/Outfit-Bold.ttf"
DEJAVU_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size, weight=700):
    f = ImageFont.truetype(path, size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def outfit(size, weight=700):
    try:
        return font(OUTFIT, size, weight)
    except Exception:
        return ImageFont.truetype(DEJAVU_B, size)


def dejavu(size, bold=True):
    return ImageFont.truetype(DEJAVU_B if bold else DEJAVU, size)


def rounded(draw, box, radius, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


# ---------- background: vertical gradient + soft deco circles ----------
img = Image.new("RGB", (W, H), BG_TOP)
px = img.load()
for y in range(H):
    t = y / (H - 1)
    r = int(BG_TOP[0] + (BG_BOT[0] - BG_TOP[0]) * t)
    g = int(BG_TOP[1] + (BG_BOT[1] - BG_TOP[1]) * t)
    b = int(BG_TOP[2] + (BG_BOT[2] - BG_TOP[2]) * t)
    for x in range(W):
        px[x, y] = (r, g, b)
draw = ImageDraw.Draw(img, "RGBA")

# soft translucent deco circles
draw.ellipse([820, -140, 1220, 260], fill=(240, 102, 74, 34))
draw.ellipse([880, -80, 1120, 160], fill=(244, 164, 126, 40))
draw.ellipse([-180, 880, 220, 1280], fill=(178, 156, 214, 36))
draw.ellipse([-80, 60, 130, 270], fill=(178, 156, 214, 26))


# ---------- official Doppio logo, faithful to the supplied SVG ----------
# viewBox 0 0 330 100, dark-background swap: #3B2C56 -> #F3EEE9
def render_logo(scale=3):
    lw, lh = 330 * scale, 100 * scale
    logo = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    ld = ImageDraw.Draw(logo)
    # dark circle
    ld.ellipse([(42 - 26) * scale, (46 - 26) * scale,
                (42 + 26) * scale, (46 + 26) * scale], fill=CREAM + (255,))
    # orange circle, split: peach only where it overlaps the dark circle,
    # orange only where it does not (intersection mask = multiply of both)
    from PIL import ImageChops
    m_cream = Image.new("L", (lw, lh), 0)
    ImageDraw.Draw(m_cream).ellipse(
        [(42 - 26) * scale, (46 - 26) * scale,
         (42 + 26) * scale, (46 + 26) * scale], fill=255)
    m_orange = Image.new("L", (lw, lh), 0)
    ImageDraw.Draw(m_orange).ellipse(
        [(62 - 22) * scale, (58 - 22) * scale,
         (62 + 22) * scale, (58 + 22) * scale], fill=255)
    inter = ImageChops.multiply(m_cream, m_orange)
    orange_only = ImageChops.subtract(m_orange, m_cream)
    peach_layer = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    ImageDraw.Draw(peach_layer).ellipse(
        [(62 - 22) * scale, (58 - 22) * scale,
         (62 + 22) * scale, (58 + 22) * scale], fill=PEACH + (255,))
    orange_layer = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    ImageDraw.Draw(orange_layer).ellipse(
        [(62 - 22) * scale, (58 - 22) * scale,
         (62 + 22) * scale, (58 + 22) * scale], fill=ORANGE + (255,))
    logo.paste(peach_layer, (0, 0), inter)
    logo.paste(orange_layer, (0, 0), orange_only)
    # wordmark: "Dop" cream + "p" orange + "io" cream, Outfit 700, size 50
    f = outfit(50 * scale, 700)
    x = 100 * scale
    y = 68 * scale  # SVG baseline
    for text, color in (("Dop", CREAM), ("p", ORANGE), ("io", CREAM)):
        ld.text((x, y), text, font=f, fill=color + (255,), anchor="ls")
        x += ld.textlength(text, font=f)
    return logo


logo = render_logo(3)
logo_w = 700
logo_h = int(logo_w * logo.height / logo.width)
logo = logo.resize((logo_w, logo_h), Image.LANCZOS)
img.paste(logo, ((W - logo_w) // 2, 78), logo)

# ---------- headline ----------
y = 330
draw.text((W // 2, y), "AI note taker", font=outfit(96, 700),
          fill=CREAM, anchor="ma")
y += 108
draw.text((W // 2, y), "in 60+ languages", font=outfit(96, 700),
          fill=ORANGE, anchor="ma")
y += 118
draw.text((W // 2, y), "Meetings, classes & calls — transcribed",
          font=outfit(34, 500), fill=MUTED, anchor="ma")
y += 46
draw.text((W // 2, y), "& summarised, even mid-sentence.",
          font=outfit(34, 500), fill=MUTED, anchor="ma")

# ---------- notebook card ----------
card = [84, 648, 996, 908]
rounded(draw, card, 28, fill=CREAM)
# card header strip
draw.rounded_rectangle([84, 648, 996, 700], radius=28, fill=DARK)
draw.rectangle([84, 674, 996, 700], fill=DARK)
draw.text((116, 674), "Meeting notes  •  Today", font=outfit(26, 700),
          fill=CREAM, anchor="lm")
# red/amber/green dots
for i, c in enumerate(((240, 102, 74), (244, 164, 126), (120, 200, 140))):
    draw.ellipse([908 + i * 26, 664, 924 + i * 26, 680], fill=c)

# note lines with checkmarks
notes = [
    ("Summary ready right after the call", True),
    ("Action items, with speaker labels", True),
    ("Ask Doppio — timestamped answers", True),
]
ny = 714
for text, _ in notes:
    cx, cy = 116, ny + 12
    draw.ellipse([cx, cy, cx + 24, cy + 24], outline=ORANGE, width=3)
    draw.line([cx + 5, cy + 12, cx + 10, cy + 18, cx + 19, cy + 6],
              fill=ORANGE, width=3)
    draw.text((152, ny), text, font=outfit(27, 600), fill=DARK, anchor="la")
    ny += 40

# transcription wave bars at the card bottom (clear of the note lines)
wave_y = 892
bars = [10, 18, 26, 15, 28, 20, 12, 26, 17, 22, 11, 27, 18, 13, 24, 16, 28, 20, 12, 25]
bx = 116
for i, hgt in enumerate(bars):
    col = ORANGE if i % 4 == 1 else (DARK if i % 4 == 3 else PEACH)
    draw.rounded_rectangle([bx, wave_y - hgt, bx + 12, wave_y],
                           radius=6, fill=col)
    bx += 22

# ---------- bottom badges + CTA ----------
by = 946
# pill: No bot joins
pill1 = "No bot joins"
f_pill = outfit(30, 700)
w1 = draw.textlength(pill1, font=f_pill) + 44
x0 = (W - (w1 + 24 + draw.textlength("Audio not kept", font=f_pill) + 44)) // 2
rounded(draw, [x0, by, x0 + w1, by + 52], 26, outline=ORANGE, width=3)
draw.text((x0 + w1 // 2, by + 26), pill1, font=f_pill, fill=ORANGE, anchor="mm")
pill2 = "Audio not kept"
w2 = draw.textlength(pill2, font=f_pill) + 44
x1 = x0 + w1 + 24
rounded(draw, [x1, by, x1 + w2, by + 52], 26, outline=PEACH, width=3)
draw.text((x1 + w2 // 2, by + 26), pill2, font=f_pill, fill=PEACH, anchor="mm")

draw.text((W // 2, 1022), "Try free: heydoppio.com  •  2 hrs a month, no card",
          font=outfit(30, 600), fill=CREAM, anchor="ma")

img.save(OUT, "PNG")
print("saved", OUT, img.size)
