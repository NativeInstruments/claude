#!/usr/bin/env python3
"""Renders the fireplace pictures: make_frames.py <out dir> [--frames N] [--preview <png>]

A modern linear fireplace over both displays (960 x 272, the left and right screen side by side): a black firebox,
a long burner with a bed of dark stones, and a row of flames drawn in a few flat colour bands (deep red, orange,
amber, pale core) with smooth edges, which light the stones and the back of the firebox a little. The flames loop
seamlessly over N frames: every noise octave scrolls upwards by a whole number of its periods during the loop.

Writes Fireplace-Left.png and Fireplace-Right.png, each a vertical strip of N frames of 480 x 272 (NWL
`animations: N`). Needs Pillow and numpy.
"""
import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 960, 272
SCREEN_W = 480
BURNER_X0, BURNER_X1 = 110, 850   # where the flames stand
BURNER_Y = 214                    # foot of the flames
BED_Y0, BED_Y1 = 208, 236         # the stones
rng = np.random.default_rng(11)

BACKGROUND = np.array([10, 9, 9], dtype=float)

# colour bands from the outside in: (heat threshold, RGB)
BANDS = [
    (0.10, (92, 18, 6)),
    (0.28, (196, 52, 10)),
    (0.47, (255, 112, 20)),
    (0.63, (255, 172, 48)),
    (0.79, (255, 232, 168)),
]
EDGE = 0.035  # width of the soft edge between bands, in heat


# ---------------------------------------------------------------------------------------------------------------------
# Noise that is periodic in y: value noise on a grid that wraps vertically

class Octave:
    def __init__(self, cells_x, cells_y, cycles):
        self.gx, self.gy, self.cycles = cells_x, cells_y, cycles
        self.grid = rng.random((cells_y, cells_x + 1))

    def sample(self, fx, fy, phase):
        """fx, fy in [0, 1) over the picture; phase in [0, 1) over the loop"""
        x = fx * self.gx
        y = (fy * self.gy + phase * self.cycles * self.gy) % self.gy
        x0 = np.clip(np.floor(x).astype(int), 0, self.gx - 1)
        y0 = np.floor(y).astype(int) % self.gy
        y1 = (y0 + 1) % self.gy
        tx = x - x0
        ty = y - np.floor(y)
        tx = tx * tx * (3 - 2 * tx)
        ty = ty * ty * (3 - 2 * ty)
        g = self.grid
        a = g[y0, x0] * (1 - tx) + g[y0, x0 + 1] * tx
        b = g[y1, x0] * (1 - tx) + g[y1, x0 + 1] * tx
        return a * (1 - ty) + b * ty


def fbm(octaves, fx, fy, phase):
    total, norm, amp = 0.0, 0.0, 1.0
    for octave in octaves:
        total = total + amp * octave.sample(fx, fy, phase)
        norm += amp
        amp *= 0.5
    return total / norm


FLAME = [Octave(48, 3, 2), Octave(96, 6, 3)]  # irregular edges


def smoothstep(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)


# ---------------------------------------------------------------------------------------------------------------------
# The static scene: the bed of stones

def stones():
    """RGBA picture of the bed of stones and a mask of their upper edges (where the fire lights them)"""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rim = Image.new("L", (W, H), 0)
    d, dr = ImageDraw.Draw(layer), ImageDraw.Draw(rim)
    # two rows, the back one higher; stones only along the burner and a little beyond
    for row, (y_mid, size) in enumerate(((BED_Y0 + 9, 15), (BED_Y0 + 19, 17))):
        x = BURNER_X0 - 40 + row * 9
        while x < BURNER_X1 + 40:
            w = int(size * rng.uniform(1.1, 1.8))
            h = int(size * rng.uniform(0.75, 1.0))
            y = y_mid + int(rng.integers(-2, 3))
            grey = int(rng.integers(26, 44))
            box = (x, y - h // 2, x + w, y + h // 2)
            d.ellipse(box, fill=(grey, grey - 2, grey - 3, 255))
            dr.arc(box, 200, 340, fill=255, width=2)
            x += w - int(rng.integers(2, 6))
    # the burner sits in a black slot: a thin edge in front of the stones
    d.rectangle((0, BED_Y1, W, H), fill=(14, 13, 13, 255))
    d.line((0, BED_Y1, W, BED_Y1), fill=(34, 32, 31, 255), width=1)
    return layer, np.asarray(rim.filter(ImageFilter.GaussianBlur(0.7)), dtype=float) / 255


# ---------------------------------------------------------------------------------------------------------------------
# One frame

# The tongues: evenly spaced along the burner, each with its own height, sway and timing. Every periodic motion
# runs a whole number of cycles per loop.
TONGUE_SPACING = 34
TONGUES = []
for x in np.arange(BURNER_X0 + 14, BURNER_X1 - 10, TONGUE_SPACING):
    centre = 1 - min(abs(x - 240), abs(x - 720)) / 240            # taller in the middle of each screen
    ends = min(1.0, (x - BURNER_X0) / 90, (BURNER_X1 - x) / 90)    # shorter at the ends of the burner
    TONGUES.append(dict(
        x=x + rng.uniform(-5, 5),
        height=(85 + 60 * centre + rng.uniform(-15, 15)) * (0.45 + 0.55 * max(0.0, ends)),
        width=rng.uniform(22, 30),
        beat=int(rng.integers(1, 4)), beat_phase=rng.uniform(0, 1),
        sway=int(rng.integers(1, 3)), sway_phase=rng.uniform(0, 1), sway_size=rng.uniform(4, 9),
    ))


def flame_heat(phase):
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    n = fbm(FLAME, np.clip(xx / W, 0, 0.999), yy / H, phase)
    above = BURNER_Y - yy
    heat = np.zeros((H, W))
    for t in TONGUES:
        height = t["height"] * (0.78 + 0.22 * np.sin(2 * np.pi * (t["beat"] * phase + t["beat_phase"])))
        rel = np.clip(above / height, 0, 1)
        # the tip sways more than the foot and bends a little
        cx = t["x"] + t["sway_size"] * rel ** 1.4 * np.sin(2 * np.pi * (t["sway"] * phase + t["sway_phase"]) + 2.5 * rel)
        half = t["width"] * (1 - rel) ** 0.55 * (0.85 + 0.3 * n)
        inner = np.clip(1 - np.abs(xx - cx) / np.maximum(half, 1e-3), 0, 1)
        h = inner ** 0.55 * (1 - rel) ** 0.4 * (above >= 0)
        heat = 1 - (1 - heat) * (1 - 0.9 * h)  # overlapping tongues merge into one body
    # a continuous ribbon along the burner, fading into the stones
    burner = smoothstep(BURNER_X0, BURNER_X0 + 30, xx) * smoothstep(BURNER_X1, BURNER_X1 - 30, xx)
    heat = np.maximum(heat, burner * np.clip(1 - np.abs(above - 2) / 9, 0, 1) * 0.95)
    img = Image.fromarray((np.clip(heat, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.0))
    return np.asarray(img, dtype=float) / 255


def frame(phase, stone_layer, rims):
    heat = flame_heat(phase)
    intensity = heat.mean() / 0.06

    yy, xx = np.mgrid[0:H, 0:W]
    # a faint warm glow on the back of the firebox
    glow = np.exp(-(((yy - 150) / 120.0) ** 2)) * smoothstep(BURNER_X0 - 80, BURNER_X0 + 60, xx) \
        * smoothstep(BURNER_X1 + 80, BURNER_X1 - 60, xx)
    scene = BACKGROUND + np.array([34, 10, 2])[None, None, :] * (glow * min(1.2, intensity))[..., None]

    # flames in flat bands with soft edges
    for threshold, colour in BANDS:
        a = smoothstep(threshold - EDGE, threshold + EDGE, heat)[..., None]
        scene = scene * (1 - a) + np.array(colour)[None, None, :] * a

    # stones in front, their tops lit by the flames
    out = Image.fromarray(np.clip(scene, 0, 255).astype(np.uint8)).convert("RGBA")
    out.alpha_composite(stone_layer)
    out = np.asarray(out.convert("RGB"), dtype=float)
    light = Image.fromarray((heat * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10))
    light = np.asarray(light, dtype=float) / 255
    out += rims[..., None] * np.array([255, 120, 40])[None, None, :] * np.clip(light * 2.2, 0, 0.9)[..., None]
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("out", type=Path)
    parser.add_argument("--frames", type=int, default=40)
    parser.add_argument("--preview", type=Path, help="also write a contact sheet of a few frames")
    args = parser.parse_args()

    stone_layer, rims = stones()
    frames = [frame(i / args.frames, stone_layer, rims) for i in range(args.frames)]

    args.out.mkdir(parents=True, exist_ok=True)
    for side, x in (("Left", 0), ("Right", SCREEN_W)):
        strip = Image.new("RGB", (SCREEN_W, H * args.frames))
        for i, f in enumerate(frames):
            strip.paste(f.crop((x, 0, x + SCREEN_W, H)), (0, i * H))
        strip.save(args.out / f"Fireplace-{side}.png", optimize=True)

    if args.preview:
        picks = frames[:: max(1, args.frames // 4)][:4]
        sheet = Image.new("RGB", (W, H * len(picks)))
        for i, f in enumerate(picks):
            sheet.paste(f, (0, i * H))
        sheet.save(args.preview)

    for side in ("Left", "Right"):
        p = args.out / f"Fireplace-{side}.png"
        print(p, p.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
