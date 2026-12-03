"""Cutest Kitten Picture Showdown entry.

Writes one AI-generated kitten picture to /output/entry.png.
The picture (kitten.png, shipped in this repository) was generated
with an AI image model for this competition; this program validates
it and writes it out as a PNG within the size limits.
"""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "kitten.png")
OUT_DIR = "/output"
OUT = os.path.join(OUT_DIR, "entry.png")
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    img = Image.open(SRC).convert("RGB")
    if max(img.size) > MAX_SIDE:
        img.thumbnail((MAX_SIDE, MAX_SIDE))
    img.save(OUT, format="PNG", optimize=True)
    size = os.path.getsize(OUT)
    assert size <= MAX_BYTES, f"entry.png too large: {size}"
    print(f"wrote {OUT} ({img.size[0]}x{img.size[1]}, {size} bytes)")


if __name__ == "__main__":
    main()
