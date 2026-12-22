# OpenWrt for Arista access points

The source code for running [OpenWrt](https://openwrt.org) on Arista Wi-Fi
access points: the device support, the patches it needs, and a build script
that makes the images from OpenWrt's source.

> **There are two repositories.**
> - **This one, `openwrt-arista`, is the source code.**
> - **[openwrt-arista-installer](https://github.com/WiFiGUY512/openwrt-arista-installer)
>   is where you install from:** it holds the network installer and the built
>   images. To put OpenWrt on an access point, go there.

This is an independent project. It is not made, endorsed or supported by
Arista Networks, and it contains no Arista software: each unit's own copy of
the files OpenWrt needs from Arista's system is copied from that unit at
first boot.

| Model | SoC | OpenWrt | Status |
|---|---|---|---|
| [C-360](c360/README.md) | Qualcomm IPQ8076A + QCN9074 + QCN9072 | 25.12, main | Working: all radios, Bluetooth LE, the scan radio, both 10 GbE ports |
| [C-260](c260/README.md) | Qualcomm IPQ8078A + QCA9882 | 25.12, main | Working: all radios, the scan radio, Bluetooth, both Ethernet ports (5 Gb/s, PoE in on either), LEDs, button, USB, PoE power policy, install and sysupgrade |
| [C-250](c250/README.md) | Qualcomm IPQ8078A + QCA9882 | main | Working on one unit (the C-260's board, two 2.5 GbE ports): all radios, the scan radio, Bluetooth, both Ethernet ports (seen at 1 Gb/s, PoE in on either), LEDs, PoE power policy, install |
| [C-230](c230/README.md) | Qualcomm IPQ8071A + QCA9882 | main | Working on one unit: all radios (access points on the IPQ8071A's), the scan radio, Bluetooth (with Arista's PS keys file), both Ethernet ports (5 Gb/s with PoE in, 1 Gb/s), LEDs, button, USB, TPM, PoE power policy, install and sysupgrade |
| [C-200](c200/README.md) | Qualcomm IPQ6010 | main | Working on one unit: both radios, Ethernet (943 Mbit/s out with 0075), LEDs, button, TPM, install and sysupgrade |
| [W-318](w318/README.md) | Qualcomm IPQ6010 + QCN9072 | 25.12, main | Working: all radios, Bluetooth LE, the TPM, Ethernet, LEDs, button, USB, PoE power policy, install and sysupgrade |
| [W-118](w118/README.md) | Qualcomm IPQ4019 + QCA9882 | main | Working: all radios, Bluetooth LE, Ethernet, LEDs, button, PoE out, install and sysupgrade; the scan radio's airscan not yet run |
| [O-435](o435/README.md) | Qualcomm IPQ5332 + 2x QCN9224 | main (with IPQ5332 pull request #23161) | Working in RAM on one unit: all three bands, both Ethernet ports (seen at 1 Gb/s), LEDs, button. Not yet installed on a unit; Arista 22.x must be downgraded first |
| [C-130](c130/README.md) | Qualcomm IPQ8068 + 2x QCA9994 + QCA9882 | main | Working on one unit: all three radios (4x4, 4x4, 2x2), the scan radio's airscan and dfs-look, Ethernet, LEDs, button, USB, PoE power policy, install and sysupgrade. The device is Tomasz Maciej Nowak's (not yet in OpenWrt) |

## Install

With the network installer, from a PC on the AP's network, with no console
cable:

**[openwrt-arista-installer/install](https://github.com/WiFiGUY512/openwrt-arista-installer/blob/main/install/README.md)**

That page has the one command to paste, what you will see, and what to do if
it stops. The installer finds the AP, reads its model, takes the current
build for it, saves the AP's own firmware to the PC first, and installs. It
installs every model here (the C-130, C-200, C-230, C-250, C-260, C-360,
C-460, O-105, W-118 and W-318), updates an AP that already runs this port, and puts Arista's firmware
back.

What is particular to each model after the install is in its `INSTALL.md`:
[c360](c360/INSTALL.md), [c260](c260/INSTALL.md) (also the C-250's,
see [c250](c250/README.md)), [c230](c230/INSTALL.md),
[c460](c460/INSTALL.md), [c200](c200/INSTALL.md), [w318](w318/INSTALL.md),
[w118](w118/INSTALL.md), [c130](c130/INSTALL.md).

## Download

The builds the installer puts on an AP are in
[openwrt-arista-installer](https://github.com/WiFiGUY512/openwrt-arista-installer):
OpenWrt main, one release per build, listed in its
[STATUS.md](https://github.com/WiFiGUY512/openwrt-arista-installer/blob/main/STATUS.md).
You do not need to download them yourself: the installer does.

This repository's own [releases page](https://github.com/WiFiGUY512/openwrt-arista/releases)
holds the 25.12 builds, one release for all models, each built from the
release's tag with `build.sh` and gathered with `release.sh`:

- `openwrt-…-initramfs-uImage.itb`: the RAM system each install starts from
- `openwrt-…-squashfs-factory.ubi` (C-360, C-260): what the install writes
- `openwrt-…-squashfs-sysupgrade.bin`: for `sysupgrade`, and the W-318's install
- `<model>-feed-<version>.tar.gz`: that build's package feed, with every
  kernel module (see below)
- `SHA256SUMS`: check what you downloaded with `sha256sum -c SHA256SUMS --ignore-missing`

To install a kernel module, unpack the feed of the build your AP runs, copy
the module's `.apk` (from `feed/packages/`) and any it depends on to the AP,
and `apk add` them; the images trust the key the feed is signed with. Or
serve the unpacked `feed/` over HTTP and add its `packages.adb` files to
`/etc/apk/repositories.d/customfeeds.list`.

## Build

On Linux, with [OpenWrt's build prerequisites](https://openwrt.org/docs/guide-developer/toolchain/install-buildsystem):

```
./build.sh c360
```

It clones OpenWrt at the commit the model is pinned to, applies the model's
patches and files, and builds. The images, a package feed with every kernel
module and every package the build made end up in `out/<model>/<version>/`.
A first build takes hours.

**Kernel modules come from this build's feed, not OpenWrt's.** A kernel
module installs only on the exact kernel it was built for, and these images'
kernels are built here, so OpenWrt's own module feeds do not fit them. Every
module is built with the image (as OpenWrt's build servers do), so any of them
can be installed later. Ordinary packages install from OpenWrt's feeds as on
any OpenWrt device.

### OpenWrt main

```
main/build-main.sh ipq807x     # the C-360, C-260, C-250 and C-230
main/build-main.sh ipq60xx     # the W-318
main/build-main.sh ipq40xx     # the W-118
main/build-main.sh ipq806x DIR # the C-130 (kernel 6.18: an OpenWrt directory of its own)
main/build-main.sh ipq53xx DIR # the O-435 (kernel 6.18, with IPQ5332 support: see o435/README.md)
```

The same models on OpenWrt main, built from the devices' upstream pull
requests as they stand: main's Ethernet driver moves several times the
traffic of 25.12's (on the C-360 at 10G, 9.3 Gb/s up and 4.5 down against
1.4 and 2.05). Main's board names are `arista,c-360`, `arista,c-260`,
`arista,w-318` and `arista,w-118`; the C-130 keeps its device's `mojo,c-130`.
The W-118 and C-130 are built on main only. See
[main/README.md](main/README.md).

## Layout

```
build.sh            builds one model: ./build.sh <model>
release.sh          gathers the models' builds of a version: ./release.sh <version>
main/               the models on OpenWrt main: main/build-main.sh <subtarget>
<model>/
  README.md         what works, what doesn't
  INSTALL.md        installing: the network installer, and what follows on this model
  BY-HAND.md        the console-cable procedure, for an AP the installer cannot reach
  HARDWARE.md       what the hardware is and how it was worked out
  model.sh          the device's name, target and checks, for build.sh
  openwrt.lock      the OpenWrt and feed commits it builds against
  config/           the build configuration
  patches/openwrt/  patches to OpenWrt's own files
  patches/feeds/    patches to OpenWrt's feeds, one directory per feed
  files/            the model's own files, at their places in the OpenWrt tree
  feeds/            files added to packages in OpenWrt's feeds
  tools/            installer tools
```

## License

GPL-2.0, as OpenWrt (see [LICENSE](LICENSE)); files that say otherwise carry
their own SPDX tag.
