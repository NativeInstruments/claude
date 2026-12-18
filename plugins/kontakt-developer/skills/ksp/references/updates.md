<!-- Rules for changing an instrument that users already have, not covered by the reference manual -->

# Updating a released instrument

Users' DAW projects, snapshots, host automation and MIDI learn store values by variable name, widget order and index. A change to any of those in an update silently breaks existing user data, without an error. Check every item below against the diff before the update ships.

## Persistent variables

- **Keep names.** Saved values are matched by name; a renamed persistent variable loses users' data. In SublimeKSP projects, renaming a `family` renames every persistent variable in it.
- **Keep types.** Changing a variable's type (e.g. `%params` → `?params`) is the same as removing it; nothing is converted.
- **Grow arrays, never shrink them.** Old values load into the leading elements of a larger array. This applies to persistent `ui_table` and `ui_xy` too; `set_table_steps_shown()` only changes what is visible, so a table can be declared larger than it shows.
- **Adding** new persistent variables is safe.
- Size parameter arrays generously in the first release so later versions can append (arrays allow up to 1000000 elements).
- **Flat preset arrays with fixed offsets** (block A at 0, block B at 600, …): put new data in a new block above the highest used offset. Widening a block, or inserting rows into a 2-D layout flattened row by row, shifts every later offset and breaks all saved presets, and any stored index that points into the array.
- **Data version:** keep a persistent version variable and migrate step by step in `on persistence_changed` (v1 → v2 → v3 …), writing explicit defaults into newly added regions. An appended region's old contents can't be told apart from real data (`.nka` loads fill missing values with 0, see `files-midi-mir.md`), so gate on the version.

## Widgets

- **Keep ranges of automatable widgets, neither widening nor narrowing them.** Host automation is stored normalized to 0…1, so a new range changes what every saved automation point means: widening 0…100 to 0…200 turns a point saved at 50 into 100. Restored persistent values are also clamped to the new range.
- **Append `ui_menu` items, never insert.** The saved state holds the index, so an inserted item shifts users' selections.
- **Keep automation IDs.** Never reassign one; give new widgets new IDs.
- **Keep UI IDs out of persistent data.** IDs shift when declarations change (`ui.md` → UI IDs).

## MIDI learn

KSP has no command for MIDI learn assignments, and they are indexed **per script slot, per widget type, by declaration order** (ordinary variables don't count).
- Swapping the declarations of two knobs swaps which knob a learned CC drives.
- Inserting a widget of a different type (a slider between knobs) is harmless.
- **Append new widgets after all existing widgets of the same type.**
- In `.nckp` performance views widgets are nested in panels; adding one inside a nested panel shifts the assignments of every later widget of that type. The same applies to declarations moved above `load_performance_view()`.
- `$CONTROL_PAR_ALLOW_AUTOMATION` = 0 blocks both host automation and MIDI learn. Creator Tools' GUI Designer has separate settings (`hostAutomation`, `disableUserAssign`), so a `.nckp` widget can be MIDI-learnable without host automation.

## Compatibility

- An NKI saved in a newer Kontakt doesn't open in an older one. A command the running Kontakt doesn't know makes the script fail to compile. Respect the instrument's target version (SKILL.md → Version discipline).
- Kontakt 8.16 reserves `~EVENT_VELOCITY`, `~CC_VALUE`, `~POLY_AT_VALUE`, `~RPN_VALUE` and `~NC_VALUE` (`events.md` → High-resolution values). A shipped script that declares a variable with one of these exact names (case-sensitive) stops compiling in 8.16. Rename it; a renamed persistent variable loses its saved values (see Persistent variables).
