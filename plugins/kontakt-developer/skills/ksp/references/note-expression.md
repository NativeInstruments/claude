# Note expression (MPE / MIDI 2.0), per-note controllers, child notes [8.16+]

Everything in this file is [8.16+]. Per-note expression from MPE controllers and MIDI 2.0 hosts reaches scripts as six note expression types. Scripts can receive, send and consume them, and pass them from a trigger note to the notes played for it (child notes). High-resolution (real) controller and velocity values are in `events.md`.

Like other events, a note expression is seen only by slots after the one that created or handled it; a script never receives the expressions it sends.

## Callbacks and `send_note_<type>`

Each callback exposes `$EVENT_ID` (the note the expression is addressed to) and one read-only value variable. `send_note_<type>(<event-id>, <value>)` sends one, in the same units.

| Callback | Variable | Type | Unit / range | `$NI_CALLBACK_TYPE` | Send with |
|---|---|---|---|---|---|
| `on note_volume` | `$NOTE_VOLUME` | int | millidecibels (0 dB = 0, full scale = 12041) | `$NI_CB_TYPE_VOLUME` | `send_note_volume` |
| `on note_pan` | `$NOTE_PAN` | int | −1000 (L) … 1000 (R) | `$NI_CB_TYPE_PAN` | `send_note_pan` |
| `on note_tuning` | `$NOTE_TUNING` | int | millicents (100000 = 1 semitone) | `$NI_CB_TYPE_TUNING` | `send_note_tuning` |
| `on note_expression` | `~NOTE_EXPRESSION` | real | 0.0 … 1.0 | `$NI_CB_TYPE_EXPRESSION` | `send_note_expression` |
| `on note_brightness` | `~NOTE_BRIGHTNESS` | real | −1.0 … 1.0 | `$NI_CB_TYPE_BRIGHTNESS` | `send_note_brightness` |
| `on note_timbre` | `~NOTE_TIMBRE` | real | −1.0 … 1.0 | `$NI_CB_TYPE_TIMBRE` | `send_note_timbre` |

Receiving:
- The integer types use the units of the matching `change_*` command, so they apply directly: `change_tune($EVENT_ID, $NOTE_TUNING, 0)`, `change_vol($EVENT_ID, $NOTE_VOLUME, 0)`, `change_pan($EVENT_ID, $NOTE_PAN, 2)`. The reals have no `change_*` counterpart; convert with `int()` before integer math.
- Don't also apply a value that a matching Poly modulator handles: `change_vol()` in `on note_volume` with a Poly Volume modulator active applies the gain twice. Poly modulators are set up in the instrument; they have no KSP syntax.
- There is no `get_note_<type>()`: to use a value outside its callback, store it in your own variable.
- Assigning to a value variable is a compile error. To change what later slots see, consume the event and send a new value:

  ```
  on note_tuning
      consume_event()
      send_note_tuning($EVENT_ID, $NOTE_TUNING / 2)
  end on
  ```

Sending:
- `<event-id>`: a single ID, `$ALL_EVENTS` (every note in the program), `by_marks(<mark>)`, `children_of()` or `descendants_of()`.
- The value's type must match the table: a real for an integer statement, or the reverse, is a syntax error.
- Volume saturates at about 12041 millidecibels, tuning at ±120 semitones.
- Rejected in `on init` and in multi scripts.

## `consume_event()`

Claims the current event: later slots and the modulators don't receive it, and child notes don't inherit it. It acts only on the current callback's event type. Available in `on note`, `on release`, `on controller`, `on note_controller`, `on poly_at`, `on rpn`, `on nrpn`, `on midi_in` and the six note expression callbacks. `ignore_event()`, `ignore_controller()` and `ignore_midi()` are unchanged.

## Per-note controllers (MIDI 2.0)

External MIDI 2.0 per-note controllers reach `on note_controller` first (`$NC_NUM`, `$NC_NOTE`, `$NC_VALUE`, `~NC_VALUE`), tied to their note's event ID for the note's whole lifetime, also after legato or retrigger.

- Unless the script claims it there with `ignore_controller()` or `consume_event()`, it continues as a note expression and then reaches the Poly modulators.
- Existing scripts behave as before when no per-note data arrives.
- Per-note management messages are not dispatched to `on note_controller`.
- Sending: `set_note_controller()` numbering and range checks are in `events.md`.

## Child notes

A script that plays its notes with `play_note()` from a trigger note can declare them children of the trigger; note expression addressed to the trigger then reaches them.

- `set_event_parent(<child-event-id>, <parent-event-id>)` — the child takes the same addressing as `set_event_mark()` (single ID, `$ALL_EVENTS` or `by_marks()`); the parent must be one concrete event ID. Re-parenting overwrites. Rejected in `on init` and in multi scripts.
- `children_of(<event-id>)` — direct children; `descendants_of(<event-id>)` — the whole subtree. Neither includes the note itself.
- The filters are syntax, not values (`$x := descendants_of($EVENT_ID)` does not compile). They work as the event-id argument of `change_vol`, `change_pan`, `change_tune` (all modes), `set_event_par`, `set_event_par_arr`, `send_note_*`, `fade_in`, `fade_out` (with or without curve), `note_off`, `note_off_no_cb`, `set_kill_priority`, `dont_use_machine_mode` and `redirect_output`.

```
on init
    declare $i
    declare $child
end on

on note
    $i := 1
    while ($i <= 4)
        $child := play_note($EVENT_NOTE + $i * 3, $EVENT_VELOCITY, 0, -1)
        set_event_parent($child, $EVENT_ID)
        inc($i)
    end while
end on

on note_pan
    change_pan(descendants_of($EVENT_ID), $NOTE_PAN, 0)
end on
```

Inheritance (enabled by `set_event_parent()` alone):
- A note expression that is not consumed and not taken by a matching Poly modulator on its note passes to the note's children; the same decision is made again at every hop. A note with no voices always passes it on, and so does a sounding note without a matching modulator.
- Cycles are legal but bounded: an inherited expression stops after 32 hops. The relation is local to the program; the hop budget restarts in a receiving program across a Tool.
- Poly aftertouch never becomes a note expression, so it is not inherited.

## Tool scripts

In a Tool script, `play_note()` creates a real note event: its ID works with `send_note_<type>` and the `change_*` commands, and non-MIDI events pass on to the programs downstream. Host expressions are delivered once to each instrument that received the note, and expressions created in a Tool reach the instruments behind it.
