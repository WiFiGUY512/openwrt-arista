#!/usr/bin/env python3
# Build a QCA-ATH11K-BOARD (board-2.bin) container from a raw downstream BDF,
# byte-identical to what 13-arista-c330-board-data's board2()/board_ie() emit.
# Usage: mkboard2.py <in-bdf> <out-board-2.bin> <name1> [<name2> ...]
import sys

def le32(n): return (n & 0xffffffff).to_bytes(4, "little")
def pad4(n): return b"m" * ((4 - n % 4) % 4)   # ath11k-bdencoder pad byte 'm'

def board_ie(name, data):
    nb = name.encode()
    body = le32(0) + le32(len(nb)) + nb + pad4(len(nb)) \
         + le32(1) + le32(len(data)) + data + pad4(len(data))
    return le32(0) + le32(len(body)) + body  # BOARD IE (id 0) + len + body

def main():
    src, out = sys.argv[1], sys.argv[2]
    names = sys.argv[3:]
    data = open(src, "rb").read()
    hdr = b"QCA-ATH11K-BOARD" + b"\x00"
    hdr += pad4(len(hdr))
    blob = hdr + b"".join(board_ie(n, data) for n in names)
    open(out, "wb").write(blob)
    print("wrote %s: %d bytes, %d element(s)" % (out, len(blob), len(names)))

main()
