#!/usr/bin/env python3
# Applies src/common/europe.patch (tools/europe_patch.py format) to the Europe default.xbe, giving the US one.
# python tools/vita/apply_europe_patch.py <europe.patch> <Europe default.xbe> <out US default.xbe>
import hashlib, sys

def main(patch_path, src_path, out_path):
    p = open(patch_path, 'rb').read()
    src = open(src_path, 'rb').read()
    pos = 0
    def byte():
        nonlocal pos
        b = p[pos]; pos += 1
        return b
    def num():
        n = shift = 0
        while True:
            b = byte(); n |= (b & 0x7F) << shift; shift += 7
            if b < 0x80: return n
    out = bytearray(); read = 0
    while pos < len(p):
        copy = num(); start = len(out)
        out += src[read:read + copy]
        at = 0
        for _ in range(num()):
            at += num(); out[start + at] = (out[start + at] + byte()) & 0xFF; at += 1
        added = num(); out += p[pos:pos + added]; pos += added
        move = num(); d = move >> 1; end = read + copy
        read = end + d if not move & 1 else end - d - 1
    open(out_path, 'wb').write(out)
    print(len(out), 'bytes, sha1', hashlib.sha1(out).hexdigest())

main(*sys.argv[1:4])
