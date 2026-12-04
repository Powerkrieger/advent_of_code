DAY = "04"
TEST = False

filename = f"inputs/test_day_{DAY}.txt" if TEST else f"inputs/input_day_{DAY}.txt"

with open(filename, "r") as file1:
    lines = [line.rstrip("\n") for line in file1]


def part_one(lines):
  result = 0
  real_keys = "roygbv"
  for line in lines:
    lenl = len(line)
    setl = set(line)
    if len(setl) == 1 and '?' in setl:
      result += 1
      continue
    # get a dict of indices
    dict_l = {new_list: [] for new_list in setl}
    for i, char in enumerate(line):
      dict_l[char].append(i)
    dict_l = dict(sorted(dict_l.items()))
    print(dict_l)
    # start with len 1
    i = 1
    for i in range(1, lenl+1):
      print(i)
      dict_n = {new_list: set() for new_list in setl}
      for key in dict_l.keys():
        dict_n[key].update([s % i for s in dict_l[key]])
        print(key, '->', dict_l[key], '->', dict_n[key])

      print('  ', dict_n)


      # if (at this length) all but ? only have differing entries then this is fine
      collision_list = []
      collision = False
      for key in setl:
        if key == '?':
          continue
        if collision:
          break
        for j in dict_n[key]:
          if j in collision_list:
            # try next len
            collision = True
            break
          else:
            collision_list.append(j)
      if not collision:
        break
    # whatever length we were able to establish as solving our criteria, at the latest full string length
    result += i
    print(i)

    # if you mod every list of positions with that length, do we always get the same result




  return result


def part_two(lines):
  result = 0
  long_line = ""
  for line in lines:
    long_line += line
  print(long_line)
  lenl = len(long_line)
  setl = set(long_line)
  # get a dict of indices
  dict_l = {new_list: [] for new_list in setl}
  for i, char in enumerate(long_line):
    dict_l[char].append(i)
  dict_l = dict(sorted(dict_l.items()))
  print(dict_l)
  # start with len 1
  i = 1
  for i in range(1, lenl + 1):
    print(i)
    dict_n = {new_list: set() for new_list in setl}
    for key in dict_l.keys():
      dict_n[key].update([s % i for s in dict_l[key]])
      print(key, '->', dict_l[key], '->', dict_n[key])

    print('  ', dict_n)

    # if (at this length) all but ? only have differing entries then this is fine
    collision_list = []
    collision = False
    for key in setl:
      if key == '?':
        continue
      if collision:
        break
      for j in dict_n[key]:
        if j in collision_list:
          # try next len
          collision = True
          break
        else:
          collision_list.append(j)
    if not collision:
      break

  return i


print(f"Part one: {part_one(lines)}")
# Test == 16
print(f"Part two: {part_two(lines)}")
# Test == 16
