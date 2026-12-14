"""Static Inno Setup 5.1 unpack: decompress setup header and every 'zlb\\x1a' LZMA data chunk (no execution).
Usage: inno_unpack.py SETUP.exe OUTDIR  -> OUTDIR/header.bin, OUTDIR/chunkN.bin, prints file names and 2007+ FILETIMEs"""
import sys,struct,lzma,re,os,datetime,collections
src,out=sys.argv[1],sys.argv[2]; os.makedirs(out,exist_ok=True)
b=open(src,'rb').read()
def lz(raw):
    p=raw[:5]; lc=p[0]%9; r=p[0]//9; lp=r%5; pb=r//5; ds=int.from_bytes(p[1:5],'little')
    d=lzma.LZMADecompressor(lzma.FORMAT_RAW,filters=[{'id':lzma.FILTER_LZMA1,'lc':lc,'lp':lp,'pb':pb,'dict_size':ds}])
    try: return d.decompress(raw[5:])
    except Exception as e: return d.decompress(b'') if False else b''
sigs=[m.start() for m in re.finditer(rb'Inno Setup Setup Data \(',b)]
o=sigs[-1]; ver=b[o:o+64].split(b'\0')[0].decode(); o+=64
hdr=b''
for blk in range(2):
    crc,size,comp=struct.unpack_from('<IIB',b,o); o+=9; raw=b''; p=o; rem=size
    while rem>0:
        n=min(4096,rem-4); raw+=b[p+4:p+4+n]; p+=4+n; rem-=4+n
    o=p; hdr+=lz(raw)
open(f'{out}/header.bin','wb').write(hdr)
print(ver, 'header', len(hdr))
for i,m in enumerate(re.finditer(rb'zlb\x1a',b)):
    d=lz(b[m.start()+4:]); open(f'{out}/chunk{i}.bin','wb').write(d); print('chunk',i,m.start(),len(d))
names=[s.decode('latin-1') for s in re.findall(rb'\{app\}[\x20-\x7e]{2,80}',hdr)]
print(sorted(set(names)))
c=collections.Counter()
for k in range(len(hdr)-8):
    v=struct.unpack_from('<Q',hdr,k)[0]
    if 128100000000000000<v<128700000000000000:
        t=datetime.datetime(1601,1,1)+datetime.timedelta(microseconds=v//10); c[t.strftime('%Y-%m-%d %H:%M')]+=1
print(sorted(c.items()))
