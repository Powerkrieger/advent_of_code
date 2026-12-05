import re

DAY = "05"
TEST = True

filename = f"inputs/test_day_{DAY}.txt" if TEST else f"inputs/input_day_{DAY}.txt"

with open(filename, "r") as file1:
    lines = [line.rstrip("\n") for line in file1]


def part_one(lines):
  result = 0
  moperations = lines[0].split(" ")
  print(moperations)

  # case: number [A] appended
  def appendA(i, A):
    return A if i == "0" else i + A

  # case: number [*A] multiplied
  def multiA(i, A):
    return str(int(i)*int(A))

  # case: number divided [/A]
  def divrdownA(i, A):
    return str(int(i)//int(A))

  # case: replace [A->B]
  def replaceAB(i: str, A, B):
    return i.replace(A, B)

  # case: [oct] replace digits with octal representation digits
  def octA(i):
    return str(oct(int(i)))[2:]

  # case: [bksp] remove last digit until zero
  def bksp(i):
    return i[:-1] if len(i)>1 else "0"


  # for x in all ways to choose 3 out of this list use the 3 functions
  methods = []
  for line in moperations:
    match line:
      case s if (m := re.fullmatch(r"\[\*(.*?)\]", s)):
        print(s, '->', m.group(1))
        methods.append((s, lambda i, A=m.group(1): multiA(i, A)))
      case s if (m := re.fullmatch(r"\[\/(.*?)\]", s)):
        print(s, '->', m.group(1))
        methods.append((s, lambda i, A=m.group(1): divrdownA(i, A)))
      case s if (m := re.fullmatch(r"\[(.*?)->(.*?)\]", s)):
        #print(s, '->', m.group(1), m.group(2))
        methods.append((s, lambda i, A=m.group(1), B=m.group(2): replaceAB(i, A, B)))
      case s if (m := re.fullmatch(r"\[oct\]", s)):
        #print(s, '->', m.group(1))
        methods.append((s, lambda i: octA(i)))
      case s if (m := re.fullmatch(r"\[bksp\]", s)):
        #print(s, '->', m.group(1))
        methods.append((s, lambda i: bksp(i)))
      case s if (m := re.fullmatch(r"\[(.*?)\]", s)):
        print(s, '->', m.group(1))
        methods.append((s, lambda i, A=m.group(1): appendA(i, A)))
  print(methods)

  # generate lists of all ways to choose 3 functions from the methods list in all permutations with doubles
  from itertools import product
  res_set = set()
  for perm in product(methods, repeat=3):
    # apply the 3 functions in order to the string "0"
    start = "0"
    seq = []
    for prettyp, func in perm:
      start = func(start)
      seq.append(prettyp)
    #print(seq, '->', start)
    res_set.add(int(start))
    #print(res_set)

  for x in res_set:
    result += int(x)

  return result


def part_two(lines):
  result = 0
  moperations = lines[0].split(" ")
  print(moperations)

  # case: number [A] appended
  def appendA(i, A):
    if i == "0":
      return A
    if len(i) >= 4:
      return i
    else:
      return i + A

  # case: number [*A] multiplied
  def multiA(i, A):
    new = str(int(i) * int(A))
    if len(new) > 4:
      return i
    else:
      return new

  # case: number divided [/A]
  def divrdownA(i, A):
    return str(int(i) // int(A))

  # case: replace [A->B]
  def replaceAB(i: str, A, B):
    return i.replace(A, B)

  # case: [oct] replace digits with octal representation digits
  def octA(i):
    new = str(oct(int(i)))[2:]
    if len(new) > 4:
      return i
    else:
      return new

  # case: [bksp] remove last digit until zero
  def bksp(i):
    return i[:-1] if len(i) > 1 else "0"

  # for x in all ways to choose 3 out of this list use the 3 functions
  methods = []
  for line in moperations:
    match line:
      case s if (m := re.fullmatch(r"\[\*(.*?)\]", s)):
        print(s, '->', m.group(1))
        methods.append((s, lambda i, A=m.group(1): multiA(i, A)))
      case s if (m := re.fullmatch(r"\[\/(.*?)\]", s)):
        print(s, '->', m.group(1))
        methods.append((s, lambda i, A=m.group(1): divrdownA(i, A)))
      case s if (m := re.fullmatch(r"\[(.*?)->(.*?)\]", s)):
        # print(s, '->', m.group(1), m.group(2))
        methods.append((s, lambda i, A=m.group(1), B=m.group(2): replaceAB(i, A, B)))
      case s if (m := re.fullmatch(r"\[oct\]", s)):
        # print(s, '->', m.group(1))
        methods.append((s, lambda i: octA(i)))
      case s if (m := re.fullmatch(r"\[bksp\]", s)):
        # print(s, '->', m.group(1))
        methods.append((s, lambda i: bksp(i)))
      case s if (m := re.fullmatch(r"\[(.*?)\]", s)):
        print(s, '->', m.group(1))
        methods.append((s, lambda i, A=m.group(1): appendA(i, A)))
  print(methods)


  # Dynamic programming approach to check every sequence
  visited = set()
  candidates = ["0"]
  while len(candidates) > 0:
    c = candidates.pop()
    if int(c) in visited:
      continue
    else:
      visited.add(int(c))
      for prettyp, meth in methods:
        new_c = meth(c)
        if int(new_c) not in visited:
          candidates.append(meth(c))


  result = sum(visited)
  return result


print(f"Part one: {part_one(lines)}")
# Test == 4268
print(f"Part two: {part_two(lines)}")
# Test == 35332647
