#!python3
# https://adventofcode.com/2026/day/7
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

use_example = 0
warn("use_example = %s", use_example)
inputfname = "/home/ambrus/a/verseny/aoc/2026/day07/d07i" + ("1" if use_example else "0")
outputfname = "/home/ambrus/a/verseny/aoc/2026/day07/d07mat.mf"

line_re = re.compile(
    r"([A-Z]{1,9}) is "
    r"(?:(?:at )?([-+]?[0-9]{1,6}),([-+]?[0-9]{1,6})(?: from ([A-Z]{1,9}))?|"
    r"between ([A-Z]{1,9}) and ([A-Z]{1,9}))\n?")
def read_input():
    global stmt_v, xref_d
    stmt_v = []
    with open(inputfname) as inputf:
        for inputl in inputf:
            inputm = re.fullmatch(line_re, inputl)
            if not inputm: die("parse line %r", inputl)
            stmt_v.append((inputm[1], inputm[4] or inputm[5], inputm[6], 
                int(inputm[2]) if None != inputm[2] else None, int(inputm[3]) if None != inputm[3] else None))
    warn("info: read %d statements", len(stmt_v))
    xref_d = dict()
    for stmt in stmt_v:
        ref = [stmt[0], stmt[1]]
        if None != stmt[2]: ref.append(stmt[2])
        for p in ref:
            if p not in xref_d: xref_d[p] = []
            xref_d[p].append(stmt)
    warn("info: count of points is %d", len(xref_d))
read_input()

def save_coord(p, x, y, stmt):
    if p in coord_d:
        if (x, y) != coord_d[stmt[0]]: 
            die("error: conflicting statement %r %r %r", stmt, (x, y), coord_d[p])
    else:
        coord_d[p] = (x, y)
        ready_v.append(p)
        if 0 or use_example: 
            warn("debug: found %s at %s,%s using %r", p, x, y, stmt)
        if "SHOVEL" == p or "X" == p:
            warn("solution: %s at %s,%s", p, x, y)
def solve_simple():
    """ This solves the first star.  
    The rules marked with use_backwards_inference are not necessary,
    but I mistakenly thought that they were when I implemented this.
    For the second star even that is not enough.
    """
    use_backwards_inference = False
    global coord_d, ready_v
    coord_d, ready_v, ready_pos = dict(), [None], 0
    while ready_pos < len(ready_v):
        pt = ready_v[ready_pos]
        for stmt in xref_d[pt]:
            p0, p1, p2, sx, sy = stmt
            if not isinstance(p0, str): die("error: invalid statement first point %r", stmt)
            if None == p2:
                if not (isinstance(sx, int) and isinstance(sy, int)): 
                    die("error: invalid statement numbers %r", stmt)
                if None == p1: # p0 is at sx,sy
                    save_coord(p0, sx, sy, stmt)
                else: # p0 is sx,sy from p1
                    if not isinstance(p1, str): die("error: invalid statement from second point %r", stmt)
                    if p1 in coord_d:
                        save_coord(p0, coord_d[p1][0] + sx, coord_d[p1][1] + sy, stmt)
                    elif use_backwards_inference and p0 in coord_d:
                        save_coord(p1, coord_d[p0][0] - sx, coord_d[p0][1] - sy, stmt)
            else: # p0 is between p1 and p2
                if not (None == sx and None == sy): die("error: invalid statement between %r", stmt)
                if not isinstance(p1, str): die("error: invalid statement between second point %r", stmt)
                if not isinstance(p2, str): die("error: invalid statement between third point %r", stmt)
                if p1 in coord_d and p2 in coord_d:
                    xb, yb = coord_d[p1][0] + coord_d[p2][0], coord_d[p1][1] + coord_d[p2][1]
                    if 0 != xb % 2 or 0 != yb % 2: die("error: non-integer midpoint %r %r %r", stmt, coord_d[p1], coord_d[p2])
                    save_coord(p0, xb // 2, yb // 2, stmt)
                elif use_backwards_inference and p0 in coord_d and p1 in coord_d:
                    save_coord(p2, coord_d[p0][0] * 2 - coord_d[p1][0], coord_d[p0][1] * 2 - coord_d[p1][1], stmt)
                elif use_backwards_inference and p0 in coord_d and p2 in coord_d:
                    save_coord(p1, coord_d[p0][0] * 2 - coord_d[p2][0], coord_d[p0][1] * 2 - coord_d[p2][1], stmt)
        ready_pos += 1
    warn("info: done simple solve %s %s", len(ready_v), len(coord_d))
solve_simple()

def solve_full():
    """ This solves both stars.  
    It just encodes the clues in an underdetermined system of linear equations,
    then solves that system with numpy.linalg .
    The system is sparse, but here we're using a dense solver. 
    We get away with that because the input is small enough.
    """
    special_var_v = ["SHOVEL", "X"]
    index_point = dict()
    index_count = 2
    for pt in itertools.chain(special_var_v, xref_d):
        if pt not in index_point and pt in xref_d and None != pt:
            index_point[pt] = index_count
            index_count += 1
    warn("info: listed variables %s %r", len(index_point), list(itertools.islice(index_point, 20)))
    dense_a = np.zeros((len(stmt_v), index_count), dtype = np.complex128)
    dense_b = np.zeros((len(stmt_v),), dtype = np.complex128)
    for r, stmt in enumerate(stmt_v):
        p0, p1, p2, sx, sy = stmt
        if not isinstance(p0, str): die("error: invalid first point %r", stmt)
        if not (None == p1 or isinstance(p1, str)): die("error: invalid second point %r", stmt)
        if not (None == p2 or isinstance(p2, str)): die("error: invalid rule point %r", stmt)
        p0c = index_point[p0]
        dense_a[r, p0c] = 1
        p1c = index_point[p1] if None != p1 else None
        if None == p2:
            if None != p1:
                dense_a[r, p1c] = -1
        else:
            if None == p1: die("error: third without second point %r", stmt)
            p2c = index_point[p2]
            dense_a[r, p1c] = -1/2
            dense_a[r, p2c] = -1/2
        if not (None == sx and None == sy):
            if not (isinstance(sx, int) and isinstance(sy, int)): die("error: invalid offset number %r", stmt)
            sz = sx + sy * 1j
            dense_b[r,] = sz
    warn("info: created matrices %r %r", dense_a.shape, dense_b.shape)
    dense_x, _residual, _rank, _singval = np.linalg.lstsq(dense_a, dense_b)
    warn("info: solved equation %r", dense_x.shape)
    if dense_a.size < 299:
        warn("info: A = \n%r", dense_a)
        warn("info: B = %r", dense_b)
        warn("info: X = %r", dense_x)
    for pt in special_var_v:
        if pt in index_point:
            index = index_point[pt]
            px = dense_x[index,]
            warn("info: full solve %s: %s = %s,%s %s", index, pt, round(px.real), round(px.imag), px)
solve_full()





