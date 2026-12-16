
seq = "roygbv"

def dist(a, b):
    if a == b:
        return 6
    f = seq.find(a)
    return (seq[f:] + seq[:f]).find(b)

with open("inputs/day02.txt") as fp:
    dt = fp.read().strip()

# dt = "rybryb"
# dt = "vrvbvg"
# dt = "groovyyoyo"
# dt = "roygbvroygbvroygbv"

# ----
dt = ['r', *dt]
i = j = 0

while i < len(dt):
    m = j = i + 1

    while j < len(dt):
        d = dist(dt[i], dt[j])

        if d == 6:
            m = j
            break

        if d >= dist(dt[i], dt[m]):
            m = j
        j += 1

    if m != i+1:
        dt[i+1], dt[m] = dt[m], dt[i+1]
    i += 1

# ----
r = 0
s, *ar = dt

for v in ar:
    t = dist(s, v)
    s = seq[(seq.find(s) + t) % len(seq)]
    r += t
print(r)

