<!-- Runtime behaviour of the KSP interpreter, not covered by the reference manual -->

# KSP runtime: execution model and performance

## Execution model

- All KSP runs on Kontakt's realtime audio thread. Only async commands (loading, purging, FX-slot changes, user-zone setters) do their work elsewhere.
- Callbacks run **one at a time**. A `wait()` suspends the callback and lets others run; it resumes at the next statement when the time has passed. Expired waits resume in the order they were queued.
- Consequence: a second instance of the same callback (another `on note`, or a UI callback re-fired by host automation) can run while the first is suspended, and global variables may have changed by the time the first resumes. Per-note state belongs in `polyphonic` variables or event parameters (`events.md`).
- Every callback invocation has its own `$NI_CALLBACK_ID`. `on ui_controls` has a separate ID from the widget's `on ui_control` and runs before it.
- `on init` is synchronous: no `wait()`, no `call`, and async commands block until done.
- `on ui_update` fires on any Kontakt GUI change and is rarely the right place for logic; keep `wait()` out of it.
- Host automation probably fires `on ui_control` at most once per audio buffer.

## Cancelling long work

When a newer run of the same work should replace an older one (the user moves a control again, a new listener tick starts playback), store the callback ID in a global at the start and stop when it no longer matches:

```
on init
    declare $work_cb := -1
    declare $i
end on

on ui_control ($Rebuild)
    $work_cb := $NI_CALLBACK_ID
    $i := 0
    while ($i < 100000 and $work_cb = $NI_CALLBACK_ID)
        { one chunk of work }
        inc($i)
        if ($i mod 1000 = 0)
            wait(1)   { lets a newer callback take over $work_cb }
        end if
    end while
end on
```

`$i` is global here, so a restarted run resets it; that is fine because the older run stops at its next check. Use separate counters when runs must not share state.

## Performance

Figures from Kontakt 7 benchmarks on one machine; treat them as relative.
- A bare `inc()` loop iteration costs about 60 ns (~17 million per second). Looping over 1000 widgets is fine.
- Int and real math cost about the same (real addition ~5 ns slower; multiply/divide equal). Each operator, conversion or built-in call adds roughly 10–25 ns, so cost grows with the number of operations, not their type. `pow()` costs about as much as a multiply plus a divide.
- Kontakt doesn't fold constants: `$x * 1000000 / 127` is slower than the same operation on variables. Precompute constant parts of hot expressions (`~k := 1000000.0 / 127.0` in `on init`).
- `set_control_par()` is the most expensive call on a hot path. Write only what changed, and only for what is visible (e.g. the current page).
- Engine parameters on many groups are expensive; see `engine.md`.
- UI costs: see `ui.md` (panels, automation IDs). Widget count alone rarely matters.
- Heavy scripts in one instrument have not been observed to affect another; Kontakt's multicore setting usually helps heavy instruments.
