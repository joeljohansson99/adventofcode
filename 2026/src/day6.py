from collections import defaultdict
import os
import sys
import utils.aoc as aoc

def main():
    input = []
    
    with open(f'{os.path.dirname(os.path.realpath(__file__))}/../input/day6.txt') as f:
        for line in f.readlines():
            input.append(line.replace("\n",""))

    print("Part 1: " + str(part1(input)))
    print("Part 2: " + str(part2(input)))

def part1(input):
    cons = defaultdict(set)
    for line in input:
        [a, *bs] = [abs(b) for b in aoc.ints(line)]
        for b in bs:
            cons[b].add(a)
            cons[a].add(b)
    counts = dict()
    starts = cons.keys()
    for s in starts:
        count = 0
        current = set()
        done = set()
        current.add(s)
        while current:
            next = set()
            for a in current:
                if a in cons:
                    for b in cons[a]:
                        if b not in done:
                            next.add(b)
                            done.add(b)
            current = next
            count += 1
        counts[s] = count

    return min(counts.keys(), key=lambda x: counts[x])

def part2(input):
    cons = defaultdict(set)
    for line in input:
        [a, *bs] = [abs(b) for b in aoc.ints(line)]
        for b in bs:
            cons[b].add(a)
            cons[a].add(b)
    dists = defaultdict(dict)
    starts = cons.keys()
    for s in starts:
        steps = 1
        current = set()
        done = set()
        current.add(s)
        while current:
            next = set()
            for a in current:
                if a in cons:
                    for b in cons[a]:
                        if b not in done:
                            next.add(b)
                            done.add(b)
                            dists[s][b] = steps
            current = next
            steps += 1

    c1 = (47,30)
    c2 = (29,59)
    c3 = (56,35)
    edges = [c for (c,d) in cons.items() if len(d) == 2]
    possible = defaultdict(set)
    for e in edges:
        for x in range(100):
            for y in range(100):
                d1 = (abs(c1[0] - x) + abs(c1[1]-y))
                d2 = (abs(c2[0] - x) + abs(c2[1]-y))
                d3 = (abs(c3[0] - x) + abs(c3[1]-y))
                if d1 == dists[1][e] and d2 == dists[2][e] and d3 == dists[3][e]:
                    possible[e].add((x,y))

    epos = dict()
    for e in edges:
        for o in edges:
            if e != o:
                dist = dists[e][o]
                for p1 in possible[e]:
                    for p2 in possible[o]:
                        d = abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])
                        if d == dist and (p1[0]==p2[0] or p1[1] == p2[1]):
                            if e not in epos:
                                epos[e] = p1
                            if o not in epos:
                                epos[o] = p2

    possible = list()
    for x in range(100):
        for y in range(100):
            for (e, (ex,ey)) in epos.items():
                if dists[e][2026] != (abs(ex-x) + abs(ey-y)):
                    break
            else:
                return str(x) + "," + str(y)

if __name__ == "__main__":
    sys.exit(main())