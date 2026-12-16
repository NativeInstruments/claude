---
name: maschine-plus-vst
description: Install third-party (custom) VST plug-ins on a Maschine+ from its SD card - the plug-in on the card (Native Instruments/VST) and its data in the home folder; the scan (RESCAN and LIST under Settings > SYSTEM > ADVANCED > Custom VSTs); a plug-in's programs saved as Maschine sounds by an AI agent through the MCP server. Also debugging a plug-in that does not scan, does not show up, does not load or crashes Maschine (descriptors, journals, dlopen checks, missing libraries, removing the SD card). Use whenever a task is about a custom or third-party VST on the Maschine+ - "install this plug-in on the maschine-plus", "the plug-in does not show up", "u-he/Diva/Zebra on the device", "RESCAN failed". Needs Maschine+ system update 2.4.0 or later; the developer image has no Maschine.
license: Apache-2.0
---

# Custom VST plug-ins on the Maschine+

The **Custom VSTs** feature (Settings > SYSTEM > ADVANCED > "VST" tile, device unlocked) lets Maschine load Linux x86-64
VST3/VST2 plug-ins from `Native Instruments/VST/` on the SD card (`/run/media/mmcblk0p1/Native Instruments/VST/`).
Maschine lists them in the plug-in menu of a sound, and shows their parameters on the knobs in their order, eight to
a page.

**Building a plug-in of your own.** Maschine Plus Lab has a worked example, two VST3 plug-ins (Zacken and Spur): its page
"Create a VST plug-in". Two pages build them: "Build the example plug-ins on
the device" (developer image, CMake preset `host`, copy the bundles to the card, RESCAN) and "Build the example
plug-ins with the SDK" (the Maschine+ SDK on Linux with the preset `maschine-plus`, or the project's Docker container on
macOS and Windows). "Add a plug-in panel" gives a plug-in a page on the displays that draws its front panel (skill
maschine-plus-ui-ux).

Everything here was tried on a Maschine+ with u-he Diva 1.4.8 for Linux.

**What the device needs.** Maschine+ system update 2.4.0 or later, unlocked. Its release image has the scanner
service (`ni-tools`) and the libraries third-party plug-ins need (cairo, the xcb client libraries), and Maschine has the MCP tools `set_custom_vsts`, `rescan_custom_vsts` and `list_custom_vsts`. The **developer
image** carries the libraries but **no Maschine and no NI plug-ins**: nothing on this page applies to it.

## 1. The plug-in: `Native Instruments/VST/`

### Layout

```
VST/
  Diva.vst3/Contents/x86_64-linux/Diva.so      VST3: a bundle, the .so named like the bundle
  Luftikus.so                                   VST2: a plain .so
  SomeVendor/Foo.vst3/...                       one folder level of grouping is allowed for VST3 bundles
  lib/                                          extra libraries for the SCAN only (see "Libraries")
  .descriptors/                                 written by the scan: one JSON per plug-in + .scan-state
```

- Only **Linux x86-64** builds work (no Windows/macOS binaries, no aarch64). CLAP is not scanned.
- Built against **glibc ≤ 2.35** (system updates 2.3.x and 2.4.x). Check on the Mac: `objdump -T x.so | grep -o 'GLIBC_[0-9.]*' | sort -uV | tail -1`.
- Names starting with `.` are ignored. The card is exFAT: no symbolic links on it, and macOS `tar` adds `._*`
  files unless `COPYFILE_DISABLE=1`.
- Copying: the card is mounted `sync` (~1 MB/s). Stream a tar and remount `async` for the transfer:

  ```bash
  COPYFILE_DISABLE=1 tar -C <staging> -cf - Diva.vst3 | ssh root@maschine-plus.local \
    'mount -o remount,async /run/media/mmcblk0p1; tar -C "/run/media/mmcblk0p1/Native Instruments/VST" -xf -; mount -o remount,sync /run/media/mmcblk0p1'
  ```

### The scan

**RESCAN** (Custom VSTs tile, needs the feature ON) shows "Busy... / Scanning Plug-ins" while the system service
`ni-tools` scans `VST/`: for every new or changed plug-in it runs `ni-plugin-info -s -j <dir> <plug-in>` in a
separate process, writes the descriptor to `VST/.descriptors/`, records the result in `VST/.descriptors/.scan-state`,
and Maschine reloads the descriptors: the plug-ins are in the plug-in menu without a restart. Unchanged plug-ins
(same size and mtime of the `.so`) are not scanned again; plug-ins that are gone lose their descriptor.

The same scan without the button (Maschine then needs RESCAN or a restart to read the result):

```bash
ssh root@maschine-plus.local 'busctl --system --timeout=600 call com.nativeinstruments.Tools /com/nativeinstruments/Tools \
  com.nativeinstruments.Tools.Plugins ScanVstDirectory s "/run/media/mmcblk0p1/Native Instruments/VST"'
```

Over MCP (MCP Server on): `set_custom_vsts {"enabled": true|false}` is the
switch (unlocked device only; `set_custom_resources` is the same for Custom Resources), `rescan_custom_vsts` is RESCAN and `list_custom_vsts` is LIST. The last two fail
while the feature is off.

The **LIST** button shows the scan result: one row per plug-in (instrument/effect icon, vendor, name, format) and a
marked row with the reason for every file that could not be scanned. Knob 8 scrolls.

The switch is stored and applied at start on an unlocked device; OFF removes the card's plug-ins from the plug-in
menu at once. Inserting or removing the card while it is ON reloads the descriptors.

### Plug-in data

A plug-in runs inside Maschine, as user `ni-maschine`, with `HOME=/home/ni-maschine`. Its data goes where the vendor's
installer would put it on a Linux desktop, which is almost always below `$HOME`, so it goes **straight into
`/home/ni-maschine`**, as real files owned by `ni-maschine`. The scanner does nothing vendor-specific.

- Inside its own bundle (`Foo.vst3/Contents/Resources`): nothing to do.
- Below `$HOME` (u-he: `~/.u-he/<Product>`): copy it there and `chown -R ni-maschine:ni-maschine` it.
- Fixed system paths (`/usr/share/<Vendor>`, `/opt/...`): read-only rootfs, not supported.

Read the vendor's install script instead of running it: it tells where the data goes. u-he's `install.sh` copies
the product folder to `~/.u-he/<Product>` and links `<Product>.64.so` into a VST3 bundle; the Linux packages carry
no VST2.

```bash
COPYFILE_DISABLE=1 tar -C <staging> -cf - Diva | ssh root@maschine-plus.local \
  'mkdir -p /home/ni-maschine/.u-he && tar -C /home/ni-maschine/.u-he -xf - && chown -R ni-maschine:ni-maschine /home/ni-maschine/.u-he'
```

**When the data is too big for `/home`** (957 MB for everything, check with `df -h /home`): keep the folder elsewhere
and put a link where the plug-in looks (the link is in `/home`, which can hold links; exFAT cannot):

| Target | Space | Trade-off |
|---|---|---|
| the card, e.g. `Native Instruments/VST/Data/<Product>` | the card's | missing while the card is out or in USB storage mode: the plug-in finds no data (it may lose presets it writes then); files are `root:disk`, writable through the `disk` group |
| `/ni/data/<Vendor>/<Product>` (= `/usr/share/Native Instruments/...`, the `/ni` partition, writable without remount) | ~3.9 GB free, shared with NI's own content | always there; not on the card, so not backed up with it |

```bash
ssh root@maschine-plus.local 'mkdir -p /ni/data/u-he && mv /home/ni-maschine/.u-he/Zebra2 /ni/data/u-he/ && \
  chown -R ni-maschine:ni-maschine /ni/data/u-he/Zebra2 && \
  ln -s /ni/data/u-he/Zebra2 /home/ni-maschine/.u-he/Zebra2 && chown -h ni-maschine:ni-maschine /home/ni-maschine/.u-he/Zebra2'
```

Expect data and links in `/home` and `/ni/data` to be gone after a factory reset (not tried).

### Libraries

Maschine runs with file capabilities, so it **ignores `LD_LIBRARY_PATH`**. `VST/lib/` is only put on the scanner's
path: a plug-in that needs a library from there scans fine and then fails to load in Maschine. Libraries a
plug-in needs must be in the image (`/usr/lib`: the image ships the ones custom VSTs commonly link: libxcb, libxcb-shm,
xcb-util, xcb-util-keysyms, libXau, libXdmcp, cairo, freetype, gio) or found through the plug-in's own `RUNPATH`.
Check before copying: `objdump -p x.so | grep NEEDED` on the Mac, then on the device
`find /usr/lib /lib -maxdepth 2 -name <lib>` for each.

## 2. A plug-in's presets

Maschine's browser has no presets for a plug-in from the card. A host can reach a plug-in's presets in two
vendor-neutral ways, and Maschine+ supports neither:

- `.vstpreset` files (`~/.vst3/presets/<Vendor>/<Plugin>/`, the bundle's `Contents/Resources`): their content is
  what Maschine stores as the plug-in state of a VST3, so conversion is a file operation.
- The plug-in's program list (VST3 `IUnitInfo`): load it, select each program, save its state.

`scripts/vst3_programs.py <bundle>` shows what a plug-in offers (run it on the device as `ni-maschine`, see its
header). Of the plug-ins tried, none of Dexed, Diva, Podolski, TripleCheese, Zebra2, Zebralette3 ships a `.vstpreset`;
the u-he plug-ins list 128 empty slots (`Program 0` .. `Program 127`, not their library); Dexed lists the 32
programs of its loaded cartridge. u-he fills those slots from `~/.u-he/<Product>/Presets/<Product>/MIDI Programs/`: up to 128 `.h2p` copied there
become the program list (tested with Diva: `0:0 BS THXish`, `0:1 HS Albert Hall Mini`, ...). The folder ships empty.

There is no button for this on the device: an AI agent does it through Maschine's MCP server (section 3).

## Example: u-he Diva from the Linux package

```bash
# 1. plug-in and data (layout from install.sh), staged on the Mac
mkdir -p stage/Diva.vst3/Contents/x86_64-linux stage/data
tar -xJf Diva_*_Linux.tar.xz                       # into its own empty folder
cp Diva-*/Diva/Diva.64.so stage/Diva.vst3/Contents/x86_64-linux/Diva.so
rsync -a --exclude 'Diva.64.so' --exclude 'dialog*' Diva-*/Diva stage/data/
(cd stage && COPYFILE_DISABLE=1 tar -cf - Diva.vst3) | ssh root@maschine-plus.local \
  'tar -C "/run/media/mmcblk0p1/Native Instruments/VST" -xf -'
(cd stage/data && COPYFILE_DISABLE=1 tar -cf - Diva) | ssh root@maschine-plus.local \
  'mkdir -p /home/ni-maschine/.u-he && tar -C /home/ni-maschine/.u-he -xf - && chown -R ni-maschine:ni-maschine /home/ni-maschine/.u-he'
# 2. RESCAN on the device (or the busctl call): the descriptor
#    u-he_Diva_d39d5b69d6af42fa1234567844695661_desc.json is written, LIST shows Diva
```

Result: Diva is in the plug-in menu; loading it logs `Loading plugin Diva (1.0.0), id = u-he:VST3:INSTR:D39D5B69D6AF42FA1234567844695661` and
`Preset Directory: /home/ni-maschine/.u-he/Diva/Presets/Diva`. Diva's data is 40 MB (Zebra2 70 MB).

**Registration (u-he's commercial plug-ins).** The plug-in has no window on the Maschine+, so its serial cannot be
entered there. Register it on a Linux desktop computer, then copy its registration file from `~/.u-he/<Product>/Support/`
there to `/home/ni-maschine/.u-he/<Product>/Support/` on the device, owned by `ni-maschine`. The free u-he plug-ins need
no registration.

## 3. With an AI agent: a plug-in's programs as Maschine sounds

Switch on Settings > SYSTEM > ADVANCED > MCP Server on the device (only a person can), then use
`http://maschine-plus.local:3019/mcp` (`scripts/mcp.py` calls any tool:
`mcp.py tools`, `mcp.py call <tool> '<json>'`). Check each result before the next step: how long a plug-in takes to
load differs from plug-in to plug-in.

What the MCP server can do today:

- Put presets into the plug-in's program list where the plug-in allows it (u-he: copy up to 128 `.h2p` into
  `MIDI Programs`, section 2), load the plug-in (`add_plugin`) and step through the programs (`set_parameter` on its
  program parameter, if Maschine lists it: check with `get_parameters`). Set the program by `value`: program k is
  k/`steps` (`steps` from `get_parameters`). Read its name back with `get_parameters`, because the reply of
  `set_parameter` can show the previous one, and a plug-in that formats only its current value lists that one
  program in `choices` (the maschine-plus-mcp skill, "Setting plug-in parameters").
- `save_sound {"path": ".../User Content/<Product>/<name>.mxsnd"}` saves the sound with the plug-in's state as a
  Maschine **sound**: in the browser's user section under Sounds.

## Debugging

Work from the outside in: did the scan find it, does Maschine know it, does it load, does it find its data.

| Symptom | Look at |
|---|---|
| RESCAN fails / not in LIST | `journalctl -u ni-tools`; the plug-in's entry in `VST/.descriptors/.scan-state` (`"failure"` holds ni-plugin-info's last lines); the LIST page reason |
| In LIST but not in the plug-in menu | Custom VSTs ON and device unlocked; a descriptor in `VST/.descriptors/` whose `fileName` exists; RESCAN again (it reloads the descriptors) or restart Maschine |
| In the plug-in menu, does not load / no sound | `journalctl -u maschine` for `Loading plugin <Name>` (a real load) and `Create VST3 module failed` (dlopen failed, reason dropped); dlopen check below |
| Loads but no presets/wavetables, demo mode (crackle) | its data folder (`ls -la /home/ni-maschine/.u-he/`: owner `ni-maschine`, a link's target present), the registration file (above), permissions (card files are `root:disk`, `ni-maschine` is in `disk`) |
| Maschine restarts when the card is removed / in USB storage mode | expected for now (below) |

Commands:

```bash
# scan result of one plug-in
ssh root@maschine-plus.local 'cd "/run/media/mmcblk0p1/Native Instruments/VST/.descriptors"; ls; \
  python3 -c "import json;[print(k,v) for k,v in json.load(open(\".scan-state\")).items()]"'
# scan one plug-in by hand, with the full output
ssh root@maschine-plus.local 'mkdir -p /tmp/s && ni-plugin-info -s -j /tmp/s "/run/media/mmcblk0p1/Native Instruments/VST/Diva.vst3"; ls /tmp/s'
# Maschine's view
ssh root@maschine-plus.local 'journalctl -u maschine --since "-10min" | grep -v "trace\]" | grep -i -E "plugin|vst|descriptor"'
# Maschine's own log file (the same, plus more context)
ssh root@maschine-plus.local 'tail -n 200 "/home/ni-maschine/.local/share/Native Instruments/Maschine 3.log"'
# does the library load at all (missing symbols/libraries show here, Maschine drops the reason)
ssh root@maschine-plus.local 'python3 -c "import ctypes;ctypes.CDLL(\"/run/media/mmcblk0p1/Native Instruments/VST/Diva.vst3/Contents/x86_64-linux/Diva.so\");print(\"ok\")"'
# is it loaded in the running Maschine
ssh root@maschine-plus.local 'grep -c Diva.so /proc/$(pidof maschine-headless)/maps'
```

The python dlopen runs as root without Maschine's secure-execution mode; if it passes but Maschine fails, suspect a
library that only `LD_LIBRARY_PATH` (or `VST/lib`) made findable.

### Known limits

- **Card removal / USB storage mode with a plug-in from the card loaded crashes Maschine (SIGBUS)**: its code is
  mapped from the card, and the next page that is not in memory cannot be read. USB storage mode keeps the project
  and its plug-ins loaded. Remove the card's plug-ins from the project first.
- The plug-in has no window on the device: settings that only its GUI can change (license entry, preferences) have
  to come as files (u-he's registration: the Diva example).

## NKS

A plug-in that supports NKS (Native Kontrol Standard) is integrated more closely with Maschine+: parameter pages
that name, group and order its parameters on the knobs, presets in the browser sorted by categories and tags, and
audio previews of the presets. NKS is available to plug-in developers through Native Instruments' partner programs:
a developer who is interested writes to 3rd-party-developers@native-instruments.com for information about them.

## License and trademarks

This skill is under the Apache License 2.0. Product names in it are trademarks of their owners: the page
"Licenses and trademarks" of Maschine Plus Lab lists them.
