from collections import defaultdict
import os
import sys
import utils.aoc as aoc
import z3

def main():
    input = []
    
    with open(f'{os.path.dirname(os.path.realpath(__file__))}/../input/day7.txt') as f:
        for line in f.readlines():
            input.append(line.replace("\n",""))

    print("Part 1: " + str(part1(input)))
    print("Part 2: " + str(part2(input)))

def part1(input):
    vars = dict()
    s = z3.Solver()
    for line in input:
        if "at" in line:
            var = z3.RealVector(line.split()[0], 2)
            vars[line.split()[0]] = var
        elif "from" in line:
            var1 = z3.RealVector(line.split()[0], 2)
            var2 = z3.RealVector(line.split()[-1], 2)
            vars[line.split()[0]] = var1
            vars[line.split()[-1]] = var2
        elif "between" in line:
            var1 = z3.RealVector(line.split()[0], 2)
            var2 = z3.RealVector(line.split()[-1], 2)
            var3 = z3.RealVector(line.split()[-3], 2)
            vars[line.split()[0]] = var1
            vars[line.split()[-1]] = var2
            vars[line.split()[-3]] = var3

    for line in input:
        if "at" in line:
            var = vars[line.split()[0]]
            (x,y) = tuple(aoc.ints(line))
            s.add(x == var[0])
            s.add(y == var[1])
        elif "from" in line:
            var = vars[line.split()[0]]
            other = vars[line.split()[-1]]
            (x,y) = tuple(aoc.ints(line))
            s.add((other[0] + x) == var[0])
            s.add((other[1] + y) == var[1])
        elif "between" in line:
            var = vars[line.split()[0]]
            o1 = vars[line.split()[-1]]
            o2 = vars[line.split()[-3]]
            s.add((o1[0]+o2[0]) == var[0]*2)
            s.add((o1[1]+o2[1]) == var[1]*2)

    s.check()
    m = s.model()
    return str(m[vars["SHOVEL"][0]])+","+str(m[vars["SHOVEL"][1]])

def part2(input):
    vars = dict()
    s = z3.Solver()
    for line in input:
        if "at" in line:
            var = z3.RealVector(line.split()[0], 2)
            vars[line.split()[0]] = var
        elif "from" in line:
            var1 = z3.RealVector(line.split()[0], 2)
            var2 = z3.RealVector(line.split()[-1], 2)
            vars[line.split()[0]] = var1
            vars[line.split()[-1]] = var2
        elif "between" in line:
            var1 = z3.RealVector(line.split()[0], 2)
            var2 = z3.RealVector(line.split()[-1], 2)
            var3 = z3.RealVector(line.split()[-3], 2)
            vars[line.split()[0]] = var1
            vars[line.split()[-1]] = var2
            vars[line.split()[-3]] = var3

    for line in input:
        if "at" in line:
            var = vars[line.split()[0]]
            (x,y) = tuple(aoc.ints(line))
            s.add(x == var[0])
            s.add(y == var[1])
        elif "from" in line:
            var = vars[line.split()[0]]
            other = vars[line.split()[-1]]
            (x,y) = tuple(aoc.ints(line))
            s.add((other[0] + x) == var[0])
            s.add((other[1] + y) == var[1])
        elif "between" in line:
            var = vars[line.split()[0]]
            o1 = vars[line.split()[-1]]
            o2 = vars[line.split()[-3]]
            s.add((o1[0]+o2[0]) == var[0]*2)
            s.add((o1[1]+o2[1]) == var[1]*2)

    s.check()
    m = s.model()
    return str(m[vars["X"][0]])+","+str(m[vars["X"][1]])

if __name__ == "__main__":
    sys.exit(main())