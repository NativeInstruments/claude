<!-- Condensed from the KSP Reference Manual: Zone Commands, Zone Parameters -->

# KSP zones, user zones, loops, slices

## User zones [6.2+]

Script-created zones for runtime sample loading (e.g. drag and drop).
- `set_num_user_zones(<n>)` — init only, max 1024. IDs in `%NI_USER_ZONE_IDS[]` (use these, never hard-coded IDs). All params start at 0 (invisible in Mapping Editor normal view). Not editable in Mapping/Wave Editor.
- `set_sample(<zone-id>, <path>)` — user zones only. Use `/` in paths. Samples set this way are **not saved** with the instrument or snapshot: keep the paths in a persistent string array and call `set_sample()` again in `on persistence_changed`. Absolute paths break when a project moves to another machine; for library content store paths relative to `$GET_FOLDER_RC_DIR`.
- `set_zone_par(<zone-id>, <par>, <value>)` — user zones only with snapshot types 0/1; any zone with types 2/3 [7.1+].
- `set_loop_par(<zone-id>, <loop 0…7>, <par>, <value>)` — user zones only.

The three setters: in `on init` synchronous, return −1; elsewhere return async ID (`on async_complete`). [7.2+] execution is deferred until the first `wait()` or callback end → batch: collect IDs in an array, then `wait_async` them. Reloading a zone that an active voice plays stops that voice; other zones don't interrupt audio.

MIR `detect_*` commands (`files-midi-mir.md`) pair well with user zones: e.g. correct a dropped sample's tuning from `detect_pitch`, or map a multi-sample drop into velocity layers by `detect_loudness`. They take a while on long samples.

## Zone IDs

Zone IDs are unique per NKI and fixed for a zone's lifetime; a deleted and re-created zone (even cut and paste) gets a new ID. Pattern: in `on init`, loop over `get_zone_id(<index>)` for `get_num_zones()` zones, read what's needed (`$ZONE_PAR_GROUP`, keys, velocities) with `get_zone_par()`, and store it in arrays. The scan is fast. Avoid looking zones up by name. Group roles (mic, articulation, dynamic, RR) are normally constants in the script.

## Queries (normal and user zones)

- `get_zone_par(<zone-id>, <par>)`, `get_loop_par(<zone-id>, <loop 0…7>, <par>)` [6.2+]
- `get_sample(<zone-id>, <ret>)` [6.2+] — `$NI_FILE_NAME`, `$NI_FILE_FULL_PATH`, `$NI_FILE_FULL_PATH_OS` (OS separators), `$NI_FILE_EXTENSION` (no dot).
- `get_zone_status(<zone-id>)` [7.1+] → `$NI_ZONE_STATUS_{EMPTY,LOADED,PURGED,IGNORED}` (EMPTY/LOADED: user zone without/with sample; IGNORED: skipped in Content Missing). Replaces deprecated `is_zone_empty()`.
- `get_num_zones()` [7.1+], `get_zone_id(<zone-index>)` [7.1+]
- `get_sel_zones_idx(<array>)` [7.5+] — fill with Mapping Editor selection; −1 terminates.
- `find_zone(<zone-name>)` → ID (init only).
- `get_sample_length(<zone-id>)` (µs)
- `dont_use_machine_mode(<event-id>)` — play event in Sampler mode even if group uses a Machine mode.

Slices:
- `num_slices_zone(<zone-id>)`, `zone_slice_length(<zone-id>, <slice>)` (µs, tempo-dependent), `zone_slice_start(<zone-id>, <slice>)` (µs, absolute)
- `zone_slice_idx_loop_start(<zone-id>, <loop>)`, `zone_slice_idx_loop_end(<zone-id>, <loop>)`, `zone_slice_loop_count(<zone-id>, <loop>)`

## `$ZONE_PAR_*`

| Param | Range / notes |
|---|---|
| `HIGH_KEY`, `LOW_KEY`, `ROOT_KEY` | 0…127 |
| `HIGH_VELO`, `LOW_VELO` | 1…127 |
| `FADE_LOW_KEY`, `FADE_HIGH_KEY` | distance from low/high key, ≤ high−low+1 |
| `FADE_LOW_VELO`, `FADE_HIGH_VELO` | distance from low/high velo, ≤ high−low+1 |
| `VOLUME`, `TUNE` | −3600…3600 |
| `PAN` | −1000…1000 |
| `GROUP` | group index (default 0) |
| `SAMPLE_START`, `SAMPLE_END`, `SAMPLE_MOD_RANGE` | S.Mod = mod range |
| `SAMPLE_RATE` [7.1+] | get only |
| `BPM` [7.1+] | BPM×1000 (0.1…400 BPM); not for REX |
| `SELECTED` [7.5+] | get only; 1 if selected in Mapping Editor |

## `$LOOP_PAR_*`

- `MODE` — 0 off, 1 until end, 2 until end bidirectional, 3 until release, 4 until release bidirectional
- `START`, `LENGTH` (samples; default whole sample)
- `XFADE` (µs)
- `COUNT` (0 = infinite)
- `TUNING` (applied from first repeat)
