# Real-time audio and MIDI

## The interface

The built-in audio interface is a USB Audio Class 2 device on the panel (high speed), ALSA card 0, `hw:Plus` (`hw:0`):

| | playback | capture |
|---|---|---|
| channels | 4 (two stereo pairs; ALSA labels them FL FR FC LFE) | 2 (the inputs) |
| format | `S32_LE`, 24 significant bits | `S32_LE`, 24 bits |
| rates | 44100, 48000, 88200, 96000 | same |
| endpoint | asynchronous, explicit feedback, 125 µs packets | |

It has no ALSA mixer controls (`amixer -c0 scontrols` is empty): levels are set in software. Plus `midiC0D0` (the device's MIDI in/out, raw MIDI) and the sequencer (`seq`). Device nodes are `root:audio` 0660:
your program needs group **audio**.

Maschine runs it at 44.1 kHz, **period 128 frames, buffer 256** (2.9 ms per period, 5.8 ms buffer), interleaved,
4 channels. That is a good default for your own engine too; 64-frame periods work but leave little margin.

Only one program can open the PCM: on the release image stop Maschine first (watchdog stand-in: see
[system-services.md](system-services.md)), on the developer image stop `ni-maschine-plus-demo`.

## Which API

- **ALSA directly** (`libasound.so.2`). It is on every image; the headers (`alsa/asoundlib.h`) only on the developer
  image. Use `snd_pcm_open("hw:Plus", …)` with `SND_PCM_ACCESS_RW_INTERLEAVED` or mmap, set the period and buffer
  sizes explicitly, and run your own audio thread. `plughw:` converts formats at a cost.
- **No JACK, no PulseAudio, no PipeWire** on any image. Installing a server is possible on the developer image, but
  plain ALSA is what Maschine uses and is the lowest latency.
- **Python**: `ctypes` on `libasound.so.2`, as the demo does (`maschine-plus-demo.py`, class `AlsaOutput`: explicit
  hw and sw parameters, start threshold = buffer, `avail_min` = period). No `pyalsaaudio`, no numpy on the images.

## The audio thread

```c
struct sched_param p = { .sched_priority = 80 };   // below the USB IRQ thread (85)
pthread_setschedparam(pthread_self(), SCHED_FIFO, &p);
mlockall(MCL_CURRENT | MCL_FUTURE);
```

- Run it as root, or give the service `LimitRTPRIO=` and `LimitMEMLOCK=` (a non-root shell has `ulimit -r` 0).
- On that thread: no `malloc`, no locks that a lower-priority thread holds, no file, network or terminal I/O, no
  Python garbage collection (see below). Hand data to other threads through lock-free ring buffers.
- Recover from xruns: `snd_pcm_recover()` on `-EPIPE` / `-ESTRPIPE`, and count them; `xrun` messages in your log
  are the first sign the budget is too tight.
- Budget: one period of 128 frames at 44.1 kHz is 2.9 ms. Measure the share of it your processing takes
  (`clock_gettime(CLOCK_MONOTONIC)` around the render call) and keep the worst case well below 70 %.
- Spread heavy DSP over worker threads at a slightly lower priority (Maschine: 84 for workers, 85 for the ALSA
  thread). With CPU isolation on, pin the audio thread to an isolated core ([hardware-and-kernel.md](hardware-and-kernel.md)).

## Python without numpy

Pure Python is fast enough for a demo-size synth if the inner loops run in C:

- The demo mixes 128 samples as **one Python integer**, each sample in its own 64-bit lane: adding two blocks, or
  scaling one by a constant, is one big-integer operation in C ("Mixing without numpy" in the script). A block goes to
  ALSA with `int.to_bytes()` and a `memoryview(...).cast("q")`.
- Per-sample state (filters) is the expensive part: the demo runs its state-variable filters at half rate (24 kHz) and
  interpolates, about 80 µs per voice and block of 128 frames (2.7 ms at 48 kHz).
- Precompute everything else at start, so the loop is slicing and big-integer arithmetic. The demo: wavetables of one
  cycle in 24000 samples, so that a pitch of `hz` (whole Hz) is one slice `table[p:p + 64 * hz:hz]` (22 µs for two
  oscillators, against 100 µs reading a table per sample); the drums resampled to every setting of Tune at start;
  no clipping pass when a block's peak is in range; packing a block into its integer with byte slices of
  `array.tobytes()` instead of arithmetic per sample.
- Do not use `audioop`. The images have Python 3.10, but Python 3.13 removes `audioop`.
- Disable the garbage collector in the audio thread's process (`gc.disable()`, `gc.freeze()` after start-up) or keep
  allocation out of the loop; a collection in the middle of a period is an xrun.
- Python threads share the GIL: the audio thread competes with every other Python thread, and a thread that draws
  holds it for milliseconds. The demo therefore mixes in **a process of its own**, forked at start before any thread
  exists: `os.sched_setscheduler(0, SCHED_FIFO, 80)`, `mlockall(MCL_CURRENT | MCL_FUTURE)` through ctypes,
  `gc.freeze()` and `gc.disable()`. The thread that reads the panel (SCHED_FIFO 70) writes each pad hit to a
  non-blocking pipe as it arrives; pressure, knobs and the UI's statistics travel through an anonymous shared `mmap`.
  With 2 periods of 128 frames at 48 kHz: about 12 ms from the panel's report to the sound at the output (at most
  14), no xruns in 60 s with 8 synth notes and drums while the UI draws, the worst block at 63% of its period
  (measured 2026-12-09). The earlier single-process demo, with a 30 ms buffer and hits handled at the screen's frame
  rate, took 50-70 ms.
- `snd_usb_audio` runs with `lowlatency=0` on every image (`/etc/modprobe.d/snd_usb_audio.conf`), which adds a few
  milliseconds of output delay on top of the ALSA buffer.

## MIDI

- The device's own MIDI port: raw MIDI `hw:0,0` (`/dev/snd/midiC0D0`) or the ALSA sequencer (`aconnect -l`).
- USB MIDI keyboards plugged into the host ports appear as further cards (`/proc/asound/cards`).
- In USB device mode the OTG port can be a MIDI function towards a computer: `ni-system-tools-cli otg set midi`
  (see [system-services.md](system-services.md)); it appears as another raw MIDI device.
- `amidi -l`, `amidi -d -p hw:0,0` (dump), `aseqdump` (developer image) to look at what arrives.

## Tools on the images

| | release | developer |
|---|---|---|
| `aplay`, `arecord`, `amixer`, `amidi`, `aconnect` | yes | yes |
| `sox`, `oggenc` | yes (2.4.0 and later) | no |
| `alsa-utils` extras (`speaker-test`, `alsaloop`, `aseqdump`), `alsa-tools` | no | yes |

Quick test: `speaker-test -D hw:Plus -c 4 -r 44100 -F S32_LE -t sine` (developer image), or
`aplay -D hw:Plus some.wav` (needs a 4-channel S32_LE file on `hw:`; use `plughw:Plus` for any WAV).
