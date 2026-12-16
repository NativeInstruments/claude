#!/bin/sh
# Which Maschine+ image is running, and what that means for development.
# Usage: ssh root@maschine-plus.local sh -s < detect-image.sh
. /etc/os-release
image=$(echo "$NAME" | sed -n 's/.*(\(.*\)).*/\1/p')
root=$(findmnt -no SOURCE / 2>/dev/null)
opts=$(findmnt -no OPTIONS / 2>/dev/null)
case "$image" in
    ni-maschine-plus-developer) kind=developer ;;
    maschine-image-release-x86) kind=release ;;
    maschine-image-recovery-x86) kind=recovery ;;
    *) kind=unknown ;;
esac
echo "image:      $image ($kind), version $VERSION_ID"
echo "kernel:     $(uname -r)"
if command -v ni-system-tools-cli >/dev/null; then
    echo "system:     ni-system-tools present (system 2.4.0 or later: /AGENTS.md, watchdog stand-in, docs)"
else
    echo "system:     no ni-system-tools (an official release 2.3.1 or older: stand-in is ni-cgos-reset-watchdog)"
fi
echo "root:       $root, $(echo "$opts" | cut -d, -f1)"
case "$root" in
    /dev/mmcblk1*) storage=eMMC ;;
    /dev/sd*) storage="USB drive" ;;
    *) storage="$root" ;;
esac
echo "storage:    $storage"
if [ -x /usr/bin/maschine-headless ]; then
    echo "maschine:   installed, $(systemctl is-active maschine) ($(systemctl is-enabled maschine 2>/dev/null))"
else
    echo "maschine:   not installed"
fi
echo "watchdog:   stand-in ni-system-tools-watchdog $(systemctl is-active ni-system-tools-watchdog 2>/dev/null)"
echo "demo:       ni-maschine-plus-demo $(systemctl is-active ni-maschine-plus-demo 2>/dev/null)"
echo "display fb: $( [ -e /dev/fb0 ] && echo /dev/fb0 || echo none)"
echo "audio:      $(sed -n 's/^ *\([0-9]*\) \[\([^ ]*\) *\].*/card \1 (\2)/p' /proc/asound/cards 2>/dev/null | head -n 1)"
echo "SD card:    $(findmnt -no TARGET /dev/mmcblk0p1 2>/dev/null || echo not mounted)"
for c in gcc g++ cmake go gdb strace perf; do command -v $c >/dev/null && have="$have $c"; done
echo "toolchain: ${have:- none (no compiler on this image)}"
echo "python:     $(python3 --version 2>&1)"
