DAY = "02"
TEST = False

filename = f"inputs/test_day_{DAY}.txt" if TEST else f"inputs/input_day_{DAY}.txt"

with open(filename, "r") as file1:
    lines = [line.rstrip("\n") for line in file1]


def part_one(lines):
    waypoints = "roygbvroygbv"
    result = 0
    for line in lines:
      position = 0
      for char in line:
        old_res = result
        i = waypoints.find(char)
        if i==position:
          result += 6
        elif i < position:
          result += (i + 6) - position
        else:
          result += i - position
        position = i if i < 5 else i-6
        print(result-old_res)
      print("line result: " + str(result))
      result = 0
    return result


def part_two(lines):
  result = 0
  for line in lines:
    # sort line
    prog = ''.join(sorted(line))

    # count best order
    set1 = set(prog)
    # r, v, b, g, o
    result += 6 + 5 + 5 + 5 + 4

    # count reappearances
    for i in set1:
      result += (prog.count(i) - 1) * 6

  return result


print(f"Part one: {part_one(lines)}")
print(f"Part two: {part_two(lines)}")
