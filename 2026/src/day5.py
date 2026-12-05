from collections import defaultdict
import os
import sys
import utils.aoc as aoc
import re

def main():
    input = []
    
    with open(f'{os.path.dirname(os.path.realpath(__file__))}/../input/day5.txt') as f:
        for line in f.readlines():
            input.append(line.replace("\n",""))

    print("Part 1: " + str(part1(input)))
    print("Part 2: " + str(part2(input)))

def part1(input):
    buttons = list()
    for b in input[0].split(" "):
        if re.compile(r"\[\d\]").match(b):
            buttons.append((0, aoc.ints(b)[0]))
        elif re.compile(r"\[\*\d\]").match(b):
            buttons.append((1, aoc.ints(b)[0]))
        elif re.compile(r"\[\/\d\]").match(b):
            buttons.append((2, aoc.ints(b)[0]))
        elif re.compile(r"\[\d->\d\]").match(b):
            buttons.append((3, aoc.ints(b)))
        elif b == "[oct]": 
            buttons.append((4, "oct"))
        elif b == "[bksp]":
            buttons.append((5, "bksp"))
    buttons.append((6, ""))
    nums = set()
    nums.add(0)
    for _ in range(3):
        next = set()
        for button in buttons:
            for n in nums:
                [i, arg] = button
                if i == 0:
                    if n == 0:
                        next.add(arg)
                    else:
                        next.add(int(str(n)+str(arg)))
                if i == 1:
                    if n != 0:
                        next.add(n*arg)
                    else:
                        next.add(0)
                if i == 2:
                    if n != 0:
                        next.add(n//arg)
                    else:
                        next.add(0)
                if i == 3:
                    num = str(n).replace(str(arg[0]), str(arg[1]))
                    next.add(int(num))
                if i == 4:
                    next.add(int(oct(n)[2:]))
                if i == 5:
                    if n < 10:
                        next.add(0)
                    else:
                        next.add(int(str(n)[:-1]))
                if i == 6:
                    next.add(n)
        nums = next
    
    return sum(nums)

def part2(input):
    buttons = list()
    for b in input[0].split(" "):
        if re.compile(r"\[\d\]").match(b):
            buttons.append((0, aoc.ints(b)[0]))
        elif re.compile(r"\[\*\d\]").match(b):
            buttons.append((1, aoc.ints(b)[0]))
        elif re.compile(r"\[\/\d\]").match(b):
            buttons.append((2, aoc.ints(b)[0]))
        elif re.compile(r"\[\d->\d\]").match(b):
            buttons.append((3, aoc.ints(b)))
        elif b == "[oct]": 
            buttons.append((4, "oct"))
        elif b == "[bksp]":
            buttons.append((5, "bksp"))
    buttons.append((6, ""))
    nums = set()
    nums.add(0)
    while True:
        start = len(nums)
        next = set()
        for button in buttons:
            for n in nums:
                [i, arg] = button
                if i == 0:
                    if n == 0:
                        num = arg
                    else:
                        num = int(str(n)+str(arg))
                if i == 1:
                    if n != 0:
                        num = n*arg
                    else:
                        num = 0
                if i == 2:
                    if n != 0:
                        num = n//arg
                    else:
                        num = 0
                if i == 3:
                    num = int(str(n).replace(str(arg[0]), str(arg[1])))
                if i == 4:
                    num = int(oct(n)[2:])
                if i == 5:
                    if n < 10:
                        num = 0
                    else:
                        num = int(str(n)[:-1])
                if num not in nums and num < 10000:
                    next.add(num)
        nums = nums.union(next)
        if start == len(nums):
            break
    
    return sum(nums)

if __name__ == "__main__":
    sys.exit(main())