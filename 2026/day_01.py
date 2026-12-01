DAY = "01"
TEST = False

filename = f"inputs/test_day_{DAY}.txt" if TEST else f"inputs/input_day_{DAY}.txt"

with open(filename, "r") as file1:
    lines = [line.rstrip("\n") for line in file1]


def part_one(lines):
    result = [0] * 999
    for line in lines:
        result[int(line)] += 1
    r_sorted = [b[0] for b in sorted(enumerate(result),key=lambda i:i[1], reverse=True)]
    return r_sorted[0] * r_sorted[1] * r_sorted[2]


def part_two(lines):
  result = [0] * 999
  for line in lines:
    result[int(line)] += 1
  r_sorted = [b[0] for b in sorted(enumerate(result), key=lambda i: i[1])]
  counter = []
  for x in sorted(enumerate(result), key=lambda i: i[1]):
    if x[1] == 0:
      continue
    else:
      if len(counter) >= 3:
        break
      counter.append(x[0])
  return counter[0] * counter[1] * counter[2]


print(f"Part one: {part_one(lines)}")
print(f"Part two: {part_two(lines)}")
