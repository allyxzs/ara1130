#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Draws the real dark UI in miniature: amber/graphite spine hero with
region labels, reminder pills + timer, KPI cards and region bars.
The GIF pulses a highlight down the vertebrae and fills the timer bar.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
AMBER = (251, 191, 36)
AMBER2 = (245, 158, 11)
ORANGE = (251, 146, 60)
CREAM = (255, 247, 230)
MUTED = (214, 201, 168)
REGIONS = [("NECK", 92.9, AMBER, 4), ("SHOULDERS", 92.9, AMBER, 3),
           ("BACK", 85.7, AMBER, 5), ("HIPS", 64.3, ORANGE, 3)]


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    path = "/usr/share/fonts/truetype/dejavu/" + name
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (18, 14, 9))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)],
               fill=(18 + int(14 * y / H), 14 + int(8 * y / H), 9 + int(4 * y / H)))
    d.ellipse([-220, -260, 380, 300], fill=AMBER2 + (52,))
    d.ellipse([860, 460, 1400, 940], fill=(120, 80, 20, 46))
    # top pills
    d.rounded_rectangle([48, 34, 520, 90], 28, fill=(255, 255, 255, 16),
                        outline=AMBER + (80,))
    d.text((74, 48), "ARA 1130 · Posture Companion", font=font(25, True), fill=CREAM)
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 34, x + 60, 90], 28,
                            fill=AMBER if i == 0 else (255, 255, 255, 20))
        d.text((x + 15, 50), lab, font=font(20, True),
               fill=(69, 26, 3) if i == 0 else (253, 230, 138))
    d.text((52, 112), "Your spine today · break reminders",
           font=font(30, True), fill=CREAM)
    # spine hero panel
    d.rounded_rectangle([48, 168, 430, 702], 32, fill=(255, 255, 255, 14),
                        outline=AMBER + (70,), width=2)
    total_verts = sum(n for *_x, n in REGIONS)
    highlight = int(t * total_verts) % total_verts
    y, vi = 196, 0
    for label, pct, color, n in REGIONS:
        start_y = y
        for i in range(n):
            h = 19 if label == "NECK" else 23
            w = 86 - abs(i - (n - 1) / 2) * 8
            cx = 165 + math.sin((y + i * 30) / 80) * 16
            glow = 255 if vi == highlight else int(140 + pct)
            d.rounded_rectangle([cx - w / 2, y, cx + w / 2, y + h], 10,
                                fill=color + (glow,),
                                outline=(255, 255, 255, 230) if vi == highlight else None,
                                width=3 if vi == highlight else 1)
            d.ellipse([cx - 6, y + h / 2 - 6, cx + 6, y + h / 2 + 6],
                      fill=(41, 37, 36, 255))
            y += h + 6
            vi += 1
        mid = (start_y + y - 6) / 2
        d.text((252, mid - 24), label, font=font(19, True), fill=CREAM)
        d.text((252, mid + 2), f"{pct:.1f}%", font=font(22, True), fill=color)
        y += 12
    # KPI cards
    cards = [("ADHERENCE", "87.2%"), ("STREAK", "12 days"),
             ("DISCOMFORT", "3.86/10"), ("CARE SCORE", "81.4")]
    for i, (lab, val) in enumerate(cards):
        x = 462 + (i % 2) * 350
        yy = 168 + (i // 2) * 128
        d.rounded_rectangle([x, yy, x + 330, yy + 110], 26,
                            fill=(255, 255, 255, 15), outline=AMBER + (60,))
        d.text((x + 26, yy + 16), lab, font=font(18, True), fill=AMBER)
        d.text((x + 26, yy + 44), val, font=font(40, True), fill=CREAM)
    # reminder pills + timer
    d.rounded_rectangle([462, 428, 1152, 702], 32, fill=(255, 255, 255, 14),
                        outline=AMBER + (70,), width=2)
    d.text((492, 450), "BREAK REMINDERS · suggested every 40 min",
           font=font(20, True), fill=AMBER)
    for i, m in enumerate([25, 30, 40, 50]):
        x = 492 + i * 128
        on = m == 40
        d.rounded_rectangle([x, 492, x + 112, 546], 27,
                            fill=AMBER if on else (255, 255, 255, 22),
                            outline=AMBER + (160,) if on else None, width=3)
        d.text((x + 24, 506), f"{m} min", font=font(21, True),
               fill=(69, 26, 3) if on else (253, 230, 138))
    remaining = 40 * 60 - int(t * 40 * 60)
    d.text((492, 566), f"{remaining // 60:02d}:{remaining % 60:02d}",
           font=font(64, True), fill=CREAM)
    d.rounded_rectangle([760, 600, 1122, 624], 12, fill=(255, 255, 255, 34))
    d.rounded_rectangle([760, 600, 760 + 362 * t, 624], 12, fill=AMBER)
    d.text((760, 640), "stand · walk · roll shoulders",
           font=font(20, True), fill=MUTED)
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.35).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
