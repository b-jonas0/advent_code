#!python3
# https://adventofcode.com/2026/day/3
import sys, re, secrets, itertools, math, numpy as np
from math import sqrt, hypot, floor, ceil, trunc, inf, \
    log, exp, sin, cos, tan, asin, acos, atan, \
    comb, factorial, perm, isqrt, gcd 

def die(pat, *pla):
    msg = pat % pla
    raise RuntimeError(msg)
def warn(pat, *pla, end = "\n"):
    msg = pat % pla
    print(msg, file = sys.stderr, flush = True, end = end)

def solve_one(input_ind, inputl):
    global total
    inputl = inputl.strip()
    if not re.fullmatch(r"[?roygbv]+", inputl): die("error: invalid damaged barcode")
    if 10**5 < len(inputl): die("error: too long barcode %s", len(inputl))
    period, ok = 0, False
    while not ok:
        period += 1
        if len(inputl) < period: die("error: too long period")
        ok = True
        pat = [None] * period
        for k, c in enumerate(inputl):
            if "?" != c:
                l = k % period
                if None == pat[l]:
                    pat[l] = c
                elif pat[l] != c:
                    ok = False
    if input_ind < 8:
        warn(" %2s %s %s %s", 1 + input_ind, period, inputl, "".join([c or "?" for c in pat]))
    total += period

inputfname = "/home/ambrus/a/verseny/aoc/2026/day04/d04i" + ("0" if True else "1")
twist = 1
warn("twist=%s", twist)
total = 0
if not twist:
    inputv = open(inputfname).readlines()
    for input_ind, inputl in enumerate(inputv):
        solve_one(input_ind, inputl)
else:
    inputl = open(inputfname).read()
    inputl = inputl.replace("\n", "")
    solve_one(inf, inputl)
warn("total = %s", total)




