# maschine-plus

Claude Code plugin for the Maschine+: writing your own software for it, making music on it through Maschine's
MCP server, customizing its UI, and installing third-party VST plug-ins on it.

## Install

```
/plugin install maschine-plus@native-instruments
```

See the [marketplace README](../../README.md) for adding the marketplace first.

If you installed these skills from `maschine-plus-skills.zip`, delete the folders `maschine-plus-dev`,
`maschine-plus-mcp`, `maschine-plus-ui-ux` and `maschine-plus-vst` from `~/.claude/skills` first. Otherwise
Claude Code has each skill twice.

## Requirements

- A Maschine+ with system update 2.4.0 or later, reachable as `maschine-plus.local` over Ethernet, Wi-Fi or USB.
- For the work through Maschine: **MCP Server** switched on under Settings > SYSTEM > ADVANCED.
- For the work on the system (files, plug-ins, scripts): **SSH Access** switched on as well.

## Commands

### `/setup-mcp [host]`

Registers Maschine's MCP server on a Maschine+ with Claude Code, as `maschine-plus` in your user scope, so Claude
Code can call its tools directly. The skills work without it: their scripts talk to the server themselves.

- **`host`** (optional) — the device's host name or IP address. Defaults to `maschine-plus.local`.

It first checks that the server answers on port 3019. If a server named `maschine-plus` already exists with another
URL, you'll be asked whether to replace it. With kontakt-developer installed too, type `/maschine-plus:setup-mcp`.

## Skills

Skills load automatically when relevant; no command needed.

### `maschine-plus-dev`

Your own software on the Maschine+: telling the release image from the developer image, the hardware and the
real-time kernel, audio and MIDI, the displays, controls and LEDs, the system services, which languages run on
which image, and moving a program from the developer image to the internal storage.

Triggers on requests such as "write a synth for the Maschine+", "draw on the displays" or "read the pads".

### `maschine-plus-mcp`

Music on the Maschine+ through Maschine's MCP server, and the Maschine Expansions for it: every expansion by genre,
style and mood, which of them you own and have installed, and what NI's demo projects do in each genre (tempo,
keys, drum patterns, song forms, sounds, effect chains).

Triggers on requests such as "make a house beat on the Maschine+" or "which expansion fits dark lo-fi".

### `maschine-plus-ui-ux`

How the Maschine+ looks and behaves, changed through Custom Resources: the hardware Lua scripts, the stylesheets
and the display pictures that Maschine exports to the SD card. Covers writing an overlay, reloading it, screenshots
of the displays, and carrying an overlay over to a new Maschine version. Its `scripts/mcp.py` is the command-line
MCP client the other skills use too.

Triggers on requests such as "change the color scheme" or "make button X do Y on the device".

### `maschine-plus-vst`

Third-party VST plug-ins from the SD card (Custom VSTs): where the plug-in and its data go, the scan, and what to
check when a plug-in does not show up or does not load.

Triggers on requests such as "install this plug-in on the Maschine+" or "the plug-in does not show up".
