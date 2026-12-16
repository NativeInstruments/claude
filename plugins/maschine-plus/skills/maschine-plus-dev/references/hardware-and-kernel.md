# Hardware and kernel

## The machine

| | |
|---|---|
| CPU | Intel Atom E3940 (Apollo Lake, Goldmont), 4 cores, no SMT, 1.6 GHz, 1.8 GHz burst; x86-64 with SSE4.2, no AVX |
| RAM | 4 GB (3.7 GiB usable) |
| eMMC | 32 GB (`/dev/mmcblk1`, 29.2 GiB), see [emmc-deploy.md](emmc-deploy.md) for the partitions |
| SD card | `/dev/mmcblk0`, the user's card, mounted at `/run/media/mmcblk0p1` |
| board controller | CGOS (`/dev/cgos`, module `cgosdrv`): hardware watchdog, BIOS settings, sensors |
| USB, internal | the panel (17cc:1820 "Maschine Plus": controls, LEDs, displays, audio interface, MIDI) |
| USB, external | the host ports, and the OTG port (host by default; device mode for networking, MIDI or mass storage) |
| network | Intel Wi-Fi (`wlp1s0`, iwlwifi) and Bluetooth; USB Ethernet adapters (an AX88179 shows up as `enp0s21f0u4`). The module's own Ethernet (`enp2s0`, igb) has no carrier: no jack is wired to it |

Compile for `-march=goldmont` (or `-mtune=goldmont` with the generic x86-64 baseline) and expect no AVX. Maschine runs its
audio engine on four threads.

## Kernel

`5.15.189-rt87-yocto-preempt-rt`: Linux 5.15 with the PREEMPT_RT patch.
From its configuration:

| setting | value | means |
|---|---|---|
| `PREEMPT_RT` | y | fully preemptible; interrupt handlers run as threads with RT priorities |
| `HZ` | 1000 | |
| `NO_HZ_IDLE` | y (`NO_HZ_FULL` not set; the command line has `nohz=off`, so the tick runs always) | |
| `HIGH_RES_TIMERS` | y | `clock_nanosleep` with µs resolution |
| `CPUSETS`, `CGROUPS` | y | |
| `HIDRAW` | **not set** | no `/dev/hidraw*`: the panel's HID interface is reached through usbfs, see [peripherals.md](peripherals.md) |
| `SND_USB_AUDIO`, `SND_SEQUENCER` | m | the audio interface and ALSA MIDI sequencer |
| `DRM`, `FB` | y | the display driver `ni_mh1071_display` is an out-of-tree module |
| `PERF_EVENTS`, `UPROBES`, `FTRACE`, `FUNCTION_TRACER` | y | perf and ftrace work (the tools are on the developer image) |
| `IKCONFIG_PROC` | y | `/proc/config.gz` is there on the developer image; on a release image it was absent: try `modprobe configs` |

Kernel command line (barebox, `ni-maschine-defaults.sh`): `rootwait rootfstype=ext4 fsck.repair=yes nohz=off
raid=noautodetect efi=runtime`, plus a serial console on non-release images and `isolcpus=1,2,3` when CPU isolation is
on (below). `cat /proc/cmdline` shows the active one.

## Real-time setup

What a release image looks like with Maschine running:

| thread | policy, priority |
|---|---|
| `migration/N` (kernel) | FIFO 99 |
| `irq/…-xhci_hcd` (USB: the panel and the audio interface) | FIFO 85 (rtirq puts the USB IRQ first) |
| Maschine `AlsaAudioThread`, `RTWatchdog` | FIFO 85 |
| Maschine `AudioWorker 1..3` | FIFO 84 |
| Maschine `AlsaMIDI` | FIFO 75 |
| other IRQ threads (eMMC, SD, Ethernet, Wi-Fi, …), `watchdogd` | FIFO 50 |
| `NIHardwareConnectionService` | RR 40 |

- **rtirq** (`rtirq.service`, oneshot at boot) sets those IRQ thread priorities; `rtirq status` lists them.
- **RT throttling** is on: `kernel.sched_rt_runtime_us = 950000` of `1000000`. A runaway FIFO thread gets 95 % of a core,
  the rest stays for everyone else.
- **CPU frequency**: `amd64_performance.service` sets the governor to `performance` at boot (the kernel default is
  ondemand); `scaling_cur_freq` sits at ~1.79 GHz.
- **Limits**: there is no `/etc/security/limits.conf`; a non-root login shell has `ulimit -r` 0. Give a service its
  limits in the unit: Maschine has `LimitRTPRIO=97` and `LimitMEMLOCK=3.5G`. Root has no limit.
- **Your audio thread**: FIFO between 70 and 84 (below the USB IRQ thread at 85, so the interface is serviced first),
  `mlockall(MCL_CURRENT|MCL_FUTURE)`, no allocation, no locks, no file or network I/O on that thread. Worker threads a
  little lower. See [audio.md](audio.md).

## CPU isolation

Barebox adds `isolcpus=1,2,3` to the kernel command line when `ENABLE_CPU_CORE_ISOLATION=1`; the `ni-isolcpus` tool
(`isolcpus -s` shows, `isolcpus -t` toggles, then reboot) sets that in the boot environment. With it, only core 0
runs ordinary tasks and cores 1–3 run only what is pinned there (`taskset`, `sched_setaffinity`, `CPUAffinity=` in a
unit). Release images run without it. It changes the boot configuration: ask before toggling it on someone's device.

## Sensors

Temperatures and voltages come from the board controller through CGOS: `libcgos.so` (ctypes, as the watchdog code
of `ni-system-tools` does). No command-line sensor tool was found on either image, and there is no lm-sensors.
