# OpenWrt on the Arista C-330: installing

**Install it with the network installer:
[openwrt-arista-installer/install](https://github.com/WiFiGUY512/openwrt-arista-installer/blob/main/install/README.md).**
One command on a PC on the AP's network, no console cable. It finds the AP,
saves the AP's own firmware to the PC, installs the current build, and can
switch the AP back to Arista's firmware later. That page has the command,
what you will see, and what to do if it stops.

The rest of this page is what is particular to the C-330 once it is
installed.

## After the install

* **Arista's system in slot 1 is kept.** OpenWrt goes into Arista's slot 0
  (its kernel in NOR `0:HLOS`, its root in the eMMC partition `rootfs`), and
  slot 1 (`0:HLOS_1`, `rootfs_1`) is the fallback. Slot 0's Arista contents
  and settings are replaced; they are in the backup the installer saved to
  the PC. The boot command runs OpenWrt first and falls back to Arista's
  slot 1 by itself, so a stopped install still boots Arista.
* **Wi-Fi is off** until you turn it on, and there is no root password yet:
  set one first. The 6 GHz radios need **WPA3-SAE** (hostapd will not bring
  up WPA2 on 6 GHz), and both are capped to 10 dBm (see
  [README.md](README.md#6-ghz-throughput)).
* **Find the AP in your DHCP server's leases.** The installer prints the
  address when it is done. OpenWrt's DHCP client releases its lease when it
  shuts down, so reserve one for the unit's MAC (the label MAC) if you want
  it stable.
* **Updates** are ordinary `sysupgrade`s with `...-squashfs-sysupgrade.bin`,
  which keep the settings; or run the installer again and choose "Update
  OpenWrt".
* **Switching back to Arista** with the installer changes the boot setting
  only: the AP starts the copy of Arista's firmware in slot 1. That copy
  keeps its own settings; if it refuses `config` / `config`, press the AP's
  reset button once it has finished starting.

## If the installer cannot reach the AP

[BY-HAND.md](BY-HAND.md) is the console-cable procedure. Most installs never
need it.
