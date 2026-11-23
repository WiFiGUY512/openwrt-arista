# SPDX-License-Identifier: GPL-2.0-or-later

include $(TOPDIR)/rules.mk

PKG_NAME:=arista-o105-bluetooth
PKG_RELEASE:=1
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
  Starts the Arista O-105's CSR8811 Bluetooth controller as Arista's system
  does: its PS keys (ROM patches, crystal trim, coexistence, BD address) are
  loaded into the chip's RAM over BCSP, then it runs as a BCSP controller
  (hci0) for BlueZ, powered with LE on and not advertising. The PS keys are
  copied from the unit's Arista system in NAND slot 1 the first time;
  otherwise they go in /lib/firmware by hand. Either way sysupgrade keeps
  them.
endef

define Build/Compile
endef

define Package/arista-o105-bluetooth/install
	$(INSTALL_DIR) $(1)/usr/sbin $(1)/etc/init.d
	$(INSTALL_BIN) ./files/arista-o105-bluetooth $(1)/usr/sbin/arista-o105-bluetooth
	$(INSTALL_BIN) ./files/arista-o105-bluetooth.init $(1)/etc/init.d/arista-o105-bluetooth
	$(INSTALL_DIR) $(1)/lib/upgrade/keep.d
	$(INSTALL_DATA) ./files/arista-o105-bluetooth.keep $(1)/lib/upgrade/keep.d/arista-o105-bluetooth
endef

$(eval $(call BuildPackage,arista-o105-bluetooth))
