from collections import defaultdict
import os
import sys
import utils.aoc as aoc

def main():
    input = []
    
    with open(f'{os.path.dirname(os.path.realpath(__file__))}/../input/day3.txt') as f:
        for line in f.readlines():
            input.append(line.replace("\n",""))

    print("Part 1: " + str(part1(input)))
    print("Part 2: " + str(part2(input)))

def part1(input):
    H = len(input)
    W = len(input[0])
    count = 0
    for r in range(H):
        for c in range(W):
            if input[r][c] == "#":
                for d in range(1,min(H-r, W-c)):
                    if input[r+d][c+d] == input[r][c+d] == input[r+d][c] == input[r][c]:
                        count += 1
    return count

def part2(input):
    H = len(input)
    W = len(input[0])
    blocks = list()
    count = 0
    for r in range(H):
        for c in range(W):
            if input[r][c] == "#":
                blocks.append((r,c))
    for i in range(len(blocks)):
        for j in range(i+1,len(blocks)):
            (r1,c1) = blocks[i]
            (r2,c2) = blocks[j]
            if r1 <= r2 and c1 < c2:
                dr = r2-r1
                dc = c2-c1
                topright = (r1,c1)
                topleft = (r2,c2)
                botleft = (r1+dc, c1-dr)
                botright = (r2+dc, c2-dr)
                if topright in blocks and topleft in blocks and botleft in blocks and botright in blocks:
                    count += 1

    return count

if __name__ == "__main__":
    sys.exit(main())