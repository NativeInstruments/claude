#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 inMusic NI GmbH

"""Draws the pictures of the PANEL page for Zacken and Spur: for each plug-in a background per display
(480 x 237, the display below the 35 px head row), and the knob picture strips of FRAMES frames.

    python3 panel_design.py [pictures]

The pictures go to the folder `pictures` next to this script unless another one is named; make_overlay.py copies
them from there. The drawings are in this file: the knobs, the textures, the wordmarks of Zacken and Spur, and the
alphabet of the legends.

Needs rsvg-convert (librsvg 2.50 or later) and magick (ImageMagick 7) on the PATH. The drawings contain no text
elements: wordmarks and legends are paths, so the result does not depend on the fonts of the computer.

The background holds everything that does not move: plate, wordmark, legends, scale marks, knob shadows and the
windows behind the value texts. A strip holds the knob cap with its pointer at FRAMES angles over 270 degrees,
frame 0 at the top of the picture. The positions here (COLS, KNOB_Y, WIN_Y) are the ones PanelPage.lua uses.
"""
import math
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE / "pictures"
WORK = OUT / "work"


# The drawing parts shared by both panels: scale marks, legends, screws, the knob gradients and textures, the trim.

# Eleven scale marks over 270 degrees, as dashes on a circle of radius 12.6 (knob radius 10).
TICK_R = 12.6
PERIOD = 1.5 * math.pi * TICK_R / 10
TICKS = " ".join([f"0.5 {PERIOD - 0.5:.3f}"] * 10) + " 0.5 999"
TICK_START = 135 - math.degrees(0.25 / TICK_R)


def label(word, x, y, cap, ink, opacity=1):
    return (f'  <use href="#label-{word}" transform="translate({x} {y}) scale({cap / 7:.4f})" '
            f'color="{ink}" opacity="{opacity}"/>')


def screw(x, y, slot):
    return (f'  <g transform="translate({x} {y})"><circle r="2.1" fill="#000" fill-opacity=".35"/>'
            f'<circle r="1.7" fill="url(#steel)"/>'
            f'<path d="M-1.4 0H1.4" stroke="#1a1816" stroke-width=".55" transform="rotate({slot})"/></g>')


SHARED_DEFS = '''
    <!-- knob: black bakelite with a ribbed skirt and a spun insert; light from the upper left -->
    <linearGradient id="bakelite" x1=".2" y1="0" x2=".8" y2="1">
      <stop offset="0" stop-color="#4a4744"/><stop offset=".45" stop-color="#1b1918"/><stop offset="1" stop-color="#060505"/>
    </linearGradient>
    <linearGradient id="alu" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#fbfaf6"/><stop offset=".3" stop-color="#a9a7a1"/><stop offset=".5" stop-color="#e9e7e1"/>
      <stop offset=".72" stop-color="#77756f"/><stop offset="1" stop-color="#c9c7c1"/>
    </linearGradient>
    <linearGradient id="steel" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#e2e0da"/><stop offset=".55" stop-color="#8b8983"/><stop offset="1" stop-color="#55534f"/>
    </linearGradient>
    <linearGradient id="rimlight" x1=".25" y1="0" x2=".6" y2="1">
      <stop offset="0" stop-color="#fff" stop-opacity=".7"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <filter id="cast" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="1.3"/></filter>
    <filter id="brushed" x="0" y="0" width="1" height="1">
      <feTurbulence type="fractalNoise" baseFrequency="0.03 1.6" numOctaves="2" seed="7"/>
      <feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  1.2 0 0 0 -.38"/>
      <feComposite operator="in" in2="SourceGraphic"/>
    </filter>
    <g id="knob-body">
      <ellipse cx="2.2" cy="4" rx="10.4" ry="9.8" fill="#000" fill-opacity=".62" filter="url(#cast)"/>
      <circle r="10" fill="url(#bakelite)"/>
      <circle r="9" fill="none" stroke="#000" stroke-opacity=".55" stroke-width="2" stroke-dasharray=".55 .86"/>
      <circle r="9.6" fill="none" stroke="url(#rimlight)" stroke-width=".7"/>
      <circle r="7.3" fill="#080707"/>
    </g>
    <g id="knob-alu">
      <use href="#knob-body"/>
      <circle r="6.5" fill="url(#alu)"/>
      <circle r="6.5" filter="url(#brushed)"/>
      <circle r="6.5" fill="none" stroke="#000" stroke-opacity=".5" stroke-width=".5"/>
      <circle r="6.1" fill="none" stroke="url(#rimlight)" stroke-width=".5"/>
    </g>
    <g id="knob-accent">
      <use href="#knob-body"/>
      <circle r="6.5" fill="url(#enamel)"/>
      <circle r="6.5" fill="none" stroke="#000" stroke-opacity=".55" stroke-width=".5"/>
      <circle r="6.1" fill="none" stroke="url(#rimlight)" stroke-width=".6"/>
    </g>
    <g id="pointer">
      <path d="M0 -9.7V-6.9" stroke="#f6f2ea" stroke-width="1.5" stroke-linecap="round"/>
      <path d="M0 -6V-2.6" stroke="#000" stroke-opacity=".55" stroke-width=".7" stroke-linecap="round"/>
    </g>
    <radialGradient id="vignette" cx=".42" cy=".3" r=".85">
      <stop offset=".35" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".42"/>
    </radialGradient>
    <clipPath id="outline"><rect width="190" height="106" rx="2.5"/></clipPath>
'''


def saw_trim(x0, x1, base, period, height, color):
    """A sawtooth wave as a printed trim: teeth standing on the line y = base from x0 to x1, each rising
    over one period and dropping back."""
    teeth = "".join(f"M{x0 + i * period:.2f} {base}L{x0 + (i + 1) * period:.2f} {base - height}V{base}Z"
                    for i in range(round((x1 - x0) / period)))
    return f'  <path d="{teeth}" fill="{color}"/>'


# The legends are set from this alphabet, and the wordmarks are inlined, so that the result does not depend on fonts.
LABEL_GLYPHS = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 7">
  <!-- Legend alphabet for the panels: single-line capitals 7 units high with round ends, the
       look of pantograph-engraved and silk-screened legends on studio hardware. Paths, not a
       font. labels() sets a word from these wherever a drawing refers to #label-WORD (an
       underscore stands for a space); the word is centred on x = 0 with its top at y = 0.
       data-width is the letter's width; letters are set 1.9 units apart and 10 % condensed. -->
  <g fill="none" stroke="currentColor" stroke-width="1.05" stroke-linecap="round" stroke-linejoin="round">
    <path id="glyph-A" data-width="5" d="M0 7 2.5 0 5 7M.9 4.6H4.1"/>
    <path id="glyph-B" data-width="4.5" d="M0 0V7M0 0H2.6A1.7 1.7 0 0 1 2.6 3.4H0M2.6 3.4H2.7A1.8 1.8 0 0 1 2.7 7H0"/>
    <path id="glyph-C" data-width="5" d="M4.7 1.43A2.6 3.5 0 1 0 4.7 5.57"/>
    <path id="glyph-D" data-width="4.8" d="M0 0V7H1.6A3.2 3.5 0 0 0 1.6 0H0"/>
    <path id="glyph-E" data-width="4" d="M4 0H0V7H4M0 3.4H3"/>
    <path id="glyph-F" data-width="4" d="M4 0H0V7M0 3.4H3"/>
    <path id="glyph-G" data-width="5.2" d="M4.7 1.43A2.6 3.5 0 1 0 4.7 5.57M4.9 5.4V3.7H3"/>
    <path id="glyph-H" data-width="5" d="M0 0V7M5 0V7M0 3.4H5"/>
    <path id="glyph-I" data-width="0" d="M0 0V7"/>
    <path id="glyph-K" data-width="4.6" d="M0 0V7M4.6 0 0 4.2M1.6 2.8 4.6 7"/>
    <path id="glyph-L" data-width="3.8" d="M0 0V7H3.8"/>
    <path id="glyph-M" data-width="6" d="M0 7V0L3 5 6 0V7"/>
    <path id="glyph-N" data-width="5" d="M0 7V0L5 7V0"/>
    <path id="glyph-O" data-width="5.2" d="M0 3.5A2.6 3.5 0 0 1 5.2 3.5A2.6 3.5 0 0 1 0 3.5"/>
    <path id="glyph-P" data-width="4.4" d="M0 7V0H2.5A1.9 1.9 0 0 1 2.5 3.8H0"/>
    <path id="glyph-R" data-width="4.6" d="M0 7V0H2.5A1.9 1.9 0 0 1 2.5 3.8H0M2.4 3.8 4.6 7"/>
    <path id="glyph-S" data-width="4.4" d="M4.05 1A2.1 1.75 0 1 0 2.2 3.5A2.1 1.75 0 1 1 .35 6"/>
    <path id="glyph-T" data-width="5" d="M0 0H5M2.5 0V7"/>
    <path id="glyph-U" data-width="5" d="M0 0V4.5A2.5 2.5 0 0 0 5 4.5V0"/>
    <path id="glyph-V" data-width="5" d="M0 0 2.5 7 5 0"/>
    <path id="glyph-W" data-width="7" d="M0 0 1.75 7 3.5 1.5 5.25 7 7 0"/>
    <path id="glyph-X" data-width="4.8" d="M0 0 4.8 7M4.8 0 0 7"/>
    <path id="glyph-Y" data-width="5" d="M0 0 2.5 3.6 5 0M2.5 3.6V7"/>
    <path id="glyph-Z" data-width="4.6" d="M0 0H4.6L0 7H4.6"/>
  </g>
</svg>"""

WORDMARKS = {
    "zacken": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96.8 16">
  <!-- ZACKEN, as a hardware badge of the late 1970s: wide, heavy, slanted capitals with round
       joins. Paths only, no font. Cap height 16, stroke 3; it takes its colour from `color`.
       The A is one tooth of a sawtooth wave: a ramp up, then the drop. -->
  <clipPath id="zacken-cap"><rect x="-2" width="99.8" height="16"/></clipPath>
  <g transform="translate(2.82) skewX(-10)">
    <g clip-path="url(#zacken-cap)" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round">
      <path d="M1 1.5H11.5L1.5 14.5H12"/>
      <path d="M17.31 17.5 28.9 1.5V16M22.4 10.5H28.9" transform="translate(-.8)"/>
      <path d="M45.2 1.5H38.7A4 4 0 0 0 34.7 5.5V10.5A4 4 0 0 0 38.7 14.5H45.2"/>
      <path d="M50.3 0V16M50.8 10.8 61 -1.2M54.4 6.6 61.4 17.5"/>
      <path d="M76.8 1.5H67.3V14.5H76.8M67.3 8H75.3"/>
      <path d="M81.9 16V0M92.4 16V0M81.4 -1.5 92.9 17.5"/>
    </g>
  </g>
</svg>""",
    "spur": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 63.2 16">
  <!-- SPUR. Same construction as ZACKEN: cap height 16, stroke 3, slanted, paths only. -->
  <clipPath id="spur-cap"><rect x="-2" width="66" height="16"/></clipPath>
  <g transform="translate(2.82) skewX(-10)">
    <g clip-path="url(#spur-cap)" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round">
      <!-- S -->
      <path d="M11.5 1.5H4.75A3.25 3.25 0 0 0 4.75 8H7.25A3.25 3.25 0 0 1 7.25 14.5H.5"/>
      <!-- P -->
      <path d="M17 16V1.5H23A3.25 3.25 0 0 1 23 8H17"/>
      <!-- U -->
      <path d="M32.75 0V9.5A5 5 0 0 0 42.75 9.5V0"/>
      <!-- R -->
      <path d="M49.25 16V1.5H55.25A3.25 3.25 0 0 1 55.25 8H49.25M54.75 8 59.35 17"/>
    </g>
  </g>
</svg>""",
}

LETTER_SPACE = 1.9   # between letters of a legend, in units of the 7-unit cap height
WORD_SPACE = 3.2
CONDENSE = 0.9


def inner(svg_text):
    """The attributes and the content of the root <svg> of a drawing."""
    m = re.search(r"<svg\b([^>]*)>(.*)</svg>", svg_text, re.S)
    return m.group(1), m.group(2)


def labels(svg):
    """One <g id="label-WORD">, centred on x = 0, for every legend the drawing refers to."""
    words = sorted(set(re.findall(r'href="#label-([A-Z_]+)"', svg)))
    if not words:
        return ""
    glyphs = {m[0]: (float(m[1]), m[2]) for m in re.findall(
        r'<path id="glyph-([A-Z])" data-width="([\d.]+)" d="([^"]+)"/>', LABEL_GLYPHS)}
    style = re.search(r"<g (fill=[^>]+)>", LABEL_GLYPHS).group(1)
    out = []
    for word in words:
        x, paths = 0.0, []
        for letter in word:
            if letter == "_":
                x += WORD_SPACE
                continue
            width, d = glyphs[letter]
            paths.append(f'<path transform="translate({x:.2f})" d="{d}"/>')
            x += width + LETTER_SPACE
        total = x - LETTER_SPACE
        out.append(f'<g id="label-{word}" {style}><g transform="scale({CONDENSE} 1) '
                   f'translate({-total / 2:.2f})">{"".join(paths)}</g></g>')
    return "".join(out)


W, H, HEAD = 960, 272, 35
PH = H - HEAD                      # 237: the panel's height
COLS = [60 + 120 * i for i in range(8)]   # the eight encoders under the displays
KNOB_Y, NAME_Y, WIN_Y, WIN_W, WIN_H = 124, 171, 192, 80, 24
SECTION_Y = 53
FRAMES = 64                        # knob strip: 270 degrees in 64 steps
FRAME = 66                         # one frame of a knob strip, in pixels
OVERSAMPLE = 4


def run(*a):
    subprocess.run([str(x) for x in a], check=True)


def frame_of(value):
    return round(value * (FRAMES - 1))


def angle_of(frame):
    return -135 + 270 * frame / (FRAMES - 1)


def word_width(word, cap):
    widths = {m[0]: float(m[1]) for m in re.findall(r'id="glyph-([A-Z])" data-width="([\d.]+)"', LABEL_GLYPHS)}
    x = 0.0
    for ch in word:
        x += WORD_SPACE if ch == "_" else widths[ch] + LETTER_SPACE
    return (x - LETTER_SPACE) * CONDENSE * cap / 7


def section(word, col_from, col_to, ink, cap=6.5):
    """Printed section legend: the word at the left, a rule to the end of its columns."""
    x0, x1 = COLS[col_from] - 40, COLS[col_to] + 40
    w = word_width(word, cap)
    y = SECTION_Y + cap / 2
    return (label(word, round(x0 + w / 2, 1), SECTION_Y, cap, ink, .9)
            + f'\n  <path d="M{x0 + w + 7:.1f} {y}H{x1}v5" fill="none" stroke="{ink}" stroke-opacity=".7" stroke-width="1"/>')


def window(x, lit):
    """Recess for the value text, which the device draws as a label."""
    l = x - WIN_W / 2
    return (f'  <rect x="{l - 1}" y="{WIN_Y - 1}" width="{WIN_W + 2}" height="{WIN_H + 2}" rx="4" fill="#000" fill-opacity=".45"/>'
            f'<rect x="{l}" y="{WIN_Y + 1}" width="{WIN_W}" height="{WIN_H}" rx="3" fill="#fff" fill-opacity=".28"/>'
            f'<rect x="{l}" y="{WIN_Y}" width="{WIN_W}" height="{WIN_H}" rx="3" fill="#120f0c"/>'
            f'<rect x="{l + 1}" y="{WIN_Y + 1}" width="{WIN_W - 2}" height="{WIN_H - 2}" rx="2" fill="{lit}" fill-opacity=".07"/>'
            f'<rect x="{l + 2}" y="{WIN_Y + 1}" width="{WIN_W - 4}" height="1.2" fill="#000" fill-opacity=".8"/>')


def knob_static(x, y, scale, ink, band=None):
    """What stays in the background picture: cast shadow, scale marks, colour band."""
    out = [f'  <g transform="translate({x} {y}) scale({scale})">']
    if band:
        out.append(f'    <circle r="15.2" fill="none" stroke="{band}" stroke-width="1.3" '
                   f'stroke-dasharray="{1.5 * math.pi * 15.2:.2f} 999" transform="rotate(135)"/>')
    out.append(f'    <circle r="{TICK_R}" fill="none" stroke="{ink}" stroke-width="1.7" '
               f'stroke-dasharray="{TICKS}" transform="rotate({TICK_START:.2f})"/>')
    out.append('    <ellipse cx="2.2" cy="4" rx="10.4" ry="9.8" fill="#000" fill-opacity=".62" filter="url(#cast)"/>')
    out.append("  </g>")
    return "\n".join(out)


def knob_cap(scale, insert, frame):
    """One frame of the strip: the cap without its shadow, pointer turned. Origin at the centre."""
    return (f'<g transform="scale({scale})"><circle r="10" fill="url(#bakelite)"/>'
            f'<circle r="9" fill="none" stroke="#000" stroke-opacity=".55" stroke-width="2" stroke-dasharray=".55 .86" transform="rotate({angle_of(frame):.2f})"/>'
            f'<circle r="9.6" fill="none" stroke="url(#rimlight)" stroke-width=".7"/><circle r="7.3" fill="#080707"/>'
            + (f'<circle r="6.5" fill="url(#alu)"/><circle r="6.5" filter="url(#brushed)"/>'
               f'<circle r="6.5" fill="none" stroke="#000" stroke-opacity=".5" stroke-width=".5"/>'
               f'<circle r="6.1" fill="none" stroke="url(#rimlight)" stroke-width=".5"/>' if insert == "alu" else
               f'<circle r="6.5" fill="url(#enamel)"/><circle r="6.5" fill="none" stroke="#000" stroke-opacity=".55" stroke-width=".5"/>'
               f'<circle r="6.1" fill="none" stroke="url(#rimlight)" stroke-width=".6"/>')
            + f'<g transform="rotate({angle_of(frame):.2f})"><use href="#pointer"/></g></g>')


def finish(svg, product):
    """Inline the wordmark and the legends."""
    attrs, content = inner(WORDMARKS[product])
    viewbox = re.search(r'viewBox="([^"]+)"', attrs).group(1)
    defs = f'<symbol id="wordmark" viewBox="{viewbox}">{content}</symbol>'
    defs += labels(svg)
    head, sep, tail = svg.rpartition("</svg>")
    return f"{head}<defs>{defs}</defs>\n{sep}{tail}"


ZACKEN = {
    "ink": "#2a1c14", "text": "#ffb45a", "accent": "#E5531A",
    "knobs": [  # name, normalised default, text as the plug-in formats it, scale, insert
        ("SPREAD", .45, "45 %", 3.1, "accent"), ("CUTOFF", .6514, "1.8 kHz", 2.9, "alu"),
        ("RESONANCE", .15, "15 %", 2.9, "alu"), ("PUNCH", .40, "40 %", 2.9, "alu"),
        ("ATTACK", .189, "5.0 ms", 2.9, "alu"), ("DECAY", .721, "1.20 s", 2.9, "alu"),
        ("SUSTAIN", .7071, "-6.0 dB", 2.9, "alu"), ("RELEASE", .592, "450 ms", 2.9, "alu")],
    "sections": [("CHARACTER", 0, 0), ("FILTER", 1, 3), ("AMP", 4, 7)],
}
SPUR = {
    "ink": "#e9e2cf", "text": "#bff3ea", "accent": "#1AA7B5",
    "knobs": [
        ("TIME", .602, "320 ms", 2.9, "alu"), ("FEEDBACK", .4375, "42 %", 2.9, "alu"),
        ("DIFFUSION", .35, "35 %", 2.9, "alu"), ("WIDTH", .65, "65 %", 2.9, "alu"),
        ("DRIFT", .15, "15 %", 2.9, "alu"), ("TONE", .669, "5.5 kHz", 2.9, "alu"),
        ("DUCK", .20, "20 %", 2.9, "alu"), ("MIX", .28, "28 %", 2.9, "alu")],
    "sections": [("DELAY", 0, 1), ("SPACE", 2, 4), ("TONE", 5, 5), ("OUT", 6, 7)],
}


def common(spec):
    ink = spec["ink"]
    parts = [section(w, a, b, ink) for w, a, b in spec["sections"]]
    for i, (name, value, text, scale, insert) in enumerate(spec["knobs"]):
        band = spec["accent"] if insert == "accent" else None
        parts.append(knob_static(COLS[i], KNOB_Y, scale, ink, band))
        parts.append(label(name, COLS[i], NAME_Y, 8.5, ink))
        parts.append(window(COLS[i], spec["text"]))
    return parts


def zacken_background():
    ink = ZACKEN["ink"]
    p = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {PH}">
  <defs>{SHARED_DEFS}
    <linearGradient id="enamel" x1=".2" y1="0" x2=".8" y2="1">
      <stop offset="0" stop-color="#ff8a55"/><stop offset=".5" stop-color="#E5531A"/><stop offset="1" stop-color="#a93608"/>
    </linearGradient>
    <linearGradient id="plate" x2="0" y2="1"><stop offset="0" stop-color="#efe6d0"/><stop offset="1" stop-color="#d9cdb1"/></linearGradient>
    <linearGradient id="walnut" x2="1" y2="0">
      <stop offset="0" stop-color="#5a3319"/><stop offset=".5" stop-color="#7a4a26"/><stop offset="1" stop-color="#4a2913"/>
    </linearGradient>
    <filter id="grain" x="0" y="0" width="1" height="1">
      <feTurbulence type="fractalNoise" baseFrequency="1.3" numOctaves="3" seed="4"/>
      <feColorMatrix values="0 0 0 0 .25  0 0 0 0 .16  0 0 0 0 .08  .55 0 0 0 -.17"/><feComposite operator="in" in2="SourceGraphic"/>
    </filter>
    <filter id="woodgrain" x="0" y="0" width="1" height="1">
      <feTurbulence type="fractalNoise" baseFrequency="0.9 0.03" numOctaves="3" seed="11"/>
      <feColorMatrix values="0 0 0 0 .1  0 0 0 0 .04  0 0 0 0 0  1.9 0 0 0 -.62"/><feComposite operator="in" in2="SourceGraphic"/>
    </filter>
    <radialGradient id="lamp" cx=".38" cy=".32" r=".7">
      <stop offset="0" stop-color="#ffd0b0"/><stop offset=".45" stop-color="#f0541a"/><stop offset="1" stop-color="#8a2604"/>
    </radialGradient>
    <radialGradient id="fall" cx=".4" cy=".3" r=".9"><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".34"/></radialGradient>
  </defs>
  <!-- walnut cheeks at the outer ends of the two displays, the ivory plate between them -->
  <rect width="10" height="{PH}" fill="url(#walnut)"/><rect x="{W - 10}" width="10" height="{PH}" fill="url(#walnut)"/>
  <rect width="10" height="{PH}" filter="url(#woodgrain)"/><rect x="{W - 10}" width="10" height="{PH}" filter="url(#woodgrain)"/>
  <rect x="10" width="{W - 20}" height="{PH}" fill="url(#plate)"/>
  <rect x="10" width="{W - 20}" height="{PH}" filter="url(#grain)"/>
  <rect x="10" width="{W - 20}" height="{PH}" fill="url(#fall)"/>
  <rect x="10" width="{W - 20}" height="1.2" fill="#fff" fill-opacity=".7"/>
  <rect x="10" y="{PH - 1.5}" width="{W - 20}" height="1.5" fill="#000" fill-opacity=".35"/>
  <rect x="9" width="1.5" height="{PH}" fill="#000" fill-opacity=".55"/><rect x="{W - 10.5}" width="1.5" height="{PH}" fill="#000" fill-opacity=".55"/>''']
    for x, y, slot in ((22, 10, 20), (W - 22, 10, -35), (22, PH - 10, 70), (W - 22, PH - 10, 5)):
        p.append(f'<g transform="translate({x} {y}) scale(2.2)">{screw(0, 0, slot)}</g>')
    # the badge, and the sawtooth trim on three stripes
    p.append(f'''  <use href="#wordmark" x="36" y="11" width="157.3" height="26" color="{ink}"/>
  <rect x="212" y="29" width="710" height="2.6" fill="#E5531A"/>
  <rect x="212" y="33" width="710" height="2.2" fill="#e39a2c"/>
  <rect x="212" y="36.6" width="710" height="2.2" fill="#6d3a1c"/>''')
    p.append(saw_trim(212, 922, 29, 710 / 32, 9.2, "#E5531A"))
    p.append(label("POLYPHONIC_SYNTHESIZER", 300, 10, 7, ink, .85))
    p.append(label("MASCHINE_PLUS_LAB", 720, 10, 7, ink, .85))
    p.append(f'''  <rect x="119.3" y="70" width="1.4" height="150" fill="{ink}" fill-opacity=".5"/>''')
    p += common(ZACKEN)
    p.append("</svg>")
    return finish("\n".join(p), "zacken")


def spur_background():
    ink = SPUR["ink"]
    mx, my, ms = 866, 3, 2.25      # level meter: the 26 x 20 drawing of the small panel, enlarged
    p = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {PH}">
  <defs>{SHARED_DEFS}
    <filter id="hammertone" x="0" y="0" width="1" height="1">
      <feTurbulence type="turbulence" baseFrequency="0.2" numOctaves="2" seed="5"/>
      <feDiffuseLighting surfaceScale="1.3" diffuseConstant="1.05" lighting-color="#5c6f69"><feDistantLight azimuth="235" elevation="58"/></feDiffuseLighting>
      <feComposite operator="in" in2="SourceGraphic"/>
    </filter>
    <linearGradient id="ear" x2="1" y2="0"><stop offset="0" stop-color="#2b2c2b"/><stop offset=".5" stop-color="#161716"/><stop offset="1" stop-color="#232423"/></linearGradient>
    <linearGradient id="face" x2="0" y2="1"><stop offset="0" stop-color="#f6ecc6"/><stop offset="1" stop-color="#d8c88f"/></linearGradient>
    <radialGradient id="lamp" cx=".38" cy=".32" r=".7">
      <stop offset="0" stop-color="#d9fff8"/><stop offset=".45" stop-color="#1AA7B5"/><stop offset="1" stop-color="#075059"/>
    </radialGradient>
    <radialGradient id="fall" cx=".4" cy=".3" r=".9"><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".4"/></radialGradient>
    <clipPath id="glass"><rect x="155.6" y="9.6" width="22.8" height="15.8" rx=".8"/></clipPath>
  </defs>
  <rect width="{W}" height="{PH}" fill="#161716"/>
  <rect x="12" width="{W - 24}" height="{PH}" fill="#5c6f69" filter="url(#hammertone)"/>
  <rect x="12" width="{W - 24}" height="{PH}" fill="#0d1a17" fill-opacity=".34"/>
  <rect x="12" width="{W - 24}" height="{PH}" fill="url(#fall)"/>
  <rect x="12" width="{W - 24}" height="1.2" fill="#fff" fill-opacity=".35"/>
  <rect x="12" y="{PH - 1.5}" width="{W - 24}" height="1.5" fill="#000" fill-opacity=".5"/>
  <!-- rack ears at the outer ends, with their slots -->
  <rect width="12" height="{PH}" fill="url(#ear)"/><rect x="{W - 12}" width="12" height="{PH}" fill="url(#ear)"/>
  <rect x="11.4" width="1.2" height="{PH}" fill="#000" fill-opacity=".7"/><rect x="{W - 12.6}" width="1.2" height="{PH}" fill="#000" fill-opacity=".7"/>
  <g fill="#000" stroke="#fff" stroke-opacity=".16" stroke-width=".6">
    <rect x="3.5" y="22" width="5" height="16" rx="2.5"/><rect x="3.5" y="{PH - 38}" width="5" height="16" rx="2.5"/>
    <rect x="{W - 8.5}" y="22" width="5" height="16" rx="2.5"/><rect x="{W - 8.5}" y="{PH - 38}" width="5" height="16" rx="2.5"/></g>
  <use href="#wordmark" x="26" y="11" width="102.7" height="26" color="{ink}"/>
  <rect x="150" y="27" width="772" height="3.6" fill="#1AA7B5"/>
  <rect x="150" y="33.4" width="772" height="1.3" fill="{ink}" fill-opacity=".8"/>''']
    p.append(label("DIFFUSION_DELAY", 300, 10, 7, ink, .9))
    p.append(label("MASCHINE_PLUS_LAB", 720, 10, 7, ink, .85))
    p += common(SPUR)
    p.append("</svg>")
    return finish("\n".join(p), "spur")


def strip_svg(scale, insert, size):
    """All FRAMES frames of one knob type, stacked: the picture the stylesheet names with `animations`."""
    enamel = ('<linearGradient id="enamel" x1=".2" y1="0" x2=".8" y2="1"><stop offset="0" stop-color="#ff8a55"/>'
              '<stop offset=".5" stop-color="#E5531A"/><stop offset="1" stop-color="#a93608"/></linearGradient>')
    body = "".join(f'<g transform="translate({size / 2} {size * f + size / 2})">{knob_cap(scale, insert, f)}</g>'
                   for f in range(FRAMES))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size * FRAMES}">'
            f'<defs>{SHARED_DEFS}{enamel}</defs>{body}</svg>')


def render(svg, dest, w, h, alpha=False):
    WORK.mkdir(parents=True, exist_ok=True)
    tmp = WORK / (dest.stem + ".svg")
    tmp.write_text(svg, encoding="utf-8")
    big = WORK / (dest.stem + ".big.png")
    run("rsvg-convert", "-w", w * OVERSAMPLE, "-h", h * OVERSAMPLE, tmp, "-o", big)
    run("magick", big, "-filter", "Lanczos", "-resize", f"{w}x{h}!", "-strip",
        *(["-define", "png:color-type=6"] if alpha else ["-alpha", "off"]), dest)


def backgrounds(name, svg):
    whole = WORK / f"{name}-background.png"
    render(svg, whole, W, PH)
    run("magick", whole, "-crop", f"480x{PH}+0+0", "+repage", OUT / f"{name}-background-left.png")
    run("magick", whole, "-crop", f"480x{PH}+480+0", "+repage", OUT / f"{name}-background-right.png")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    backgrounds("zacken", zacken_background())
    backgrounds("spur", spur_background())
    # One strip per knob type. Every frame is FRAME x FRAME, so that all knob widgets have one size.
    for file, scale, insert in (("knob-alu.png", 2.9, "alu"), ("zacken-knob-accent.png", 3.1, "accent")):
        render(strip_svg(scale, insert, FRAME), OUT / file, FRAME, FRAME * FRAMES, alpha=True)
    print("Pictures written to", OUT)
