# Arista C-330

A Wi-Fi 6E ceiling access point: a Qualcomm IPQ6010 (the W-318's SoC) with
its own 2.4 GHz and 5 GHz radios (2x2 each) and two QCN9074 6 GHz cards on
PCIe (behind a PCIe switch), two 2.5 GbE LAN ports, 32 MiB SPI NOR, an eMMC
and 2 GiB RAM. Installing in [INSTALL.md](INSTALL.md). Main track only
(`main/build-main.sh ipq60xx`, with the W-318 and C-200): there is no 25.12
image.

## What works

Seen on one unit (2026-12-11/13) unless marked otherwise.

- **Installing.** OpenWrt in Arista's slot 0 (its kernel in NOR `0:HLOS`, its
  root in the eMMC partition `rootfs`, its settings on `rootfs_data`, f2fs),
  booted by its own U-Boot `bootcmd`, with Arista's system in slot 1 as the
  fallback (INSTALL.md). On a unit: the install to eMMC, booting by itself,
  the overlay made on first boot, settings kept across reboots. The install
  is the image's own `arista-c330-install` script, as on the W-318. This
  unit's boot loader is the older 2023 U-Boot (no "Booting restricted" gate)
  and starts an unsigned RAM image, so OpenWrt is not locked out here the way
  a gated Arista-22 loader locks out a C-360.
- **All four radios** (ath11k). radio1 (2.4 GHz) and radio0 (5 GHz) are the
  IPQ6010's, with OpenWrt's own IPQ6018 firmware; radio2 and radio3 (6 GHz)
  are the two QCN9074 PCIe cards. They enumerate behind a PCIe switch at
  `0000:03:00.0` and `0000:04:00.0`; the device-tree `nvmem-cells` never reach
  them, so each card's calibration is sliced from `0:ART` into its own
  `cal-pci-*.bin` at boot (`0x26800` and `0x4c000`), and its board data is
  taken from Arista's system in eMMC slot 1. On a unit: access points on 2.4,
  5 and both 6 GHz radios, the 6 GHz on WPA3-SAE (hostapd requires it there).
- **Ethernet.** The two external QCA8081 PHYs (MDIO 0x10 on uniphy0 -> switch
  port 1, MDIO 0x14 on uniphy1 -> port 5) are `lan1` and `lan2` (2.5 GbE each),
  in `br-lan` with DHCP; there is no WAN. On a unit: a LAN port up and the AP
  taking a DHCP lease, LuCI reachable (at 1 Gb/s to a gigabit switch).
- **LEDs.** Twelve (power, LAN x2, WLAN 2.4/5/6 GHz; a green and a red each):
  the green LAN and WLAN LEDs follow their port or radio by netdev trigger
  (phy0 5 GHz, phy1 2.4 GHz, phy2/phy3 the two 6 GHz cards; the 6 GHz LED
  follows the first card, `phy2-ap0`).

## 6 GHz throughput

The two QCN9074 6 GHz cards' power amplifiers compress well below the 17 dBm
6 GHz LPI limit, so at full power the transmit signal is too dirty to decode
above HE-MCS 4 (about 200 Mbit/s down) even at close range. The port's
first-boot `uci-default` caps both 6 GHz radios' transmit power to 10 dBm,
where they reach HE-MCS 9-11; it waits for both cards (the second enumerates
late, behind the switch) before it removes itself.

## Upstream

Not submitted upstream yet; carried here as `main/patches/openwrt/0181` and
the board data in `main/qca-wireless-c330/`.
