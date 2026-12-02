from collections import defaultdict
import os
import sys
import utils.aoc as aoc

def main():
    input = []
    
    with open(f'{os.path.dirname(os.path.realpath(__file__))}/../input/day2.txt') as f:
        for line in f.readlines():
            input.append(line.replace("\n",""))

    print("Part 1: " + str(part1(input)))
    print("Part 2: " + str(part2(input)))

jumps = "roygbv"

def part1(input):
    inst = input[0]
    steps = 0
    pos = 0
    for i in inst:
        step = 0
        while jumps[pos] != i:
            step += 1
            pos += 1
            if pos >= len(jumps):
                pos %= len(jumps)
        step = 6 if step == 0 else step
        steps += step
    return steps

def part2(input):
    inst = list(input[0])
    inst = sorted(inst, key=lambda x: (6 if jumps.index(x) == 0 else jumps.index(x)), reverse=True)

    steps = 0
    pos = 0
    for i in inst:
        step = 0
        while jumps[pos] != i:
            step += 1
            pos += 1
            if pos >= len(jumps):
                pos %= len(jumps)
        step = 6 if step == 0 else step
        steps += step
    return steps

if __name__ == "__main__":
    sys.exit(main())