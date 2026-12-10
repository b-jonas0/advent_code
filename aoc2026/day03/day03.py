#!python3
""" https://adventofcode.com/2026/day/3

For the twist, I have three solutions chosen by the variables `fourway, twoway`.

1. Count every square four times, going clockwise starting from each of its four corners, 
then divide the count by 4.  
This is the slowest solution.  
It's also supposed to be the easiest solution to implement, 
except I was stuck debugging it for a long time because I accidentally wrote
`(0 != rz and 0 != cz)` instead of `(0 != rz or 0 != cz)`,
which excluded all axis-parallel squares (those counted for the first star).
2. Count every square twice, going clockwise starting from one of its corners
where the second corner is in a later row, or a later column in the same row.
This works because exactly one of two opposite sides of the square
can be counted as the first side.
Divide the count by two.
This might be the hardest to understand,
but it's what I implemented first, and it got me the second star.
3. Count every square once, going clockwise from the corner
where the second corner is in the same or later row and a later column.
This is the fastest, but I realized that it works the last.
"""

import sys, re

def die(pat, *pla):
    msg = pat % pla
    raise RuntimeError(msg)
def warn(pat, *pla, end = "\n"):
    msg = pat % pla
    print(msg, file = sys.stderr, flush = True, end = end)

twist = 1
inputfname = "/home/ambrus/a/verseny/aoc/2026/day03/d03i0"
mm = open(inputfname).readlines()
#warn("len %r %r", len(mm), set(len(ml) for ml in mm))
mh, mw = len(mm), len(mm[0])
csq = 0
dsq = dict()
fourway, twoway = 0, 0
collect_all = False
divisor = 1 if not twist else 4 if fourway else 2 if twoway else 1
warn("twist, divisor = %s, %s", twist, divisor)
for r0 in range(mh):
    for c0 in range(mw):
        if "#" == mm[r0][c0]:
            if not twist:
                for z in range(1, min(mh-r0, mw-c0)):
                    r1, c1 = r0+z, c0+z
                    if "#" == mm[r0][c1] and "#" == mm[r1][c0] and "#" == mm[r1][c1]:
                        csq += 1
            else:
                for rz in range(-r0, mh - r0) if fourway else range(0, min(mh - r0, mw - c0)):
                    for cz in range(-c0, mw - c0) if fourway else range(-c0 if twoway else 0, min(mw - c0, r0 + 1)):
                        if (0 != rz or 0 != cz) if fourway else \
                                ((0 < rz or 0 == rz and 0 < cz) if twoway else (0 <= rz and 0 < cz)):
                            pv = [(r0 + rz, c0 + cz), (r0 - cz, c0 + rz), (r0 + rz - cz, c0 + cz + rz)]
                            ok = True
                            for r1, c1 in pv:
                                ok1 = 0 <= r1 < mh and 0 <= c1 < mw and "#" == mm[r1][c1]
                                ok = ok and ok1
                            if ok:
                                csq += 1
                                if collect_all:
                                    pv_canonical = tuple(sorted([(r0, c0)] + pv))
                                    if pv_canonical not in dsq: dsq[pv_canonical] = 0
                                    dsq[pv_canonical] += 1
    if 0 == (r0 + 1) % 16:
        warn("[%03d/%03d]", r0, mh, end = "")
print("", file = sys.stderr)
csq, csqr = divmod(csq, divisor)
if csqr: warn("csqr WRONG %s", csqr)
warn("csq = %s", csq)
dsqff = dict()
for pv, freq in dsq.items():
    if freq not in dsqff: dsqff[freq] = []
    dsqff[freq].append(pv)
for freq, pvv in sorted(dsqff.items()):
    if collect_all:
        warn("dsq %s%s %r", "WRONG " if divisor != freq else "", freq, sorted(pvv)[: 8])





