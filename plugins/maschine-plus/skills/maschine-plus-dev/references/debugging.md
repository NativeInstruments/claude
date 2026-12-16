# Debugging

## What each image has

| | release | developer |
|---|---|---|
| logs | `journalctl` (RAM, current boot) | same |
| debugger | none | `gdb` 11.2, `gdbserver` |
| tracing | `/sys/kernel/tracing` (ftrace is in the kernel) | plus `strace` 5.16, `perf` 5.15, `lttng` 2.13 (with kernel modules); no `ltrace`, no `trace-cmd` |
| memory | none | `valgrind` |
| latency | none | `rt-tests` (`cyclictest`, `hackbench`), `stress-ng`, `sysstat` (`mpstat`, `pidstat`), `memtester` |
| inspection | busybox `ps`, `top`, `/proc`; no `ldd`, `ss`, `lsof`, `file`, `strings`, `objdump` | `ldd`, `lsof`, `file`, binutils, `htop`, `ethtool`, `pciutils` |
| network | `iw`, busybox `ip`; no `ss`, `tcpdump`, `nmcli` | `iperf3`, `curl`, `nmcli`; no `tcpdump` |

Check with `command -v <tool>`.

## Release image: working without tools

- **Logs**: run your program as a systemd unit and read `journalctl -u <unit> -f`. The journal is lost at reboot: to
  keep it, enable the system logger on the SD card (see [system-services.md](system-services.md)).
- **Crashes**: Python: `python3 -X faulthandler`; C/C++: catch `SIGSEGV` and print a backtrace (glibc's `backtrace()`),
  or run under a static `gdbserver` you copy to `/ni`, and attach from gdb on another machine.
- **Linking**: no `ldd`. `LD_TRACE_LOADED_OBJECTS=1 ./myprog` prints the libraries the same way; on the Mac
  `objdump -p myprog | grep NEEDED`. A program that loads a library with `dlopen` shows it in `/proc/<pid>/maps`.
- **Ports**: no `ss`. `cat /proc/net/tcp` (addresses and ports in hex), or a two-line Python `socket` probe.
- **Threads and priorities**: `ps -eLo pid,tid,rtprio,cls,comm` (busybox `ps` takes `-o`), or `/proc/<pid>/task/*/stat`
  (fields 18 = priority, 41 = policy) and `/proc/<pid>/limits`.
- **Audio**: `/proc/asound/card0/pcm0p/sub0/status` (state, position, `delay`) and `hw_params` (the rate, period and
  buffer an open stream uses); `/proc/asound/card0/stream0` (endpoint state).

## Developer image

- **gdb on the device**: `gdb --args ./myprog`; the image has the `-dbg` symbols only for what you build yourself
  (compile with `-g`). Attaching to a running process works as root.
- **Remote from the Mac**: `gdbserver :2345 ./myprog` on the device, then a gdb with x86-64 Linux support (or lldb's
  `gdb-remote`) on the Mac with the same binary.
- **perf**: `perf top`, `perf record -g -p <pid>`, `perf report` on the device. `perf sched` and `perf trace` help
  with scheduling questions.
- **Latency**: `cyclictest -m -S -p 90 -i 1000 -D 60` measures how late a FIFO 90 thread wakes up on each core; run it
  with and without your load (and with `stress-ng` or `hackbench` as the noise) to see what the kernel delivers. Stop
  the demo and anything else holding the audio interface first.
- **ftrace**: `echo 1 > /sys/kernel/tracing/events/sched/sched_switch/enable; cat /sys/kernel/tracing/trace_pipe`
  for who ran when; the function tracer is in the kernel too.
- **Xruns in your own ALSA code**: count `-EPIPE` from `snd_pcm_writei`; time each period's work with
  `CLOCK_MONOTONIC`; correlate with `perf sched` or ftrace to see what preempted the audio thread.
- **valgrind**: fine for logic and leaks, far too slow for anything real-time.

## When the device misbehaves

| symptom | likely cause |
|---|---|
| reboots by itself after a minute or two | nothing feeds the watchdog: Maschine stopped without the stand-in, or your service replaced Maschine without enabling the stand-in |
| comes up in the recovery system | three boots without a boot-counter reset (Maschine disabled or crashing, nothing ran `ni-bootcntr-reset -m`) |
| your program gets `EBUSY` / "in use" on the panel or `Device or resource busy` on the PCM | Maschine or the demo still owns it |
| `Permission denied` on `/dev/bus/usb/...`, `/dev/fb0` or `/dev/snd/*` | the service lacks the group (`video`, `audio`) or the udev rule is missing on that image (see [peripherals.md](peripherals.md)) |
| `GLIBC_2.3x not found` | built against a newer glibc than 2.35 (see [languages.md](languages.md)) |
| a change in `/etc` is gone after an update | the rootfs was replaced; programs and their files go to `/ni` or into the image ([emmc-deploy.md](emmc-deploy.md)) |
