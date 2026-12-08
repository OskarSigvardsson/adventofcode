lines = list(open("../inputs/day08-real.txt"))

seed = lines[0].split(":")[1].strip()
start = int(lines[1].split(":")[1].strip())
length = int(lines[2].split(":")[1].strip())

def part1():
    s = list(seed)
    step = 0

    while len(s) < start + length:
        s.extend(reversed(s[step:step+step+1]))
        step += 1

    return "".join(s[start-1:start-1+length])

def part2():
    ns = start + 100000000000000
    offsets = []
    a = 0
    b = len(seed)

    # much better to do this with math and triangular numbers, but i can't be
    # arsed to do the algebra. lets use some RAM and burn some CPU instead
    while b < ns + length:
        offsets.append(b)
        a += 1
        b += a

    offsets.append(b)

    def offset(n):
        i = 0
        # this O(n) shit is embarassing. if you can't be arsed to do the
        # algebra, at least do a fuckin' binary search. but NOOOOOO
        while not (offsets[i] <= n < offsets[i+1]):
            i+=1
        return i

    def index(n):
        if n < len(seed): return seed[n]

        i = offset(n)
        l = offsets[i+1] - offsets[i]
        return index(i + l - (n - offsets[i] + 1))

    return ''.join(index(n) for n in range(ns-1, ns-1 + length))


print(part1())
print(part2())
