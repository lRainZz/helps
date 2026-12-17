import sys, struct

with open(sys.argv[1], "rb") as f:
    data = f.read()

print("Size in bytes:", len(data))
bad = []
for pos in range(1024, len(data), 512):  # skip the 1024-byte file header
    block = data[pos:pos + 512]
    if (len(block) < 512 or block[:2] != b"AX"
            or sum(struct.unpack("<256H", block)) % 65536 != 0):
        bad.append(pos // 512)

print("Bad blocks:", len(bad))
print("First ones:", bad[:20])
