import re

from pathlib import Path

DAY = "07"
TEST = False

INPUTS = Path(__file__).parent / "inputs"
filename = INPUTS / (f"test_day_{DAY}.txt" if TEST else f"input_day_{DAY}.txt")

with open(filename, "r") as file1:
    lines = [line.rstrip("\n") for line in file1]


def part_one(lines):
    locations = {}
    rest = []
    for line in lines:
        if "X" in line:
            print(line)
            print("X MARKS THE SPOT")
        if "is at" in line:
            id, loc = line.split(" is at ")
            locations[id] = loc
        else:
            rest.append(line)

    def find_dist(locations, a, b):
        ax, ay = [int(x) for x in locations[a].split(",")]
        bx, by = [int(y) for y in locations[b].split(",")]
        return str(ax + ((bx - ax) // 2)) + ',' + str(ay + ((by - ay) // 2))

    nochange = 0
    while len(rest) > 0 and nochange < len(rest) + 2:
        if nochange > len(rest):
            print(rest)
            print(len(rest))
        c = rest.pop(0)
        if "is between" in c:
            d, a, b = re.split(r' is between | and ', c)
            if a in locations and b in locations:
                nochange = 0
                locations[d] = find_dist(locations, a, b)
                print(d, ': ', locations[d])
            elif d in locations and a in locations:
                nochange = 0
                ax, ay = [int(x) for x in locations[a].split(",")]
                dx, dy = [int(y) for y in locations[d].split(",")]
                locations[b] = str(dx + dx - ax) + ',' + str(dy + dy - ay)
            elif d in locations and b in locations:
                nochange = 0
                dx, dy = [int(x) for x in locations[d].split(",")]
                bx, by = [int(y) for y in locations[b].split(",")]
                locations[a] = str(dx + dx - bx) + ',' + str(dy + dy - by)
            else:
                rest.append(c)
                nochange += 1
        elif "from" in c:
            id, diff, a = re.split(r' is | from ', c)
            if a in locations:
                nochange = 0
                ax, ay = [int(x) for x in locations[a].split(",")]
                dx, dy = [int(y) for y in diff.split(",")]
                locations[id] = str(ax + dx) + ',' + str(ay + dy)
                print(id, ': ', locations[id])
            elif id in locations:
                nochange = 0
                idx, idy = [int(x) for x in locations[id].split(",")]
                dx, dy = [int(y) for y in diff.split(",")]
                locations[a] = str(idx - dx) + ',' + str(idy - dy)
                print(a, ': ', locations[a])
            else:
                rest.append(c)
                nochange += 1
        else:
            rest.append(c)
            nochange += 1

    return locations["X"]


# part two is based on tilmans (and slightly my) idea of using a system of equations, but the code is AI

AT = re.compile(r"^(\w+) is at (-?\d+),(-?\d+)$")
FROM = re.compile(r"^(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)$")
BETWEEN = re.compile(r"^(\w+) is between (\w+) and (\w+)$")

import sympy as sp

def part_two(lines):
    xs, ys = {}, {}  # point name -> sympy symbol, one per axis

    def x(p):
        return xs.setdefault(p, sp.Symbol(f"{p}_x"))

    def y(p):
        return ys.setdefault(p, sp.Symbol(f"{p}_y"))

    eqs_x, eqs_y = [], []
    for line in lines:
        if m := AT.match(line):
            p, a, b = m[1], int(m[2]), int(m[3])
            eqs_x.append(sp.Eq(x(p), a))
            eqs_y.append(sp.Eq(y(p), b))
        elif m := FROM.match(line):
            p, dx, dy, q = m[1], int(m[2]), int(m[3]), m[4]
            eqs_x.append(sp.Eq(x(p) - x(q), dx))
            eqs_y.append(sp.Eq(y(p) - y(q), dy))
        elif m := BETWEEN.match(line):
            p, q, r = m[1], m[2], m[3]
            eqs_x.append(sp.Eq(2 * x(p), x(q) + x(r)))
            eqs_y.append(sp.Eq(2 * y(p), y(q) + y(r)))
        else:
            raise ValueError(f"unparsed line: {line!r}")

    def solve_axis(eqs, symbols):
        order = list(symbols.values())
        solution = sp.linsolve(eqs, order)
        if not solution:
            raise ValueError("system is inconsistent")
        (values,) = solution  # one tuple; free variables appear as themselves
        return dict(zip(symbols, values))

    sol_x = solve_axis(eqs_x, xs)
    sol_y = solve_axis(eqs_y, ys)

    X_x, X_y = sol_x["X"], sol_y["X"]
    if X_x.free_symbols or X_y.free_symbols:
        return f"X is not uniquely determined: {X_x}, {X_y}"
    return f"{X_x},{X_y}"


print(f"Part one: {part_one(lines)}")
print(f"Part two: {part_two(lines)}")
