#!python3
# https://adventofcode.com/2026/day/1
inputfname = "/home/ambrus/a/verseny/aoc/2026/day01/d01i0"
inputv = [int(l) for l in open(inputfname) if l.strip()]
d = dict()
for x in inputv:
    if x not in d: d[x] = 0
    d[x] += 1
ds = sorted([(f, x) for (x, f) in d.items()])
def product(yv):
    r = 1
    for y in yv: r *= y
    return r
for dir in (0,1):
    t = [x for (f, x) in (ds[: 3] if dir else ds[-3 :])]
    print("least" if dir else "most", "frequent:", " ".join(["%d" % x for x in t]),
        ", product=", product(t))

