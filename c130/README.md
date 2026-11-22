# Arista C-130

A Wi-Fi 5 (802.11ac Wave 2) ceiling access point, formerly the Mojo C-130,
also sold as the WatchGuard AP420: a Qualcomm IPQ8068 (two Krait cores),
512 MiB of RAM, 32 MiB of SPI NOR and 128 MiB of NAND, two 4x4 QCA9994
radios (2.4 and 5 GHz) and a 2x2 QCA9882 scanning radio on a miniPCIe card,
all three on PCIe. Two 1 GbE ports (AR8033 PHYs); the one labelled PoE+
takes 802.3af/at. USB, an RJ-45 console, no Bluetooth, no TPM. Installing:
[INSTALL.md](INSTALL.md).

**The device support is Tomasz Maciej Nowak's** (tmn505, the OpenWrt
ipq806x maintainer): `ipq806x: add Mojo/Arista C-130` from his tree
([tmn505/openwrt](https://github.com/tmn505/openwrt), branch `watchguard`,
commit 4d8dc61995e3), carried here unchanged as main's patch 0134. Its
device tree, image, network and upgrade code and board data are his. It is
not yet in OpenWrt. So the image names say `mojo_c-130` and the board name
is `mojo,c-130`, as his device has them, not `arista_...`.

What this port adds on top: 0135 (the PoE port is the AP's LAN with a DHCP
client, as on the other models; his device makes it a router's WAN), 0136
(steady LEDs, as Arista's firmware has them, and USB storage in the image),
0137 (Qualcomm's firmware for the QCA9994s: 512 clients a radio), 0138
(other APs' beacons at the level they are heard), 0139 (Qualcomm's firmware
for the scan card: it hears every network around), Arista's PoE power policy
(`arista-c130-power`), airscan and dfs-look on the scan card, and the
network installer's C-130 path.

OpenWrt main only: `main/build-main.sh ipq806x DIR` (target ipq806x, kernel
6.18, in an OpenWrt directory of its own; `../main/README.md`). There is no
25.12 image.

## What works

Seen working on a unit unless marked otherwise.

- **Installing.** OpenWrt goes into Arista's slot 0 (the first 64 MiB of the
  NAND, Arista's `rootfs` and `opt` partitions, as one UBI), booted by its
  own boot command first, with Arista's boot of slot 1 as the fallback.
  Slot 1 (`rootfs2`, `opt2`) and both kernels in NOR are never written. On a
  unit: the network installer from Arista 13.0.2 (2026-11-16), the unit
  restarting into it by itself since, and a `sysupgrade` to the next build
  with its settings kept (2026-11-21).
- **All three radios** (ath10k-ct). The 5 GHz QCA9994 (PCIe 0) and the 2.4
  GHz QCA9994 (PCIe 1) at 4x4, with their pre-calibration from ART and
  tmn505's `Mojo-C-130` board data, on Qualcomm's own firmware
  (10.4-3.9.0.2-00157): 512 clients each, as Arista specifies (the CT
  firmware stops near 80). The QCA9882 card (PCIe 2) at 2x2 on 2.4 and
  5 GHz, on Qualcomm's own firmware (10.2.4-1.0-00047), with its
  calibration from the card itself. All three run Qualcomm's newest public
  firmware for their chip.
  The radios' MAC addresses are Arista's own (from ART). On a unit: access
  points on 5 GHz (VHT80) and 2.4 GHz, and "AP mode: 512" on both
  QCA9994s (not yet with that many clients).
- **The scanning radio**: airscan on the QCA9882 (PCI 0002:01:00.0), as on
  the C-260 and W-118: spectral sweeps on 2.4 and 5 GHz, the BSS and client
  surveys (`ubus call airscan …`, LuCI's airscan pages). No Bluetooth survey:
  the C-130 has no controller. Its 5 GHz levels and the 5 GHz QCA9994's
  agree within 3.5 dB on every channel. On Qualcomm's firmware a scan lists
  every network around (45 here; the CT firmware listed about 26, a
  different 26 each time). On a unit: it starts by itself and takes the
  card, and a DFS pre-check on 52-64 ran its 60 s check and held the block.
- **dfs-look** on the 5 GHz radio, with airscan's looks. On a unit (`-n`).
- **Ethernet.** The PoE+ port (eth0, the label MAC) is in `br-lan`, which
  takes its address by DHCP; the second port (eth1, the next lower MAC) is in
  no bridge, so a second cable to the same switch makes no loop. Both link at
  1 Gb/s.
- **The LEDs**, steady as Arista's firmware has them; none blinks with
  traffic. The power LED is amber (flashing) while OpenWrt starts, with the
  green half dark, and steady green once it has started (0136: the green
  half is the PoE port's PHY LED, set through the PHY). For the first few
  seconds after a restart, before OpenWrt reaches the PHY, the green can
  flash with traffic. Each radio's LED (its own ath10k pin, the pins
  Arista's firmware uses) is lit while the radio is on. On a unit
  (2026-11-21).
- **The reset button** (GPIO 26), as OpenWrt's reset: a short press
  restarts the AP, a press of 5 s or more resets its settings. On a unit
  (a short press).
- **USB 2.0**: the port's power (GPIO 67) is off by default, as on Arista's
  firmware; `echo enabled > /sys/devices/platform/output-usb-vbus/state`
  turns it on. USB storage (FAT) is in the image. On a unit: a USB stick.
- **Arista's PoE power policy** (`arista-c130-power`, `/etc/config/arista-c130-power`):
  on 802.3af without a DC supply (the PoE controller's pin, or a switch's
  LLDP allocation under 25 W) both serving radios run on 1 of their 4
  chains at 15 dBm, the second Ethernet port goes down with its PHY's
  power, the USB port's power is cut and the power LED shows amber, as on
  Arista's firmware; on 802.3at or DC everything runs at full power. It
  leaves the scan radio alone. On a unit (from RAM): reduced on a switch's
  LLDP allocation of 14.9 W, and back to full; the 802.3af pin itself not
  yet seen on an 802.3af supply.
- **fw_printenv / fw_setenv** on `0:appsblenv`.
- **The console**: the RJ-45 port, Cisco pinout, 115200 8N1. U-Boot stops on
  `s6.D5r4Gnb89ZEWSW6Kq.`, and OpenWrt's initramfs starts from RAM by TFTP
  (`BY-HAND.md`).

## What doesn't (yet)

- **U-Boot's network** (Arista's U-Boot, not changed here): U-Boot takes
  the PoE+ port's speed in its first 2 seconds, and on about 1 boot in 3 the
  link to the switch comes up later than that, so U-Boot passes no traffic.
  `ethspeed 5 autoneg` at its prompt sets the port up again (`BY-HAND.md`).
  The installer's network boot does not send it yet. OpenWrt's own Ethernet
  is not affected.
- The installer's switch back to Arista has not yet been run on a unit.

## In this directory

```
README.md, INSTALL.md, BY-HAND.md
files/package/utils/arista-c130-power/   Arista's PoE power policy
```

The device and this port's changes to it are in
`../main/patches/openwrt/` (0134-0139); airscan is
in `../c260/files/` and `../c360/files/` (the same package), dfs-look in
`../main/files/`.
