
seq = "roygbv"

def dist(a, b):
    if a == b:
        return 6
    f = seq.find(a)
    return (seq[f:] + seq[:f]).find(b)

with open("inputs/day02.txt") as fp:
    dt = fp.read().strip()

# dt = "roygbv"
# dt = "obbvb"
# dt = "vvvvvv"

# ----
r = 0
s = 'r'

for v in dt:
    t = dist(s, v)
    s = seq[(seq.find(s) + t) % len(seq)]
    r += t
print(r)
