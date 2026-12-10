#!python3
""" https://adventofcode.com/2026/day/8

For the twist, I generate the first 40_000_000 letters of the expanded string,
then skip ahead to near where the solution has to be read,
then generate part of the string around that.
This works because the rule copies characters only from the start of the string.

This solution is inefficient but didn't require me to think.
It only works because the offset 10**14 is so low.
If the puzzle author had chosen a higher offset, say 10**28,
then I'd have to write a much faster solution that requires more thinking to set up.
This would trace each character back to a chain of where it's copied from.
Each character at position x in the long string 
is copied from somewhere around position sqrt(2 * x),
so for each character it takes only a few steps to trace it back to the seed.
"""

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

twist = 1
use_example = 0
warn("twist, use_example = %s, %s", twist, use_example)
if use_example:
    pass_seed = "abcde"
    pass_offset = 60
    pass_len = 8
else:
    pass_seed = "hqrnpjkg"
    pass_offset = 1244
    pass_len = 16
    if twist: pass_offset += 10**14

def solve():
    rep, w = 1, bytearray(pass_seed.encode())
    if not w: die("error: empty seed")
    phase0len = min(pass_offset + pass_len, 4*10**7)
    while len(w) < phase0len:
        if 10**5 < rep: die("error: too many steps phase 0")
        if 10**8 < len(w): die("error: too long string phase 0")
        for k in reversed(range(rep - 1, rep - 1 + rep)):
            w.append(w[k])
        rep += 1
        if len(w) < 40:
            warn("state string %s: %s", rep, w.decode())
    sl = len(w)
    if not twist:
        password = w[pass_offset - 1 : pass_offset - 1 + pass_len].decode()
    else:
        warn("first phase done, state len = %s", sl)
        phase1len = max(0, pass_offset + pass_len - 2*10**7)
        while sl < phase1len:
            if 10**8 < rep: die("error: too many steps phase 1")
            sl += rep
            rep += 1
        warn("second phase done, state len = %s", sl)
        phase2len = pass_offset + pass_len - sl
        w2 = bytearray()
        while len(w2) < phase2len:
            if 10**8 < rep: die("error: too many steps phase 2")
            if 10**8 < len(w2): die("error: too long string phase 2")
            for k in reversed(range(rep - 1, rep - 1 + rep)):
                w2.append(w[k])
            rep += 1
        warn("third phase done, state len = %s", sl + len(w2))
        password = w2[pass_offset - 1 - sl : pass_offset - 1 + pass_len - sl].decode()
    warn("solution: %s", password)
solve()



