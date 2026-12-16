#!/usr/bin/env python3
"""Recolours a controller's skin: writes the changed stylesheets and pictures as a Custom overlay.

  recolor.py <Built-in dir> <Custom dir> [--root Maschine/HW/MaschineMH1071/MaschineMH1071Styles.txt]
             [--dark R,G,B] [--light R,G,B]

Every colour and every picture pixel is mapped by brightness onto the ramp from --dark (black in the built-in
skin) to --light (white); alpha is kept. The defaults give a green LCD: a light panel with dark ink, so the dark
built-in skin comes out inverted. Only the stylesheets the root imports, and the pictures those name, are written.
Needs Pillow and numpy (python3 -m venv venv && venv/bin/pip install pillow numpy).
"""
import argparse, re
from pathlib import Path
import numpy as np
from PIL import Image

parser = argparse.ArgumentParser()
parser.add_argument("src", type=Path)
parser.add_argument("dst", type=Path)
parser.add_argument("--root", default="Maschine/HW/MaschineMH1071/MaschineMH1071Styles.txt")
parser.add_argument("--dark", default="155,188,15", help="colour that black becomes")
parser.add_argument("--light", default="15,56,15", help="colour that white becomes")
args = parser.parse_args()
DARK = np.array([float(v) for v in args.dark.split(",")])
LIGHT = np.array([float(v) for v in args.light.split(",")])


def ramp(r, g, b):
    return DARK + (LIGHT - DARK) * ((0.299 * r + 0.587 * g + 0.114 * b) / 255.0)


def rgb_sub(match):
    parts = [p.strip() for p in match.group(2).split(",")]
    try:
        colour = [str(int(round(v))) for v in ramp(*[float(p) for p in parts[:3]])]
    except (ValueError, TypeError):
        return match.group(0)
    return f"{match.group(1)}({', '.join(colour + parts[3:])})"


def hex_sub(match):
    h = match.group(1)
    return "#%02X%02X%02X" % tuple(int(round(v)) for v in ramp(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)))


sheets, todo, pictures = [], [args.root], set()
while todo:
    name = todo.pop()
    path = args.src / "stylesheets" / name
    if name in sheets or not path.exists():
        continue
    sheets.append(name)
    text = path.read_text(errors="surrogateescape")
    todo += re.findall(r'@import\s+url\("([^"]+)"\)', text)
    pictures |= set(re.findall(r'url\("([^"]+\.png)"\)', text))
    out = re.sub(r"\b(rgba?)\s*\(([^)]*)\)", rgb_sub, text)
    out = re.sub(r"#([0-9a-fA-F]{6})\b", hex_sub, out)
    if out != text:
        target = args.dst / "stylesheets" / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(out, errors="surrogateescape")

written = 0
for name in sorted(pictures):
    path = args.src / "pictures" / name
    if not path.exists():
        continue
    pixels = np.asarray(Image.open(path).convert("RGBA")).astype(float)
    lum = (0.299 * pixels[..., 0] + 0.587 * pixels[..., 1] + 0.114 * pixels[..., 2]) / 255.0
    rgb = DARK + (LIGHT - DARK) * lum[..., None]
    target = args.dst / "pictures" / name
    target.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(np.dstack([rgb, pixels[..., 3]]).round().astype(np.uint8), "RGBA").save(target, optimize=True)
    written += 1
print(f"{len(sheets)} stylesheets read, {written} pictures written to {args.dst}")
