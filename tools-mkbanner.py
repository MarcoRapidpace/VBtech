#!/usr/bin/env python3
"""
Build email artwork to the house sizes, from the 2x Figma exports.

The standard, so every email looks the same and nothing is soft:

    hero   1200 x 480   (2.5:1)   full-width, straight under the logo
    band   1200 x 400   (3:1)     inside a card, above offer copy
    tile    800 x 450   (16:9)    half-width card, two side by side

Rules this script enforces, so they cannot drift:

  1. Source must be at least 2x the widest place the image is shown.
     The email body is 600px, so a hero needs 1200px. Never upscale: if the
     source is smaller than the target the script refuses.
  2. The Figma `promo+casino` frames are half empty by design, because the
     site lays its own headline over the left half. Crop that away. The
     script finds the artwork by walking in from the left until the pixels
     stop matching the flat background, so no hand-measured offsets.
  3. Crop, never pad. Too wide for the target, trim the left and keep the
     subject where the artist put it. Too tall, trim top and bottom evenly.
     Padding puts flat colour back in and that is what looked empty.
  4. No baked headline and no baked button. The email has its own, in live
     text, and two of each reads as a mistake. The frames carry none, which
     is why they are the source rather than the 1200x244 site banners.
  5. The background is left as the artist's. Put the image on a card of the
     same colour or you get a seam.

Usage:
    python3 tools-mkbanner.py hero casinovibes/fruit-party-cv-promo-plus-casino.jpg img/heroes/cv-fruit-party.jpg
    python3 tools-mkbanner.py band arcanebet/fruit-party-ab-promo-plus-casino.jpg img/bands/ab-fruit-party.jpg
"""
import sys, os
from PIL import Image
import numpy as np

SIZES = {"hero": (1200, 480), "band": (1200, 400), "tile": (800, 450)}
ROOT = os.path.dirname(os.path.abspath(__file__))
SRCDIR = os.path.join(ROOT, "assets", "figma-exports")

# How far a pixel has to be from the flat background before it counts as art.
# Summed over R, G and B, so 30 is about 10 levels on each channel: enough to
# ignore JPEG mush in the flat area, low enough to catch a pale glow.
THRESHOLD = 30


def content_box(im):
    a = np.asarray(im.convert("RGB")).astype(int)
    bg = a[5, 5]
    d = np.abs(a - bg).sum(axis=2)
    cols = np.where(d.max(axis=0) > THRESHOLD)[0]
    rows = np.where(d.max(axis=1) > THRESHOLD)[0]
    if not len(cols) or not len(rows):
        raise SystemExit("no artwork found: the frame looks blank")
    return int(cols.min()), int(rows.min()), int(cols.max()) + 1, int(rows.max()) + 1, tuple(bg)


def build(kind, src, out):
    tw, th = SIZES[kind]
    im = Image.open(src)
    x0, y0, x1, y1, bg = content_box(im)
    w, h = x1 - x0, y1 - y0
    if w < tw:
        raise SystemExit("source artwork is only %dpx wide, under the %dpx this size needs: "
                         "find a bigger export rather than upscaling" % (w, tw))
    target = tw / th
    if w / h > target:
        new_w = int(round(h * target))
        trim = w - new_w
        if trim <= 0.10 * w:
            # Only a sliver to lose. Take it off the right, where this art
            # already bleeds off the frame. Taking it off the left slices
            # into the first thing the eye lands on and reads as a mistake,
            # which is how the Fruit Party band went wrong.
            x1 = x0 + new_w
        else:
            # A real chunk to lose: it is the left that is padding, so trim
            # there and leave the subject where the artist put it.
            x0 = x1 - new_w
    else:
        # Too tall for the target, so there is height to give away and, often,
        # room to slide sideways as well. Two corrections, in this order.
        a = np.asarray(im.convert("RGB")).astype(int)
        def weight(x_lo, x_hi, y_lo, y_hi, axis):
            d = np.abs(a[y_lo:y_hi, x_lo:x_hi] - np.array(bg)).sum(axis=2)
            return d.sum(axis=axis)

        # 1. Sideways. Filling the frame is not the same as looking centred:
        #    the Arcanebet Fruit Party art puts its weight well right of the
        #    middle, leaving flat teal down the left. Slide onto the artwork's
        #    own centre of mass, as far as the content box allows, and only
        #    while the window still beats the target width so centring never
        #    costs sharpness.
        col = weight(x0, x1, y0, y1, 0)
        cx = x0 + int(round((col * np.arange(w)).sum() / max(col.sum(), 1)))
        widest = 2 * min(cx - x0, x1 - cx)
        if tw <= widest < w and int(round(widest / target)) <= h:
            print("      centred on the artwork, %dpx off the middle"
                  % abs(cx - (x0 + x1) // 2))
            x0, x1 = cx - widest // 2, cx + widest // 2
            w = x1 - x0

        # 2. Up and down, and here the rule is anchor low, not centre. These
        #    frames stand the game logo along the bottom edge and float loose
        #    fruit and sparks along the top. A centred trim takes a bite out
        #    of the logo, which is the one part a player reads: it cut "PARTY"
        #    in half on this very band. Losing the top of a glow costs nothing.
        new_h = int(round(w / target))
        y0 = y1 - new_h

    crop = im.crop((x0, y0, x1, y1)).convert("RGB")
    crop = crop.resize((tw, th), Image.LANCZOS)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    crop.save(out, quality=88, optimize=True, progressive=True)
    print("%-5s %4dx%-4d  bg %-16s  %s" % (kind, tw, th, "#%02X%02X%02X" % bg, out))


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in SIZES:
        raise SystemExit(__doc__)
    kind, src, out = sys.argv[1:]
    if not os.path.isabs(src) and not os.path.exists(src):
        src = os.path.join(SRCDIR, src)
    build(kind, src, os.path.join(ROOT, out) if not os.path.isabs(out) else out)
