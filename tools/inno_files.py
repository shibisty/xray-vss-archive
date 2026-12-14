"""Split decompressed Inno Setup 5.1 chunks into files using the file-location entries of header.bin:
each entry ends ... ChunkSuboffset(8) OriginalSize(8) ChunkCompressedSize(8) MD5(16) FILETIME(8); an entry is
accepted when the MD5 of chunk[suboffset:suboffset+size] matches. Usage: inno_files.py DIR -> DIR/files/<i>_<md5>.bin"""
import hashlib, os, struct, sys, glob
d = sys.argv[1]; hdr = open(f'{d}/header.bin', 'rb').read()
chunks = [open(f, 'rb').read() for f in sorted(glob.glob(f'{d}/chunk*.bin'), key=lambda f: int(f.split('chunk')[-1][:-4]))]
os.makedirs(f'{d}/files', exist_ok=True); n = 0
for p in range(40, len(hdr) - 8):
    v = struct.unpack_from('<Q', hdr, p)[0]
    if not 127000000000000000 < v < 129000000000000000: continue
    md5 = hdr[p-16:p]; size = struct.unpack_from('<Q', hdr, p-32)[0]; sub = struct.unpack_from('<Q', hdr, p-40)[0]
    if size > 1 << 31: continue
    for ci, c in enumerate(chunks):
        if sub + size <= len(c) and hashlib.md5(c[sub:sub+size]).digest() == md5:
            open(f'{d}/files/{n:02d}_c{ci}_{md5.hex()}.bin', 'wb').write(c[sub:sub+size]); print(n, ci, sub, size, md5.hex()); n += 1; break
print('files', n)
