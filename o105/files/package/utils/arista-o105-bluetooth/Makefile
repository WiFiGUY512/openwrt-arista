# SPDX-License-Identifier: GPL-2.0-or-later

include $(TOPDIR)/rules.mk

PKG_NAME:=arista-o105-bluetooth
PKG_RELEASE:=3
PKG_LICENSE:=GPL-2.0-or-later

include $(INCLUDE_DIR)/package.mk

define Package/arista-o105-bluetooth
  SECTION:=utils
  CATEGORY:=Utilities
  TITLE:=Arista O-105 Bluetooth controller (CSR8811) bring-up
  DEPENDS:=@TARGET_ipq40xx +bluez-utils +bluez-utils-extra +kmod-hci-uart \
	+squashfs-tools-unsquashfs +ubi-utils
  PKGARCH:=all
endef

define Package/arista-o105-bluetooth/description
  Starts the Arista O-105's CSR8811 Bluetooth controller: its PS keys are
  loaded into the chip's RAM over BCSP, then it runs as a BCSP controller
  (hci0) for BlueZ, powered with LE on and not advertising. The board's
  settings are this package's own file. Qualcomm's patch bundle for the
  chip's ROM (pb-207 revision 8, which makes it Bluetooth 4.2) is not in
  the package: it is fetched once from a public source tree, checked
  against its SHA-256 and kept across sysupgrades; without it the chip runs
  its ROM firmware. Nothing is taken from Arista's system.
endef

define Build/Compile
endef

define Package/arista-o105-bluetooth/install
	$(INSTALL_DIR) $(1)/usr/sbin $(1)/etc/init.d
	$(INSTALL_BIN) ./files/arista-o105-bluetooth $(1)/usr/sbin/arista-o105-bluetooth
	$(INSTALL_BIN) ./files/arista-o105-bluetooth.init $(1)/etc/init.d/arista-o105-bluetooth
	$(INSTALL_DIR) $(1)/usr/share/arista-o105-bluetooth
	$(INSTALL_DATA) ./files/settings.psr $(1)/usr/share/arista-o105-bluetooth/settings.psr
	$(INSTALL_DIR) $(1)/lib/upgrade/keep.d
	$(INSTALL_DATA) ./files/arista-o105-bluetooth.keep $(1)/lib/upgrade/keep.d/arista-o105-bluetooth
endef

$(eval $(call BuildPackage,arista-o105-bluetooth))
