from operator import indexOf

DAY = "06"
TEST = False

filename = f"inputs/test_day_{DAY}.txt" if TEST else f"inputs/input_day_{DAY}.txt"

with open(filename, "r") as file1:
    lines = [line.rstrip("\n") for line in file1]


def part_one(lines):
  result = 0
  setl = set()
  for line in lines:
    print(line)
    x, y = line.split("-")
    setl.add(int(x))
    for j in y.split(","):
      setl.add(int(j))

  grid = {new: set() for new in setl}
  for line in lines:
    x, y = line.split("-")
    for j in y.split(","):
      grid[int(x)].add(int(j))
      grid[int(j)].add(int(x))

  print(grid)

  # four corners can be found by finding all entries with 2 adjacent lights
  corners = []
  for key in grid.keys():
    if len(grid[key]) == 2:
      corners.append(key)
  print(corners)

  # shortest path to each other through only entries with len == 3 gives sides.
  from collections import deque

  def find_shortest_path(grid, start, end):
      visited = set()
      queue = deque([(start, [start])])  # (current node, path)

      while queue:
          current, path = queue.popleft()
          if current == end:
              return path

          if current not in visited:
              visited.add(current)
              for neighbor in grid[current]:
                  if neighbor not in visited:
                      queue.append((neighbor, path + [neighbor]))

      return None  # No path found

  shortest_paths = {new: [] for new in corners}
  for i in range(len(corners)):
    for j in range(len(corners)):
      path = find_shortest_path(grid, corners[i], corners[j])
      if 30 < len(path) < 50:
        shortest_paths[corners[i]].append((corners[j], path))
        print(corners[i], '->', corners[j], ': ', len(path))

  print("Shortest paths between sides:", shortest_paths)


  # shortest path between opposing sides middle entries get line through the middle of the square
  path1 = find_shortest_path(grid, corners[0], corners[1])
  path2 = find_shortest_path(grid, corners[2], corners[3])
  middle1 = path1[len(path1)//2]
  middle2 = path2[len(path2)//2]
  middle_path = find_shortest_path(grid, middle1, middle2)
  middlee = middle_path[len(middle_path)//2]

  print(middlee)

  path1 = find_shortest_path(grid, corners[0], corners[2])
  path2 = find_shortest_path(grid, corners[1], corners[3])
  middle1 = path1[len(path1) // 2]
  middle2 = path2[len(path2) // 2]
  middle_path = find_shortest_path(grid, middle1, middle2)
  middlee = middle_path[len(middle_path) // 2]

  print(middlee)



  # middle entry of that is the one we seek


  return middlee


def part_two(lines):
  setl = set()
  for line in lines:
    print(line)
    x, y = line.split("-")
    setl.add(int(x))
    for j in y.split(","):
      setl.add(int(j))

  grid = {new: set() for new in setl}
  for line in lines:
    x, y = line.split("-")
    for j in y.split(","):
      grid[int(x)].add(int(j))
      grid[int(j)].add(int(x))

  print(grid)

  # four corners can be found by finding all entries with 2 adjacent lights
  corners = []
  for key in grid.keys():
    if len(grid[key]) == 2:
      corners.append(key)
  print(corners)

  # shortest path to each other through only entries with len == 3 gives sides.
  from collections import deque

  def find_shortest_path(grid, start, end):
    visited = set()
    queue = deque([(start, [start])])  # (current node, path)

    while queue:
      current, path = queue.popleft()
      if current == end:
        return path

      if current not in visited:
        visited.add(current)
        for neighbor in grid[current]:
          if neighbor not in visited:
            queue.append((neighbor, path + [neighbor]))

    return None  # No path found

  shortest_paths = {new: [] for new in corners}
  for i in range(len(corners)):
    for j in range(len(corners)):
      path = find_shortest_path(grid, corners[i], corners[j])
      if 30 < len(path) < 50:
        shortest_paths[corners[i]].append((corners[j], path))
        print(corners[i], '->', corners[j], ': ', len(path))

  print("Shortest paths between sides:", shortest_paths)

  # shortest path between opposing sides middle entries get line through the middle of the square
  path1 = find_shortest_path(grid, corners[0], corners[1])
  path2 = find_shortest_path(grid, corners[2], corners[3])
  middle1 = path1[len(path1) // 2]
  middle2 = path2[len(path2) // 2]
  middle_path = find_shortest_path(grid, middle1, middle2)
  middlee = middle_path[len(middle_path) // 2]

  print(middlee)

  path1 = find_shortest_path(grid, corners[2], corners[0])
  path2 = find_shortest_path(grid, corners[3], corners[1])
  middle1 = path1[len(path1) // 2]
  middle2 = path2[len(path2) // 2]
  middle_path = find_shortest_path(grid, middle1, middle2)
  middlee = middle_path[len(middle_path) // 2]

  print(middlee)

  # build real_grid from shortest paths across
  real_grid = []
  for i in range(len(path1)):
    pathi = find_shortest_path(grid, path1[i], path2[i])
    real_grid.append(pathi)

  for x, line in enumerate(real_grid):
    print(x, ', ', line)
    for cc in [1, 2, 3, 2026]:
      if cc in line:
        print(cc, "here", indexOf(line, cc), x)

  # wrote a sketch down and calculated there -> (27,45)

  return middlee


print(f"Part one: {part_one(lines)}")
# Test ==
print(f"Part two: {part_two(lines)}")
# Test ==
