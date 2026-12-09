import sys, struct, re, datetime, pathlib
for p in sys.argv[1:]:
    b = pathlib.Path(p).read_bytes()
    pe = struct.unpack_from('<I', b, 0x3c)[0]
    ts = struct.unpack_from('<I', b, pe + 8)[0]
    dates = sorted(set(m.decode() for m in re.findall(rb'(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) [ 0-3]\d 20\d\d', b)))
    times = sorted(set(m.decode() for m in re.findall(rb'\b[0-2]\d:[0-5]\d:[0-5]\d\b', b)))[:3]
    print(f"{p}: PE {datetime.datetime.utcfromtimestamp(ts):%Y-%m-%d %H:%M} UTC; __DATE__ {dates}; times {times}")
