#!/usr/bin/env python3
"""Adds the screensavers to a Custom overlay:

    apply.py <Built-in dir> <Custom dir> [--fireplace <frames dir>] [--swarm <sprites dir>]

<frames dir> holds Fireplace-Left/-Right.png from examples/fireplace/make_frames.py, <sprites dir> the pictures
and sizes.json from examples/swarm/make_sprites.py. Name one or both: only those screensavers are added. Writes
the pages, their stylesheets and pictures, and patches built-in files (from Custom if it already has them, else from Built-in):

- the controller loads Screensaver.lua and registers the pages (swarm on NI.HW.PAGE_ARPEGGIATOR, fireplace on
  NI.HW.PAGE_TAP_TEMPO), runs Screensaver.idleTick from its timer, and passes every input event (buttons, knob
  touches, pads, knobs, wheel, touch strip) to Screensaver.onInput first;
- the ADVANCED page gets SWARM (button 6) and FIRE (button 7) while no feature is selected;
- the skin's root imports the stylesheets.

Apply to a fresh Custom folder: an overlay with the older single fireplace already patched in is not
recognized.
"""
import argparse
import json
import re
import shutil
import sys
from pathlib import Path

from PIL import Image

here = Path(__file__).parent
examples = here.parent
parser = argparse.ArgumentParser()
parser.add_argument("builtin", type=Path)
parser.add_argument("custom", type=Path)
parser.add_argument("--fireplace", type=Path)
parser.add_argument("--swarm", type=Path)
args = parser.parse_args()
if not (args.fireplace or args.swarm):
    parser.error("name --fireplace, --swarm or both")
builtin, custom = args.builtin, args.custom

PAGES = "Scripts/Maschine/MaschineMH1071/Pages/"
SCRIPTS = "Scripts/Maschine/MaschineMH1071/"
STYLES = "stylesheets/Maschine/HW/MaschineMH1071/"
CONTROLLER = SCRIPTS + "MaschineControllerMH1071.lua"
SCREEN_W, SCREEN_H = 480, 272
RULE = "/" * 120


def patch(name, edits):
    source = custom / name if (custom / name).exists() else builtin / name
    text = source.read_text()
    for old, new in edits:
        if new in text:
            continue
        if text.count(old) != 1:
            sys.exit(f"{name}: expected once: {old!r}")
        text = text.replace(old, new)
    (custom / name).parent.mkdir(parents=True, exist_ok=True)
    (custom / name).write_text(text)


def write(name, text):
    (custom / name).parent.mkdir(parents=True, exist_ok=True)
    (custom / name).write_text(text)


def copy_picture(source, folder):
    target = custom / "pictures" / folder / source.name
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(source, target)


def frame_rules(selector, frames):
    return [f"{selector}[frame=f{i}] {{ animation-index: {i}; }}" for i in range(frames)]


def picture_rule(selector, url, width, height, frames):
    # no animation-index here: a rule this specific would win over the [frame=...] rules
    return [selector, "{", f'    image: url("{url}");', f"    animations: {frames};",
            f"    width: {width};", f"    height: {height};", "}", ""]


# ---------------------------------------------------------------------------------------------------------------------
# The shared part

write(SCRIPTS + "Screensaver.lua", (here / "Screensaver.lua").read_text())

# ---------------------------------------------------------------------------------------------------------------------
# Fireplace

FIRE_PICTURES = "Maschine/HW/MH1071/Fireplace/"
frames = None
if args.fireplace:
    for side in ("Left", "Right"):
        with Image.open(args.fireplace / f"Fireplace-{side}.png") as img:
            if img.width != SCREEN_W or img.height % SCREEN_H:
                sys.exit(f"Fireplace-{side}.png: {img.size} is not a strip of {SCREEN_W} x {SCREEN_H} frames")
            frames = frames or img.height // SCREEN_H
            if img.height // SCREEN_H != frames:
                sys.exit("the two fireplace strips have different numbers of frames")
        copy_picture(args.fireplace / f"Fireplace-{side}.png", FIRE_PICTURES)

    lua = (examples / "fireplace" / "FireplacePage.lua").read_text()
    lua, count = re.subn(r"^local FRAMES = \d+$", f"local FRAMES = {frames}", lua, flags=re.M)
    assert count == 1
    write(PAGES + "FireplacePage.lua", lua)

    css = [RULE, "// FIREPLACE PAGE (written by examples/screensaver/apply.py)", RULE, ""]
    for side in ("Left", "Right"):
        css += picture_rule(f"Bar#FireplacePageScreen{side} Label#FireplaceFlames", f"{FIRE_PICTURES}Fireplace-{side}.png",
                            SCREEN_W, SCREEN_H, frames)
    css += frame_rules("Label#FireplaceFlames", frames)
    css += ["", "// Sparks, cooling from heat 4 to 1", "Bar#FireplaceSpark",
            "{", "    width: 3;", "    height: 3;", "    background-color: rgb(255, 236, 160);", "}", ""]
    for heat, (r, g, b) in {4: (255, 236, 160), 3: (255, 176, 60), 2: (230, 96, 20), 1: (140, 40, 10)}.items():
        css += [f"Bar#FireplaceSpark[heat=h{heat}] {{ background-color: rgb({r}, {g}, {b}); }}"]
    write(STYLES + "FireplacePage.txt", "\n".join(css) + "\n")

# ---------------------------------------------------------------------------------------------------------------------
# Swarm

SWARM_PICTURES = "Maschine/HW/MH1071/Swarm/"
sizes = {}


def text_rule(name, width, height, size, colour, align):
    return [f"Label#{name}", "{", f"    width: {width};", f"    height: {height};", "    font-name: $fontPragmatica;",
            f"    font-size: {size};", f"    foreground-color: rgb{colour};", f"    horizontal-alignment: {align};",
            "    vertical-alignment: center;", "}", ""]


if args.swarm:
    sizes = json.loads((args.swarm / "sizes.json").read_text())
    for name in sizes:
        copy_picture(args.swarm / f"{name}.png", SWARM_PICTURES)

    lua = (examples / "swarm" / "SwarmPage.lua").read_text()
    table = "{ " + ", ".join(f'["{n}"] = {{ {w}, {h}, {f} }}' for n, (w, h, f) in sizes.items()) + " }"
    lua, count = re.subn(r"^local SIZES = \{\}$", f"local SIZES = {table}", lua, flags=re.M)
    assert count == 1
    write(PAGES + "SwarmPage.lua", lua)

    css = [RULE, "// SWARM PAGE (written by examples/screensaver/apply.py)", RULE, ""]
    for name, (w, h, f) in sizes.items():
        if name.startswith("Stars-"):
            side = name.split("-")[1]
            selector = f"Label#SwarmStars{side}"
            css += picture_rule(f"Bar#SwarmPageScreen{side} {selector}", f"{SWARM_PICTURES}{name}.png", w, h, f)
        else:
            selector = f"Label#Swarm{name}"
            css += picture_rule(selector, f"{SWARM_PICTURES}{name}.png", w, h, f)
        if f > 1:
            css += frame_rules(selector, f) + [""]

    css += ["Bar#SwarmShot", "{", "    width: 3;", "    height: 12;", "    background-color: rgb(170, 255, 255);", "}", "",
            "Bar#SwarmFlash", "{", f"    width: {SCREEN_W};", f"    height: {SCREEN_H};",
            "    background-color: rgba(255, 255, 255, 110);", "}", ""]
    css += text_rule("SwarmScore", 220, 18, 13, (200, 220, 255), "left")
    css += text_rule("SwarmWave", 220, 18, 13, (200, 220, 255), "left")
    css += text_rule("SwarmHi", 160, 18, 13, (255, 220, 120), "right")
    css += text_rule("SwarmPopup", 80, 16, 13, (255, 230, 120), "center")
    css += text_rule("SwarmMessage", SCREEN_W, 60, 40, (255, 255, 255), "center")
    write(STYLES + "SwarmPage.txt", "\n".join(css) + "\n")

# ---------------------------------------------------------------------------------------------------------------------
# Controller: screensaver module, pages, timer, input

REGISTER = '    self.PageManager:register(NI.HW.PAGE_POWER, MaschineMH1071.."PowerPage", "PowerPage", true)\n'
TIMER = "function MaschineControllerMH1071:onControllerTimer()\n"
INSTANCE = "-- The Instance\nControllerScriptInterface = MaschineControllerMH1071()\n"
SAVERS = ",\n".join(line for line, chosen in (
    ('        { Name = "swarm", PageID = NI.HW.PAGE_ARPEGGIATOR, Class = "SwarmPage" }', args.swarm),
    ('        { Name = "fireplace", PageID = NI.HW.PAGE_TAP_TEMPO, Class = "FireplacePage" }', args.fireplace)) if chosen)
patch(CONTROLLER, [
    (REGISTER, REGISTER + """
    -- Screensavers (Screensaver.lua), on page ids that no page of this controller uses. Guarded: a script error
    -- while the scripts load makes Maschine drop the whole Custom folder.
    local SaverOk, SaverError = pcall(require, "Scripts/Maschine/MaschineMH1071/Screensaver")
    if not SaverOk then
        print("Screensaver did not load: "..tostring(SaverError))
    end
    for _, Saver in ipairs({
SAVERS }) do
        if SaverOk and Saver.PageID then
            local Ok, Error = pcall(function()
                self.PageManager:register(Saver.PageID, MaschineMH1071..Saver.Class, Saver.Class, true)
                Screensaver.add(Saver.Name, Saver.PageID)
            end)
            if not Ok then
                print(Saver.Class.." did not load: "..tostring(Error))
                self.PageManager.Pages[Saver.PageID] = nil
            end
        end
    end
""".replace("SAVERS", SAVERS)),
    (TIMER, TIMER + """
    -- Screensavers: start one after a while without input, see Screensaver.idleTick
    local Saver = rawget(_G, "Screensaver")
    if Saver then
        local Ok, Error = pcall(Saver.idleTick, self)
        if not Ok and not self.ScreensaverFailed then
            self.ScreensaverFailed = true
            print("Screensaver.idleTick: "..tostring(Error))
        end
    end
"""),
    (INSTANCE, """-- Screensavers: every input event goes to Screensaver.onInput first, which notes the time and, while a
-- screensaver shows, closes it and swallows the event
do
    local function passThroughScreensaver(Name, Kind)
        local Original = MaschineControllerMH1071[Name]
        MaschineControllerMH1071[Name] = function(self, ID, Value, ...)
            local Saver = rawget(_G, "Screensaver")
            if Saver then
                local Ok, Swallow = pcall(Saver.onInput, self, Kind, ID, Value)
                if Ok and Swallow then
                    return
                end
            end
            return Original(self, ID, Value, ...)
        end
    end
    passThroughScreensaver("onSwitchEvent", "switch")
    passThroughScreensaver("onPadEvent", "pad")
    passThroughScreensaver("onEncoderEvent", "encoder")
    passThroughScreensaver("onWheelEvent", "wheel")
    passThroughScreensaver("onTouchEvent", "touch")
end

------------------------------------------------------------------------------------------------------------------------
""" + INSTANCE),
])

# ADVANCED page: SWARM on button 6 and FIRE on button 7 while no feature is selected
BUTTONS = "    PageMaschine.updateScreenButtons(self, ForceUpdate)\n"
TOGGLE = "        elseif Index == BUTTON_INDEX_TOGGLE then\n"
patch(PAGES + "EnhancementsPage.lua", [
    (BUTTONS, '    local Saver = rawget(_G, "Screensaver")\n'
     '    if not Feature and Saver then\n'
     '        if Saver.has("swarm") then\n'
     '            ScreenHelper.updateButton(Buttons[6], true, true, false, false, "SWARM", "HeadButton")\n'
     '        end\n'
     '        if Saver.has("fireplace") then\n'
     '            ScreenHelper.updateButton(Buttons[7], true, true, false, false, "FIRE", "HeadButton")\n'
     '        end\n'
     '    end\n\n' + BUTTONS),
    (TOGGLE, '        elseif (Index == 6 or Index == 7) and not FEATURES[self.Selection] and rawget(_G, "Screensaver") then\n'
     '            Screensaver.show(Index == 6 and "swarm" or "fireplace")\n\n' + TOGGLE),
])

IMPORT = '@import url("Maschine/HW/MaschineMH1071/PowerPage.txt");\n'
patch(STYLES + "MaschineMH1071Styles.txt", [
    (IMPORT, IMPORT + "".join(f'@import url("Maschine/HW/MaschineMH1071/{page}.txt");\n' for page, chosen in (
        ("FireplacePage", args.fireplace), ("SwarmPage", args.swarm)) if chosen))])

print(f"Screensavers added to {custom}:", ", ".join(text for text, chosen in (
    (f"swarm ({len(sizes)} pictures)", args.swarm), (f"fireplace ({frames} frames)", args.fireplace)) if chosen))
