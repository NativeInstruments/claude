#!/bin/sh
# Copies a local overlay to the device's Custom/<version> folder and reloads the resources through the MCP server.
#   push.sh <local overlay dir> [--replace] [--no-reload]
# The version is the running Maschine's (version.sh). Files are added to and replaced in the device's folder;
# --replace removes that folder first.
set -e
HOST="${MASCHINE_SSH:-root@maschine-plus.local}"
ROOT="/run/media/mmcblk0p1/Native Instruments/Maschine Resources"
SRC="$1"; shift
REPLACE=0; RELOAD=1
for a in "$@"; do case "$a" in --replace) REPLACE=1;; --no-reload) RELOAD=0;; esac; done
[ -d "$SRC" ] || { echo "no such folder: $SRC" >&2; exit 1; }
VERSION=$("$(dirname "$0")/version.sh")
TARGET="$ROOT/Custom/$VERSION"
[ "$REPLACE" = 1 ] && ssh "$HOST" "rm -rf '$TARGET'"
COPYFILE_DISABLE=1 tar -C "$SRC" --exclude '._*' --exclude .DS_Store --exclude '*.conflict' -cf - . |
    ssh "$HOST" "mkdir -p '$TARGET' && tar -C '$TARGET' -xf - && sync && find '$TARGET' -type f | wc -l"
if [ "$RELOAD" = 1 ]; then "$(dirname "$0")/mcp.py" call reload_hardware_scripts; fi
