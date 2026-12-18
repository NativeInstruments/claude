# kontakt-developer

Claude Code plugin for developing Kontakt instruments and tools.

## Install

```
/plugin install kontakt-developer@native-instruments
```

See the [marketplace README](../../README.md) for adding the marketplace first.

## Prerequisite

This plugin covers the **Kontakt layer** only. The kscript language itself lives in
[`komplete-script`](../komplete-script/README.md) — install it too:

```
/plugin install komplete-script@native-instruments
```

Without it this plugin's `komplete-script` skill has no language reference to load and will tell
you to install it rather than writing kscript.

## Commands

### `/setup-mcp [port]`

Registers Kontakt's MCP server with Claude Code so the `komplete-script` dev loop
can talk to a running Kontakt instance.

- **`port`** (optional) — port the Kontakt MCP server listens on. Defaults to `3006`
  if omitted or not a valid integer.

If a server named `kontakt` already exists, you'll be asked whether to overwrite it.

## Skills

Skills load automatically when relevant; no command needed.

### `komplete-script`

The Kontakt-specific layer of Komplete UI: KSP control binding, the built-in `kontakt`
package, the optional Kontakt Controls package, resource-container layout,
`kontaktTargetVersion` and its mapping to a kscript language version, and the Kontakt MCP
dev loop.

Triggers when you build, edit or debug a Kontakt instrument UI, work on an `.nki` or its
`komplete_scripts` folder, or mention KSP / Kontakt Controls.

It loads `komplete-script:language` first for the language itself.

### `ksp`

The KSP (Kontakt Script Processor) language: syntax, variables, callbacks, control flow and
the built-in commands, variables and constants, condensed from the official
[KSP Reference Manual](https://docs.native-instruments.com/online-guides/ksp-manual/en/), plus runtime behaviour the manual leaves out (edge cases, execution model,
performance). Topic references (events, UI, engine parameters, zones, files/MIDI/MIR,
multi script, MPE / MIDI 2.0 note expression and high-resolution values, runtime, debugging,
updating a released instrument, NKS2) load on demand. Commands and constants carry `[x.y+]` tags for the Kontakt version that added them.

Triggers when you write, edit, review or debug KSP code, plan an update to a released
instrument, or mention Kontakt scripting.
