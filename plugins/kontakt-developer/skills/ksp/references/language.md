<!-- Condensed from the KSP Reference Manual: Callbacks, Variables, User-defined Functions, Control Statements, Arithmetic, Array/General/Time-related commands, Built-in Variables, Advanced Concepts -->

# KSP language core

## Lexical rules

- Comments: `{ ... }` (no line comments).
- Statements end at line end; continue a line with `...` at its end.
- Assignment `:=`; equality `=`; inequality `#`.
- Every variable has a type sigil, part of its name: `$` int, `%` int array, `~` real, `?` real array, `@` string, `!` string array.
- Names: `A-Z a-z 0-9 _`. Never use reserved prefixes `$NI_`, `$CONTROL_PAR_`, `$EVENT_PAR_`, `$ENGINE_PAR_`, `$ZONE_PAR_`, `$LOOP_PAR_`.
- User names are case-insensitive: `$run` and `ui_button $Run` are the same identifier and collide. Built-in commands and constants must be written in their exact case. The sigil is part of the name, so `$x` and `~x` are different variables.
- Integer literals: decimal, or hex with leading `0` and trailing `h`/`H`: `0FF0000H`, `07FFFFFFFH`.
- Real literals need a decimal point: `2.0` or `2.`; scientific `1.25e5`, `2.76E-3`.
- Strings: `"text"`; concatenate with `&` (numbers convert automatically): `"Value: " & $x`.
- Integers and reals never mix in one expression: convert with `int()` / `real()`.

## Program structure

A script is a sequence of callbacks and functions:

```
on init
    declare $count := 0
    declare ui_knob $Gain (0, 100, 1)
    make_persistent($Gain)
end on

function do_stuff
    inc($count)
end function

on note
    call do_stuff
end on

on ui_control ($Gain)
    message($Gain)
end on
```

- All `declare` statements must be in `on init`, each above the first line in `on init` that uses the variable (constants used as array sizes, widgets passed to `get_ui_id()`). Callbacks after `on init` can use every declared variable.
- `exit` stops the current callback (inside a function: exits only that function).
- `on init` accepts roughly 5000 statements per block (callback body, `if` branch, loop body); beyond that Kontakt reports "memory exhausted". To stay under it: put widget settings in initialized arrays and apply them in a loop, split code into `if (1 = 1) … end if` blocks, or move widgets into a `.nckp` performance view.

## Declarations

| Syntax | Meaning |
|---|---|
| `declare $x` / `declare $x := 5` | 32-bit signed int (−2147483648…2147483647). |
| `declare %a[<n>]` / `declare %a[5] := (1, 3, 6, 8, 10)` | Int array. Size must be a constant (≤1000000). Fewer initializers → last one fills the rest; one initializer fills all. |
| `declare ~r` / `declare ~r := 2.8` | 64-bit real. |
| `declare ?ra[<n>]` (`:= (...)` ok) | Real array. `array_equal()`/`search()` don't work on it. |
| `declare @s` | String (≤320 chars; longer strings are silently truncated). No inline init. |
| `declare !sa[<n>]` | String array. No inline init. |
| `declare const $X := <v>` / `declare const ~X := <v>` | Constant (UPPERCASE by convention). |
| `declare polyphonic $x` | One int per note event; only usable in `on note`/`on release`; keeps value in the matching release. |
| `declare ui_<type> ...` | UI widget, see `ui.md`. |

Indexing: zero-based, `%a[$i]`, `!sa[0] := "foo"`. An out-of-bounds access logs a warning and is skipped: a read returns 0, a write does nothing, and the callback keeps running.

Persistence:
- Nothing is persistent by default, widgets included: every value that must survive a reload needs `make_persistent()` or `make_instr_persistent()`.
- `make_persistent(<var>)` — saved with instrument, snapshot and `.nkp` preset. Value restored at end of `on init`. String arrays [6.2+].
- `make_instr_persistent(<var>)` — saved with instrument only, not snapshots. String arrays [8.0+].
- `read_persistent_var(<var>)` — load persisted value immediately (init only). Needed only when `on init` itself uses the value; otherwise put that logic in `on persistence_changed`.
- `set_snapshot_type(<type>)` — global for all slots. `0` init then `persistence_changed` on snapshot load (default); `1` only `persistence_changed`; `2`/`3` [6.7+] like 0/1 but only KSP variables saved. Types 1/3 keep (instr-)persistent values. Types 0/1 also save modulators, effects and their parameters (not the zone mapping). Types 1/3 suit snapshot-based libraries: snapshots load faster with a large `on init`, the GUI doesn't reset, running grooves aren't interrupted, and instrument-persistent controls (e.g. a sync button) keep their value.
- With types 1/3, decide which UI state belongs to the instrument rather than the snapshot. Example: the selected page should not change when a snapshot loads, so keep it in one `make_instr_persistent` variable.
- `on persistence_changed` always runs after `on init` has finished, on every kind of load (instrument, snapshot in Kontakt, Komplete Kontrol or Maschine). It does not run while Kontakt's audio engine is stopped. Async commands issued in `on init` have completed by then.
- Persistent values survive code changes when the variable name and type stay the same. Rules for changing a released instrument: `updates.md`.

## Operators and math

Precedence follows usual math; use parentheses when unsure.

- Arithmetic (int & real): `+ - * /`, unary `-`, `abs(x)`, `signbit(x)` [7.1+] (1 if negative), `sgn(x)` [7.1+] (−1/0/1). Int `/` truncates.
- `x mod y` — int remainder; on reals [7.1+].
- Int only: `inc(x)`, `dec(x)`, `random(<min>, <max>)` (inclusive), `msb(v)`/`lsb(v)` (bytes of 14-bit value).
- Bitwise (int): `x .and. y`, `x .or. y`, `x .xor. y` [7.1+], `.not. x`, `sh_left(x, n)`, `sh_right(x, n)`.
- Real only: `exp`, `exp2` [7.1+], `log`, `log2` [7.1+], `log10` [7.1+], `pow(x, y)`, `sqrt`, `cbrt` [7.1+], `ceil`, `floor`, `round` (return real), `sin`, `cos`, `tan`, `asin`, `acos`, `atan`.
- Conversion [7.1+]: `real(<int>)`, `int(<real>)` (truncates; overflows outside 32-bit range). Older: `int_to_real()`, `real_to_int()` (deprecated).
- Constants: `~NI_MATH_PI`, `~NI_MATH_E`.

Edge cases (none of them raises an error):
- Int overflow wraps silently. Int `/` truncates toward 0 (`-7 / 2 = -3`). `mod` takes the dividend's sign (`-3 mod 2 = -1`).
- Int division by 0 returns 0. Real division by 0 returns ±inf; `0.0 / 0.0` returns NaN, which KSP cannot detect.
- `real_to_int()` turns inf into 2147483647, −inf into −2147483648 and NaN into **42**. A NaN passed on to `change_vol()` has caused extremely loud output in shipped products: guard divisors and clamp real results before converting them for volume or tune commands.
- Scale values (e.g. onto 0…1000000) with real math and convert at the end; int products like `$v * 1000000` overflow quickly. Real math costs about the same as int math.
- `sh_right()` is arithmetic: it keeps the sign and rounds toward −∞ (`sh_right(-7, 1) = -4`, but `-7 / 2 = -3`). For a zero-filling shift, mask afterwards: `sh_right(x, n) .and. (sh_left(1, 32 - n) - 1)` for 0 < n < 32.
- `sh_left()` drops bits past the top and can shift into the sign bit (`sh_left(1, 31) = -2147483648`).
- Shift counts wrap mod 32: `sh_left(1, 32) = 1`, and a negative count acts as count mod 32 (−1 → 31). Keep counts in 0…31.
- `random()` cannot be seeded. For repeatable results (e.g. identical offline renders) use a seeded generator, see `events.md` → Round robin and randomness.

Strings support only concatenation: there is no length, substring, search or comparison (`@a = @b` is not possible). Keep parallel string arrays (e.g. short and long names) instead of manipulating strings.

## Control flow

Conditions (in `if`/`while`): `>`, `<`, `>=`, `<=`, `=`, `#`, `in_range(x, lo, hi)` (inclusive; reals [7.3+]), `not a`, `a and b`, `a or b`, `a xor b` [7.1+].

```
if (<cond>)
    ...
else
    ...
end if

while (<cond>)
    ...
    continue        { [7.5+], only inside while }
end while

select ($x)
    case 0
        ...
    case 1 to 5
        ...
    case 080000000H to 07FFFFFFFH   { catch-all; there is no default/else }
        ...
end select
```

- No `for` loop, no `else if` keyword (nest `if` in `else`), no `break`: to leave a loop early, set its counter past the end.
- Iteration limit: each run of a `while` loop (nested loops included) counts its own iterations, and past 10,000,000 it is silently abandoned and execution continues after it. Only a `wait()` that actually executes resets the count, so a long loop must run a `wait()` at least every 10 million iterations, not merely contain one.

## Functions

```
function my_func
    ...
end function

call my_func
```

- Optional empty parentheses: `function my_func()`, `call my_func()`.
- Must be declared before (above) the call.
- No parameters, no return values: pass data via global variables.
- `call` is not allowed in `on init`: inline the code there, or move the work to `on persistence_changed` (usually what's wanted anyway).
- No recursion. `call` is cheap; prefer a function over duplicated code.
- `exit` inside a function leaves only that function [7.5+]. Before 7.5, `exit` as the **first statement** of a function ended the whole callback, so the caller's following statements were skipped (anywhere else in the function it already left only the function). For targets below 7.5, write the guard as an `if` around the body instead of a leading `exit`; this behaves the same on every version:

```
function apply_preset
    if ($preset_idx # -1)   { instead of: if ($preset_idx = -1) exit }
        { ... apply the preset ... }
    end if
end function
```

## Callbacks

`on <name> ... end on`. Each callback has a unique `$NI_CALLBACK_ID`; `$NI_CALLBACK_TYPE` = `$NI_CB_TYPE_{ASYNC_COMPLETE,CONTROLLER,INIT,LISTENER,NOTE,NOTE_CONTROLLER,NRPN,PERSISTENCE_CHANGED,PGS,POLY_AT,RELEASE,RPN,UI_CONTROL,UI_CONTROLS,UI_UPDATE}`, note expression [8.16+] `$NI_CB_TYPE_{VOLUME,PAN,TUNING,EXPRESSION,BRIGHTNESS,TIMBRE}` (multi: `$NI_CB_TYPE_MIDI_IN`).

| Callback | Fires on | Key built-ins |
|---|---|---|
| `on init` | script apply, instrument/preset load, engine restart, snapshot load (types 0/2) | |
| `on persistence_changed` | after `on init`, after snapshot load | |
| `on note` | Note On | `$EVENT_ID`, `$EVENT_NOTE`, `$EVENT_VELOCITY`, `~EVENT_VELOCITY` [8.16+] |
| `on release` | Note Off | same as note |
| `on controller` | CC, pitch bend, channel pressure | `$CC_NUM`, `%CC[]`, `~CC_VALUE` [8.16+] |
| `on poly_at` | poly aftertouch | `$POLY_AT_NUM`, `%POLY_AT[]`, `~POLY_AT_VALUE` [8.16+] |
| `on note_controller` [8.0+] | MIDI 2.0 per-note controller / pitch bend: from KSP in another slot; external MIDI 2.0 per-note controllers too [8.16+], which pass here before becoming note expressions (`note-expression.md`) | `$NC_NUM`, `$NC_NOTE`, `$NC_VALUE`, `~NC_VALUE` [8.16+] |
| `on note_{volume,pan,tuning}`, `on note_{expression,brightness,timbre}` [8.16+] | per-note expression (MPE / MIDI 2.0), or `send_note_*` from an earlier slot. See `note-expression.md` | `$EVENT_ID`, `$NOTE_{VOLUME,PAN,TUNING}`, `~NOTE_{EXPRESSION,BRIGHTNESS,TIMBRE}` |
| `on rpn` / `on nrpn` | RPN / NRPN | `$RPN_ADDRESS`, `$RPN_VALUE`, `~RPN_VALUE` [8.16+] |
| `on ui_control (<widget>)` | user input, host automation or MIDI learn changes that widget — **not** script assignments (see below) | `$NI_UI_ID` [7.6+] |
| `on ui_controls` [7.8+] | any widget change; runs before the widget's own `ui_control` | `$NI_UI_ID` |
| `on ui_update` | any Kontakt GUI change (frequent!) | |
| `on listener` | `set_listener()` timer / transport | `$NI_SIGNAL_TYPE` |
| `on async_complete` | async command finished | `$NI_ASYNC_ID`, `$NI_ASYNC_EXIT_STATUS` (1 ok, 0 fail) |
| `on pgs_changed` | any `pgs_set_key_val()` in any slot | |

Setting a widget from script (`$knob := 5`, `set_control_par(..., $CONTROL_PAR_VALUE, ...)`) does not fire its `on ui_control` or `on ui_controls`. When the same reaction is needed after a script change (preset load, `on persistence_changed`, one control driving another), put it in a function and call it from the callback and from the code that sets the value:

```
function apply_cutoff
    set_engine_par($ENGINE_PAR_CUTOFF, $Cutoff, 0, 0, -1)
end function

on persistence_changed
    call apply_cutoff
end on

on ui_control ($Cutoff)
    call apply_cutoff
end on
```

## General commands

- `message(<value-or-string>)` — status-line debug output. Start `on init` with `message("")`.
- `disable_logging(<type>)` [6.0+] — `$NI_LOG_{MESSAGE,WARNING,WATCHING}`; init only. Keep warnings enabled in shipped products (see `debugging.md`).
- `watch_var(<var>)`, `watch_array_idx(<array>, <idx>)` [6.0+] — log changes to Creator Tools; init only; not for built-ins.
- `exit` — stop callback / leave function.

## Arrays

- `num_elements(<array>)`
- `array_equal(<a>, <b>)` — 1 if all equal (int only).
- `search(<array>, <value>[, <from>, <to>])` — first index or −1 (int only; range args [7.2+]).
- `sort(<array>, <direction 0 asc | ≠0 desc>[, <from>, <to>])` (range args [7.3+]).
- No other bulk operations: copy or fill arrays with a `while` loop (`load_array()` is disk I/O and async, no substitute).

## Time

Units: µs unless noted; 960 ticks per quarter note.

- `wait(<µs>)`, `wait_ticks(<ticks>)` — pause this callback; others keep running.
- `stop_wait(<callback-id>, <0 current wait | 1 also ignore later waits>)`
- `wait_async(<async-id>)` [6.2+] — block until async op done.
- `set_listener(<signal>, <par>)` — init only. Signals: `$NI_SIGNAL_TIMER_MS` (interval µs, ≥1000), `$NI_SIGNAL_TIMER_BEAT` (1…24 per quarter), `$NI_SIGNAL_TRANSP_{START,STOP}` (1 = react).
- `change_listener_par(<signal>, <par>)` — any callback; `0` disables.
- `ms_to_ticks(<µs>)`, `ticks_to_ms(<ticks>)`
- `reset_ksp_timer`

Built-ins:
- `$ENGINE_UPTIME` (ms, sample-accurate, musical use), `$KSP_TIMER` (µs, CPU clock, profiling only; wraps after ~35 min).
- `$DURATION_{BAR,QUARTER,EIGHTH,SIXTEENTH,QUARTER_TRIPLET,EIGHTH_TRIPLET,SIXTEENTH_TRIPLET}` (µs at current tempo).
- `$DISTANCE_BAR_START` (µs since bar start of the Note On), `%NOTE_DURATION[<note>]` (µs held).
- `$NI_SONG_POSITION`, `$NI_BAR_START_POSITION` (ticks @960 PPQ; bar start −1 in Pro Tools), `$NI_TRANSPORT_RUNNING`, `$SIGNATURE_NUM`, `$SIGNATURE_DENOM`.
- `$NI_DATE_{YEAR,MONTH,DAY}`, `$NI_TIME_{HOUR,MINUTE,SECOND}` [7.10+].
- Tempo-sync units (for `*_UNIT` engine pars): `$NI_SYNC_UNIT_{ABS,WHOLE,WHOLE_TRIPLET,HALF,HALF_TRIPLET,QUARTER,QUARTER_TRIPLET,8TH,8TH_TRIPLET,16TH,16TH_TRIPLET,32ND,32ND_TRIPLET,64TH,64TH_TRIPLET,256TH,ZONE}` (ABS = not synced).

Host sync:
- `$DURATION_BAR` is 0 in standalone Kontakt with its transport stopped; guard against 0 and fall back to `$DURATION_QUARTER * 4`.
- `on listener` beat ticks can be dropped during host tempo changes. Re-sync counters on transport start and on jumps of `$NI_SONG_POSITION` instead of only counting ticks.
- To lock a sequencer to the host timeline, derive the step from `$NI_SONG_POSITION`. Time signature changes break this: the host's tempo and signature map is not available.
- `$NI_SIGNAL_TRANSP_START` fires reliably in every host; reset round-robin and random-generator state there so renders are consistent.
- Wait times jitter, more so for short waits. Don't rely on short `wait()`s for sample-accurate timing.

## Async model

Loading/saving, purge and FX-slot changes are async: the command returns an ID (`$id := cmd(...)`), then `on async_complete` fires with `$NI_ASYNC_ID = $id`. Simpler: `wait_async(cmd(...))`. In `on init` such ops run synchronously (slows load; prefer `on persistence_changed`). `on async_complete` fires for every async op of the slot: store each returned ID and act only on a matching `$NI_ASYNC_ID`, checking `$NI_ASYNC_EXIT_STATUS`. A busy flag set at start and cleared on completion keeps a user from starting the same load twice.

## Other built-ins

- `$CURRENT_SCRIPT_SLOT` (0-based), `$NUM_GROUPS`, `$NUM_ZONES`, `$NUM_OUTPUT_CHANNELS`, `$PLAYED_VOICES_INST`, `$PLAYED_VOICES_TOTAL`, `$REF_GROUP_IDX`, `%GROUPS_SELECTED[<group>]`.
- `$NI_KONTAKT_IS_HEADLESS` [6.5+] (no GUI, e.g. Maschine+), `$NI_KONTAKT_IS_STANDALONE` [7.2+].
- `$NI_NOT_FOUND` [7.1+] — returned by `get_*_idx()` lookups. The deprecated `find_group()`, `find_mod()` and `find_target()` return 0 when nothing matches, which is a valid index; use the `get_*_idx()` forms in new code. Deprecated commands keep working.
- Knob units: `$KNOB_UNIT_{NONE,DB,HZ,PERCENT,MS,ST,OCT}`.

## Preprocessor & system scripts

- `SET_CONDITION(<sym>)`, `RESET_CONDITION(<sym>)`
- `USE_CODE_IF(<sym>) ... END_USE_CODE`, `USE_CODE_IF_NOT(<sym>) ... END_USE_CODE`
- System-script bypass symbols (use with `SET_CONDITION`): `NO_SYS_SCRIPT_GROUP_START`, `NO_SYS_SCRIPT_PEDAL` (CC64 sustain), `NO_SYS_SCRIPT_RLS_TRIG`.
- `reset_rls_trig_counter(<note>)`, `will_never_terminate(<event-id>)` — for custom release-trigger handling.

## PGS (Program Global Storage, cross-slot shared memory)

Key ids are bare identifiers (alphanumeric, not starting with digit, ≤64 chars, UPPERCASE by convention), not variables.

- `pgs_create_key(<key>, <size ≤256>)`, `pgs_key_exists(<key>)`, `pgs_set_key_val(<key>, <idx>, <value>)`, `pgs_get_key_val(<key>, <idx>)`
- Strings: `pgs_create_str_key(<key>)`, `pgs_str_key_exists(<key>)`, `pgs_set_str_key_val(<key>, <string>)`, `pgs_get_str_key_val(<key>)`
- Any set fires `on pgs_changed` in all slots, including the slot that made the change.
- Scope is one instrument: slots of other instruments in the multi don't see the keys.
- PGS is not persistent, only a channel between slots. Pattern: one leader slot owns the persistent state and broadcasts it with `pgs_set_key_val()` in its `on persistence_changed`; the other slots update in `on pgs_changed`.
- Changes made while an `on pgs_changed` is suspended in a `wait()` do not trigger it again; they are lost. Keep `wait()` out of `on pgs_changed` or re-read all keys after the wait.
- Other ways to pass data to later slots: event parameters (`events.md`) and `set_rpn()`/`set_nrpn()`.
