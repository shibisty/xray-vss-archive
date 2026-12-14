"""Read S.T.A.L.K.E.R. 1.0 (build 2947 and patches) gamedata.db* archives.

Layout: a chunk stream (u32 id, u32 size). Chunk 1 is the file table; when the
id has the 0x80000000 bit it is LZHUF-compressed (xrCore/LzHuf.cpp of the
archive). In retail archives the compressed table is also scrambled with a
byte substitution plus an LCG keystream (seed * 0x08088405 + 1). The keys were
found next to each other in XR_3DA.exe: table iterations 2048, seeds 0x1329436
and 0x131a9d3 (CIS edition, 'ru'); the worldwide patches use 1024, 0x5bbc4b,
0x16eb2eb ('ww'). Table entries: u16 len, u32 size_real, u32 size_compressed,
u32 crc32, name, u32 offset. Files with size_real != size_compressed would be
LZO1X (rtc_decompress); none of the archives used here has any.
"""
import struct, sys

class R32:
    """random32 of the engine: seed = seed * 0x08088405 + 1, value = seed * range >> 32."""
    def __init__(s, seed): s.s = seed & 0xffffffff
    def r(s, rng):
        s.s = (0x08088405 * s.s + 1) & 0xffffffff
        return (s.s * rng) >> 32

def tables(iters, tseed):
    a = list(range(256)); t = R32(tseed)
    for _ in range(iters):
        j = t.r(256); k = t.r(256)
        while j == k: k = t.r(256)
        a[j], a[k] = a[k], a[j]
    back = [0] * 256
    for i, v in enumerate(a): back[v] = i
    return back

def decrypt(data, iters, tseed, eseed):
    back = tables(iters, tseed); t = R32(eseed)
    return bytes(back[c ^ (t.r(256) & 0xff)] for c in data)

N, F, TH = 4096, 60, 2
N_CHAR = 256 - TH + F; T = N_CHAR * 2 - 1; R = T - 1; MAX_FREQ = 0x4000
d_code = bytes([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4, 4, 4, 4, 4, 4, 4, 4, 5, 5, 5, 5, 5, 5, 5, 5, 6, 6, 6, 6, 6, 6, 6, 6, 7, 7, 7, 7, 7, 7, 7, 7, 8, 8, 8, 8, 8, 8, 8, 8, 9, 9, 9, 9, 9, 9, 9, 9, 10, 10, 10, 10, 10, 10, 10, 10, 11, 11, 11, 11, 11, 11, 11, 11, 12, 12, 12, 12, 13, 13, 13, 13, 14, 14, 14, 14, 15, 15, 15, 15, 16, 16, 16, 16, 17, 17, 17, 17, 18, 18, 18, 18, 19, 19, 19, 19, 20, 20, 20, 20, 21, 21, 21, 21, 22, 22, 22, 22, 23, 23, 23, 23, 24, 24, 25, 25, 26, 26, 27, 27, 28, 28, 29, 29, 30, 30, 31, 31, 32, 32, 33, 33, 34, 34, 35, 35, 36, 36, 37, 37, 38, 38, 39, 39, 40, 40, 41, 41, 42, 42, 43, 43, 44, 44, 45, 45, 46, 46, 47, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63])
d_len = bytes([3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8])

def lzhuf(src):
    size = struct.unpack_from('<I', src, 0)[0]
    pos = 4; getbuf = 0; getlen = 0
    def getbit():
        nonlocal pos, getbuf, getlen
        while getlen <= 8:
            i = src[pos] if pos < len(src) else 0; pos += 1
            getbuf |= i << (8 - getlen); getlen += 8
        i = getbuf; getbuf = (getbuf << 1) & 0xffff; getlen -= 1
        return (i & 0x8000) >> 15
    def getbyte():
        nonlocal pos, getbuf, getlen
        while getlen <= 8:
            i = src[pos] if pos < len(src) else 0; pos += 1
            getbuf |= i << (8 - getlen); getlen += 8
        i = getbuf; getbuf = (getbuf << 8) & 0xffff; getlen -= 8
        return (i & 0xff00) >> 8
    freq = [0] * (T + 1); son = [0] * T; prnt = [0] * (T + N_CHAR + 1)
    for i in range(N_CHAR):
        freq[i] = 1; son[i] = i + T; prnt[i + T] = i
    i, j = 0, N_CHAR
    while j <= R:
        freq[j] = freq[i] + freq[i + 1]; son[j] = i; prnt[i] = prnt[i + 1] = j; i += 2; j += 1
    freq[T] = 0xffff; prnt[R] = 0
    def reconst():
        j = 0
        for i in range(T):
            if son[i] >= T:
                freq[j] = (freq[i] + 1) // 2; son[j] = son[i]; j += 1
        i, j = 0, N_CHAR
        while j < T:
            k = i + 1; f = freq[j] = freq[i] + freq[k]
            k = j - 1
            while f < freq[k]: k -= 1
            k += 1
            freq[k + 1:j + 1] = freq[k:j]; freq[k] = f
            son[k + 1:j + 1] = son[k:j]; son[k] = i
            i += 2; j += 1
        for i in range(T):
            k = son[i]
            if k >= T: prnt[k] = i
            else: prnt[k] = prnt[k + 1] = i
    def update(c):
        if freq[R] == MAX_FREQ: reconst()
        c = prnt[c + T]
        while True:
            freq[c] += 1; k = freq[c]
            l = c + 1
            if k > freq[l]:
                l += 1
                while k > freq[l]: l += 1
                l -= 1
                freq[c] = freq[l]; freq[l] = k
                i = son[c]; prnt[i] = l
                if i < T: prnt[i + 1] = l
                j = son[l]; son[l] = i
                prnt[j] = c
                if j < T: prnt[j + 1] = c
                son[c] = j; c = l
            c = prnt[c]
            if c == 0: break
    buf = bytearray(b' ' * N); r = N - F; out = bytearray()
    while len(out) < size:
        c = son[R]
        while c < T: c = son[c + getbit()]
        c -= T; update(c)
        if c < 256:
            out.append(c); buf[r] = c; r = (r + 1) & (N - 1)
        else:
            i = getbyte(); cc = d_code[i] << 6; jj = d_len[i] - 2
            while jj: i = (i << 1) + getbit(); jj -= 1
            p = cc | (i & 0x3f)
            i = (r - p - 1) & (N - 1); n = c - 255 + TH
            for k in range(n):
                ch = buf[(i + k) & (N - 1)]; out.append(ch); buf[r] = ch; r = (r + 1) & (N - 1)
    return bytes(out[:size])

def chunks(b):
    o = 0
    while o + 8 <= len(b):
        i, s = struct.unpack_from('<II', b, o); yield i, b[o + 8:o + 8 + s], o + 8; o += 8 + s

KEYS = {'ru': (2048, 0x1329436, 0x131a9d3), 'ww': (1024, 0x5bbc4b, 0x16eb2eb)}

def header_raw(b):
    for i, c, o in chunks(b):
        if i & 0x7fffffff == 1:
            for key in KEYS.values():
                d = decrypt(c[:4], *key); n = struct.unpack('<I', d)[0]
                if 0 < n < 50 * len(c): return lzhuf(decrypt(c, *key))
            return lzhuf(c)

def entries(b):
    h = header_raw(b); o = 0; out = []
    while o < len(h):
        n, real, compr, crc = struct.unpack_from('<HIII', h, o)
        name = h[o + 14:o + 2 + n - 4].decode('cp1251'); ptr = struct.unpack_from('<I', h, o + 2 + n - 4)[0]
        out.append((name, ptr, real, compr, crc)); o += 2 + n
    return out

def lzo1x(src, out_len):
    """lzo1x_decompress in pure Python (not exercised: no file in these archives is compressed)."""
    out = bytearray(); ip = 0
    def length(base, mask):
        nonlocal ip
        t = src[ip] & mask; ip += 1
        if t == 0:
            while src[ip] == 0: t += 255; ip += 1
            t += base + src[ip]; ip += 1
        return t
    def copy_match(dist, n):
        p = len(out) - dist
        if p < 0: raise ValueError('lookbehind')
        for k in range(n): out.append(out[p + k])
    state = 0
    if src[0] > 17:
        t = src[0] - 17; ip = 1; out += src[ip:ip + t]; ip += t; state = 4 if t >= 4 else t
    while True:
        t = src[ip]
        if t < 16:
            if state == 0:
                ip += 1
                if t == 0:
                    t = 15
                    while src[ip] == 0: t += 255; ip += 1
                    t += src[ip]; ip += 1
                t += 3; out += src[ip:ip + t]; ip += t; state = 4; continue
            ip += 1
            if state == 4:
                dist = 1 + 0x0800 + (t >> 2) + (src[ip] << 2); ip += 1; copy_match(dist, 3)
            else:
                dist = 1 + (t >> 2) + (src[ip] << 2); ip += 1; copy_match(dist, 2)
            s = t & 3
        elif t >= 64:
            ip += 1
            dist = 1 + ((t >> 2) & 7) + (src[ip] << 3); ip += 1
            copy_match(dist, (t >> 5) + 1); s = t & 3
        elif t >= 32:
            n = length(31, 31) + 2
            d = src[ip] | (src[ip + 1] << 8); ip += 2
            copy_match(1 + (d >> 2), n); s = d & 3
        else:
            n = length(7, 7) + 2
            d = src[ip] | (src[ip + 1] << 8); ip += 2
            dist = ((t & 8) << 11) + (d >> 2)
            if dist == 0: break
            copy_match(dist + 0x4000, n); s = d & 3
        out += src[ip:ip + s]; ip += s; state = s
    if len(out) != out_len: raise ValueError(f'lzo size {len(out)} != {out_len}')
    return bytes(out)

def read_file(fh, e):
    name, ptr, real, compr, crc = e
    fh.seek(ptr); d = fh.read(compr)
    return d if real == compr else lzo1x(d, real)
