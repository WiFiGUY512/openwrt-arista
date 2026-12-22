# Arista O-435

An outdoor Wi-Fi 7 access point: a Qualcomm IPQ5332 with two QCN9224 cards
(2.4 GHz on one, 5 and 6 GHz on the other), 3 GiB of RAM, an 8 GB eMMC,
32 MiB of SPI-NOR, two multi-gig Ethernet ports (Realtek RTL8251B family
PHYs, PoE in on lan2), twelve status LEDs and a reset button. The O-435E,
with external antennas, has the same FCC ID; it has not been seen here.

Its storage and boot are the C-460's: U-Boot loads the kernel from the
eMMC's slot 0, and the installer puts OpenWrt there and keeps Arista's
system in slot 1. The SoC is not: the IPQ5332 is not in OpenWrt yet. The
O-435 is built on OpenWrt main with the IPQ5332 support of
[openwrt/openwrt#23161](https://github.com/openwrt/openwrt/pull/23161)
(still open), as its own build (`main/build-main.sh ipq53xx DIR`), so the
C-460's build stays as it is. It is not in this repository's 25.12
releases.

## What it is built from

[o435/patches/openwrt/](patches/openwrt), applied after main's patches
less 0158-0161 (the pull request's own PPE and EDMA patches replace those):

- 0001-0008: the pull request's commits as they stand (its fitblk commit
  left out: the O-435 does not use it).
- 0009: ath12k's DT `ieee80211-freq-limit` support in the form sent to
  linux-wireless as RFC v2
  ([2026-12-17](https://lore.kernel.org/r/20261217-b4-ath12k-of-freq-limit-v2-1-8aedc1cd6c90@gmail.com)),
  and its second patch, which leaves a band with no usable channel out of
  the wiphy.
- 0010: the Realtek PHY driver's RTL8251B entry (net-next 8e5415da2354)
  matched on 0x001cc869 too, the ID both of the O-435's PHYs report.
- 0011: the device: device tree, image, LEDs, network and MACs, radio
  LEDs, calibration, board data, sysupgrade and the U-Boot environment.

## How it works

- **Radios.** The card on pcie0 is the 2.4 GHz radio. Its board data also
  lists 5 and 6 GHz, and a 5 GHz scan crashes its firmware, so its device
  tree limits it to 2.4 GHz. The card on pcie1 is dual-MAC: radio 0 is
  5 GHz, radio 1 is 6 GHz (its OTP is unset, so the device tree marks it
  `qcom,split-phy`). The calibration of each card comes from 0:ART.
- **Board data.** The image carries none of Arista's files. At every boot
  `/usr/libexec/arista-o435-board-data` (from preinit) checks for
  `/lib/firmware/ath12k/QCN9274/hw2.0/board-2.bin` in the overlay; the
  first time, it reads Arista's `bdwlan.b0007` and `bdwlan.b1006` from the
  Arista system kept in slot 1 and writes them there, under the variants
  the device tree names. `board-2.bin.source` next to it says which files
  it took. Without them ath12k would take Qualcomm's reference board data.
  Arista's per-country board data is not used yet.
- **Ethernet.** lan1 and lan2, both in the LAN with DHCP. MACs from 0:ART
  (lan1 at 0x0, lan2 at 0x6).
- **LEDs.** Power: orange while booting, in failsafe and during an
  upgrade, green when up. The 2.4, 5 and 6 GHz LEDs follow their radios
  (found by PCI domain, as the radios register in either order). PoE1 and
  PoE2 show lan1's and lan2's link (PoE1 taken to be lan1's: not
  checked against the ports yet).
- **Button.** Reset (gpio44): a press of under a second reboots, a press
  of 5 s or more resets to defaults.
- **Install and sysupgrade.** OpenWrt in slot 0: the kernel FIT in 0:HLOS
  (p1), squashfs in rootfs (p3), the overlay in rootfs_data (p5). U-Boot's
  environment is 0:appsblenv on the NOR (64 KiB). sysupgrade writes slot
  0 as on the C-460.

## Seen on a unit

One unit, in RAM only so far (vendor U-Boot 2016.01-02766, the 19.x
firmware's), 2026-12-07 to 12-22, on test images with these patches. The
published build (278) itself has not been started on a unit yet:

- both cards and all three bands up; the 2.4 GHz card registers 2.4 GHz
  only;
- lan1 and lan2 at 1 Gb/s on a 1G switch, on the RTL8251B entry; 2.5 and
  5 Gb/s not seen yet, for want of a multi-gig partner;
- all twelve LEDs light (the "red" ones are orange);
- the reset button reads, active high, each press with its release.

Not yet: an install to the eMMC, a boot from it, sysupgrade, the board
data read from slot 1 on a unit (checked off the unit against a copy of
Arista's 19.x system: the same bytes as the RAM tests used; 22.x's board
files have the same size and layout but other contents, and no radio has
been started with them here), the
Bluetooth or GNSS radio (a second UART, not identified), the RTC
(pcf85263) and the second I/O expander.

## Installing

With the network installer, as for every model:
[openwrt-arista-installer/install](https://github.com/WiFiGUY512/openwrt-arista-installer/blob/main/install/README.md).
It saves the AP's own firmware and settings to the PC first. It has not
installed an O-435 yet: have a console cable at hand for the first one.

**Arista 22.x cannot be installed over.** Its U-Boot refuses kernels that
Arista has not signed. Downgrade to Arista 20.x or older first (Arista's
own downgrade), then install.

**An AP that was downgraded from 22.x still has 22.x in slot 1**, and that is
the system the install keeps as the fallback. If OpenWrt ever fails to start,
Arista 22.x runs. If it can then reach its Arista server, it may fetch an
Arista upgrade by itself, and an upgrade to 22.x replaces U-Boot with the one
that refuses OpenWrt (read from 22.3.1F's files, not seen happen). Keep such
an AP off networks from which it can reach Arista's cloud. Undoing it takes
another Arista downgrade.
