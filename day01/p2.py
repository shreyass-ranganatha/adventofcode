from collections import Counter


with open("inputs/day01.txt") as fp:
# with open("inputs/today.txt") as fp:
    ar = [int(l.strip()) for l in fp.readlines()]

ct = Counter(ar)
r = 1

for v in ct.most_common()[-3:]:
    r *= v[0]
print(r)
