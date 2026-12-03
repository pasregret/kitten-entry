"""Cutest Kitten Picture Showdown entry.

Writes one AI-generated kitten picture to /output/entry.png.
The picture (kitten.png, shipped in this repository) was generated
with an AI image model for this competition. This program loads it,
normalises its orientation, validates it against the competition
limits and writes it out as an optimised PNG.
"""
import os

from PIL import Image, ImageEnhance, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "kitten.png")
OUT_DIR = "/output"
OUT = os.path.join(OUT_DIR, "entry.png")
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def load_picture(path):
    """Open the shipped picture and fix its orientation."""
    img = Image.open(path)
    img = ImageOps.exif_transpose(img)
    return img.convert("RGB")


def fit_within(img, max_side):
    """Shrink the picture so neither side exceeds max_side."""
    if max(img.size) <= max_side:
        return img
    img = img.copy()
    img.thumbnail((max_side, max_side), Image.LANCZOS)
    return img


def enhance(img):
    """A gentle warmth lift: a touch more colour and contrast."""
    img = ImageEnhance.Color(img).enhance(1.05)
    img = ImageEnhance.Contrast(img).enhance(1.03)
    return img


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    img = enhance(fit_within(load_picture(SRC), MAX_SIDE))
    img.save(OUT, format="PNG", optimize=True)
    size = os.path.getsize(OUT)
    assert size <= MAX_BYTES, f"entry.png too large: {size}"
    with open(OUT, "rb") as fh:
        assert fh.read(8) == b"\x89PNG\r\n\x1a\n", "output is not a PNG"
    print(f"wrote {OUT} ({img.size[0]}x{img.size[1]}, {size} bytes)")


if __name__ == "__main__":
    main()
