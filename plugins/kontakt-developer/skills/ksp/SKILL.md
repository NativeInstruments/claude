---
name: ksp
description: Write KSP (Kontakt Script Processor) — Kontakt's instrument scripting language. Covers syntax, variables, callbacks, control flow, and all built-in commands, variables and constants (events, MIDI, UI widgets and control parameters, engine parameters, zones, groups, load/save, MIDI object, MIR, multi script, MPE / MIDI 2.0 note expression and high-resolution values). Use when writing, editing, reviewing or debugging KSP code — Script Editor scripts, `on init`/`on note` callbacks, `$CONTROL_PAR_*`/`$ENGINE_PAR_*` usage — when planning an update to a released Kontakt instrument, or when the user mentions KSP or Kontakt scripting. For Komplete UI (kscript) interfaces use the komplete-script skill instead.
---

# KSP (Kontakt Script Processor)

Condensed from the official KSP Reference Manual
(https://docs.native-instruments.com/online-guides/ksp-manual/en/), plus
runtime behaviour the manual leaves out. Never write KSP from memory — ground every
command, constant and argument order in the references below.

## Reference files — load on demand

| File | When to read |
|---|---|
| `references/language.md` | **Always.** Syntax, declarations, persistence, operators/math, control flow, functions, callbacks, arrays, timing/listener, async model, preprocessor, PGS, general built-ins. |
| `references/events.md` | Note/event handling: `play_note`, `change_*`, event parameters and marks, sending MIDI, MIDI 2.0 high-resolution values (`~CC_VALUE`, `~EVENT_VELOCITY`, real-value `set_controller`/`play_note`) [8.16+], groups, Kontakt keyboard. |
| `references/ui.md` | Performance view: `ui_*` widgets, UI commands, `$CONTROL_PAR_*`, picture `.txt` format. |
| `references/engine.md` | `set/get_engine_par`, all `$ENGINE_PAR_*` per module/effect, effect/filter/modulator type constants. |
| `references/zones.md` | Zones, user zones, `$ZONE_PAR_*`, `$LOOP_PAR_*`, slices. |
| `references/files-midi-mir.md` | `.nka` load/save, IR loading, folders, MIDI object (`mf_*`), MIR (`detect_*`), resource container layout. |
| `references/multi-script.md` | Multi scripts (`on midi_in`, raw MIDI). |
| `references/note-expression.md` | MPE / MIDI 2.0 per-note expression [8.16+]: `on note_{volume,pan,tuning,expression,brightness,timbre}`, `send_note_*`, `consume_event()`, MIDI 2.0 per-note controllers, child notes (`set_event_parent`, `children_of`, `descendants_of`) and inheritance, note events in Tool scripts. |
| `references/runtime.md` | Execution model: callback interleaving at `wait()`, re-entrancy, cancelling long work, performance costs. Read for sequencers, long loops, heavy UI or engine updates, timing bugs. |
| `references/updates.md` | **Before changing a released instrument's** declarations, persistent variables, widget ranges, menu items, automation IDs or widget order. |
| `references/nks.md` | Komplete Kontrol / Maschine (NKS) integration: which widgets to automate, automation names and value strings, NKS2 parameter info and page navigation (`set_nks_nav_*`) [7.6+], NKS1 controller pages (`set_controller_pages`) [7.6+], Light Guide colors, key types and names. |
| `references/debugging.md` | Finding bugs: logging, watching variables, profiling, test scripts in other slots, dumping state to a file. |

## Reference conventions

- `[x.y+]` — added in Kontakt x.y. Untagged = older (≤5.8) or not dated by the manual.
- `$PREFIX_{A,B}` — shorthand for `$PREFIX_A`, `$PREFIX_B`. Always write the expanded full name in code.
- `engine.md` lists names without `$ENGINE_PAR_`, `ui.md`'s control parameter section without `$CONTROL_PAR_`; always add the prefix in code.
- `<µs>` microseconds, ticks at 960 PPQ, tune in millicents, volume in millidecibels, engine values 0…1000000.

## Version discipline

If the instrument targets an older Kontakt (ask, or read `kontaktTargetVersion` in
`Resources/info/library.json`), don't use anything tagged newer than that version.

## Vanilla KSP vs. SublimeKSP

Much KSP found online is written for the SublimeKSP preprocessor (`family`, `local`
variables, functions with parameters/return values, `for` loops, `macro`, `import`,
`const` blocks, `define`). Kontakt itself rejects these. Write vanilla KSP as documented
here unless the project already uses SublimeKSP — then say which constructs depend on it.

## Hard rules

1. **Never invent API.** Every command, argument order, built-in variable and constant must
   appear in a reference file. If it is not there, say so instead of guessing.
2. All `declare` statements go in `on init`, each above the first line that uses the
   variable (`on init` is read top to bottom); functions are declared above their first
   `call`. `call` is not allowed in `on init`: inline that code, or move the work to
   `on persistence_changed`.
3. Never mix integer and real values in one expression; convert with `int()`/`real()`.
4. Respect callback restrictions noted per command (init-only, note-callback-only, not in
   init, async outside init).
5. For an instrument that has shipped, read `references/updates.md` before touching
   anything users' projects, snapshots, automation or MIDI learn depend on.
6. KSP is compiled in Kontakt's Script Editor (Apply). Ask the user for the compiler's error
   or warning text if a script fails, then fix against the references.
