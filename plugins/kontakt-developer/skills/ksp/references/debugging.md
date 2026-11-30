<!-- Debugging techniques for KSP, beyond the reference manual -->

# Debugging KSP

## Where output goes

- `message()` writes to Kontakt's status bar (last message only) and to the Creator Tools KSP Log, with instrument, slot and line. Script warnings and compile errors appear in both.
- Runtime warnings are part of debugging: an out-of-range index logs the array, index and line and the callback continues. Division by 0 is silent (returns 0), so log the divisor yourself when results look wrong.
- `watch_var(<var>)` / `watch_array_idx(<array>, <idx>)` in `on init` list the variable in the Creator Tools KSP Variables tab with its latest value and the line of the last write. Every change also writes a log line, so a fast-changing variable floods the log.
- The Creator Tools log holds up to 100,000 messages. A recompile seems to clear it, and applying any slot recompiles all slots, so read the log after the run you care about.

## Habits

- Put a unique token and the actual value in each log line, next to the expected one: `message("steps want 16 got " & $num_steps)`. A bare "FAIL" can't be diagnosed afterwards.
- Timing and interleaving bugs: log `$NI_CALLBACK_ID` with the value you track and compare the sequences (`runtime.md` explains why callbacks interleave).
- Profiling: read `$KSP_TIMER` (µs) before and after a block and log the difference. Example scale: a 10,000-iteration `while` loop takes about 0.5 ms.
- Remove debug code before shipping, or wrap it in `USE_CODE_IF(<sym>) … END_USE_CODE` with `SET_CONDITION(<sym>)` only in development builds.
- Keep warnings enabled in shipped products (no `disable_logging()`): a warning that reaches users is how an edge case such as an out-of-range read gets reported and fixed.

## Test scripts in other slots

Events generated in one slot reach later slots, so helper scripts can drive or observe the script under test without a MIDI controller. Run them on a test instrument, never the user's.

Driver in an earlier slot, plays a note and a CC once:

```
on init
    declare $done := 0
    set_listener($NI_SIGNAL_TIMER_MS, 300000)
end on

on listener
    if ($NI_SIGNAL_TYPE = $NI_SIGNAL_TIMER_MS and $done = 0)
        $done := 1
        play_note(60, 100, 0, 200000)
        set_controller(1, 64)
    end if
end on
```

Pitch bend arrives in later slots as `$VCC_PITCH_BEND` and mono aftertouch as `$VCC_MONO_AT`. `get_event_ids()` in the driver lists only its own events, not notes later slots generate from them.

Zone monitor in a later slot, reports which zone and sample each note plays without needing audio:

```
on init
    declare polyphonic $z
end on

on note
    wait(1)   { the zone ID is -1 until the voice has started }
    $z := get_event_par($EVENT_ID, $EVENT_PAR_ZONE_ID)
    if ($z # -1)
        message("ZT " & $EVENT_NOTE & " zone " & $z & " " & get_sample($z, $NI_FILE_NAME) & " voices " & $PLAYED_VOICES_INST)
    else
        message("ZT " & $EVENT_NOTE & " unmapped")
    end if
end on
```

Before trusting a "nothing went wrong" result, prove the test reached the code: log the inputs next to the outputs and check that voices started (`$PLAYED_VOICES_INST > 0`). A script that gates on loaded data can swallow every note, which looks like a pass.

## Dumping state to a file

To inspect many values at once, copy them into an int array and write it with `save_array_str()`. It is allowed only in `on init`, `on persistence_changed`, `on ui_control` and `on pgs_changed`, so trigger it from a debug button (or from `on persistence_changed` to dump on every load):

```
on init
    declare %dbg[8]
    declare ui_button $DBG
end on

on ui_control ($DBG)
    { index -> variable: 0 page, 1 layer }
    %dbg[0] := $page
    %dbg[1] := $layer
    save_array_str(%dbg, "/tmp/ksp_dbg.nka")   { absolute path, / separators on every OS }
end on
```

The file holds the array name on the first line, then one value per line.
