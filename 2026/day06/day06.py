from math import sqrt
from collections import defaultdict, deque

def parse(filename):
    wires = defaultdict(set)

    for line in [line.strip() for line in open(filename)]:
        l, rs = line.split("-")
        for r in rs.split(","):
            l,r = int(l),int(r)
            wires[l].add(r)
            wires[r].add(l)

    return wires

def part1(filename):
    wires = parse(filename)
    corners = [k for k,v in wires.items() if len(v) == 2]
    size = int(sqrt(len(wires)))

    assert(size * size == len(wires))

    grid = [[None for _ in range(size)] for _ in range(size)]


    # fix the top left corners and neighbors. the choice of corner and
    # neighbors is "arbitrary" in the sense that making different choices gives
    # you flips and rotations
    grid[0][0] = corners[0]
    grid[0][1] = sorted(wires[corners[0]])[0]
    grid[1][0] = sorted(wires[corners[0]])[1]

    # functions to fill in a blank. you never have to guess here, there's always
    # one grid spot with len(candidates) == 1 after fixing the top left corner.
    # Search proceeds from top left to bottom right
    def find(x,y):
        if x == 0: return find_left(x,y)
        if y == 0: return find_top(x,y)
        return find_mid(x,y)

    def find_mid(x,y):
        if grid[y][x-1] is None: return None
        if grid[y-1][x] is None: return None

        # the intersection of the grid spot above and to the left, minus the
        # grid spot diagonally up and left
        candidates = [v for v in wires[grid[y][x-1]] 
                      if v in wires[grid[y-1][x]] 
                          and v != grid[y-1][x-1]]

        return candidates[0]
    
    def find_left(x,y):
        candidates = wires[grid[y-1][x]] - set([grid[y-2][x], grid[y-1][x+1]])
        return list(candidates)[0]

    def find_top(x,y):
        candidates = wires[grid[y][x-1]] - set([grid[y][x-2], grid[y+1][x-1]])
        return list(candidates)[0]

    queue = deque([(1,1), (2,0), (0,2)])

    while len(queue) > 0:
        x,y = queue.popleft()

        if x >= size or y >= size: continue
        if grid[y][x] != None: continue

        guess = find(x,y)

        if guess is None: 
            # if guess is None, means that there is more than one possibility.
            # lets wait with this one for more information
            queue.append((x,y))
            continue

        grid[y][x] = guess

        queue.append((x+1,y))
        queue.append((x,y+1))

    return grid[size//2][size//2]

print(part1("../inputs/day06-real.txt"))
