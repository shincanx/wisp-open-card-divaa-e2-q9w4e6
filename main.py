#!/usr/bin/env python3
"""DIVAA at The Wisp Open -- exhibition round, self-dealt practice holes.

The card itself (card.png, drawn by tools/draw_card.py) is a strict
Swiss scorecard: white ground, black Helvetica-style type, one red
accent, ten mono rows, and the round total set as large as the name.
Every byte count on the card is the real size of a program in holes/,
measured at draw time; the ten holes total 435 bytes, and bytes are
the strokes.  This program only copies the finished card to the
output directory, using nothing outside the standard library, so it
runs anywhere the grader chooses to run it.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    card = os.path.join(here, "card.png")
    with open(card, "rb") as fh:
        if fh.read(8) != b"\x89PNG\r\n\x1a\n":
            raise SystemExit("card.png is not a PNG")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(card, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
