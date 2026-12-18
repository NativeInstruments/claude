<!-- Condensed from the KSP Reference Manual: Event Commands, General Commands, Keyboard Commands, Group Commands, Built-in Variables (Events and MIDI) -->

# KSP events, MIDI, keyboard, groups

Units: time µs, tune millicents (100000 = 1 semitone), volume millidecibels (1000 = 1 dB), pan −1000…1000.
`<event-id>` also accepts `$ALL_EVENTS` or `by_marks(<mark>)` unless noted. Many commands also accept `children_of()` / `descendants_of()` [8.16+] (list in `note-expression.md`).

## Event built-ins

- `$EVENT_ID`, `$EVENT_NOTE`, `$EVENT_VELOCITY` — event that fired `on note`/`on release`.
- `$NOTE_HELD` — 1 if triggering key still held.
- `%KEY_DOWN[<note>]`, `%KEY_DOWN_OCT[<0…11>]` — key held states.
- `%CC[<cc>]`, `%CC_TOUCHED[<cc>]`, `$CC_NUM`; `%POLY_AT[<note>]`, `$POLY_AT_NUM`; `$RPN_ADDRESS`, `$RPN_VALUE` (0…16383). From 8.16, controller values are cached per MIDI port and channel, so values from ports 2–4 no longer overwrite the entries of port 1.
- Real twins at MIDI 2.0 resolution [8.16+]: `~EVENT_VELOCITY`, `~CC_VALUE`, `~POLY_AT_VALUE`, `~RPN_VALUE`, `~NC_VALUE` (see High-resolution values).
- `$VCC_PITCH_BEND`, `$VCC_MONO_AT` — virtual CC numbers (use in `on controller`, `set_controller`). `$VNC_PITCH_BEND` [8.0+] — per-note pitch bend.
- `%GROUPS_AFFECTED` — groups hit by current note (size via `num_elements`; before allow/disallow).
- `%EVENT_PAR[<idx>]` — `$EVENT_PAR_0…3` and custom 4…15 of `$EVENT_ID`.
- `$CURRENT_EVENT` — MIDI-object event at position marker.
- `$ALL_GROUPS`, `$ALL_EVENTS`, `$MARK_1` … `$MARK_28`.

Event IDs come from an ever-increasing counter and are never reused, so a stored ID checked with `event_status()` cannot match a newer event. `$EVENT_ID` is the same in `on note` and the matching `on release`. `$NOTE_HELD` reflects only the physical key.

## Generating and stopping notes

- `play_note(<note>, <velocity 1…127>, <sample-offset µs>, <duration µs>)` → event ID. Duration `-1` = until triggering note released; `0` = whole sample, but the event stays alive until `note_off()`, even after a one-shot sample has ended. Velocity outside 1…127 is clamped with a warning; a note outside 0…127 logs a warning and plays nothing. A real velocity creates a MIDI 2.0 note-on [8.16+] (see High-resolution values).
  - Sample offset: must stay strictly below the zone's S.Mod range, in every source mode. An offset at or beyond it is not clamped: playback starts from 0. Give S.Mod a little headroom (e.g. 4801 samples for a 4800-sample window).
- `note_off(<event-id>[, <time-offset µs>])` — like key release; fires `on release`. Offset arg [8.0+].
- `fade_in(<event-id>, <µs>[, <curve>])`, `fade_out(<event-id>, <µs>, <stop-voice 0|1>[, <curve>])` — curve [8.12+]: `$NI_FADE_LINEAR` (default), `$NI_FADE_EQUAL_POWER`, `$NI_FADE_S_CURVE`, `$NI_FADE_EXPONENTIAL`, `$NI_FADE_LOGARITHMIC`.
- `ignore_event(<event-id>)` — drop note in `on note`/`on release` (loses vol/tune/pan). In `on release` this means no release at all: release-trigger groups don't play, and looped samples keep sounding indefinitely, whatever the sustain pedal does.
- `ignore_controller` — drop CC/pitch bend/aftertouch in `on controller` or `on poly_at`.
- `consume_event()` [8.16+] — claim the current event: later slots and the modulators don't receive it, and child notes don't inherit it. Acts only on the current callback's event type. In `on note`, `on release`, `on controller`, `on note_controller`, `on poly_at`, `on rpn`, `on nrpn`, `on midi_in` and the note expression callbacks (`note-expression.md`).
- `set_event_parent(<child-event-id>, <parent-event-id>)` [8.16+] — make notes played for a trigger note its children, so note expression addressed to the trigger reaches them. Not in `on init`. See `note-expression.md`.

## Changing events

- `change_note(<event-id>, <note>)`, `change_velo(<event-id>, <velocity>)` — `on note` only, before first `wait()`; single event IDs only.
- `change_tune(<event-id>, <millicents>, <relative 0|1>)` — unbounded in script; the engine caps the resampling ratio at 10 octaves. Tuning sums across sample, loop, zone, group, instrument, modulation and script.
- `change_vol(<event-id>, <mdB>, <mode>)`, `change_pan(<event-id>, <pan>, <mode>)` — mode `0` absolute (overrides zone vol/pan), `1` relative, `2` [7.1+] absolute keeping zone adjustments. Use mode 2 for absolute values; mode 0 discards the zone's volume/pan. `change_vol` is unbounded (large values really get louder): clamp it. `change_pan` clamps to ±1000.
- Absolute modes also discard what earlier script slots applied (e.g. a user's microtuner). To respect them, read the current value with `get_event_par()` and work relative to it. An absolute change followed by a relative one combines correctly.
- Notes created later (release triggers, legato transition notes) are new events: apply tuning again.
- True legato for synths: `change_tune()` on the running voice, so envelopes don't retrigger. Pitch bend: assign Kontakt's pitch bend modulator rather than calling `change_tune()` in `on controller`.
- `redirect_output(<event-id>, <type>, <index>)` [6.6+] — type `$OUTPUT_TYPE_{DEFAULT,MASTER_OUT,AUX_OUT,BUS_OUT}` (index: master 0…63 bypassing instrument FX, aux 0…3, bus 0…15). Overrides group output. Set it when the event is created; an event's output can't change while it plays. Playing a note several times to different buses simulates parallel processing (costs polyphony).
- `event_status(<event-id>)` → `$EVENT_STATUS_{INACTIVE,NOTE_QUEUE}` (multi: `$EVENT_STATUS_MIDI_QUEUE`).
- `get_event_ids(<array>)` — fill with active IDs; 0 terminates.

## Event parameters

- `set_event_par(<event-id>, <par>, <value>)`, `get_event_par(<event-id>, <par>)`
  - set/get: `$EVENT_PAR_{0,1,2,3}` (free), `$EVENT_PAR_{VOLUME,PAN,TUNE,NOTE,VELOCITY,MIDI_CHANNEL}`, `$EVENT_PAR_REL_VELOCITY` [6.3+]
  - get only: `$EVENT_PAR_SOURCE` (−1 external, else slot 0…4), `$EVENT_PAR_PLAY_POS` (µs in zone), `$EVENT_PAR_ZONE_ID` (−1 none, highest if several; `wait(1)` first), `$EVENT_PAR_OUTPUT_{TYPE,INDEX}` [8.4+] (not redirected → `$OUTPUT_TYPE_NOT_SPECIFIED` / 0)
  - multi script only: `$EVENT_PAR_MIDI_{COMMAND,BYTE_1,BYTE_2}`
- `set_event_par_arr(<event-id>, <par>, <value>, <index>)`, `get_event_par_arr(<event-id>, <par>, <index>)`
  - `$EVENT_PAR_ALLOW_GROUP` — index group (0…4095), value 0/1; `$ALL_GROUPS` ok
  - `$EVENT_PAR_CUSTOM` [6.4+] — index 0…15
  - `$EVENT_PAR_MOD_VALUE_ID` [6.6+] (value clamped ±1000000) / `$EVENT_PAR_MOD_VALUE_EX_ID` (unbounded) — index = "from script" modulator 0…1000
- Event params travel with the event to later script slots.
- Store note-on state (e.g. the articulation) in an event parameter at note-on and read it back in `on release`, so the release matches the note even after the user switched articulations.

Script slots and events:
- An event ignored in one slot is not seen by later slots. A note generated with `play_note()` reaches later slots' `on note`.
- A script never receives its own generated messages: `set_controller()` in a slot's `on controller` reaches only later slots.
- `$EVENT_PAR_SOURCE` tells external events (−1) from those generated by an earlier slot. Together with a 128-element array of active notes it filters duplicate note-ons (e.g. from two controllers) in mono/legato logic.

## Event marks

- `set_event_mark(<event-id>, <mark>)`, `delete_event_mark(<event-id>, <mark>)`, `get_event_mark(<event-id>, <mark>)` [6.5+]
- `by_marks(<mark>)` — use as event-id. Combine marks with `.or.` or `+`.
- Prefer marks + `by_marks()` over looping over stored event IDs (choke groups, per-group or per-channel changes, MPE): it iterates natively, orders of magnitude faster. Marks are bits, so a per-channel mark can be computed with `sh_left($MARK_1, <channel>)`. Choke fades: start at 10–20 ms and tune by ear. For 8.16+, per-note expression arrives per note in the note expression callbacks (`note-expression.md`).
- `set_map_editor_event_color(<hex>)` [7.5+] — init only; Mapping Editor color of this slot's events.

## Sending MIDI (not in `on init`; use `on persistence_changed`)

- `set_controller(<cc 0…127 | $VCC_PITCH_BEND | $VCC_MONO_AT>, <value>)` — CC/pressure 0…127, bend −8192…8191.
- `set_poly_at(<note>, <0…127>)` [8.0+]
- `set_note_controller(<ctrl>, <note>, <value>)` [8.0+] — ctrl 0…255 registered, 256…511 assignable (controller ctrl − 256), `$VNC_PITCH_BEND` (the 8.16 docs number per-note pitch bend 512). From 8.16, a ctrl outside 0…512 or a note outside 0…127 logs a runtime warning and sends no event, and the old pseudo controller 513 no longer exists.
- `set_rpn(<addr>, <value>)`, `set_nrpn(<addr>, <value>)` — 0…16383 (inter-script use only).
- `send_note_{volume,pan,tuning,expression,brightness,timbre}(<event-id>, <value>)` [8.16+] — send a note expression to later slots. See `note-expression.md`.

## High-resolution values (MIDI 2.0) [8.16+]

Kontakt receives MIDI 2.0 channel voice messages with 32-bit controller values and 16-bit velocity. The integer built-ins keep MIDI 1.0 resolution; each has a real twin (`~` prefix) that carries the full resolution. Existing scripts keep working unchanged.

| Variable | Integer twin | Range | Readable in |
|---|---|---|---|
| `~EVENT_VELOCITY` | `$EVENT_VELOCITY` | 0.0…1.0 (MIDI 1.0 velocity 1 = 1/128) | `on note`, `on release` |
| `~CC_VALUE` | none | 0.0…1.0; pitch bend −1.0…1.0 | `on controller` |
| `~POLY_AT_VALUE` | none | 0.0…1.0 | `on poly_at` |
| `~RPN_VALUE` | `$RPN_VALUE` | 0.0…1.0 | `on rpn`, `on nrpn` |
| `~NC_VALUE` | `$NC_VALUE` | 0.0…1.0; per-note pitch bend −1.0…1.0 | `on note_controller` |

- Read-only, and readable only in the listed callbacks; anywhere else is a compile error. Declaring a variable with one of these names is also a compile error, even in existing scripts (names are case-sensitive; see `updates.md`).
- After `wait()`, `~CC_VALUE` and `~POLY_AT_VALUE` still hold the value of the event that started the callback, while `%CC` and `%POLY_AT` may have changed. In `on release`, `~EVENT_VELOCITY` is the note-on velocity.
- `%CC` and `%POLY_AT` have no real twin, and none is planned: read the full-resolution value in the callback.
- MIDI 1.0 values convert exactly at minimum, centre and maximum: CC 0 / 64 / 127 = 0.0 / 0.5 / 1.0; pitch bend −8192 / 0 / 8191 = −1.0 / 0.0 / 1.0; velocity 1 / 64 / 127 = 1/128 / 0.5 / 1.0.
- The host MIDI output is still MIDI 1.0, so script events reach the host at MIDI 1.0 resolution.

Sending: the controller commands and `play_note()` also take a real value. The type of the value picks the form: an integer creates a MIDI 1.0 event, a real a MIDI 2.0 event. There is no implicit conversion, so `set_controller(1, 1)` and `set_controller(1, 1.0)` are different events.

| Statement | Real value | Event created |
|---|---|---|
| `set_controller(<0…127>, <v>)` | 0.0…1.0 | MIDI 2.0 control change |
| `set_controller($VCC_PITCH_BEND, <v>)` | −1.0…1.0 | MIDI 2.0 pitch bend |
| `set_controller($VCC_MONO_AT, <v>)` | 0.0…1.0 | MIDI 2.0 channel pressure |
| `set_poly_at(<note>, <v>)` | 0.0…1.0 | MIDI 2.0 poly pressure |
| `set_rpn(<addr>, <v>)`, `set_nrpn(<addr>, <v>)` | 0.0…1.0 | registered / assignable controller |
| `set_note_controller(<n>, <note>, <v>)` | 0.0…1.0 (n = 512: −1.0…1.0) | per-note controller / per-note pitch bend |
| `play_note(<note>, <v>, <offset>, <duration>)` | 1/128…1.0 | MIDI 2.0 note-on |

- An out-of-range real value in a `set_*` command logs a runtime warning and sends no event. `play_note()` warns and clamps the velocity.
- The new note's 7-bit velocity still decides velocity matching and zone selection.
- `play_note($EVENT_NOTE, ~EVENT_VELOCITY, 0, -1)` passes on the full 16-bit velocity of an incoming MIDI 2.0 note-on.
- Events a script creates reach later slots, MIDI-mapped parameters and the modulators at full resolution.
- Not available at high resolution: the last controller value (`%CC`), release velocity, `set_event_par($EVENT_PAR_VELOCITY, ...)` and `change_velo()`.

## Groups (index zero-based)

- `allow_group(<idx>)`, `disallow_group(<idx>)` — `on note`/`on release` only, before voice starts (before the first `wait()`). `$ALL_GROUPS` ok. In `on release` they affect release-trigger groups.
- `get_group_idx(<name>)` [7.1+] → index or `$NI_NOT_FOUND` (replaces deprecated `find_group()`).
- `group_name(<idx>)`
- `get_purge_state(<idx>)` → 0 purged, 1 loaded.
- `purge_group(<idx>, <0 unload | 1 load>)` → async ID [6.2+]. Only in `on ui_control(s)` / `on persistence_changed`; no `wait()` in a loop around it. Don't wrap each call in `wait_async()`: that forces purges to run one after another.
  - Load what you use: only simple instruments should load everything at startup. With several sound sources, layers or Tone/Time Machine groups (samples fully in RAM), decide what loads at startup and let the user load the rest.
  - When a control that host automation can drive purges, purge only when its value actually changed (automation fires the UI callback repeatedly).
  - A note played into a group that is still loading plays what is available: silence until the DFD preload buffer is loaded, streaming afterwards.

Release triggers:
- The built-in release-trigger script holds release samples while the sustain pedal is down and fires them all when it lifts. Real instruments usually need key-release noise regardless of the pedal, plus separate pedal noises, so most instruments `SET_CONDITION(NO_SYS_SCRIPT_RLS_TRIG)` and script releases themselves.
- No generic custom release script exists. Before writing one, ask the user exactly how releases must behave with and without sustain and sostenuto pedals.

## Round robin and randomness

- Scripted round robin can save groups, e.g. map all RRs of one articulation into one group on adjacent notes and choose the RR via the note number given to `play_note()`.
- Reset RR counters on transport start (`$NI_SIGNAL_TRANSP_START`) so renders are consistent.
- `random()` can't be seeded. For repeatable sequences use a 32-bit linear congruential generator; it relies on KSP's silent int wraparound and has the full 2^32 period. Only bits 8–31 are used, because LCG low bits repeat quickly:

```
on init
    declare $rand_seed := 1107155288   { fixed seed: repeatable sequence }
    declare $rand_min := 0
    declare $rand_max := 99            { $rand_max - $rand_min must be < 16777216 }
    declare $rand_out
end on

function rand_next
    $rand_seed := 8088405 * $rand_seed + 1
    $rand_out := (sh_right($rand_seed, 8) .and. 0FFFFFFH) mod ($rand_max - $rand_min + 1) + $rand_min
end function
```

Set `$rand_seed` back to the fixed value on transport start for repeatable renders, or to `$KSP_TIMER` for a non-repeatable sequence.

## Keyboard (instrument params; reset them in `on init`)

- `set_key_color(<note>, <color>)` — `$KEY_COLOR_{RED,ORANGE,LIGHT_ORANGE,WARM_YELLOW,YELLOW,LIME,GREEN,MINT,CYAN,TURQUOISE,BLUE,PLUM,VIOLET,PURPLE,MAGENTA,FUCHSIA}`, `$KEY_COLOR_DEFAULT` (mapped), `$KEY_COLOR_INACTIVE` (plain), `$KEY_COLOR_NONE` (Kontakt default). `get_key_color(<note>)`.
- `set_key_name(<note>, <text>)`, `get_key_name(<note>)`
- `set_key_type(<note>, <type>)` (`$NI_KEY_TYPE_{DEFAULT,CONTROL,NONE}`: sounding / keyswitch / reset), `get_key_type(<note>)`
- `set_keyrange(<min>, <max>, <name>)` (≤16 ranges), `remove_keyrange(<note>)`, `get_keyrange_name(<note>)`, `get_keyrange_min_note(<note>)`, `get_keyrange_max_note(<note>)`
- `set_key_pressed_support(<0 Kontakt | 1 script only>)`, `set_key_pressed(<note>, <0|1>)`, `get_key_triggerstate(<note>)` (needs support = 1)
- Keyboard setup can change at runtime (e.g. per articulation): put it in one function called from `on persistence_changed` and wherever it changes. These commands also drive Komplete Kontrol's Light Guide; the required color scheme, key types and name lengths are in `nks.md`.
