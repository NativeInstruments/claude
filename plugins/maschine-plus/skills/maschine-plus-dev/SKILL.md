---
name: maschine-plus-dev
description: Write your own software for the Maschine+ (x86-64, Intel Atom E3940, NativeOS with a PREEMPT_RT kernel) - tell the release image (eMMC, read-only, Maschine owns the hardware) from the developer image (USB drive, writable, compilers, no Maschine); kernel and real-time settings; real-time audio and MIDI through ALSA; the displays (/dev/fb0, text console), pads, knobs, buttons and LEDs (the panel's HID interface), SD card, USB, network, Bluetooth and USB OTG; the NI system services (watchdog, boot counter, recovery, airplane mode, SSH, logging); which languages run on which image (Python, C/C++, Go, Node, Rust, Cmajor); moving a program to the eMMC; debugging. Use whenever a task means building an app, service, instrument or tool that runs on the Maschine+, or asks how its hardware, kernel or system services work - "write a synth for the maschine-plus", "draw on the displays", "read the pads", "run my program at boot", "make it run without maschine", "reset the boot counter", "install my app on the eMMC".
license: Apache-2.0
---

# Developing for the Maschine+

The Maschine+ is a standalone groovebox built around an x86-64 computer: a computer-on-module with an Intel Atom E3940
(4 cores, 1.6 GHz, 1.8 GHz burst), 4 GB of RAM, a 32 GB eMMC and an SD card slot. Pads, buttons, knobs, LEDs and the
two displays sit on a USB device inside the case (the "panel", USB 17cc:1820), and so does the audio interface. The
operating system is a Yocto (kirkstone) Linux that NI internally calls NativeOS (the name in `/etc/os-release`), with
glibc 2.35, systemd and a PREEMPT_RT kernel.

You reach it as `root@maschine-plus.local` over ssh (Ethernet, Wi-Fi, or USB OTG networking). Everything below was
checked on a device.

## First: which image is running?

```bash
ssh root@maschine-plus.local sh -s < scripts/detect-image.sh
```

| | release image | developer image |
|---|---|---|
| `/etc/os-release` `NAME` | `... (maschine-image-release-x86)` | `... (ni-maschine-plus-developer)` |
| boots from | eMMC (`/dev/mmcblk1`) | USB drive (`/dev/sda`), the eMMC stays untouched |
| root file system | **read-only**, replaced by every system update | writable |
| owns the hardware | the Maschine app (`maschine.service`) | nobody: the hardware demo `ni-maschine-plus-demo` runs on the left display until you stop it, a text console with root logged in on the right one |
| watchdog | fed by Maschine; stand-in started when Maschine stops | fed from boot by `ni-system-tools-watchdog` |
| boot counter | reset by Maschine ~10 s after it starts | not counted: the image boots without the bootchooser |
| SSH | off until enabled (`ni-system-tools-cli ssh enable`, or from the app) | on, root without a password |
| compilers | none | gcc/g++ 11.5, CMake, Ninja, make, autotools, Go 1.17, gdb, strace, perf, valgrind, the `-dev` files of every library, kernel headers |
| displays | Maschine draws on them; the framebuffer driver is blacklisted (`ni-mh1071-display on [single\|dual]`) | `/dev/fb0` left and `/dev/fb1` right from boot (dual layout) |

Develop on the developer image; ship to the release image (see "From the developer image to the eMMC").

## Rules that keep the device booting (release image)

1. **The watchdog resets the board unless something feeds it.** Maschine feeds it. When `maschine.service` stops,
   crashes or is killed, it starts `ni-system-tools-watchdog`, which keeps feeding. Running Maschine outside its unit,
   or a Maschine that hangs without exiting, needs `systemctl start ni-system-tools-watchdog` first.
2. **Three boots in a row without a boot-counter reset start the recovery system.** Maschine resets it; while Maschine
   is disabled, run `ni-bootcntr-reset -m` (or `ni-system-tools-cli boot reset-counter main`) after every boot, or do
   it from your own service.
3. **The root file system is read-only and replaced by every system update.** `mount -o remount,rw /` … `sync;
   mount -o remount,ro /` for a change; `/home` and `/ni` are the persistent, writable partitions. Programs go to
   `/ni`, not `/home`.
4. **Do not run** `ni-factory-reset`, `ni-boot-selector` or `ni-barebox-editenv` unless asked: they
   erase data, change what boots next, or change the boot loader.
5. **Only one program can own the panel and the audio interface.** On the release image that is Maschine: stop it
   (rule 1 applies) before your program opens them. On the developer image stop the demo:
   `systemctl stop ni-maschine-plus-demo` (`disable` to keep it off); for the right display too, stop the text
   console (`systemctl stop ni-mh1071-console`).

On the device, `/AGENTS.md` and `/usr/share/doc/ni-system/` describe the system. System update 2.4.0 and later have
them; 2.3.1 and earlier do not.

## Where to read next

| topic | file |
|---|---|
| CPU, memory, storage, the RT kernel, priorities, rtirq, isolcpus | [references/hardware-and-kernel.md](references/hardware-and-kernel.md) |
| real-time audio and MIDI: ALSA, period sizes, threads, Python without numpy | [references/audio.md](references/audio.md) |
| displays and their text console (`ni-mh1071-console`), pads/buttons/knobs/LEDs, SD card, USB, Bluetooth keyboards (`ni-bt-keyboard`), network, groups and udev | [references/peripherals.md](references/peripherals.md) |
| the NI system services: watchdog, boot counter, reboot targets, airplane mode, SSH, OTG, logging | [references/system-services.md](references/system-services.md) |
| languages per image: Python, C/C++, Go, Node, Rust, Cmajor; the missing `/lib64` loader path | [references/languages.md](references/languages.md) |
| moving your work to the eMMC: partitions, what survives updates, running at boot without Maschine | [references/emmc-deploy.md](references/emmc-deploy.md) |
| debugging on each image | [references/debugging.md](references/debugging.md) |

## The reference program

`/usr/bin/ni-maschine-plus-demo` (a Python script, package `ni-maschine-plus-demo`; the developer image runs it at
boot as `ni-maschine-plus-demo.service`) uses every part of the
hardware from plain Python 3 with no extra modules: it draws on one display (left, or `--display right`) in either
layout of the display driver (one 480×272 framebuffer per display, or its half of one 960×272 `/dev/fb0`; see
references/peripherals.md), shows eight views that the buttons above the displays switch, reads pads (with velocity
and pressure), buttons, knobs, the touchstrip and the pedal, sets the LEDs, and plays a drum kit and an 8-voice synth
through ALSA from a real-time process of its own, about 12 ms from a pad hit to its sound (references/audio.md).
Settings of the service: `/etc/default/ni-maschine-plus-demo`. Its comments document the HID report layouts and the
LED byte format. Read it before writing a driver of your own; copy from it.

## Examples (checked on the developer image, 2026-12-04; Node and Rust again on 2026-12-09)

| | what | language |
|---|---|---|
| `/usr/bin/ni-maschine-plus-demo` (on the device) | everything: displays, controls, LEDs, drums and synth | Python, standard library only |
| [examples/node/fb-demo.js](examples/node/fb-demo.js) | animation on both displays in either layout (finds the framebuffers by name), 30 fps | Node (nvm) |
| [examples/rust-sine](examples/rust-sine) | a sine on the audio interface, real-time thread, Maschine's period settings | Rust (`alsa`, `libc` crates) |
| [examples/cmajor-jit](examples/cmajor-jit) | a Cmajor patch JIT-compiled by `libCmajPerformer.so` and played through ALSA | C++ host, Cmajor |

Installation steps and the traps (the missing `/lib64` loader path, building Cmajor's engine from source) are in
[references/languages.md](references/languages.md).

A complete CMake project, two VST3 plug-ins built on the developer image (preset `host`) or with the Maschine+ SDK
(preset `maschine-plus`, on Linux or in a Docker container on macOS and Windows), is in Maschine Plus Lab, the developer
documentation of the Maschine+ (on the device from system 2.4.0 on: `/usr/share/doc/ni-maschine-plus-lab/`): the examples "Build the example
plug-ins on the device" and "Build the example plug-ins with the SDK", and the page "Maschine+ SDK".
On the developer image (checked 2026-12-09): `cmake --preset host` and `cmake --build --preset host` in about two
minutes, the VST3 validator passes 47 of 47 tests for each plug-in, and `ni-plugin-info -s -j <dir> <bundle>` (on the
developer image too) scans the bundles; without network, `-DFETCHCONTENT_SOURCE_DIR_VST3SDK=<checkout>` builds
from a local VST3 SDK.

## Working from the Mac

- `ssh root@maschine-plus.local`; a reflashed device has a new host key (`-o StrictHostKeyChecking=no
  -o UserKnownHostsFile=/dev/null` for a device you just flashed).
- Copy with `tar` over ssh; the release image has no `rsync` (the developer image does):
  `COPYFILE_DISABLE=1 tar -C <dir> -cf - <files> | ssh root@maschine-plus.local 'tar -C <dest> -xf -'`.
- The release image's tools are busybox: `head -n 5` (not `head -5`), no `paste`, no `getent`, no `timeout`.
- Process names are cut to 15 characters (`pkill -x` with a longer name matches nothing).

## License and trademarks

This skill and its examples are under the Apache License 2.0. Product names in it are trademarks of their owners:
the page "Licenses and trademarks" of Maschine Plus Lab lists them.
