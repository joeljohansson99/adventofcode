from collections import defaultdict
import os
import sys
import utils.aoc as aoc

def main():
    input = []
    
    with open(f'{os.path.dirname(os.path.realpath(__file__))}/../input/day4.txt') as f:
        for line in f.readlines():
            input.append(line.replace("\n",""))

    print("Part 1: " + str(part1(input)))
    print("Part 2: " + str(part2(input)))

def part1(input):
    count = 0
    for line in input:
        for i in range(1, len(line)+1):
            charAt = defaultdict(set)
            for k in range(len(line)):
                if line[k] != "?":
                    charAt[k%i].add(line[k])
            if all([len(cs) <= 1 for cs in charAt.values()]):
                count += i
                break
    return count

def part2(input):
    line = "".join(input)
    for i in range(1, len(line)):
        charAt = defaultdict(set)
        for k in range(len(line)):
            if line[k] != "?":
                charAt[k%i].add(line[k])
        if all([len(cs) <= 1 for cs in charAt.values()]):
            return i

if __name__ == "__main__":
    sys.exit(main())