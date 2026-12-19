#!/usr/bin/env python3
"""Make an Instagram carousel (1080x1350 PNGs) for a Prep Library entry.

Usage:
    python3 tools/instagram.py spec.json OUT_DIR

spec.json:
{
  "eyebrow": "GS II · Polity",
  "title": "Fundamental Rights",
  "subtitle": "Articles 12 to 35, revision notes",
  "color": "#1c7ed6",                      # the subject colour from config.json
  "url": "https://.../notes/<id>/",
  "slides": [
     {"heading": "Article 12: what is the State", "points": ["...", "..."]},
     {"heading": "...", "rows": [["Equality", "14 to 18"], ...], "note": "optional footnote"}
  ]
}
Writes 01.png ... NN.png (cover, content slides, closing slide).
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
NAVY, NAVY2 = (11, 31, 75), (19, 48, 110)
PAPER, INK, SOFT = (246, 247, 251), (23, 32, 46), (88, 100, 119)
SAFFRON, MARGIN, RULE = (255, 138, 0), (255, 107, 61), (214, 220, 228)
HERE = os.path.dirname(os.path.abspath(__file__))
F = lambda name, size: ImageFont.truetype(os.path.join(HERE, "fonts", name), size)
SERIF, SERIF_I = "CrimsonText-SemiBold.ttf", "CrimsonText-SemiBoldItalic.ttf"
SANS, SANS_SB, SANS_B = "Inter-Regular.otf", "Inter-SemiBold.otf", "Inter-Bold.otf"
LEFT = 130  # text starts right of the margin rule


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def base(dark):
    img = Image.new("RGB", (W, H), NAVY if dark else PAPER)
    d = ImageDraw.Draw(img)
    if dark:  # vertical gradient + soft saffron glow, top right
        for y in range(H):
            t = y / H
            d.line([(0, y), (W, y)], fill=tuple(int(NAVY[i] + (NAVY2[i] - NAVY[i]) * t) for i in range(3)))
        glow = Image.new("RGB", (W, H), SAFFRON)
        mask = Image.new("L", (W, H), 0)
        md = ImageDraw.Draw(mask)
        for r in range(520, 0, -8):
            md.ellipse([W - 120 - r, 60 - r, W - 120 + r, 60 + r], fill=int(70 * (1 - r / 520)))
        img = Image.composite(glow, img, mask)
        d = ImageDraw.Draw(img)
    line = (255, 255, 255, 18) if dark else RULE
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    for y in range(96, H, 48):  # ruled answer-sheet lines
        od.line([(0, y), (W, y)], fill=line if dark else RULE + (150,), width=1)
    img = Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
    d = ImageDraw.Draw(img)
    d.rectangle([92, 0, 95, H], fill=SAFFRON if dark else MARGIN)  # the red margin
    return img, d


def footer(d, dark, n, total):
    col = (195, 207, 240) if dark else SOFT
    d.text((LEFT, H - 92), "Prep Library", font=F(SERIF, 38), fill=(255, 255, 255) if dark else INK)
    d.text((W - 70, H - 84), f"{n}/{total}", font=F(SANS_SB, 26), fill=col, anchor="ra")


def cover(spec, total):
    img, d = base(True)
    d.text((LEFT, 170), spec["eyebrow"].upper(), font=F(SANS_B, 30), fill=SAFFRON)
    y = 240
    for line in wrap(d, spec["title"], F(SERIF, 128), W - LEFT - 80):
        d.text((LEFT, y), line, font=F(SERIF, 128), fill=(255, 255, 255))
        y += 132
    y += 10
    for line in wrap(d, spec.get("subtitle", ""), F(SERIF_I, 64), W - LEFT - 80):
        d.text((LEFT, y), line, font=F(SERIF_I, 64), fill=SAFFRON)
        y += 72
    y += 60
    d.text((LEFT, y), "INSIDE", font=F(SANS_B, 28), fill=(195, 207, 240))
    y += 52
    for i, sl in enumerate(spec["slides"], 1):
        short = sl.get("short") or sl["heading"]
        d.text((LEFT, y), "%02d" % i, font=F(SANS_B, 34), fill=SAFFRON)
        d.text((LEFT + 70, y), short, font=F(SANS_SB, 38), fill=(255, 255, 255))
        y += 60
    d.rounded_rectangle([LEFT, H - 260, LEFT + 330, H - 186], radius=37, fill=SAFFRON)
    d.text((LEFT + 165, H - 223), "Swipe for notes  →", font=F(SANS_B, 28), fill=(26, 16, 0), anchor="mm")
    footer(d, True, 1, total)
    return img


def content(slide, color, n, total):
    img, d = base(False)
    d.rectangle([0, 0, W, 14], fill=color)
    d.text((LEFT, 96), f"{n - 1:02d}", font=F(SANS_B, 30), fill=color)
    y = 150
    for line in wrap(d, slide["heading"], F(SERIF, 84), W - LEFT - 70):
        d.text((LEFT, y), line, font=F(SERIF, 84), fill=INK)
        y += 90
    d.rectangle([LEFT, y + 14, LEFT + 120, y + 19], fill=color)
    y += 66
    body = F(SANS, 44)
    if "rows" in slide:
        fa, fb = F(SANS_SB, 44), F(SANS_B, 44)
        for a, b in slide["rows"]:
            if d.textlength(a, font=fa) + d.textlength(b, font=fb) + 40 > W - 80 - LEFT:
                d.text((LEFT, y), a, font=fa, fill=INK)  # too wide for one line: value below
                y += 58
                d.text((LEFT, y), b, font=fb, fill=color)
            else:
                d.text((LEFT, y), a, font=fa, fill=INK)
                d.text((W - 80, y), b, font=fb, fill=color, anchor="ra")
            y += 64
            d.line([(LEFT, y), (W - 80, y)], fill=RULE, width=2)
            y += 28
    for p in slide.get("points", []):
        lines = wrap(d, p, body, W - LEFT - 120)
        d.ellipse([LEFT, y + 19, LEFT + 16, y + 35], fill=color)
        for line in lines:
            d.text((LEFT + 44, y), line, font=body, fill=INK)
            y += 60
        y += 28
    if slide.get("note"):
        y += 10
        lines = wrap(d, slide["note"], F(SERIF_I, 46), W - LEFT - 130)
        box_h = len(lines) * 54 + 48
        d.rectangle([LEFT, y, W - 80, y + box_h], fill=(255, 240, 222))
        d.rectangle([LEFT, y, LEFT + 6, y + box_h], fill=SAFFRON)
        yy = y + 22
        for line in lines:
            d.text((LEFT + 30, yy), line, font=F(SERIF_I, 46), fill=INK)
            yy += 54
        y += box_h
    if y > H - 130:
        raise SystemExit(f"slide {n} is too long ({y}px): shorten it")
    footer(d, False, n, total)
    return img


def closing(spec, total):
    img, d = base(True)
    d.text((LEFT, 200), "FREE FULL NOTES", font=F(SANS_B, 30), fill=SAFFRON)
    y = 260
    for line in ["Read the complete", "notes, download", "the PDF, and leave", "a review."]:
        d.text((LEFT, y), line, font=F(SERIF, 88), fill=(255, 255, 255))
        y += 96
    y += 40
    d.rounded_rectangle([LEFT, y, W - 80, y + 120], radius=18, fill=(255, 255, 255))
    d.text((LEFT + 36, y + 24), "Link in bio", font=F(SANS_B, 34), fill=NAVY)
    d.text((LEFT + 36, y + 70), "dsvega899-dotcom.github.io/prep-library", font=F(SANS, 28), fill=SOFT)
    y += 190
    for t in ["Save this post for revision", "Share it with your study group"]:
        d.text((LEFT, y), "→  " + t, font=F(SANS_SB, 36), fill=(195, 207, 240))
        y += 60
    footer(d, True, total, total)
    return img


def main(spec_path, out):
    with open(spec_path, encoding="utf-8") as f:
        spec = json.load(f)
    os.makedirs(out, exist_ok=True)
    color = hexrgb(spec.get("color", "#1c4fd6"))
    total = len(spec["slides"]) + 2
    imgs = [cover(spec, total)] + [content(s, color, i + 2, total) for i, s in enumerate(spec["slides"])] + [closing(spec, total)]
    for i, im in enumerate(imgs, 1):
        im.save(os.path.join(out, "%02d.png" % i))
    print("wrote %d slides to %s" % (len(imgs), out))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
