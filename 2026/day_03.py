DAY = "03"
TEST = False

filename = f"inputs/test_day_{DAY}.txt" if TEST else f"inputs/input_day_{DAY}.txt"

with open(filename, "r") as file1:
    lines = [line.rstrip("\n") for line in file1]


def part_one(lines):
  result = 0
  map = []
  for line in lines:
    print(line)
    map.append(line)
  max_x = len(map[0])
  max_y = len(map)
  print('max_x:', max_x)
  print('max_y:', max_y)
  for y, line in enumerate(map):
    #print('Y:', y)
    for x, char in enumerate(line):
      #print('  X:', x)
      for i in range(1, min(max_y-y, max_x-x)):
        if '#' == map[y][x] == map[y][x+i] == map[y+i][x] == map[y+i][x+i]:
          result += 1
          print('y:', y ,'x:', x, 'i:', i, map[y][x], map[y][x+i], map[y+i][x], map[y+i][x+i])
  return result


def part_two(lines):
  result = 0
  map = []
  for line in lines:
    print(line)
    map.append(line)
  max_x = len(map[0])
  max_y = len(map)
  print('max_x:', max_x)
  print('max_y:', max_y)
  for y, line in enumerate(map):
    for x, char in enumerate(line):
      for i in range(1, min(max_y - y, max_x - x)):
        for j in range(0, min(max_y-y-i-1, x)+1):
          if '#' == map[y][x] == map[y + j][x + i] == map[y + i][x - j] == map[y + i + j][x + i -j]:
            result += 1
            print('y:', y, 'x:', x, 'i:', i, 'j:', j, map[y][x], map[y + j][x + i], map[y + i][x - j], map[y + i + j][x + i -j])

  return result


print(f"Part one: {part_one(lines)}")
# Test == 30
print(f"Part two: {part_two(lines)}")
# Test == 196
