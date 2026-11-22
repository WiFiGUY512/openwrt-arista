# SPDX-License-Identifier: GPL-2.0-or-later

include $(TOPDIR)/rules.mk

PKG_NAME:=arista-c130-power
PKG_RELEASE:=2
PKG_LICENSE:=GPL-2.0-or-later

include $(INCLUDE_DIR)/package.mk

define Package/arista-c130-power
  SECTION:=utils
  CATEGORY:=Utilities
  TITLE:=Arista C-130 PoE power policy (radios, LAN 2 and USB on 802.3af)
  DEPENDS:=@TARGET_ipq806x +iw +iwinfo +jsonfilter +lldpd +phytool
  PKGARCH:=all
endef

define Package/arista-c130-power/description
  Reads which PoE class the PoE+ port of the Arista C-130 negotiated, and on
  802.3af power without a DC supply does as Arista's own system does: runs
  both serving radios on 1 of their 4 chains with their transmit power
  capped, takes the second Ethernet port down and cuts its PHY's power, and
  cuts the USB port's power, with the power LED amber. On 802.3at or DC
  everything runs at full power. Arista's system also cuts the scan radio
  to 1 chain; this leaves the scan radio alone. The power a switch
  allocates by LLDP decides the class, and LLDP runs on both Ethernet ports.
endef

define Package/arista-c130-power/conffiles
/etc/config/arista-c130-power
endef

define Build/Compile
endef

define Package/arista-c130-power/install
	$(INSTALL_DIR) $(1)/usr/sbin $(1)/etc/init.d $(1)/etc/config $(1)/etc/hotplug.d/net \
		$(1)/etc/uci-defaults
	$(INSTALL_BIN) ./files/arista-c130-power $(1)/usr/sbin/arista-c130-power
	$(INSTALL_BIN) ./files/arista-c130-power.init $(1)/etc/init.d/arista-c130-power
	$(INSTALL_CONF) ./files/arista-c130-power.config $(1)/etc/config/arista-c130-power
	$(INSTALL_DATA) ./files/arista-c130-power.hotplug $(1)/etc/hotplug.d/net/50-arista-c130-power
	$(INSTALL_DATA) ./files/arista-c130-power.lldpd $(1)/etc/uci-defaults/95-arista-c130-lldpd
endef

$(eval $(call BuildPackage,arista-c130-power))
