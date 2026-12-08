from collections import defaultdict
import os
import sys
import utils.aoc as aoc

def main():
    input = []
    
    with open(f'{os.path.dirname(os.path.realpath(__file__))}/../input/day8.txt') as f:
        for line in f.readlines():
            input.append(line.replace("\n",""))

    print("Part 1: " + str(part1(input)))
    print("Part 2: " + str(part2(input)))

def part1(input):
    passw = input[0].split()[1]
    [start] = aoc.ints(input[1])
    [length] = aoc.ints(input[2])
    i = 0
    while len(passw) < (start+length):
        passw = passw + passw[i:i+i+1][::-1]
        i += 1
    print(len(passw), i-1)
    return passw[start-1:start+length-1]

def part2(input):
    passw = input[0].split()[1]
    [start] = aoc.ints(input[1])
    [length] = aoc.ints(input[2])
    start += 100000000000000
    i=0
    while len(passw)+((i+1)*(i+2)//2) < (start+length):
        i += 1
    end = len(passw)+((i+1)*(i+2)//2)
    s = i+end-(start+length)+1
    e = i+end-(start+length)+length+1
    i = 0
    while len(passw) < s+10:
        passw = passw + passw[i:i+i+1][::-1]
        i += 1
    return passw[s:e][::-1]

if __name__ == "__main__":
    sys.exit(main())