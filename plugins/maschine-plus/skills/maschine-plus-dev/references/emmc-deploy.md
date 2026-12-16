# From the developer image to the eMMC


## The two layouts

**eMMC, release image** (`/dev/mmcblk1`, 29.2 GiB):

| partition | label | size | mounted | holds | survives a system update |
|---|---|---|---|---|---|
| `mmcblk1p1` | EFI | 40 MiB | `/boot` (rw) | barebox, `EFI/BOOT/maschine.env`, the reboot-target file | yes (do not touch) |
| `mmcblk1p2` | recovery | 1 GiB | – | the recovery system | replaced by updates; do not touch |
| `mmcblk1p3` | rootfs | 8 GiB | `/` **read-only** | the main system | **no: replaced** |
| `mmcblk1p4` | swap1 | 512 MiB | swap | | |
| `mmcblk1p5` | home | 1 GiB | `/home` (rw) | home directories (`/home/root`, `/home/ni-maschine`), `/home/rootfs-overlay` (SSH keys, saved networks, adjtime) | **yes** |
| `mmcblk1p6` | ni | ~18.6 GiB (3.5 GiB on 16 GB modules) | `/ni` (rw) | NI plug-ins (`/ni/plugins/vst` → `/usr/lib/vst`), their data (`/ni/data` → `/usr/share/Native Instruments`), content, registry, database, stored updates (`/ni/recovery`) | **yes** |

`/var/lib`, `/var/cache`, `/var/spool`, `/var/log` and `/tmp` are in RAM. A factory reset clears `home` and the user
parts of `ni`.

**USB drive, developer image** (`/dev/sda`): EFI, a writable rootfs (`sda2`, 9 GiB), 4 GiB swap (`sda3`), `/data` (`sda4`, grown to the end of
the drive on the first boot). The 9 GiB layout is about 13.6 GiB before `/data` grows: it fits a 16 GB drive, with
about 1.5 GiB left for `/data`. No recovery, no home or ni partition.

## Where your program goes

| what | where on the eMMC | why |
|---|---|---|
| program files, Python code, binaries, your own libraries | `/ni/<app>/` (several GiB), not `/home` | writable, kept across updates, not `noexec` |
| large data (samples, models) | `/ni/<app>/` or the SD card | space |
| user-visible files | the SD card, your own folder | the user can reach them |
| a systemd unit to start it at boot | `/etc/systemd/system/<app>.service` on the rootfs | systemd reads units only from the rootfs and from `/run` (RAM); **lost at the next system update** |

A unit, a udev rule or a library under `/usr` survives a reboot but not a system update, because the update rewrites
`mmcblk1p3`. Two options:

1. **Install by hand** (remount rw, copy the unit, `systemctl enable`, remount ro) and reinstall after each update.
   Keep everything else in `/ni` so that only the unit has to come back.
2. **Package it as a `.deb`** and install it with `dpkg -i` (the release image has dpkg). Same lifetime as option 1,
   but tidy to remove and reinstall.

## Copying from the developer image to the eMMC

While booted from the USB drive, the eMMC partitions are plain block devices you can mount:

```bash
mkdir -p /mnt/home /mnt/ni /mnt/rootfs
mount /dev/mmcblk1p5 /mnt/home
mount /dev/mmcblk1p6 /mnt/ni
cp -a /data/myapp /mnt/ni/myapp
# only for the unit, and only if asked:
mount /dev/mmcblk1p3 /mnt/rootfs
install -m 0644 myapp.service /mnt/rootfs/etc/systemd/system/
ln -s ../myapp.service /mnt/rootfs/etc/systemd/system/multi-user.target.wants/myapp.service
sync; umount /mnt/rootfs /mnt/ni /mnt/home
```

Or boot the eMMC and copy over the network with `tar` over ssh (the release image has no rsync).

- Do not write `mmcblk1p1` (boot loader) or `mmcblk1p2` (recovery), and do not `mkfs` anything on the eMMC.
- Keep ownership right: files for a service with `DynamicUser=yes` need to be world-readable; data the service
  writes goes into `StateDirectory=` (under `/var/lib`, which is RAM on the release image) or a directory you create
  on `/home` or `/ni` and give to the right group.

## Running instead of Maschine

If your program replaces Maschine on a release image, it must feed the watchdog and reset the boot counter:

```ini
[Unit]
Description=My Maschine+ app
After=ni-tools.service sound.target
Conflicts=maschine.service

[Service]
DynamicUser=yes
SupplementaryGroups=audio video
LimitRTPRIO=90
LimitMEMLOCK=infinity
ExecStart=/ni/myapp/bin/myapp
# Maschine resets the boot counter once it is up; without it the third boot starts recovery
ExecStartPost=+/usr/bin/ni-bootcntr-reset -m
Restart=always

[Install]
WantedBy=multi-user.target
```

- **Watchdog**: `systemctl enable ni-system-tools-watchdog` (it feeds from boot), or feed it from your program through
  `com.nativeinstruments.Tools.Watchdog.Reset` (only root and ni-maschine may call it).
- **Boot counter**: reset it once your program is up (above), not before: the counter exists to catch a system that
  does not come up.
- `systemctl disable maschine` (not `mask`: `maschine.service` has to stay loadable for updates).
- The panel: the release image's udev rule already opens it to everyone; `/dev/fb0` needs the display driver
  (`ni-mh1071-display on` once, or a `modprobe ni_mh1071_display` unit, `layout=dual` for one framebuffer per
  display, and the console detached).
- Before you leave a device that runs without Maschine, power-cycle it twice to test the whole boot path.
- Going back: `systemctl disable myapp; systemctl enable maschine` (rootfs rw), reboot.
