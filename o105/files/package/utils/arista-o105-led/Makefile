# SPDX-License-Identifier: GPL-2.0-or-later

include $(TOPDIR)/rules.mk

PKG_NAME:=arista-o105-led
PKG_RELEASE:=1
PKG_LICENSE:=GPL-2.0-or-later

include $(INCLUDE_DIR)/package.mk

define Package/arista-o105-led
  SECTION:=utils
  CATEGORY:=Utilities
  TITLE:=Arista O-105 power LED as on Arista's system
  DEPENDS:=@TARGET_ipq40xx +jsonfilter +lldpd
  PKGARCH:=all
endef

define Package/arista-o105-led/description
  Shows on the Arista O-105's power LED what Arista's own system shows:
  steady green at full power (802.3at or DC), steady amber on 802.3af,
  blinking green with an IP address but no answer from the server (by
  default the default gateway), blinking amber without an IP address. The
  power a switch allocates by LLDP decides 802.3af or 802.3at, and LLDP runs
  on both Ethernet ports.
endef

define Package/arista-o105-led/conffiles
/etc/config/arista-o105-led
endef

define Build/Compile
endef

define Package/arista-o105-led/install
	$(INSTALL_DIR) $(1)/usr/sbin $(1)/etc/init.d $(1)/etc/config $(1)/etc/uci-defaults
	$(INSTALL_BIN) ./files/arista-o105-led $(1)/usr/sbin/arista-o105-led
	$(INSTALL_BIN) ./files/arista-o105-led.init $(1)/etc/init.d/arista-o105-led
	$(INSTALL_CONF) ./files/arista-o105-led.config $(1)/etc/config/arista-o105-led
	$(INSTALL_DATA) ./files/arista-o105-led.lldpd $(1)/etc/uci-defaults/95-arista-o105-lldpd
endef

$(eval $(call BuildPackage,arista-o105-led))
