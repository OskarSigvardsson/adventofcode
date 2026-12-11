import re
from itertools import chain, islice

def parse(line):
    if m := re.match(r"acc = acc \+ (-?\d+)$", line):
        v1 = m.group(1)
        return ('+', int(v1))

    if m := re.match(r"acc = acc \+ (-?\d+) if acc ([<>]) (-?\d+)$", line):
        v1,ml,v2 = m.groups()
        assert(ml in '<>')
        return ('+', int(v1), ml, int(v2))

    if m := re.match(r"acc = (-?\d+) - acc$", line):
        v1 = m.group(1)
        return ('-', int(v1))

    if m := re.match(r"acc = (-?\d+) - acc if acc ([<>]) (-?\d+)$", line):
        v1,ml,v2 = m.groups()
        assert(ml in '<>')
        return ('-', int(v1), ml, int(v2))

    assert(false)

rules = [parse(line) for line in open("../inputs/day11-real.txt")]

def part1():
    acc = 2026

    for rule in rules:
        match rule:
            case ('+', v1): acc = acc + v1
            case ('+', v1, '<', v2): acc = acc + v1 if acc < v2 else acc
            case ('+', v1, '>', v2): acc = acc + v1 if acc > v2 else acc
            case ('-', v1): acc = v1 - acc
            case ('-', v1, '<', v2): acc = v1 - acc if acc < v2 else acc
            case ('-', v1, '>', v2): acc = v1 - acc if acc > v2 else acc

    return acc


def part2():
    # the idea here is to run the rules in reverse, to trace back what the
    # original values of acc could have been. in the cases where you have an
    # `if`, there are multiple paths to reach the same destination, so at each
    # step, we accumulate a list of possible values it could have been. 
    #
    # this works, but the number of possible values is ENORMOUS, far more than
    # could fit into main memory. the key, then, is to recognize that values
    # come in relatively few ranges: like if you have [1, 2, 3, 4, 5, 8, 9], you
    # can encode that as the range [(1,5),(8,9)]. the number of individual
    # numbers is on the order of 10^14, but the number of ranges is at most
    # around 100,000. 
    #
    # in order to keep the list small, we coalesce the list at the end of each
    # loop iteration, so that coalesce([(1,5),(5,9),(10,10),(12,12)]) becomes 
    # [(1,10),(12,12)]. 
    #
    # in order to make the logic easier, we also have a split function which can
    # split up a range in case the if statement is right in the middle of it. so
    # split((1,10), 5) = [(1,4),(5,5),(6,10)]. We split a range when we hit an
    # `if`, so that the same logic applies to each "subrange"
    #
    # one final note is that the `acc = V - acc` operation can put the range out
    # of order, so we have to be careful to keep it sorted

    def split(rng, at):
        a,b = sorted(rng)
        if a == b: return [(a,b)]
        if not (a <= at <= b): return [(a,b)]
        if at == a: return [(a,a),(a+1,b)]
        if at == b: return [(a,b-1),(b,b)]
        return [(a,at-1),(at,at),(at+1,b)]

    def coalesce(rngs):
        rngs.sort()
        nrs = [rngs[0]]

        for rng in islice(rngs, 1, len(rngs)):
            pa,pb = nrs[-1]
            ca,cb = rng

            if pb + 1 == ca:
                nrs[-1] = (pa,cb)
            else:
                nrs.append(rng)

        return nrs

    accs = [(2026, 2026)]
    naccs = []

    for i, rule in enumerate(reversed(rules)):
        naccs = []

        match rule:
            case ('+', v1): 
                naccs.extend((a - v1, b - v1) for (a,b) in accs)

            case ('+', v1, '<', v2): 
                for acc in chain.from_iterable(split(acc, v2) for acc in accs):
                    a,b = acc
                    if a >= v2: naccs.append(acc)

                    naccs.extend((pa,pb) for pa,pb in split((a - v1, b - v1), v2) if pb < v2)

            case ('+', v1, '>', v2):
                for acc in chain.from_iterable(split(acc, v2) for acc in accs):
                    a,b = acc
                    if b <= v2: naccs.append(acc)

                    naccs.extend((pa,pb) for pa,pb in split((a - v1, b - v1), v2) if pb > v2)

            case ('-', v1): 
                naccs.extend(tuple(sorted([v1 - a, v1 - b])) for (a,b) in accs)

            case ('-', v1, '<', v2): 
                for acc in chain.from_iterable(split(acc, v2) for acc in accs):
                    a,b = acc
                    if a >= v2: naccs.append(acc)

                    naccs.extend((pa,pb) for pa,pb in split((v1 - a, v1 - b), v2) if pb < v2)

            case ('-', v1, '>', v2):
                for acc in chain.from_iterable(split(acc, v2) for acc in accs):
                    a,b = acc
                    if b <= v2: naccs.append(acc)

                    naccs.extend((pa,pb) for pa,pb in split((v1 - a, v1 - b), v2) if pb > v2)

        accs = coalesce(naccs)

    return sum(b-a+1 for a,b in accs)

print(f"Part 1: {part1()}")
print(f"Part 2: {part2()}")
