# Peripherals, groups and permissions

## Who may open what

| device | node | owner, mode | group to join |
|---|---|---|---|
| audio interface, its MIDI port | `/dev/snd/*` | root:audio 0660 | `audio` |
| displays (developer image, or after `ni-mh1071-display on`) | `/dev/fb0`, `/dev/dri/card0` | root:video 0660 | `video` |
| the panel (controls, LEDs) through usbfs | `/dev/bus/usb/001/NNN` | release: 0666, group ni-maschine (`10-native-instruments.rules`, all NI devices 17cc); developer: 0660 group video (`60-ni-maschine-plus-panel.rules`) | release: anyone; developer: `video` |
| board controller (watchdog, sensors) | `/dev/cgos` | 0660 group ni-maschine (`99-cgos.rules`) | `ni-maschine` |
| SD card files | `/run/media/mmcblk0p1` | gid disk, 0770 | `disk` |
| eMMC and SD **block devices** | `/dev/mmcblk1*`, `/dev/mmcblk0*` | root:disk 0660 | `disk` (raw write access to the whole eMMC: be careful) |
| input devices (power button) | `/dev/input/event*` | root:input 0660 | `input` |
| radios | `/dev/rfkill` | 0664 group messagebus | `messagebus` |

Two ways to run a program without root:

- **A systemd service with `DynamicUser=yes`** and `SupplementaryGroups=audio video` (and whatever else from the table).
  This is how the developer image runs its demo:

  ```ini
  [Service]
  DynamicUser=yes
  SupplementaryGroups=video audio
  NoNewPrivileges=yes
  LimitRTPRIO=80
  LimitMEMLOCK=infinity
  ExecStart=/usr/bin/my-app
  Restart=always
  ```

  `ExecStartPre=+…` runs a single step as root (the demo, `ni-maschine-plus-demo --free-display`, uses it to detach
  the text console from its display).
- **A fixed user** created at image build time (Yocto `useradd`); on a running release image `/etc/passwd` is
  read-only, so prefer `DynamicUser`.

The user `ni-maschine` (uid 808: groups ni-maschine, audio, disk, input, ni-registry, messagebus) is Maschine's;
running your own program as that user gets you its D-Bus rights too (see [system-services.md](system-services.md)).

## The displays

Two 480×272 color displays on the panel, driven over USB.

- **Release image**: Maschine draws on them through its own USB code. The kernel driver `ni_mh1071_display` is
  installed but blacklisted (package `ni-mh1071-display`, system 2.4.0 and later; official releases up to
  2.3.1 do not have it). `ni-mh1071-display on`
  stops Maschine and loads the driver, `off` gives the displays back (`status` shows which, the layout and the devices).
- **Developer image**: the driver is loaded at boot (package `ni-mh1071-display-autoload`, which conflicts with
  `ni-mh1071-display`; there is no switch script) in the dual layout (`/etc/modprobe.d/ni-mh1071-display-layout.conf`).
  The demo (`ni-maschine-plus-demo.service`) draws on the left display, the text console
  (`ni-mh1071-console.service`) is on the right one. To change the layout: `systemctl stop ni-maschine-plus-demo
  ni-mh1071-console; modprobe -r ni_mh1071_display; modprobe ni_mh1071_display layout=single` (checked 2026-12-09); a
  plain `modprobe ni_mh1071_display` goes back to dual.

The driver has two **layouts**, chosen by the module parameter `layout` when it binds (`ni-mh1071-display on` = single,
`on dual`; while on, `on <other>` switches by rebinding, about 2 s, and programs that use the displays lose them):

| layout | devices | framebuffer name (`/sys/class/graphics/fbN/name`) |
|---|---|---|
| `single` (the module's default, and `ni-mh1071-display on`) | `/dev/fb0` + `/dev/dri/card0`, **960×272**, 3840 bytes per line; left display x 0–479, right 480–959 | `ni_mh1071_displ` |
| `dual` (the developer image) | one per display, **480×272** each, 1920 bytes per line: `/dev/fb0` + `card0` left, `/dev/fb1` + `card1` right | `ni_mh1071_dsp_l`, `ni_mh1071_dsp_r` |

In dual a program can use both displays or only one; an unused display stays black. All framebuffers are XRGB8888
(4 bytes per pixel, 0x00RRGGBB little endian, no padding), the DRM devices have the same format, one connector and one
mode each (any other mode size is refused). Write or `mmap` a framebuffer; the driver converts to the displays' RGB565
and sends changed regions over USB. Find the framebuffers by name rather than number when a program should work in
both layouts (the demo does). Details: `/usr/share/doc/ni-mh1071-display/README.md`.

**Visible area: keep the bottom two pixel rows clear.** All 272 rows are shown, but at a normal viewing angle the
panel's frame covers rows 270 and 271 of each display (visible only from below; checked 2026-12-05 with a staircase
of one-row segments, since adjacent one-pixel lines look like one line). Treat each display as 480×270 for anything
that must be read.

If you have no kernel build host, build an out-of-tree module (this driver, for instance) on the developer image.
Copy `/lib/modules/$(uname -r)/build` to `/data` (`/tmp` is emptied at every reboot). Run `make modules_prepare` in
the copy, because the shipped tree lacks fixdep and modpost. Then run `make -C <copy> M=<dir> modules`.

The kernel's text console binds to `/dev/fb0` (in dual: the left display) when the driver loads; detach it first, as root:
`for vt in /sys/class/vtconsole/vtcon*; do grep -q "frame buffer" $vt/name && echo 0 > $vt/bind; done`.

### Text console on the displays (developer image)

The developer image boots with the text console on the right display, `root` logged in, next to the demo on the
left one. `ni-mh1071-console` (package `ni-mh1071-display-console`, root) moves it:

    ni-mh1071-console right          # on the right display (dual layout), the left one blank or the demo's: 80x27
    ni-mh1071-console left           # on the left display
    ni-mh1071-console both           # across both displays (single layout, 160x27, lines run over the gap)
    ni-mh1071-console right spleen-5x8    # another font: /usr/share/consolefonts, a PSF path, or 6x10/8x8/8x16
    ni-mh1071-console restore        # the console as last set up, after your program drew on the displays
    ni-mh1071-console off            # detach it and blank the displays (the demo's stays)
    ni-mh1071-console status

It switches the driver's layout if needed (by rebinding), binds fbcon, maps consoles 1-63 to the display's
framebuffer, blanks the other one unless the demo draws there, and sets font and rows on tty1-6. It stops the demo
only for the demo's display (`DEMO_DISPLAY` in `/etc/default/ni-maschine-plus-demo`), both displays or a layout
change (and starts it again after a layout change); otherwise it sends the demo `SIGUSR1`, which redraws its
display. Defaults: the kernel's 6x10 font
(built in, and `fbcon=font:6x10` on the command line of the developer image, so the console gets it
whenever it is attached), rows `auto` = as many as fit above the two covered pixel rows. Fonts on one display:
`6x10` 80x27, `spleen-5x8` 96x33, `spleen-6x12` 80x22, `spleen-8x16` 60x16 (Spleen: package
`spleen-console-fonts`); kbd's own fonts are all 8 px wide or more.

**Your own program on the displays:** detaching the console (`echo 0 > /sys/class/vtconsole/vtconN/bind` for the
"frame buffer" one) and attaching it again afterwards gives it the framebuffer and font the kernel picks.
`ni-mh1071-console` records what it set up in `/run/ni-mh1071-console.state`; call `ni-mh1071-console restore` (as
root) on exit instead of re-binding, as the demo does when started by hand on the console's display. It fails without a record (console off).

**At boot:** `ni-mh1071-console.service`, enabled, ordered before the demo (settings in
`/etc/default/ni-mh1071-console`: `CONSOLE_DISPLAY`, `CONSOLE_FONT`, `CONSOLE_ROWS`, `CONSOLE_AUTOLOGIN`, which the
developer image sets to `root`). `systemctl disable --now ni-mh1071-console` leaves the right display blank;
`systemctl disable --now ni-maschine-plus-demo` leaves the console alone (`CONSOLE_DISPLAY=both` spans both
displays). After a reboot: console on the right (6x10, 80x27), demo on the left.

Only one console is drawn at a time (the one in the foreground), on one framebuffer: the console cannot show on both
displays at once except spanning them in the single layout. Alt+F1/F2 switches consoles. Log in with a USB keyboard
or a Bluetooth one (below).

What it does underneath, for doing it by hand or on images built before it existed (2.3.1 has neither the command
nor the font, and its module has no `layout` parameter):
- no `con2fbmap` on the image: the ioctl `FBIOPUT_CON2FBMAP` (0x4610, `struct { u32 console; u32 framebuffer; }`) on
  any framebuffer, for consoles 1..63, **after** binding vtcon1 (binding resets the map); `FBIOGET_CON2FBMAP` is
  0x460F. Clear the other framebuffer of its stale picture. At boot the kernel parameter `fbcon=map:<digits>` does
  the same.
- `setfont -C /dev/ttyN <font>`; **kbd 2.4's setfont exits 0 when the font is not found** (check its stderr).
  setfont resizes the console to as many rows as fit; then `stty -F /dev/ttyN rows 33` (8 px font).
- getty deallocates a background console at logout (`TTYVTDisallocate=yes`), and it comes back with the full rows
  (the font is kept). The command adds a runtime drop-in for `getty@.service` with `TTYVTDisallocate=no` (and clears
  the screen in `ExecStartPre`); the foreground console is never deallocated.
- Restarting a getty ends a session logged in on it: only redraw prompts of consoles nobody is logged in on (`who`).

## Pads, buttons, knobs, touchstrip, pedal, LEDs

These are one HID interface of the panel's USB device. `CONFIG_HIDRAW` is off, so there is no `/dev/hidraw*`:
open `/dev/bus/usb/<bus>/<dev>` (find it by idVendor 17cc / idProduct 1820 under `/sys/bus/usb/devices`), detach the
kernel's HID driver and claim the interface in one step (`USBDEVFS_DISCONNECT_CLAIM` with
`USBDEVFS_DISCONNECT_CLAIM_EXCEPT_DRIVER` and driver `usbfs`, so that a program that already has it keeps it: EBUSY)
and exchange interrupt transfers (`USBDEVFS_BULK` on the interrupt endpoints, or libusb on the developer image).

- Input reports: buttons and knobs in one report, pads (16, with velocity and continuous pressure) in another,
  touchstrip and pedal. LEDs: output reports, one byte per LED, `colour << 2 | state` (state 0 dim, 1 dim flashing,
  2 bright, 3 bright flashing). The layouts are documented at the top of `maschine-plus-demo.py`.
- If the interface's driver in sysfs is `usbfs`, another program (Maschine, or the demo) holds it. Do not take it
  over: stop that program.
- On the developer image libusb (`libusb-1.0/libusb.h`) is there for C/C++; Python goes through `ioctl` on usbfs as the demo does.

## SD card

- exFAT (or FAT) at `/run/media/mmcblk0p1`, mounted by udev (`automount.rules` → `/etc/udev/scripts/mount-sd.sh`) with
  `sync`, `noatime`, gid `disk`, file mode 0770. No symbolic links, no Unix permissions; executables run from it.
- `sync` makes writes slow (about 1 MB/s for many files). For a big copy: `mount -o remount,async
  /run/media/mmcblk0p1`, copy, `mount -o remount,sync /run/media/mmcblk0p1`.
- The user's content is under `Native Instruments/` on the card. Keep your files in a folder of your own.
- `com.nativeinstruments.Disks` (D-Bus) has `Eject`, `Format` and `Unmount`. Every user and program on the device may
  call it, so any program you run can format the card: run only programs you trust.
- Removing the card while Maschine runs has crashed Maschine (with a plug-in from the card loaded: see the
  maschine-plus-vst skill, Known limits). Your program should survive the mount disappearing.

## Bluetooth keyboards (developer image)

`ni-bt-keyboard` (root) scans for 12 s, lists the keyboards that are not paired, pairs the one you pick (it shows the
PIN or passkey: type it on the keyboard, then Enter, within about 30 s), trusts and connects it.
`ni-bt-keyboard list` shows the paired devices, `ni-bt-keyboard remove [N|ADDR]` forgets one. Run it over ssh or with
a USB keyboard. The keyboard reconnects by itself, after a reboot too, when a key is pressed: the pairing key and the
trusted flag are in `/var/lib/bluetooth/<adapter>/<device>/info` on the writable rootfs, and
`/etc/bluetooth/main.conf` (`[Policy] AutoEnable=true`, same package) powers the adapter at boot; without it the
adapter stays off and nothing reconnects.

- **Bluetooth Classic only**: BLE keyboards (HID over GATT) need `CONFIG_UHID`, which the kernel lacks. Classic HID
  works (`hidp`).
- With `bluetoothctl` instead: BlueZ's autopair plugin makes up a random PIN for keyboards and shows it through the
  agent (`agent KeyboardDisplay`, `default-agent`); it times out quickly. A device that is not paired drops out of
  the list soon after `scan off`: scan, pair and trust in one session.
- Images built before the tool (2.3.1) have neither the tool nor main.conf.

## USB drives

Other removable block devices are mounted by `ni-mount@<device>.service` (started by udev). Look under
`/run/media/` for the mount point.

## Network

- **Wi-Fi** (`wlp1s0`), **Bluetooth**, and **USB Ethernet adapters** (the module's own `enp2s0` has no jack).
  NetworkManager manages all of them; members of group ni-maschine may do every NetworkManager action (polkit).
  The release image has **no `nmcli`** (the developer image has it): use NetworkManager's D-Bus API (`busctl`,
  Python `dbus`, which both images have) or configure from Maschine's settings. Saved networks persist in `/home/rootfs-overlay/etc/NetworkManager/`.
- **mDNS**: avahi announces `maschine-plus.local`.
- **USB OTG networking**: `ni-system-tools-cli otg set ethernet` makes the OTG port a USB network device towards a
  computer with two network functions: RNDIS for Windows (the device is 192.168.199.1, `usb0`) and ECM for macOS
  and Linux (192.168.99.1, `usb1`), with DHCP from dnsmasq. `otg off` goes back to host mode.
- **Airplane mode** blocks all radios: `ni-system-tools-cli airplane on|off`, kept across reboots.
- No firewall is configured. Services you start listen on every interface unless you bind them to `127.0.0.1`.
  Maschine's MCP server listens on `127.0.0.1:3009`, forwarded on port 3019 by `ni-mcp-proxy.socket`.
- **Use the device on networks you trust.** While they are on, SSH Access (with a password) and the MCP server
  (without authentication) are open to everyone on the network, and so is every service of yours that listens on
  all interfaces. Switch them off when you do not need them.

## Time

`systemd-timesyncd` sets the clock from the network; `ni-hwclock-systohc.service` writes it to the RTC
(`hwclock -w`).
