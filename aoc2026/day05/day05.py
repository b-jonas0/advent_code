#!python3
# https://adventofcode.com/2026/day/5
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

def btn_div3(x): return x//3
def btn_div2(x): return x//2
def btn_mul9(x): return x*9
def btn_mul6(x): return x*6
def btn_app3(x): return x*10+3
def btn_app6(x): return x*10+6
def btn_app9(x): return x*10+9
def btn_rep19(x): return int(str(x).replace("1","9"))
def btn_rep09(x): return int(str(x).replace("0","9"))
def btn_bksp(x): return x//10
def btn_oct(x): return int("%o"%x)

btnv_example = [btn_app9, btn_mul9, btn_div2, btn_rep19, btn_oct, btn_bksp]
btnv_live = [btn_div3, btn_mul9, btn_rep19, btn_mul6, btn_oct, btn_bksp, btn_app3, btn_rep09, btn_app6]
btnv = btnv_example if use_example else btnv_live

span1 = dict([(0, "")])
for press_count in range(99 if twist else 3):
    span0 = span1
    span1 = dict(span0)
    any_change = False
    for state0, desc0 in span0.items():
        for btn in btnv:
            state1 = btn(state0)
            if not isinstance(state1, int): die("error: not integer")
            if not 0 <= state1: die("error: negative")
            if 9999 < state1: state1 = state0
            if not state1 < 9999999: die("error: overflow")
            if state1 not in span1:
                desc1 = desc0 + "[" + btn.__name__.removeprefix("btn_") + "]"
                span1[state1] = desc1
                any_change = True
                if 0:
                    warn(" %6d: %s", state1, desc1)
    warn("press_count %d", press_count)
    if not any_change: break
if twist and any_change: die("error: infinite loop")

if 1:
    for state, desc in sorted(span1.items()):
        if state <= 4*60:
            warn(" %6d: %s", state, desc)
warn("count = %s", len(span1))
unreachv = []
for state in range(10000):
    if state not in span1:
        unreachv.append(state)
        if 16 < len(unreachv): break
warn("unreachv = %r", unreachv)
sums = sum(span1)
warn("sum = %s", sums)



