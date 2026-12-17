import sys, struct
from pathlib import Path

src = Path(sys.argv[1])
data = src.read_bytes()  # the original is only read

good = bytearray(data[:1024])  # keep the file header
bad = bytearray()
bad_numbers = []

for pos in range(1024, len(data), 512):
    block = data[pos:pos + 512]
    if (len(block) == 512 and block[:2] == b"AX"
            and sum(struct.unpack("<256H", block)) % 65536 == 0):
        good += block
    else:
        bad += block
        bad_numbers.append(pos // 512)

# "xb" refuses to overwrite existing files
with open(src.with_name(src.stem + "_good.cwa"), "xb") as f:
    f.write(good)
with open(src.with_name(src.stem + "_bad.bin"), "xb") as f:
    f.write(bad)

print("Removed blocks:", bad_numbers)
