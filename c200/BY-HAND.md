# OpenWrt on the Arista C-200: installing by hand

**Most installs do not need this page.** The network installer in
[INSTALL.md](INSTALL.md) does all of this from a PC, with no cable. This is
the console procedure: for an AP the installer cannot reach or log in to, or
to see every step.

OpenWrt goes to NAND slot 0 as UBI, Arista's system stays in slot 1 as the
fallback, and U-Boot is given a boot command that tries OpenWrt first. Done
this way on one unit.

A C-200 may run Arista from slot 0 (`pri=0`, as the one seen did).
Installing replaces slot 0 all the same: slot 1 holds Arista too, and the
boot command makes it the fallback (`pri=1`). Back the flash up first
(step 3): Arista's slot-0 settings are lost.

## You need

* **The console cable:** RJ-45, RS-232, 115200 8N1.
* **A TFTP server** reachable on the AP's untagged network.
* **The images,** from the newest build for the C-200 in
  [openwrt-arista-installer](https://github.com/WiFiGUY512/openwrt-arista-installer/releases)
  (its [STATUS.md](https://github.com/WiFiGUY512/openwrt-arista-installer/blob/main/STATUS.md)
  lists them), or from `main/build-main.sh ipq60xx`:
  `openwrt-qualcommax-ipq60xx-arista_c-200-initramfs-uImage.itb` (the RAM
  installer) and `...-squashfs-factory.ubi`.

## 1. Stop U-Boot

Paste `s6.D5r4Gnb89ZEWSW6Kq.` repeatedly while it boots, until `IPQ6018#`.
Do not let Arista's firmware boot meanwhile: its boot script saves the U-Boot
environment on every boot.

## 2. Boot the installer from RAM

At `IPQ6018#` (nothing below is saved):

```
setenv ipaddr <AP address>
setenv serverip <TFTP server>
setenv bootargs console=ttyMSM0,115200n8 rootwait panic=0
tftpboot 0x60000000 openwrt-qualcommax-ipq60xx-arista_c-200-initramfs-uImage.itb
bootm 0x60000000#config@cp01-c3
```

The installer takes its address by DHCP on the port. SSH as root, no
password.

## 3. Back up the flash

Every MTD partition (`/proc/mtd`) to another machine, with checksums. `0:ART`
holds the unit's calibration data and MAC address and exists nowhere else.
From a PC, in a Unix shell (Linux, macOS, or WSL or Git Bash on Windows;
PowerShell's `>` alters binary data):

```
AP=<installer address>
mkdir c200-backup && cd c200-backup
ssh root@$AP cat /proc/mtd > proc-mtd.txt
for n in $(ssh root@$AP "cut -d: -f1 /proc/mtd | grep mtd"); do
  ssh root@$AP "cat /dev/$n" > c200-$n.bin
  ssh root@$AP "sha256sum /dev/$n" | sed "s| /dev/$n| c200-$n.bin|" >> SHA256SUMS
done
sha256sum -c SHA256SUMS
```

On macOS the last line is `shasum -a 256 -c SHA256SUMS`. Every file must
say `OK`. The two slots (`rootfs`, `rootfs_1`) are 256 MiB each, so this
takes a few minutes. Keep the folder; `proc-mtd.txt` names each file's
partition (`0:ART` is mtd17, slot 0's Arista system mtd0).

## 4. Write OpenWrt to slot 0

Copy the factory image to `/tmp` from the PC and check that it arrived whole:

```
scp -O openwrt-qualcommax-ipq60xx-arista_c-200-squashfs-factory.ubi root@$AP:/tmp/
ssh root@$AP sha256sum /tmp/openwrt-qualcommax-ipq60xx-arista_c-200-squashfs-factory.ubi
```

The sum must match the image's line in the release's `SHA256SUMS`.
OpenWrt's SSH server has no SFTP, so `scp` needs `-O` (without it, it
stops with `sftp-server: not found`); an older scp that doesn't know `-O`
works without it.

Then on the AP (slot 0 is `rootfs`, mtd0):

```
ubidetach -p /dev/mtd0
ubiformat /dev/mtd0 -y -f /tmp/openwrt-qualcommax-ipq60xx-arista_c-200-squashfs-factory.ubi
```

## 5. The boot command

One environment write, then reboot:

```
fw_setenv -s - <<'EOF'
owrt_args console=ttyMSM0,115200n8 rootwait panic=10
owrt_parts setenv mtdids nand0=nand0; setenv mtdparts mtdparts=nand0:0x10000000@0x0(ubi)
owrt_load ubi part ubi && ubi read 0x44000000 kernel
owrt_boot run owrt_parts owrt_load && bootm 0x44000000#config@cp01-c3
arista_unset setenv mtdids; setenv mtdparts
arista_args if test ${pri} = 0; then setenv bootargs ${ba0}; else setenv bootargs ${ba1}; fi
arista_boot run arista_unset arista_args ubootscript
bootcmd setenv bootargs ${owrt_args}; run owrt_boot; run arista_boot
pri 1
EOF
reboot
```

U-Boot loads OpenWrt's kernel from the UBI volume `kernel` in slot 0; if
that fails, it puts Arista's partition settings and bootargs back and runs
Arista's own boot (`ubootscript`), which takes slot 1. `fdt_high` stays
Arista's (0x48500000).

What to do after the first boot is in
[INSTALL.md](INSTALL.md#after-the-install).

## Back to Arista's firmware

```
fw_setenv bootcmd 'run ubootscript'
reboot
```

Slot 1 boots (`pri=1`). Slot 0's Arista contents are in your backup.
