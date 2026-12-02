colors = "roygbv"
locs = {c:i for i,c in enumerate(colors)}

def part1(inst):
    m = len(colors)
    p = 0

    for c in inst:
        # Thank you python for having a proper % operator
        d = (locs[c] - p % m) % m
        if d == 0: d = m
        p += d

    return p;

def part2(inst):
    sortkey = "rvbgyo"
    return part1(sorted(inst, key = lambda c: sortkey.index(c)))

input = next(open("../inputs/day02-real.txt")).strip()
print(part1(input))
print(part2(input))
