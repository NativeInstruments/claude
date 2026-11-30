<!-- Condensed from the KSP Reference Manual: Load/Save Commands, MIDI Object Commands, Music Information Retrieval, Resource Container -->

# KSP files, MIDI object, MIR, resource container

Paths: always `/` separators, absolute paths start with `/`. All load/save ops are async outside `on init` (see async model in `language.md`).

## Folders

`get_folder(<path-var>)` (append `../` for parent dirs):
- `$GET_FOLDER_LIBRARY_DIR` — encoded library folder, or User Content folder for unencoded patches. Returns an invalid path inside Komplete Kontrol.
- `$GET_FOLDER_FACTORY_DIR` — Kontakt factory data (factory IRs), not the Factory Library
- `$GET_FOLDER_PATCH_DIR` — folder of saved patch ("" if unsaved)
- `$GET_FOLDER_RC_DIR` — resource container folder ("" if none); preferred base for all file paths (what changes after encoding a library is mainly paths)

## Arrays (.nka)

NKA = array name on first line, then one value per line, trailing newline required. Int, real and string arrays supported [real 7.5+].
- The first line must match the array name including its sigil.
- Size mismatch (`load_array` and `load_array_str` alike): surplus values are ignored; missing ones become 0 (int) or `""` (string). This differs from declaration initializers, where the last value fills the rest. An empty file loads nothing and warns.
- Strings are not escaped; files use the Windows-1252 code page. CRLF in string-array files added empty entries before 6.7.
- Writing `.nka` files on the user's system is fine; Kontakt keeps the locations writable.
- Presets: snapshots for the whole instrument state (they integrate with NKS); `.nka` files for sub-presets such as one effect chain.
- Custom browsers: KSP can't list folders, so ship a prebuilt `.nka` index, usually in the resource container (mode 2). For NKIs that need different content, ship several files with different file names but the **same array name** inside, so each NKI loads its own index into the same array.

- `load_array(<array>, <mode>)` — array name must match file. Mode `0` file dialog (async; `persistence_changed`/`ui_control`/`pgs_changed` only); `1` from Data folder (next to resource container, or per-library app-support folder for encoded libraries); `2` from resource container `data/`. Modes 1/2 sync in `on init` — but there the array becomes implicitly persistent and is overwritten at init end: call `read_persistent_var()` first.
- `load_array_str(<array>, <abs-path>)` — not implicitly persistent.
- `save_array(<array>, <mode 0 dialog | 1 Data folder>)`, `save_array_str(<array>, <abs-path>)` (creates file if folder exists).
- Usable callbacks for 1/2/`_str`: sync in `on init`; async in `on persistence_changed`, `on ui_control`, `on pgs_changed`.

## Other files

- `load_ir_sample(<path-or-name>, <slot>, <generic>)` — IR into convolution FX. Bare name → resource container `ir_samples/` (no subfolders, extension optional). Generic: `$NI_SEND_BUS`, `$NI_INSERT_BUS`, `$NI_MAIN_BUS`, `$NI_BUS_OFFSET + 0…15`.
- `save_midi_file(<abs-path>)` — saves export area of MIDI object.

## MIDI object

Pre-5.2 commands (`load_midi_file`, `mf_get_byte_one`, `mf_set_pos`, …) still exist for compatibility; use the commands below instead.

One MIDI object per NKI (shared by all slots; multi script has its own). Note Offs are converted into note length on Note Ons. Positions in ticks (960 PPQ). Event IDs accept `$ALL_EVENTS`, `$CURRENT_EVENT`, `by_track(<track>)`, `by_marks(<mark>)` (MIDI marks `$MARK_1…$MARK_10`).

Lifecycle:
- `mf_insert_file(<path>, <track-offset>, <pos-offset>, <mode>)` — mode 0 replace all, 1 replace overlapping, 2 merge. Async outside init.
- `mf_set_buffer_size(<n ≤1000000>)` — required before `mf_insert_event`. `mf_get_buffer_size()`.
- `mf_reset()` — clear all (async).
- `mf_get_last_filename()` [7.2+] — name of last inserted/dropped MIDI file.

Editing:
- `mf_insert_event(<track>, <pos>, <command>, <byte1>, <byte2>)` → event ID. Commands: `$MIDI_COMMAND_{NOTE_ON,POLY_AT,CC,PROGRAM_CHANGE,MONO_AT,PITCH_BEND}`.
- `mf_remove_event(<event-id>)`
- `mf_set_event_par(<event-id>, <par>, <value>)`, `mf_get_event_par(<event-id>, <par>)` — `$EVENT_PAR_{0,1,2,3}`, `$EVENT_PAR_{MIDI_CHANNEL,MIDI_COMMAND,MIDI_BYTE_1,MIDI_BYTE_2,POS,NOTE_LENGTH,ID,TRACK_NR}`.
- `mf_set_mark(<event-id>, <mark>, <0|1>)`, `mf_get_mark(<event-id>, <mark>)`

Working with the object:
- After a load completes, copy what's needed (positions, bytes, lengths) into arrays once and work from those; querying `mf_*` per tick in `on listener` is slow, and the object is shared by all slots.
- Removing events while walking them shifts the position marker: collect the IDs first, remove them in a second pass.
- Playback at 960 PPQ from a beat listener (≤24 ticks per beat): on each tick, play the events due before the next tick, spacing them with `wait_ticks()`.

Navigation (moves position marker and selects event; track `-1` = whole file):
- `mf_get_first(<track>)`, `mf_get_last(<track>)`, `mf_get_next(<track>)`, `mf_get_prev(<track>)`, `mf_get_next_at(<track>, <pos>)`, `mf_get_prev_at(<track>, <pos>)`
- `mf_get_id()` — ID of selected event. `mf_get_num_tracks()`.

Export:
- `mf_set_export_area(<name>, <start-pos>, <end-pos>, <start-track>, <end-track>)` — `-1` = object bounds; returns 0 or ID of first invalid event. Sets area 0.
- `mf_set_num_export_areas(<n ≤512>)` [6.4+], `mf_copy_export_area(<index>)` [6.4+] (copy area 0 → index).
- Drag-export via `ui_label` with `$CONTROL_PAR_DND_BEHAVIOUR` = 1 and `$CONTROL_PAR_MIDI_EXPORT_AREA_IDX`.

## Music Information Retrieval [6.2+]

Form: `detect_*(<zone-id>, <result-var>)` — result written into the variable; returns async ID outside `on init` → `wait_async(detect_pitch(%NI_USER_ZONE_IDS[0], ~pitch))`. Type detectors are for one-shot samples.

| Command | Result var | Invalid value |
|---|---|---|
| `detect_pitch` | real, MIDI note incl. cents fraction | `~NI_DETECT_PITCH_INVALID` |
| `detect_loudness` | real dB (ITU-R BS.1770-4) | `~NI_DETECT_LOUDNESS_INVALID` |
| `detect_peak` | real dB | `~NI_DETECT_PEAK_INVALID` |
| `detect_rms` | real dB | `~NI_DETECT_RMS_INVALID` |
| `detect_tempo` [8.0+] | real BPM | `~NI_DETECT_TEMPO_INVALID` |
| `detect_key` [8.0+] | int `$NI_DETECT_KEY_{C,CSHARP,D,DSHARP,E,F,FSHARP,G,GSHARP,A,ASHARP,B}_{MAJOR,MINOR}` | `$NI_DETECT_KEY_INVALID` |
| `detect_sample_type` | int `$NI_DETECT_SAMPLE_TYPE_{INSTRUMENT,DRUM}` | `$NI_DETECT_SAMPLE_TYPE_INVALID` |
| `detect_drum_type` | int `$NI_DETECT_DRUM_TYPE_{KICK,SNARE,CLOSED_HH,OPEN_HH,TOM,CYMBAL,CLAP,SHAKER,PERC_DRUM,PERC_OTHER}` | `$NI_DETECT_DRUM_TYPE_INVALID` |
| `detect_instrument_type` | int `$NI_DETECT_INSTRUMENT_TYPE_{BASS,BOWED_STRING,BRASS,FLUTE,GUITAR,KEYBOARD,MALLET,ORGAN,PLUCKED_STRING,REED,SYNTH,VOCAL}` | `$NI_DETECT_INSTRUMENT_TYPE_INVALID` |

## Resource container (`.nkr`)

Linked per NKI in Instrument Options. While a `Resources/` folder exists next to the `.nkr`, Kontakt reads from it; otherwise from the packed `.nkr` (Repack button). Ship without `Resources/`.

`Resources/` subfolders:
- `data/` — `.nka` (`load_array` mode 2)
- `ir_samples/` — `.wav/.aif/.aiff/.ncw` (no subfolders)
- `komplete_scripts/` — Komplete UI files
- `performance_view/` — Creator Tools `.nckp`
- `pictures/` — `.png/.tga`, each needs same-name `.txt` (see `ui.md`), incl. wallpapers, icons, fonts
- `scripts/` — `.txt` KSP sources (Script Editor → Apply from… → Resources folder)
