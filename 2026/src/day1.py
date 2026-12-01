from collections import defaultdict
import os
import sys
import utils.aoc as aoc

def main():
    input = []
    
    with open(f'{os.path.dirname(os.path.realpath(__file__))}/../input/day1.txt') as f:
        for line in f.readlines():
            input.append(line.replace("\n",""))

    print("Part 1: " + str(part1(input)))
    print("Part 2: " + str(part2(input)))

def part1(input):
    ids = defaultdict(int)
    for line in input:
        [id] = aoc.ints(line)
        ids[id] += 1
    [a,b,c] = sorted(ids.keys(), key=lambda x: ids[x], reverse=True)[:3]
    return a*b*c

def part2(input):
    ids = defaultdict(int)
    for line in input:
        [id] = aoc.ints(line)
        ids[id] += 1
    [a,b,c] = sorted(ids.keys(), key=lambda x: ids[x])[:3]
    return a*b*c

if __name__ == "__main__":
    sys.exit(main())