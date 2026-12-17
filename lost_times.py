import sys, struct

with open(sys.argv[1], "rb") as f:
    data = f.read()

def block(n):
    return data[n * 512:(n + 1) * 512]

def is_good(n):
    b = block(n)
    return (len(b) == 512 and b[:2] == b"AX"
            and sum(struct.unpack("<256H", b)) % 65536 == 0)

def show(n):
    if n is None:
        return "unknown"
    t = struct.unpack_from("<I", block(n), 14)[0]  # timestamp at byte 14
    return (f"{2000 + (t >> 26)}-{(t >> 22) & 15:02}-{(t >> 17) & 31:02} "
            f"{(t >> 12) & 31:02}:{(t >> 6) & 63:02}:{t & 63:02}")

last_good = None
first_bad = None
count = 0
total = (len(data) + 511) // 512

for n in range(2, total + 1):  # one extra step to close a gap at the end
    if n < total and not is_good(n):
        if first_bad is None:
            first_bad = n
        count += 1
        continue
    after = n if n < total else None
    if first_bad is not None:
        print(f"Blocks {first_bad}-{n - 1}: lost between "
              f"{show(last_good)} and {show(after)}")
        first_bad = None
    last_good = after

print("Bad blocks:", count)
