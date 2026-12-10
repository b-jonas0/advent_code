#!python3
# https://adventofcode.com/2026/day/6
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

def read_input():
    inputfname = "/home/ambrus/a/verseny/aoc/2026/day06/d06i" + ("1" if use_example else "0")
    global light_conn, side_length
    light_conn = dict()
    def add_conn(x1, y1):
        if x1 == y1: die("error: loop edge")
        if x1 not in light_conn: light_conn[x1] = dict()
        light_conn[x1][y1] = 1
    with open(inputfname) as inputf:
        for inputl in inputf:
            m = re.fullmatch(r"(\d+)-([\d,]+)\n?", inputl)
            if not m: die("error parse 0")
            x = int(m[1])
            for ys in m[2].split(","):
                y = int(ys)
                add_conn(x, y)
                add_conn(y, x)
    side_length = isqrt(len(light_conn)) - 1
    warn("read input, vertex_count, side_length = %s, %s;", len(light_conn), side_length)
    if (1 + side_length) ** 2 != len(light_conn): die("error: vertex count not square")
    if tuple(range(1, len(light_conn) + 1)) != tuple(sorted(light_conn)): 
        warn("irregular vertex set %r, %r", 
            set(light_conn) - set(range(1, len(light_conn) + 1)),
            set(range(1, len(light_conn) + 1)) - set(light_conn))
read_input()

def floyd():
    """Find all pairwise distances between lights as if this was a dense graph.  
    The min of max of this distance table is the light in the center.
    Runtime is cubic in the number of lights.  This was a stupid idea.  
    It did run to completion and give me the correct answer for the first star,
    but I hated it so much that I was halfway into writing a different solution
    by the time it completed. """

    light_vertexv = tuple(sorted(light_conn))
    distancem = dict()
    for x in light_vertexv:
        distancem[x] = dict()
        for y in light_vertexv:
            distancem[x][y] = 0 if x == y else 1 if y in light_conn[x] else inf
    warn("info: floyd main loop start")
    for ycnt, y in enumerate(light_vertexv):
        for x in light_vertexv:
            for z in light_vertexv:
                dp = distancem[x][z]
                du = distancem[x][y] + distancem[y][z]
                if du < dp:
                    distancem[x][z] = du
        if 0 == (ycnt + 1) % 10:
            warn("info: floyd main loop %s", ycnt)
    warn("info: floyd main loop done")
    bestdistance, bestx = inf, None
    for x in light_vertexv:
        maxdistance = max(distancem[x].values())
        if 0:
            warn("maxdist[%4s] = %4s", x, maxdistance)
        if maxdistance < bestdistance:
            bestdistance, bestx = maxdistance, x
    warn("bestx, bestdistance = %s, %s", bestx, bestdistance)
0 and floyd()

def find_corner():
    global light_cornerv
    light_cornerv = []
    for x in sorted(light_conn):
        d = len(light_conn[x])
        if 3 == d or 4 == d: 1
        elif 2 == d: light_cornerv.append(x)
        else: die("error degree %s %s", x, d)
    warn("info: corners = %r", light_cornerv)
    if 4 != len(light_cornerv): die("error corner count")
find_corner()

def dijkstra(x):
    """Find distances of each point from just the corners.
    A saner solution than the Floyd nonsense, and solves both stars, 
    but I'm still not satisfied and should write an even better solution. """
    dx = dict([(x, 0)])
    yq = [(x, 0)]
    pq = 0
    cnt = 0
    while pq < len(yq):
        y, dxy = yq[pq]
        for z in light_conn[y]:
            if z not in dx:
                dxz = dxy + 1
                yq.append((z, dxz))
                dx[z] = dxz
        pq += 1
        cnt += 1
        if len(light_conn) + 4 < cnt: die("infinite loop %s %s %s %s %s", len(light_conn), len(dx), len(yq), pq, cnt)
    if sorted(light_conn) != sorted(dx): die("error: did not reach all %r %r", sorted(light_conn), sorted(dx))
    return dx

def solve_corner_distances():
    dcv = []
    for c in light_cornerv:
        dc = dijkstra(c)
        dcv.append(dc)
    warn("info: done dijkstra corners")
    for x in sorted(light_conn):
        dcx = [dc[x] for dc in dcv]
        if all(d == dcx[0] for d in dcx):
            warn("center %s", x)
    cdv, cddv = dict(), dict()
    for x in sorted(light_conn):
        cdv[x] = [dc[x] for dc in dcv]
        cddv[x] = tuple(itertools.chain.from_iterable([cdv[x][u] - cdv[x][v] for v in range(u)] for u in range(4)))

    if use_example:
        knowncoord = dict([(1, (11, 20)), (2, (10, 22)), (3, (12, 20)),])
        goal = 7
    else:
        knowncoord = dict([(1, (47, 30)), (2, (29, 59)), (3, (56, 35)),])
        goal = 2026
    knowncoordk = sorted(knowncoord)
    cdcv = dict()
    for x, coordx in knowncoord.items():
        warn("known %4s (%4s %4s) (%s)", x, coordx[0], coordx[1], " ".join("%4s" % d for d in cddv[x]))
    cdcv = [[] for _c in range(2*6*2)]
    for x in knowncoordk:
        if 0: warn("dbg %s %s %s", x, coordx, cddv[x])
        uu = 0
        for dir in range(2):
            for dd in cddv[x]:
                for sgn in [1, -1]:
                    c = dd + 2 * sgn * knowncoord[x][dir]
                    cdcv[uu].append(c)
                    uu += 1
    bestuu = [None] * 2
    for uu, cdc in enumerate(cdcv):
        warn("cdc[%2s] = %s;", uu, " ".join("%5d" % c for c in cdc))
        if all(cdc[0] == c for c in cdc):
            bestuu[uu // (2*6)] = uu
    warn("bestuu = %r", bestuu)
    for x in list(knowncoordk) + [goal]:
        coordx = []
        for dir in range(2):
            uu = bestuu[dir]
            cdd_u, sgn_u = divmod(uu % 12, 2)
            if not 0 <= cdd_u < 6: die("error cdd_u overflow")
            sgn = [1, -1][sgn_u]
            dd = cddv[x][cdd_u]
            coord2 = (cdcv[uu][0] - dd) * sgn
            if 0 != coord2 % 2: warn("error: odd coord2")
            coord = coord2 // 2
            coordx.append(coord)
        if x in knowncoord:
            warn("known_coord %4s: %4s %4s", x, knowncoord[x][0], knowncoord[x][1])
        warn("back_coord  %4s: %4s %4s", x, coordx[0], coordx[1])
        

solve_corner_distances()




