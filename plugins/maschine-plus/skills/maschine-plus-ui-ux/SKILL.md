---
name: maschine-plus-ui-ux
description: Customize the UI and UX of a Maschine+ through Custom Resources (Settings > SYSTEM > ADVANCED) - the hardware Lua scripts (pages, buttons, knobs, LEDs, workflows), the NWL stylesheets (colors, layout, fonts) and the display pictures that Maschine exports to "Native Instruments/Maschine Resources/Built-in/<version>" on the SD card and overrides from ".../Custom/<version>". Covers writing an overlay, pushing and reloading it (RELOAD or the MCP tool reload_hardware_scripts), screenshots of the displays, script errors, carrying an overlay over to a new Maschine version (three-way merge) and going back to the built-in UI. Use whenever a task means changing how the Maschine+ looks or behaves without rebuilding Maschine - "change the color scheme", "restyle this page", "make button X do Y on the device", "edit the Lua on the SD card", "why did my custom script not load", "adapt my overlay to the new version". Needs Maschine+ system update 2.4.0 or later; the developer image has no Maschine.
license: Apache-2.0
---

# Customizing the Maschine+ UI and UX

Maschine compiles its hardware UI into the binary: Lua scripts that define what the pages, buttons, knobs and
LEDs do, and an NWL skin (stylesheets and pictures) that defines how the two displays look. The **Custom
Resources** feature overlays both with files from the SD card, per file, and loads them again while Maschine
runs. No rebuild, no restart, the project stays open.

Everything here was tried on a Maschine+ unless a line says otherwise.

**What the device needs.** Maschine+ system update 2.4.0 or later, unlocked. Its Maschine has all the MCP tools
below. The **developer image** has no Maschine: there the displays and pads belong to the hardware demo and the framebuffer driver
(`/usr/share/doc/ni-mh1071-display/`), not to this feature.

## The feature in one table

| | |
|---|---|
| Where | Settings > SYSTEM > ADVANCED > Custom Resources. The device must be unlocked for the ADVANCED page |
| Folder | `/run/media/mmcblk0p1/Native Instruments/Maschine Resources/` on the SD card |
| Version | every folder below is per Maschine version: `<version>` is the version without the build, e.g. `3.7.3` (`scripts/version.sh` prints the running one) |
| `Built-in/<version>/` | written by **EXPORT**: all 1210 compiled-in scripts, stylesheets and pictures of that version. EXPORT removes and rewrites only this version's folder (about 1 minute); older versions' exports stay. Read-only reference: Maschine never reads it |
| Export | **EXPORT** on the page (needs the feature ON), or the MCP tool `export_hardware_resources {"wait_seconds": 0-300}`. It waits up to `wait_seconds` (60 if left out) and returns the folder, the version, whether the export still runs, whether it succeeded, the files and the error. Fails on a locked device, with the feature off, without an SD card or while an export runs |
| `Custom/<version>/` | yours, same layout. A file here replaces the built-in one **of the same relative path**; every other file stays built-in. Created by hand (or by `push.sh`): EXPORT does not make it. Maschine reads only the folder of its own version |
| Switch | the switch on the page, or the MCP tool `set_custom_resources {"enabled": true\|false}` (unlocked device only, refused while a dialog is open). Switching it on only stores the setting: the overlay loads at the next reload or start. Switching it off loads the built-in scripts and skin at once |
| Reload | **RELOAD** on the page (needs the feature ON), or the MCP tool `reload_hardware_scripts`, which returns `version`, `previousVersion` and `source`. `source` describes the state before the reload, because the reload runs after the call returns. The tool fails while a dialog is open on the hardware: answer it first (`get_open_dialog`, `press_dialog_button`) |
| USE OLD | button 8, enabled only after an update while there is a `Custom` folder of the previous version and none for the running one: copies the old folder to the new version's as it is, and reloads |
| MCP | Settings > SYSTEM > ADVANCED > MCP Server ON, then `http://maschine-plus.local:3019/mcp`. It has no authentication: anyone on the network can use it, so switch it on only on a network you trust |
| State | Maschine's user registry (a YAML file below `/home/ni-maschine/.config/Native Instruments/`): `EnhancementCustomResources` (the switch; the overlay is applied again at start-up while the device is unlocked), `EnhancementCustomResourcesVersion` (the version whose overlay loaded last), `EnhancementCustomResourcesLoading` (the start-up guard, below) |
| ssh | `root@maschine-plus.local`, needs SSH Access ON on the same page |

Layout of both `<version>` folders:

```
Scripts/Shared/...            Lua shared with Komplete Kontrol: classy, Page, PageMaschine, helpers, dialogs
Scripts/Maschine/...          Lua per controller; the Maschine+ is MaschineMH1071 (see below)
stylesheets/Maschine/...      NWL stylesheets (.txt)
stylesheets/Shared/...
pictures/Maschine/...         PNG
pictures/Shared/...
```

Fonts, strings and sounds are not exported and cannot be overridden.

## The loop

`scripts/` holds the helpers; all take `MASCHINE_SSH` / `MASCHINE_MCP` to point at another device.

```bash
V=$(scripts/version.sh)                             # e.g. 3.7.3: MCP serverInfo, else the newest export
scripts/mcp.py call export_hardware_resources       # EXPORT (or press it on the device)
scripts/pull.sh ~/mplus Built-in                    # -> ~/mplus/Built-in/$V
#   edit copies of the files under ~/mplus/Custom/$V, same relative paths
scripts/push.sh ~/mplus/Custom/$V                   # tar to the card's Custom/$V (adds and replaces), then reloads
scripts/mcp.py screenshot /tmp/shot.png             # both displays side by side, 960 x 272
ssh root@maschine-plus.local 'journalctl -u maschine --since "-2min" | grep -v "trace\]" | tail'
```

- `push.sh --replace` removes the device's `Custom/<version>` first (to drop files); `--no-reload` only copies.
  `MASCHINE_VERSION=3.7.3 pull.sh ...` pulls another version's folder (needed for adapting, below).
- `mcp.py call reload_hardware_scripts` is the reload alone; `mcp.py tools [filter]`, `mcp.py schema <tool>` (its arguments) and
  `mcp.py call <tool> '<json>'` reach every other Maschine tool (load a project, set parameters, ...) to bring the device into the state you want to look at.
- There is no tool that presses a hardware button or opens a page: ask the user to navigate, then take the
  screenshot. After a reload the pages start over (the ADVANCED page comes back with nothing selected).
- An empty reply or a refused connection on 3019 means MCP Server is off. `ni-mcp-proxy.socket` then accepts the
  connection and closes it at once.
  Only the user can switch it on, on the device.

Start from the exported files of the build that runs on the device: a script in `Custom` replaces
the whole built-in file, so a copy taken from another version silently reverts what that build changed in it.
That is why the folders are per version. Keep generated overlays (recoloring, the screensavers) as generator scripts and run
them again on the new export instead of merging.

## After a Maschine update: adapting the overlay

What the user sees: Maschine finds
`Custom/<old>` (the version in `EnhancementCustomResourcesVersion`) but no `Custom/<new>`, starts with the built-in
resources and, about 5 seconds after start-up, shows "Your custom scripts were made for <old> and were not loaded.
Adapt them to <new>, or press USE OLD...". The ADVANCED page says `Not loaded: yours are for <old>`.

1. **Export the new version** (EXPORT on the device, or `mcp.py call export_hardware_resources`), then pull the
   three folders. `Built-in/<old>` is on the card
   only if the user exported under the old version, which they normally did to make the overlay:

   ```bash
   scripts/pull.sh ~/mplus Built-in                                   # the new export
   MASCHINE_VERSION=<old> scripts/pull.sh ~/mplus Built-in            # the base
   MASCHINE_VERSION=<old> scripts/pull.sh ~/mplus Custom              # the overlay
   ```

2. **Merge**: `scripts/adapt.py ~/mplus/Built-in/<old> ~/mplus/Built-in/<new> ~/mplus/Custom/<old> ~/mplus/Custom/<new>`.
   `~/mplus/Custom/<new>` must not exist yet. The exit code is 1 if any file needs a look.
   Per file it copies what the update did not touch, drops overlay files equal to the old built-in, merges with
   `git merge-file` where both changed, and lists what needs a look: `CONFLICT` (written as `<file>.conflict`, not
   as `<file>`, so that file is built-in until resolved), `CHECK picture`, `CHECK removed` (the built-in file is
   gone), `CHECK shadows` / `CHECK added` (the overlay's own files), `CHECK no base` (no old export).
3. **Resolve and check**, in this order:
   - each `.conflict`: keep the user's intent on top of the new built-in code, save as `<file>`, delete the `.conflict`;
   - `CHECK added` and every merged script: look for calls into what the update changed. Compare the two exports
     (`diff -ru ~/mplus/Built-in/<old>/Scripts ~/mplus/Built-in/<new>/Scripts`) for removed or renamed functions,
     `NI.HW.*` constants and `require` paths the overlay uses; a merge without conflicts can still call something
     that is gone. Say plainly which files could only be checked this way;
   - `CHECK picture`: same pixel size and frame count as the new built-in picture;
   - `luac -p` on every script.
4. **Push and try**: `scripts/push.sh ~/mplus/Custom/<new>`. A successful load records `<new>` in the registry, so
   the notice does not come back. Take screenshots of the pages the overlay changes and read the journal.
5. Tell the user what changed in the overlay and what you could not verify.

If the user just wants the old overlay back unchanged, USE OLD on the device does step 4 with an unmerged copy.

## What a reload does, and what happens when it fails

RELOAD puts `Custom/<version>` in front of the skin's resource folders, reloads the stylesheets of every controller, then
loads the Lua of every controller again with `Custom` in front of the compiled-in scripts. The journal shows

```
Loading the skin from .../Custom, and the built-in one for the files it does not have
Loading scripts from .../Maschine Resources/Custom
```

- **A script error while the scripts load can crash Maschine.** The intended behavior is a fallback: Maschine logs `The scripts in
  ... did not load, loading the built-in scripts` and loads the compiled-in ones. On the device the fallback
  started and `maschine-headless` then died with SIGSEGV; systemd restarted it, the stored setting applied `Custom`
  again at start-up, and it crashed again, every 9 seconds. The open project is lost.
  - **Start-up guard**: `EnhancementCustomResourcesLoading` is set while an overlay loads and
    cleared after 30 seconds of running with it (or a normal quit). A crash leaves it set, so the next start skips
    the overlay, shows "MASCHINE+ stopped while it ran your custom scripts..." and the page says
    `Not loaded: MASCHINE+ stopped with them`; RELOAD tries again. So one crash per attempt, no loop. A crash or
    power-off within 30 seconds of any reload, for whatever reason, also counts.
  - **Recover** by removing the bad file over ssh (`rm` under `.../Custom/<version>`, `sync`), then RELOAD. Check
    with `systemctl show maschine -p NRestarts` before and after every push.
  - **Prevent**: run `luac -p` on every changed script; wrap anything new that runs at load time (page
    registration, a new component's constructor) in `pcall`, as `examples/screensaver/apply.py` and
    `examples/panel/make_overlay.py` do; tell the user to
    save the project before the first push of a new script.
  - The Lua error and its traceback are in the journal just above the `did not load` line.
- Errors in handlers (timer, buttons) after a successful load were not tried here: guard a per-tick handler with
  `pcall` anyway (`PanelPage:guarded` in the panel example).
- Undefined globals throw (`Trying to use undefined global variable X`): declare with `local`, and `require` what
  you use.
- With the feature off or the device locked, `reload_hardware_scripts` answers `{"ok":true}` and the journal says
  `Loading scripts from Bundle`: the built-in scripts were loaded, not yours. With the overlay it answers
  `"source":"Using Custom/<version>"`. Check the answer after every push.
- After a picture is removed from the overlay, each reload logs `can't load linked resource <picture>` for it until
  Maschine restarts, although no stylesheet names it any more. It does no harm.
- Without a `Custom/<version>` folder, RELOAD loads the built-in resources. Going back is therefore: rename or remove
  `Custom/<version>` and RELOAD, or switch Custom Resources OFF (which reloads the built-in ones itself).
- A broken stylesheet does not fall back. Keep a screenshot loop going while editing styles; if the displays
  become unreadable, remove the file over ssh and reload through MCP.

## Lua: the UX

Entry point of the Maschine+: `Scripts/Maschine/MaschineMH1071/MaschineControllerMH1071.lua`. It derives from the
Maschine Studio / MK3 controller, so most pages come from other folders:

| Folder under `Scripts/` | What |
|---|---|
| `Maschine/MaschineMH1071/` | the controller class (`createPages`, `setupButtonHandler`, `onPadEvent`, `onControllerTimer`, LEDs), its own pages (ADVANCED = `Pages/EnhancementsPage.lua`, power, storage, login, welcome), settings tabs |
| `Maschine/MaschineStudio/`, `Maschine/MaschineMK3/` | the pages it inherits: arranger, mixer, sampling, step, browse, control, quick edit, touch strip |
| `Maschine/Shared/`, `Maschine/Components/`, `Maschine/Helper/` | settings tabs, shared pages and components, model helpers |
| `Shared/` | `Helpers/classy` (classes), `Pages/PageMaschine`, dialogs, `Helpers/MaschineHelper` |

The folders of the other controllers (Jam, Mikro, Komplete Kontrol, ...) are exported too; they matter only
for a controller connected to the device.

How the scripts are built:

- `require "Scripts/Shared/X"` names a file by its path below the folder, without `.lua`. That path is the
  override key.
- Classes: `local class = require 'Scripts/Shared/Helpers/classy'`; `MyPage = class('MyPage', PageMaschine)`;
  `function MyPage:__init(Controller) PageMaschine.__init(self, "MyPage", Controller) ... end`.
- A page builds its widgets in Lua and names them; the stylesheets select those names (`Bar#Name`), style classes
  (`Bar.Class`) and attributes set from Lua (`NI.UTILS.Symbol("tile-selected")` on the Lua side,
  `[tile-selected=true]` in the stylesheet). So a new look for an existing page is usually stylesheet-only, and a
  new element needs both.
- The API to Maschine is the `NI.*` tables (`NI.HW.*` for buttons and LEDs, `NI.DATA.*` for the model, `NI.GUI.*`
  for widgets). `references/lua-api.md` lists its names, and `references/lua.md` says how to find a call's arguments
  in the export and what the scripts' Lua offers (version, libraries, globals, `print`, files and commands). Prefer
  copying a pattern from a neighboring page over inventing a call.
- Text is laid out by hand: `MultilineLabel` does not wrap, so break lines with `\n` to the label's width.
- **`NI.HW.*` constants differ per controller and a missing one is silently `nil`**: `NI.HW.PAGE_SNAKE` exists
  only in the Jam's scripts, and using it on the Maschine+ gave `table index is nil` deep in `PageManager`. Use
  names that `references/lua-api.md` lists, or check `if NI.HW.X then`.
- To add a page: give it a page id, register it in the controller's `createPages`, open it with
  `NHLController:getPageStack():pushPage(id)`, leave with `popPage()`, and `@import` its stylesheet in the skin's
  root. Page ids are a C++ enum, so a new page has to borrow one no page of the controller uses:
  `NI.HW.PAGE_DEMO` is free on the Maschine+ (registration and loading verified; see the example below), and so is
  `NI.HW.PAGE_TAP_TEMPO` (fireplace) and `NI.HW.PAGE_ARPEGGIATOR` (swarm), both verified on the device. A borrowed
  id brings Maschine's defaults for that id with it: see the pad mode and button 1 notes of the panel example.
- Timing and drawing (taken from the built-in scripts; the screensavers and the panel example use them): the
  controller timer calls the active page's `onControllerTimer()`, `updatePadLEDs()` and `updateGroupLEDs()`
  **50 times a second** (measured on the device). Free placement: `Widget:setNoAlign(true)`, then `Widget:setPos(x, y)`; sizes come from the stylesheet.
  Pads: `LEDHelper.setLEDState(LedID, LEDHelper.LS_OFF | LS_DIM | LS_DIM_FLASH | LS_BRIGHT, ColorIndex)` over
  `HardwareControllerBase.PAD_LEDS` (pad 1 is bottom left). The Maschine+ pads use a color lookup table, not free
  RGB: `ColorIndex` is 0-based into `Scripts/Shared/Helpers/LedColors.lua` (0 red, 1 orange, 2 light orange,
  3 warm yellow, 4 yellow, ... 16 white), and `LS_DIM_FLASH` is a steady level between DIM and BRIGHT (from that
  table: about 32 / 52 / 127), so each color has three brightness steps.
- Every input enters the controller through `onSwitchEvent` (buttons and knob touches, `BUTTON_CAP_*`),
  `onPadEvent`, `onEncoderEvent`, `onWheelEvent` and `onTouchEvent` (touch strip). Wrapping these five class methods
  before `ControllerScriptInterface = MaschineControllerMH1071()` sees (and can swallow) all of it; the
  screensavers do this for their idle timer.
- Lua gotcha: `ipairs({ nil, nil })` runs zero times, so a loop over optional values must count (`for i = 1, n`).
- `PageManager:register` `require`s the page's file at once, so module-level functions of a page (like
  `Screensaver.add`) can be called from the controller before the page is ever shown.

`examples/screensaver/` holds screensavers (verified on the device). `Screensaver.lua` is the shared
part: pages register with `Screensaver.add(Name, PageID)`; after `IDLE_SECONDS` (120) without input the controller's
timer opens the one named by `IDLE_SAVER` ("swarm"), both at the top of that file; the first touch closes it and
is swallowed (its release too); `touch .../Custom/<name>.start` over ssh opens one at once, which is how to take
screenshots of one. `apply.py <Built-in/version> <Custom/version> [--fireplace <dir>] [--swarm <dir>]` writes the
overlay for one or both (pages, stylesheets generated from the picture sizes, controller patches, SWARM / FIRE on
buttons 6 / 7 of the ADVANCED page with nothing selected). The pictures come from
`examples/fireplace/make_frames.py` (a modern linear fire, 40 frames) and `examples/swarm/make_sprites.py`
(Pillow and numpy). Neither page added measurable CPU (`maschine-headless` about 82-84 % of one core with and
without). To find runtime errors before you push a new page, run the page on the computer in plain `lua`, with
stubs for `NI`, `NHLController`, `LEDHelper`, `classy` and `PageMaschine`.

**Worked example: a game as a screensaver** (`examples/swarm/SwarmPage.lua`; the Lab page "Add a screensaver"):

- **Sprites and strips.** A sprite is two labels, one per display, `setNoAlign(true)`, made once in `setupScreen`
  and then only shown, hidden and moved: `place(Sprite, X, Y)` takes a position in the 960 x 272 field and puts the
  widget of each display it touches. Its picture is a vertical strip (`animations: N`), the frame chosen by the
  attribute `frame` (`[frame=f3] { animation-index: 3; }`, one rule per frame, written by `apply.py` from
  `sizes.json`). Touch a widget only when its position or frame changed. The starfield is a strip of 64 full-screen
  frames per display.
- **Game loop.** `onControllerTimer()` runs 50 times a second; the game steps on every second call, inside `pcall`
  (`guarded`). State is plain numbers in tables; the step ends by placing the sprites.
- **Pad map.** `padContents()` maps the field to 4 x 4 cells (pad 13 top left), the most important thing per cell
  wins; `updatePadLEDs()` sets `LEDHelper.setLEDState` for each of `HardwareControllerBase.PAD_LEDS`.
- **Bonus target.** A crystal (`Bonus.png`) drawn by `make_sprites.py`; no third-party pictures or marks in sprites.

**Worked example: a plug-in panel** (`examples/panel/`, verified on the device; the Lab page "Add a plug-in panel").
A PANEL button on the plug-in page opens a page that draws the plug-in's front panel
over both displays, with knobs that follow the parameters. `make_overlay.py <Built-in/version> <Custom/version>`
writes it (in place, next to other overlays); `panel_design.py` draws the pictures. What it shows:

- **A new page on an unused page id.** `make_overlay.py` takes the first of `PAGE_DEMO`, `PAGE_TAP_TEMPO`,
  `PAGE_ARPEGGIATOR` that the controller source does not name, registers the page inside `pcall` and stores the id
  in `PanelPage.PageID`.
- **Pad mode.** Maschine decides by page id what the pads do (`getPagePadMode`), and an id it has no rule for gets
  no pads. A page that should play calls `NHLController:setPadMode(NI.HW.PAD_MODE_SOUND)` in `onShow(true)`, when
  `NI.HW.FEATURE.PADS`; the base class restores the page default on hide.
- **Knobs.** `NHLController:setEncoderMode(NI.HW.ENC_MODE_CONTROL)` in `onShow(true)` (`ENC_MODE_NONE` on hide),
  and the eight parameters handed to `self.ParameterHandler:setParameters` and
  `self.Controller.CapacitiveList:assignParametersToCaps`: Maschine then applies the turns itself.
  `NI.DATA.ParameterCache.getParameterByPosition(App, i - 1)` gives the focus plug-in's parameters;
  `MaschineHelper.getModulatedValueNormalized(Param)` the knob position and
  `NI.GUI.ParameterWidgetHelper.getValueString(Param, MaschineHelper.isAutoWriting())` the text.
- **`NI.DATA.ParameterCache.isValid(App)` is false inside `onControllerTimer`** (it is true only during an update):
  do not gate timer polling on it, or the poll never runs.
- **Drawing without rotation.** There is no rotate or line call. A knob is a label with a 64-frame strip, the frame
  chosen by attribute; attribute values must be identifiers (`f12`, not `12`). The background is one picture per
  display on a label with `setNoAlign(true)` and `setPos`; which picture is chosen by another attribute
  (`[panel=zacken]`). Strips with alpha over a background picture draw correctly.
- **A table in the stylesheet.** Custom string properties on an invisible bar (`Bar#PanelTable { panel-zacken: ...; }`)
  read with `Widget:getStringProperty("panel-zacken", "no")`; this works on a widget of a page that is not shown.
- **Overriding a top button of the plug-in page** (`Scripts/Maschine/MaschineMK3/Pages/ControlPageMK3.lua`):
  replace `setupScreenButton4` for the label and add `ControlPageMK3:onScreenButtonDefault(ButtonIdx)`, because in
  the base class (`ControlPageStudio`) button 4 without SHIFT toggles the snapshot lock. Look the new page up with
  `rawget(_G, "PanelPage")` and call it in `pcall`, so the plug-in page survives a page that did not load.
- **Button 1 of an added page.** For some page ids the base class (`PageMaschine.onScreenButton`,
  `updateScreenButtons`) treats button 1 as the pin button. A page that uses button 1 for something else (BACK)
  handles it before calling the base class and does not call the base `updateScreenButtons`.
- No MCP tool presses a button or focuses a slot. To test a page without the user, add a temporary hook to the
  controller's timer that reads a command file from the card, and remove it before handing over.

`EnhancementsPage.lua` is a good first file to read: small, recent, commented, with tiles, buttons 5-8, a knob
and a polled background action.

## Stylesheets and pictures: the UI

The displays are two 480 x 272 screens with a 35 px head row; a screenshot shows them side by side.

- Root of the Maschine+ skin: `stylesheets/Maschine/HW/MaschineMH1071/MaschineMH1071Styles.txt`, a list of
  `@import url("...")`. It pulls in 60 files: its own pages, most of `Maschine/HW/MaschineStudio/` and
  `Shared/HW/MaschineStudio/`, `Maschine/HW/Shared/`, `Shared/HW/Dialogs/`. Follow the imports to find what is in
  use; the other stylesheets belong to the desktop UI and to other controllers.
- **Colors**: `Shared/HW/MaschineStudio/Colors.txt` holds the `@define $colorX rgb(...)` variables most rules
  use. Changing it restyles most of the UI at once; 22 of the 60 files, this one included, carry literal `rgb()`,
  `rgba()` or `#RRGGBB` values. `rgba` alpha is 0-255.
- Syntax is CSS-like: `Type#Name Type.Class[attribute=value] { property: value; }`, `//` comments, `@define`,
  `@import`. Sizes are pixels without a unit. A `Bar` without an explicit size does not grow to fit its children.
- Pictures are named by `image: url("Shared/HW/...png")`, a path below `pictures/`. Many are strips of states
  (`animations: 4;`), stacked in one PNG: keep the size and the number of frames. Tiles and icons are pictures, so a
  color scheme has to recolor them too (280 pictures for the Maschine+ skin).
- Frames from Lua: give the picture `animations: N`, set an attribute from Lua (`Label:setAttribute(Symbol, "f3")`)
  and select the frame with `Label#Name[frame=f3] { animation-index: 3; }`. **Attribute values must be
  identifiers**: `[frame=3]` is a parser error (`Expecting Identifier`) and the rule is dropped. Do not put
  `animation-index` in a more specific rule for the same widget (`Bar#Page Label#Name`): it wins over the attribute
  rules and the picture stops on frame 0. Strips of 40 full-screen frames (480 x 10880 px) load and play fine at
  12.5 frames a second. The `Animation` widget (`animations`, `timer`) plays by itself, but the unit of `timer` is
  not known here.
- **Not skinnable from here**: the 16 group / sound colors (`$color1`.. and the `*-color-palette` properties come
  from Maschine's palette), product artwork in the browser (from the libraries), fonts (only the ones compiled in,
  chosen by `font-name`).

### Recoloring everything

`scripts/recolor.py <Built-in/version> <Custom/version>` maps every color and picture pixel of the Maschine+ skin by brightness
onto a two-color ramp and writes only the changed stylesheets (22) and the pictures (280, 1.7 MB) as an overlay.
The defaults are a green LCD, light panel with dark ink; `--dark` / `--light` set the colors black and white
become, e.g. `--dark 10,8,0 --light 255,176,0` for amber on black. It needs Pillow and numpy in a venv.
It is the template for any skin-wide change: compute from `Built-in`, write to `Custom`, never edit by hand what a
script can regenerate after the next export.

## Device notes

- The card is exFAT, mounted `sync`: writes are slow (about 1 MB/s), so push tar streams, not single files.
  macOS tar adds `._*` files unless `COPYFILE_DISABLE=1` is set (`push.sh` does it).
- busybox tools: `head -n 5`, not `head -5`; no `find -delete`.
- Without ssh, the folder can be edited from a computer with the device in USB storage mode (not tried here); the
  reload still has to happen on the device or through MCP afterwards.

## License and trademarks

This skill and its examples are under the Apache License 2.0. The overlays they write contain changed copies of
Maschine's own exported files, which stay inMusic NI GmbH's and are not under that license. Product names in the
skill are trademarks of their owners: the page "Licenses and trademarks" of Maschine Plus Lab lists them.
