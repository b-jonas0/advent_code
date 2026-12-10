#!python3
# https://adventofcode.com/2026/day/9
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

twist = 0
use_example = int(sys.argv[1]) if 2 == len(sys.argv) else 1

def read_input():
    global board_mm, board_ht, board_wd
    if use_example not in range(4): die("error: invalid value for use_example")
    warn("twist, use_example = %s, %s", twist, use_example)
    inputfname = "/home/ambrus/a/verseny/aoc/2026/day09/d09i" + ("%d" % use_example)
    board_mm_raw = open(inputfname).readlines()
    board_mm = [bytearray(ml.rstrip().encode()) for ml in board_mm_raw]
    board_ht, board_wd = len(board_mm), len(board_mm[0])
    if 999 < board_ht or 999 < board_wd: die("error: board too big")
    for ml in board_mm:
        if not re.fullmatch(br"[-|F7LJ.#]+", ml): die("error: invalid char in line %r", ml)
        if board_wd != len(ml): die("error: lines not same length")
    warn("info: read board, size %s %s", board_ht, board_wd)
read_input()

neighbor_rule = (
    (-1, 0, 1, b"|F7", b"-LJ#"),
    (0, -1, 2, b"-FL", b"|7J#"),
    (0, +1, 4, b"-7J", b"|FL#"),
    (+1, 0, 8, b"|LJ", b"-F7#"),)
create_rule = dict([
    (1|8, b"|"[0]), (2|4, b"-"[0]),
    (1|2, b"J"[0]), (1|4, b"L"[0]), (2|8, b"7"[0]), (4|8, b"F"[0]),])
def check_cell(r, c):
    if 0 <= r < board_ht and 0 <= c < board_wd and b"."[0] == board_mm[r][c]:
        mask_on, mask_off = 0, 0
        for dr, dc, dir_mask, mp_on, mp_off in neighbor_rule:
            nr, nc = r + dr, c + dc
            if 0 <= nr < board_ht and 0 <= nc < board_wd:
                nm = board_mm[nr][nc]
                if b"."[0] == nm:
                    1
                elif nm in mp_on:
                    mask_on |= dir_mask
                elif nm in mp_off:
                    mask_off |= dir_mask
                else:
                    die("error: invalid symbol a neighbor")
            else:
                mask_off |= dir_mask
        if not (0 <= mask_on < 0x10 and 0 <= mask_off < 0x10): die("error: invalid edge mask")
        if mask_on & mask_off: die("error: conflicting edge mask")
        if 3 <= mask_off.bit_count(): die("error: inconsistent edges, three disconnected at %s %s", r, c)
        if 3 <= mask_on.bit_count(): die("error: inconsistent edges, three connected at %s %s", r, c)
        m = None
        if 2 <= mask_on.bit_count():
            m = create_rule[mask_on]
        elif 2 <= mask_off.bit_count():
            m = create_rule[0xF & ~mask_off]
        if None != m:
            board_mm[r][c] = m
            changed_v.append((r, c))

def prepare_pretty():
    tpv = [
        (b"|"[0], 0xB3), (b"-"[0], 0xC4), (b"J"[0], 0xD9), (b"L"[0], 0xC0), (b"7"[0], 0xBF), (b"F"[0], 0xDA),
        (b"."[0], 0xFA), (b"#"[0], 0xB0),]
    global pretty_translate
    pretty_translate = bytes.maketrans(bytes(tp[0] for tp in tpv), bytes(tp[1] for tp in tpv))
prepare_pretty()
def print_board():
    for r, ml in enumerate(board_mm):
        print("b %3d %s" % (r, ml.translate(pretty_translate).decode("cp437")))
    sys.stdout.flush()

def solve_fill():
    global changed_v, changed_pos
    changed_v, changed_pos = [], 0
    for r in range(board_ht):
        for c in range(board_wd):
            check_cell(r, c)
    while changed_pos < len(changed_v):
        r, c = changed_v[changed_pos]
        check_cell(r - 1, c)
        check_cell(r, c - 1)
        check_cell(r, c + 1)
        check_cell(r + 1, c)
        changed_pos += 1
        if board_ht * board_wd < len(changed_v): die("error: too many changes")
    if 1 or board_ht < 22 and board_wd < 60: print_board()
solve_fill()

base_cost_mark = dict([
    (b"|"[0], 2), (b"-"[0], 3), (b"F"[0], 5), (b"7"[0], 7), (b"L"[0], 11), (b"J"[0], 13),
    (b"#"[0], 0), (b"."[0], 0),])
def compute_digest():
    digest = 0
    for r in range(board_ht):
        for c in range(board_wd):
            m = board_mm[r][c]
            cost = base_cost_mark[m] * (1 + r + c * 1000)
            digest += cost
    warn("digest: %d", digest)
compute_digest()





