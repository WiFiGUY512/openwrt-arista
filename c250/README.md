# Arista C-250

A Wi-Fi 6 campus access point built on the C-260's board: a Qualcomm
IPQ8078A with its own 2.4 and 5 GHz radios, a QCA9882 third radio (Arista's
scan radio), a CSR8811 Bluetooth controller, and the same flash layout,
LEDs, button and PoE pins. The difference is the Ethernet: two 2.5 GbE
ports (Qualcomm QCA8081) where the C-260 has two 5 GbE ones.

So the C-250 runs the C-260's software. Its device support is one OpenWrt
patch, [0183](../main/patches/openwrt/0183-qualcommax-ipq807x-add-support-for-Arista-C-250.patch)
(the device tree `ipq8074-c-250.dts` and the `arista_c-250` image), and
everything else is the C-260's, in [c260/files](../c260/files): board data,
Bluetooth, the PoE power policy, airscan and the installer. For how those
work, read the [C-260's page](../c260/README.md); this page lists what
differs and what has been seen on a C-250.

It is built on OpenWrt main with the C-260 (`main/build-main.sh ipq807x`).
It is not in this repository's 25.12 releases.

## Seen on a unit

One unit, which ran Arista 18.0.0 from slot 0, installed 2026-12-16 and
running build 274 since.

- **Install.** OpenWrt in NAND slot 0, Arista's system kept in slot 1 as
  the fallback: the C-260's `arista-c260-install`, run from OpenWrt started
  in memory, with one U-Boot environment write. The unit boots OpenWrt from
  NAND by itself, also after a power cycle. Not yet tried on a C-250:
  `sysupgrade`, booting the Arista fallback, and the network installer
  `arista-field.py` itself.
- **Radios.** radio1 (5 GHz, 8x8) and radio2 (2.4 GHz, 4x4) are the
  IPQ8074's (ath11k), with the unit's calibration from ART and Arista's
  board data copied from slot 1 on the first start, as on the C-260. That
  copy matters more here: the C-250's own US board data differs from the
  C-260's (its FCC grant has lower power at 5500-5700 MHz). radio0 is the
  QCA9882 (ath10k-ct), the scan radio, with airscan running.
- **Ethernet.** lan1 and lan2 (QCA8081, 10/100/1000 and 2500), PoE in on
  either. MACs from ART as on the C-260: lan1 has the label MAC, lan2 the one
  below it. Seen at 1 Gb/s on a 1G switch; a 2.5 Gb/s link has not been seen
  yet, for want of a 2.5G partner.
- **Bluetooth.** The CSR8811, as on the C-260 (the package's own settings,
  Qualcomm's patch bundle fetched once): up, LE on. Under the power policy on 802.3at it is off, as
  Arista has it.
- **PoE power policy.** The C-260's: Arista 18.0's own C-250 profile has the
  same pins, caps and Bluetooth rule. On 802.3at the serving radios are
  capped and Bluetooth is off; on 802.3bt or a DC supply everything runs at
  full power.
- **LEDs and button.** All twelve LEDs are there, on the C-260's LED chain;
  the button (gpio52) reads. Both are the C-260's, so they were not walked
  one by one on this unit.
- **USB.** Not tried. Arista's system shows no USB bus on this unit (it
  turns USB off on 802.3at).

## Different from the C-260

| | C-260 | C-250 |
|---|---|---|
| Ethernet PHYs | 2x Aquantia AQR114C (5 GbE) | 2x Qualcomm QCA8081 (2.5 GbE), MDIO 0x18 and 0x1c |
| MAC mode, ports 5 and 6 | USXGMII | SGMII-plus (2500base-x) |
| PHY resets | none | GPIO 25, 37, 44 |
| Default (US) board data | the C-260's | differs in 208 bytes (power tables) |

## Installing

With the network installer, as for every model:
[openwrt-arista-installer/install](https://github.com/WiFiGUY512/openwrt-arista-installer/blob/main/install/README.md).
It reads the model from Arista's command line. On the console path a C-250
and a C-260 look the same to it (same board ID), so it asks which one you
have, or takes `--model c250`.

By hand: the [C-260's page](../c260/BY-HAND.md), with the `arista_c-250`
images. After the install, the [C-260's INSTALL.md](../c260/INSTALL.md)
applies to the C-250 too: its tools (`arista-c260-net`,
`arista-c260-power` and the rest) take the C-250 as well.
