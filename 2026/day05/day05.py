import re

def op(button):
    if m := re.match(r"\[(\d)\]", button): 
        b = int(m.group(1))
        return lambda n: n*10 + b if n != 0 else b

    if m := re.match(r"\[\*(\d)\]", button):
        b = int(m.group(1))
        return lambda n: n * b

    if m := re.match(r"\[/(\d)\]", button):
        b = int(m.group(1))
        return lambda n: n // b

    if m := re.match(r"\[(\d)->(\d)\]", button):
        a,b = m.groups()
        return lambda n: int(str(n).replace(a,b))

    if button == "[oct]":
        return lambda n: int(f"{n:o}")

    if button == "[bksp]":
        return lambda n: int(str(n)[:-1]) if n >= 10 else 0

buttons = [op(b) for b in 
           open("../inputs/day05-real.txt")
           .read().strip().split(" ")]

def part1(): 
    visited = set()
    q = [(0,0)]

    while len(q) > 0:
        steps,val = q.pop()

        visited.add(val)

        if steps < 3:
            q.extend((steps+1,b(val)) for b in buttons)

    return sum(visited)

def part2(): 
    visited = set()
    q = [0]

    while len(q) > 0:
        val = q.pop()

        if val >= 10000: continue
        if val in visited: continue

        visited.add(val)
        q.extend(b(val) for b in buttons)

    return sum(visited)

print(f"Part 1: {part1()}")
print(f"Part 2: {part2()}")
