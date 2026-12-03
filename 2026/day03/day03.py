from itertools import combinations

grid = [line.strip() for line in open("../inputs/day03-real.txt")]
trees = set()

for y,line in enumerate(grid):
    for x,c in enumerate(line):
        if c == '#': trees.add((x,y))

def part1():
    squares = 0

    for p1,p2 in combinations(trees, 2):
        x1,y1 = p1
        x2,y2 = p2

        if x1 == x2 or y1 == y2: continue
        # i thought we were counting rectangles first!
        if abs(x2 - x1) != abs(y2 - y1): continue

        if (x1,y2) in trees and (x2,y1) in trees:
            squares += 1

    return squares // 2

def part2():
    squares = set()

    def rotate(v):
        x,y = v
        return (-y,x)

    for p1,p2 in combinations(trees, 2):
        x1,y1 = p1
        x2,y2 = p2

        vx,vy = x2-x1,y2-y1

        vx,vy = rotate((vx,vy))
        x3,y3 = x2+vx,y2+vy
        p3 = x3,y3

        vx,vy = rotate((vx,vy))
        x4,y4 = x3+vx,y3+vy
        p4 = x4,y4

        if p3 not in trees or p4 not in trees: continue

        # i couldn't figure out how to fix double-counting, so just track the
        # ones we've seen with this dumb thing
        squares.add(tuple(sorted([p1,p2,p3,p4])))

    return len(squares)

print(part2())
