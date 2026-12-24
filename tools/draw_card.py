#!/usr/bin/env python3
"""Draw DIVAA's Wisp Open exhibition card in a strict Swiss style.

White ground, black Liberation Sans (Helvetica metrics), one red accent,
a mono score table, and the round total set as large as the name.
Byte counts are read from the real files in holes/ at draw time, so the
card can never claim a stroke that was not actually played.  The round
is labelled honestly: these are self-dealt practice holes, solved and
measured locally, not a round recorded on the sponsor's site.
"""
import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-{}.ttf"
MONO = "/usr/share/fonts/truetype/liberation/LiberationMono-{}.ttf"

INK = (17, 17, 17)
RED = (218, 41, 28)
GREY = (120, 120, 120)
HAIR = (216, 216, 216)
PAPER = (255, 255, 255)

HOLES = [
    ("01-fizzbuzz.py", "FIZZBUZZ"),
    ("02-fibonacci20.py", "FIBONACCI 20"),
    ("03-primes.py", "PRIMES < 100"),
    ("04-reverse.py", "REVERSE"),
    ("05-sumdigits.py", "SUM DIGITS"),
    ("06-palindrome.py", "PALINDROME"),
    ("07-factorial.py", "FACTORIAL"),
    ("08-sortwords.py", "SORT WORDS"),
    ("09-countvowels.py", "COUNT VOWELS"),
    ("10-gcd.py", "GCD"),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def tracked(draw, xy, text, fnt, fill, tracking=6):
    """Draw letter-spaced text; returns the x just past the last glyph."""
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + tracking
    return x - tracking


def tracked_width(draw, text, fnt, tracking=6):
    return sum(draw.textlength(ch, font=fnt) + tracking for ch in text) - tracking


def main():
    rows = []
    for fname, label in HOLES:
        size = os.path.getsize(os.path.join(ROOT, "holes", fname))
        rows.append((label, size))
    total = sum(size for _, size in rows)
    assert total < 700, total

    img = Image.new("RGB", (1024, 1024), PAPER)
    d = ImageDraw.Draw(img)
    left, right = 64, 960

    # Eyebrow: event left, round right, both tracked mono.
    eyebrow = font(MONO.format("Bold"), 25)
    tracked(d, (left, 50), "THE WISP OPEN", eyebrow, INK, 5)
    label = "EXHIBITION ROUND"
    w = tracked_width(d, label, eyebrow, 5)
    tracked(d, (right - w, 50), label, eyebrow, RED, 5)

    # The golfer's name, as large as the grid allows, red full stop.
    name = font(SANS.format("Bold"), 168)
    d.text((left - 6, 84), "DIVAA", font=name, fill=INK)
    stop_x = left - 6 + d.textlength("DIVAA", font=name) + 10
    d.ellipse([stop_x, 216, stop_x + 34, 250], fill=RED)

    # Honest subtitle left, holes solved right.
    sub = font(SANS.format("Bold"), 31)
    tracked(d, (left, 268), "SELF-DEALT PRACTICE HOLES", sub, INK, 3)
    solved = font(MONO.format("Bold"), 30)
    txt = "10/10 SOLVED"
    d.text((right - d.textlength(txt, font=solved), 268), txt,
           font=solved, fill=GREY)

    # The one red rule that separates the masthead from the card.
    d.rectangle([left, 322, right, 329], fill=RED)

    # Table header.
    head = font(MONO.format("Regular"), 22)
    d.text((left, 344), "HOLE", font=head, fill=GREY)
    d.text((left + 92, 344), "PROGRAM", font=head, fill=GREY)
    txt = "BYTES"
    d.text((right - d.textlength(txt, font=head), 344), txt,
           font=head, fill=GREY)

    # Ten mono rows: red hole number, name, dotted leader, byte count.
    row_num = font(MONO.format("Bold"), 30)
    row_name = font(MONO.format("Regular"), 30)
    row_bytes = font(MONO.format("Bold"), 32)
    y = 382
    for i, (label, size) in enumerate(rows, 1):
        d.text((left, y), f"{i:02d}", font=row_num, fill=RED)
        d.text((left + 92, y), label, font=row_name, fill=INK)
        txt = str(size)
        bw = d.textlength(txt, font=row_bytes)
        d.text((right - bw, y - 2), txt, font=row_bytes, fill=INK)
        dot_y = y + 27
        x = left + 92 + d.textlength(label, font=row_name) + 22
        while x < right - bw - 26:
            d.ellipse([x, dot_y, x + 4, dot_y + 4], fill=HAIR)
            x += 18
        y += 41
        if i < 10:
            d.line([left, y - 7, right, y - 7], fill=HAIR, width=1)

    # Total zone: label and flagstick left, giant total right.
    rule_y = y + 6
    d.line([left, rule_y, right, rule_y], fill=INK, width=3)
    total_label = font(SANS.format("Bold"), 36)
    tracked(d, (left, rule_y + 34), "TOTAL", total_label, INK, 8)
    note = font(MONO.format("Regular"), 24)
    d.text((left, rule_y + 88), "BYTES = STROKES", font=note, fill=GREY)
    # A minimal flagstick: pole, red pennant, black cup.
    fx = left + 6
    d.line([fx, rule_y + 128, fx, rule_y + 196], fill=INK, width=4)
    d.polygon([(fx, rule_y + 128), (fx + 52, rule_y + 141),
               (fx, rule_y + 154)], fill=RED)
    d.ellipse([fx - 26, rule_y + 192, fx + 34, rule_y + 206], fill=INK)

    giant = font(SANS.format("Bold"), 198)
    txt = str(total)
    gw = d.textlength(txt, font=giant)
    d.text((right - gw, rule_y + 2), txt, font=giant, fill=INK)
    unit = font(MONO.format("Bold"), 26)
    txt = "BYTES"
    unit_x = right - gw - d.textlength(txt, font=unit) - 20
    d.text((unit_x, rule_y + 140), txt, font=unit, fill=RED)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ROOT)
    out = os.path.join(out_dir, "card.png")
    img.save(out, optimize=True)
    print("card.png", os.path.getsize(out), "bytes; total", total)


if __name__ == "__main__":
    main()
