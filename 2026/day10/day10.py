import heapq

from math import prod
from collections import deque
from itertools import product

file = "../inputs/day10-real.txt"

grids = [grid.strip().split("\n") for grid in open(file).read().split("\n\n")]

ds = [(0,-1),(0,1),(-1,0),(1,0)]

def get_targets(grid, c):
    w = len(grid[0])
    h = len(grid)
    return sorted((x,y) for (x,y) in product(range(w), range(h)) if grid[y][x] == c)

def part1():
    def solve_one(grid, start):
        queue = deque([(0, start)])
        searched = set()

        while True:
            steps, curr = queue.popleft()

            if curr in searched: continue
            searched.add(curr)

            x,y = curr
            c = grid[y][x]

            if c == 'S': return steps

            for dx,dy in ds:
                if grid[y+dy][x+dx] in '.S':
                    queue.append((steps+1, (x+dx,y+dy)))

    def solve(grid):
        return sum(solve_one(grid, robot) for robot in get_targets(grid, "@"))

    return prod(solve(grid) for grid in grids)

def part2():
    def solve(grid):
        robots = get_targets(grid, "@")
        shelters = get_targets(grid, "S")
        
        def get_dists():
            dists = [list(line) for line in grid]
            queue = deque([(0, shelter) for shelter in shelters])

            while len(queue) > 0:
                steps, p = queue.popleft()
                x,y = p

                if dists[y][x] not in ['S', '.', '@']: continue

                dists[y][x] = steps

                for dx,dy in ds:
                    queue.append((steps+1, (x+dx,y+dy)))

            return dists

        dists = get_dists()

        def heuristic(robots):
            return max(dists[y][x] for x,y in robots)

        searched = set([])
        heap = [(heuristic(robots), 0, tuple(robots))]

        while True:
            h, steps, curr = heapq.heappop(heap)

            if curr in searched: continue
            if all(robot in shelters for robot in curr): return steps

            searched.add(curr)

            for dx,dy in ds:
                newbots = tuple((x+dx,y+dy) if grid[y+dy][x+dx] != "#" else (x,y) for x,y in curr)
                heapq.heappush(heap, (steps+1 + heuristic(newbots), steps+1, newbots))

    return prod(solve(grid) for grid in grids)

print(f"Part 1: {part1()}")
print(f"Part 2: {part2()}")
