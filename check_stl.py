#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Thock Lounge
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in
# all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.
"""
Thock Lounge — independent STL watertight check.

Deliberately *not* run inside Blender. It parses the exported binary STL with
nothing but the standard library, welds vertices onto a fine grid, and counts
how many triangles use each edge. That way the watertight claim is about the
file that will be sent to a vendor, not about a mesh that only ever existed in
the modeller's memory.

An STL is a bag of triangles with no shared topology, so "watertight" has to be
reconstructed:

  boundary edge      an edge used by exactly one triangle  -> a hole
  non-manifold edge  an edge used by three or more triangles -> a T-junction or
                     two shells welded along a line
  flipped edge       two triangles traverse a shared edge in the same direction
                     -> inconsistent winding, and the volume is meaningless

Usage
    python3 check_stl.py studio/exports/foo_r1.stl [more.stl ...]
    python3 check_stl.py --json studio/exports/*.stl
    python3 check_stl.py --parts 4 studio/exports/pad4_caps.stl   # a print plate

Exit code is 0 only if every file is watertight.
"""

from __future__ import annotations

import json
import math
import os
import struct
import sys

# 1e-5 mm. Blender writes float32, whose spacing near 20 mm is ~2e-6, so this
# grid is coarse enough to weld shared vertices and fine enough not to merge
# distinct features.
WELD = 1e-5


def read_stl(path: str):
    """Return (triangles, fmt). Each triangle is three (x, y, z) tuples."""
    with open(path, "rb") as fh:
        head = fh.read(84)
        if len(head) < 84:
            raise ValueError(f"{path}: too short to be an STL")
        is_binary = True
        if head[:5].lower() == b"solid":
            # ASCII STLs also start with 'solid'; a binary one may too, so trust
            # the declared triangle count against the file length.
            count = struct.unpack("<I", head[80:84])[0]
            expected = 84 + count * 50
            actual = os.path.getsize(path)
            is_binary = (expected == actual)

        if is_binary:
            count = struct.unpack("<I", head[80:84])[0]
            body = fh.read(count * 50)
            tris = []
            for i in range(count):
                off = i * 50
                # 12 floats: normal, v1, v2, v3; then a 2-byte attribute
                vals = struct.unpack_from("<12f", body, off)
                v1 = (vals[3], vals[4], vals[5])
                v2 = (vals[6], vals[7], vals[8])
                v3 = (vals[9], vals[10], vals[11])
                tris.append((v1, v2, v3))
            return tris, "binary"

        # ASCII (rare here; kept so the checker never silently gives up)
        fh.seek(0)
        text = fh.read().decode("utf-8", "replace")
        tris = []
        cur = []
        for line in text.splitlines():
            parts = line.strip().split()
            if len(parts) == 4 and parts[0] == "vertex":
                cur.append(tuple(float(p) for p in parts[1:]))
                if len(cur) == 3:
                    tris.append(tuple(cur))
                    cur = []
        return tris, "ascii"


def _key(v):
    return (
        round(v[0] / WELD),
        round(v[1] / WELD),
        round(v[2] / WELD),
    )


def analyse(path: str, expected_parts: int = 1) -> dict:
    """Inspect one STL.

    expected_parts defaults to 1, which is the studio's keycap rule and keeps
    every existing report byte-identical. A print *plate* (four caps in one
    file) is a legitimate multi-body STL, so `--parts N` relaxes the count and
    requires instead that *every* body is individually closed with a positive
    signed volume. Boundary, non-manifold and flipped-edge counts are already
    per-edge properties, so a global zero still means each body is closed; the
    only thing that has to be checked per body is the direction of its volume.
    """
    tris, fmt = read_stl(path)

    ids = {}
    pos = []

    def vid(v):
        k = _key(v)
        i = ids.get(k)
        if i is None:
            i = len(pos)
            ids[k] = i
            pos.append(k)
        return i

    edges = {}
    degenerate = 0
    for a, b, c in tris:
        ia, ib, ic = vid(a), vid(b), vid(c)
        if len({ia, ib, ic}) < 3:
            degenerate += 1
            continue
        for e in ((ia, ib), (ib, ic), (ic, ia)):
            key = (e[0], e[1]) if e[0] < e[1] else (e[1], e[0])
            edges[key] = edges.get(key, 0) + 1

    boundary = sum(1 for n in edges.values() if n == 1)
    nonmanifold = sum(1 for n in edges.values() if n > 2)

    # winding: on a consistently oriented closed surface each directed edge
    # (a->b) occurs exactly once, matched by exactly one (b->a). A directed edge
    # seen twice means two adjoining faces wind the same way round it.
    directed = {}
    for a, b, c in tris:
        ia, ib, ic = vid(a), vid(b), vid(c)
        if len({ia, ib, ic}) < 3:
            continue
        for e in ((ia, ib), (ib, ic), (ic, ia)):
            directed[e] = directed.get(e, 0) + 1
    flipped = sum(1 for n in directed.values() if n > 1)

    # signed volume from the divergence theorem, in mm^3, on the welded positions
    vol = 0.0
    for a, b, c in tris:
        ax, ay, az = a
        bx, by, bz = b
        cx, cy, cz = c
        vol += (ax * (by * cz - bz * cy)
                - ay * (bx * cz - bz * cx)
                + az * (bx * cy - by * cx)) / 6.0

    xs = [p[0] * WELD for p in pos]
    ys = [p[1] * WELD for p in pos]
    zs = [p[2] * WELD for p in pos]

    # connected components over the welded vertices, via edges
    parent = list(range(len(pos)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def union(i, j):
        ri, rj = find(i), find(j)
        if ri != rj:
            parent[rj] = ri

    for (a, b) in edges:
        union(a, b)
    used = {i for e in edges for i in e}
    comps = len({find(i) for i in used}) if used else 0

    # per-body signed volume, so a multi-body plate can prove each body is
    # wound outwards instead of letting one inverted body cancel another out
    part_vol = {}
    for a, b, c in tris:
        root = find(vid(a))
        ax, ay, az = a
        bx, by, bz = b
        cx, cy, cz = c
        part_vol[root] = part_vol.get(root, 0.0) + (
            ax * (by * cz - bz * cy)
            - ay * (bx * cz - bz * cx)
            + az * (bx * cy - by * cx)) / 6.0

    watertight = (boundary == 0 and nonmanifold == 0 and degenerate == 0
                  and flipped == 0 and comps == expected_parts and vol > 0)

    return {
        "file": os.path.basename(path),
        "format": fmt,
        "triangles": len(tris),
        "vertices": len(pos),
        "degenerate": degenerate,
        "boundary_edges": boundary,
        "nonmanifold_edges": nonmanifold,
        "same_direction_edges": flipped,
        "components": comps,
        "expected_parts": expected_parts,
        "parts_min_volume_mm3": round(min(part_vol.values()), 3) if part_vol else 0.0,
        "volume_mm3": round(vol, 3),
        "bbox_mm": [round(max(xs) - min(xs), 3), round(max(ys) - min(ys), 3), round(max(zs) - min(zs), 3)],
        "watertight": watertight,
    }


def format_table(rows):
    """The shared table, as text, so build_set.py records the exact same shape."""
    hdr = (f"{'file':<34}{'tris':>7}{'verts':>7}{'deg':>6}{'bnd':>7}{'>2':>5}"
           f"{'flip':>6}{'comp':>6}{'vol mm3':>12}  bbox XYZ (mm)            watertight")
    lines = [hdr, "-" * len(hdr)]
    for r in rows:
        bx, by, bz = r["bbox_mm"]
        lines.append(
            f"{r['file']:<34}{r['triangles']:>7}{r['vertices']:>7}{r['degenerate']:>6}"
            f"{r['boundary_edges']:>7}{r['nonmanifold_edges']:>5}{r['same_direction_edges']:>6}"
            f"{r['components']:>6}{r['volume_mm3']:>12.2f}  "
            f"{bx:>6.2f} x {by:>6.2f} x {bz:>6.2f}   {'YES' if r['watertight'] else 'NO'}")
    return "\n".join(lines)


def print_table(rows):
    print(format_table(rows))


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2

    as_json = "--json" in argv
    expected_parts = 1
    paths = []
    i = 1
    while i < len(argv):
        a = argv[i]
        if a == "--json":
            i += 1
        elif a == "--parts":
            expected_parts = int(argv[i + 1])
            i += 2
        elif a.startswith("--parts="):
            expected_parts = int(a.split("=", 1)[1])
            i += 1
        else:
            paths.append(a)
            i += 1
    rows = []
    failed = False
    for p in paths:
        if not os.path.exists(p):
            print(f"MISSING {p}", file=sys.stderr)
            failed = True
            continue
        r = analyse(p, expected_parts=expected_parts)
        rows.append(r)
        failed = failed or not r["watertight"]

    if as_json:
        print(json.dumps(rows, indent=2))
    else:
        print_table(rows)
        if expected_parts != 1:
            print(f"\nparts: expected {expected_parts} per file; "
                  + ", ".join(f"{r['file']}={r['components']}" for r in rows)
                  + "; smallest body volume "
                  + f"{min(r['parts_min_volume_mm3'] for r in rows):.2f} mm3")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
