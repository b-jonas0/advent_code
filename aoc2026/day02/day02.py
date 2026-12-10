#!python3
# https://adventofcode.com/2026/day/2
import re
twist = 1
def die(pat, *pla):
    msg = pat % pla
    raise RuntimeError(msg)
inputs = open("/home/ambrus/a/verseny/aoc/2026/day02/d02i0").read()
rainbow = "roygbv"
inputs = [c for c in inputs if not re.fullmatch("\\s", c)]
def colorkey(c):
    ci = rainbow.index(c)
    return 6 - ci if ci else 0
if twist:
    inputm = sorted(inputs, key = colorkey)
else:
    inputm = inputs
print("twist=%s" % (0 + bool(twist),))
print("inputm=(%s)" % ("".join(inputm),))
pos = 0
for c in inputm:
    if re.fullmatch("\\s", c): 1
    elif c in rainbow:
        ci = rainbow.index(c)
        pos += 1
        while ci != pos % 6: pos += 1
    else: die("invalid color")
print("pos=%s;" % (pos,))
        

