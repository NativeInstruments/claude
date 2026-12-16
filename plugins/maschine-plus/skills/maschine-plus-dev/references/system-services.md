# The NI system services

Two D-Bus services of `ni-system-tools` perform the system operations, so that the Maschine app does not need
root. `ni-system-tools-cli` (root) calls them from a shell; your program can call the same methods over D-Bus.

| service | runs as | covers |
|---|---|---|
| `com.nativeinstruments.System` (`ni-system-tools.service`) | root | SSH, boot counter, dirty flags, reboot target, USB OTG |
| `com.nativeinstruments.Tools` (`ni-tools.service`) | ni-maschine | watchdog, power off and reboot, two whitelisted services, airplane mode, VST scan |

Only root and the user `ni-maschine` may call them (D-Bus policy). Both start on the first call. The full method list
is in `/usr/share/doc/ni-system-tools/README.md` and ni-system-tools-cli(8) on system 2.4.0 and later;
official releases up to 2.3.1 have an older set of tools: check `command -v ni-system-tools-cli` and `--help` there.

## ni-system-tools-cli

```
ni-system-tools-cli status                                   # unlock, SSH, reboot target, OTG, airplane mode
ni-system-tools-cli watchdog reset                           # feed the watchdog once
ni-system-tools-cli boot reset-counter [main|recovery]       # reset a boot counter (default main)
ni-system-tools-cli boot reboot-target [normal|recovery|recovery-auto|factory-reset]
ni-system-tools-cli boot dirty main|recovery on|off           # a dirty partition is not booted
ni-system-tools-cli ssh [status|enable|disable] [--password ask|-]
ni-system-tools-cli otg [status] | otg set mass-storage midi ethernet | otg off
ni-system-tools-cli airplane [on|off]
ni-system-tools-cli power off|reboot
ni-system-tools-cli service start|stop|restart ntk-daemon|native-system-logger
ni-system-tools-cli vst scan <path>
ni-system-tools-cli enhancements [status|unlock]
```

From a program, use Python with `dbus` or `busctl` (both on every image):

```bash
busctl call com.nativeinstruments.Tools /com/nativeinstruments/Tools com.nativeinstruments.Tools.Watchdog Reset
busctl call com.nativeinstruments.System /com/nativeinstruments/System com.nativeinstruments.System.Boot ResetBootCounter s main
```

## Watchdog

The board's hardware watchdog (CGOS watchdog 0, `/dev/cgos`) resets the device unless it is fed. Feeders:

| feeder | when |
|---|---|
| the Maschine app, through `Tools.Watchdog.Reset` | while Maschine runs (release image) |
| `ni-system-tools-watchdog.service` (`ni-tools.py --watchdog-keepalive`, every 10 s) | started by `maschine.service` whenever Maschine stops, crashes or is killed (2.4.0 and later); **enabled at boot on the developer image** |
| you: `ni-system-tools-cli watchdog reset`, or the D-Bus call | whenever you take over from Maschine |

- To run your own program instead of Maschine on a release image: `systemctl start ni-system-tools-watchdog`
  (it is harmless next to Maschine), then stop Maschine. On official releases up to 2.3.1 the stand-in is `ni-cgos-reset-watchdog`.
- If the device must reset when your program hangs, call `Watchdog.Reset` from the program's main loop every few
  seconds, instead of relying on the stand-in.

## Boot counter and recovery

Barebox's bootchooser boots the main system (`a`) while it has boot attempts left (3 by default) and the recovery
system (`r`) otherwise. Every boot takes one attempt; Maschine gives them back about 10 s after it starts
(`System.Boot.ResetBootCounter main`, the same as `ni-bootcntr-reset -m`). The developer image boots without the
bootchooser and does not count boots.

- While Maschine is disabled, reset the counter after every boot. If nothing resets it, the third boot starts the
  recovery system. In a service of your own: `ExecStartPost=+/usr/bin/ni-bootcntr-reset -m` once your program is up.
- `boot reboot-target recovery` makes the next reboot start the recovery system; `factory-reset` makes the recovery
  system reset the device (erases the user's data: never without being asked). `normal` clears it.
- `boot dirty main on` marks the main system unbootable (used while a partition is being rewritten).
- Barebox reads `/boot/EFI/BOOT/maschine.env` (attempts, priorities, CPU isolation) and keeps its counters in an EFI
  variable; ni-barebox-editenv(8) edits them. Leave both alone unless that is the task.

## SSH

Release image: SSH is off until `ssh enable` (or Maschine's settings) turns it on; that also sets root's password
(given, or generated and printed) and shell, and survives reboots. `ssh disable` turns it off again.
Developer image: always on, root has no password.

## USB OTG

`otg set` with any of `ethernet` (USB network to a computer), `midi` (USB MIDI device), `mass-storage` (exports the SD
card, which is unmounted meanwhile). `otg off` returns the port to host mode. Each change takes a few seconds (5 s or
more with ethernet).

## Airplane mode

`airplane on` soft-blocks Wi-Fi and Bluetooth through `/dev/rfkill` and switches NetworkManager's radios off; it is
saved in `/home/ni-maschine/.config/ni-system-tools/airplane-mode` and restored at boot.

## Logging

- **The journal** is in RAM (`/var/log` → `/var/volatile/log`): `journalctl -b`, `journalctl -u <unit>`, lost at
  every reboot. Write your logs to stdout and stderr from a systemd service. The journal stores them.
- **The system logger** (`native-system-logger.service`, user ni-logger) copies the journal to the SD card. It starts
  **only if the folder `Native Instruments/logs` exists on the card** (`/run/media/mmcblk0p1/Native Instruments/logs`);
  without it the service logs "native-system-logger will not be started" and exits.
  - Logs are **encrypted**, for NI support.
  - Enable: `mkdir "/run/media/mmcblk0p1/Native Instruments/logs"`, then `ni-system-tools-cli service restart native-system-logger` or reboot.
  - Disable: remove the `logs` folder and restart the service (or reboot).
  - **Release image only.** The developer image installs the logger but not `/etc/ni-user.env` (it comes with
    the Maschine support package), so the script looks for `/logs` and never starts.
- **Keeping logs on the developer image**: write your program's log to a file on `/data`, or copy the journal there
  before rebooting (`journalctl -b > /data/journal-$(date +%s).txt`).

## Other services worth knowing

| unit | what |
|---|---|
| `ni-disks.service` | D-Bus `com.nativeinstruments.Disks`: `Eject`, `Format`, `Unmount` |
| `ni-installer.service` | D-Bus `com.nativeinstruments.Installer`: install and uninstall product packages |
| `ntk-daemon.service` | NI account, products and content (release image) |
| `rtirq.service`, `amd64_performance.service` | IRQ priorities, CPU governor (see [hardware-and-kernel.md](hardware-and-kernel.md)) |
| `ni-mcp-proxy.socket` | port 3019 → Maschine's MCP server on `127.0.0.1:3009` |
