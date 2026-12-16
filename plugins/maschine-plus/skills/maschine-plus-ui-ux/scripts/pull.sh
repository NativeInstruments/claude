#!/bin/sh
# Copies the exported built-in resources (or the Custom overlay) of one version from the device's SD card here.
#   pull.sh <local dir> [Built-in|Custom] [subfolder ...]     e.g. pull.sh ~/mplus Built-in Scripts stylesheets
# The version is the running Maschine's (version.sh); MASCHINE_VERSION=3.7.3 pulls another one. The files land in
# <local dir>/<Built-in|Custom>/<version>. Without subfolders everything is copied (Built-in: 1210 files, ~1 minute).
set -e
HOST="${MASCHINE_SSH:-root@maschine-plus.local}"
ROOT="/run/media/mmcblk0p1/Native Instruments/Maschine Resources"
DEST="$1"; WHICH="${2:-Built-in}"; shift; [ $# -gt 0 ] && shift
VERSION=$("$(dirname "$0")/version.sh")
mkdir -p "$DEST/$WHICH/$VERSION"
QUOTED="."; [ $# -gt 0 ] && QUOTED=$(printf "'%s' " "$@")
ssh "$HOST" "cd '$ROOT/$WHICH/$VERSION' && tar -cf - $QUOTED" | tar -C "$DEST/$WHICH/$VERSION" -xf -
echo "$(find "$DEST/$WHICH/$VERSION" -type f | wc -l) files in $DEST/$WHICH/$VERSION"
