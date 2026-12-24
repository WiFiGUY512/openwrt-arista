# Arista C-330

A Wi-Fi 6E ceiling access point: a Qualcomm IPQ6010 (the W-318's SoC) with
its own 2.4 GHz and 5 GHz radios (2x2 each) and two QCN9074 6 GHz cards on
PCIe (behind a PCIe switch), two LAN ports (2.5 GbE hardware, 1 Gb/s for now), 32 MiB SPI NOR, an eMMC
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
  taken from Arista's system in eMMC slot 1. Both cards use the first card's
  board data; Arista gives the second one a file of its own. On a unit: access points on 2.4,
  5 and both 6 GHz radios, the 6 GHz on WPA3-SAE (hostapd requires it there).
- **Ethernet.** The two external QCA8081 PHYs (MDIO 0x10 on uniphy0 -> switch
  port 1, MDIO 0x14 on uniphy1 -> port 5) are `lan2` and `lan1`, both set up
  as SGMII, so 1 Gb/s at most, in `br-lan` with DHCP; there is no WAN. On a unit: a LAN port up and the AP
  taking a DHCP lease, LuCI reachable (at 1 Gb/s to a gigabit switch).
- **LEDs.** Twelve (power, LAN x2, WLAN 2.4/5/6 GHz; a green and a red each):
  the green LAN LEDs follow their port, and each green WLAN LED is lit while
  its radio is enabled (6 GHz: the first card). The WLAN part has not run on
  a unit in this form.
- **5 GHz** stops at channel 165, as on the W-318, until the C-330's own
  certification is known to go further.
- **Bluetooth.** The nRF52833 controller is attached as `hci0` and powered on
  at boot, as on the W-318. Not yet run on a unit.

## 6 GHz throughput

The two QCN9074 6 GHz cards' power amplifiers compress well below the 17 dBm
6 GHz LPI limit, so at full power the transmit signal is too dirty to decode
above HE-MCS 4 (about 200 Mbit/s down) even at close range. The port's
first-boot `uci-default` caps both 6 GHz radios' transmit power to 10 dBm,
where they reach HE-MCS 9-11; it waits for both cards (the second enumerates
late, behind the switch) before it removes itself. A `txpower` you have set
yourself is left alone. The cap may turn out not to be needed: the boot option
`ath11k.lpi_tx_chain_limit=1` and the second card's own board data are still to
be tried.

## Upstream

Not submitted upstream yet; carried here as `main/patches/openwrt/0181` and
the board data in `main/qca-wireless-c330/`.
