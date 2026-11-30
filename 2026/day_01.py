DAY = "01"
TEST = True

filename = f"inputs/test_day_{DAY}.txt" if TEST else f"inputs/input_day_{DAY}.txt"

with open(filename, "r") as file1:
    lines = [line.rstrip("\n") for line in file1]


def part_one(lines):
    result = 0
    for line in lines:
        pass
    return result


def part_two(lines):
    result = 0
    for line in lines:
        pass
    return result


print(f"Part one: {part_one(lines)}")
print(f"Part two: {part_two(lines)}")
