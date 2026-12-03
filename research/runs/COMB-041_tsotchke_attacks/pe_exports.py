# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 Alexander Stephen Donahue
"""Minimal PE export-table reader (no third-party deps).

Used to discover the exported ABI of tsotchke's prebuilt MinGW DLLs
(liblibirrep.dll, libquantumsim.dll) without a compiler on this host.
"""
from __future__ import annotations

import pathlib
import struct
import sys


def exports(path: str) -> list[str]:
    d = pathlib.Path(path).read_bytes()
    pe_off = struct.unpack_from("<I", d, 0x3C)[0]
    if d[pe_off:pe_off + 4] != b"PE\x00\x00":
        raise ValueError("not a PE file")
    nsec = struct.unpack_from("<H", d, pe_off + 6)[0]
    optsz = struct.unpack_from("<H", d, pe_off + 20)[0]
    magic = struct.unpack_from("<H", d, pe_off + 24)[0]
    ddoff = pe_off + 24 + (112 if magic == 0x20B else 96)
    exp_rva = struct.unpack_from("<I", d, ddoff)[0]
    secs = []
    so = pe_off + 24 + optsz
    for i in range(nsec):
        b = so + 40 * i
        vsz, va, rsz, ra = struct.unpack_from("<IIII", d, b + 8)
        secs.append((va, vsz, ra, rsz))

    def r2o(rva: int) -> int | None:
        for va, vsz, ra, rsz in secs:
            if va <= rva < va + max(vsz, rsz):
                return ra + (rva - va)
        return None

    eo = r2o(exp_rva)
    if eo is None:
        return []
    nnames = struct.unpack_from("<I", d, eo + 24)[0]
    names_rva = struct.unpack_from("<I", d, eo + 32)[0]
    no = r2o(names_rva)
    assert no is not None
    out: list[str] = []
    for i in range(nnames):
        nr = struct.unpack_from("<I", d, no + 4 * i)[0]
        o = r2o(nr)
        assert o is not None
        out.append(d[o:d.index(b"\x00", o)].decode("latin1"))
    return out


if __name__ == "__main__":
    for p in sys.argv[1:]:
        names = exports(p)
        print("=== " + p)
        print("exports:", len(names))
        for n in names:
            print("  " + n)
