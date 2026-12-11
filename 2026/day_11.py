from pathlib import Path

DAY = "11"
TEST = False

INPUTS = Path(__file__).parent / "inputs"
filename = INPUTS / (f"test_day_{DAY}.txt" if TEST else f"input_day_{DAY}.txt")

with open(filename, "r") as file1:
    lines = [line.rstrip("\n") for line in file1]


def part_one(lines):
    result = 2026
    for line in lines:
        line = line.replace("acc", str(result))
        if "if" in line:
            _, _, x1, op1, x2, _, y1, op2, y2 = line.split(" ")
            if (op2 == "<" and int(y1) < int(y2)) or (op2 == ">" and int(y1) > int(y2)):
                if op1 == "-":
                    result = int(x1) - int(x2)
                if op1 == "+":
                    result = int(x1) + int(x2)
        else:
            _, _, x1, op1, x2 = line.split(" ")
            if op1 == "-":
                result = int(x1) - int(x2)
            if op1 == "+":
                result = int(x1) + int(x2)


    return result


def part_two(lines):
    return None


print(f"Part one: {part_one(lines)}")
print(f"Part two: {part_two(lines)}")
