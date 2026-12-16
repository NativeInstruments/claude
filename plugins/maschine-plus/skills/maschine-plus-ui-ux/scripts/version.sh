#!/bin/sh
# Prints the version that names the Custom and Built-in folders of the running Maschine (e.g. 3.7.3):
# $MASCHINE_VERSION if set, else what the MCP server reports, else the newest Built-in/<version> on the card.
[ -n "$MASCHINE_VERSION" ] && { echo "$MASCHINE_VERSION"; exit 0; }
V=$("$(dirname "$0")/mcp.py" version 2>/dev/null)
[ -n "$V" ] && { echo "$V"; exit 0; }
HOST="${MASCHINE_SSH:-root@maschine-plus.local}"
ROOT="/run/media/mmcblk0p1/Native Instruments/Maschine Resources"
V=$(ssh "$HOST" "ls '$ROOT/Built-in' 2>/dev/null" | grep -E '^[0-9]+\.[0-9]+\.[0-9]+$' | sort -t. -k1,1n -k2,2n -k3,3n | tail -n 1)
[ -n "$V" ] || { echo "cannot tell the version: switch MCP Server on, or set MASCHINE_VERSION" >&2; exit 1; }
echo "MCP Server is off: using the newest export, $V" >&2
echo "$V"
