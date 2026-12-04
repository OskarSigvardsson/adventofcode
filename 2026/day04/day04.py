barcodes = [line.strip() for line in open("../inputs/day04-real.txt")]

# how many colors in barcode at o, o+m, o+2m, etc.
def colors(barcode, o, m):
    return len(set(barcode[o::m]) - set(["?"]))

def count_works(barcode, c):
    return all(colors(barcode, i, c) <= 1 for i in range(c))

def min_count(barcode):
    return next(i for i in range(1, len(barcode)+1) if count_works(barcode, i))

part1 = sum(min_count(barcode) for barcode in barcodes)
part2 = min_count("".join(barcodes))

print(f"Part 1: {part1}")
print(f"Part 2: {part2}")
