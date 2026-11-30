<!-- Condensed from the KSP Reference Manual: User Interface Widgets, User Interface Commands, Control Parameters -->

# KSP UI: widgets, commands, control parameters

`<ui-id>` = numeric UI ID from `get_ui_id(<var>)`. `<var>` = widget variable itself (`$knob`).
Grid units: x 0…6, y 0…16. Pixel area max 1000×750.

## Widgets (declare in `on init`)

| Declaration | Notes |
|---|---|
| `declare ui_button $n` | Callback on mouse up. Not automatable/MIDI-learnable. |
| `declare ui_switch $n` | Callback on mouse down. Automatable. |
| `declare ui_knob $n (<min>, <max>, <display-ratio>)` | Value shown = value / display-ratio. |
| `declare ui_slider $n (<min>, <max>)` | |
| `declare ui_value_edit $n (<min>, <max>, <display-ratio>)` | Number box. `$VALUE_EDIT_MODE_NOTE_NAMES` as ratio shows note names. |
| `declare ui_menu $n` | Fill with `add_menu_item()`. |
| `declare ui_label $n (<grid-w 1…6>, <grid-h 1…16>)` | Text/image. |
| `declare ui_text_edit @n` | String variable. |
| `declare ui_table %n[<cols ≤128>] (<grid-w>, <grid-h>, <range>)` | Negative range → bipolar. |
| `declare ui_xy ?n[<size ≤32>]` | 2 elements per cursor (even idx = X, odd = Y), range 0.0…1.0, max 16 cursors. |
| `declare ui_file_selector $n` | |
| `declare ui_level_meter $n` | Shows bus/main output levels or comp/limiter gain reduction. |
| `declare ui_waveform $n (<grid-w>, <grid-h>)` | Shows a zone (`attach_zone`), optional slices/table/MIDI drag. |
| `declare ui_wavetable $n` [6.0+] | Shows a wavetable zone (`$CONTROL_PAR_WT_ZONE`). |
| `declare ui_panel $n` [6.1+] | Container, no size. Children (via `$CONTROL_PAR_PARENT_PANEL`) positioned relative to panel; hide/pos/z-layer apply to all. Nestable; child panels draw above parents. |
| `declare ui_mouse_area $n` [6.2+] | Invisible drag-and-drop target (audio WAV/AIF/AIFF/NCW, MIDI, NKA). |

Max 999 widgets per type (except file selector).

Behaviour the manual doesn't spell out:
- Widget values are clamped to the declared range, restored persistent values included.
- `ui_menu`: the variable holds the item's **value**. `$menu := 5` selects the first item whose value is 5; `set_control_par(get_ui_id($menu), $CONTROL_PAR_VALUE, 5)` selects the item at **index** 5.
- `ui_label`: grid height 1 makes it single-line, and `add_text_line()` / `$CONTROL_PAR_TEXTLINE` then replace the text like `set_text()`. With height > 1 they append. Resizing in pixels later doesn't change this.
- A negative display ratio (e.g. `ui_knob $k (0, 1000, -10)`) shows the value negated, with the decimal places subtracted rather than added.
- `ui_file_selector` can't be styled at all (font, colours, icons, scrollbar), which is why products build custom browsers. KSP can't list folders, so a custom browser needs a prebuilt `.nka` index (see `files-midi-mir.md`).
- Hiding one `ui_panel` is far cheaper than hiding its widgets one by one.
- Continuous UI writes from `on listener` (moving a widget, at least) kick a `ui_text_edit` out of text entry. Pause them while the user is typing.
- Headless Kontakt (`$NI_KONTAKT_IS_HEADLESS`, e.g. Maschine+): skip building and updating the UI, in fast callbacks too.
- Performance-view graphics scale up blurry at higher Kontakt zoom levels; Komplete UI supports SVG and @2x assets.

## UI IDs

IDs count every declaration, not only widgets (see `get_ui_id()` below).
- A widget's ID changes whenever anything declared before it changes: reordering, inserting or removing any earlier declaration (an ordinary variable too), or moving `load_performance_view()`, which declares its widgets where it is called.
- `get_ui_id(<first>) + <i>` is valid only for widgets declared consecutively with nothing in between. `.nckp` widgets keep their order, so place related widgets consecutively in their panel.
- Never store UI IDs in persistent variables; look them up with `get_ui_id()` at runtime.
- To find which widget of a family fired without a `select` block: tag each with its index in `$CONTROL_PAR_CUSTOM_ID` [7.6+], then read `get_control_par($NI_UI_ID, $CONTROL_PAR_CUSTOM_ID)` in the callback.

## UI commands

Widget setup:
- `make_perfview` — enable performance view for this slot. init only. Not with `load_performance_view`.
- `load_performance_view(<filename>)` [6.1+] — load Creator Tools `.nckp` from resource container `performance_view/` (no extension). init only, one per slot. Contained widgets usable as if declared, and declared exactly where the call stands: keep it at the top of `on init` so later declarations don't shift its widgets' UI IDs.
- `expose_controls` [8.0+] — expose all widgets of all 5 slots to Komplete UI by identifier (name without type sigil; first slot wins on clash). init only.
- `set_script_title(<text>)`
- `set_ui_height(<1…8 grid>)`, `set_ui_height_px(<50…750>)`, `set_ui_width_px(<633…1000>)` — init only.
- `set_ui_color(<hex>)` — performance view background, e.g. `0FF0000H`.
- `set_skin_offset(<px>)` — offset background picture (one tall image for several slots).
- `get_font_id(<file-name>)` [6.0+] — custom bitmap font from `pictures/` PNG (no ext). init only. Use as `$CONTROL_PAR_FONT_TYPE` value.

Position / visibility:
- `move_control(<var>, <x>, <y>)` — grid units; `(0, 0)` hides.
- `move_control_px(<var>, <x>, <y>)` — pixels. Grid→px: x=(g-1)*92+66, y=(g-1)*21+2, w=g*92-5, h=g*21-3.
  Pixel and grid params cannot be mixed on one widget. Both cost more CPU outside init.
- `hide_part(<var>, <hide-mask>)` — `$HIDE_PART_*` constants (see `$CONTROL_PAR_HIDE`).

Text / labels:
- `set_text(<var>, <text>)` — label text, or display name of knob/button/switch/value_edit.
- `add_text_line(<label>, <text>)` — append line to ui_label.
- `set_control_help(<var>, <text>)` — info pane hover text (≤320 chars).
- `set_knob_label(<var>, <text>)`, `set_knob_unit(<var>, $KNOB_UNIT_*)`, `set_knob_defval(<var>, <value>)` (slider: use `$CONTROL_PAR_DEFAULT_VALUE`).
- `set_table_steps_shown(<table>, <num>)` — visible ui_table columns.

Menus (`<index>` = add order, fixed after init):
- `add_menu_item(<menu>, <text>, <value>)` — init only.
- `get_menu_item_str(<ui-id>, <index>)`, `get_menu_item_value(<ui-id>, <index>)`, `get_menu_item_visibility(<ui-id>, <index>)`
- `set_menu_item_str(<ui-id>, <index>, <text>)`, `set_menu_item_value(<ui-id>, <index>, <value>)`, `set_menu_item_visibility(<ui-id>, <index>, <0|1>)`
- `get_control_par(<ui-id>, $CONTROL_PAR_VALUE)` on a menu returns selected **index**, not value.

Generic control parameter access:
- `get_ui_id(<var>)` — UI IDs start at 32768, assigned in declaration order to all variables (non-widget IDs unusable with control-par commands).
- `set_control_par(<ui-id>, <par>, <value>)`, `get_control_par(<ui-id>, <par>)`
- `set_control_par_str(...)`, `get_control_par_str(...)` — string variant.
- `set_control_par_arr(<ui-id>, <par>, <value>, <index>)`, `get_control_par_arr(<ui-id>, <par>, <index>)` — per-element (ui_xy cursors).
- `set_control_par_str_arr(...)`, `get_control_par_str_arr(...)`; `set_control_par_real_arr(...)`, `get_control_par_real_arr(...)` [7.1+] (xy cursor values).

File selector (only in its `on ui_control`):
- `fs_get_filename(<ui-id>, <0 name | 1 name+ext | 2 full path>)`
- `fs_navigate(<ui-id>, <0 prev | 1 next>)` — selects and fires callback.
Always use `/` in paths.

Level meter / waveform:
- `attach_level_meter(<ui-id>, <group>, <slot>, <channel 0…15>, <generic>)` — group/slot `-1` if unused; generic: `$NI_LEVEL_METER_{MAIN,GROUP,INSERT}` or bus `0…15`.
- `attach_zone(<waveform>, <zone-id>, <flags>)` — flags `.or.`-combined: `$UI_WAVEFORM_{USE_SLICES,USE_TABLE,TABLE_IS_BIPOLAR,USE_MIDI_DRAG}` (table/drag need slices).
- `get_ui_wf_property(<waveform>, <prop>, <index>)`, `set_ui_wf_property(<waveform>, <prop>, <index>, <value>)` — props: `$UI_WF_PROP_{PLAY_CURSOR,FLAGS,TABLE_VAL,TABLE_IDX_HIGHLIGHT,MIDI_DRAG_START_NOTE}` (cursor in µs); index = slice.

## Control parameters (`$CONTROL_PAR_*`)

**Names below omit the `$CONTROL_PAR_` prefix** — `POS_X` means `$CONTROL_PAR_POS_X`. Other constants are written in full.
"get" = read-only (`get_control_par` only). Colors are hex ints (`0FF0000H`); alpha 0…255.

General / layout:
- `NONE`; `CUSTOM_ID` [7.6+] (free per-widget tag); `TYPE` [7.6+] get → `$NI_CONTROL_TYPE_{NONE,BUTTON,KNOB,MENU,VALUE_EDIT,LABEL,TABLE,WAVEFORM,WAVETABLE,SLIDER,TEXT_EDIT,FILE_SELECTOR,SWITCH,XY,LEVEL_METER,MOUSE_AREA,PANEL}`
- `POS_X`, `POS_Y`, `WIDTH`, `HEIGHT` (px); `GRID_X`, `GRID_Y`, `GRID_WIDTH`, `GRID_HEIGHT` (grid)
- `HIDE` — `$HIDE_PART_BG` (knob/label/value_edit/table bg), `$HIDE_PART_VALUE` (knob, table [6.3+]), `$HIDE_PART_TITLE` (knob), `$HIDE_PART_MOD_LIGHT` (knob), `$HIDE_PART_CURSOR` (xy cursor, via `_arr`), `$HIDE_PART_NOTHING`, `$HIDE_WHOLE_CONTROL`
- `PICTURE` (string; filename in resource container `pictures/`, no ext), `PICTURE_STATE` (label/table/value_edit/xy)
- `PARENT_PANEL` [6.1+] — panel UI ID; one parent per widget.
- `Z_LAYER` — `-1` background, `0` default, `1` foreground. Within layer, by type (top→bottom): mouse area, text edit, xy, table, menu, value edit, button, switch, slider, knob, label, level meter, wavetable, waveform, file selector; then declaration order.

Picture `.txt` sidecar (same name as PNG; trailing empty line; CRLF). After changing it, press Apply in the Script Editor to reload images:
```
Has Alpha Channel: yes
Number of Animations: 6
Horizontal Animation: no
Vertical Resizable: no
Horizontal Resizable: no
Fixed Top: 0
Fixed Bottom: 0
Fixed Left: 0
Fixed Right: 0
```

Values:
- `MIN_VALUE`, `MAX_VALUE` (get; knob/slider/value_edit)
- `VALUE` — setting does **not** fire the UI callback.
- `DEFAULT_VALUE` — Ctrl/Cmd-click reset (knob, slider).

Text:
- `TEXT`, `TEXTLINE` (append), `IDENTIFIER` (get_str; name w/o sigil), `HELP`, `LABEL` (knob/slider/switch/xy; host automation value string), `SHORT_NAME`, `UNIT` (`$KNOB_UNIT_*`)
- `FONT_TYPE` (0…25 factory, or `get_font_id()`); per-state [6.0+]: `FONT_TYPE_{ON,OFF_PRESSED,ON_PRESSED,OFF_HOVER,ON_HOVER}`
- `DISABLE_TEXT_SHIFTING` [6.0+], `TEXTPOS_Y` (px), `TEXT_ALIGNMENT` (0 left, 1 center, 2 right)

Automation (init only; knob/slider/switch/xy cursors — xy via `_arr`):
- `ALLOW_AUTOMATION` (0/1), `AUTOMATION_NAME` (str), `AUTOMATION_ID` (0…2047)
- Only widgets with an `AUTOMATION_ID` are host-automatable. IDs must be unique per instrument across all script slots. Assigning IDs to a very large number of widgets slows instrument loading.
- IDs set from KSP are not stored in the NKI [5.6+]: removing the line removes the assignment. IDs assigned by dragging in Kontakt's Host Automation window are stored in the NKI and only removable by hand. KSP-assigned IDs can't be edited in the Automation tab, and min/max scaling isn't available for them.
- A widget can be automatable (`ALLOW_AUTOMATION` = 1, MIDI-CC controllable) without an automation ID, e.g. trigger buttons that should respond to MIDI but not to host automation.
- `ALLOW_AUTOMATION` = 0 also blocks MIDI learn. MIDI learn assignments depend on widget declaration order; see `updates.md`.
- Which widgets to make automatable, naming, value strings (`LABEL`), NKS2 parameter info (`NKS_*`, `SHORT_NAME`) and page navigation: `nks.md`.

Key modifiers (get; 1 if held during click; not menu/value_edit): `KEY_SHIFT`, `KEY_ALT`, `KEY_CONTROL` (mouse_area [7.0+]).

Instrument icon / wallpaper (use as `<ui-id>`):
- `$INST_ICON_ID` — `HIDE`, `PICTURE`.
- `$INST_WALLPAPER_ID` — `PICTURE` (init only, resource container only, last slot wins).

Per widget:
- file_selector: `BASEPATH` (any callback), `COLUMN_WIDTH` (init), `FILEPATH` (init; subpath of basepath), `FILE_TYPE` (init; `$NI_FILE_TYPE_{MIDI,AUDIO,ARRAY}`)
- label: `DND_BEHAVIOUR` (1 = drag-export MIDI object), `MIDI_EXPORT_AREA_IDX` [6.4+] (0…511)
- level_meter: `BG_COLOR`, `OFF_COLOR`, `ON_COLOR`, `OVERLOAD_COLOR`, `PEAK_COLOR`, `VERTICAL` (0/1), `RANGE_MIN`/`RANGE_MAX` [6.6+] (default 0…1000000; max<min inverts)
- menu: `NUM_ITEMS` (get), `SELECTED_ITEM_IDX` (get)
- mouse_area: `DND_ACCEPT_{AUDIO,MIDI,ARRAY}` → `$NI_DND_ACCEPT_{NONE,ONE,MULTIPLE}`; `RECEIVE_DRAG_EVENTS` (0 drop only, 1 also drag). In callback: `$NI_MOUSE_EVENT_TYPE` = `$NI_MOUSE_EVENT_TYPE_{DROP,DRAG}`; `$NI_MOUSE_OVER_CONTROL` 1 enter / 0 leave; dropped paths in `!NI_DND_ITEMS_{AUDIO,MIDI,ARRAY}`.
- slider: `MOUSE_BEHAVIOUR` (-5000…5000; negative vertical, positive horizontal; 0 = Kontakt default). Larger magnitude = faster. Drag distance for the full range: `D = (size − 1) * 2000 / abs(value)` px, with `size` the slider's length along the drag axis (±1000 → about twice the slider's length). For a scrollbar thumb, solve for `D` = track length − thumb length and recompute when the list length changes.
- table: `$NI_CONTROL_PAR_IDX` (column that fired callback), `BAR_COLOR`, `ZERO_LINE_COLOR`
- value_edit: `SHOW_ARROWS` (0/1), `VALUEPOS_Y`
- waveform: `WF_VIS_MODE` [6.1+] (`$NI_WF_VIS_MODE_{1,2,3}` = default, x-ray, x-ray filled), `BG_COLOR`, `BG_ALPHA`, `WAVE_COLOR`, `WAVE_CURSOR_COLOR`, `SLICEMARKERS_COLOR`
- wavetable [6.0+]: `WT_ZONE` (zone ID), `WT_VIS_MODE` (`$NI_WT_VIS_{2D,3D}`), `PARALLAX_{X,Y}` (±1000000, 3D), `WAVE_COLOR`, `WAVE_ALPHA`, `WAVETABLE_COLOR`, `WAVETABLE_ALPHA`, `BG_COLOR`, `BG_ALPHA`; gradient ends: `WAVE_END_COLOR`, `WAVE_END_ALPHA`, `WAVETABLE_END_COLOR`, `WAVETABLE_END_ALPHA`
- xy: `MOUSE_BEHAVIOUR_{X,Y}` (drag scale); `MOUSE_MODE` (0 drag cursor only; 1 drag anywhere relative; 2 jump to mouse, ignores mouse behaviour); `ACTIVE_INDEX` (even X index of active cursor, -1 none; auto in mode 2); `CURSOR_PICTURE` (per cursor via `set_control_par_str_arr`; 6 frames: inactive, active, inactive pressed, active pressed, inactive hover, active hover). In callback: `$NI_CONTROL_PAR_IDX` (even cursor index), `$NI_MOUSE_EVENT_TYPE` [6.0+] = `$NI_MOUSE_EVENT_TYPE_{LEFT_BUTTON_DOWN,LEFT_BUTTON_UP,DRAG}`.
