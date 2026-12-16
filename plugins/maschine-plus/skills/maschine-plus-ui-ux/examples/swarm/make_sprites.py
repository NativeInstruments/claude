#!/usr/bin/env python3
"""Renders the pictures of the swarm screensaver: make_sprites.py <out dir> [--preview <png>]

Neon pixel art with a soft glow, each picture a vertical strip of frames (NWL `animations: N`):

  Jelly, Orb, Beetle   the three kinds of foe (original designs), 2 frames each
  Bonus                the bonus target, an amber crystal that takes one place in the formation, 2 frames
                       (it glints and its glow pulses)
  Ship                 the player's ship, 1 frame
  Saucer               the saucer that crosses the top now and then, 2 frames
  Bomb                 what the swarm drops, 2 frames
  Boom                 an explosion, 8 frames
  Shockwave            the crystal's explosion: a rainbow ring with sparks, 12 frames
  Stars-Left/-Right    a starfield scrolling down over both screens, STAR_FRAMES frames of 480 x 272

Writes sizes.json next to them: name -> [width, height, frames], which apply.py turns into the stylesheet.
Needs Pillow and numpy.
"""
import argparse
import json
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

rng = np.random.default_rng(5)
SCALE = 3            # screen pixels per art pixel
PAD = 4              # room for the glow around a sprite
STAR_FRAMES = 64
W, H, SCREEN_W = 960, 272, 480

# ---------------------------------------------------------------------------------------------------------------------
# Pixel art: X is lit; each kind has two frames

JELLY = ["""
...XXXXX...
.XXXXXXXXX.
XX..XXX..XX
XXXXXXXXXXX
.XXX.X.XXX.
.X.X.X.X.X.
X..X...X..X
.X.......X.
""", """
...XXXXX...
.XXXXXXXXX.
XX..XXX..XX
XXXXXXXXXXX
.XXX.X.XXX.
X.X.X.X.X.X
.X..X.X..X.
..X.....X..
"""]

ORB = ["""
..XXXXXXX..
.XXXXXXXXX.
XXX.....XXX
XX..XXX..XX
XXX.....XXX
.XXXXXXXXX.
.X..X.X..X.
X..X...X..X
""", """
..XXXXXXX..
.XXXXXXXXX.
XXX.....XXX
XX...XXX.XX
XXX.....XXX
.XXXXXXXXX.
..X.X.X.X..
.X..X.X..X.
"""]

BEETLE = ["""
X.........X
.X.XXXXX.X.
..XXXXXXX..
.XX.XXX.XX.
XXXXXXXXXXX
..X.X.X.X..
.X.......X.
X.........X
""", """
...........
XX.XXXXX.XX
..XXXXXXX..
.XX.XXX.XX.
XXXXXXXXXXX
.X.X.X.X.X.
X.........X
...........
"""]

SHIP = ["""
......X......
.....XXX.....
.....X.X.....
..XXXXXXXXX..
.XXXX.X.XXXX.
XXXXXXXXXXXXX
XX..XX.XX..XX
"""]

SAUCER = ["""
.....XXXXXX.....
...XXXXXXXXXX...
..XXXXXXXXXXXX..
.XX.XX.XX.XX.XX.
XXXXXXXXXXXXXXXX
..XXX..XX..XXX..
...X........X...
""", """
.....XXXXXX.....
...XXXXXXXXXX...
..XXXXXXXXXXXX..
.X.XX.XX.XX.XX..
XXXXXXXXXXXXXXXX
..XXX..XX..XXX..
....X......X....
"""]

BOMB = ["""
X..
.X.
..X
.X.
X..
.X.
..X
""", """
..X
.X.
X..
.X.
..X
.X.
X..
"""]

# The bonus target, a cut crystal. O is a facet that catches the light.
CRYSTAL = ["""
..XXXXXXX..
.XX.X.X.XX.
XXXXXXXXXXX
.XX..X..XX.
..XX.X.XX..
...XX.XX...
....XXX....
.....X.....
""", """
..XOOXXXX..
.XO.X.X.XX.
XOXXXXXXXXX
.XX..X..XX.
..XX.X.XO..
...XX.XX...
....XXX....
.....X.....
"""]

COLOURS = {
    "Bonus": (255, 185, 40),
    "Jelly": (60, 230, 255),
    "Orb": (255, 70, 200),
    "Beetle": (150, 255, 60),
    "Ship": (90, 255, 220),
    "Saucer": (255, 60, 80),
    "Bomb": (255, 170, 40),
}

def rows(art):
    return [line for line in art.strip("\n").split("\n")]


def glow(img, colour, radius=3, strength=0.75):
    """img: RGBA with the sharp pixels; returns it with a soft halo of colour under it"""
    alpha = img.getchannel("A").filter(ImageFilter.GaussianBlur(radius))
    alpha = alpha.point(lambda a: int(min(255, a * strength * 1.6)))
    halo = Image.new("RGBA", img.size, colour + (0,))
    halo.putalpha(alpha)
    halo.alpha_composite(img)
    return halo


def pixel_sprite(frames, colour):
    art = [rows(f) for f in frames]
    w = len(art[0][0]) * SCALE + 2 * PAD
    h = len(art[0]) * SCALE + 2 * PAD
    strip = Image.new("RGBA", (w, h * len(art)), (0, 0, 0, 0))
    bright = tuple(min(255, c + 70) for c in colour)
    for i, lines in enumerate(art):
        img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        for y, line in enumerate(lines):
            for x, ch in enumerate(line):
                if ch == "X":
                    x0, y0 = PAD + x * SCALE, PAD + y * SCALE
                    d.rectangle((x0, y0, x0 + SCALE - 1, y0 + SCALE - 1), fill=colour + (255,))
                    d.point((x0, y0), fill=bright + (255,))  # a highlight per pixel: a little LED look
        strip.alpha_composite(glow(img, colour), (0, i * h))
    return strip, (w, h, len(art))


def bonus():
    """The bonus target: a cut crystal in amber. Frame 2 has a glint on its facets and a stronger glow (it pulses)."""
    colour = COLOURS["Bonus"]
    art = [rows(f) for f in CRYSTAL]
    w = len(art[0][0]) * SCALE + 2 * PAD
    h = len(art[0]) * SCALE + 2 * PAD
    strip = Image.new("RGBA", (w, h * len(art)), (0, 0, 0, 0))
    for i, (lines, strength) in enumerate(zip(art, (0.45, 0.95))):
        img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        for y, line in enumerate(lines):
            for x, ch in enumerate(line):
                if ch in "XO":
                    x0, y0 = PAD + x * SCALE, PAD + y * SCALE
                    fill = (255, 250, 220) if ch == "O" else colour   # O: a facet that catches the light
                    d.rectangle((x0, y0, x0 + SCALE - 1, y0 + SCALE - 1), fill=fill + (255,))
        strip.alpha_composite(glow(img, colour, radius=3, strength=strength), (0, i * h))
    return strip, (w, h, len(art))


def boom(size=56, frames=8, palette=((255, 255, 255), (255, 230, 120), (255, 150, 40), (220, 60, 20))):
    """Square debris flying out from the middle, cooling from white to red and fading"""
    particles = [(rng.uniform(0, 2 * math.pi), rng.uniform(0.45, 1.0), int(rng.integers(2, 5))) for _ in range(26)]
    strip = Image.new("RGBA", (size, size * frames), (0, 0, 0, 0))
    c = size / 2
    for f in range(frames):
        t = (f + 1) / frames
        img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        colour = palette[min(len(palette) - 1, int(t * len(palette)))]
        fade = int(255 * (1 - t) ** 0.6)
        if f < 2:  # the flash
            r = size * (0.18 + 0.12 * f)
            d.ellipse((c - r, c - r, c + r, c + r), fill=(255, 255, 230, 220 - 80 * f))
        for angle, speed, sq in particles:
            dist = (size / 2 - 4) * speed * (1 - (1 - t) ** 2)
            x, y = c + math.cos(angle) * dist, c + math.sin(angle) * dist
            s = max(1, sq - int(t * 2))
            d.rectangle((x - s, y - s, x + s, y + s), fill=colour + (fade,))
        strip.alpha_composite(glow(img, colour, radius=2, strength=0.6), (0, f * size))
    return strip, (size, size, frames)


def shockwave(size=128, frames=12):
    """A rainbow ring that grows and thins out, with sparks in every colour"""
    strip = Image.new("RGBA", (size, size * frames), (0, 0, 0, 0))
    c = size / 2
    sparks = [(rng.uniform(0, 2 * math.pi), rng.uniform(0.3, 1.05)) for _ in range(40)]
    for f in range(frames):
        t = (f + 1) / frames
        img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        fade = 1 - t ** 1.5
        r = (size / 2 - 6) * (1 - (1 - t) ** 2.2)
        width = max(1, int(7 * (1 - t)) + 1)
        steps = 48
        for k in range(steps):  # the ring, in segments of changing hue
            hue = (k / steps + t) % 1.0
            rgb = tuple(int(255 * v) for v in hsv(hue, 0.85, 1.0))
            a0, a1 = 360 * k / steps, 360 * (k + 1) / steps + 1
            d.arc((c - r, c - r, c + r, c + r), a0, a1, fill=rgb + (int(255 * fade),), width=width)
        if f < 3:
            rr = size * (0.12 + 0.08 * f)
            d.ellipse((c - rr, c - rr, c + rr, c + rr), fill=(255, 255, 255, 230 - 60 * f))
        for i, (angle, speed) in enumerate(sparks):
            dist = r * speed
            x, y = c + math.cos(angle) * dist, c + math.sin(angle) * dist
            rgb = tuple(int(255 * v) for v in hsv((i / len(sparks) + 2 * t) % 1.0, 0.7, 1.0))
            d.rectangle((x - 1, y - 1, x + 1, y + 1), fill=rgb + (int(255 * fade),))
        strip.alpha_composite(glow(img, (255, 255, 255), radius=3, strength=0.35), (0, f * size))
    return strip, (size, size, frames)


def hsv(h, s, v):
    i = int(h * 6) % 6
    f = h * 6 - int(h * 6)
    p, q, t = v * (1 - s), v * (1 - f * s), v * (1 - (1 - f) * s)
    return [(v, t, p), (q, v, p), (p, v, t), (p, q, v), (t, p, v), (v, p, q)][i]


def stars():
    """Three layers of stars drifting down, the near ones faster and brighter; loops over STAR_FRAMES"""
    layers = [(140, 1, 0.35, 1), (70, 2, 0.6, 1), (30, 3, 0.95, 2)]  # count, cycles per loop, brightness, size
    field = []
    for count, cycles, bright, size in layers:
        for _ in range(count):
            field.append((rng.uniform(0, W), rng.uniform(0, H), cycles, bright * rng.uniform(0.6, 1.0), size,
                          rng.uniform(0, 1), rng.choice([(255, 255, 255), (180, 210, 255), (255, 230, 200)])))
    base = Image.new("RGB", (W, H), (4, 4, 12))
    # a faint glow over the ground line
    g = np.zeros((H, W, 3))
    yy = np.arange(H)[:, None]
    g[..., 2] = 30 * np.exp(-((yy - 262) / 14.0) ** 2)
    g[..., 0] = 14 * np.exp(-((yy - 262) / 14.0) ** 2)
    base = Image.fromarray(np.clip(np.asarray(base, dtype=float) + g, 0, 255).astype(np.uint8))
    strips = {side: Image.new("RGB", (SCREEN_W, H * STAR_FRAMES)) for side in ("Left", "Right")}
    for f in range(STAR_FRAMES):
        phase = f / STAR_FRAMES
        img = base.copy()
        d = ImageDraw.Draw(img)
        for x, y, cycles, bright, size, twinkle, colour in field:
            yy = int((y + phase * cycles * H) % H)
            x = int(x)
            b = bright * (0.75 + 0.25 * math.sin(2 * math.pi * (2 * phase + twinkle)))
            col = tuple(int(c * b) for c in colour)
            d.rectangle((x, yy, x + size - 1, yy + size - 1), fill=col)
            if cycles == 3:  # a short trail behind the fast ones
                d.line((x, yy - 4, x, yy - 1), fill=tuple(int(c * 0.35) for c in col))
        d.line((0, 262, W, 262), fill=(60, 90, 255))
        for side, x0 in (("Left", 0), ("Right", SCREEN_W)):
            strips[side].paste(img.crop((x0, 0, x0 + SCREEN_W, H)), (0, f * H))
    return strips


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("out", type=Path)
    parser.add_argument("--preview", type=Path)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    sizes = {}
    sprites = {
        "Jelly": pixel_sprite(JELLY, COLOURS["Jelly"]),
        "Orb": pixel_sprite(ORB, COLOURS["Orb"]),
        "Beetle": pixel_sprite(BEETLE, COLOURS["Beetle"]),
        "Ship": pixel_sprite(SHIP, COLOURS["Ship"]),
        "Saucer": pixel_sprite(SAUCER, COLOURS["Saucer"]),
        "Bomb": pixel_sprite(BOMB, COLOURS["Bomb"]),
        "Bonus": bonus(),
        "Boom": boom(),
        "ShipBoom": boom(72, 10, ((255, 255, 255), (150, 255, 240), (60, 200, 255), (40, 80, 255))),
        "Shockwave": shockwave(),
    }
    for name, (img, size) in sprites.items():
        img.save(args.out / f"{name}.png", optimize=True)
        sizes[name] = list(size)
    for side, img in stars().items():
        img.save(args.out / f"Stars-{side}.png", optimize=True)
        sizes[f"Stars-{side}"] = [SCREEN_W, H, STAR_FRAMES]
    (args.out / "sizes.json").write_text(json.dumps(sizes, indent=1))

    if args.preview:
        sheet = Image.new("RGBA", (W, 300), (4, 4, 12, 255))
        x = 10
        for name, (img, (w, h, n)) in sprites.items():
            for i in range(min(n, 6 if n > 2 else n)):
                frame = img.crop((0, i * h, w, (i + 1) * h))
                if x + w > W:
                    break
                sheet.alpha_composite(frame, (x, 10 + (i % 2) * (h + 10) if n <= 2 else 150))
                if n > 2:
                    x += w + 4
            x += w + 14 if n <= 2 else 10
        sheet.save(args.preview)

    for f in sorted(args.out.glob("*.png")):
        print(f.name, f.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
