"""Apply a GSC patch .bdd ("DELTABIN"): bsdiff 4.0 with the magic BSDIFF40 renamed. Pure Python, no patch code run.
Usage: deltabin.py OLD PATCH NEW [EXPECTED_MD5]"""
import bz2, hashlib, struct, sys

def offtin(b, i):
    v = struct.unpack_from('<Q', b, i)[0]
    return -(v & 0x7fffffffffffffff) if v >> 63 else v

def bspatch(old, patch):
    assert patch[:8] == b'DELTABIN', patch[:8]
    clen, dlen, nsize = offtin(patch, 8), offtin(patch, 16), offtin(patch, 24)
    ctrl = bz2.decompress(patch[32:32 + clen])
    diff = bz2.decompress(patch[32 + clen:32 + clen + dlen])
    extra = bz2.decompress(patch[32 + clen + dlen:])
    new = bytearray(nsize); np = op = cp = dp = ep = 0
    while np < nsize:
        x, y, z = offtin(ctrl, cp), offtin(ctrl, cp + 8), offtin(ctrl, cp + 16); cp += 24
        d = diff[dp:dp + x]; dp += x
        o = old[op:op + x] if op >= 0 else b''
        seg = bytearray(d)
        lim = min(x, max(0, len(old) - op)) if op >= 0 else 0
        if lim:  # byte-wise add of old and diff
            seg[:lim] = bytes((p + q) & 0xff for p, q in zip(d[:lim], o[:lim]))
        new[np:np + x] = seg; np += x; op += x
        new[np:np + y] = extra[ep:ep + y]; np += y; ep += y; op += z
    return bytes(new)

if __name__ == '__main__':
    old = open(sys.argv[1], 'rb').read(); patch = open(sys.argv[2], 'rb').read()
    new = bspatch(old, patch); open(sys.argv[3], 'wb').write(new)
    md5 = hashlib.md5(new).hexdigest(); print(len(new), md5, 'OK' if len(sys.argv) < 5 or md5 == sys.argv[4] else 'MISMATCH')
