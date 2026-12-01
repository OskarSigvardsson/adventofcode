from collections import Counter
from math import prod

counts = sorted((v,k) for k,v in Counter(map(int,open("../inputs/day01-real.txt"))).items())
ids = [k for _,k in counts]

print(prod(ids[-3:]))
print(prod(ids[:3]))
