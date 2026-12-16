# Arista C-330 Wi-Fi board data (qca-wireless)

The C-330 uses the port's usual scheme: board data lives in the qca-wireless
source (PKG_SOURCE of package/firmware/ipq-wifi), pinned by PKG_SOURCE_VERSION.

Files here:
- board-arista_c-330.ipq6018  -> /lib/firmware/ath11k/IPQ6018/hw1.0/board-2.bin
- board-arista_c-330.qcn9074  -> /lib/firmware/ath11k/QCN9074/hw1.0/board-2.bin
  Both are QCA-ATH11K-BOARD containers with two elements each:
  "bus=ahb|pci,qmi-chip-id=0,qmi-board-id=255,variant=Arista-C330" and the
  same without the variant. They are the FCC_CE fallback; at boot
  arista-c330-board-data swaps in the country-matching set from slot 1.
- mkboard2.py  -- regenerates the two files from the stock board data.

## Regenerate (from the device backup)
unsquashfs the Arista slot-1 rootfs (emmc-p2_rootfs_1.bin) and run:
  python3 mkboard2.py <slot1>/lib/boarddata/radio12/FCC_CE/bdwlan.b32     board-arista_c-330.ipq6018     "bus=ahb,qmi-chip-id=0,qmi-board-id=255,variant=Arista-C330"     "bus=ahb,qmi-chip-id=0,qmi-board-id=255"
  python3 mkboard2.py <slot1>/lib/boarddata/radio3/FCC_CE/bdwlan.ba9     board-arista_c-330.qcn9074     "bus=pci,qmi-chip-id=0,qmi-board-id=255,variant=Arista-C330"     "bus=pci,qmi-chip-id=0,qmi-board-id=255"

## To build (reproducibility)
These must be in the qca-wireless checkout the ipq-wifi package fetches.
For a from-scratch build-main.sh run, add them to the qca-wireless fork and
bump both QCA_COMMIT (build-main.sh) and ipq-wifi PKG_SOURCE_VERSION (patch
0181) to the new commit. In THIS local tree they are committed at
.qca-wireless commit 8e7946907189d4fa12e5b2ddab641e95633ad14e (what PKG_SOURCE_VERSION points to).
