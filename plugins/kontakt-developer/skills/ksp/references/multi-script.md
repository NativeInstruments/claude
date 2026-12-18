<!-- Condensed from the KSP Reference Manual: Multi Script -->

# KSP multi script

Same syntax as instrument scripts, but a raw MIDI processor (saved with the multi, KSP button in multi header).

- Callbacks: `on init`, `on persistence_changed`, `on midi_in` (every MIDI event), `on ui_control (...)`.
- `$EVENT_ID` exists for every MIDI event (not only notes).
- Not available: `change_note()`, `change_velo()`, `play_note()`, `note_off()` and other voice/note-event commands, including `send_note_*` and `set_event_parent()` [8.16+]. Modify events with `set_event_par()` instead.
- `ignore_midi` — drop the triggering event. `consume_event()` [8.16+] also works in `on midi_in` (see `note-expression.md`).
- `set_midi(<channel>, <command>, <byte1>, <byte2>)` — emit any MIDI event.
- `event_status()` returns `$EVENT_STATUS_MIDI_QUEUE` for active MIDI events.

Built-ins:
- `$MIDI_CHANNEL` (0…63 = 4 ports × 16), `$MIDI_COMMAND`, `$MIDI_BYTE_1`, `$MIDI_BYTE_2` (0…127)
- Event params for `get/set_event_par`: `$EVENT_PAR_MIDI_{CHANNEL,COMMAND,BYTE_1,BYTE_2}`

| `$MIDI_COMMAND_*` | BYTE_1 | BYTE_2 |
|---|---|---|
| `NOTE_ON` | note | velocity (0 = note off) |
| `NOTE_OFF` | note | release velocity |
| `POLY_AT` | note | pressure |
| `CC` | controller | value |
| `PROGRAM_CHANGE` | program | — |
| `MONO_AT` | pressure | — |
| `PITCH_BEND` | LSB | MSB |
| `RPN`, `NRPN` | address | value |
